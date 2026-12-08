import subprocess
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

TOOLS_DIR = Path(__file__).resolve().parent.parent / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from chrome_lane_interlock import ChromeLaneLease
from developer_live_probe import DeveloperLiveProbe
from live_relationship_snapshot import LiveRelationships
from profile_actions import ActionRobot
from profile_counts_bridge import Collector


def _fake_playwright_modules(sync_fn):
    fake_sync_api = types.ModuleType("playwright.sync_api")
    fake_sync_api.sync_playwright = sync_fn
    fake_playwright = types.ModuleType("playwright")
    fake_playwright.sync_api = fake_sync_api
    return {"playwright": fake_playwright, "playwright.sync_api": fake_sync_api}


def _hold_lease_in_child(session_dir: Path):
    """Hold ChromeLaneLease in a separate OS process until stdin closes."""
    code = (
        "import sys; sys.path.insert(0, sys.argv[1]); "
        "from chrome_lane_interlock import ChromeLaneLease; "
        "lease = ChromeLaneLease(sys.argv[2]).acquire(); "
        "sys.stdout.write('LOCKED\\n'); sys.stdout.flush(); "
        "sys.stdin.read(); lease.release()"
    )
    proc = subprocess.Popen(
        [sys.executable, "-c", code, str(TOOLS_DIR), str(session_dir)],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    line = proc.stdout.readline().strip()
    if line != "LOCKED":
        proc.kill()
        raise RuntimeError(f"Child failed to acquire ChromeLaneLease: {proc.stderr.read()}")
    return proc


class ChromeLaneCollectorAndLiveIsolationTests(unittest.TestCase):
    def test_collector_refuses_browser_launch_when_chrome_lane_busy(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            data_dir = root / "data"
            session_dir = root / "chrome-session"
            collector = Collector(data_dir, session_dir)
            collector.owner = "owner@example.com"
            collector.account = "ig-acc-1"
            collector.usernames = ["alice"]

            called = []

            def fail_if_called():
                called.append(True)
                raise AssertionError("sync_playwright must not be called when ChromeLaneLease is busy")

            proc = _hold_lease_in_child(session_dir)
            try:
                with mock.patch.dict(sys.modules, _fake_playwright_modules(fail_if_called)):
                    collector._run()
                self.assertEqual(called, [])
                self.assertEqual(collector.status, "error")
                self.assertIn("already in use", collector.message)
            finally:
                proc.stdin.close()
                proc.stdout.close()
                proc.stderr.close()
                proc.wait(timeout=5)

            # Once the external process releases the Chrome lane, a new lease can be acquired.
            with ChromeLaneLease(session_dir):
                pass

    def test_live_relationships_refuses_browser_launch_and_releases_action_lease(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            data_dir = root / "data"
            session_dir = root / "chrome-session"
            collector = Collector(data_dir, session_dir)
            actions = ActionRobot(collector, data_dir, session_dir)
            live = LiveRelationships(collector, actions, data_dir, session_dir)
            live.owner = "owner@example.com"
            live.account = "ig-acc-1"
            live.handle = "owner_ig"

            released = []
            called = []

            class FakeActionLease:
                def release(self):
                    released.append(True)

            def fail_if_called():
                called.append(True)
                raise AssertionError("sync_playwright must not be called when ChromeLaneLease is busy")

            proc = _hold_lease_in_child(session_dir)
            try:
                with mock.patch.dict(sys.modules, _fake_playwright_modules(fail_if_called)):
                    live._run_with_lease(FakeActionLease())
                self.assertEqual(called, [])
                self.assertEqual(live.status, "blocked")
                self.assertIn("already in use", live.message)
                self.assertEqual(released, [True])
            finally:
                proc.stdin.close()
                proc.stdout.close()
                proc.stderr.close()
                proc.wait(timeout=5)

    def test_collector_holds_chrome_lane_while_running_and_releases_on_exit(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            data_dir = root / "data"
            session_dir = root / "chrome-session"
            collector = Collector(data_dir, session_dir)
            collector.owner = "owner@example.com"
            collector.account = "ig-acc-1"
            collector.usernames = ["alice"]

            observed_busy = []

            def fake_sync_playwright():
                # Verify another process cannot acquire ChromeLaneLease while Collector runs.
                probe = subprocess.run(
                    [
                        sys.executable,
                        "-c",
                        (
                            "import sys; sys.path.insert(0, sys.argv[1]); "
                            "from chrome_lane_interlock import ChromeLaneLease, ChromeLaneBusy\n"
                            "try:\n"
                            "    ChromeLaneLease(sys.argv[2]).acquire()\n"
                            "    sys.exit(0)\n"
                            "except ChromeLaneBusy:\n"
                            "    sys.exit(42)\n"
                        ),
                        str(TOOLS_DIR),
                        str(session_dir),
                    ],
                    capture_output=True,
                    text=True,
                )
                observed_busy.append(probe.returncode)
                raise RuntimeError("stop after lease check")

            with mock.patch.dict(sys.modules, _fake_playwright_modules(fake_sync_playwright)):
                collector._run()

            self.assertEqual(observed_busy, [42])
            # Lease must be released after _run() exits.
            with ChromeLaneLease(session_dir):
                pass

    def test_developer_live_probe_refuses_browser_launch_when_chrome_lane_busy(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            audit_root = root / "audit"
            browser_dir = root / "dev-chrome"
            probe = DeveloperLiveProbe(audit_root, browser_dir)

            called = []

            def fail_if_called():
                called.append(True)
                raise AssertionError("sync_playwright must not be called when ChromeLaneLease is busy")

            proc = _hold_lease_in_child(browser_dir)
            try:
                with mock.patch.dict(sys.modules, _fake_playwright_modules(fail_if_called)):
                    probe._run(["alice"], "unfollow", "owner_ig")
                self.assertEqual(called, [])
                snap = probe.snapshot()
                self.assertEqual(snap["counts"].get("BROWSER_START_FAILED"), 1)
                self.assertEqual(snap["state"], "complete")
            finally:
                proc.stdin.close()
                proc.stdout.close()
                proc.stderr.close()
                proc.wait(timeout=5)


if __name__ == "__main__":
    unittest.main()
