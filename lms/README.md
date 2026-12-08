# Learning Playground LMS

## Stack

The primary web app uses Next.js App Router, React, and TypeScript. The Android and iOS app uses Expo, React Native, TypeScript, and Expo SecureStore. Both use a Node.js 24 HTTP API with MySQL via mysql2. The labs use Python. The roadmap adds account-based cross-device sync.

## Run the web app

Start MySQL and create the `learning_playground_lms` database and a dedicated user.
Grant that user CREATE, REFERENCES, SELECT, INSERT, UPDATE, and DELETE on that database.
Copy `.env.mysql.example` to `.env` and fill in the MySQL connection values.
The API creates its progress table at startup.

In separate PowerShell terminals from this LMS directory:

```powershell
npm.cmd ci
npm.cmd run api
```

```powershell
npm.cmd --prefix web ci
npm.cmd --prefix web run dev
```

Open http://localhost:3000. Next.js proxies browser API requests to port 4173.

## Run the mobile app

For a physical phone on a trusted local network, set `$env:LMS_HOST = '0.0.0.0'` before starting the API. From `mobile`, set `$env:EXPO_PUBLIC_LMS_URL = 'http://YOUR_PC_LAN_IP:4173'` and run `npm.cmd ci` followed by `npx.cmd expo start`. Use an SDK-compatible Expo Go app or development build. Android Emulator can reach the PC loopback with `http://10.0.2.2:4173`.

The starter uses anonymous browser and phone sessions. Progress persists per session. Account-based sync is a later milestone. The server defaults to loopback and should only be exposed to your local development network.

## Run a Python lab

Use a Python virtual environment, install `requirements.txt`, and configure environment variables from `.env.example` as required by the lab. Run lab commands from this LMS directory. See [LMS-PLAN.md](LMS-PLAN.md) for the roadmap.


## Learning how to learn

Each lab includes a recall question. Try answering it before opening the source, run the lab, then explain the result in your own words. Enrolled learners can schedule a review after reflecting. Successful recall advances through 1, 3, 7, 14, and 30 days. Selecting Needs more practice schedules another review the next day.

A signed-in learner can enroll, study on web and phone, pass the knowledge check, and submit lab evidence. The certificate requires all seven labs, a perfect knowledge check, and an instructor pass. Anonymous completion stays associated with the original browser or phone session.

## Instructor setup

Create an account first. A database administrator can grant it the instructor role by updating its accounts.role value in MySQL. A learner cannot assign this role through the app. Instructors use the web review queue to assess evidence and publish updated course titles and objectives. The same seven stable labs remain available, and existing enrollments retain their published course version.

## Integration test

Use a fresh disposable MySQL database named with the prefix lms_test_. Start the API with that database, set LMS_TEST_ORIGIN to the running API or Next.js URL, and run node api/smoke.mjs using the same MySQL connection environment values. The test writes course, account, progress, review, and grading data to the disposable database.

Before a hosted release, configure HTTPS and secure cookies and add account recovery, abuse controls, and operational monitoring.


For MySQL password authentication, configure MYSQL_SSL_CA_FILE with your server's trusted CA for TLS, or MYSQL_SERVER_PUBLIC_KEY_FILE with the trusted MySQL RSA public key for local development.
## Run the hosted stack

On a Docker host, set LMS_DB_PASSWORD to a strong unique value in the Compose environment and run docker compose up -d --build. The web service listens on host loopback port 3015. Configure the HTTPS reverse proxy to forward /lms and /lms/* with the original path intact. MySQL and the API stay on the internal Compose network. Back up the mysql-data volume before upgrades.
