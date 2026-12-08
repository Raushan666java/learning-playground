$ErrorActionPreference = 'Stop'
Push-Location $PSScriptRoot
try {
    if (-not $env:ANDROID_HOME) { $env:ANDROID_HOME = Join-Path $env:LOCALAPPDATA 'Android/Sdk' }
    $env:NODE_ENV = 'production'
    & node_modules/.bin/expo.cmd prebuild --platform android --no-install
    if ($LASTEXITCODE) { throw 'Expo prebuild failed' }
    $gradle = (Resolve-Path 'android/app/build.gradle').Path
    $hostFile = (Resolve-Path 'android/app/src/main/java/com/learningplayground/journeystudio/MainApplication.kt').Path
    $originalGradle = [IO.File]::ReadAllText($gradle)
    $originalHost = [IO.File]::ReadAllText($hostFile)
    if (!$originalGradle.Contains('react {') -or !$originalHost.Contains('context = applicationContext,')) { throw 'Unexpected Android project template' }
    try {
        [IO.File]::WriteAllText($gradle,$originalGradle.Replace('react {',"react {`n    debuggableVariants = []"))
        [IO.File]::WriteAllText($hostFile,$originalHost.Replace('context = applicationContext,',"context = applicationContext,`n      useDevSupport = false,"))
        Push-Location android
        try {
            & .\gradlew.bat :app:assembleDebug '-PreactNativeArchitectures=x86_64' --max-workers=2 --console=plain
            if ($LASTEXITCODE) { throw 'Android emulator build failed' }
        } finally { Pop-Location }
    } finally {
        [IO.File]::WriteAllText($gradle,$originalGradle)
        [IO.File]::WriteAllText($hostFile,$originalHost)
    }
} finally { Pop-Location }
