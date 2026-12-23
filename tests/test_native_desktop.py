"""Integrated Windows app startup contracts; no live Instagram requests."""
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
import re
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import ig_cleaner_desktop as native
from profile_counts_bridge import Collector, build_server


DESKTOP_SOURCE = Path(__file__).resolve().parents[1] / "desktop" / "ig_cleaner_pro_v120_27_synced_companion.html"


class DesktopAppTests(unittest.TestCase):
    def test_stable_html_path_preserves_data_and_avoids_unnecessary_overwrite(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            src, dest = root / "bundle.html", root / "profile" / "IG-Cleaner-Pro.html"
            src.write_bytes(b"A" * 100_001)
            dest.parent.mkdir()
            (dest.parent / "user-backup.json").write_text('{"retain":true}', encoding="utf-8")
            self.assertEqual(native.prepare_html(src, dest), dest)
            self.assertEqual(dest.read_bytes(), src.read_bytes())
            timestamp = dest.stat().st_mtime_ns
            native.prepare_html(src, dest)
            self.assertEqual(dest.stat().st_mtime_ns, timestamp)
            src.write_bytes(b"B" * 100_001)
            native.prepare_html(src, dest)
            self.assertEqual(dest.read_bytes(), src.read_bytes())
            self.assertTrue((dest.parent / "user-backup.json").is_file())
            self.assertFalse((dest.parent / (dest.name + ".new")).exists())

    def test_ui_staging_owns_only_its_temporary_file_and_preserves_prior_on_failure(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            src, dst = root / "bundle.html", root / "workspace.html"
            src.write_bytes(b"A" * 100001)
            dst.write_bytes(b"prior")
            other = dst.with_name(dst.name + ".new")
            other.write_bytes(b"foreign staging")
            with patch.object(native.os, "replace", side_effect=OSError("fixture disk failure")):
                with self.assertRaises(OSError):
                    native.prepare_html(src, dst)
            self.assertEqual(dst.read_bytes(), b"prior")
            self.assertEqual(other.read_bytes(), b"foreign staging")
            self.assertEqual(set(root.iterdir()), {src, dst, other})
            native.prepare_html(src, dst)
            self.assertEqual(dst.read_bytes(), src.read_bytes())
            self.assertEqual(other.read_bytes(), b"foreign staging")

    def test_ui_staging_rejects_corrupt_bytes_without_replacing_either_window(self):
        for present in (False, True):
            with self.subTest(present=present), TemporaryDirectory() as tmp:
                root = Path(tmp)
                src = root / "bundle.html"
                dst = root / "primary" / "IG-Cleaner-Pro.html"
                other = root / "secondary" / "IG-Cleaner-Pro.html"
                src.write_bytes(b"A" * 100001)
                dst.parent.mkdir()
                other.parent.mkdir()
                other.write_bytes(b"independent window")
                if present:
                    dst.write_bytes(b"previous interface")
                fsync = native.os.fsync
                def corrupt(fd):
                    native.os.lseek(fd, 0, native.os.SEEK_SET)
                    native.os.write(fd, b"bad")
                    native.os.ftruncate(fd, 3)
                    fsync(fd)
                with patch.object(native.os, "fsync", side_effect=corrupt):
                    with self.assertRaisesRegex(ValueError, "content verification"):
                        native.prepare_html(src, dst)
                if present:
                    self.assertEqual(dst.read_bytes(), b"previous interface")
                else:
                    self.assertFalse(dst.exists())
                self.assertEqual(other.read_bytes(), b"independent window")
                self.assertEqual(list(dst.parent.glob("*.new")), [])
                self.assertEqual(native.prepare_html(src, dst).read_bytes(), src.read_bytes())

    def test_ui_staging_does_not_overwrite_concurrent_destination(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            src, dst = root / "bundle.html", root / "workspace.html"
            src.write_bytes(b"A" * 100001)
            dst.write_bytes(b"previous")
            fsync = native.os.fsync
            def competing_writer(fd):
                fsync(fd)
                dst.write_bytes(b"concurrent interface")
            with patch.object(native.os, "fsync", side_effect=competing_writer):
                with self.assertRaisesRegex(ValueError, "changed before publication"):
                    native.prepare_html(src, dst)
            self.assertEqual(dst.read_bytes(), b"concurrent interface")
            self.assertEqual(list(root.glob("*.new")), [])
            self.assertEqual(native.prepare_html(src, dst).read_bytes(), src.read_bytes())

    def test_normal_startup_rejects_aliased_ui_before_any_copy_or_browser(self):
        import os
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            home = root / "app"
            first = home / native.BUNDLED_HTML
            second = home / "second-window" / native.BUNDLED_HTML
            second.parent.mkdir(parents=True)
            first.write_bytes(b"existing owner data")
            os.link(first, second)
            with (patch.object(native, "app_home", return_value=home),
                  patch.object(native, "bundled_html", return_value=root / "bundle.html"),
                  patch.object(native, "acquire_single_instance", return_value="fixture-slot"),
                  patch.object(native, "release_single_instance") as release,
                  patch.object(native, "prepare_html") as prepare,
                  patch.object(native, "chrome_path") as browser,
                  patch.object(native, "build_server") as server,
                  patch.object(native, "alert") as alert):
                self.assertEqual(native.main(["--workspace", "secondary"]), 1)
                release.assert_called_once_with("fixture-slot")
                prepare.assert_not_called()
                browser.assert_not_called()
                server.assert_not_called()
                self.assertIn("workspace_paths", alert.call_args.args[0])
            self.assertEqual(first.read_bytes(), b"existing owner data")
            self.assertEqual(second.read_bytes(), b"existing owner data")

    def test_incomplete_bundle_fails_without_overwriting_workspace(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            src, dst = root / "source.html", root / "workspace.html"
            dst.write_text("keep", encoding="utf-8")
            src.write_text("bad", encoding="utf-8")
            with self.assertRaises(ValueError):
                native.prepare_html(src, dst)
            self.assertEqual(dst.read_text(encoding="utf-8"), "keep")

    def test_chrome_app_mode_is_one_window_with_private_persistent_workspace(self):
        with TemporaryDirectory() as tmp:
            home = Path(tmp)
            icon = home / "chrome.exe"
            icon.write_bytes(b"stub")
            html = home / "IG-Cleaner-Pro.html"
            html.write_bytes(b"fake")
            profile = home / "workspace-browser"
            args = native.chrome_app_args(icon, html, profile, 31777, "abcdefghijklmnopqrstuvwxyz012345")
            self.assertEqual(args[0], str(icon))
            self.assertIn("--disable-background-mode", args)
            self.assertIn("--user-data-dir=" + str(profile), args)
            self.assertTrue(any(s.startswith("--app=file:") for s in args))
            self.assertTrue(any("#igc-robot=31777." in s for s in args))
            self.assertFalse(any(s.endswith(".cmd") for s in args))

    def test_second_windows_instance_cannot_claim_same_workspace(self):
        if sys.platform != "win32":
            self.skipTest("Windows named mutex")
        handle = native.acquire_single_instance(workspace="primary")
        second = None
        try:
            with self.assertRaisesRegex(RuntimeError, "already open"):
                native.acquire_single_instance(workspace="primary")
            second = native.acquire_single_instance(workspace="secondary")
            self.assertIsNotNone(second, "A second independent account window is allowed.")
            with self.assertRaisesRegex(RuntimeError, "already open"):
                native.acquire_single_instance(workspace="secondary")
        finally:
            native.release_single_instance(second)
            native.release_single_instance(handle)

    def test_cancelling_account_chooser_starts_no_server_chrome_or_user_data(self):
        # Native dialog Cancel is a true no-op: no local action controller,
        # no Chrome tab, no accidental identity migration or workspaces.
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            with (patch.object(native.sys, "platform", "win32"),
                  patch.object(native, "bundled_html", return_value=root / "bundle.html"),
                  patch.object(native, "select_workspace", return_value=None) as picker,
                  patch.object(native, "prepare_html") as prepare,
                  patch.object(native, "acquire_single_instance") as mutex,
                  patch.object(native, "build_server") as backend,
                  patch.object(native, "chrome_path") as browser,
                  patch.object(native.subprocess, "Popen") as spawn):
                self.assertEqual(native.main([]), 0)
                picker.assert_called_once_with(developer=False)
                prepare.assert_not_called()
                mutex.assert_not_called()
                backend.assert_not_called()
                browser.assert_not_called()
                spawn.assert_not_called()
                self.assertEqual(list(root.iterdir()), [])

    def test_app_same_server_as_actions_and_counts(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            collector = Collector(root / "counts", root / "ig-browser")
            server = build_server(collector, "local-only-test", 0)
            try:
                self.assertIs(server.collector, collector)
                self.assertIs(server.actions.collector, collector)
                self.assertEqual(server.server_address[0], "127.0.0.1")
                self.assertGreater(server.server_port, 0)
            finally:
                server.server_close()

    def test_closing_application_requests_safe_stop(self):
        calls = []
        class FakeWorker:
            def is_alive(self):
                return True
            def join(self, timeout):
                calls.append(("join", timeout))
        class FakeEvent:
            def set(self):
                calls.append("stop_requested")
        class FakeActions:
            stop_event = FakeEvent()
            worker = FakeWorker()
        class FakeCollector:
            worker = FakeWorker()
            def stop(self):
                calls.append("collector_paused")
        class FakeServer:
            actions = FakeActions()
            collector = FakeCollector()
            def shutdown(self):
                calls.append("shutdown")
            def server_close(self):
                calls.append("closed")
        native.stop_safely(FakeServer())
        self.assertEqual(calls[0:2], ["stop_requested", "collector_paused"])
        self.assertEqual(calls[-2:], ["shutdown", "closed"])

    def test_developer_shutdown_stops_real_action_worker_and_live_probe(self):
        calls = []
        class FakeWorker:
            def is_alive(self): return True
            def join(self, timeout): calls.append(("join", timeout))
        class FakeEvent:
            def set(self): calls.append("stop_action")
        class FakeAction:
            stop_event = FakeEvent()
            worker = FakeWorker()
        class FakeCollector:
            worker = FakeWorker()
            def stop(self): calls.append("stop_counts")
        class FakeProbe:
            worker = FakeWorker()
            def stop(self): calls.append("stop_live_probe")
        class FakeServer:
            actions = FakeAction()
            collector = FakeCollector()
            dev_action_tests = FakeAction()
            live_probe = FakeProbe()
            def shutdown(self): calls.append("server_shutdown")
            def server_close(self): calls.append("server_closed")
        native.stop_safely(FakeServer())
        self.assertEqual(calls.count("stop_action"), 2)
        self.assertIn("stop_live_probe", calls)
        self.assertEqual(calls.count(("join", 60)), 4)
        self.assertEqual(calls[-2:], ["server_shutdown", "server_closed"])

    def test_launcher_starts_only_one_executable_not_cmd(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            ui = root / "ui.html"
            ui.write_bytes(DESKTOP_SOURCE.read_bytes())
            chrome = root / "chrome.exe"
            chrome.write_bytes(b"stub")
            class FakeProcess:
                def wait(self):
                    return 0
            with (patch.object(native, "bundled_html", return_value=ui),
                  patch.object(native, "app_home", return_value=root / "app"),
                  patch.object(native, "chrome_path", return_value=chrome),
                  patch.object(native.Path, "home", return_value=root / "fixture-home"),
                  patch.object(native, "WindowsUpdater"),
                  patch.object(native, "alert") as warning,
                  patch.object(native, "stop_safely", wraps=native.stop_safely) as stop,
                  patch.object(native.subprocess, "Popen", return_value=FakeProcess()) as launch,
                  patch.object(native, "wait_for_chrome_session", side_effect=lambda p, l:p.wait())):
                result = native.main(['--workspace', 'primary'])
            self.assertEqual(result, 0, warning.call_args)
            warning.assert_not_called()
            self.assertEqual(launch.call_count, 1)
            self.assertTrue(launch.call_args.args[0][-1].startswith("--app=file:"))
            self.assertEqual(stop.call_count, 1)
            prepared = native.ui_document_path(root / "app", "primary", native.BUNDLED_HTML).read_bytes()
            for hook in (native.WINDOWS_DURABLE_COUNTS_HOOK, native.WINDOWS_DURABLE_SNAPSHOT_HOOK,
                         native.WINDOWS_DURABLE_AUDIT_HOOK):
                self.assertIn(hook.encode("utf-8"), prepared)


    def test_startup_rejects_missing_or_duplicate_vault_anchors_before_launch(self):
        original = DESKTOP_SOURCE.read_bytes()
        anchors = (b"window.igcCountsStorageReady=countsHydrate;",
                   b"async function snapshotMergeRows(rows){",
                   b"window.igcAuditDebugState=A;")
        for workspace in ("primary", "secondary"):
            for anchor in anchors:
                self.assertEqual(original.count(anchor), 1)
                for replacement in (b"", anchor + anchor):
                    with self.subTest(workspace=workspace, anchor=anchor, replacement=replacement), TemporaryDirectory() as tmp:
                        root = Path(tmp)
                        home = root / "app"
                        source = root / "bundle.html"
                        source.write_bytes(original.replace(anchor, replacement, 1))
                        destination = native.ui_document_path(home, workspace, native.BUNDLED_HTML)
                        destination.parent.mkdir(parents=True)
                        previous = b"previous workspace UI"
                        destination.write_bytes(previous)
                        history = destination.parent / "owner-history.json"
                        history.write_bytes(b"retain owner history")
                        with (patch.object(native.Path, "home", return_value=root / "fixture-home"),
                              patch.object(native, "app_home", return_value=home),
                              patch.object(native, "bundled_html", return_value=source),
                              patch.object(native, "acquire_single_instance", return_value="fixture-slot"),
                              patch.object(native, "release_single_instance") as release,
                              patch.object(native, "chrome_path") as browser,
                              patch.object(native, "window_collector") as collector,
                              patch.object(native, "WindowsUpdater") as updater,
                              patch.object(native, "build_server") as server,
                              patch.object(native.subprocess, "Popen") as spawn,
                              patch.object(native, "alert") as warning):
                            self.assertEqual(native.main(["--workspace", workspace]), 1)
                        release.assert_called_once_with("fixture-slot")
                        warning.assert_called_once()
                        self.assertIn("Stage: prepare_ui", warning.call_args.args[0])
                        self.assertNotIn(str(root), warning.call_args.args[0])
                        for call in (browser, collector, updater, server, spawn):
                            call.assert_not_called()
                        self.assertEqual(destination.read_bytes(), previous)
                        self.assertEqual(history.read_bytes(), b"retain owner history")
                        self.assertEqual(set(destination.parent.iterdir()), {destination, history})

    def test_interface_and_preview_instructions_use_integrated_executable(self):
        root = Path(__file__).resolve().parents[1]
        html = (root / "desktop" / "ig_cleaner_pro_v120_27_synced_companion.html").read_text(encoding="utf-8")
        readme = (root / "packaging" / "profile-counts" / "README.txt").read_text(encoding="utf-8")
        self.assertNotIn("Start-Insta-Cleaner-Robot.cmd", html)
        self.assertNotIn("IGCleanerProfileCounts.exe --healthcheck", readme)
        self.assertIn("InstaCleanerPro.exe --healthcheck", readme)
        self.assertIn("InstaCleanerPro.exe", html)
        self.assertNotIn('id="igcDualSecondary"', html)
        self.assertNotIn('class="igc-dual-workspace"', html)
        self.assertIn('id="igcAutomationTabActions"', html)
        self.assertIn('id="igcAutomationTabHistory"', html)



    def _run_startup_fault(self, workspace, *, update_error=False,
                           chrome_error=False, thread_error=False, chrome_exit=0):
        """Exercise real main() exception boundary without Chrome/Instagram."""
        from contextlib import ExitStack
        from unittest.mock import Mock

        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            ui = root / "ui.html"
            ui.write_bytes(DESKTOP_SOURCE.read_bytes())
            chrome = root / "chrome.exe"
            chrome.write_bytes(b"stub")
            server = Mock()
            server.server_port = 33477
            server.actions.worker = None
            server.collector.worker = None
            updater = Mock()
            if update_error:
                updater.check.side_effect = OSError("offline or updater denied")
            thread = Mock()
            if thread_error:
                thread.start.side_effect = RuntimeError("thread refused")
            process = Mock()
            process.wait.return_value = chrome_exit

            with ExitStack() as stack:
                stack.enter_context(patch.object(native, "bundled_html", return_value=ui))
                stack.enter_context(patch.object(native, "app_home", return_value=root / "app"))
                stack.enter_context(patch.object(native, "chrome_path", return_value=chrome))
                stack.enter_context(patch.object(native, "app_version", return_value="120.80"))
                stack.enter_context(patch.object(native, "WindowsUpdater", return_value=updater))
                stack.enter_context(patch.object(native, "window_collector", return_value=Mock()))
                stack.enter_context(patch.object(native, "build_server", return_value=server))
                stack.enter_context(patch.object(native, "acquire_single_instance", return_value=123))
                release = stack.enter_context(patch.object(native, "release_single_instance"))
                stack.enter_context(patch.object(native.threading, "Thread", return_value=thread))
                spawned = stack.enter_context(patch.object(native.subprocess, "Popen", return_value=process))
                stack.enter_context(patch.object(native, "wait_for_chrome_session", side_effect=lambda p,l:p.wait()))
                warning = stack.enter_context(patch.object(native, "alert"))
                if chrome_error:
                    spawned.side_effect = OSError("Chrome launch refused")
                result = native.main(["--workspace", workspace])

            release.assert_called_once_with(123)
            if thread_error:
                self.assertEqual(result, 1)
                thread.start.assert_called_once()
                spawned.assert_not_called()
                updater.check.assert_not_called()
                # Server thread was never started: shutdown() would deadlock.
                server.server_close.assert_called_once()
                server.shutdown.assert_not_called()
                warning.assert_called_once()
                self.assertIn("Stage: controller_start", warning.call_args.args[0])
                self.assertNotIn("thread refused", warning.call_args.args[0])
            else:
                thread.start.assert_called_once()
                updater.check.assert_called_once()
                spawned.assert_called_once()
                server.actions.stop_event.set.assert_called_once()
                server.collector.stop.assert_called_once()
                server.shutdown.assert_called_once()
                server.server_close.assert_called_once()
                if chrome_error:
                    self.assertEqual(result, 1)
                    process.wait.assert_not_called()
                    warning.assert_called_once()
                    self.assertIn("Stage: chrome_launch", warning.call_args.args[0])
                    self.assertNotIn("Chrome launch refused", warning.call_args.args[0])
                elif chrome_exit:
                    self.assertEqual(result, 1)
                    process.wait.assert_called_once()
                    warning.assert_called_once()
                    self.assertIn("Stage: chrome_session", warning.call_args.args[0])
                    self.assertIn(f"Chrome exit code: {chrome_exit}", warning.call_args.args[0])
                else:
                    self.assertEqual(result, 0)
                    process.wait.assert_called_once()
                    warning.assert_not_called()
                app_args = spawned.call_args.args[0]
                # Inspect the very file the production launcher passed to Chrome.
                # Before v120.88 this file lacked the lifecycle hook even though
                # the smoke path and standalone manual fetch tests passed.
                from urllib.parse import urlsplit, unquote
                app_url = next(arg[len("--app="):] for arg in app_args if arg.startswith("--app="))
                url = urlsplit(app_url)
                prepared = native.ui_document_path(root / "app", workspace, native.BUNDLED_HTML)
                self.assertEqual(unquote(url.path), unquote(urlsplit(prepared.resolve().as_uri()).path))
                rendered = prepared.read_text(encoding="utf-8")
                self.assertEqual(rendered.count("status.id='igcNativeConnectionStatus'"), 1)
                self.assertIn("/api/desktop/heartbeat", rendered)
                self.assertTrue(url.fragment.startswith("igc-robot=33477."))
                self.assertTrue(any(x.startswith("--user-data-dir=")
                                    and ("secondary" in x) == (workspace == "secondary")
                                    for x in app_args))
            return result

    def test_optional_updater_failure_never_blocks_both_windows(self):
        for workspace in ("primary", "secondary"):
            with self.subTest(workspace=workspace):
                self._run_startup_fault(workspace, update_error=True)

    def test_chrome_launch_error_releases_loopback_and_slot(self):
        for workspace in ("primary", "secondary"):
            with self.subTest(workspace=workspace):
                self._run_startup_fault(workspace, chrome_error=True)

    def test_nonzero_chrome_exit_reports_failure_and_releases_both_slots(self):
        for workspace in ("primary", "secondary"):
            with self.subTest(workspace=workspace):
                self._run_startup_fault(workspace, chrome_exit=17)

    def test_chooser_error_is_redacted_and_never_starts_workspace(self):
        with (patch.object(native.sys, "platform", "win32"),
              patch.object(native, "bundled_html", return_value=Path("unused")),
              patch.object(native, "app_version", return_value="120.83"),
              patch.object(native, "select_workspace",
                           side_effect=OSError("PRIVATE_path_and_token")),
              patch.object(native, "acquire_single_instance") as mutex,
              patch.object(native, "prepare_html") as prepare,
              patch.object(native, "build_server") as server,
              patch.object(native.subprocess, "Popen") as spawn,
              patch.object(native, "alert") as alert):
            self.assertEqual(native.main([]), 1)
            alert.assert_called_once()
            report = alert.call_args.args[0]
            self.assertIn("Version: 120.83", report)
            self.assertIn("Stage: chooser", report)
            self.assertNotIn("PRIVATE_path_and_token", report)
            self.assertIn("Do not clear browser or app data.", report)
            for call in (mutex, prepare, server, spawn):
                call.assert_not_called()

    def test_startup_report_handles_missing_version_and_numeric_windows_error(self):
        error = OSError("PRIVATE_machine_path")
        error.winerror = 5
        with patch.object(native, "app_version", side_effect=OSError("PRIVATE_metadata")):
            report = native.startup_error_message("chrome_launch", error)
        self.assertIn("Version: unknown", report)
        self.assertIn("Windows code: 0x00000005", report)
        self.assertIn("Stage: chrome_launch", report)
        self.assertNotIn("PRIVATE", report)

    def test_controller_constructor_failure_closes_socket_without_shutdown(self):
        from unittest.mock import Mock
        server = Mock()
        with patch.object(native.threading, "Thread", side_effect=RuntimeError("private")):
            with self.assertRaises(RuntimeError):
                native.start_controller(server)
        server.server_close.assert_called_once()
        server.shutdown.assert_not_called()

    def test_forwarded_chrome_window_keeps_its_controller_until_lease_expires(self):
        now = [0.]
        clock = lambda: now[0]
        first = native.DesktopWindowLease(clock)
        other = native.DesktopWindowLease(clock)
        class Process:
            def wait(self): return 0
        def sleep(seconds):
            now[0] += seconds
            if now[0] in (3, 90):
                first.heartbeat()
        self.assertEqual(native.wait_for_chrome_session(Process(), first, clock=clock, sleep=sleep), 0)
        self.assertEqual(now[0], 240)
        self.assertIsNone(other.remaining())
        now[0] = 0
        with self.assertRaisesRegex(RuntimeError,"did not reach"):
            native.wait_for_chrome_session(Process(), other, clock=clock,
                sleep=lambda duration: now.__setitem__(0, now[0]+duration))
        self.assertEqual(now[0], 30)
        self.assertIn("did not reach the local controller",
            native.startup_error_message("chrome_session",native.ChromeForwardedRendererUnavailable("private token")))
        self.assertNotIn("private token",
            native.startup_error_message("chrome_session",native.ChromeForwardedRendererUnavailable("private token")))
        class Normal:
            def wait(self):
                now[0]+=120
                return 0
        self.assertEqual(native.wait_for_chrome_session(Normal(), other, clock=clock,
            sleep=lambda _: self.fail("Normal browser should not wait for a lease")),0)

    def test_desktop_heartbeat_enforces_token_and_origin_and_never_mutates_queue(self):
        from http.client import HTTPConnection
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            lease=native.DesktopWindowLease()
            token=native.secrets.token_urlsafe(32)
            server=build_server(Collector(root/"data",root/"session"),token,0,
                desktop_heartbeat=lease.heartbeat)
            native.start_controller(server)
            def read(capability,origin):
                connection=HTTPConnection("127.0.0.1",server.server_port,timeout=3)
                try:
                    connection.request("GET","/api/desktop/heartbeat",headers={
                        "Origin":origin,"X-IGC-Bridge-Token":capability})
                    response=connection.getresponse()
                    response.read()
                    return response.status
                finally: connection.close()
            try:
                self.assertEqual(read("wrong","null"),403)
                self.assertEqual(read(token,"https://invalid.example"),403)
                self.assertIsNone(lease.remaining())
                self.assertEqual(read(token,"null"),200)
                self.assertIsNotNone(lease.remaining())
                self.assertFalse(server.collector.snapshot()["running"])
                self.assertFalse(server.actions.snapshot()["running"])
            finally:
                server.shutdown()
                server.server_close()

    @unittest.skipUnless(sys.platform == "win32", "Windows Chrome file-origin integration")
    def test_real_chrome_renderer_reaches_both_scoped_controllers(self):
        # This is the actual file:// UI and installed Chrome channel, not
        # Python's HTTPConnection (which cannot reveal browser CORS failures).
        from playwright.sync_api import sync_playwright
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            sessions = []
            try:
                for slot in ("primary", "secondary"):
                    home = root / slot
                    content = native.prepare_installed_workspace_html(DESKTOP_SOURCE, home, slot)
                    token = native.secrets.token_urlsafe(32)
                    server = build_server(native.window_collector(home,
                        home / "legacy", slot), token, 0, desktop_heartbeat=lambda: None)
                    native.start_controller(server)
                    sessions.append((content, server, token))
                self.assertNotEqual(sessions[0][1].server_port, sessions[1][1].server_port)
                with sync_playwright() as playwright:
                    browser = playwright.chromium.launch(executable_path=str(native.chrome_path()))
                    try:
                        for idx, (content, server, token) in enumerate(sessions):
                            context = browser.new_context()
                            try:
                                # Never contact Instagram or any external host.
                                context.route(re.compile(r"^https?://"), lambda route:
                                    route.continue_() if route.request.url.startswith(
                                        "http://127.0.0.1:") else route.abort())
                                page = context.new_page()
                                page.goto(content.as_uri() + "#igc-robot=" +
                                    str(server.server_port) + "." + token,
                                    wait_until="domcontentloaded", timeout=60000)
                                # Require the real installed script to connect on its own,
                                # before any test-authored request can mask a missing hook.
                                page.wait_for_function("""() => document.getElementById(
                                    'igcNativeConnectionStatus')?.textContent ===
                                    'Installed local controller connected.'""", timeout=60000)
                                result = page.evaluate("""async ({port, token, wrong}) => {
                                    async function read(endpoint, capability) {
                                      const r = await fetch('http://127.0.0.1:'+port+endpoint,
                                        {headers:{'Content-Type':'application/json',
                                        'X-IGC-Bridge-Token':capability},cache:'no-store'});
                                      return {status:r.status, body:await r.json()};
                                    }
                                    const pulse=await read('/api/desktop/heartbeat',token);
                                    const counts=await read('/api/status',token);
                                    const actions=await read('/api/actions/status',token);
                                    const rejected=await read('/api/status',wrong);
                                    return [pulse.status,pulse.body.connected,counts.status,counts.body.running,
                                      actions.status,actions.body.running,rejected.status];
                                }""", {"port":server.server_port,"token":token,
                                        "wrong":sessions[1-idx][2]})
                                self.assertEqual(result, [200, True, 200, False, 200, False, 403])
                            finally:
                                context.close()
                    finally:
                        browser.close()
            finally:
                for _, server, _ in reversed(sessions):
                    server.shutdown()
                    server.server_close()

    def test_startup_diagnostics_real_disposable_controllers_no_account_or_chrome(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "bundle.html"
            source.write_bytes(DESKTOP_SOURCE.read_bytes())
            chrome = root / "chrome.exe"
            chrome.write_bytes(b"stub")
            home = root / "PRIVATE_MACHINE_HOME"
            home.mkdir()
            marker = home / "private-user-state.json"
            marker.write_text("KEEP THIS DATA", encoding="utf-8")
            with (patch.object(native, "bundled_html", return_value=source),
                  patch.object(native, "chrome_path", return_value=chrome),
                  patch.object(native, "app_home", return_value=home),
                  patch.object(native, "app_version", return_value="120.83"),
                  patch.object(native, "workspace_is_open", side_effect=[True, False]),
                  patch.object(native.subprocess, "Popen") as spawn,
                  patch.object(native, "WindowsUpdater") as updater):
                ok, report = native.startup_diagnostics()
            self.assertTrue(ok, report)
            self.assertIn("Disposable two-window controller and access isolation: PASS", report)
            self.assertIn("Distinct configured window paths: PASS", report)
            self.assertIn("Version: 120.83", report)
            self.assertNotIn("PRIVATE_MACHINE_HOME", report)
            self.assertNotIn("KEEP THIS DATA", report)
            self.assertNotIn(str(root), report)
            self.assertEqual(list(home.iterdir()), [marker])
            self.assertEqual(marker.read_text(encoding="utf-8"), "KEEP THIS DATA")
            spawn.assert_not_called()
            updater.assert_not_called()

    def test_diagnostics_reports_failed_checks_without_leaking_raw_errors(self):
        with (patch.object(native, "app_version", side_effect=OSError("PRIVATE_TOKEN")),
              patch.object(native, "bundled_html", return_value=Path("missing-bundle")),
              patch.object(native, "chrome_path", side_effect=FileNotFoundError("PRIVATE_PATH")),
              patch.object(native, "_diagnostic_isolated_controllers") as probe,
              patch.object(native, "workspace_is_open", side_effect=PermissionError("PRIVATE_SLOT"))):
            ok, report = native.startup_diagnostics()
        self.assertFalse(ok)
        self.assertIn("Packaged version: FAIL (OSError)", report)
        self.assertIn("Chrome executable found: FAIL (FileNotFoundError)", report)
        self.assertIn("Disposable two-window controller and access isolation: SKIPPED", report)
        self.assertNotIn("PRIVATE", report)
        probe.assert_not_called()

    def test_diagnostic_cli_bypasses_normal_chooser_and_user_controller(self):
        for ok in (False, True):
            with (self.subTest(ok=ok),
                    patch.object(native, "startup_diagnostics", return_value=(ok, "safe report")) as diag,
                    patch.object(native, "show_startup_diagnostics") as show,
                    patch.object(native, "select_workspace") as picker,
                    patch.object(native, "acquire_single_instance") as mutex,
                    patch.object(native.subprocess, "Popen") as spawn):
                self.assertEqual(native.main(["--diagnose-startup"]), 0 if ok else 1)
                diag.assert_called_once()
                show.assert_called_once_with("safe report", ok)
                picker.assert_not_called()
                mutex.assert_not_called()
                spawn.assert_not_called()

    def test_server_thread_start_failure_closes_socket_without_deadlock(self):
        for workspace in ("primary", "secondary"):
            with self.subTest(workspace=workspace):
                self._run_startup_fault(workspace, thread_error=True)


if __name__ == "__main__":
    unittest.main()
