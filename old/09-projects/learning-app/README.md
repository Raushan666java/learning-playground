# Learning Playground app

A Next.js web app and Expo React Native mobile app for Android and iOS, sharing a FastAPI and MySQL backend. Create preparations for an exam, a language, an interview, or any other topic. Each preparation has its own lessons, attempts, reviews, and progress report. The AI backend path is included as a starter.

## Create a preparation

Choose **Tech Operations · 15 days** for the built-in Linux, networking, automation, cloud, and incident response course. Every day has a reading, a practical lab, a short closed-book test, and a different delayed retest. Open a lesson and choose **Mark studied and take test** to save reading progress separately from assessment results. Day 15 uses the Learning Playground app as the service you monitor, troubleshoot, and recover.

Select **New preparation** in the web app, or open the preparation picker in the mobile app. Name your goal, add a lesson and an optional study link, and enter a practice question plus a different delayed retest question. Use **Add lesson** to extend your path. Custom questions use short-answer matching that ignores case and extra whitespace. The current grading does not interpret paraphrases or essays.

A passing practice schedules a different retest three days later. A failed attempt schedules another practice the next day. A passing retest confirms the skill and schedules another review in seven days. Dates use UTC. The dashboard displays original Kadane attempts alongside new assessment records.

## Set up MySQL

Use a dedicated MySQL database and user. You can use an existing MySQL server or run the included Docker Compose database. With Compose, put `LEARNING_MYSQL_PASSWORD` and `LEARNING_MYSQL_ROOT_PASSWORD` in an untracked `.env` beside `compose.yml`, then run `docker compose up -d mysql` from this directory. The database listens on your computer at port 3307. Wait for MySQL to finish initializing before running the migration.

The app stores its practice history in a new database. Your existing SQLite tracker remains available for older lessons and answers. This version does not import them.

## Run the API

From this project directory in PowerShell:

```powershell
cd backend
python -m pip install -r requirements.txt
$env:DATABASE_URL = 'mysql+pymysql://learner:YOUR_URL_ENCODED_PASSWORD@127.0.0.1:3307/learning_playground'
python -m alembic upgrade head
python -m uvicorn main:app_factory --factory --host 127.0.0.1 --port 8000
```

Use the host, port, database name, and user from your MySQL setup. URL-encode any special characters in the password.

## Run the Next.js web app

Open a second terminal in this project directory:

```powershell
npm ci
$env:LEARNING_API_ORIGIN = 'http://127.0.0.1:8000'
npm run web:dev -- --hostname 127.0.0.1
```

Open the address Next.js prints. The web server proxies `/api/study` to FastAPI. Run `npm run web:build` to check types and build the app, then `npm run start -w @learning/web` to serve the build.

## Run the React Native app

From this project directory after `npm ci`:

```powershell
$env:EXPO_PUBLIC_LEARNING_API_ORIGIN = 'http://10.0.2.2:8000'
npm run mobile:dev
```

`10.0.2.2` is the Android emulator’s host alias. Use `http://127.0.0.1:8000` for an iOS simulator on the same host. For a physical device, configure a reachable HTTPS backend with access control. Start the Android or iOS simulator from Expo or connect a matching Expo client. Run `npm run mobile:check` for TypeScript and `npm run mobile:export` for Android and iOS JavaScript bundles. Signed APKs and IPAs require native build and signing tools.

The earlier Vite PWA remains in `frontend/` for the existing local demo. Next.js and React Native are the new entry points. Practice submissions and progress require a connection.
