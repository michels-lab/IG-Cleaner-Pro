"""GRANADA: durable pre-click intent prevents replay after power loss.

Fixtures are local fake Chrome pages; CI never accesses Instagram accounts.
"""
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from profile_actions import (
    ActionRobot, _preclick_no_action, _invalid_saved_action_record,
    _benign_preclick_issue, perform_visible_action, _atomic_json, _read_json)
from profile_counts_bridge import Collector
from test_profile_counts_actions import FakePage


class Interruption(BaseException):
    """Simulate abrupt power loss, not caught by ordinary Exception handlers."""


class DurableClickIntentTests(unittest.TestCase):
    def make_robot(self, base, task="unfollow", target="chosen.user"):
        root = Path(base)
        counts = Collector(root/"counts", root/"chrome")
        robot = ActionRobot(counts, root/"canonical-journal", counts.session_dir)
        robot.owner, robot.account, robot.handle = "owner.account", "ig-account", "owner.name"
        robot.task, robot.targets = task, [target]
        robot.active_batch_id = "approved-batch-123"
        return robot

    def test_malformed_present_journal_is_never_a_reusable_action(self):
        # Exact historical issue: a saved target with an unreadable prior
        # action record was advertised as untouched by cold-start history.
        # A possible earlier click can therefore never be replayed blindly.
        with tempfile.TemporaryDirectory() as directory:
            robot = self.make_robot(directory)
            malformed = ["chosen.user", "bad.intent", "nested.phase"]
            journal = {
                "chosen.user": 17,
                "bad.intent": {"status": "review", "issue": "missing_profile_info",
                               "message": "The profile does not show the state required for this action.",
                               "click_intent": "PRIVATE_INVALID_CLICK_INTENT"},
                "nested.phase": {"status": "blocked",
                                 "message": "Instagram session verification failed before the first click. No action performed.",
                                 "click_intent": {"phase": ["PRIVATE", "SECRET"]}},
                "safe.miss": {"status": "blocked",
                              "message": "Instagram session verification failed before the first click. No action performed."},
            }
            _atomic_json(robot._base(), journal)
            batch_file = robot._review_batches_file_for(robot.owner, robot.account, robot.task)
            _atomic_json(batch_file, [{
                "id": "saved-malformed-batch", "targets": malformed,
                "original_targets": [*malformed, "safe.miss", "untouched"],
                "approved_at": None, "recheck_results": {}
            }])
            journal_before, batch_before = robot._base().read_bytes(), batch_file.read_bytes()
            history = robot.attempted_history({
                "owner": robot.owner, "account": robot.account, "task": robot.task})
            self.assertTrue(set(malformed).issubset(set(history["attempted_usernames"])))
            self.assertEqual(set(history["reusable_usernames"]), {"safe.miss", "untouched"})
            self.assertFalse(_preclick_no_action(journal["bad.intent"]))
            self.assertFalse(_preclick_no_action(journal["nested.phase"]))
            with self.assertRaisesRegex(ValueError, "invalid saved action evidence"):
                robot.start({"owner": robot.owner, "account": robot.account,
                             "expected_handle": robot.handle, "task": robot.task,
                             "targets": malformed, "batch_id": "saved-malformed-batch",
                             "batch_size": 3, "confirmation": "unfollow:3",
                             "protected": [], "followers_evidence": True,
                             "gap_seconds": 10, "rest_minutes": 0})
            self.assertIsNone(robot.worker)
            self.assertEqual(journal_before, robot._base().read_bytes())
            self.assertEqual(batch_before, batch_file.read_bytes())

    def test_duplicate_action_journal_keys_block_history_and_admission(self):
        with tempfile.TemporaryDirectory() as directory:
            robot = self.make_robot(directory)
            path = robot._base()
            path.parent.mkdir(parents=True, exist_ok=True)
            request = {"owner": robot.owner, "account": robot.account, "task": robot.task,
                       "expected_handle": robot.handle, "targets": ["chosen.user"],
                       "batch_size": 1, "confirmation": "unfollow:1", "protected": [],
                       "followers_evidence": True, "gap_seconds": 10, "rest_minutes": 0}
            for raw in (
                b'{"chosen.user":{"click_intent":{"possible_click":true}},"chosen.user":{"status":"blocked"}}',
                b'{"chosen.user":{"click_intent":{"possible_click":true},"click_intent":null}}',
            ):
                path.write_bytes(raw)
                with self.assertRaisesRegex(ValueError, "Corrupted robot activity journal"):
                    robot.attempted_history(request)
                with patch("profile_actions.threading.Thread") as worker:
                    with self.assertRaisesRegex(ValueError, "Corrupted robot activity journal"):
                        robot.start(request)
                    worker.assert_not_called()
                self.assertIsNone(robot.worker)
                self.assertEqual(path.read_bytes(), raw)

    def test_shared_json_reader_rejects_nonfinite_or_unreadable_evidence(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "journal.json"
            self.assertEqual(_read_json(path, {}), {})
            for raw in (b'{"value":NaN}', b'{"value":Infinity}', b'{"value":1e999}',
                        b'{"nested":{"a":1,"a":2}}'):
                path.write_bytes(raw)
                with self.assertRaisesRegex(ValueError, "Corrupted robot activity journal"):
                    _read_json(path, {})
                self.assertEqual(path.read_bytes(), raw)
            with patch.object(Path, "read_text", side_effect=PermissionError("fixture denied")):
                with self.assertRaisesRegex(ValueError, "Corrupted robot activity journal"):
                    _read_json(path, {})
            _atomic_json(path, ["one", {"duration": 0.5}])
            self.assertEqual(_read_json(path, []), ["one", {"duration": 0.5}])

    def test_shared_json_staging_preserves_other_writer_and_prior_commit(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "journal.json"
            other = path.with_suffix(path.suffix + ".tmp")
            other.write_bytes(b"other writer")
            _atomic_json(path, {"prior": True})
            before = path.read_bytes()
            self.assertEqual(other.read_bytes(), b"other writer")
            with patch("profile_actions.os.replace", side_effect=OSError("fixture disk failure")):
                with self.assertRaises(OSError):
                    _atomic_json(path, {"replacement": True})
            with self.assertRaises(ValueError):
                _atomic_json(path, {"invalid": float("nan")})
            self.assertEqual(path.read_bytes(), before)
            self.assertEqual(other.read_bytes(), b"other writer")
            self.assertEqual(set(path.parent.iterdir()), {path, other})

    def test_familiar_no_click_issue_never_overrides_a_saved_click_intent(self):
        safe = {"status": "review", "issue": "missing_profile_info",
                "message": "The profile does not show Following."}
        for issue in ("missing_profile_info", "profile_load_timeout",
                      "pending_already_following", "pending_not_requested",
                      "mutual_before_action"):
            self.assertTrue(_benign_preclick_issue(issue, safe), issue)

        # The SAME innocuous issue text after a durable relationship click
        # is no longer a safe reason to continue to another Instagram target.
        clicked = {**safe, "click_intent": {
            "phase": "relationship_control", "task": "unfollow",
            "outcome_recorded": True}}
        for issue in ("missing_profile_info", "profile_load_timeout",
                      "pending_already_following", "pending_not_requested",
                      "mutual_before_action"):
            self.assertFalse(_benign_preclick_issue(issue, clicked), issue)
        self.assertFalse(_preclick_no_action(clicked))
        self.assertFalse(_benign_preclick_issue("pending_cancel_unverified", safe))

        # A present-but-null/malformed click intent is NEVER equivalent to an
        # absent click intent. It cannot be silently classified as reusable.
        null_intent = {**safe, "click_intent": None}
        self.assertTrue(_invalid_saved_action_record(null_intent))
        self.assertFalse(_preclick_no_action(null_intent))
        self.assertFalse(_benign_preclick_issue("missing_profile_info", null_intent))

    def test_snapshot_quarantines_invalid_evidence_without_exposing_untrusted_phases(self):
        with tempfile.TemporaryDirectory() as directory:
            robot = self.make_robot(directory)
            robot.targets = ["bad.value", "bad.phase", "bad.status", "false.terminal",
                             "good.terminal"]
            raw = {
                "bad.value": ["private", "raw", "data"],
                "bad.phase": {"status": "ok",
                              "click_intent": {"phase": {"owner_secret": "NEVER_EXPORT"}}},
                "bad.status": {"status": ["unhashable"], "issue": "private_issue"},
                "false.terminal": {"status": "ok",
                                   "click_intent": {"phase": "unfollow_menu",
                                                    "outcome_recorded": False}},
                "good.terminal": {"status": "already_not_following",
                                  "message": "Already not following: verified"}
            }
            _atomic_json(robot._base(), raw)
            before = robot._base().read_bytes()
            snap = robot.snapshot()
            self.assertEqual(snap["errors"], 4)
            self.assertEqual(snap["already_not_following"], 1)
            self.assertEqual(snap["successful"], 0)
            self.assertEqual(snap["issue_count"], 4)
            self.assertTrue({"bad.value", "bad.phase", "bad.status", "false.terminal"}.issubset(
                set(snap["attempted_usernames"])))
            self.assertEqual([row["status"] for row in snap["rows"]],
                             ["review", "review", "review", "review", "already_not_following"])
            self.assertTrue(all(issue["issue"] == "invalid_saved_action_evidence"
                                and issue["click_phase"] == "" for issue in snap["issues"]))
            serialized = json.dumps(snap)
            self.assertNotIn("NEVER_EXPORT", serialized)
            self.assertNotIn("private_issue", serialized)
            self.assertEqual(robot._base().read_bytes(), before)

    def test_missing_journal_profile_and_proven_preclick_remain_recoverable(self):
        with tempfile.TemporaryDirectory() as directory:
            robot = self.make_robot(directory)
            report = {"status": "blocked",
                      "message": "Instagram session verification failed before the first click. No action performed."}
            _atomic_json(robot._base(), {"safe.miss": report})
            batch_file = robot._review_batches_file_for(robot.owner, robot.account, robot.task)
            _atomic_json(batch_file, [{
                "id": "safe-known", "targets": ["safe.miss", "not.recorded"],
                "original_targets": ["safe.miss", "not.recorded"], "approved_at": None
            }])
            history = robot.attempted_history({
                "owner": robot.owner, "account": robot.account, "task": robot.task})
            self.assertEqual(set(history["reusable_usernames"]),
                             {"safe.miss", "not.recorded"})
            self.assertNotIn("safe.miss", history["attempted_usernames"])
            self.assertTrue(_preclick_no_action(report))

    def test_cold_start_reusable_history_excludes_manual_chrome_visits(self):
        """Do not re-offer manually inspected usernames from archived cohorts."""
        with tempfile.TemporaryDirectory() as directory:
            robot = self.make_robot(directory)
            owner, account, task = robot.owner, robot.account, robot.task
            safe_no_click = {
                "status": "blocked",
                "message": "Instagram session verification failed before the first click. No action performed.",
            }
            journal = robot._base_for(owner, account, task)
            _atomic_json(journal, {
                "opened.manually": safe_no_click,
                "safe.miss": safe_no_click,
                "possible.click": {
                    "status": "review",
                    "click_intent": {"phase": "relationship_control"},
                },
            })
            cohorts = robot._review_batches_file_for(owner, account, task)
            _atomic_json(cohorts, [{
                "id": "saved-archive", "targets": ["opened.manually", "possible.click"],
                "original_targets": ["opened.manually", "safe.miss",
                                     "untouched", "possible.click", "other.manual",
                                     None, [], {"unknown": "value"}, "@not.valid",
                                     "UPPER.USER"],
                "approved_at": None, "deferred_at": "2026-11-09T22:00:00Z",
                "recheck_results": {},
            }])
            manual = robot._manual_review_visits_file_for(owner, account, task)
            _atomic_json(manual, {
                "opened.manually": {
                    "source": "owner_selected_manual_readonly_review",
                    "state": "navigation_requested_not_relationship_action",
                },
                "other.manual": {
                    "source": "owner_selected_manual_readonly_review",
                    "state": "navigation_requested_not_relationship_action",
                },
            })
            saved = [(p, p.read_bytes()) for p in (journal, cohorts, manual)]
            current = robot.attempted_history({
                "owner": owner, "account": account, "task": task})
            self.assertEqual(set(current["reusable_usernames"]), {"safe.miss", "untouched"})
            self.assertTrue(all(isinstance(name, str) for name in
                                current["reusable_usernames"]))
            self.assertIn("opened.manually", current["visited_usernames"])
            self.assertIn("other.manual", current["visited_usernames"])
            self.assertIn("possible.click", current["attempted_usernames"])
            self.assertNotIn("opened.manually", current["reusable_usernames"])
            self.assertNotIn("other.manual", current["reusable_usernames"])

            # The same literal handle in a DIFFERENT Instagram account is
            # independent. Account B cannot inherit account A's visit marks.
            second = "ig-second-account"
            _atomic_json(robot._review_batches_file_for(owner, second, task), [{
                "id": "batch-B", "targets": ["opened.manually"],
                "original_targets": ["opened.manually", "untouched"],
                "approved_at": None, "recheck_results": {},
            }])
            other = robot.attempted_history({
                "owner": owner, "account": second, "task": task})
            self.assertEqual(set(other["reusable_usernames"]),
                             {"opened.manually", "untouched"})
            self.assertNotIn("opened.manually", other["visited_usernames"])
            # A cancel Pending visit must NOT hide an independent Unfollow
            # task's original unvisited targets within the same account.
            other_task = "cancel"
            _atomic_json(robot._review_batches_file_for(owner, account, other_task), [{
                "id": "batch-cancel", "targets": ["opened.manually"],
                "original_targets": ["opened.manually"],
                "approved_at": None, "recheck_results": {},
            }])
            independent = robot.attempted_history({
                "owner": owner, "account": account, "task": other_task})
            self.assertEqual(independent["reusable_usernames"], ["opened.manually"])
            for p, before in saved:
                self.assertEqual(p.read_bytes(), before,
                    "Read-only reusable discovery must preserve original manual and action WAL.")

    def test_current_and_archived_review_distinguish_manual_open_from_action(self):
        """Manual navigation is visible after restart but NEVER green/approved."""
        with tempfile.TemporaryDirectory() as directory:
            robot = self.make_robot(directory)
            owner, account, task = robot.owner, robot.account, robot.task
            batches = robot._review_batches_file_for(owner, account, task)
            journal = robot._base_for(owner, account, task)
            manual = robot._manual_review_visits_file_for(owner, account, task)
            _atomic_json(batches, [{
                "id": "deferred", "targets": ["opened.archive", "archive.unvisited"],
                "deferred_at": "2026-11-09T22:00:00Z", "approved_at": None
            }, {
                "id": "current", "targets": [
                    "opened.now", "never.opened", "uncertain.click"],
                "approved_at": None, "recheck_results": {},
            }])
            _atomic_json(journal, {
                "uncertain.click": {
                    "status": "review", "click_intent": {
                        "phase": "relationship_control"
                    }
                }
            })
            _atomic_json(manual, {
                "opened.now": {"state": "navigation_requested_not_relationship_action"},
                "opened.archive": {"state": "navigation_requested_not_relationship_action"},
            })
            before = [(p, p.read_bytes()) for p in (batches, journal, manual)]
            req = {"owner": owner, "account": account, "task": task}
            active = robot.batch_review(req)["batch"]
            self.assertEqual(active["id"], "current")
            self.assertEqual(active["action_results"]["opened.now"]["status"], "pending")
            self.assertTrue(active["action_results"]["opened.now"]["manual_review_requested"])
            self.assertFalse(active["action_results"]["opened.now"]["possible_click"])
            self.assertFalse(active["action_results"]["never.opened"]["manual_review_requested"])
            self.assertEqual(active["action_results"]["never.opened"]["status"], "pending")
            self.assertFalse(active["action_results"]["uncertain.click"]["manual_review_requested"])
            self.assertTrue(active["action_results"]["uncertain.click"]["possible_click"])
            archived = robot.deferred_batch_details({**req, "batch_id": "deferred"})
            self.assertTrue(archived["read_only"])
            self.assertTrue(archived["action_results"]["opened.archive"]["manual_review_requested"])
            self.assertEqual(archived["action_results"]["opened.archive"]["status"], "pending")
            self.assertFalse(archived["action_results"]["archive.unvisited"]["manual_review_requested"])

            # Another Instagram account may have the same username. Its
            # manual status is absent; the saved record is not cross-account.
            second = "ig-sibling"
            _atomic_json(robot._review_batches_file_for(owner, second, task), [{
                "id": "other", "targets": ["opened.now"], "approved_at": None,
                "recheck_results": {}
            }])
            sibling = robot.batch_review({
                "owner": owner, "account": second, "task": task})["batch"]
            self.assertFalse(sibling["action_results"]["opened.now"]["manual_review_requested"])
            for path, bytes_before in before:
                self.assertEqual(path.read_bytes(), bytes_before,
                                 "Review must remain read-only, never change action WAL.")

    def test_power_loss_after_intent_before_first_click_survives_restart(self):
        with tempfile.TemporaryDirectory() as directory:
            robot = self.make_robot(directory)
            target = "chosen.user"
            journal, path = robot._journal(), robot._base()
            page = FakePage("unfollow", target=target)
            def power_lost(phase):
                robot._persist_action_click_intent(journal, path, target, phase)
                raise Interruption("power cut immediately after durable write")
            with patch("profile_actions.challenge_detected", return_value=False), \
                 patch("profile_actions.signed_in_handle", return_value="owner.name"):
                with self.assertRaises(Interruption):
                    perform_visible_action(page,target,"unfollow","owner.name",
                                           use_reference_transport=False, on_pre_click=power_lost)
            self.assertEqual(page.header.clicker.clicked, 0)
            self.assertEqual(page.menu.clicker.clicked, 0)
            cold = self.make_robot(directory)
            persisted = cold._journal()[target]
            self.assertEqual(persisted["status"],"review")
            self.assertEqual(persisted["issue"],"interrupted_action_uncertain")
            self.assertEqual(persisted["click_intent"]["phase"],"relationship_control")
            self.assertFalse(_preclick_no_action(persisted))
            history = cold.attempted_history({
                "owner":"owner.account","account":"ig-account","task":"unfollow"})
            self.assertIn(target, history["attempted_usernames"])
            # No cold restart may manufacture a new approved batch for a
            # possibly-clicked target even when the original Chrome is gone.
            with self.assertRaisesRegex(ValueError,"previously opened/reviewed"):
                cold.start({"owner":"owner.account","account":"ig-account",
                            "expected_handle":"owner.name","task":"unfollow",
                            "targets":[target],"batch_size":1,"protected":[],
                            "gap_seconds":10,"rest_minutes":0,
                            "followers_evidence":True,"confirmation":"unfollow:1"})

    def test_all_real_unfollow_phases_are_saved_before_each_click(self):
        with tempfile.TemporaryDirectory() as directory:
            target = "private.profile"
            robot = self.make_robot(directory, target=target)
            journal,path = robot._journal(),robot._base()
            page = FakePage("unfollow", target=target, private=True)
            phases = []
            def before_click(phase):
                counts = (page.header.clicker.clicked,page.menu.clicker.clicked,
                          page.dialog.clicker.clicked)
                phases.append((phase,counts))
                robot._persist_action_click_intent(journal,path,target,phase)
                self.assertEqual(json.loads(path.read_text())[target]
                                 ["click_intent"]["phase"],phase)
            with patch("profile_actions.challenge_detected",return_value=False), \
                 patch("profile_actions.signed_in_handle",return_value="owner.name"):
                status,_ = perform_visible_action(page,target,"unfollow",
                                                  "owner.name",use_reference_transport=False, on_pre_click=before_click)
            self.assertEqual(status,"ok")
            self.assertEqual(phases, [
                ("relationship_control",(0,0,0)),
                ("unfollow_menu",(1,0,0)),
                ("private_unfollow_confirmation",(1,1,0)),
            ])
            self.assertEqual(journal[target]["click_intent"]["phases"],
                             ["relationship_control","unfollow_menu",
                              "private_unfollow_confirmation"])

    def test_cancel_confirmation_stages_and_duplicate_phase_fails_closed(self):
        with tempfile.TemporaryDirectory() as directory:
            target="requested.profile"
            robot=self.make_robot(directory,task="cancel",target=target)
            journal,path=robot._journal(),robot._base()
            page=FakePage("cancel",target=target)
            phases=[]
            def save(phase):
                phases.append(phase)
                robot._persist_action_click_intent(journal,path,target,phase)
            with patch("profile_actions.challenge_detected",return_value=False), \
                 patch("profile_actions.signed_in_handle",return_value="owner.name"):
                status,_=perform_visible_action(page,target,"cancel","owner.name",
                                                use_reference_transport=False, on_pre_click=save)
            self.assertEqual(status,"ok")
            self.assertEqual(phases,["relationship_control","cancel_request_confirmation"])
            self.assertEqual(journal[target]["click_intent"]["phases"],phases)
            before=path.read_bytes()
            with self.assertRaisesRegex(ValueError,"already armed"):
                robot._persist_action_click_intent(journal,path,target,"relationship_control")
            self.assertEqual(before,path.read_bytes())

    def test_power_loss_after_final_unfollow_click_preserves_last_armed_phase(self):
        with tempfile.TemporaryDirectory() as directory:
            robot=self.make_robot(directory,target="private.profile")
            target="private.profile"
            journal,path=robot._journal(),robot._base()
            page=FakePage("unfollow",target=target)
            def crash_after_menu_click():
                page.choose_unfollow()
                raise Interruption("Windows died after menu click but before verification")
            page.menu.clicker.callback=crash_after_menu_click
            with patch("profile_actions.challenge_detected",return_value=False), \
                 patch("profile_actions.signed_in_handle",return_value="owner.name"):
                with self.assertRaises(Interruption):
                    perform_visible_action(page,target,"unfollow","owner.name",
                        use_reference_transport=False, on_pre_click=lambda phase:
                            robot._persist_action_click_intent(journal,path,target,phase))
            self.assertEqual(page.header.clicker.clicked,1)
            self.assertEqual(page.menu.clicker.clicked,1)
            cold=self.make_robot(directory,target=target)
            persisted=cold._journal()[target]
            self.assertEqual(persisted["status"],"review")
            self.assertEqual(persisted["click_intent"]["phase"],"unfollow_menu")
            self.assertEqual(persisted["click_intent"]["phases"],
                             ["relationship_control","unfollow_menu"])
            self.assertNotIn("outcome_recorded",persisted["click_intent"])
            self.assertFalse(_preclick_no_action(persisted))

    def test_real_worker_threads_write_ahead_callback_before_simulated_crash(self):
        # Exercise ActionRobot._run itself. No real browser/Instagram contacted.
        import types
        from unittest.mock import MagicMock
        class Tab:
            def __init__(self):
                self.url="https://www.instagram.com/"
                self.closed=False
            def goto(self,url,**_): self.url=url
            def bring_to_front(self): pass
            def is_closed(self): return self.closed
            def close(self): self.closed=True
            def locator(self,_):
                return types.SimpleNamespace(count=lambda:0)
        class Browser:
            def __init__(self):self.pages=[Tab()]
            def new_page(self):
                p=Tab()
                self.pages.append(p)
                return p
            def close(self):
                for p in self.pages:p.close()
        with tempfile.TemporaryDirectory() as directory:
            robot=self.make_robot(directory,task="cancel",target="pending.profile")
            browser=Browser()
            robot.rest_minutes,robot.min_delay_seconds=0,0
            invoked=[]
            def simulated_crash(page,username,task,expected,can_act,**kwargs):
                self.assertEqual((username,task),("pending.profile","cancel"))
                self.assertEqual(len(browser.pages),2)
                kwargs["on_pre_click"]("relationship_control")
                invoked.append("journal_before_click")
                raise Interruption("simulated sudden process loss")
            fake_playwright=types.SimpleNamespace(chromium=types.SimpleNamespace(
                launch_persistent_context=lambda **kwargs:browser))
            ctx=MagicMock()
            ctx.__enter__.return_value=fake_playwright
            with patch.dict(sys.modules,{
                "playwright":types.ModuleType("playwright"),
                "playwright.sync_api":types.SimpleNamespace(sync_playwright=lambda:ctx)}), \
                patch("profile_actions.preserve_instagram_auth_page",return_value=True), \
                patch("profile_actions.challenge_detected",return_value=False), \
                patch("profile_actions.signed_in_handle",return_value="owner.name"), \
                patch("profile_actions.wait_required",return_value=0), \
                patch("profile_actions.batch_wait",return_value=0), \
                patch("profile_actions.perform_visible_action",side_effect=simulated_crash):
                with self.assertRaises(Interruption):
                    robot._run()
            self.assertEqual(invoked,["journal_before_click"])
            self.assertTrue(all(p.closed for p in browser.pages))
            cold=self.make_robot(directory,task="cancel",target="pending.profile")
            saved=cold._journal()["pending.profile"]
            self.assertEqual(saved["issue"],"interrupted_action_uncertain")
            self.assertEqual(saved["click_intent"]["phase"],"relationship_control")
            self.assertFalse(_preclick_no_action(saved))

    def test_proven_no_click_does_not_create_false_intent(self):
        with tempfile.TemporaryDirectory() as directory:
            robot=self.make_robot(directory,task="cancel")
            page=FakePage("cancel")
            page.header.label="Follow"
            with patch("profile_actions.challenge_detected",return_value=False), \
                 patch("profile_actions.signed_in_handle",return_value="owner.name"), \
                 patch("profile_actions.ACTION_CONTROL_WAIT_MS",30), \
                 patch("profile_actions.CANCEL_NO_REQUEST_MIN_WAIT_MS",0):
                status,_=perform_visible_action(
                    page,"target.user","cancel","owner.name",
                    use_reference_transport=False, on_pre_click=lambda phase:self.fail("No click intent permitted"))
            self.assertEqual(status,"already_not_requested")
            self.assertFalse(robot._base().exists())

    def test_disk_write_failure_prohibits_any_relationship_click(self):
        with tempfile.TemporaryDirectory() as directory:
            robot=self.make_robot(directory)
            target="chosen.user"
            journal,path=robot._journal(),robot._base()
            page=FakePage("unfollow",target=target)
            def refuse(phase):
                with patch("profile_actions._atomic_json",side_effect=OSError("disk full")):
                    robot._persist_action_click_intent(journal,path,target,phase)
            with patch("profile_actions.challenge_detected",return_value=False), \
                 patch("profile_actions.signed_in_handle",return_value="owner.name"):
                with self.assertRaisesRegex(OSError,"disk full"):
                    perform_visible_action(page,target,"unfollow","owner.name",
                                           use_reference_transport=False, on_pre_click=refuse)
            self.assertEqual(page.header.clicker.clicked,0)
            self.assertFalse(path.exists())
            self.assertEqual(journal,{})

    def test_previous_safe_failure_remains_in_attempt_history_without_overwriting(self):
        with tempfile.TemporaryDirectory() as directory:
            robot=self.make_robot(directory,task="cancel")
            target="chosen.user"
            journal,path=robot._journal(),robot._base()
            previous={"status":"blocked",
                      "message":"The active Instagram account cannot be verified. No action was performed."}
            journal[target]=previous
            _atomic_json(path,journal)
            record=robot._persist_action_click_intent(
                journal,path,target,"relationship_control")
            self.assertEqual(record["attempt_history"],[previous])
            self.assertFalse(_preclick_no_action(record))
            self.assertEqual(record["click_intent"]["batch_id"],"approved-batch-123")

if __name__=="__main__":
    unittest.main()
