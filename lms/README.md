# Journey Learning Studio

The studio imports AI Engineering Journey's Markdown, MDX and published chapter bundles. Next.js serves the web interface at `/lms/`. Laravel Go serves course files and stores accounts, learning progress, instructor feedback and interview practice in MySQL. The Expo app has a native course library and opens the shared reader in a WebView.

## Build the catalog

Use Python 3.10 or newer. From this directory, run:

```sh
python -m pip install -r requirements.txt
python build.py ../../ai-engineering-journey
```

Pass the actual checkout location as the last argument. The importer writes `web/data/catalog.json` and one file per chapter. It reads all documents under `site/docs/courses` and includes published chapter bundles absent from that directory. Original questions with answer keys support grading. Questions without keys are available for practice. The catalog also includes the phase introductions and English lessons from docs/ai-engineering-from-scratch/phases. Learning How to Learn and the flagship AI tracks appear first. Rerun the import after updating the curriculum. Chapter identifiers remain stable across content edits. The importer bundles the source image directory. External resources can require internet access.

## Run the full stack

Build the catalog, then choose one of the following setups.

### Local development

1. Install Go 1.27, Node 24 and MySQL 8. Use a dedicated database. On an existing installation, back up the database before upgrading. The migration reuses existing studio tables and bcrypt password hashes. Sign in again to start a new session.
2. In `api/`, copy `.env.example` to `.env` on first setup. Set `DATABASE_URL` with a MySQL connection URL. Run `go run . key:generate` once, then `go run . migrate` and `go run . serve --host 127.0.0.1 --port 8000`. Keep the working directory at `api/` so the server can read the sibling `web/` directory.
3. In `next/`, run `npm ci`, `npm run build`, then `npm start -- --hostname 127.0.0.1 --port 3031`. Open http://127.0.0.1:3031/lms/. To use a different backend, set `LMS_SERVICE_ORIGIN` before building Next.js.
4. Check `/up`, `/api/version` and `/api/courses` on port 8000. Both clients use Next.js as the same-origin gateway. It forwards `/lms/studio.json?action=state` and all JSON writes to `/api/studio`. Sessions expire after seven days. The optional Laravel starter page is separate from the learner UI.

### Docker Compose

Set `LMS_DB_PASSWORD` and a unique Laravel `APP_KEY` in the environment, then run `docker compose up --build -d`. The Go service applies migrations on startup. Open http://127.0.0.1:3030/lms/. MySQL data persists in `studio_db`. For a hosted installation serve Next.js through HTTPS and set `LMS_HTTPS=1`. Set the mobile URL explicitly when using port 3030.

## Learn

Open the library, search by course or chapter title, choose a course and start reading. Write recall notes, submit chapter quizzes and mark completed chapters. Reviews are scheduled at 1, 3, 7, 14 and 30 days. The dashboard shows active courses, upcoming work and a downloadable progress report. Guest progress stays on the device. Signed-in progress persists across sessions. Practice scores are for personal study.

## Learning paths and instructor feedback

Signed-in users can create private ordered paths from chapters across the full library. Instructors can publish shared paths and review practical submissions with a pass or revision request. An administrator can grant this role to an existing, verified learner by inserting the learner ID into the private MySQL table `studio_instructors`. The web interface cannot grant this role. Learners can see their feedback in the progress report.

## Mobile

From `mobile/`, install dependencies and run `npm start`. The Android emulator defaults to `http://10.0.2.2:3031/lms/`. For a phone, set `EXPO_PUBLIC_STUDIO_URL` to a reachable HTTPS deployment ending in `/lms/` before building. The responsive web app also supports installation on compatible browsers and caches previously opened chapters.

On Windows, run the build-emulator.ps1 script from the mobile directory to produce an x86_64 debug APK with an embedded JavaScript bundle. It connects to the Next.js gateway through the Android emulator host alias.

### Offline Android phone APK

After importing the catalog, install the mobile dependencies with `npm ci`. With Python, JDK 17 and the Android SDK installed, run `.\build-emulator.ps1 -Phone` in PowerShell from `mobile/`. This builds a debug-signed ARM64 APK at `mobile/dist/Journey-Studio-ARM64.apk` with the catalog, chapters and interview practice included. The build generates the native project if missing. Keep native customizations in tracked Expo configuration.

This edition opens directly into offline study. Progress stays on the device and is lost on uninstall or when app storage is cleared. External links require connectivity. Use the connected edition for account sync and instructor features. The two editions share an application ID. Use the same signing key for upgrades.

## Verification

Set LMS_SMOKE_ORIGIN to a disposable test installation, then run node tests/learner-flow.mjs. The test creates separate learner accounts and checks path privacy, score calculation, submissions, and saved progress after sign-in.

## Interview studio

Open `/lms/#interviews` or choose Interview practice in the mobile app. The shared reader provides 33 topics and two alternating prompts per topic. Each round has an optional ten-minute timer, written recall, an explanation, three self-checks and a reflection. Answers are temporary and are never executed. The notebook retains the latest reflection per topic. Self-checks are learner reports, not hiring predictions.

Guest practice uses browser storage. Signed-in practice uses the studio_practice table in the configured database. A first attempt or a missed check schedules a one-day review. Full self-checks on due reviews advance the interval to 3, 7, 14 and 30 days. Early retries do not advance the stage. The interview queue is separate from chapter reviews. Run the learner smoke test on a disposable server to check persistence and account isolation.

Run `go test ./...` from `api/` with a disposable database configuration that allows the test runner to create its own database. Use the Next.js base URL ending in `/lms/` as `LMS_SMOKE_ORIGIN`.

## Free public study edition

[Open the public site](https://raushan666java.github.io/learning-playground/). GitHub Pages publishes the root of the separate `gh-pages` branch. The site is a static snapshot. It uses browser storage for notes, quizzes, review dates, paths, practice work and interview reflections. Clearing site data removes them. Avoid sensitive information on shared devices. The public build has no account login, instructor review, or server sync. The connected Next.js, Laravel Go and MySQL installation stays separate.

After rebuilding the catalog, run `python export-pages.py <new-empty-output-path>` from `lms/` using a destination that does not exist yet. Check the output via a local HTTP server. To update the site, use a separate checkout of `gh-pages`, replace its site files with the verified export (including `.nojekyll`), and commit and push normally. Never copy environment files, databases, local learner data or backend code to that branch.
