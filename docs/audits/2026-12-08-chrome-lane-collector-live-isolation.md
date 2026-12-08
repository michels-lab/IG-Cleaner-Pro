# Chrome lane isolation for Profile Counts, Live Relationships, and Developer Probe

## Root cause

`ActionRobot` (`tools/profile_actions.py`) and `DualActionWorkspaces` / `DualRobotLanes` already acquire an OS-level `ChromeLaneLease(session_dir)` (`tools/chrome_lane_interlock.py`) before launching Playwright against a persistent Chrome `user_data_dir`. However, three other browser workers sharing the same `session_dir` (or `browser_dir`) launched `pw.chromium.launch_persistent_context` without acquiring `ChromeLaneLease`:

1. `Collector._run` in `tools/profile_counts_bridge.py`
2. `LiveRelationships._run_with_lease` in `tools/live_relationship_snapshot.py`
3. `DeveloperLiveProbe._run` in `tools/developer_live_probe.py`

In-process thread checks (`browser_admission` / `worker.is_alive()`) do not protect across separate OS processes (for example, Public + Developer Windows editions or a second local bridge process) or against `ActionRobot.open_profile`, which also acquires `ChromeLaneLease(session)`. Additionally, `browser.close()` must finish before `ChromeLaneLease` is released so a subsequent process cannot attach to the same Chrome profile while it is still shutting down.

## Changes

- `tools/profile_counts_bridge.py` (`Collector._run`): acquires `ChromeLaneLease(self.session_dir)` before importing/calling `sync_playwright`, closes `browser` inside the lease context, and fails closed with `status="error"` (or `"paused"` if `stop_signal` is set) on `ChromeLaneBusy`.
- `tools/live_relationship_snapshot.py` (`LiveRelationships._run_with_lease`): acquires `ChromeLaneLease(self.session_dir)` inside `_run_with_lease`, fails closed with `status="blocked"` (or `"paused"` if `stop_event` is set) on `ChromeLaneBusy`, and guarantees `ActionLease.release()` in `finally:`.
- `tools/developer_live_probe.py` (`DeveloperLiveProbe._run`): acquires `ChromeLaneLease(self.browser_dir)`, closes `browser` inside the lease context, and records `BROWSER_START_FAILED` without calling `sync_playwright` on `ChromeLaneBusy`.
- Wired `tests/test_chrome_lane_collector_live_isolation.py` into `.github/workflows/ci.yml` and `.github/workflows/profile-counts-ci.yml`.

## Evidence

- `tests/test_chrome_lane_collector_live_isolation.py` (4/4 OK): cross-process `ChromeLaneLease` child-process lock blocks `Collector._run`, `LiveRelationships._run_with_lease` (verifying `ActionLease.release()`), and `DeveloperLiveProbe._run` before `sync_playwright`; verifies `Collector._run` holds `ChromeLaneLease` while running and releases it on exit.
- Regression suites passed locally on Windows Python 3.12: `test_profile_counts_bridge.py` (19/19), `test_live_relationship_snapshot.py` (9/9), `test_developer_live_probe.py` (5/5), `test_robot_interlock.py` (6/6), `test_historical_recheck.py` (8/8).
- No live Instagram session, user export, or release action was executed. [Progress](../PROJECT_PROGRESS.md)
