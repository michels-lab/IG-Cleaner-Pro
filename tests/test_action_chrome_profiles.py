"""GRANADA: legacy single-lane robot must never inherit a prior IG account's Chrome.

Real production build_server/ActionRobot code, mocked only for Chrome startup
and relationship operations. No Instagram network traffic or account clicks.
"""
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from unittest.mock import MagicMock, patch
import sys
import threading
import types
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

from action_chrome_profiles import ActionChromeProfiles
from profile_actions import ActionRobot
from profile_counts_bridge import Collector, build_server


OWNER = "u_owner_42"
A = "ig_real_1234567"
B = "ig_secondary_1234567"


class FakeLease:
    def acquire(self):
        return self

    def release(self):
        pass


def request(account, handle, target):
    return {
        "owner": OWNER, "account": account,
        "expected_handle": handle, "task": "cancel",
        "targets": [target], "protected": [], "batch_size": 1,
        "gap_seconds": 10, "rest_minutes": 0, "confirmation": "cancel:1",
    }


def redirect_directory(link, target):
    """Use actual NTFS junctions on Windows (no symlink privilege required)."""
    link.parent.mkdir(parents=True, exist_ok=True)
    if sys.platform == "win32":
        subprocess.run(["cmd.exe", "/d", "/c", "mklink", "/J", str(link), str(target)],
                       check=True, capture_output=True)
    else:
        link.symlink_to(target, target_is_directory=True)


class NativeWindowPathAdmissionTests(unittest.TestCase):
    def test_native_browser_and_ui_parent_cannot_redirect_to_unrelated_storage(self):
        import windows_workspace_picker as picker
        for relative, root_kind in (
                ("workspace-browser", "home"), ("workspace-browser-secondary", "home"),
                ("instagram-browser", "legacy"), ("instagram-browser-secondary", "legacy"),
                ("second-window", "home")):
            with self.subTest(relative=relative), TemporaryDirectory() as tmp:
                root = Path(tmp)
                home, legacy = root / "app", root / "legacy"
                foreign = root / "foreign"
                foreign.mkdir()
                marker = foreign / "IG-Cleaner-Pro.html"
                marker.write_bytes(b"foreign UI and private history")
                redirect_directory((home if root_kind == "home" else legacy) / relative,
                                   foreign)
                with self.assertRaisesRegex(ValueError, "redirected or invalid"):
                    picker.validate_workspace_paths(home, legacy)
                self.assertEqual(marker.read_bytes(), b"foreign UI and private history")
                self.assertEqual(list(foreign.iterdir()), [marker])

    def test_native_ui_cannot_alias_an_unrelated_file_by_hard_link(self):
        import os
        import windows_workspace_picker as picker
        for slot in ("primary", "secondary"):
            with self.subTest(slot=slot), TemporaryDirectory() as tmp:
                root = Path(tmp)
                home, legacy = root / "app", root / "legacy"
                foreign = root / "foreign.html"
                foreign.write_bytes(b"preserve unrelated data")
                page = picker.ui_document_path(home, slot)
                page.parent.mkdir(parents=True)
                os.link(foreign, page)
                with self.assertRaisesRegex(ValueError, "redirected or invalid"):
                    picker.validate_workspace_paths(home, legacy)
                self.assertEqual(page.read_bytes(), b"preserve unrelated data")
                self.assertEqual(foreign.read_bytes(), page.read_bytes())

    def test_native_allows_whole_root_relocation_without_touching_private_children(self):
        import windows_workspace_picker as picker
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            home, legacy = root / "app", root / "legacy"
            actual_home, actual_legacy = root / "actual-app", root / "actual-legacy"
            actual_home.mkdir()
            actual_legacy.mkdir()
            redirect_directory(home, actual_home)
            redirect_directory(legacy, actual_legacy)
            primary = picker.chrome_workspace_path(home, "primary")
            primary.mkdir()
            marker = primary / "History"
            marker.write_bytes(b"owner history")
            picker.validate_workspace_paths(home, legacy)
            self.assertEqual(marker.read_bytes(), b"owner history")
            self.assertFalse(picker.chrome_workspace_path(home, "secondary").exists())
            self.assertFalse(picker.instagram_robot_session_path(legacy, "secondary").exists())

    def test_normal_native_launcher_rejects_foreign_ui_before_controller_or_copy(self):
        import ig_cleaner_desktop as native
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            home, foreign = root / "app", root / "foreign"
            foreign.mkdir()
            marker = foreign / native.BUNDLED_HTML
            marker.write_bytes(b"do not overwrite")
            redirect_directory(home / "second-window", foreign)
            with (patch.object(native.Path, "home", return_value=root / "user-home"),
                  patch.object(native, "app_home", return_value=home),
                  patch.object(native, "bundled_html", return_value=root / "bundle.html"),
                  patch.object(native, "acquire_single_instance", return_value="fixture-slot"),
                  patch.object(native, "release_single_instance") as release,
                  patch.object(native, "prepare_html") as prepare,
                  patch.object(native, "chrome_path") as chrome,
                  patch.object(native, "build_server") as server,
                  patch.object(native.subprocess, "Popen") as spawn,
                  patch.object(native, "alert") as alert):
                self.assertEqual(native.main(["--workspace", "secondary"]), 1)
                release.assert_called_once_with("fixture-slot")
                for call in (prepare, chrome, server, spawn):
                    call.assert_not_called()
                alert.assert_called_once()
                self.assertIn("Stage: workspace_paths", alert.call_args.args[0])
            self.assertEqual(marker.read_bytes(), b"do not overwrite")
            self.assertTrue((home / "second-window").exists())


class ActionChromeAccountIsolationTests(unittest.TestCase):
    def test_profile_root_and_account_alias_rejected_in_both_resolvers(self):
        from dual_chrome_sessions import DualChromeSessions
        for factory in (ActionChromeProfiles, DualChromeSessions):
            for level in ("root", "account"):
                with self.subTest(factory=factory.__name__, level=level), TemporaryDirectory() as tmp:
                    root = Path(tmp)
                    private = root / "private"
                    private.mkdir()
                    chooser = factory(private / "legacy")
                    foreign = root / "foreign"
                    foreign.mkdir()
                    sentinel = foreign / "private-cookie"
                    sentinel.write_bytes(b"untouched")
                    chosen = chooser.directory(OWNER, A)
                    link = chooser.root if level == "root" else chosen
                    redirect_directory(link, foreign)
                    with self.assertRaisesRegex(ValueError, "redirected or invalid"):
                        chooser.directory(OWNER, A)
                    self.assertEqual(sentinel.read_bytes(), b"untouched")
                    self.assertTrue(link.exists())

    def test_regular_file_in_account_path_is_not_a_profile(self):
        from dual_chrome_sessions import DualChromeSessions
        with TemporaryDirectory() as tmp:
            for factory in (ActionChromeProfiles, DualChromeSessions):
                chooser = factory(Path(tmp) / "legacy")
                chosen = chooser.directory(OWNER, A)
                chosen.parent.mkdir(parents=True, exist_ok=True)
                chosen.write_bytes(b"preserve")
                with self.assertRaisesRegex(ValueError, "redirected or invalid"):
                    chooser.directory(OWNER, A)
                self.assertEqual(chosen.read_bytes(), b"preserve")

    def test_rejected_second_profile_cannot_partially_admit_manual_or_supervised_pair(self):
        from dual_chrome_sessions import DualChromeSessions
        from dual_robot_lanes import DualRobotLanes
        with TemporaryDirectory() as tmp:
            calls = []
            sessions = DualChromeSessions(tmp, chrome_locator=lambda: Path("chrome.exe"),
                                          launcher=lambda argv: calls.append(argv))
            supervisor = DualRobotLanes(sessions, runner=lambda *args: calls.append(args))
            pair = {"owner": OWNER,
                    "primary": {"account": A, "expected_handle": "first.person"},
                    "secondary": {"account": B, "expected_handle": "second.person"},
                    "read_only_consent": True}
            first = sessions.directory(OWNER, A)
            second = sessions.directory(OWNER, B)
            foreign = Path(tmp) / "foreign"
            foreign.mkdir()
            redirect_directory(second, foreign)
            with self.assertRaisesRegex(ValueError, "redirected or invalid"):
                sessions.open_pair({**pair, "confirmation": "dual-chrome:" + A + ":" + B})
            with self.assertRaisesRegex(ValueError, "redirected or invalid"):
                supervisor.start_pair({**pair, "acknowledge_no_actions": True,
                                       "confirmation": "dual-robots:" + A + ":" + B})
            self.assertIsNone(supervisor.owner)
            self.assertEqual(supervisor.lanes, {})
            self.assertEqual(calls, [])
            self.assertFalse(first.exists())

    def test_redirect_after_configuration_blocks_launch_without_mutating_history(self):
        from dual_chrome_sessions import DualChromeSessions
        from dual_action_workspaces import DualActionWorkspaces
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            collector = Collector(root / "journal", root / "legacy")
            legacy = ActionRobot(collector, collector.data_dir, collector.session_dir)
            sessions = DualChromeSessions(root / "browser")
            manager = DualActionWorkspaces(sessions, collector, collector.data_dir, legacy)
            pair = {"owner": OWNER,
                    "primary": {"account": A, "expected_handle": "first.person"},
                    "secondary": {"account": B, "expected_handle": "second.person"},
                    "read_only_consent": True, "acknowledge_serial_actions": True,
                    "confirmation": "dual-action-workspaces:" + A + ":" + B}
            try:
                manager.configure(pair)
                robot = manager.workspaces[A]["robot"]
                binding = manager._binding_file(OWNER)
                before = binding.read_bytes()
                foreign = root / "foreign"
                foreign.mkdir()
                redirect_directory(sessions.directory(OWNER, A), foreign)
                with patch.object(robot, "start") as start, patch.object(robot, "open_profile") as open_profile:
                    with self.assertRaisesRegex(ValueError, "redirected or invalid"):
                        manager.start_one({"owner": OWNER, "account": A,
                            "action": request(A, "first.person", "test.target"),
                            "confirmation": "action-workspace-start:" + OWNER + ":" + A + ":cancel"})
                    with self.assertRaisesRegex(ValueError, "redirected or invalid"):
                        manager.open_review_one({"owner": OWNER, "account": A, "task": "cancel",
                            "username": "test.target",
                            "confirmation": "action-workspace-review:" + OWNER + ":" + A + ":test.target"})
                    start.assert_not_called()
                    open_profile.assert_not_called()
                self.assertEqual(binding.read_bytes(), before)
                self.assertEqual(list(foreign.iterdir()), [])
                self.assertFalse(sessions.directory(OWNER, B).exists())
            finally:
                manager.shutdown()

    def test_directories_are_stable_separate_and_no_legacy_cookie_migration(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            legacy = root / "legacy-instagram-chrome"
            legacy.mkdir()
            (legacy / "old-owner-cookie-sentinel").write_text("KEEP PRIVATE")
            chooser = ActionChromeProfiles(legacy)
            first = chooser.directory(OWNER, A)
            second = chooser.directory(OWNER, B)
            self.assertNotEqual(first, second)
            self.assertNotEqual(first, legacy)
            self.assertNotEqual(second, legacy)
            self.assertEqual(first, ActionChromeProfiles(legacy).directory(OWNER, A))
            self.assertNotEqual(first, chooser.directory("u_different_42", A))
            self.assertFalse(first.exists(), "No automatic login or cookie migration.")
            self.assertFalse(second.exists())
            self.assertEqual((legacy / "old-owner-cookie-sentinel").read_text(),
                             "KEEP PRIVATE")
            self.assertFalse(first.is_relative_to((root / "exportable-data").resolve()))
            for invalid in [("", A), (OWNER, ""), ("../owner", "ig\x00malformed"),
                            ("x" * 201, A), (OWNER, "x" * 121)]:
                with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                    chooser.directory(*invalid)

    def test_production_bridge_resolves_per_account_and_keeps_manual_chrome_separate(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            counts = Collector(root / "exportable-counts", root / "legacy-chrome")
            server = build_server(counts, "test-token", 0)
            try:
                robot = server.actions
                folder_a = robot._browser_session_for(OWNER, A)
                folder_b = robot._browser_session_for(OWNER, B)
                self.assertNotEqual(folder_a, folder_b)
                self.assertNotEqual(folder_a, counts.session_dir.resolve())
                self.assertNotEqual(folder_b, counts.session_dir.resolve())
                self.assertNotEqual(folder_a, server.dual_chrome_sessions.directory(OWNER, A))
                self.assertFalse(folder_a.is_relative_to(counts.data_dir.resolve()))
                self.assertFalse(folder_b.is_relative_to(counts.data_dir.resolve()))
                self.assertFalse(folder_a.exists())
                self.assertFalse(folder_b.exists())
                self.assertEqual(robot._base_for(OWNER,A,"cancel").parent,
                                 counts.data_dir)
                self.assertNotEqual(robot._base_for(OWNER,A,"cancel"),
                                    robot._base_for(OWNER,B,"cancel"))
                self.assertNotEqual(folder_a,
                                    server.dual_action_workspaces.sessions.directory(OWNER,A))
            finally:
                server.server_close()

    def test_saved_account_switch_reuses_correct_chrome_without_touching_prior_login(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            counts = Collector(root / "journal", root / "legacy-chrome")
            sessions = ActionChromeProfiles(counts.session_dir)
            robot = ActionRobot(
                counts, counts.data_dir, counts.session_dir,
                session_for_scope=sessions.directory,
                lease_factory=lambda *_args: FakeLease())
            a = request(A, "realmichelduarte", "alpha.target")
            b = request(B, "micheltheog", "beta.target")
            folder_a, folder_b = sessions.directory(OWNER,A), sessions.directory(OWNER,B)
            with patch("profile_actions.threading.Thread") as worker:
                worker.return_value.is_alive.return_value = False
                robot.start(a)
                self.assertEqual(robot.session_dir,folder_a)
                self.assertEqual(robot.owner,OWNER)
                self.assertEqual(robot.account,A)
                self.assertEqual(robot.handle,"realmichelduarte")
                folder_a.mkdir(parents=True)
                (folder_a / "logged-in-as-A").write_text("A private cookie sentinel")
                robot.start(b)
                self.assertEqual(robot.session_dir,folder_b)
                self.assertEqual(robot.handle,"micheltheog")
                self.assertFalse(folder_b.exists())
                self.assertTrue((folder_a / "logged-in-as-A").exists())
                self.assertNotIn("alpha.target",robot.targets)
                self.assertNotIn("beta.target",robot.attempted_history(a)["visited_usernames"])
                self.assertEqual(len(robot._review_batches(OWNER,A,"cancel")),1)
                self.assertEqual(len(robot._review_batches(OWNER,B,"cancel")),1)
                saved_a=robot._review_batches(OWNER,A,"cancel")[0]
                robot.start({**a,"batch_id":saved_a["id"]})
                self.assertEqual(robot.session_dir,folder_a)
                self.assertTrue((folder_a / "logged-in-as-A").exists())
                self.assertEqual(robot.account,A)
                self.assertEqual(worker.return_value.start.call_count,3)
            restarted = ActionRobot(
                counts, counts.data_dir, counts.session_dir,
                session_for_scope=sessions.directory)
            self.assertEqual(restarted._browser_session_for(OWNER,A),folder_a)
            self.assertEqual(restarted._browser_session_for(OWNER,B),folder_b)
            self.assertEqual(restarted.owner,"")
            self.assertEqual(restarted.session_dir,counts.session_dir)

    def test_readonly_manual_profile_after_app_restart_uses_exact_account_chrome(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            counts=Collector(root/"journal",root/"legacy-chrome")
            sessions=ActionChromeProfiles(counts.session_dir)
            robot=ActionRobot(counts,counts.data_dir,counts.session_dir,
                              session_for_scope=sessions.directory)
            chrome=root/"chrome.exe"
            chrome.write_text("fake executable")
            with patch("profile_actions.shutil.which",return_value=str(chrome)), \
                 patch("profile_actions.subprocess.Popen") as launch:
                for account in (A,B,A):
                    result=robot.open_profile({"owner":OWNER,"account":account,
                        "task":"cancel","username":"some.target"})
                    self.assertFalse(result["relationship_action"])
                    argv=launch.call_args.args[0]
                    self.assertIn("--user-data-dir="+str(sessions.directory(OWNER,account)),
                                  argv)
                    self.assertNotIn("--user-data-dir="+str(counts.session_dir),argv)
                self.assertEqual(launch.call_count,3)
            robot.owner,robot.account,robot.task=OWNER,A,"cancel"
            robot.worker=MagicMock()
            robot.worker.is_alive.return_value=True
            with self.assertRaisesRegex(ValueError,"Another Instagram account"):
                robot.open_profile({"owner":OWNER,"account":B,
                                    "task":"cancel","username":"some.target"})

    def test_manual_review_navigation_is_durable_no_repeat_without_action_click(self):
        """Manual Chrome-open must not silently become a fresh robot target."""
        from profile_actions import _atomic_json, _read_json
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            collector = Collector(root / "journal", root / "legacy-chrome")
            sessions = ActionChromeProfiles(collector.session_dir)
            robot = ActionRobot(
                collector, collector.data_dir, collector.session_dir,
                session_for_scope=sessions.directory,
                lease_factory=lambda *_args: FakeLease())
            action_wal = robot._base_for(OWNER, A, "cancel")
            _atomic_json(action_wal, {})
            action_before = action_wal.read_bytes()
            manual_a = robot._manual_review_visits_file_for(OWNER, A, "cancel")
            manual_b = robot._manual_review_visits_file_for(OWNER, B, "cancel")
            manual_other_task = robot._manual_review_visits_file_for(OWNER, A, "unfollow")
            self.assertFalse(manual_a.exists())
            chrome = root / "chrome.exe"
            chrome.write_text("mock executable")

            with patch("profile_actions.shutil.which", return_value=str(chrome)):
                with patch("profile_actions.subprocess.Popen") as spawned:
                    opened = robot.open_profile({
                        "owner": OWNER, "account": A,
                        "task": "cancel", "username": "opened.manually"})
                    self.assertFalse(opened["relationship_action"])
                    spawned.assert_called_once()
                    manual = _read_json(manual_a, {})
                    self.assertEqual(set(manual), {"opened.manually"})
                    self.assertEqual(manual["opened.manually"]["source"],
                                     "owner_selected_manual_readonly_review")
                    self.assertEqual(manual["opened.manually"]["state"],
                                     "navigation_requested_not_relationship_action")
                    first_bytes = manual_a.read_bytes()
                    # Explicit reinspection remains allowed but NEVER
                    # duplicates the durable visit record or action history.
                    robot.open_profile({
                        "owner": OWNER, "account": A,
                        "task": "cancel", "username": "opened.manually"})
                    self.assertEqual(manual_a.read_bytes(), first_bytes)
                    self.assertEqual(spawned.call_count, 2)

            self.assertEqual(action_wal.read_bytes(), action_before)
            self.assertFalse(manual_b.exists())
            self.assertFalse(manual_other_task.exists())
            self.assertEqual(
                robot._visited_usernames(OWNER, A, "cancel", {}),
                ["opened.manually"])
            self.assertEqual(robot._visited_usernames(OWNER, B, "cancel", {}), [])
            self.assertEqual(robot._visited_usernames(OWNER, A, "unfollow", {}), [])

            # A cold-start Windows/Developer process must see the same
            # manual navigation and reject the SAME profile in a fresh batch
            # BEFORE any Chrome robot, click or new cohort is launched.
            restarted = ActionRobot(
                collector, collector.data_dir, collector.session_dir,
                session_for_scope=sessions.directory,
                lease_factory=lambda *_args: FakeLease())
            with self.assertRaisesRegex(ValueError, "previously opened/reviewed"):
                restarted.start(request(A, "first.person", "opened.manually"))
            self.assertIsNone(restarted.worker)
            self.assertEqual(action_wal.read_bytes(), action_before)
            self.assertFalse(
                restarted._review_batches_file_for(OWNER, A, "cancel").exists())
            # The independent account B can still authorize this exact
            # username: A's manual visit is not B's visit or action evidence.
            with patch("profile_actions.threading.Thread") as worker:
                worker.return_value.is_alive.return_value = False
                result = restarted.start(request(B, "second.person", "opened.manually"))
                self.assertEqual(result["account"], B)
                worker.return_value.start.assert_called_once()

    def test_malformed_manual_visit_ledger_blocks_new_batch_without_repair(self):
        from profile_actions import _atomic_json
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            collector = Collector(root / "journal", root / "legacy-chrome")
            sessions = ActionChromeProfiles(collector.session_dir)
            robot = ActionRobot(
                collector, collector.data_dir, collector.session_dir,
                session_for_scope=sessions.directory,
                lease_factory=lambda *_args: FakeLease())
            manual = robot._manual_review_visits_file_for(OWNER, A, "cancel")
            _atomic_json(manual, {"opened.manually": "not a visit record"})
            original = manual.read_bytes()
            with self.assertRaisesRegex(ValueError, "Manual Review visits are unreadable"):
                robot.start(request(A, "first.person", "new.target"))
            self.assertEqual(manual.read_bytes(), original)
            self.assertIsNone(robot.worker)
            self.assertFalse(
                robot._review_batches_file_for(OWNER, A, "cancel").exists())

    def test_manual_review_denies_busy_chrome_lane_but_other_account_remains_available(self):
        """An external Windows worker owns A: manual Review cannot attach to A."""
        from chrome_lane_interlock import ChromeLaneLease, ChromeLaneBusy
        from profile_actions import _atomic_json
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            counts = Collector(root / "journal", root / "legacy-chrome")
            sessions = ActionChromeProfiles(counts.session_dir)
            # Fresh instance simulates restarting Public while Developer is
            # actively controlling A's persistent Chrome profile.
            new_app = ActionRobot(counts, counts.data_dir,
                                  counts.session_dir,
                                  session_for_scope=sessions.directory)
            first = sessions.directory(OWNER, A)
            second = sessions.directory(OWNER, B)
            journal_a = new_app._base_for(OWNER, A, "unfollow")
            journal_b = new_app._base_for(OWNER, B, "unfollow")
            _atomic_json(journal_a, {
                "possible.click": {"status": "review", "click_intent": {
                    "phase": "relationship_control"}}})
            _atomic_json(journal_b, {})
            unchanged = journal_a.read_bytes(), journal_b.read_bytes()
            chrome = root / "chrome.exe"
            chrome.write_text("mock executable")
            with patch("profile_actions.shutil.which", return_value=str(chrome)), \
                 patch("profile_actions.subprocess.Popen") as launch:
                with ChromeLaneLease(first):
                    with self.assertRaises(ChromeLaneBusy):
                        new_app.open_profile({
                            "owner": OWNER, "account": A, "task": "unfollow",
                            "username": "possible.click"})
                    launch.assert_not_called()
                    opened = new_app.open_profile({
                        "owner": OWNER, "account": B, "task": "unfollow",
                        "username": "safe.second"})
                    self.assertFalse(opened["relationship_action"])
                    self.assertEqual(launch.call_count, 1)
                    self.assertIn("--user-data-dir=" + str(second),
                                  launch.call_args.args[0])
                    self.assertNotIn("--user-data-dir=" + str(first),
                                     launch.call_args.args[0])
                # Once A worker releases, explicit manual Review is possible
                # in the CORRECT A Chrome without a relationship action.
                reopened = new_app.open_profile({
                    "owner": OWNER, "account": A, "task": "unfollow",
                    "username": "possible.click"})
                self.assertFalse(reopened["relationship_action"])
                self.assertEqual(launch.call_count, 2)
                self.assertIn("--user-data-dir=" + str(first),
                              launch.call_args.args[0])
            self.assertEqual((journal_a.read_bytes(), journal_b.read_bytes()),
                             unchanged,
                             "Manual inspection never edits either account WAL.")

    def test_manual_review_chrome_launch_error_always_releases_lane(self):
        from chrome_lane_interlock import ChromeLaneLease
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            counts=Collector(root/"journal",root/"legacy-chrome")
            sessions=ActionChromeProfiles(counts.session_dir)
            robot=ActionRobot(counts,counts.data_dir,counts.session_dir,
                              session_for_scope=sessions.directory)
            chrome=root/"chrome.exe"
            chrome.write_text("fake executable")
            with patch("profile_actions.shutil.which",return_value=str(chrome)), \
                 patch("profile_actions.subprocess.Popen",
                       side_effect=OSError("Chrome exited")):
                with self.assertRaisesRegex(ValueError,
                    "Unable to reopen robot Chrome"):
                    robot.open_profile({
                        "owner":OWNER,"account":A,"task":"cancel",
                        "username":"some.target"})
            with ChromeLaneLease(sessions.directory(OWNER,A)):
                pass  # Failed Popen did not leak the OS Chrome lane lock.
            # Popen may fail after Chrome already received a navigation
            # request. Fail closed: the separate READ-ONLY visit intent stays
            # durable, without fabricating a relationship-changing action.
            manual = robot._manual_review_visits_file_for(OWNER, A, "cancel")
            self.assertIn("some.target", manual.read_text(encoding="utf-8"))
            self.assertIn(
                "some.target", robot._visited_usernames(OWNER, A, "cancel", {}))
            self.assertFalse(robot._base_for(OWNER, A, "cancel").exists())
            # A failed Popen still leaves a durable *navigation request*.
            # Neither server nor UI may call that a successfully loaded
            # profile, verified review, or a relationship-changing action.
            from profile_actions import _atomic_json
            _atomic_json(robot._review_batches_file_for(OWNER, A, "cancel"), [{
                "id": "manual-open-error", "targets": ["some.target"],
                "approved_at": None, "recheck_results": {},
            }])
            result = robot.batch_review({
                "owner": OWNER, "account": A, "task": "cancel"})["batch"]["action_results"]["some.target"]
            self.assertEqual(result["status"], "pending")
            self.assertTrue(result["manual_review_requested"])
            self.assertFalse(result["possible_click"])
            self.assertFalse(robot._base_for(OWNER, A, "cancel").exists())

    def test_wrong_live_instagram_identity_blocks_before_click_in_scoped_chrome(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            counts=Collector(root/"journal",root/"legacy-chrome")
            sessions=ActionChromeProfiles(counts.session_dir)
            robot=ActionRobot(counts,counts.data_dir,counts.session_dir,
                              session_for_scope=sessions.directory)
            robot.owner,robot.account,robot.handle,robot.task=OWNER,B,"micheltheog","unfollow"
            robot.targets=["target.person"]
            robot.session_dir=robot._browser_session_for(OWNER,B)
            page=MagicMock()
            page.is_closed.return_value=False
            browser=MagicMock()
            browser.pages=[page]
            fake_pw=types.SimpleNamespace(chromium=types.SimpleNamespace(
                launch_persistent_context=MagicMock(return_value=browser)))
            manager=MagicMock()
            manager.__enter__.return_value=fake_pw
            with patch.dict(sys.modules,{
                 "playwright":types.ModuleType("playwright"),
                 "playwright.sync_api":types.SimpleNamespace(sync_playwright=lambda:manager)
                }), patch("profile_actions.preserve_instagram_auth_page",return_value=True), \
                patch("profile_actions.challenge_detected",return_value=False), \
                patch("profile_actions._find_verified_owner_tab",
                      return_value=(None,"realmichelduarte")), \
                patch("profile_actions.perform_visible_action",
                      side_effect=AssertionError("NO relationship click allowed")):
                robot._run()
            self.assertEqual(robot.status,"blocked")
            self.assertIn("expected @micheltheog",robot.message)
            self.assertIn("@realmichelduarte",robot.message)
            call=fake_pw.chromium.launch_persistent_context.call_args
            self.assertEqual(call.kwargs["user_data_dir"],str(sessions.directory(OWNER,B)))
            self.assertEqual(robot.snapshot()["processed"],0)


if __name__=="__main__":
    unittest.main()
