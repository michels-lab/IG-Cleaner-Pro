"""GRANADA #12: debug-app private Android screenshots, never fake or partial QA."""
import os
import shutil
import struct
import subprocess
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

    @unittest.skipUnless(sys.platform.startswith("linux") and shutil.which("bash"),
                         "Hosted Linux shell orchestration fixture")
    def test_actual_runner_rejects_partial_suites_before_evidence_collection(self):
        # Execute the real orchestration script against a disposable command
        # fixture. This proves control flow only, never real Android pixels.
        script = ROOT / "tools/run_android_about_ui.sh"
        for scenario in ("pass", "visual_count", "functional_count",
                         "false_green", "wide_transport",
                         "launcher_recovered", "launcher_persistent",
                         "foreign_anr", "window_transport"):
            with self.subTest(scenario=scenario), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                bin_dir = root / "bin"
                bin_dir.mkdir()
                def executable(name, body):
                    target = bin_dir / name
                    target.write_text(body, encoding="utf-8")
                    target.chmod(0o755)
                executable("gradle", "#!/bin/sh\nexit 0\n")
                executable("sleep", "#!/bin/sh\nexit 0\n")
                executable("adb", "#!" + sys.executable + "\n" + '''
import os, sys
from pathlib import Path
args = sys.argv[1:]
scenario = os.environ["IGC_SUITE_FIXTURE"]
if args[:4] == ["shell", "dumpsys", "window", "windows"]:
    if scenario == "window_transport":
        sys.exit(7)
    if scenario == "foreign_anr":
        print("Window #5 Window{fixture Application Not Responding: com.google.android.apps.nexuslauncher}")
        print("Window #6 Window{fixture Application Not Responding: com.michelslab.igcleaner.beta}")
    elif scenario == "launcher_persistent" or (scenario == "launcher_recovered" and not Path("launcher-restarted").exists()):
        print("  Window #6 Window{fixture Application Not Responding: com.google.android.apps.nexuslauncher}")
        print("    Surface(name=Application Not Responding: com.google.android.apps.nexuslauncher)/@0x123")
    else:
        print("Window #1 Window{fixture healthy}")
if args == ["shell", "am", "force-stop", "com.google.android.apps.nexuslauncher"]:
    with Path("launcher-restarted").open("a") as out:
        out.write("restart\\n")
if args[:3] == ["shell", "am", "instrument"]:
    viewport = args[args.index("viewport") + 1]
    suite = "visual" if "class" in args else "functional"
    with Path("calls").open("a") as out:
        out.write(viewport + ":" + suite + "\\n")
    scenario = os.environ["IGC_SUITE_FIXTURE"]
    count = 2 if suite == "visual" else 15
    if scenario == "visual_count" and suite == "visual":
        count = 1
    if scenario == "functional_count" and suite == "functional":
        count = 14
    if scenario == "false_green" and suite == "visual":
        print("not a summary: OK (2 tests)")
    else:
        print("OK (" + str(count) + " tests)")
    if scenario == "wide_transport" and viewport == "wide":
        sys.exit(9)
''')
                executable("python3", "#!" + sys.executable + "\n" + '''
from pathlib import Path
Path("collector-called").touch()
out = Path("artifacts/visual/android/igc-ui-capture")
out.mkdir(parents=True)
for viewport in ("compact", "wide"):
    for name in ("home-" + viewport + "-initial.png",
                 "about-" + viewport + "-complete.png"):
        (out / name).write_bytes(b"orchestration fixture only")
''')
                env = dict(os.environ, PATH=str(bin_dir) + os.pathsep + os.environ["PATH"],
                           IGC_SUITE_FIXTURE=scenario)
                result = subprocess.run(["bash", str(script)], cwd=root, env=env,
                                        capture_output=True, text=True, timeout=25)
                calls = (root / "calls").read_text().splitlines() if (root / "calls").exists() else []
                if scenario in ("pass", "launcher_recovered"):
                    self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                    self.assertEqual(calls, ["compact:visual", "compact:functional",
                                             "wide:visual", "wide:functional"])
                    self.assertTrue((root / "collector-called").exists())
                    if scenario == "launcher_recovered":
                        self.assertEqual((root / "launcher-restarted").read_text().splitlines(), ["restart"])
                else:
                    self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
                    self.assertFalse((root / "collector-called").exists())
                    viewport = "wide" if scenario == "wide_transport" else "compact"
                    self.assertTrue((root / "artifacts/android-about-diagnostics"
                                     / viewport / "REJECTED.txt").exists())
                    expected_calls = (["compact:visual", "compact:functional", "wide:visual"]
                                      if scenario == "wide_transport" else
                                      ["compact:visual", "compact:functional"]
                                      if scenario == "functional_count" else []
                                      if scenario in ("launcher_persistent", "foreign_anr", "window_transport")
                                      else ["compact:visual"])
                    if scenario == "launcher_persistent":
                        self.assertEqual((root / "launcher-restarted").read_text().splitlines(), ["restart"])
                    if scenario in ("foreign_anr", "window_transport"):
                        self.assertFalse((root / "launcher-restarted").exists())
                    self.assertEqual(calls, expected_calls)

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
