"""GRANADA #12: debug-app private Android screenshots, never fake or partial QA."""
import struct
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from collect_android_about_screenshots import collect, EXPECTED, SIZES, PNG_MAGIC


def sample_png(viewport):
    # Transfer fixture only. Real-image pixels are separately checked by
    # android_about_visual_evidence.py against the installed debug APK.
    width, height = SIZES[viewport]
    return PNG_MAGIC + struct.pack(">I", 13) + b"IHDR" + struct.pack(">II", width, height) + b"fixture" * 520


class PrivateAndroidEvidenceTests(unittest.TestCase):
    def test_all_four_distinct_private_surface_files_are_required_and_staged_atomically(self):
        requested = []
        def pretend(command, **kwargs):
            requested.append(command)
            name = command[-1].rsplit("/", 1)[-1]
            return SimpleNamespace(returncode=0, stdout=sample_png(name.split("-")[1]), stderr=b"")
        with tempfile.TemporaryDirectory() as root, patch(
            "collect_android_about_screenshots.subprocess.run", side_effect=pretend
        ):
            output = Path(root) / "artifacts" / "igc-ui-capture"
            files = collect("adb", "com.michelslab.igcleaner.beta", output)
            self.assertEqual(len(files), 4)
            self.assertEqual([f.name for f in files], list(EXPECTED))
            self.assertEqual(set(p.name for p in output.iterdir()), set(EXPECTED))
            self.assertFalse(list(output.parent.glob(".android-evidence-*")))
            for cmd in requested:
                self.assertEqual(cmd[:4], ["adb", "exec-out", "run-as",
                                           "com.michelslab.igcleaner.beta"])
                self.assertEqual(cmd[4], "cat")
                self.assertTrue(cmd[5].startswith("files/igc-ui-capture/"))

    def test_native_about_proof_has_one_meaningful_dialog_frame_per_viewport(self):
        """The former three back-to-back About PNGs were byte-identical.

        Native assertions still check every author, studio, portrait and
        social-link rectangle before taking the SINGLE complete About frame.
        Release visual gate continues to reject any duplicate actual bytes.
        """
        source = (ROOT / "android/app/src/androidTest/java/com/michelslab/igcleaner/AboutRenderTest.java").read_text(encoding="utf-8")
        home = 'screenshot(scenario,"home","initial",null)'
        about = 'screenshot(scenario,"about","complete",homeFrame)'
        self.assertEqual(source.count(home), 1)
        self.assertEqual(source.count(about), 1)
        self.assertLess(source.index(home), source.index(about))
        self.assertIn("registerFrameCommitCallback", source)
        self.assertIn("hasWindowFocus()", source)
        self.assertIn("differentContent(previousSurface, candidate)", source)
        for stale in ('"about","author"', '"about","studio"', '"about","socials"'):
            self.assertNotIn(stale, source)
        self.assertEqual(EXPECTED, (
            "home-compact-initial.png", "about-compact-complete.png",
            "home-wide-initial.png", "about-wide-complete.png"
        ))

    def test_visual_session_is_isolated_but_full_instrumentation_stays_required(self):
        script = (ROOT / "tools/run_android_about_ui.sh").read_text(encoding="utf-8")
        source = (ROOT / "android/app/src/androidTest/java/com/michelslab/igcleaner/AboutRenderTest.java").read_text(encoding="utf-8")
        self.assertIn("for viewport in compact wide", script)
        self.assertIn("for suite in visual functional", script)
        self.assertIn("selector=class", script)
        self.assertIn("selector=notClass", script)
        self.assertIn("expected=2", script)
        self.assertIn("expected=15", script)
        self.assertLess(script.index("adb shell wm dismiss-keyguard"), script.index("for suite in visual functional"))
        self.assertIn("device.wakeUp()", source)
        self.assertIn('device.executeShellCommand("wm dismiss-keyguard")', source)
        self.assertIn("focusedWindowDiagnostic()", source)
        self.assertIn("hasWindowFocus()", source)
        self.assertIn("registerFrameCommitCallback", source)
        self.assertIn("takeScreenshot()", source)
        self.assertIn("differentContent(previousSurface, candidate)", source)

    def test_missing_private_screenshot_must_not_publish_partial_results(self):
        calls = []
        def pretend(command, **kwargs):
            calls.append(command)
            if len(calls) == 3:
                return SimpleNamespace(returncode=1, stdout=b"", stderr=b"Permission denied")
            return SimpleNamespace(returncode=0, stdout=sample_png(command[-1].rsplit("/", 1)[-1].split("-")[1]), stderr=b"")
        with tempfile.TemporaryDirectory() as root, patch(
            "collect_android_about_screenshots.subprocess.run", side_effect=pretend
        ):
            output = Path(root) / "igc-ui-capture"
            with self.assertRaisesRegex(RuntimeError, "Permission denied"):
                collect("adb", "com.michelslab.igcleaner.beta", output)
            self.assertFalse(output.exists())
            self.assertFalse(list(Path(root).glob(".android-evidence-*")))

    def test_wrong_viewport_or_placeholder_bytes_are_rejected(self):
        for bad in (b"not a screenshot" * 300, sample_png("wide")):
            with self.subTest(bad=bad[:8]), tempfile.TemporaryDirectory() as root:
                def pretend(command, **kwargs):
                    name = command[-1].rsplit("/", 1)[-1]
                    value = bad if name == EXPECTED[0] else sample_png(name.split("-")[1])
                    return SimpleNamespace(returncode=0, stdout=value, stderr=b"")
                with patch("collect_android_about_screenshots.subprocess.run", side_effect=pretend):
                    out = Path(root) / "igc-ui-capture"
                    with self.assertRaisesRegex(ValueError, "PNG|viewport"):
                        collect("adb", "com.michelslab.igcleaner.beta", out)
                    self.assertFalse(out.exists())

    def test_existing_evidence_is_never_replaced_or_reused(self):
        with tempfile.TemporaryDirectory() as root:
            out = Path(root) / "igc-ui-capture"
            out.mkdir()
            marker = out / "owner.txt"
            marker.write_text("do not touch", encoding="utf-8")
            with patch("collect_android_about_screenshots.subprocess.run") as run:
                with self.assertRaisesRegex(ValueError, "stale Android screenshot"):
                    collect("adb", "com.michelslab.igcleaner.beta", out)
                run.assert_not_called()
            self.assertEqual(marker.read_text(), "do not touch")


if __name__ == "__main__":
    unittest.main()
