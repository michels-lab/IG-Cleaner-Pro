#!/usr/bin/env python3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

main = (ROOT / "android/app/src/main/java/com/michelslab/igcleaner/MainActivity.java").read_text(encoding="utf-8")
gradle = (ROOT / "android/app/build.gradle.kts").read_text(encoding="utf-8")
nav = (ROOT / "android/app/src/main/res/menu/bottom_nav.xml").read_text(encoding="utf-8")
layout = (ROOT / "android/app/src/main/res/layout/activity_main.xml").read_text(encoding="utf-8")
account = (ROOT / "android/app/src/main/res/layout/screen_account.xml").read_text(encoding="utf-8")
sync_api = (ROOT / "android/app/src/main/java/com/michelslab/igcleaner/SyncApi.java").read_text(encoding="utf-8")
account_layout = (ROOT / "android/app/src/main/res/layout/screen_account.xml").read_text(encoding="utf-8")
sync_api = (ROOT / "android/app/src/main/java/com/michelslab/igcleaner/SyncApi.java").read_text(encoding="utf-8")

# The mobile shell must own real system-bar insets so bottom controls are not clipped.
for token in (
    "WindowInsetsCompat.Type.statusBars()",
    "WindowInsetsCompat.Type.navigationBars()",
    "targetHeight = navBaseHeight + navigation.bottom",
    "bottomNav.setPadding(",
):
    assert token in main, f"Android inset protection missing: {token}"

# Native Focus creation must not require Desktop to construct every batch.
for token in (
    "showCreateFocusDialog",
    "showFocusSizeDialog",
    "createFocusBatch",
    'String[] modules = {"main", "mutual", "followers", "pending"}',
    'int[] values = {20, 30, 40}',
    '"focus_batches"',
    '"focus_batch_items"',
    "syncedReviewStateAvailable",
):
    assert token in main, f"Android Focus autonomy contract missing: {token}"

assert 'implementation("androidx.swiperefreshlayout:swiperefreshlayout:1.1.0")' in gradle
for nav_id in ("navHome", "navReview", "navFocus", "navActivity", "navProfile"):
    assert f'@+id/{nav_id}' in nav, f"Bottom navigation entry missing: {nav_id}"

assert 'android:layout_height="80dp"' in layout
assert 'app:menu="@menu/bottom_nav"' in layout

# Native Android must expose the same synchronized-data privacy controls as Desktop.
for token in (
    "SYNC_TABLES",
    "exportSyncedCloudData",
    "confirmDeleteSyncedCloudData",
    "deleteSyncedCloudData",
    "fetchAllCloudRows",
    "saveBytesToDownloads",
    'api.deleteUnscoped(table + "?user_id=not.is.null")',
    "api.logout()",
):
    assert token in main, f"Android synced-data privacy contract missing: {token}"

for token in ("exportCloudData", "deleteCloudData"):
    assert f'@+id/{token}' in account_layout, f"Android account privacy control missing: {token}"

# Native and embedded HTML must not reuse an already rotated JWT after expiry.
for token in ("private long expiresAt;", "tokenExpiry(JSONObject result)",
              "expiresAt <= System.currentTimeMillis() / 1000L + 90",
              "refreshSession(); // One bounded preflight",
              ".putLong(\"expires_at\", expiresAt)",
              "nativeSessionIsNewer()", "incomingExpiry <= expiresAt"):
    assert token in sync_api, f"Native JWT refresh contract missing: {token}"

for token in ("requestScopeEpoch", "captureRequestScope(tableQuery)", "scopeQuery(tableQuery, scope.profile)",
              "tokenForRequest(scope, allowRefresh)", "ensureRequestScope(scope)",
              "refreshForRequest(scope)", "Bearer \" + requestToken",
              "raw(method, path, body, true, headers, scope, false)"):
    assert token in sync_api, f"Native request scope fence missing: {token}"

assert 'public void delete(String tableQuery)' in sync_api
assert '"DELETE"' in sync_api
for token in ("scopeQuery(String query, String profile)", '"instagram_" + table',
              'activeInstagramProfile', 'account_key=eq.', 'setInstagramProfile'):
    assert token in sync_api, f"Android multi-Instagram scoped transport missing: {token}"
for token in ("showInstagramProfileManager", "addInstagramProfile",
              "labelLegacyInstagramProfile", "changeInstagramProfile",
              "api.getUnscoped", "api.deleteUnscoped", "instagram_accounts"):
    assert token in main, f"Android multi-Instagram workspace management missing: {token}"
for token in ("@+id/selectInstagramProfile", "@+id/activeInstagramProfile"):
    assert token in account_layout, f"Android active Instagram selection UI missing: {token}"


# Native About must not regress to a text-only dialog.
about = (ROOT / "android/app/src/main/res/layout/dialog_about.xml").read_text(encoding="utf-8")
for token in (
    "@drawable/ig_official_app_icon",
    "@drawable/ig_about_portrait",
    "@drawable/ig_about_studio",
    "TOOLS WITH IDENTITY.",
    "Michel Armando Duarte Flores",
    "Michel’s Lab",
    "@+id/aboutInstagram",
    "@+id/aboutFacebook",
    "@+id/aboutLinkedin",
    "@+id/aboutGithub",
    "@+id/aboutEmail",
    "@+id/aboutPairRow",
    "@+id/aboutProductImage",
    "@+id/aboutDeveloperInfo",
    "@+id/aboutPortraitSocialRow",
    "@+id/aboutVersion",
):
    assert token in about, f"Native About contract missing: {token}"
for token in ("R.layout.dialog_about", "bindAboutLink(", "Intent.ACTION_VIEW", "getPackageManager().getPackageInfo"):
    assert token in main, f"Native About behavior missing: {token}"
for asset in (
    "android/app/src/main/res/drawable-nodpi/ig_about_portrait.jpg",
    "android/app/src/main/res/drawable-nodpi/ig_about_studio.png",
):
    assert (ROOT / asset).is_file(), f"Missing canonical About asset: {asset}"

# Protect the user's actual layout contract, not the obsolete tiny portrait
# + square studio card from v120.36.
for id in ("aboutPairRow", "aboutProductImage", "aboutStudioImage",
           "aboutDeveloperInfo", "aboutPortraitSocialRow", "aboutPortraitImage", "aboutSocialGrid"):
    assert f'@+id/{id}' in about, f"About composition missing: {id}"
assert 'android:layout_width="132dp" android:layout_height="216dp"' in about
assert 'android:orientation="horizontal"' in about
assert not (ROOT / "android/app/src/main/res/menu/top_app_bar.xml").exists(), "Obsolete overflow menu must be removed"
assert 'R.id.actionTools' not in main, "Removed Advanced tools must not open a generic workspace"
assert 'app:menu="@menu/top_app_bar"' not in layout
assert '@+id/headerAboutButton' in layout and '@+id/headerSyncButton' in layout
assert 'android:text="About"' in layout
assert 'aboutAction.setOnClickListener(view -> showAbout())' in main
# The public build keeps Sync; the separate Developer APK must refuse writes
# in the native click handler rather than exposing the former unconditional call.
assert 'syncAction.setOnClickListener(view -> {' in main
assert 'if (isDeveloperEdition()) {' in main
assert 'Developer Edition: automatic cloud writes are disabled.' in main
assert '} else syncNow();' in main
assert 'brandContext.setOnClickListener(view -> showInstagramProfileManager())' in main, "Account switch must be available from native header"
assert 'brandContext.setContentDescription("Switch Instagram profile: "' in main, "Account switch requires accessible name"
assert 'android:id="@+id/brandContext"' in layout and 'android:focusable="true"' in layout, "Header profile switch must remain tappable"

assert '@+id/appBrandTitle' in layout
assert 'activeAboutDialog' in main
instrumentation = ROOT / "android/app/src/androidTest/java/com/michelslab/igcleaner/AboutRenderTest.java"
assert instrumentation.is_file(), "Must have a runnable About screenshot test"
testcode = instrumentation.read_text(encoding="utf-8")
for token in ("getGlobalVisibleRect", "requireVisibleView(dialog.findViewById(R.id.aboutProductImage)",
              "requireVisibleView(dialog.findViewById(R.id.aboutStudioImage)",
              "requireVisibleView(dialog.findViewById(R.id.aboutPortraitImage)",
              "requireVisibleView(dialog.findViewById(res),id,140,66)",
              "R.id.headerAboutButton",
              "aboutInstagram", "aboutFacebook", "aboutLinkedin", "aboutGithub", "aboutEmail",
              "screenshot(scenario,\"about\",\"complete\",homeFrame)",
              "registerFrameCommitCallback", "hasWindowFocus()",
              "differentContent(previousSurface, candidate)"):
    assert token in testcode, f"Missing actual About render test assertion: {token}"
# Exact same-dialog author, studio and social content is one rendered UI state.
# Never relabel identical About pixels as three independent screenshots.
home_capture = 'screenshot(scenario,"home","initial",null)'
about_capture = 'screenshot(scenario,"about","complete",homeFrame)'
assert testcode.count(home_capture) == testcode.count(about_capture) == 1
assert testcode.index(home_capture) < testcode.index(about_capture), "Home must precede About in the real transition"
for redundant in ('"about","author"', '"about","studio"', '"about","socials"'):
    assert redundant not in testcode, "Duplicate unchanged About screenshot regression"


# Native Focus dates, history, Double Check and cycle must be runtime-testable.
insights = (ROOT / "android/app/src/main/java/com/michelslab/igcleaner/FocusInsights.java").read_text(encoding="utf-8")
focus_test_file = ROOT / "android/app/src/androidTest/java/com/michelslab/igcleaner/FocusInsightsTest.java"
assert focus_test_file.is_file(), "Focus insight instrumented test absent"
focus_test = focus_test_file.read_text(encoding="utf-8")
for token in ("You followed:", "Followed you:", "Request sent:", "Last review:",
              "History:", "not verified", "batchHistory", "NOT VERIFIED",
              "Follow order: unknown across different snapshots", "(saved batch)",
              "Review: recorded timestamp not verified", "Relationship: NOT VERIFIED · follower coverage unknown"):
    assert token in insights, f"Missing synchronized Focus field: {token}"
for token in ("createDoubleCheckBatch", "fetchDoubleCheckCycle", "persistDoubleCheckCycle",
              "focus_double_check_cycle", "renderDoubleCheckStats",
              "createFocusHistoryCard", "FocusInsights.detail(this, item",
              "Confirm Double Check", "setSingleChoiceItems(decisions"):
    assert token in main, f"Native Double Check/last-batch missing: {token}"
for token in ("followingAndFollowerDatesHaveCorrectDirectionAndHistory",
              "oldDesktopBatchDatesSurviveNewSnapshotAndUnknownsStayUnknown",
              "pendingAndLastBatchUseOwnDatesAndSourceDevice",
              "doubleCheckRequiresFollowingConfirmationAndPrioritizesStaleThenOldest"):
    assert token in focus_test, f"Missing runtime Focus insight QA: {token}"
# 15 existing public tests + two request-scope cases + one Double Check eligibility case.
request_scope_tests = (ROOT / "android/app/src/androidTest/java/com/michelslab/igcleaner/RememberedAccountSwitchTest.java").read_text(encoding="utf-8")
for token in ("scopedTransportDiscardsLateSuccessAndNeverRefreshesDifferentOwner",
              "sameScopeRefreshRetainsFrozenPathAndUpsertDoesNotMutateInput"):
    assert token in request_scope_tests, f"Missing native request-scope instrumentation: {token}"
visual_runner = (ROOT / "tools/run_android_about_ui.sh").read_text(encoding="utf-8")
# Visual isolation must keep the entire public inventory: both About tests
# plus all other classes, including the flavor-specific skipped tests.
for token in ('for viewport in compact wide', 'for suite in visual functional',
              'selector=class', 'expected=2', 'selector=notClass', 'expected=16',
              '-e "$selector" com.michelslab.igcleaner.AboutRenderTest'):
    assert token in visual_runner, f"Android instrumentation coverage missing: {token}"
assert 'if ! grep -Eq "^OK ' in visual_runner, "Each native suite must prove its exact test count"
assert visual_runner.index('for suite in visual functional') < visual_runner.index('python3 tools/collect_android_about_screenshots.py')
print("Android UX/Focus/privacy/About regression contract passed.")

# Real Home screens must now be checked in the packaged Android runtime.
assert 'realHomeRendersNavigationAndWorkspace' in testcode
assert home_capture in testcode and 'R.id.bottomNav' in testcode

# Native exports are staged and are not reported as successful until publish.
for token in ("MediaStore.Downloads.IS_PENDING, 1", "MediaStore.Downloads.IS_PENDING, 0",
              "ExportTransaction.write(bytes", "Files.move(staged.toPath(), target.toPath())",
              "Files.deleteIfExists(staged.toPath())", "getContentResolver().delete(outUri, null, null)"):
    assert token in main, f"Native export staging missing: {token}"
assert main.count("ExportTransaction.write(bytes") == 2
# Historical values are not rewritten; translate generated captions at display time.
for token in ('displayInstagramLabel(instagramProfileName(row))',
              'displayInstagramLabel(api.getInstagramProfileLabel())',
              '.put("label", "Datos anteriores")',
              'String[] codes = {"reviewed", "keep", "suspicious_keep"}'):
    assert token in main, f"Native display/persisted state boundary missing: {token}"
for token in ('"Cancelar"', '"Asignar datos anteriores"', '"Confirmar Double Check"',
              '"Ciclo Double Check completado"', '"Toca para abrir en Instagram"'):
    assert token not in main, f"Untranslated Android UI: {token}"

# Installed runtime must exercise the real native export adapter and not merely the JDK helper.
export_test = (ROOT / "android/app/src/androidTest/java/com/michelslab/igcleaner/NativeExportTest.java").read_text(encoding="utf-8")
for token in ('saveBytesToDownloads', 'assertArrayEquals', 'IS_PENDING', 'assertNotEquals', 'failed export left a row'):
    assert token in export_test, f"Native installed export regression missing: {token}"

# Confirmation context must survive asynchronous dialogs unchanged and reject A-B-A.
for token in ('final AtomicLong nativeAccountEpoch', 'scope.matches(api.hasSession()',
              'showFinalInstagramDeleteConfirmation(key, username, label, scope)',
              'deleteSyncedCloudData(scope)', 'fetchAllCloudRows(table, scope)',
              'fetchInstagramProfileCloudRows(table, key, scope)',
              'if (!isCurrentNativeScope(scope)) return;'):
    assert token in main, f"Native account operation scope guard missing: {token}"
for marker in ('api.deleteInstagramProfile(key, username);', 'api.deleteUnscoped(table + "?user_id=not.is.null");'):
    position = main.index(marker)
    assert 'requireNativeScope(scope);' in main[max(0, position-100):position], "Mutation lacks immediate scope guard"
assert 'MediaStore.QUERY_ARG_MATCH_PENDING' in export_test, "Fixture must inspect pending rows, not merely visible exports"

# No native cache/selection may derive its active namespace from Java's 32-bit email hash.
assert "NativeAccountScope.storageWorkspaceKey(api.getEmail(), api.getInstagramProfile())" in main
assert "NativeAccountScope.storageWorkspaceKey(api.getEmail(), profileKey)" in main
assert "NativeAccountScope.storageOwnerKey(getEmail())" in sync_api
assert "needsInstagramProfileSelection()" in sync_api
assert "if (!isCurrentNativeScope(selectionScope)) return;" in main
assert "|| !isCurrentNativeScope(summaryScope)" in main
assert 'if (!requireConfirmedInstagramWorkspace()) return;' in main
assert "JSONArray restoredFollowing = new JSONArray(following);" in main
assert main.index("JSONObject restoredState = state.isBlank()") < main.index("syncedFollowing = restoredFollowing;")

# Auth owner and token pair must be checked before any persisted or active owner change.
assert "saveSession(result, requestedEmail, true)" in sync_api
assert "saveSession(result, expectedOwner, true)" in sync_api
assert "refreshToken = result.optString" not in sync_api
assert "api.setEmail(textOf(emailInput))" not in main
assert "new WorkspaceBridge(workspaceWebView)" in main
assert "Cannot change the owner of an active session." in sync_api
