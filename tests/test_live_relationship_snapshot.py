"""Complete current Instagram relationship lists, no ZIP and no mutations.

Offline ONLY: simulated pages and local loopback; no live Instagram requests.
"""
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import MagicMock, patch, call
from types import ModuleType

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
from live_relationship_snapshot import LiveRelationships
from profile_lists_live import LiveListsRateLimited
from profile_actions import _atomic_json


class LiveRelationshipSnapshotTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.root=Path(self.temp.name)
        self.collector=MagicMock()
        import threading
        self.collector.browser_admission=threading.RLock()
        self.collector.worker=None
        self.actions=MagicMock()
        self.actions.worker=None
        self.robot=LiveRelationships(self.collector,self.actions,self.root/"data",self.root/"session")
        self.scope={"owner":"app-user","account":"ig-account"}
        self.robot.owner,self.robot.account,self.robot.handle="app-user","ig-account","my.account"

    def tearDown(self):
        self.temp.cleanup()

    def sample(self):
        _atomic_json(self.robot._file_for(**self.scope),{
          "schema":"igc-live-relationships-v1","complete":True,
          "expected_handle":"my.account","captured_at":"2026-10-27T11:00:00Z",
          "read_only":True,"lists":{
            "followers":["a","b","c"],"following":["b","c","d","e"],
            "not_following_back":["d","e"],"fans":["a"]}})

    def test_complete_paginated_and_owner_scoped_without_zip(self):
        self.sample()
        a=self.robot.results({**self.scope,"list":"not_following_back","offset":0,"limit":1})
        self.assertEqual(a["usernames"],["d"])
        self.assertTrue(a["has_next"])
        self.assertEqual(a["totals"]["followers"],3)
        self.assertEqual(a["totals"]["following"],4)
        self.assertFalse(a["complete"]) # historic snapshot is NOT guaranteed current
        self.assertTrue(a["last_verified"])
        self.assertEqual(a["scope_provenance"],"historical_path_only")
        b=self.robot.results({**self.scope,"list":"not_following_back","offset":1,"limit":1})
        self.assertEqual(b["usernames"],["e"])
        self.assertFalse(b["has_next"])
        other=self.robot.results({"owner":"another-app-owner","account":"ig-account","list":"followers"})
        self.assertFalse(other["last_verified"])
        self.assertEqual(other["usernames"],[])
        self.assertFalse(other["complete"])

    def test_ambiguous_scope_delimiter_never_aliases_saved_files(self):
        from live_relationship_snapshot import _scope_digest
        import hashlib
        # The old concatenation aliases these distinct pairs byte-for-byte.
        self.assertEqual("a\0b"+"\0"+"c","a"+"\0"+"b\0c")
        for owner,account in (("a\0b","c"),("a","b\0c")):
            req={"owner":owner,"account":account}
            for method in (self.robot.results,self.robot.configuration,self.robot.pause,self.robot.start):
                with self.assertRaisesRegex(ValueError,"exact app login"):
                    method(req)
            for path in (self.robot._file_for,self.robot._settings_file,self.robot._cooldown_file):
                with self.assertRaises(ValueError):
                    path(owner,account)
        self.assertEqual(_scope_digest("a","b"),hashlib.sha256(b"a\0b").hexdigest()[:32])

    def test_malformed_saved_snapshot_never_publishes_negative_evidence(self):
        self.sample()
        path=self.robot._file_for(**self.scope)
        original=json.loads(path.read_text())
        from copy import deepcopy
        variants=[{}, {**original,"read_only":False}, {**original,"expected_handle":"@bad"},
                  {**original,"captured_at":"2026-10-27T11:00:00"},
                  {**original,"captured_at":"not-a-date"}]
        for key,rows in (("followers",["a","a"]),("followers",["a",{}]),
                         ("not_following_back",["unknown"]),("fans",["bad/path"])):
            malformed=deepcopy(original)
            malformed["lists"][key]=rows
            variants.append(malformed)
        for invalid in variants:
            _atomic_json(path,invalid)
            raw=path.read_bytes()
            with self.subTest(invalid=invalid),self.assertRaises(ValueError):
                self.robot.results(self.scope)
            self.assertEqual(path.read_bytes(),raw)
        _atomic_json(path,original)
        self.assertEqual(self.robot.results(self.scope)["usernames"],["d","e"])

    def test_bound_snapshot_copied_to_other_scope_is_not_published(self):
        self._run_fake({"100":"a"},{"100":"a","200":"b"})
        current=self.robot.results(self.scope)
        self.assertEqual(current["scope_provenance"],"bound")
        other={"owner":"other-app-owner","account":"ig-account"}
        original=self.robot._file_for(**self.scope)
        target=self.robot._file_for(**other)
        target.write_bytes(original.read_bytes())
        before=target.read_bytes()
        with self.assertRaisesRegex(ValueError,"different workspace"):
            self.robot.results(other)
        self.assertEqual(target.read_bytes(),before)
        self.assertEqual(original.read_bytes(),before)
        self.assertTrue(self.robot.results(self.scope)["complete"])

    def test_duplicate_json_keys_are_not_last_wins_evidence(self):
        self.sample()
        path=self.robot._file_for(**self.scope)
        raw=path.read_text()
        duplicate=raw.replace('"complete":true','"complete":false,"complete":true')
        if duplicate==raw:
            duplicate=raw.replace('"complete": true','"complete": false,"complete": true')
        self.assertNotEqual(duplicate,raw)
        path.write_text(duplicate,encoding="utf-8")
        before=path.read_bytes()
        with self.assertRaisesRegex(ValueError,"cannot be read"):
            self.robot.results(self.scope)
        self.assertEqual(path.read_bytes(),before)

    def test_replaced_snapshot_same_handle_remains_historical(self):
        self._run_fake({"100":"a"},{"100":"a","200":"b"})
        self.assertTrue(self.robot.results(self.scope)["complete"])
        path=self.robot._file_for(**self.scope)
        replacement=json.loads(path.read_text())
        replacement["captured_at"]="2026-10-27T11:00:00Z"
        _atomic_json(path,replacement)
        read=self.robot.results(self.scope)
        self.assertTrue(read["last_verified"])
        self.assertFalse(read["complete"])
        self.assertEqual(read["usernames"],["b"])

    def test_worker_admission_failure_preserves_previous_scope_and_snapshot(self):
        self.sample()
        self.robot.status="paused"; self.robot.message="previous context"
        self.robot.pages_completed=7; self.robot.stop_event.set()
        self.robot.members_loaded={"followers":3,"following":4}
        before=self.robot._status()
        path=self.robot._file_for(**self.scope)
        raw=path.read_bytes()
        params={"owner":"another","account":"another-ig","expected_handle":"other.profile",
                "read_only_consent":True,"confirmation":"live-relationships:other.profile"}
        with patch("live_relationship_snapshot.ActionLease") as lease, \
             patch("live_relationship_snapshot.threading.Thread") as thread:
            held=lease.return_value.acquire.return_value
            thread.return_value.start.side_effect=RuntimeError("fixture worker denied")
            thread.return_value.is_alive.return_value=False
            with self.assertRaisesRegex(ValueError,"saved snapshots preserved"):
                self.robot.start(params)
            held.release.assert_called_once()
        self.assertEqual(self.robot._status(),before)
        self.assertTrue(self.robot.stop_event.is_set())
        self.assertEqual(path.read_bytes(),raw)

    def test_no_invalid_kind_large_page_or_cross_account_active_scan(self):
        self.sample()
        for change in ({"list":"unfollow"},{"limit":300},{"offset":-1},{"limit":True}):
            with self.subTest(change=change),self.assertRaises(ValueError):
                self.robot.results({**self.scope,**change})
        self.robot.worker=MagicMock()
        self.robot.worker.is_alive.return_value=True
        with self.assertRaises(ValueError):
            self.robot.results({"owner":"another-app-owner","account":"ig-account"})

    def test_start_requires_owner_consent_and_chrome_exclusivity(self):
        params={**self.scope,"expected_handle":"my.account",
                "read_only_consent":True,"confirmation":"live-relationships:my.account"}
        with self.assertRaises(ValueError):
            self.robot.start({**params,"read_only_consent":False})
        with self.assertRaises(ValueError):
            self.robot.start({**params,"confirmation":"audit:1"})
        with patch("live_relationship_snapshot.ActionLease") as lease:
            lease.return_value.acquire.return_value=MagicMock()
            self.actions.worker=MagicMock()
            self.actions.worker.is_alive.return_value=True
            with self.assertRaises(ValueError):
                self.robot.start(params)
            self.actions.worker=None
            self.collector.worker=MagicMock()
            self.collector.worker.is_alive.return_value=True
            with self.assertRaises(ValueError):
                self.robot.start(params)
            self.collector.worker=None
            with patch("live_relationship_snapshot.threading.Thread") as thread:
                resp=self.robot.start(params)
                self.assertEqual(resp["status"],"starting")
                self.assertFalse(resp["relationship_action"])
                self.assertTrue(thread.return_value.start.called)

    def _run_fake(self,first,second):
        browser=MagicMock()
        tab=MagicMock()
        tab.is_closed.return_value=False
        tab.url="https://www.instagram.com/"
        browser.pages=[tab]
        pw=MagicMock()
        pw.chromium.launch_persistent_context.return_value=browser
        cm=MagicMock()
        cm.__enter__.return_value=pw
        api=ModuleType("playwright.sync_api")
        api.sync_playwright=lambda:cm
        pkg=ModuleType("playwright")
        pkg.sync_api=api
        # The bulk collector now supplies stable Instagram ID→username maps.
        # Keep historic fixture names mapped to the same ID in both lists.
        allnames=sorted(set(first if isinstance(first,frozenset) else ()) |
                        set(second if isinstance(second,frozenset) else ()))
        ids={name:str(100000+i) for i,name in enumerate(allnames)}
        if isinstance(first,frozenset):
            first={ids[name]:name for name in first}
        if isinstance(second,frozenset):
            second={ids[name]:name for name in second}
        with patch.dict(sys.modules,{"playwright":pkg,"playwright.sync_api":api}), \
             patch("live_relationship_snapshot.preserve_instagram_auth_page",return_value=True), \
             patch("live_relationship_snapshot._find_verified_owner_tab",return_value=(tab,None)), \
             patch("live_relationship_snapshot.read_live_friendship_list",side_effect=[first,second]) as read:
            self.robot._run()
        return read

    def test_complete_lists_prove_negative_and_preserve_original_action_records(self):
        record=self.root/"data"/"action-journal-existing.json"
        _atomic_json(record,{"x":{"status":"review","click_intent":{"phase":"relationship_control"}}})
        read=self._run_fake(frozenset(("alice","bob","mutual")),
                            frozenset(("bob","mutual","carol")))
        self.assertEqual(read.call_count,2)
        self.assertEqual([x.args[2] for x in read.call_args_list],["followers","following"])
        self.assertEqual(self.robot.status,"complete")
        result=self.robot.results({**self.scope,"list":"not_following_back"})
        self.assertEqual(result["usernames"],["carol"])
        self.assertEqual(self.robot.results({**self.scope,"list":"fans"})["usernames"],["alice"])
        self.assertTrue(result["complete"])
        self.assertEqual(json.loads(record.read_text())["x"]["status"],"review")
        self.assertTrue(json.loads(record.read_text())["x"]["click_intent"])

    def test_renamed_account_matches_by_stable_id_without_false_nonfollowback(self):
        read=self._run_fake(
            {"100":"alice.old","200":"mutual.friend"},
            {"100":"alice.new","200":"mutual.friend","300":"new.friend"})
        self.assertEqual(read.call_count,2)
        self.assertTrue(all(c.kwargs.get("identities") is True for c in read.call_args_list))
        negatives=self.robot.results({**self.scope,"list":"not_following_back"})
        self.assertEqual(negatives["usernames"],["new.friend"])
        self.assertEqual(negatives["totals"]["fans"],0)
        self.assertEqual(negatives["totals"]["followers"],2)
        self.assertEqual(negatives["totals"]["following"],3)
        saved=json.loads(self.robot._file_for(**self.scope).read_text())
        self.assertEqual(saved["matching_method"],"stable_account_id_bulk_cursor")

    def test_failure_in_following_keeps_last_complete_historical_without_false_new_result(self):
        self.sample()
        self._run_fake(frozenset(("a","b")),RuntimeError("429 rate limited"))
        self.assertEqual(self.robot.status,"blocked")
        prior=self.robot.results({**self.scope,"list":"not_following_back"})
        self.assertEqual(prior["usernames"],["d","e"])
        self.assertFalse(prior["complete"])
        self.assertEqual(prior["captured_at"],"2026-10-27T11:00:00Z")
        self.assertIn("historical",self.robot.message.lower())

    def test_instagram_429_sets_persistent_owner_specific_cooldown(self):
        self.sample()
        self._run_fake({"100":"mutual"},
                       LiveListsRateLimited("http_429",7200))
        self.assertEqual(self.robot.status,"blocked")
        self.assertIn("No automatic retries",self.robot.message)
        self.assertGreater(self.robot._cooldown_remaining(**self.scope),7100)
        self.assertEqual(
            self.robot.results({**self.scope,"list":"not_following_back"})["usernames"],
            ["d","e"])
        params={**self.scope,"expected_handle":"my.account",
                "read_only_consent":True,
                "confirmation":"live-relationships:my.account"}
        with self.assertRaisesRegex(ValueError,"cooldown"):
            self.robot.start(params)
        # A fresh app process must respect the same saved cooldown file.
        fresh=LiveRelationships(self.collector,self.actions,
            self.root/"data",self.root/"session")
        with self.assertRaisesRegex(ValueError,"cooldown"):
            fresh.start(params)
        self.assertGreater(fresh._cooldown_remaining("app-user","other-ig"),7100)
        # Shared Chrome cannot be used to hop accounts and avoid a 429.
        self.assertGreater(fresh._cooldown_remaining("other-app-user","another-ig"),7100)
        global_record=json.loads(fresh._global_cooldown_file().read_text())
        self.assertTrue(global_record["no_automatic_retry"])
        self.assertEqual(global_record["reason"],"http_429")

    def test_successful_scan_has_minimum_repeat_spacing_without_mutation(self):
        self._run_fake({"100":"a"},{"100":"a"})
        self.assertEqual(self.robot.status,"complete")
        self.assertGreater(self.robot._cooldown_remaining(**self.scope),890)
        result=self.robot.results({**self.scope,"list":"followers"})
        self.assertEqual(result["usernames"],["a"])
        self.assertTrue(result["complete"])
        self.assertGreater(result["cooldown_seconds_remaining"],890)
        params={**self.scope,"expected_handle":"my.account",
                "read_only_consent":True,
                "confirmation":"live-relationships:my.account"}
        with self.assertRaisesRegex(ValueError,"cooldown"):
            self.robot.start(params)

    def test_owner_pause_preserves_last_complete(self):
        self.sample()
        self.robot.stop_event.set()
        self._run_fake(frozenset(("x",)),frozenset(("x",)))
        self.assertEqual(self.robot.status,"paused")
        self.assertEqual(self.robot.results({**self.scope,"list":"followers"})["usernames"],["a","b","c"])


if __name__=="__main__":
    unittest.main()
