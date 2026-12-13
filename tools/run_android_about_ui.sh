#!/usr/bin/env bash
set -euo pipefail

gradle -p android :app:assembleDebug :app:assembleDebugAndroidTest
adb install -r android/app/build/outputs/apk/debug/app-debug.apk
adb install -r android/app/build/outputs/apk/androidTest/debug/app-debug-androidTest.apk
mkdir -p artifacts/visual/android

# Hosted debug emulator only: keep the display interactive across viewport changes.
# This does not change the application or bypass a screenshot/focus requirement.
adb shell svc power stayon true

# This is separate, explicitly rejected diagnostic evidence from the
# synthetic debug emulator; it can never satisfy the release visual gate.
capture_failure() {
  local viewport="$1"
  local dir="artifacts/android-about-diagnostics/$viewport"
  mkdir -p "$dir"
  cp "artifacts/visual/android/instrumentation-$viewport.txt" "$dir/instrumentation.txt" || true
  adb logcat -d -t 500 > "$dir/logcat.txt" 2>&1 || true
  adb shell dumpsys window windows > "$dir/window-state.txt" 2>&1 || true
  adb shell dumpsys gfxinfo com.michelslab.igcleaner.beta > "$dir/gfxinfo.txt" 2>&1 || true
  adb exec-out screencap -p > "$dir/post-instrumentation-screen.png" 2>"$dir/screencap-error.txt" || true
  echo "Rejected debug-emulator diagnostics only; not release evidence." > "$dir/REJECTED.txt"
}

# External Pixel Launcher ANR covered the app on run 49080312361.
# Recover only that exact process before instrumentation; never dismiss app
# ANRs or retry failed application tests. Three clean inventories are required.
prepare_launcher() {
  local viewport="$1" state headers attempt clean=0 recovered=0
  local dir="artifacts/android-about-diagnostics/$viewport"
  local launcher="com.google.android.apps.nexuslauncher"
  mkdir -p "$dir"
  for attempt in 1 2 3 4 5 6; do
    if ! state="$(adb shell dumpsys window windows)" ||
        ! headers="$(grep -E '^[[:space:]]*Window #[0-9]+ Window\{' <<< "$state")"; then
      echo "::error::Cannot inspect emulator windows before $viewport"
      return 1
    fi
    printf '%s\n' "$state" > "$dir/preflight-window-$attempt.txt"
    # Only window headers identify distinct windows. Surface/debug lines repeat
    # ANR titles with different suffixes and are not separate error dialogs.
    if grep -E 'Application Not Responding:|Application Error:' <<< "$headers" \
        | grep -Fv "Application Not Responding: $launcher}" >/dev/null; then
      echo "::error::Unexpected system/app error window before $viewport"
      return 1
    fi
    if grep -Fq "Application Not Responding: $launcher}" <<< "$headers"; then
      if [[ "$recovered" -eq 1 ]]; then
        echo "::error::Pixel Launcher ANR persists after one isolated restart"
        return 1
      fi
      echo "Recovering external Pixel Launcher ANR before $viewport instrumentation"
      adb shell am force-stop "$launcher" || return 1
      adb shell am start -W -a android.intent.action.MAIN \
        -c android.intent.category.HOME -p "$launcher" || return 1
      recovered=1
      clean=0
    else
      clean=$((clean + 1))
      if [[ "$clean" -ge 3 ]]; then
        return 0
      fi
    fi
    sleep 1
  done
  echo "::error::Emulator launcher did not remain free of error dialogs"
  return 1
}

for viewport in compact wide; do
  if [[ "$viewport" == compact ]]; then
    adb shell wm size 720x1280
    adb shell wm density 320
  else
    adb shell wm size 1080x1920
    adb shell wm density 320
  fi
  # Run visual QA in a fresh instrumentation process before the other tests.
  # The other 15 tests still execute at each viewport; no test is removed.
  adb shell am force-stop com.michelslab.igcleaner.beta
  adb shell input keyevent KEYCODE_WAKEUP
  adb shell wm dismiss-keyguard
  sleep 3
  logfile="artifacts/visual/android/instrumentation-$viewport.txt"
  : > "$logfile"
  if ! prepare_launcher "$viewport"; then
    capture_failure "$viewport"
    exit 1
  fi
  for suite in visual functional; do
    if [[ "$suite" == visual ]]; then
      selector=class
      expected=2
    else
      selector=notClass
      expected=15
    fi
    suite_log="artifacts/visual/android/instrumentation-$viewport-$suite.txt"
    if ! adb shell am instrument -w -r -e viewport "$viewport" \
         -e "$selector" com.michelslab.igcleaner.AboutRenderTest \
         com.michelslab.igcleaner.beta.test/androidx.test.runner.AndroidJUnitRunner \
         | tee "$suite_log" | tee -a "$logfile"; then
      capture_failure "$viewport"
      adb logcat -d -t 200 | tail -100 || true
      exit 1
    fi
    if ! grep -Eq "^OK \($expected tests\)[[:space:]]*$" "$suite_log"; then
      echo "::error::Android $suite instrumentation did not report exactly $expected tests for $viewport"
      capture_failure "$viewport"
      adb logcat -d -t 200 | tail -100 || true
      exit 1
    fi
  done
done

# Scoped external Android/data extraction can fail even when all 17 installed
# UI tests passed. Read only debug-APK-owned private evidence with run-as.
# The helper is fail-closed, validates all four PNG headers/dimensions and
# never publishes a partial set; downstream visual QA verifies real pixels.
python3 tools/collect_android_about_screenshots.py \
  --adb adb \
  --package com.michelslab.igcleaner.beta \
  --out artifacts/visual/android/igc-ui-capture
test "$(find artifacts/visual/android/igc-ui-capture -maxdepth 1 -name '*.png' | wc -l)" -eq 4
echo 'SUCCESS: four DISTINCT installed Android Home and About screenshots (two actual sizes) captured and transferred'
