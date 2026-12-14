# Journey Learning Studio

The studio imports AI Engineering Journey's Markdown, MDX and published chapter bundles. Next.js serves the web interface at `/lms/`. A PHP service serves chapter material and stores learner accounts and progress in MySQL. The Expo app has a native course library and opens the shared reader in a WebView.

## Build the catalog

Use Python 3.10 or newer. From this directory, run:

```sh
python -m pip install -r requirements.txt
python build.py ../../ai-engineering-journey
```

Pass the actual checkout location as the last argument. The importer writes `web/data/catalog.json` and one file per chapter. It reads all documents under `site/docs/courses` and includes published chapter bundles absent from that directory. Original questions with answer keys support grading. Questions without keys are available for practice. The catalog also includes the phase introductions and English lessons from docs/ai-engineering-from-scratch/phases. Learning How to Learn and the flagship AI tracks appear first. Rerun the import after updating the curriculum. Chapter identifiers remain stable across content edits. The importer bundles the source image directory. External resources can require internet access.

## Run the full stack

Set `LMS_DB_PASSWORD` in the shell, build the catalog, and run `docker compose up --build -d`. Open `http://127.0.0.1:3030/lms/`. For a hosted installation, forward HTTPS to the web service and set `LMS_HTTPS=1`. MySQL stores account and progress data in the `studio_db` volume.

For development without Docker, run PHP 8.1+ with PDO MySQL. Set `LMS_DSN`, `LMS_DB_USER` and `LMS_DB_PASSWORD` for a dedicated MySQL database and run `php -S 127.0.0.1:3028 -t web`. From `next/`, run `npm ci`, `npm run build` and `npm start -- --port 3030`. The default service origin is `http://127.0.0.1:3028`. Set `LMS_SERVICE_ORIGIN` before building to change it.

## Learn

Open the library, search by course or chapter title, choose a course and start reading. Write recall notes, submit chapter quizzes and mark completed chapters. Reviews are scheduled at 1, 3, 7, 14 and 30 days. The dashboard shows active courses, upcoming work and a downloadable progress report. Guest progress stays on the device. Signed-in progress persists across sessions. Practice scores are for personal study.

## Learning paths and instructor feedback

Signed-in users can create private ordered paths from chapters across the full library. Instructors can publish shared paths and review practical submissions with a pass or revision request. An administrator can grant this role to an existing, verified learner by inserting the learner ID into the private MySQL table `studio_instructors`. The web interface cannot grant this role. Learners can see their feedback in the progress report.

## Mobile

From `mobile/`, install dependencies and run `npm start`. The Android emulator defaults to `http://10.0.2.2:3028/`. For a phone, set `EXPO_PUBLIC_STUDIO_URL` to a reachable HTTPS deployment ending in `/lms/` before building. The responsive web app also supports installation on compatible browsers and caches previously opened chapters.

On Windows, run the build-emulator.ps1 script from the mobile directory to produce an x86_64 debug APK with an embedded JavaScript bundle. It connects to the local PHP service through the Android emulator host alias.

## Verification

Set LMS_SMOKE_ORIGIN to a disposable test installation, then run node tests/learner-flow.mjs. The test creates separate learner accounts and checks path privacy, score calculation, submissions, and saved progress after sign-in.

## Interview studio

Open `/lms/#interviews` or choose Interview practice in the mobile app. The shared reader provides 33 topics and two alternating prompts per topic. Each round has an optional ten-minute timer, written recall, an explanation, three self-checks and a reflection. Answers are temporary and are never executed. The notebook retains the latest reflection per topic. Self-checks are learner reports, not hiring predictions.

Guest practice uses browser storage. Signed-in practice uses the studio_practice table in the configured database. A first attempt or a missed check schedules a one-day review. Full self-checks on due reviews advance the interval to 3, 7, 14 and 30 days. Early retries do not advance the stage. The interview queue is separate from chapter reviews. Run the learner smoke test on a disposable server to check persistence and account isolation.

## Laravel Go backend

The new API lives in `api/` and uses Laravel Go with MySQL. It runs alongside the current PHP service. Next.js and Expo still use the original service for sign-in, progress, quizzes and practice. Keep the existing database separate while those contracts are migrated.

Build the catalog above first. From `api/`, install Go 1.27, copy `.env.example` to `.env` on a fresh checkout and set `DATABASE_URL` to a dedicated MySQL database. Run `go run . key:generate`, `go run . migrate` and `go run . serve --host 127.0.0.1 --port 8000`. The optional Laravel starter page requires `npm ci` and `npm run build` in that directory. The student UI remains in Next.js.

Check `GET /up`, `GET /api/version` and `GET /api/courses`. The courses endpoint serves the generated `web/data/catalog.json` from the sibling directory. Keep that relative path when deploying. Run `go test ./...` with a disposable database configuration that allows the test runner to create its own test database.
