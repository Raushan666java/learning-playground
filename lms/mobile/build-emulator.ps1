param([switch]$Phone)
$ErrorActionPreference = 'Stop'
Push-Location $PSScriptRoot
try {
    if (-not $env:ANDROID_HOME) { $env:ANDROID_HOME = Join-Path $env:LOCALAPPDATA 'Android/Sdk' }
    $env:NODE_ENV = 'production'
    $env:EXPO_PUBLIC_OFFLINE_STUDIO = if ($Phone) { '1' } else { '0' }
    $abi = if ($Phone) { 'arm64-v8a' } else { 'x86_64' }
    if (-not (Test-Path android/app/build.gradle)) {
        & node_modules/.bin/expo.cmd prebuild --platform android --no-install
        if ($LASTEXITCODE) { throw 'Expo prebuild failed' }
    }
    if ($Phone) {
        & python package-offline.py
        if ($LASTEXITCODE) { throw 'Offline bundle failed' }
        & node --check android/phoneAssets/journey/studio.js
        if ($LASTEXITCODE) { throw 'Invalid offline script' }
    }
    $gradle = (Resolve-Path 'android/app/build.gradle').Path
    $hostFile = (Resolve-Path 'android/app/src/main/java/com/learningplayground/journeystudio/MainApplication.kt').Path
    $originalGradle = [IO.File]::ReadAllText($gradle)
    $originalHost = [IO.File]::ReadAllText($hostFile)
    if (!$originalGradle.Contains('react {') -or !$originalHost.Contains('context = applicationContext,')) { throw 'Unexpected Android project template' }
    try {
        $build = $originalGradle.Replace('react {',"react {`n    debuggableVariants = []")
        $config = (Get-Content -Raw app.json | ConvertFrom-Json).expo
        $build = $build -replace 'versionCode [0-9]+', "versionCode $($config.android.versionCode)"
        $build = $build -replace 'versionName "[^"]+"', ('versionName "' + $config.version + '"')
        if ($Phone) { $build += "`nandroid.sourceSets.main.assets.srcDir('../phoneAssets')`n" }
        [IO.File]::WriteAllText($gradle,$build)
        [IO.File]::WriteAllText($hostFile,$originalHost.Replace('context = applicationContext,',"context = applicationContext,`n      useDevSupport = false,"))
        Push-Location android
        try {
            & .\gradlew.bat :app:assembleDebug "-PreactNativeArchitectures=$abi" "-Pexpo.useLegacyPackaging=$($Phone.IsPresent.ToString().ToLowerInvariant())" --max-workers=2 --console=plain
            if ($LASTEXITCODE) { throw 'Android build failed' }
            if ($Phone) {
                New-Item -ItemType Directory -Force -Path ../dist | Out-Null
                Copy-Item -LiteralPath app/build/outputs/apk/debug/app-debug.apk -Destination ../dist/Journey-Studio-ARM64.apk
            }
        } finally { Pop-Location }
    } finally {
        [IO.File]::WriteAllText($gradle,$originalGradle)
        [IO.File]::WriteAllText($hostFile,$originalHost)
    }
} finally { Pop-Location }
