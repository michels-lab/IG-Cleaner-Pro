#!/usr/bin/env python3
"""Insta Cleaner Pro: one-click Windows application with its own robot backend.

The application launches a dedicated, persistent Chrome app-mode window and
runs the token-protected loopback controller in this same process. The user
never needs to start a .cmd or a second backend program. Instagram itself
opens in the separate visible, owner-controlled browser only on request.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import threading
import time
import secrets

from profile_counts_bridge import Collector, build_server
from windows_updater import WindowsUpdater, numeric_version
from automation_activity_ui import AUTOMATION_ACTIVITY_PANEL
from windows_workspace_picker import (chrome_workspace_path, instance_mutex_name,
                                      instagram_robot_session_path, ui_document_path,
                                      select_workspace)


APP_NAME = "Insta Cleaner Pro"
BUNDLED_HTML = "IG-Cleaner-Pro.html"
BUNDLED_VERSION = "android-signing.json"


def app_version() -> str:
    """Read the actual packaged version, never assume the public release tag."""
    root = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parents[1]))
    metadata = root / "metadata" / BUNDLED_VERSION
    if not metadata.is_file() and not getattr(sys, "frozen", False):
        metadata = root / "release" / BUNDLED_VERSION
    value = str(json.loads(metadata.read_text(encoding="utf-8"))["versionName"])
    numeric_version("v"+value)
    return value


def app_home() -> Path:
    """Stable across updates: file:// page and Chrome workspace identity persist."""
    base = Path(os.environ.get("LOCALAPPDATA") or (Path.home() / "AppData" / "Local"))
    return base / "Michels Lab" / "Insta Cleaner Pro"


def bundled_html() -> Path:
    base = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))
    return base / "ui" / BUNDLED_HTML


def prepare_html(source: Path, destination: Path, *, automation_activity=False) -> Path:
    """Copy on content change, adding only the single-account activity view."""
    if not source.is_file():
        raise FileNotFoundError("The installed executable is missing the Insta Cleaner interface.")
    incoming = source.read_bytes()
    if len(incoming) < 100_000:
        raise ValueError("The bundled interface is incomplete.")
    if automation_activity:
        # One statistics/history disclosure for this window's account only.
        marker = b"</body>"
        position = incoming.rfind(marker)
        if position < 0 or b"igcAutomationActivityPanel" in incoming:
            raise ValueError("The Windows activity panel cannot be inserted safely.")
        incoming = incoming[:position] + AUTOMATION_ACTIVITY_PANEL.encode("utf-8") + incoming[position:]
    if destination.is_file() and hashlib.sha256(destination.read_bytes()).digest() == hashlib.sha256(incoming).digest():
        return destination
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary = destination.with_name(destination.name + ".new")
    try:
        with temporary.open("wb") as f:
            f.write(incoming)
            f.flush()
            os.fsync(f.fileno())
        os.replace(temporary, destination)
    finally:
        temporary.unlink(missing_ok=True)
    return destination


def window_collector(home: Path, legacy: Path, workspace: str, *, developer=False) -> Collector:
    """Share the canonical WAL, never the two Windows robot Chrome sessions.

    A new second window may sign in separately, while the primary window keeps
    its exact historical on-disk Instagram browser identity across upgrades.
    This constructor does not open Chrome, sign in or write user files.
    """
    session_root = home if developer else legacy
    data_root = home / "audit-scratch" if developer else legacy / "profile-counts"
    return Collector(data_root, instagram_robot_session_path(session_root, workspace))


def chrome_path() -> Path:
    """Find installed Chrome without downloading anything or guessing an exe path."""
    candidates = [shutil.which("chrome"), shutil.which("chrome.exe")]
    for env in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA"):
        directory = os.environ.get(env)
        if directory:
            candidates.append(str(Path(directory) / "Google" / "Chrome" / "Application" / "chrome.exe"))
    for candidate in candidates:
        if candidate and Path(candidate).is_file():
            return Path(candidate)
    raise FileNotFoundError("Install Google Chrome to open Insta Cleaner and use its Instagram robot.")


def chrome_app_args(executable: Path, page: Path, workspace: Path, port: int, token: str, *, developer=False):
    if not (1 <= port <= 65535) or not token:
        raise ValueError("The local bridge has not been initialized.")
    url = page.resolve().as_uri() + "#igc-robot=" + str(port) + "." + token + ("&igc-developer=1" if developer else "")
    return [str(executable), "--no-first-run", "--no-default-browser-check",
            "--disable-background-mode", "--user-data-dir=" + str(workspace),
            "--app=" + url]


def acquire_single_instance(*, developer=False, workspace='primary'):
    """Block duplicate launches of ONE account slot; allow both slots simultaneously."""
    if sys.platform != "win32":
        return None
    import ctypes
    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    kernel32.CreateMutexW.argtypes = [ctypes.c_void_p, ctypes.c_bool, ctypes.c_wchar_p]
    kernel32.CreateMutexW.restype = ctypes.c_void_p
    kernel32.CloseHandle.argtypes = [ctypes.c_void_p]
    kernel32.CloseHandle.restype = ctypes.c_bool
    handle = kernel32.CreateMutexW(None, False, instance_mutex_name(workspace, developer=developer))
    if not handle:
        raise OSError("The Insta Cleaner instance could not be reserved.")
    if ctypes.get_last_error() == 183:
        kernel32.CloseHandle(handle)
        raise RuntimeError("This account window is already open. Choose the other available window at startup.")
    return handle


def release_single_instance(handle):
    if handle is not None and sys.platform == "win32":
        import ctypes
        ctypes.windll.kernel32.CloseHandle(handle)


class ChromeProcessExit(RuntimeError):
    """A nonzero Chrome exit is not a successful application lifecycle."""

    def __init__(self, exit_code: int):
        super().__init__("Chrome process returned a nonzero exit code.")
        self.exit_code = exit_code


def startup_error_message(phase: str, error: Exception) -> str:
    """Shareable, local-only failure evidence; never copy paths, tokens or raw exceptions."""
    hints = {
        "package": "Check that the official installer completed.",
        "chooser": "Restart and choose an available account window.",
        "slot_lock": "Use the existing account window or close it before reopening.",
        "prepare_ui": "Check the installation and available disk space.",
        "chrome_discovery": "Check that Google Chrome is installed.",
        "workspace_prepare": "Check that Windows allows access to the app's local storage.",
        "controller": "Restart Insta Cleaner to initialize the local controller.",
        "controller_start": "Restart Insta Cleaner to initialize the local controller.",
        "chrome_launch": "Check that Chrome can open normally.",
        "chrome_session": "Check that Chrome can open normally.",
        "shutdown": "Close the app and restart before opening another account window.",
        "healthcheck": "Check the official installation.",
        "smoke": "Check the installed application.",
    }
    phase = phase if phase in hints else "package"
    allowed = (ChromeProcessExit, FileNotFoundError, PermissionError, OSError,
               RuntimeError, ValueError, ImportError)
    kind = next((cls.__name__ for cls in allowed if type(error) is cls), "UnexpectedError")
    details = []
    winerror = getattr(error, "winerror", None)
    if type(winerror) is int and -0x80000000 <= winerror <= 0xffffffff:
        details.append(f"Windows code: 0x{winerror & 0xffffffff:08X}")
    if isinstance(error, ChromeProcessExit):
        details.append(f"Chrome exit code: {error.exit_code}")
    try:
        version = app_version()
        if not isinstance(version, str) or not 0 < len(version) <= 32 or any(
                char not in "0123456789." for char in version):
            version = "unknown"
    except Exception:
        version = "unknown"
    return "\n".join([
        "Insta Cleaner could not start or complete its session.",
        f"Version: {version}", f"Stage: {phase}", f"Error: {kind}", *details,
        "", hints[phase], "Do not clear browser or app data.",
        "If this repeats, copy this dialog (Ctrl+C) and share the diagnostic."
    ])


def alert(message: str) -> None:
    """User-visible startup errors for --windowed Windows binaries."""
    if sys.platform == "win32":
        import ctypes
        ctypes.windll.user32.MessageBoxW(None, message, APP_NAME, 0x10)
    else:
        print(message, file=sys.stderr)


def stop_safely(server) -> None:
    """Do not lose a just-clicked action when the application window closes."""
    actions = server.actions
    actions.stop_event.set()
    developer_actions = getattr(server, "dev_action_tests", None)
    developer_probe = getattr(server, "live_probe", None)
    live_relationships = getattr(server, "live_relationships", None)
    if live_relationships is not None:
        live_relationships.stop_event.set()
    if developer_actions is not None:
        developer_actions.stop_event.set()
    if developer_probe is not None:
        developer_probe.stop()
    # Stop/close both independently supervised Chrome contexts before exiting.
    # An identity-only robot cannot leave an untracked background browser.
    dual_lanes = getattr(server, "dual_robot_lanes", None)
    if dual_lanes is not None:
        dual_lanes.shutdown()
    dual_action_workspaces = getattr(server, "dual_action_workspaces", None)
    if dual_action_workspaces is not None:
        dual_action_workspaces.shutdown()
    server.collector.stop()
    jobs = [actions.worker, server.collector.worker]
    if live_relationships is not None:
        jobs.append(live_relationships.worker)
    if developer_actions is not None:
        jobs.append(developer_actions.worker)
    if developer_probe is not None:
        jobs.append(developer_probe.worker)
    for job in jobs:
        if job and job.is_alive():
            job.join(timeout=60)
    server.shutdown()
    server.server_close()


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Insta Cleaner Pro Windows con robot integrado")
    parser.add_argument("--healthcheck", action="store_true")
    parser.add_argument("--developer", action="store_true",
                        help="Launch isolated Developer Edition; diagnostics are read-only by default, with separately consented live action tests.")
    parser.add_argument("--workspace", choices=("primary", "secondary"),
                        help="Choose an isolated window directly; otherwise Windows asks at startup.")
    parser.add_argument("--smoke-startup", action="store_true",
                        help="Initialize the installed UI and local controller without Instagram.")
    parser.add_argument("--smoke-chooser", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args(argv)
    phase = "package"
    try:
        if args.smoke_chooser:
            phase = "chooser"
            for choice, expected in (("primary", "primary"), ("secondary", "secondary"), ("cancel", None)):
                if select_workspace(developer=args.developer, _smoke_choice=choice) != expected:
                    raise RuntimeError("Native account chooser smoke test selected the wrong window.")
            return 0
        source = bundled_html()
        if args.smoke_startup:
            phase = "smoke"
            # Test the REAL installed executable's file:// and local backend
            # startup path. No sign-in, network calls, browser automation, or
            # destructive workspace resets. Used by silent Setup acceptance.
            home = app_home() / "developer-edition" if args.developer else app_home()
            page = prepare_html(source, ui_document_path(home, args.workspace or "primary", BUNDLED_HTML),
                                automation_activity=not args.developer)
            if page.stat().st_size < 100_000:
                raise RuntimeError("The installed interface is incomplete.")
            browser = chrome_path()
            if not browser.is_file():
                raise FileNotFoundError("Chrome is required for the Windows app.")
            chrome_workspace = chrome_workspace_path(home, args.workspace or "primary")
            chrome_workspace.mkdir(parents=True, exist_ok=True)
            legacy = Path.home() / ".ig-cleaner-pro"
            manager = (None if args.developer else
                       WindowsUpdater(app_version(), home, legacy / "profile-counts"))
            collector = window_collector(
                home, legacy, args.workspace or "primary", developer=args.developer)
            server = build_server(collector, "installer-smoke-session-token", 0,
                                  updater=manager, developer_mode=args.developer,
                                  audit_root=legacy / "profile-counts")
            try:
                assert server.server_address[0] == "127.0.0.1"
            finally:
                server.server_close()
            print("PASS: installed UI origin, Chrome, workspace and loopback server.")
            return 0
        if args.healthcheck:
            phase = "healthcheck"
            if not source.is_file() or source.stat().st_size < 100_000:
                raise RuntimeError("The executable is missing the Desktop interface.")
            from playwright.sync_api import sync_playwright
            with sync_playwright() as playwright:
                if not playwright.chromium:
                    raise RuntimeError("The Chrome controller was not packaged with this app.")
            if not app_version():
                raise RuntimeError("The governed native release metadata is missing.")
            server = build_server(Collector(app_home() / "robot-data", app_home() / "instagram-browser"),
                                  "healthcheck-token")
            server.server_close()
            print("PASS: UI embebida, controlador Playwright y servidor local disponibles.")
            return 0

        phase = "chooser"
        workspace = args.workspace or (select_workspace(developer=args.developer) if sys.platform == "win32" else "primary")
        if workspace is None:
            return 0  # Explicit Cancel; do not start backend, browser or robot.
        phase = "slot_lock"
        mutex = acquire_single_instance(developer=args.developer, workspace=workspace)
        try:
            phase = "prepare_ui"
            home = app_home() / "developer-edition" if args.developer else app_home()
            page = prepare_html(source, ui_document_path(home, workspace, BUNDLED_HTML),
                                automation_activity=not args.developer)
            phase = "chrome_discovery"
            browser = chrome_path()
            phase = "workspace_prepare"
            chrome_workspace = chrome_workspace_path(home, workspace)
            chrome_workspace.mkdir(parents=True, exist_ok=True)
            # Keep the primary Windows robot session unchanged across upgrades;
            # each secondary-window robot has a separate Chrome login root.
            # Canonical owner/account-scoped action results remain shared.
            phase = "controller"
            legacy = Path.home() / ".ig-cleaner-pro"
            collector = window_collector(
                home, legacy, workspace, developer=args.developer)
            token = secrets.token_urlsafe(32)
            updater = (None if args.developer else
                       WindowsUpdater(app_version(), home, legacy / "profile-counts"))
            server = build_server(
                collector, token, 0, updater=updater,
                developer_mode=args.developer, audit_root=legacy / "profile-counts")
            phase = "controller_start"
            worker = threading.Thread(target=server.serve_forever, daemon=True)
            try:
                worker.start()
            except Exception:
                # A bound loopback socket must not outlive a failed startup.
                # Thread.start failed: serve_forever never began, so calling
                # shutdown() here would block indefinitely. Close only socket.
                server.server_close()
                raise
            try:
                # Update discovery is optional and may fail (offline Windows,
                # blocked thread creation, denied updater cache). It must not
                # strand the local action controller or prevent app startup.
                if updater is not None:
                    try:
                        updater.check()
                    except Exception as error:
                        print("Insta Cleaner: update check unavailable (" +
                              type(error).__name__ + "); launching installed version.",
                              file=sys.stderr)
                phase = "chrome_launch"
                chrome = subprocess.Popen(chrome_app_args(
                    browser, page, chrome_workspace, server.server_port, token,
                    developer=args.developer))
                phase = "chrome_session"
                exit_code = chrome.wait()
                if exit_code != 0:
                    raise ChromeProcessExit(exit_code)
                phase = "shutdown"
            finally:
                # Protect update discovery, process spawn and window lifecycle.
                # Even when Chrome cannot start, stop both robot lanes and
                # release the loopback listener before freeing the slot mutex.
                stop_safely(server)
            return 0
        finally:
            release_single_instance(mutex)
    except Exception as exc:
        alert(startup_error_message(phase, exc))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
