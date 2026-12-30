param(
  [Parameter(Mandatory=$true)][string]$Installer,
  [Parameter(Mandatory=$true)][string]$Version,
  [string]$PreviousInstaller = '',
  [switch]$VerifyPublishedUpgrade
)
$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest
$setup = (Resolve-Path $Installer).Path
$prefix = Join-Path $env:RUNNER_TEMP ("igc-installed-" + $Version)
$log = Join-Path $env:RUNNER_TEMP "igc-installer-install.log"
New-Item -ItemType Directory -Force $prefix | Out-Null
# Keep a sentinel outside the installation directory to prove uninstall/update
# do not erase real user app data or historical robot state.
$state = Join-Path $env:LOCALAPPDATA "Michels Lab\Insta Cleaner Pro"
New-Item -ItemType Directory -Force $state | Out-Null
$marker = Join-Path $state "installer-test-user-data-do-not-delete.txt"
"must-survive-installer-and-uninstall" | Set-Content -Path $marker -Encoding utf8
$legacy = Join-Path $env:USERPROFILE ".ig-cleaner-pro"
$legacyWasPresent = Test-Path $legacy
. (Join-Path $PSScriptRoot "installer_process_guard.ps1")
function RunBounded($path, [string[]]$arguments, $label, [int]$timeout = 150) {
  Invoke-IgcBoundedProcess -Path $path -Arguments $arguments -Label $label -TimeoutSeconds $timeout
}
$recoveryFixture = $env:GITHUB_ACTIONS -eq 'true'
$recoveryManifest = Join-Path $env:RUNNER_TEMP ("igc-recovery-fixture-" + [guid]::NewGuid().ToString('N') + ".json")
function CheckRecoveryFixture($mode) {
  if ($recoveryFixture) {
    python (Join-Path $PSScriptRoot '..\tests\windows-installed-recovery-fixture.py') $mode --home $state --manifest $recoveryManifest
    if ($LASTEXITCODE -ne 0) { throw "Native recovery fixture $mode failed." }
  }
}
function CheckBrowserFixture($mode) {
  if ($PreviousInstaller) {
    python (Join-Path $PSScriptRoot '..\tests\windows-installed-recovery-fixture.py') $mode --home $state --manifest $browserManifest
    if ($LASTEXITCODE -ne 0) { throw "Installed browser fixture $mode failed." }
  }
}
$browserManifest = Join-Path $env:RUNNER_TEMP ("igc-browser-migration-fixture-" + [guid]::NewGuid().ToString('N') + ".json")
$previousDigest = $null
$devMenu = Join-Path $env:APPDATA "Microsoft\Windows\Start Menu\Programs\Insta Cleaner Pro - Developer Edition.lnk"
$devDesktop = Join-Path ([Environment]::GetFolderPath('DesktopDirectory')) "Insta Cleaner Pro - Developer Edition.lnk"
$devState = Join-Path $state "developer-edition"
$devMarker = Join-Path $devState "installer-test-retired-developer-data.txt"
try {
  if ($VerifyPublishedUpgrade -or $PreviousInstaller) {
    if (!$recoveryFixture) { throw "Published-artifact migration fixture is GitHub Actions only." }
    $policy = (Get-Content (Join-Path $PSScriptRoot '..\release\distribution-manifest.json') -Raw | ConvertFrom-Json).releasePolicy
    $previousTag = $policy.currentStableRelease
    $previousHash = $policy.lastPublishedSetupSha256
    # Same-version source previews after publication still need the real
    # official-artifact migration. The publisher separately enforces a new tag.
    if ($previousTag -notmatch '^v[0-9]+\.[0-9]+$' -or $previousHash -notmatch '^[a-f0-9]{64}$') {
      throw "Invalid published Setup migration baseline."
    }
    if (!$PreviousInstaller) {
      $PreviousInstaller = Join-Path $env:RUNNER_TEMP ("IG-Cleaner-Pro-Windows-Setup-$previousTag-published.exe")
      Invoke-WebRequest -Uri "https://github.com/michels-lab/IG-Cleaner-Pro/releases/download/$previousTag/IG-Cleaner-Pro-Windows-Setup-$previousTag.exe" -OutFile $PreviousInstaller -TimeoutSec 120
    }
  }
  if ($PreviousInstaller) {
    if (!$recoveryFixture) { throw "Published-artifact migration fixture is GitHub Actions only." }
    $previousSetup = (Resolve-Path -LiteralPath $PreviousInstaller).Path
    if ((Get-FileHash -LiteralPath $previousSetup -Algorithm SHA256).Hash.ToLowerInvariant() -ne $previousHash) {
      throw "Published $previousTag Setup checksum mismatch."
    }
    RunBounded $previousSetup @('/VERYSILENT','/SUPPRESSMSGBOXES','/NORESTART','/SP-',('/DIR="'+$prefix+'"')) 'Published $previousTag Setup'
    $previousExe = Join-Path $prefix "InstaCleanerPro.exe"
    $previousDigest = (Get-FileHash -LiteralPath $previousExe -Algorithm SHA256).Hash
    RunBounded $previousExe @('--healthcheck') 'Published installed binary' 75
    RunBounded $previousExe @('--smoke-startup') 'Published primary origin' 100
    RunBounded $previousExe @('--smoke-startup','--workspace','secondary') 'Published secondary origin' 100
    CheckBrowserFixture 'browser-seed'
    CheckBrowserFixture 'browser-check'
  }
  CheckRecoveryFixture 'seed'
  if ($recoveryFixture) {
    # Model a previous installer that created both public Developer launchers.
    # Only CI creates these synthetic legacy files. Its data is not a shortcut.
    foreach ($obsolete in @($devMenu,$devDesktop)) {
      New-Item -ItemType Directory -Force (Split-Path -Parent $obsolete) | Out-Null
      if (!(Test-Path -LiteralPath $obsolete)) {
        'retired shortcut fixture' | Set-Content -LiteralPath $obsolete
      }
    }
    New-Item -ItemType Directory -Force $devState | Out-Null
    'keep-retired-developer-data' | Set-Content -LiteralPath $devMarker
  }
  # Actual Windows named mutexes simulate each old account launcher independently.
  # A silent update must fail, not replace the existing executable or user data.
  if ($recoveryFixture) {
    $beforeBlockDigest = if ($previousDigest) { $previousDigest } else { $null }
    foreach ($name in @('Local\MichelsLab_InstaCleanerPro_Desktop','Local\MichelsLab_InstaCleanerPro_Desktop_SecondWindow','Local\MichelsLab_InstaCleanerPro_Developer','Local\MichelsLab_InstaCleanerPro_Developer_SecondWindow')) {
      $created = $false
      $held = [System.Threading.Mutex]::new($false, $name, [ref]$created)
      try {
        if (!$created) { throw "Unexpected preexisting fixture mutex: $name" }
        $blocked = $false
        try {
          RunBounded $setup @('/VERYSILENT','/SUPPRESSMSGBOXES','/NORESTART','/SP-',('/DIR="'+$prefix+'"')) 'Active workspace install must refuse' 45
        } catch {
          if ($_.Exception.Message -notmatch 'Active workspace install must refuse exited [1-9][0-9]* after') { throw }
          $blocked = $true
        }
        if (!$blocked) { throw "Setup erroneously succeeded while $name exists" }
        $blockedExe = Join-Path $prefix 'InstaCleanerPro.exe'
        if ($beforeBlockDigest) {
          if ((Get-FileHash -LiteralPath $blockedExe -Algorithm SHA256).Hash -ne $beforeBlockDigest) { throw "Blocked Setup changed the installed executable" }
        } elseif (Test-Path -LiteralPath $blockedExe) { throw "Blocked Setup wrote an executable" }
        if (!(Test-Path -LiteralPath $marker)) { throw "Blocked Setup changed user data" }
      } finally { $held.Dispose() }
    }
    Write-Host 'PASS: Setup refused all four live workspace mutexes without overwriting installed bytes.'
  }
  RunBounded $setup @('/VERYSILENT','/SUPPRESSMSGBOXES','/NORESTART','/SP-',('/DIR="'+$prefix+'"'),('/LOG="'+$log+'"')) 'Setup'
  $exe = Join-Path $prefix "InstaCleanerPro.exe"
  $uninstaller = Join-Path $prefix "unins000.exe"
  if ($previousDigest -and (Get-FileHash -LiteralPath $exe -Algorithm SHA256).Hash -eq $previousDigest) {
    throw "Candidate did not replace the published executable."
  }
  foreach ($file in @($exe,$uninstaller,(Join-Path $prefix "README.txt"),
    (Join-Path $prefix "BUILD-INFO.txt"),(Join-Path $prefix "chrome-extension\manifest.json"),
    (Join-Path $prefix "chrome-extension\popup.js"))) {
    if (!(Test-Path $file)) { throw "Installed payload is missing: $file" }
  }
  $startMenu = Join-Path $env:APPDATA "Microsoft\Windows\Start Menu\Programs\Insta Cleaner Pro.lnk"
  if (!(Test-Path $startMenu)) { throw "Windows Start menu shortcut missing" }
  foreach ($obsolete in @($devMenu,$devDesktop)) {
    if (Test-Path -LiteralPath $obsolete) { throw "Retired Developer shortcut still exists: $obsolete" }
  }
  if ($recoveryFixture -and !(Test-Path -LiteralPath $devMarker)) {
    throw "Setup erased retired Developer user data"
  }
  # Real installed binary, not a copied portable EXE.
  RunBounded $exe @('--healthcheck') 'Installed app binary' 75
  RunBounded $exe @('--smoke-chooser') 'Installed native account chooser (real Win32 Cancel)' 45
  RunBounded $exe @('--smoke-startup') 'Installed primary startup path' 100
  RunBounded $exe @('--smoke-startup','--workspace','secondary') 'Installed second-window startup path' 100
  $ui = Join-Path $state "IG-Cleaner-Pro.html"
  if (!(Test-Path $ui)) { throw "Installed runtime did not prepare its persistent UI" }
  if ((Get-Item $ui).Length -lt 100000) { throw "Installed UI was incomplete" }
  # The second launch must not reuse the first file:// origin or Chrome
  # user-data-dir. Both locations persist across in-place upgrade/uninstall.
  $secondUi = Join-Path $state 'second-window\IG-Cleaner-Pro.html'
  $firstChrome = Join-Path $state 'workspace-browser'
  $secondChrome = Join-Path $state 'workspace-browser-secondary'
  foreach ($file in @($secondUi)) {
    if (!(Test-Path -LiteralPath $file)) { throw "Second account entrypoint not created: $file" }
    if ((Get-Item -LiteralPath $file).Length -lt 100000) { throw "Second account UI is incomplete: $file" }
  }
  if ($ui -eq $secondUi) { throw 'Two app windows must not share the HTML entrypoint.' }
  if (!(Test-Path -LiteralPath $firstChrome) -or !(Test-Path -LiteralPath $secondChrome)) {
    throw 'Two independent Chrome data directories were not created.'
  }
  $firstMarker = Join-Path $firstChrome 'installer-test-primary-do-not-delete.txt'
  $secondMarker = Join-Path $secondChrome 'installer-test-secondary-do-not-delete.txt'
  'keep-primary' | Set-Content -LiteralPath $firstMarker -Encoding utf8
  'keep-secondary' | Set-Content -LiteralPath $secondMarker -Encoding utf8
  $firstUiDigest = (Get-FileHash -LiteralPath $ui -Algorithm SHA256).Hash
  $secondUiDigest = (Get-FileHash -LiteralPath $secondUi -Algorithm SHA256).Hash
  if ($firstUiDigest -ne $secondUiDigest) { throw 'Different window slots received mismatched versioned interface bytes.' }
  if (!(Test-Path $marker)) { throw "Setup erased existing user data" }
  CheckRecoveryFixture 'check'
  CheckBrowserFixture 'browser-check'
  # Exercise the upgrade/reinstall path with the SAME stable AppId and folder.
  RunBounded $setup @('/VERYSILENT','/SUPPRESSMSGBOXES','/NORESTART','/SP-',('/DIR="'+$prefix+'"')) 'In-place upgrade'
  if (!(Test-Path $exe) -or !(Test-Path $marker) -or !(Test-Path $ui) -or
      !(Test-Path $secondUi) -or !(Test-Path $firstMarker) -or !(Test-Path $secondMarker)) {
    throw "In-place setup replaced or lost either persisted account"
  }
  if ((Get-FileHash -LiteralPath $ui -Algorithm SHA256).Hash -ne $firstUiDigest -or
      (Get-FileHash -LiteralPath $secondUi -Algorithm SHA256).Hash -ne $secondUiDigest) {
    throw 'In-place upgrade altered the saved UI origin or source bytes.'
  }
  CheckRecoveryFixture 'check'
  CheckBrowserFixture 'browser-check'
  foreach ($obsolete in @($devMenu,$devDesktop)) {
    if (Test-Path -LiteralPath $obsolete) { throw "Reinstall recreated retired Developer shortcut: $obsolete" }
  }
  RunBounded $uninstaller @('/VERYSILENT','/SUPPRESSMSGBOXES','/NORESTART') 'Uninstall' 120
  if (Test-Path $exe) { throw "Installed executable remained after uninstall" }
  if (!(Test-Path $marker)) { throw "Uninstall deleted local review/import data" }
  if (!(Test-Path $ui) -or !(Test-Path $secondUi) -or
      !(Test-Path $firstMarker) -or !(Test-Path $secondMarker)) {
    throw 'Uninstall must not erase either account or its Chrome data.'
  }
  if ($recoveryFixture -and !(Test-Path -LiteralPath $devMarker)) {
    throw "Uninstall erased retired Developer user data"
  }
  if ($legacyWasPresent -and !(Test-Path $legacy)) { throw "Uninstall deleted legacy robot data" }
  CheckRecoveryFixture 'check'
  CheckBrowserFixture 'browser-check'
  Write-Host "PASS: installed public app, BOTH account slots, unchanged profile data across upgrade/uninstall and isolated UI origins. Physical two-window Instagram acceptance is still open."
}
finally {
  if ($recoveryFixture -and (Test-Path -LiteralPath $devMarker)) { Remove-Item -LiteralPath $devMarker -Force }
  if (Test-Path $marker) { Remove-Item $marker -Force }
  # Only remove synthetic CI markers. Never clear Chrome profiles/history.
  if (Get-Variable -Name firstMarker -ErrorAction SilentlyContinue) {
    if (Test-Path -LiteralPath $firstMarker) { Remove-Item -LiteralPath $firstMarker -Force }
  }
  if (Get-Variable -Name secondMarker -ErrorAction SilentlyContinue) {
    if (Test-Path -LiteralPath $secondMarker) { Remove-Item -LiteralPath $secondMarker -Force }
  }
  if (Test-Path $log) { Copy-Item $log -Destination "artifacts/IG-Cleaner-Pro-Installer-InstallLog.txt" -Force }
}
