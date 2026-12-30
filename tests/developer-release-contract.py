#!/usr/bin/env python3
"""Owner-requested retirement contract: never ship standalone Developer binaries.

The historical Developer source may remain for archive/migration, but release
tasks cannot resurrect it or silently weaken stable production validation.
"""
import json
import re
from pathlib import Path
from release_artifact_policy import artifact_release_tag

root=Path(__file__).resolve().parents[1]
read=lambda p:(root/p).read_text(encoding="utf-8")
# A stable-only publisher is insufficient when ordinary PR CI still builds
# a second product. Reject the variant at its source and every workflow route.
gradle=read("android/app/build.gradle.kts")
assert not re.search(r'create\s*\(\s*["\']developer["\']',gradle,re.I), "Retired Android Developer Gradle variant remains buildable"
for token in ("IGC_ANDROID_SIGNED_DEVELOPER_REQUIRED", "igcAndroidTestBuildType",
              'applicationIdSuffix = ".developer"', 'versionNameSuffix = "-developer"'):
    assert token not in gradle, "Retired Android Developer configuration: "+token
assert not (root/"tools/run_android_developer_ui.sh").exists(), "Retired Android Developer emulator entry point remains executable"
assert not (root/".github/workflows/android-developer-edition.yml").exists(), "Retired Android Developer workflow remains active"
assert not (root/"android/app/src/androidTest/java/com/michelslab/igcleaner/DeveloperEditionTest.java").exists(), "Developer-only installed test remains in official instrumentation"
for path in (root/".github/workflows").glob("*"):
    if path.suffix not in (".yaml",".yml"):
        continue
    content=path.read_text(encoding="utf-8")
    for token in ("assembleDeveloper", "bundleDeveloper", "app-developer.apk",
                  "run_android_developer_ui.sh", "IGC_ANDROID_SIGNED_DEVELOPER_REQUIRED",
                  "igcAndroidTestBuildType=developer"):
        assert token.lower() not in content.lower(), f"Retired Android build route: {path.name}: {token}"
# Windows preview had the same independent installer bypass.
for retired in ("tools/build_windows_developer_installer.ps1",
                "tools/test_windows_developer_installer.ps1",
                "packaging/windows-installer/InstaCleanerProDeveloper.iss"):
    assert not (root/retired).exists(), "Retired Windows Developer build path: "+retired
for path in (root/".github/workflows").glob("*"):
    if path.suffix not in (".yaml",".yml"):
        continue
    for token in ("build_windows_developer_installer.ps1", "test_windows_developer_installer.ps1",
                  "IG-Cleaner-Pro-Windows-Developer-Setup", "InstaCleanerProDeveloper.iss"):
        assert token.lower() not in path.read_text(encoding="utf-8").lower(), f"Retired Windows build route: {path.name}: {token}"
windows=read(".github/workflows/profile-counts-windows-preview.yml")
for token in ("tools/build_windows_installer.ps1", "tools/test_windows_installer_wizard.ps1",
              "tools/test_windows_installer.ps1", "-VerifyPublishedUpgrade",
              "Retain Windows installer diagnostics even on failed QA"):
    assert token in windows, "Official Windows installer validation missing: "+token
# The public signing, installed UI and stable release checks must remain.
ci=read(".github/workflows/ci.yml")
for token in ("gradle :app:assembleRelease", "gradle :app:assembleDebug",
              "Smoke-test production signing plumbing", "apksigner",
              "com.michelslab.igcleaner"):
    assert token in ci, "Public Android CI validation missing: "+token
assert "tests/developer-release-contract.py" in ci, "Retirement regression must run in normal PR CI"
assert (root/"android/app/src/androidTest/java/com/michelslab/igcleaner/OfficialAndroidIdentityTest.java").exists()
manifest=json.loads(read("release/distribution-manifest.json"))
request=json.loads(read(".michelslab/release-request.json"))
tag=artifact_release_tag(manifest,request)
assert tag.startswith("v120.")
policy=manifest["releasePolicy"]
assert policy["requireDeveloperTwinAssets"] is False
assert policy["requireDeveloperAndroidProductionSigning"] is False
assert policy["requireDeveloperWindowsIndependentInstallTest"] is False
assert "androidDeveloper" not in manifest["channels"]
assert "windowsDeveloper" not in manifest["channels"]
workflow=read(".github/workflows/release.yml")
for prohibited in (
    "android-developer-qa:", "assembleDeveloper",
    "windows_developer_artifact", "android_developer_artifact",
    "build_windows_developer_installer.ps1", "test_windows_developer_installer.ps1",
    "IG-Cleaner-Pro-Windows-Developer-Setup-v*.exe",
    "IGC_ANDROID_SIGNED_DEVELOPER_REQUIRED: \"true\"",
    "app-developer.apk"
):
    assert prohibited not in workflow, "Cancelled Developer publication resurfaced: "+prohibited
assert "needs: [release-request-gate, rendered-ui-qa, windows-robot]" in workflow
assert "gradle -p android :app:assembleRelease" in workflow
assert "tools/verify_production_android_coinstall.sh" in workflow
assert "gh release create" in workflow
print("PASS: stable-only Windows/Android publisher retains release safety checks, no Developer twins")
