# Dodge the Blocks

An endless 2D survival arcade game built with Godot 4.7.2 and GDScript, designed
for Android portrait phones and also playable on Windows.

You steer a small glowing character left and right while blocks, wheels, spikes
and bars fall from the top. Survive, graze obstacles for bonus points, and use a
short shield when a mistake is about to end the run.

The game is original: all visuals are drawn procedurally in GDScript, the icon
and splash art are generated from SVG/PNG sources in this repository, and every
sound is synthesised by `tools/gen_audio.py`. No commercial art, music, fonts or
other copyrighted game assets are copied into the project.

---

## Contents

- [What is in the game](#what-is-in-the-game)
- [Requirements](#requirements)
- [Run it on Windows](#run-it-on-windows)
- [Controls](#controls)
- [Project structure](#project-structure)
- [How the game works](#how-the-game-works)
- [Adding or changing obstacles](#adding-or-changing-obstacles)
- [Tuning difficulty](#tuning-difficulty)
- [Saving and corruption handling](#saving-and-corruption-handling)
- [Automated tests](#automated-tests)
- [Visual checks](#visual-checks)
- [Android setup on Windows](#android-setup-on-windows)
- [Build an APK](#build-an-apk)
- [Build an AAB for Google Play](#build-an-aab-for-google-play)
- [Install and test on a phone](#install-and-test-on-a-phone)
- [Google Play checklist](#google-play-checklist)
- [Monetization](#monetization)
- [Known limitations and what was not tested](#known-limitations-and-what-was-not-tested)
- [License](#license)

---

## What is in the game

### Three modes

| Mode | Goal | Behaviour |
| --- | --- | --- |
| Classic | Survive as long as possible | Speed and spawn rate rise over time; double waves can appear after 15 seconds |
| Challenge | Survive 60 seconds | Faster ramp than Classic; HUD shows a progress bar and timer |
| Practice | Learn without pressure | Slower blocks, longer gaps, no double waves, shorter shield cooldown |

### Gameplay

- Smooth, accelerated left/right movement with hard boundary clamping.
- Keyboard input and multi-touch on-screen controls.
- Four obstacle shapes: block, wheel, spike and bar.
- Difficulty scaling: fall speed, spawn interval and double-wave chance all
  increase with survival time.
- Fair spawning: a new obstacle never drops in the player's current column, and
  a two-obstacle wave always leaves a passable gap.
- Object pooling: obstacles are reused; they are not allocated every frame.
- Score from survival time plus near-miss bonuses.
- Per-mode best scores, saved between launches.
- Milestone flashes every 250 points.
- Shield with a cooldown, visible HUD state and a shatter effect on contact.
- Pause, restart, resume, return to menu, and a result screen with a new-record
  badge.
- Separate music and sound-effect volume, vibration toggle, touch-control
  toggle, and persistent mute.
- Safe-area handling for notches, punch-holes and Android gesture areas.
- Scene fades and duplicate-transition guards, so double-tapping PLAY cannot
  start two runs.
- Android lifecycle handling: losing focus or backgrounding a run pauses it.
- A deliberately disabled ad interface (no fake ads, no network calls, no
  revenue claims).

### Visual and audio direction

- Deep navy background with cyan, magenta, amber and violet accents.
- Procedural stars, drifting glow blobs and a horizon glow.
- Animated player trail, eyes that look in the direction of travel, shield
  bubble and screen flash on damage.
- Generated UI theme so the palette lives in one file: `scripts/ui_theme.gd`.
- A looping synthesized music track and seven synthesized sound effects.

---

## Requirements

For playing and development:

- Windows 10 or 11 (commands below use PowerShell).
- Godot **4.7.2 stable** (the project was built and tested with
  `4.7.2.stable.official.ed1daf0bf`).
- No external asset packs, Python packages or .NET runtime are required to run
  the game.

For Android export:

- Java JDK **17**.
- Android SDK command-line tools.
- Android SDK Platform **36**, Build Tools **36.0.0**, and Platform Tools.
- Godot **4.7.2 export templates** matching the editor exactly.
- A phone running Android 7.0 (API 24) or newer for device testing.

Godot 4.7.2 is available from <https://godotengine.org/download/windows/>.
The Android build uses target SDK 36 and minimum SDK 24.

---

## Run it on Windows

Open PowerShell and set a variable for the Godot console executable:

```powershell
$GODOT = "C:\path\to\Godot_v4.7.2-stable_win64_console.exe"
$PROJECT = "C:\xampp\htdocs\learning-playground\09-projects\dodge-the-blocks"
```

Import the project once:

```powershell
& $GODOT --headless --path $PROJECT --import
```

Run the game with a window:

```powershell
& $GODOT --path $PROJECT
```

On this machine the executable used during development was:

```text
C:\Users\hiii\AppData\Local\Microsoft\WinGet\Packages\GodotEngine.GodotEngine_Microsoft.Winget.Source_8wekyb3d8bbwe\Godot_v4.7.2-stable_win64_console.exe
```

You can also open `project.godot` from the Godot project manager and press F5.

---

## Controls

### Keyboard

| Action | Key |
| --- | --- |
| Move left | `A` or Left Arrow |
| Move right | `D` or Right Arrow |
| Shield | `Space` |
| Pause / resume | `P` or `Esc` |
| Menu navigation | Arrow keys and `Enter` |

### Touch

- Hold the left pad to move left.
- Hold the right pad to move right.
- Tap the shield button in the middle to activate the shield.
- Multi-touch works: one finger can hold a direction while another taps shield.

Touch pads are hidden while paused, on menus, and after a run ends. The layout
respects the Android safe area, so the pads stay clear of gesture bars and
notch cutouts.

---

## Project structure

```text
dodge-the-blocks/
  project.godot                 Main project settings, autoloads, input map
  export_presets.cfg            Android APK and AAB presets
  icon.svg                      Original vector app icon
  LICENSE                       MIT license for the project code and assets
  assets/
    audio/                      Generated WAV music and sound effects
    sprites/                    Generated icon, adaptive icon and splash PNGs
  scenes/
    main_menu.tscn              Menu, mode picker, sound toggles, how-to sheet
    game.tscn                   Gameplay scene tree
    settings.tscn               Audio and control settings screen
    player.tscn                 Player Area2D
    obstacle.tscn               Reusable obstacle Area2D
    pause_menu.tscn             Pause sheet
    game_over.tscn              Result sheet
  scripts/
    game_config.gd              All difficulty, scoring and mode tuning
    game_manager.gd             Run flow, pause, game over, transitions
    game_state.gd               Autoload: selected mode and last result
    save_manager.gd             Autoload: JSON save, validation, quarantine
    settings_manager.gd         Autoload: typed settings mirror
    audio_manager.gd            Autoload: music, SFX voices, lifecycle
    player.gd                   Movement, shield, collision, procedural drawing
    obstacle.gd                 One falling hazard, pooled
    obstacle_spawner.gd         Waves, pooling, fairness rules
    score_manager.gd            Survival score, bonuses, milestones
    background.gd               Procedural animated background
    effects.gd                  Particle bursts
    safe_area.gd                Android safe-area conversion
    monetization.gd             Disabled ad interface stub
    ui_theme.gd                 Shared visual theme
    ui/
      main_menu.gd
      hud.gd
      touch_controls.gd
      pause_menu.gd
      game_over.gd
      settings_screen.gd
      fade.gd
  tests/
    test_runner.gd              Headless automated test suite
    test_runner.tscn
    visual_capture.gd           Renders screenshots at several aspect ratios
    visual_capture.tscn
  tools/
    gen_audio.py                Regenerates all WAV files
    gen_splash.ps1              Regenerates the Android splash PNG
    make_icon_pngs.gd           Rasterises the SVG icons to PNG
  build/                        Local output only; ignored by Git
```

Generated folders and build output are ignored:

- `.godot/` - editor cache.
- `android/` - installed Gradle build template.
- `build/` - APKs, AABs, logs and screenshots.

---

## How the game works

### Scene flow

```text
main_menu.tscn
    |-- PLAY ----------------> game.tscn
    |-- SETTINGS ------------> settings.tscn
    |-- HOW TO PLAY ---------> in-scene overlay

game.tscn
    |-- shield ---------------> player.try_activate_shield()
    |-- pause ----------------> pause_menu.tscn overlay
    |-- hit -----------------> result screen
    |-- replay --------------> reload_current_scene()
    |-- menu ----------------> main_menu.tscn
```

`game_manager.gd` is the only node that changes scenes. The player, spawner and
score manager emit signals; the HUD listens. Gameplay code never reads UI state.

### Autoloads

Only four small singletons exist, in this order:

1. `Save` - loads, sanitises and writes `user://dodge_save.json`.
2. `Audio` - music player, six-voice SFX pool, pause/focus handling.
3. `Settings` - typed copy of the settings block and audio-bus application.
4. `GameState` - selected mode and the last result.

Everything else lives in the scene that uses it.

### Collision layers

| Layer | Name | Used by |
| --- | --- | --- |
| 1 | player | Player `Area2D` |
| 2 | obstacles | Obstacle `Area2D` |

The player monitors layer 2, obstacles monitor layer 1. Touch controls are UI,
not physics bodies, so they cannot accidentally block collisions.

### Fairness

`ObstacleSpawner.pick_x_positions()` is a pure static function, which is why the
test suite can run 400 waves through it without a running game. It:

- keeps every spawn at least `MIN_PLAYER_GAP` (92 px) from the player's column;
- keeps two obstacles in one wave at least `MIN_WAVE_GAP` (190 px) apart;
- retries up to 120 times before falling back to a position pushed away from the
  player;
- returns fewer obstacles rather than an impossible wall on very narrow screens.

### Scoring

- Survival: 10 points per second, based on `floor(elapsed * 10)`.
- Near miss: +15 when an obstacle crosses the player's row within 34 px of the
  collision edge without hitting.
- Milestones: 250, 500, 750, ... points.
- Best score is tracked separately for Classic, Challenge and Practice.

A Challenge run ends with "CHALLENGE COMPLETE" at 60 seconds. A hit ends any
mode with "GAME OVER".

### Persistence

The save file is a single JSON object in `user://`:

```json
{
  "version": 1,
  "best": {"classic": 0, "challenge": 0, "practice": 0},
  "settings": {
    "music": 0.7,
    "sfx": 0.8,
    "vibrate": true,
    "touch_controls": true
  },
  "stats": {"runs": 0, "total_time": 0.0}
}
```

On Windows, `user://` resolves under:

```text
%APPDATA%\Godot\app_userdata\Dodge the Blocks\
```

On Android it is the app's private storage, removed when the app is uninstalled
unless the device backs it up.

On Windows the save file is:

```text
%APPDATA%\Godot\app_userdata\Dodge the Blocks\dodge_save.json
```

Corrupt JSON, wrong value types, negative scores, NaN, strings such as `"42"` and
out-of-range volumes are all handled by `Save.sanitize()`. A file that is not a
JSON object is copied to `dodge_save.json.corrupt` and replaced with defaults, so
the game still starts.

---

## Adding or changing obstacles

All obstacle visuals are drawn in `scripts/obstacle.gd`:

1. Add a value to the `Shape` enum.
2. Add a `match` branch in `_draw()`.
3. If the new shape is circular, use `CircleShape2D` in `_apply_collision()`;
   otherwise set the rectangle size.
4. Add a branch in `ObstacleSpawner._random_shape()` with a size, speed range,
   color and rotation. Keep the probability weights adding up to 100 if you use
   the existing `roll` style.
5. Add a test in `tests/test_runner.gd` if the shape has unusual collision
   behaviour.

Because the spawner pools obstacles, do not free an obstacle inside gameplay
code. Call `set_active(false)` or `shatter()` instead. The pool parks inactive
obstacles at `(-1000, -1000)`.

To change the size or speed of an existing shape, edit the dictionary returned
by `_random_shape()`. The collision shape is recalculated automatically on
`activate()`.

---

## Tuning difficulty

Open `scripts/game_config.gd`. Every mode has its own dictionary:

| Key | Meaning |
| --- | --- |
| `start_speed` | Fall speed in px/s at t = 0 |
| `max_speed` | Speed cap |
| `acceleration` | Added px/s per second |
| `start_interval` | Seconds between waves at t = 0 |
| `min_interval` | Fastest possible spawn interval |
| `interval_decay` | Seconds removed from the interval per second survived |
| `goal_time` | 0 for endless, 60 for Challenge |
| `shield_cooldown` | Seconds before the shield can be used again |

Global values:

- `POINTS_PER_SECOND` - survival score rate.
- `NEAR_MISS_BONUS` and `NEAR_MISS_WINDOW` - graze reward.
- `MILESTONE_STEP` - milestone interval.

The spawner also has:

- `POOL_MAX = 28` - maximum pooled obstacles.
- `MIN_PLAYER_GAP = 92.0` - safety distance from the player.
- `MIN_WAVE_GAP = 190.0` - gap inside a double wave.
- `DOUBLE_SPAWN_START = 15.0` - when double waves can start.

After changing values, run the tests. The test suite asserts the shape of the
difficulty curve (start speed, cap, spawn interval, mode differences), so a typo
such as a negative interval is caught immediately.

### Suggested tuning workflow

1. Change one value.
2. Run `godot --headless --path . res://tests/test_runner.tscn`.
3. Run the game and play at least one minute.
4. Capture screenshots if the HUD layout changed.
5. Test on a real phone before publishing.

---

## Saving and corruption handling

`Save.sanitize()` is a pure static function and is covered by 17 checks. It:

- creates defaults for missing keys;
- converts numeric strings to numbers;
- clamps best scores to zero or above and truncates floats;
- clamps volumes to 0.0 - 1.0;
- converts `"false"`, `0` and `"0"` to `false`;
- rejects NaN and infinity;
- handles a completely wrong type by falling back to defaults.

`Save.save_path` can be overridden. The test suite points it at a separate
`user://dodge_test_save.json` so running tests never destroys a real best score.

If you want to inspect a broken file, look for:

```text
%APPDATA%\Godot\app_userdata\Dodge the Blocks\dodge_save.json.corrupt
```

---

## Automated tests

The suite boots the real project with all autoloads, drives real nodes and
exercises real `Area2D` collisions. It is not a mock-only test.

Run it headless:

```powershell
$GODOT = "C:\path\to\Godot_v4.7.2-stable_win64_console.exe"
$PROJECT = "C:\xampp\htdocs\learning-playground\09-projects\dodge-the-blocks"
& $GODOT --headless --path $PROJECT "res://tests/test_runner.tscn"
"EXITCODE=$LASTEXITCODE"
```

Expected final lines on a healthy build:

```text
PASS  difficulty curve            15 checks
PASS  save sanitising             17 checks
PASS  spawn fairness (400 waves) 2400 checks
PASS  narrow screen fallback       2 checks
PASS  player movement             14 checks
PASS  obstacle + collision         9 checks
PASS  scoring                      8 checks
PASS  audio assets                19 checks
PASS  main menu scene              4 checks
PASS  touch controls              10 checks
PASS  pause + resume               6 checks
PASS  game over flow               4 checks
PASS  challenge mode scene         2 checks
PASS  settings screen              2 checks
PASS  challenge result             5 checks
PASS  save persistence            16 checks
RESULT: 2543 checks passed, 0 failed.
EXITCODE=0
```

The corrupt-save test intentionally writes invalid JSON. Godot prints:

```text
ERROR: Parse JSON failed. Error at line 0: Expected key
```

That line is expected. The test checks that the game recovers from it and
quarantines the file. Look at `RESULT` and the exit code, not at that one line.

### What the tests cover

- Difficulty curves for all three modes.
- Save sanitisation, type coercion, clamping, corruption, quarantine and reload.
- 400 generated waves: bounds, player safety distance and same-wave gap.
- Narrow-screen fallback.
- Player movement both directions, acceleration, boundaries, shield duration,
  cooldown and re-activation rules.
- Real hit -> death, shield block -> obstacle shatter.
- Off-screen despawn, pooling position and near-miss bonus.
- Score calculation, bonus retention and milestones.
- Music and SFX asset presence and loadability.
- Menu scene, fade layer and how-to overlay nodes.
- Game scene wiring, HUD score mirror, challenge bar visibility.
- Multi-touch: left + right cancel, release one while holding the other,
  shield tap, touches outside pads ignored.
- Pause stops the tree, resume restores it, touch pads hide and return.
- Game-over flow, result values, revive button hidden while ads are disabled.
- Repeated scene instantiation, challenge result, settings slider value.
- Save round trip and per-mode best-score isolation.

### Last verified local run

On 2026-10-27 (Windows, Godot 4.7.2):

- `RESULT: 2543 checks passed, 0 failed.`
- Process exit code: `0`.
- No ObjectDB leak warning in the headless test run after audio playback was
  disabled in headless mode.

---

## Visual checks

`tests/visual_capture.gd` launches a real rendering window and saves PNGs to
`build/screenshots/`. It is a development tool, not part of the exported game.

```powershell
& $GODOT --path $PROJECT "res://tests/visual_capture.tscn"
```

It captures:

| File | Screen |
| --- | --- |
| `menu_9x16.png` | Main menu at 720 x 1280 (9:16) |
| `game_9x16.png` | Classic gameplay at 720 x 1280 |
| `pause_9x16.png` | Pause sheet at 720 x 1280 |
| `game_over_9x16.png` | Result sheet at 720 x 1280 |
| `menu_9x20.png`, `game_9x20.png`, ... | 450 x 1000 tall phone |
| `menu_3x4.png`, `game_3x4.png`, ... | 720 x 960 tablet-ish ratio |
| `menu_howto_9x16.png` | How-to-play overlay |
| `settings_9x16.png` | Settings screen |
| `game_challenge_9x16.png` | Challenge HUD |

The captures were inspected at all three ratios. No text clipping, overlapping
buttons or off-screen touch pads were found. The screenshots are local build
artifacts and are ignored by Git.

---

## Android setup on Windows

This section documents the exact setup used on the development machine. Paths
may differ on yours; keep the same directory layout where possible.

### 1. Install Godot 4.7.2

```powershell
winget install --id GodotEngine.GodotEngine
```

Verify the version:

```powershell
& $GODOT --version
```

Expected:

```text
4.7.2.stable.official.ed1daf0bf
```

### 2. Install Java 17

```powershell
winget install --id EclipseAdoptium.Temurin.17.JDK
```

If Java is installed elsewhere, set `JAVA_HOME` for the current shell:

```powershell
$env:JAVA_HOME = "C:\Program Files\Java\jdk-17"
& "$env:JAVA_HOME\bin\java.exe" -version
```

The Android Gradle build performed for this project used JDK 17 at
`C:\Program Files\Java\jdk-17`.

### 3. Install Android command-line tools

Download the current Windows command-line tools from
<https://developer.android.com/studio#command-tools>. At the time of writing
the file used was:

```text
commandlinetools-win-13114758_latest.zip
```

Extract it so that `sdkmanager.bat` is at:

```text
%LOCALAPPDATA%\Android\Sdk\cmdline-tools\latest\bin\sdkmanager.bat
```

The archive contains a top-level `cmdline-tools` folder. Rename or move that
folder to `latest` inside the SDK's `cmdline-tools` directory.

### 4. Accept licences and install SDK packages

```powershell
$env:JAVA_HOME = "C:\Program Files\Java\jdk-17"
$SDK = "$env:LOCALAPPDATA\Android\Sdk"
$SDKMANAGER = "$SDK\cmdline-tools\latest\bin\sdkmanager.bat"

& $SDKMANAGER --sdk_root=$SDK --licenses
& $SDKMANAGER --sdk_root=$SDK "platform-tools" "build-tools;36.0.0" "platforms;android-36"
```

The project was also tested with Build Tools 35.0.0 present, but 36.0.0 is the
one used for the verified APK. The target SDK is 36.

Check what is installed:

```powershell
Get-ChildItem "$SDK\build-tools"
Get-ChildItem "$SDK\platforms"
Test-Path "$SDK\platform-tools\adb.exe"
```

### 5. Tell Godot where Java and the SDK are

In the Godot editor:

1. Open **Editor > Editor Settings**.
2. Select **Export > Android**.
3. Set **Android SDK Path** to `C:\Users\<you>\AppData\Local\Android\Sdk`.
4. Set **Java SDK Path** to `C:\Program Files\Java\jdk-17`.

On this machine the relevant editor settings ended up in:

```text
%APPDATA%\Godot\editor_settings-4.7.tres
```

The values are:

```text
export/android/android_sdk_path = "C:/Users/<you>/AppData/Local/Android/Sdk"
export/android/java_sdk_path = "C:/Program Files/Java/jdk-17"
```

Do not commit `editor_settings-4.7.tres`; it is editor configuration, not part
of the game.

### 6. Install Godot export templates

The matching templates are required. Do not use 4.7.1 or 4.6 templates.

Download:

```text
https://github.com/godotengine/godot/releases/download/4.7.2-stable/Godot_v4.7.2-stable_export_templates.tpz
```

Install them through **Editor > Manage Export Templates > Install from File**,
or place them at:

```text
%APPDATA%\Godot\export_templates\4.7.2.stable\
```

The three Android files should exist:

```text
android_debug.apk
android_release.apk
android_source.zip
```

Check:

```powershell
Get-ChildItem "$env:APPDATA\Godot\export_templates\4.7.2.stable" -Filter "android*"
```

If these are missing, the export fails with a template-not-found error before
any APK is written.

### 7. Create a debug keystore

Godot can create one from the editor, but the following exact command also
works and is easy to reproduce:

```powershell
$KEYTOOL = "C:\Program Files\Java\jdk-17\bin\keytool.exe"
$DEBUG_KEYSTORE = "$env:APPDATA\Godot\keystores\debug.keystore"
New-Item -ItemType Directory -Force -Path (Split-Path $DEBUG_KEYSTORE) | Out-Null
& $KEYTOOL -genkeypair -v `
  -keystore $DEBUG_KEYSTORE `
  -storepass android `
  -alias androiddebugkey `
  -keypass android `
  -keyalg RSA -keysize 2048 -validity 10000 `
  -dname "CN=Android Debug,O=Android,C=US"
```

The debug keystore is for local testing only. Never use it for a Play Store
release.

---

## Build an APK

The project contains two presets in `export_presets.cfg`:

| Preset | Format | Purpose |
| --- | --- | --- |
| `Android APK` | APK, prebuilt template | Sideloading and quick device tests |
| `Android AAB` | AAB, Gradle build | Google Play upload |

The APK preset uses the prebuilt Android template, which is faster and does not
need the Gradle template. It is configured for `arm64-v8a` only, portrait
orientation, target SDK 36, minimum SDK 24, adaptive icons, the generated splash,
and the `VIBRATE` permission. It does not request internet access.

### Debug APK

```powershell
$env:JAVA_HOME = "C:\Program Files\Java\jdk-17"
$env:ANDROID_HOME = "$env:LOCALAPPDATA\Android\Sdk"
$env:ANDROID_SDK_ROOT = $env:ANDROID_HOME

$GODOT = "C:\path\to\Godot_v4.7.2-stable_win64_console.exe"
$PROJECT = "C:\xampp\htdocs\learning-playground\09-projects\dodge-the-blocks"

New-Item -ItemType Directory -Force -Path "$PROJECT\build\android" | Out-Null

& $GODOT --headless --path $PROJECT `
  --export-debug "Android APK" `
  "$PROJECT\build\android\DodgeTheBlocks-debug.apk"
```

The output is a debug-signed APK. On the development machine the verified build
was:

```text
build/android/DodgeTheBlocks-debug.apk
Size: about 27.5 MB
SHA-256: 788824659AE886B5709BB513FEB66EEF16E41392BD00E045DC8F295935FB236F
```

The SHA-256 changes whenever the project is rebuilt. Generate the current hash
with:

```powershell
Get-FileHash "$PROJECT\build\android\DodgeTheBlocks-debug.apk" -Algorithm SHA256
```

Verify the APK metadata and signature:

```powershell
$BT = "$env:LOCALAPPDATA\Android\Sdk\build-tools\36.0.0"

& "$BT\aapt2.exe" dump badging "$PROJECT\build\android\DodgeTheBlocks-debug.apk"
& "$BT\apksigner.bat" verify --verbose --print-certs `
  "$PROJECT\build\android\DodgeTheBlocks-debug.apk"
```

Expected key values:

```text
package: name='com.raushan.dodgetheblocks' versionCode='1' versionName='1.0.0'
minSdkVersion:'24'
targetSdkVersion:'36'
screenOrientation=1
```

`screenOrientation=1` is portrait. The manifest should contain only
`android.permission.VIBRATE` and no INTERNET permission.

### Release APK

A release APK must be signed with your own upload key. Keep the keystore and its
passwords outside this repository. The `.gitignore` already excludes `*.jks`,
`*.keystore`, `*.apk` and `*.aab`.

Create a release keystore once:

```powershell
$KEYTOOL = "C:\Program Files\Java\jdk-17\bin\keytool.exe"
$RELEASE_KEYSTORE = "$env:USERPROFILE\.android-keys\dodgetheblocks-release.jks"
New-Item -ItemType Directory -Force -Path (Split-Path $RELEASE_KEYSTORE) | Out-Null

& $KEYTOOL -genkeypair -v `
  -keystore $RELEASE_KEYSTORE `
  -storetype PKCS12 `
  -alias dodgetheblocks `
  -keyalg RSA -keysize 4096 -validity 10000 `
  -dname "CN=Dodge the Blocks,O=Your Name,C=IN"
```

Back up that file and its passwords somewhere safe. If you lose the upload key
and have not enrolled in Play App Signing, you cannot update the listing.

Build a release APK with environment variables, so no password is written into
the project:

```powershell
$env:JAVA_HOME = "C:\Program Files\Java\jdk-17"
$env:ANDROID_HOME = "$env:LOCALAPPDATA\Android\Sdk"
$env:ANDROID_SDK_ROOT = $env:ANDROID_HOME

$env:GODOT_ANDROID_KEYSTORE_RELEASE_PATH = "$env:USERPROFILE\.android-keys\dodgetheblocks-release.jks"
$env:GODOT_ANDROID_KEYSTORE_RELEASE_USER = "dodgetheblocks"
$env:GODOT_ANDROID_KEYSTORE_RELEASE_PASSWORD = "PASTE_PASSWORD_HERE"

& $GODOT --headless --path $PROJECT `
  --export-release "Android APK" `
  "$PROJECT\build\android\DodgeTheBlocks-release.apk"
```

Check the result with `apksigner verify` before distributing it.

---

## Build an AAB for Google Play

Google Play accepts an Android App Bundle (`.aab`), not an APK. The AAB preset
sets `gradle_build/use_gradle_build=true` and `gradle_build/export_format=1`.

The first AAB export must install the matching Gradle build template. Add
`--install-android-build-template` to that first command. It creates an
`android/` folder in the project and downloads Gradle dependencies, so the first
run can take several minutes and needs an internet connection.

```powershell
$env:JAVA_HOME = "C:\Program Files\Java\jdk-17"
$env:ANDROID_HOME = "$env:LOCALAPPDATA\Android\Sdk"
$env:ANDROID_SDK_ROOT = $env:ANDROID_HOME

$env:GODOT_ANDROID_KEYSTORE_RELEASE_PATH = "$env:USERPROFILE\.android-keys\dodgetheblocks-release.jks"
$env:GODOT_ANDROID_KEYSTORE_RELEASE_USER = "dodgetheblocks"
$env:GODOT_ANDROID_KEYSTORE_RELEASE_PASSWORD = "PASTE_PASSWORD_HERE"

& $GODOT --headless --path $PROJECT `
  --export-release "Android AAB" `
  "$PROJECT\build\android\DodgeTheBlocks.aab" `
  --install-android-build-template `
  2>&1 | Tee-Object "$PROJECT\build\android\aab_export.log"
```

After the first successful run, later builds can omit
`--install-android-build-template`:

```powershell
& $GODOT --headless --path $PROJECT `
  --export-release "Android AAB" `
  "$PROJECT\build\android\DodgeTheBlocks.aab"
```

If the build fails, read the last 40 lines of `build/android/aab_export.log`.
Typical causes are:

- `Java SDK path must be configured` - set `export/android/java_sdk_path` in
  Godot Editor Settings.
- `Android SDK path must be configured` - set `export/android/android_sdk_path`.
- `Unable to find the 'apksigner' tool` - install Build Tools 36.0.0.
- `MISMATCHED_VERSIONS_MESSAGE` - reinstall the build template from Godot so it
  matches the 4.7.2 editor and templates.
- `Gradle build failed` - check the log; usually a missing SDK platform or no
  network access for the first dependency download.

Version rule for every Play upload:

- `version/code` must increase by at least 1.
- `version/name` is the user-visible version, for example `1.0.1`.

Both are in `export_presets.cfg` and the project version is in
`project.godot`. Keep them in sync.

On the development machine the verified release bundle was:

```text
build/android/DodgeTheBlocks.aab
Size: 27,026,240 bytes (about 25.8 MB)
SHA-256: 8BB5F80AB3975C34C3ACC584D828CFA93FF2F223B77B329CFD10D89201E428A1
```

That bundle passed `bundletool validate` with exit code 0 and reported
`package="com.raushan.dodgetheblocks"`, `versionCode="1"`,
`versionName="1.0.0"`, `minSdkVersion="24"`, `targetSdkVersion="36"` and
`screenOrientation="1"` (portrait). Validate your own build with:

```powershell
java -jar "$env:TEMP\bundletool-all-1.18.3.jar" validate `
  --bundle="$PROJECT\build\android\DodgeTheBlocks.aab"
```

`bundletool` is Google's official tool for inspecting and testing bundles. It
does not upload anything.

---

## Install and test on a phone

Enable **Developer options > USB debugging** on the phone, connect it by USB and
accept the RSA fingerprint prompt.

```powershell
$ADB = "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe"
& $ADB devices
& $ADB install -r "$PROJECT\build\android\DodgeTheBlocks-debug.apk"
```

Launch it:

```powershell
& $ADB shell monkey -p com.raushan.dodgetheblocks -c android.intent.category.LAUNCHER 1
```

Watch logs:

```powershell
& $ADB logcat -s godot:V GodotEngine:V AndroidRuntime:E
```

When testing on the device, check:

- The game fills the screen in portrait and respects the notch/gesture area.
- Left and right pads respond to two fingers at once.
- The shield button is reachable without covering the player.
- Pause, resume, home button, app switch and screen lock behave correctly.
- Music pauses when the app loses focus and resumes afterwards.
- Best scores survive a force-stop and relaunch.
- Vibration works only when the setting is on.
- No severe frame drops when many pooled obstacles are active.

### If the APK will not install

- `INSTALL_FAILED_UPDATE_INCOMPATIBLE` - an older build with a different
  signature is installed. Uninstall it first, then reinstall.
- `INSTALL_FAILED_NO_MATCHING_ABIS` - the device is 32-bit only. The preset is
  arm64-v8a. Enable `architectures/armeabi-v7a` only if you really need 32-bit
  support.
- `INSTALL_PARSE_FAILED_NO_CERTIFICATES` - signing failed. Rebuild and run
  `apksigner verify` on the output.

---

## Google Play checklist

This project is ready to build and sideload, but publishing is a separate
process with real costs and waiting periods. As of 2026, a new personal Play
developer account normally requires:

- A one-time registration fee (currently 25 USD, but check the current fee).
- A closed test with a minimum number of testers for a minimum period before
  production access is granted. The commonly cited requirement is 12 testers
  for 14 continuous days, but Google changes these rules; verify the current
  policy in Play Console.
- A 15 percent service fee on revenue for apps distributed through Play, with
  the first 1 million USD per year at 15 percent under the small-business
  programme (verify current terms).
- A privacy policy URL, Data safety form, content rating questionnaire, ads
  declaration and target API compliance.
- An app signing key. Use Play App Signing and keep your upload key backed up.

Steps in Play Console:

1. Create the app with the permanent package name
   `com.raushan.dodgetheblocks`. The package name cannot be changed later.
2. Upload the signed AAB.
3. Complete the store listing: name, short description, full description,
   screenshots, feature graphic, icon and category.
4. Complete Data safety. This build collects nothing and has no network
   permission, so declare no data collection unless you add analytics or ads.
5. Complete the ads declaration as "No ads" while the monetization stub is
   disabled.
6. Complete content rating and target audience. Do not target children unless
   you have reviewed the Families policy.
7. Set up Play App Signing.
8. Run the required closed test, gather feedback, fix crashes, then apply for
   production.
9. Publish a staged rollout and watch Android vitals.

Do not claim revenue, downloads or store approval until they actually happen.

---

## Monetization

`scripts/monetization.gd` is an interface stub, not an ad implementation.

- `ADS_ENABLED` is `false`.
- `ads_available()` returns false.
- `reward_revive_available()` returns false.
- `request_rewarded_revive()` immediately reports failure.
- `maybe_show_interstitial()` returns false.
- The result screen hides the revive button while the stub is disabled.
- No ad SDK, ad network account, consent form or network permission is present.

This is intentional:

- No fake ads or placeholder ad UI.
- No ads during gameplay.
- No revenue claims.
- Nothing is enabled before an SDK, account, privacy policy and consent flow
  exist.

When you are ready to integrate AdMob:

1. Create an AdMob account and an Android app entry for
   `com.raushan.dodgetheblocks`.
2. Add the Godot Android AdMob plugin or a custom Android plugin.
3. Implement real banner, interstitial and rewarded callbacks in
   `monetization.gd`; keep the public function names so gameplay does not need
   to change.
4. Only enable interstitials between runs, never during gameplay, and rate-limit
   them. `MIN_RUNS_BETWEEN_INTERSTITIALS` is already defined.
5. Add a consent flow that complies with GDPR, UK GDPR, COPPA and Play Families
   policy as applicable.
6. Add an in-app purchase or Play Billing flow for "remove ads".
7. Test with AdMob test ad unit IDs first. Never click production ads yourself.
8. Update the Data safety form and ads declaration in Play Console.

Adding internet permission or an ad SDK changes the privacy and data-safety
answers. Do that before publishing, not after.

---

## Known limitations and what was not tested

### Verified on this machine

- Godot 4.7.2 project imports without script or scene errors.
- Headless test suite: 2,543 checks passed, 0 failed, exit code 0.
- Real rendering captures at 720 x 1280, 450 x 1000 and 720 x 960.
- Debug APK built for `arm64-v8a`, signed, zipaligned and verified with
  `apksigner`.
- APK manifest inspected: package `com.raushan.dodgetheblocks`, version 1 /
  1.0.0, min SDK 24, target SDK 36, portrait, VIBRATE only, no INTERNET.
- AAB build workflow is configured and documented. See the build log for the
  latest AAB result on your machine.

### Not verified

- Installation and play testing on a physical Android phone or tablet. The APK
  was built and inspected, not run on a device here.
- Google Play upload, review, closed testing or production approval.
- AdMob, Play Billing or any monetization flow. None is integrated.
- iOS, web or desktop export presets. Only Windows development and Android
  presets are included.
- Tablets and foldables beyond the three captured aspect ratios.
- Localisation. All text is English.
- Cloud saves or account sync. Saves are local to the device.
- 32-bit ARM devices. The APK is arm64-v8a only.
- Accessibility beyond large touch targets, readable contrast and keyboard
  navigation. A full screen-reader pass has not been done.

### Deliberate design limits

- One endless mode loop, no level editor, no online leaderboard, no accounts.
- The background and all sprites are procedural, so there are no texture atlases
  to optimise yet.
- The save file is plain JSON. It is not encrypted; it contains only scores and
  preferences, no personal data.
- Ads are disabled by design.

---

## Regenerating assets

All generated assets can be rebuilt from source:

```powershell
# Audio (requires Python 3)
python tools/gen_audio.py

# Android splash (requires Windows PowerShell and .NET drawing)
powershell -NoProfile -ExecutionPolicy Bypass -File tools/gen_splash.ps1

# PNG icons from the SVG sources (uses Godot)
& $GODOT --headless --path $PROJECT --script "res://tools/make_icon_pngs.gd"
```

The generated PNGs and WAVs are committed so a fresh clone does not need Python
or a rasteriser. If you replace them, keep the original SVG/scripts so the
result is reproducible.

---

## License

Project code, generated art and generated audio are released under the MIT
License. See `LICENSE`.

The engine, Godot, is licensed separately under the MIT License. Android and
Google Play are trademarks of Google LLC. AdMob and Play Billing have their own
terms.
