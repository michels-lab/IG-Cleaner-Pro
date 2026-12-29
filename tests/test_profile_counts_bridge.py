import json
from pathlib import Path
import sys
import tempfile
import threading
import unittest
from urllib.error import HTTPError
from urllib.request import Request, urlopen

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from profile_counts_bridge import Collector, build_server


class ProfileCountsBridgeTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        path = Path(self.directory.name)
        self.collector = Collector(path/"results",path/"session")
        self.server = build_server(self.collector, "unit-test-secret-token")
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.url = f"http://127.0.0.1:{self.server.server_port}"

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=2)
        self.directory.cleanup()

    def request(self, route, *, body=None, token="unit-test-secret-token", origin="null"):
        headers = {"X-IGC-Bridge-Token":token, "Origin":origin}
        if body is not None:
            headers["Content-Type"] = "application/json"
        req = Request(self.url+route,
                      data=json.dumps(body).encode() if body is not None else None,
                      headers=headers,
                      method="POST" if body is not None else "GET")
        with urlopen(req, timeout=4) as response:
            return json.loads(response.read().decode())

    def test_no_unauthorized_reads(self):
        with self.assertRaises(HTTPError) as e:
            self.request("/api/status", token="incorrect")
        self.assertEqual(e.exception.code, 403)
        with self.assertRaises(HTTPError) as e:
            self.request("/api/status", origin="https://other-site.example")
        self.assertEqual(e.exception.code, 403)
        self.assertEqual(self.request("/api/status")["status"], "idle")
        with self.assertRaises(HTTPError) as e:
            self.request("/api/anything")
        self.assertEqual(e.exception.code, 404)

    def test_reject_invalid_job(self):
        for body in (
            {"owner":"A","account":"first","usernames":[]},
            {"owner":"A","account":"first","usernames":["valid"],"max_per_window":0},
            {"owner":"A","account":"first","usernames":["valid"],"max_per_window":200,"window_minutes":0},
            {"owner":"A","account":"first","usernames":["valid"],"min_delay_seconds":-2},
            {"owner":"A","account":"","usernames":["valid"]},
            {"owner":"A","account":"first","usernames":["../unsafe"]},
        ):
            with self.assertRaises(HTTPError) as e:
                self.request("/api/start", body=body)
            self.assertEqual(e.exception.code, 400)

    def test_isolation_and_local_results(self):
        p=self.collector
        p.owner,p.account="user-A","ig-one"
        a=p.result_path()
        p.account="ig-two"
        b=p.result_path()
        p.owner="user-B"
        c=p.result_path()
        self.assertEqual(len({a,b,c}),3)
        self.assertNotIn("user-A", str(a))
        self.assertNotIn("ig-one", str(a))
        p.owner,p.account,p.usernames="user-A","ig-one",["some.user"]
        self.assertEqual(self.request("/api/results"), {"rows": [], "owner": "user-A", "account": "ig-one", "job_id": ""})
        for endpoint in ("/api/following", "/api/history?offset=0&size=1000"):
            response = self.request(endpoint)
            self.assertEqual((response["owner"], response["account"]), ("user-A", "ig-one"))

    def test_double_check_availability_evidence_is_owner_scoped(self):
        from profile_counts_bridge import availability_path, collection_cycle_path, AVAILABILITY_MODE
        from profile_counts_robot import save_results
        path = self.collector.result_path_for("owner-A", "ig-one")
        row = {"username": "target", "followers": "", "following": "",
               "checked_at": "2026-01-01T00:00:00+00:00", "source": "instagram_visible_profile_browser",
               "status": "unavailable", "approximate": "false"}
        save_results(availability_path(path), {"target": row})
        endpoint = "/api/double-check/availability"
        evidence = self.request(endpoint, body={"owner": "owner-A", "account": "ig-one"})
        self.assertEqual(evidence["rows"], [row])
        for owner, account in (("owner-A", "ig-two"), ("owner-B", "ig-one")):
            self.assertEqual(self.request(endpoint, body={"owner": owner, "account": account})["rows"], [])
        with self.assertRaises(HTTPError) as e:
            self.request(endpoint, body={"owner": "owner-A", "account": "ig-one"}, token="incorrect")
        self.assertEqual(e.exception.code, 403)
        self.assertNotEqual(collection_cycle_path(path, AVAILABILITY_MODE, ["target"]),
                            collection_cycle_path(path, "oldest_first", ["target"]))
        self.assertNotEqual(collection_cycle_path(path, AVAILABILITY_MODE, ["target"]),
                            collection_cycle_path(path, AVAILABILITY_MODE, ["other"]))

    def test_double_check_rejects_unverified_owner_and_self(self):
        body = {"owner": "owner-A", "account": "ig-one", "usernames": ["target"],
                "audit_mode": "double_check_availability"}
        for handle in ("", "target"):
            with self.assertRaises(HTTPError) as e:
                self.request("/api/auto", body={**body, "expected_handle": handle})
            self.assertEqual(e.exception.code, 400)
        self.assertEqual(self.request("/api/status")["status"], "idle")

    def test_load_saved_count_rows_without_starting_instagram(self):
        from profile_counts_robot import save_results
        self.collector.owner = "owner-A"
        self.collector.account = "ig-one"
        save_results(self.collector.result_path(), {
            "public.user": {
                "username":"public.user", "followers":"333", "following":"222",
                "checked_at":"2026-10-12T02:00:00+00:00",
                "source":"instagram_visible_profile_browser", "status":"ok", "approximate":"false"
            }
        })
        state = self.request("/api/load", body={
            "owner":"owner-A","account":"ig-one","usernames":["public.user","second.user"]
        })
        self.assertEqual(state["status"],"idle")
        self.assertEqual(state["progress"],1)
        self.assertEqual(state["total"],2)
        self.assertEqual(state["max_per_window"],50)
        self.assertEqual(state["window_minutes"],60)
        self.assertEqual(state["min_delay_seconds"],72)
        self.assertFalse(state["running"])
        rows = self.request("/api/results")["rows"]
        self.assertEqual(len(rows),1)
        self.assertEqual(rows[0]["followers"],"333")

    def test_chunked_import_has_no_total_profile_ceiling(self):
        # A dataset beyond 50,000 is accepted using bounded, ordered chunks.
        c = self.collector
        c._run = lambda: c._update("complete", "Offline fixture finished", 0)
        total = 50003
        owner, account = "owner-A", "ig-one"
        stage = c.begin_import({"owner": owner, "account": account, "total": total})
        self.assertEqual(stage["received"], 0)
        usernames = [f"p{i:06d}" for i in range(total)]
        for offset in range(0, total, 2000):
            chunk = usernames[offset:offset+2000]
            state = c.append_import({"owner": owner, "account": account,
                                     "transfer": stage["transfer"], "offset": offset,
                                     "usernames": chunk})
            self.assertEqual(state["received"], offset+len(chunk))
        result = c.auto_start({"owner": owner, "account": account,
                               "expected_handle": "realmichelduarte",
                               "use_staged_import": True, "transfer": stage["transfer"]})
        c.worker.join(timeout=3)
        self.assertEqual(result["total"], total)
        self.assertEqual(c.usernames[0], "p000000")
        self.assertEqual(c.usernames[-1], "p050002")
        self.assertEqual(c.import_stages, {})
        self.assertEqual(c.following()["usernames"], [])
        self.assertEqual(result["queue_transport"], "chunked")

    def test_http_prefix_usernames_do_not_stop_a_large_imported_queue(self):
        c = self.collector
        c._run = lambda: c._update("complete", "No live Instagram fixture", 0)
        usernames = [f"valid{i:04d}" for i in range(1015)]
        usernames[375] = "http.cat"
        usernames[911] = "httpshop"
        stage = c.begin_import({"owner": "owner-A", "account": "ig-one",
                                "total": len(usernames)})
        for offset in range(0, len(usernames), 1000):
            chunk = usernames[offset:offset+1000]
            response = c.append_import({
                "owner": "owner-A", "account": "ig-one", "transfer": stage["transfer"],
                "offset": offset, "usernames": chunk})
            self.assertEqual(response["received"], offset+len(chunk))
        result = c.auto_start({
            "owner": "owner-A", "account": "ig-one",
            "expected_handle": "realmichelduarte", "usernames": [],
            "use_staged_import": True, "transfer": stage["transfer"]})
        c.worker.join(timeout=3)
        self.assertEqual(result["total"], 1015)
        self.assertEqual(c.usernames, usernames)

    def test_chunk_api_is_account_scoped_and_atomic(self):
        b = {"owner": "A", "account": "ig_one", "total": 3}
        stage = self.request("/api/queue/init", body=b)
        with self.assertRaises(HTTPError) as mismatch:
            self.request("/api/queue/append", body={
                **b, "account": "ig_two", "transfer": stage["transfer"],
                "offset": 0, "usernames": ["first.user"]})
        self.assertEqual(mismatch.exception.code, 400)
        one = self.request("/api/queue/append", body={
            **b, "transfer": stage["transfer"], "offset": 0,
            "usernames": ["first.user"]})
        self.assertEqual(one["received"], 1)
        with self.assertRaises(HTTPError) as duplicate:
            self.request("/api/queue/append", body={
                **b, "transfer": stage["transfer"], "offset": 1,
                "usernames": ["second.user", "first.user"]})
        self.assertEqual(duplicate.exception.code, 400)
        # Failed chunks never partially append.
        self.assertEqual(len(self.collector.import_stages[("A","ig_one")]["usernames"]), 1)
        with self.assertRaises(HTTPError) as incomplete:
            self.request("/api/auto", body={
                **b, "use_staged_import": True, "transfer": stage["transfer"]})
        self.assertEqual(incomplete.exception.code, 400)
        completed = self.request("/api/queue/append", body={
            **b, "transfer": stage["transfer"], "offset": 1,
            "usernames": ["second.user", "third.user"]})
        self.assertEqual(completed["received"], 3)
        self.collector._run = lambda: self.collector._update("complete", "fixture", 0)
        launched = self.request("/api/auto", body={
            **b, "expected_handle": "own.profile", "use_staged_import": True,
            "transfer": stage["transfer"]})
        self.collector.worker.join(timeout=3)
        self.assertEqual(launched["total"], 3)
        self.assertEqual(self.collector.usernames, ["first.user", "second.user", "third.user"])

    def test_interleaved_staged_imports_preserve_each_exact_scope(self):
        c = self.collector
        a = {"owner":"A","account":"same","total":2}
        b = {"owner":"B","account":"same","total":2}
        other = {"owner":"A","account":"other","total":1}
        ta = self.request("/api/queue/init", body=a)["transfer"]
        self.request("/api/queue/append", body={**a,"transfer":ta,"offset":0,"usernames":["shared.name"]})
        tb = self.request("/api/queue/init", body=b)["transfer"]
        tc = self.request("/api/queue/init", body=other)["transfer"]
        self.request("/api/queue/append", body={**b,"transfer":tb,"offset":0,"usernames":["shared.name","b.only"]})
        self.request("/api/queue/append", body={**other,"transfer":tc,"offset":0,"usernames":["other.only"]})
        for token in (tb,tc,"ñ",123,["token"]):
            with self.assertRaises(HTTPError) as bad:
                self.request("/api/queue/append",body={**a,"transfer":token,"offset":1,"usernames":["a.only"]})
            self.assertEqual(bad.exception.code,400)
        self.assertEqual(self.request("/api/queue/append",body={**a,"transfer":ta,"offset":1,"usernames":["a.only"]})["received"],2)
        c._run=lambda:c._update("complete","Offline fixture",0)
        launched=self.request("/api/auto",body={**b,"transfer":tb,"use_staged_import":True})
        c.worker.join(timeout=3)
        self.assertEqual(launched["owner"],"B")
        self.assertEqual(c.usernames,["shared.name","b.only"])
        self.assertEqual(c.import_stages[("A","same")]["usernames"],["shared.name","a.only"])
        self.assertEqual(c.import_stages[("A","other")]["usernames"],["other.only"])
        self.assertNotIn(("B","same"),c.import_stages)
        for token in ("ñ",123,tc):
            with self.assertRaises(HTTPError) as bad:
                self.request("/api/auto",body={**a,"transfer":token,"use_staged_import":True})
            self.assertEqual(bad.exception.code,400)
        self.assertEqual(c.owner,"B")
        launched=self.request("/api/auto",body={**a,"transfer":ta,"use_staged_import":True})
        c.worker.join(timeout=3)
        self.assertEqual(launched["owner"],"A")
        self.assertEqual(c.usernames,["shared.name","a.only"])
        self.assertEqual(set(c.import_stages),{("A","other")})

    def test_staged_scope_capacity_and_same_scope_restart_do_not_evict_foreign(self):
        from profile_counts_bridge import MAX_PENDING_IMPORT_SCOPES
        c=self.collector
        first={"owner":"A","account":"ig-0","total":1}
        old=c.begin_import(first)
        c.append_import({**first,"transfer":old["transfer"],"offset":0,"usernames":["fixture"]})
        for i in range(1,MAX_PENDING_IMPORT_SCOPES):
            c.begin_import({"owner":"A","account":f"ig-{i}","total":1})
        before=dict(c.import_stages)
        with self.assertRaisesRegex(ValueError,"Too many pending"):
            c.begin_import({"owner":"B","account":"new","total":1})
        self.assertEqual(c.import_stages,before)
        fresh=c.begin_import(first)
        self.assertNotEqual(fresh["transfer"],old["transfer"])
        with self.assertRaisesRegex(ValueError,"mismatch"):
            c.append_import({**first,"transfer":old["transfer"],"offset":0,"usernames":["fixture"]})
        self.assertEqual(c.import_stages[("A","ig-0")]["usernames"],[])
        for scope,stage in before.items():
            if scope!=("A","ig-0"):
                self.assertIs(c.import_stages[scope],stage)
        self.assertEqual(len(c.import_stages),MAX_PENDING_IMPORT_SCOPES)

    def test_action_robot_prevents_parallel_counts_browser(self):
        # Both robots use the same persistent Chrome profile. Never race.
        c = self.collector
        class FakeWorker:
            def is_alive(self): return True
        c.actions.worker = FakeWorker()
        with self.assertRaises(ValueError):
            c.begin_import({"owner":"A","account":"ig","total":10})
        with self.assertRaises(ValueError):
            c.auto_start({"owner":"A","account":"ig","usernames":["friend.user"]})
        self.assertEqual(c.status, "idle")

    def test_autonomous_start_needs_no_csv_or_click(self):
        # Browser interaction is simulated; user credentials are never supplied.
        self.collector._run=lambda: self.collector._update("complete","Fixture finished",0)
        state=self.request("/api/auto",body={
            "owner":"owner-A","account":"ig-one","expected_handle":"my.instagram","discover_following":True
        })
        self.collector.worker.join(2)
        self.assertTrue(state["autonomous"])
        self.assertEqual(state["total"],0)
        self.assertEqual(self.request("/api/following")["usernames"],[])
        self.assertEqual(self.request("/api/status")["status"],"complete")

    def test_imported_11869_profiles_are_valid_and_not_truncated(self):
        # Real user's Following exceeds the previous 10k queue limit.
        c = self.collector
        c._run = lambda: c._update("complete", "Fixture finished", 0)
        usernames = [f"user{i:05d}" for i in range(11869)]
        result = self.request("/api/auto", body={
            "owner": "owner-A", "account": "ig-one",
            "expected_handle": "realmichelduarte", "usernames": usernames,
            "discover_following": False,
        })
        c.worker.join(timeout=3)
        self.assertEqual(result["total"], 11869)
        self.assertEqual(c.usernames, usernames)
        self.assertFalse(c.discover_following)
        self.assertEqual(c.queue_source, "imported")

    def test_automatic_discovery_needs_explicit_opt_in(self):
        with self.assertRaises(HTTPError) as error:
            self.request("/api/auto",body={
                "owner":"A","account":"ig-one","expected_handle":"realmichelduarte",
                "usernames":[], "discover_following":False
            })
        self.assertEqual(error.exception.code,400)
        with self.assertRaises(HTTPError) as error:
            self.request("/api/auto",body={
                "owner":"A","account":"ig-one","expected_handle":"realmichelduarte",
                "usernames":["user.one"], "discover_following":True
            })
        self.assertEqual(error.exception.code,400)

    def test_imported_count_collection_never_opens_following(self):
        import types
        from unittest.mock import patch
        class FakePage:
            def goto(self,*args,**kwargs): pass
            def is_closed(self): return False
        class FakeBrowser:
            pages=[FakePage()]
            def close(self):pass
        class FakeSync:
            def __enter__(self):
                self.chromium=types.SimpleNamespace(
                    launch_persistent_context=lambda **kw:FakeBrowser())
                return self
            def __exit__(self,*exc):pass
        fake_module=types.ModuleType("playwright.sync_api")
        fake_module.sync_playwright=lambda:FakeSync()
        fake_playwright=types.ModuleType("playwright")
        fake_playwright.sync_api=fake_module
        c=self.collector
        c.owner, c.account = "A", "ig"
        c.expected_handle="realmichelduarte"
        c.autonomous=True
        c.discover_following=False
        c.queue_source="imported"
        c.usernames=["friend.one","friend.two"]
        c.total=2
        c.max_per_window,c.window_minutes,c.min_delay_seconds=50,60,0
        with patch.dict(sys.modules,{"playwright":fake_playwright,
                                      "playwright.sync_api":fake_module}), \
             patch("profile_counts_bridge.challenge_detected",return_value=False), \
             patch("profile_counts_bridge.signed_in_handle",return_value="realmichelduarte"), \
             patch("profile_counts_bridge.read_following_visible",
                   side_effect=AssertionError("Following should not open for imported data")), \
             patch("profile_counts_bridge.collect_visible_counts",
                   return_value=("ok",(130,78,False))):
            c._run()
        self.assertEqual(c.snapshot()["status"],"complete")
        self.assertEqual(c.snapshot()["progress"],2)
        self.assertEqual(c.snapshot()["queue_source"],"imported")
        self.assertFalse(c.snapshot()["discovery_complete"])

    def test_restore_during_offline_collection_does_not_publish_stale_index(self):
        import types
        from unittest.mock import patch
        from profile_counts_robot import save_results, read_results
        from profile_counts_audit import dated_history_path
        class FakePage:
            def goto(self, *args, **kwargs): pass
            def is_closed(self): return False
        class FakeBrowser:
            pages = [FakePage()]
            def close(self): pass
        class FakeSync:
            def __enter__(self):
                self.chromium = types.SimpleNamespace(launch_persistent_context=lambda **kw: FakeBrowser())
                return self
            def __exit__(self, *exc): pass
        fake_module = types.ModuleType("playwright.sync_api")
        fake_module.sync_playwright = lambda: FakeSync()
        fake_playwright = types.ModuleType("playwright")
        fake_playwright.sync_api = fake_module
        c = self.collector
        c.owner, c.account, c.expected_handle = "owner-A", "ig-one", "fixture.owner"
        c.autonomous, c.discover_following, c.queue_source = True, False, "imported"
        c.usernames, c.total = ["friend.one"], 1
        c.max_per_window, c.window_minutes, c.min_delay_seconds = 50, 60, 0
        path = c.result_path()
        recovered = {"restored.user": dict(username="restored.user", followers="90", following="3",
                     checked_at="2026-01-01T00:00:00Z", source="fixture", status="ok", approximate="false")}
        written = []
        def restore_then_observe(*args):
            save_results(path, recovered)
            written.append(path.read_bytes())
            return "ok", (13, 7, False)
        with patch.dict(sys.modules, {"playwright": fake_playwright, "playwright.sync_api": fake_module}), \
             patch("profile_counts_bridge.challenge_detected", return_value=False), \
             patch("profile_counts_bridge.signed_in_handle", return_value="fixture.owner"), \
             patch("profile_counts_bridge.collect_visible_counts", side_effect=restore_then_observe):
            c._run()
        self.assertEqual(len(written), 1)
        self.assertEqual(path.read_bytes(), written[0])
        self.assertEqual(read_results(path), recovered)
        self.assertNotEqual(c.snapshot()["status"], "complete")
        self.assertEqual(c.snapshot()["progress"], 0)
        self.assertFalse(dated_history_path(path).exists())

    def test_autonomous_full_pipeline_without_csv_or_manual_resume(self):
        import types
        from unittest.mock import patch
        from profile_counts_robot import read_results

        class FakePage:
            def goto(self,*args,**kwargs): pass
            def is_closed(self): return False
        class FakeBrowser:
            pages=[FakePage()]
            def close(self):pass
        class FakeSync:
            def __enter__(self):
                self.chromium=types.SimpleNamespace(
                    launch_persistent_context=lambda **kw:FakeBrowser())
                return self
            def __exit__(self,*exc): pass
        fake_module=types.ModuleType("playwright.sync_api")
        fake_module.sync_playwright=lambda:FakeSync()
        fake_playwright=types.ModuleType("playwright")
        fake_playwright.sync_api=fake_module
        def visible_following(page,handle,on_batch,stop_signal):
            self.assertEqual(handle,"own.profile")
            on_batch(["first.user","second.user"],True)
            return ["first.user","second.user"],True

        self.collector.owner="owner_A"
        self.collector.account="ig_A"
        self.collector.expected_handle="own.profile"
        self.collector.autonomous=True
        self.collector.discover_following=True
        self.collector.max_per_window=50
        self.collector.window_minutes=60
        self.collector.min_delay_seconds=0
        self.collector.pause_every=0
        self.collector.pause_minutes=0
        with patch.dict(sys.modules,{"playwright":fake_playwright,"playwright.sync_api":fake_module}), \
             patch("profile_counts_bridge.challenge_detected",return_value=False), \
             patch("profile_counts_bridge.signed_in_handle",return_value="own.profile"), \
             patch("profile_counts_bridge.read_following_visible",side_effect=visible_following), \
             patch("profile_counts_bridge.collect_visible_counts",return_value=("ok",(123,45,False))):
            self.collector._run()

        state=self.collector.snapshot()
        self.assertEqual(state["status"],"complete")
        self.assertEqual(state["progress"],2)
        self.assertTrue(state["discovery_complete"])
        self.assertEqual(self.collector.following()["usernames"],["first.user","second.user"])
        rows=read_results(self.collector.result_path())
        self.assertEqual(rows["first.user"]["followers"],"123")
        self.assertEqual(rows["second.user"]["following"],"45")


    def test_login_attention_keeps_browser_open_then_resumes_automatically(self):
        import types
        from unittest.mock import patch
        class FakePage:
            def goto(self, *args, **kwargs): pass
            def is_closed(self): return False
        class FakeBrowser:
            pages = [FakePage()]
            def close(self): pass
        class FakeSync:
            def __enter__(self):
                self.chromium = types.SimpleNamespace(
                    launch_persistent_context=lambda **kw: FakeBrowser())
                return self
            def __exit__(self, *exc): pass
        fake_sync = types.ModuleType("playwright.sync_api")
        fake_sync.sync_playwright = lambda: FakeSync()
        fake_playwright = types.ModuleType("playwright")
        fake_playwright.sync_api = fake_sync
        c = self.collector
        c.owner, c.account, c.expected_handle = "owner-A", "ig-A", "my.profile"
        c.autonomous = True
        c.discover_following = True
        c.max_per_window, c.window_minutes, c.min_delay_seconds = 50, 60, 0
        seen = []
        original = c._update
        def record(status, message, progress=None):
            seen.append(status)
            original(status, message, progress)
        c._update = record
        original_wait = c.stop_signal.wait
        c.stop_signal.wait = lambda duration: False
        try:
            with patch.dict(sys.modules, {"playwright": fake_playwright,
                                          "playwright.sync_api": fake_sync}), \
                 patch("profile_counts_bridge.challenge_detected", return_value=False), \
                 patch("profile_counts_bridge.signed_in_handle",
                       side_effect=[None, "my.profile"]), \
                 patch("profile_counts_bridge.time.monotonic",
                       side_effect=[0.0, 42.0]), \
                 patch("profile_counts_bridge.read_following_visible",
                       return_value=(["one.profile"], True)), \
                 patch("profile_counts_bridge.collect_visible_counts",
                       return_value=("ok", (5, 2, False))):
                c._run()
        finally:
            c.stop_signal.wait = original_wait
        self.assertIn("needs_attention", seen)
        self.assertIn("discovering", seen)
        self.assertEqual(c.snapshot()["status"], "complete")
        self.assertEqual(c.snapshot()["progress"], 1)


    def test_missing_following_keeps_chrome_open_and_recovers(self):
        import types
        from unittest.mock import patch
        from profile_counts_instagram import FollowingControlUnavailable

        events = []
        class FakePage:
            def goto(self, *args, **kwargs): pass
            def is_closed(self): return False
        class FakeBrowser:
            pages = [FakePage()]
            def close(self): events.append("close")
        browser = FakeBrowser()
        class FakeSync:
            def __enter__(self):
                self.chromium = types.SimpleNamespace(
                    launch_persistent_context=lambda **kw: browser)
                return self
            def __exit__(self, *exc): pass
        fake_sync = types.ModuleType("playwright.sync_api")
        fake_sync.sync_playwright = lambda: FakeSync()
        fake_playwright = types.ModuleType("playwright")
        fake_playwright.sync_api = fake_sync

        c = self.collector
        c.owner, c.account, c.expected_handle = "owner-A", "ig-A", "realmichelduarte"
        c.autonomous = True
        c.discover_following = True
        c.max_per_window, c.window_minutes, c.min_delay_seconds = 50, 60, 0
        def discovery(*args, **kwargs):
            if "waiting" not in events:
                events.append("waiting")
                raise FollowingControlUnavailable("Following not found")
            self.assertNotIn("close", events, "Chrome must stay open during manual recovery")
            return ["friend.user"], True
        original_wait = c.stop_signal.wait
        c.stop_signal.wait = lambda seconds: False
        try:
            with patch.dict(sys.modules, {"playwright":fake_playwright,
                                          "playwright.sync_api":fake_sync}), \
                 patch("profile_counts_bridge.challenge_detected", return_value=False), \
                 patch("profile_counts_bridge.signed_in_handle", return_value="realmichelduarte"), \
                 patch("profile_counts_bridge.read_following_visible", side_effect=discovery), \
                 patch("profile_counts_bridge.collect_visible_counts",
                       return_value=("ok",(45,11,False))):
                c._run()
        finally:
            c.stop_signal.wait = original_wait
        self.assertIn("waiting", events)
        self.assertEqual(c.snapshot()["status"], "complete")
        self.assertEqual(c.snapshot()["successful"], 1)
        self.assertEqual(events[-1], "close")

    def test_autonomous_partial_discovery_resumes_same_account_checkpoint(self):
        import types
        from unittest.mock import patch
        from profile_counts_instagram import write_following_cache, read_following_cache
        from profile_counts_robot import read_results

        class FakePage:
            def goto(self, *args, **kwargs): pass
            def is_closed(self): return False
        class FakeBrowser:
            pages = [FakePage()]
            def close(self): pass
        class FakeSync:
            def __enter__(self):
                self.chromium = types.SimpleNamespace(
                    launch_persistent_context=lambda **kw: FakeBrowser())
                return self
            def __exit__(self, *exc): pass
        fake_module = types.ModuleType("playwright.sync_api")
        fake_module.sync_playwright = lambda: FakeSync()
        fake_playwright = types.ModuleType("playwright")
        fake_playwright.sync_api = fake_module

        c = self.collector
        c.owner, c.account, c.expected_handle = "owner_A", "ig_A", "own.profile"
        c.autonomous = True
        c.discover_following = True
        c.max_per_window, c.window_minutes, c.min_delay_seconds = 50, 60, 0
        write_following_cache(c.followings_path(), "own.profile",
                              ["old.friend", "still.friend"], False)

        def partial_scan(page, handle, on_batch, stop_signal):
            self.assertEqual(handle, "own.profile")
            on_batch(["still.friend", "new.friend"], False)
            return ["still.friend", "new.friend"], False

        with patch.dict(sys.modules, {"playwright": fake_playwright,
                                      "playwright.sync_api": fake_module}), \
             patch("profile_counts_bridge.challenge_detected", return_value=False), \
             patch("profile_counts_bridge.signed_in_handle", return_value="own.profile"), \
             patch("profile_counts_bridge.read_following_visible", side_effect=partial_scan), \
             patch("profile_counts_bridge.collect_visible_counts", return_value=("ok", (33, 4, False))):
            c._run()

        self.assertEqual(c.snapshot()["status"], "partial")
        self.assertFalse(c.snapshot()["discovery_complete"])
        self.assertEqual(c.snapshot()["total"], 3)
        self.assertEqual(c.snapshot()["progress"], 3)
        self.assertEqual(c.following()["usernames"],
                         ["old.friend", "still.friend", "new.friend"])
        self.assertEqual(read_following_cache(c.followings_path(), "own.profile"),
                         ["old.friend", "still.friend", "new.friend"])
        self.assertEqual(set(read_results(c.result_path())),
                         {"old.friend", "still.friend", "new.friend"})

    def test_autonomous_account_identity_mismatch_rejected_before_switch(self):
        import time
        def hold():
            while not self.collector.stop_signal.wait(0.1): pass
        self.collector._run=hold
        try:
            response=self.request("/api/auto",body={
                "owner":"owner-A","account":"ig-one","expected_handle":"my.instagram",
                "discover_following":True
            })
            self.assertEqual(response["account"],"ig-one")
            with self.assertRaises(HTTPError) as exc:
                self.request("/api/auto",body={
                    "owner":"owner-A","account":"ig-two","expected_handle":"another.instagram",
                    "discover_following":True
                })
            self.assertEqual(exc.exception.code,400)
            self.assertEqual(self.request("/api/status")["account"],"ig-one")
        finally:
            self.collector.stop()

    def test_explicit_pause_resume_and_account_safe_pacing(self):
        def stop_at_checkpoint():
            self.collector.stop_signal.wait(2)
            self.collector._update("paused", "Fixture paused")
        self.collector._run = stop_at_checkpoint
        admitted=self.request("/api/auto", body={"owner":"A","account":"ig-one",
                                           "discover_following":True})
        cfg = {"owner":"A","account":"ig-one","job_id":admitted["job_id"],"max_per_window":200,
               "window_minutes":5,"min_delay_seconds":5,"pause_every":10,
               "pause_minutes":2}
        state=self.request("/api/config", body=cfg)
        self.assertEqual(state["max_per_window"],200)
        self.assertEqual(state["pause_every"],10)
        with self.assertRaises(HTTPError):
            self.request("/api/config",body={**cfg,"owner":"B"})
        self.assertEqual(self.request("/api/stop",body=cfg)["status"],"pausing")
        self.collector.worker.join(timeout=3)
        self.assertEqual(self.request("/api/status")["status"],"paused")
        with self.assertRaises(HTTPError):
            self.request("/api/continue",body={**cfg,"account":"other"})
        resumed=self.request("/api/continue",body=cfg)
        self.assertEqual(resumed["max_per_window"],200)
        self.assertEqual(resumed["account"],"ig-one")
        self.assertNotEqual(resumed["job_id"],cfg["job_id"])
        with self.assertRaises(HTTPError):
            self.request("/api/stop",body=cfg)
        self.assertFalse(self.collector.stop_signal.is_set())
        self.collector.stop()
        self.collector.worker.join(timeout=3)

    def test_public_controls_require_exact_job_even_after_same_account_reload(self):
        c = self.collector
        a={"owner":"A","account":"ig-a","usernames":["fixture.one"]}
        b={"owner":"B","account":"ig-b","usernames":["fixture.two"]}
        first=self.request("/api/load",body=a)
        self.request("/api/load",body=b)
        renewed=self.request("/api/load",body=a)
        self.assertTrue(first["job_id"])
        self.assertNotEqual(first["job_id"],renewed["job_id"])
        for endpoint in ("/api/results","/api/following","/api/history?offset=0&size=1000"):
            evidence=self.request(endpoint)
            self.assertEqual(evidence["job_id"],renewed["job_id"])
            self.assertEqual((evidence["owner"],evidence["account"]),("A","ig-a"))
        c.status="login"
        before=c.snapshot()
        current={"owner":"A","account":"ig-a","job_id":renewed["job_id"]}
        stale={**current,"job_id":first["job_id"]}
        foreign={**current,"owner":"B","account":"ig-b"}
        for endpoint in ("stop","resume","continue","config"):
            for body in ({},stale,foreign):
                with self.subTest(endpoint=endpoint,body=body):
                    with self.assertRaises(HTTPError) as exc:
                        self.request("/api/"+endpoint,body=body)
                    self.assertEqual(exc.exception.code,400)
                    self.assertEqual(c.snapshot(),before)
                    self.assertFalse(c.login_ready.is_set())
                    self.assertFalse(c.stop_signal.is_set())
        self.request("/api/resume",body=current)
        self.assertTrue(c.login_ready.is_set())

    def test_failed_staged_admission_preserves_prior_workspace_and_transfer(self):
        from unittest.mock import patch
        c=self.collector
        c.start({"owner":"A","account":"ig-a","usernames":["old.one"]},load_only=True)
        before=c.snapshot()
        stage=c.begin_import({"owner":"B","account":"ig-b","total":2})
        req={"owner":"B","account":"ig-b","use_staged_import":True,"transfer":stage["transfer"]}
        c.append_import({**req,"offset":0,"usernames":["new.one","new.two"]})
        staged=c.import_stages[('B','ig-b')]
        with self.assertRaisesRegex(ValueError,"Unsupported"):
            c.auto_start({**req,"audit_mode":"invalid"})
        self.assertIs(c.import_stages[('B','ig-b')],staged)
        self.assertEqual(c.snapshot(),before)
        with patch("profile_counts_bridge.read_results",side_effect=OSError("fixture disk denial")):
            with self.assertRaisesRegex(ValueError,"prepare collection storage"):
                c.auto_start(req)
        self.assertIs(c.import_stages[('B','ig-b')],staged)
        self.assertEqual(c.snapshot(),before)
        with patch("profile_counts_bridge.threading.Thread",side_effect=RuntimeError("fixture constructor denial")):
            with self.assertRaisesRegex(ValueError,"staged import preserved"):
                c.auto_start(req)
        self.assertEqual(c.snapshot(),before)
        self.assertIs(c.import_stages[('B','ig-b')],staged)
        c._run=lambda:c._update("complete","Offline fixture",0)
        result=c.auto_start(req);c.worker.join(timeout=3)
        self.assertEqual(result["owner"],"B")
        self.assertEqual(c.usernames,["new.one","new.two"])
        self.assertEqual(c.import_stages, {})

    def test_corrupt_cycle_or_thread_start_failure_does_not_replace_loaded_job(self):
        from unittest.mock import patch,Mock
        from profile_counts_audit import audit_cycle_path
        c=self.collector
        c.start({"owner":"A","account":"ig-a","usernames":["old.one"]},load_only=True)
        before=c.snapshot()
        cycle=audit_cycle_path(c.result_path_for("B","ig-b"))
        cycle.parent.mkdir(parents=True,exist_ok=True);cycle.write_text("{broken")
        req={"owner":"B","account":"ig-b","usernames":["new.one"],"audit_mode":"oldest_first"}
        with self.assertRaises(ValueError):c.auto_start(req)
        self.assertEqual(c.snapshot(),before);self.assertEqual(cycle.read_text(),"{broken")
        c.login_ready.set();c.stop_signal.set()
        failed=Mock();failed.start.side_effect=RuntimeError("fixture start denial");failed.is_alive.return_value=False
        with patch("profile_counts_bridge.threading.Thread",return_value=failed):
            with self.assertRaisesRegex(ValueError,"existing workspace"):
                c.start({"owner":"B","account":"ig-b","usernames":["new.one"]})
        self.assertEqual(c.snapshot(),before);self.assertTrue(c.login_ready.is_set());self.assertTrue(c.stop_signal.is_set())

    def test_paused_owner_cannot_be_replaced_by_forged_resume_or_load(self):
        from unittest.mock import patch
        c=self.collector
        c.start({"owner":"A","account":"ig-a","usernames":["frozen.one","frozen.two"]},load_only=True)
        c.status="paused";before=c.snapshot()
        with self.assertRaisesRegex(ValueError,"through Continue"):
            c.auto_start({"owner":"B","account":"ig-b","usernames":["foreign"],"resume_requested":True})
        with self.assertRaisesRegex(ValueError,"Another account is paused"):
            c.start({"owner":"B","account":"ig-b","usernames":["foreign"]},load_only=True)
        same=c.start({"owner":"A","account":"ig-a","usernames":["new.import"]},load_only=True)
        self.assertEqual(same,before);self.assertEqual(c.usernames,["frozen.one","frozen.two"])
        with patch("profile_counts_bridge.threading.Thread") as thread:
            thread.return_value.is_alive.return_value=False
            result=c.continue_collection({"owner":"A","account":"ig-a","usernames":["replacement"],"use_staged_import":True,"transfer":"foreign"})
            self.assertEqual(result["owner"],"A");self.assertEqual(c.usernames,["frozen.one","frozen.two"])
            self.assertFalse(c.login_ready.is_set())

    def test_ambiguous_owner_account_delimiter_never_aliases_result_file(self):
        c=self.collector
        for owner,account in (("a\0b","c"),("a","b\0c")):
            req={"owner":owner,"account":account,"usernames":["fixture"]}
            with self.assertRaises(ValueError):c.start(req,load_only=True)
            with self.assertRaises(ValueError):c.auto_start(req)
            with self.assertRaises(ValueError):c.begin_import({**req,"total":1})
            with self.assertRaises(ValueError):c.result_path_for(owner,account)
        self.assertEqual(c.status,"idle")
        self.assertEqual(c.import_stages, {})
        self.assertEqual(c.result_path_for("a","b"),c.data_dir/("profile-counts-"+__import__("hashlib").sha256(b"a\0b").hexdigest()[:32]+".csv"))

    def test_boolean_import_offset_is_not_a_valid_acknowledgement(self):
        c=self.collector
        stage=c.begin_import({"owner":"A","account":"ig","total":1})
        req={"owner":"A","account":"ig","transfer":stage["transfer"],"usernames":["fixture"]}
        with self.assertRaisesRegex(ValueError,"out of order"):
            c.append_import({**req,"offset":False})
        self.assertEqual(c.import_stages[("A","ig")]["usernames"],[])
        self.assertEqual(c.append_import({**req,"offset":0})["received"],1)

    def test_start_and_login_ready_without_real_browser(self):
        # No Internet/Instagram visit in an offline CI test.
        self.collector._run=lambda: self.collector._update("complete","Simulated done",0)
        state=self.request("/api/start",body={
            "owner":"owner-A","account":"ig-one","usernames":["@AAA", "aaa", "b.b"],
            "max_per_window":200,"window_minutes":5,"min_delay_seconds":5,
            "pause_every":12,"pause_minutes":5,
        })
        self.collector.worker.join(2)
        self.assertEqual(state["total"],2)
        self.assertEqual(state["max_per_window"],200)
        self.assertEqual(state["window_minutes"],5)
        self.assertEqual(state["min_delay_seconds"],5)
        self.assertEqual(state["pause_every"],12)
        self.assertEqual(state["pause_minutes"],5)
        self.assertEqual(self.request("/api/status")["status"],"complete")
        with self.assertRaises(HTTPError) as e:
            self.request("/api/resume",body={})
        self.assertEqual(e.exception.code,400)


if __name__ == "__main__":
    unittest.main()
