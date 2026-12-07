# Learning Playground app

A local web app and mobile PWA with three starter lessons on Kadane’s algorithm, SQL LEFT JOIN, and HTTP response codes. Open a lesson, submit a practice test, and see feedback, recent attempts, reviews due, and confirmed skills.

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

## Run the dashboard

Open a second terminal in this project directory:

```powershell
cd frontend
npm ci
npm run dev -- --host 127.0.0.1
```

Open the local URL Vite prints. Start practice, submit both traces, and refresh the dashboard to see that the saved attempt persists. Run `npm run build` to type-check and build the frontend.

After building the frontend, restart FastAPI to serve the built dashboard at `http://127.0.0.1:8000/` without Vite. This build includes the PWA manifest and service worker. Phone installation requires a reachable, secured HTTPS deployment. Keep this single-user app local until access control is configured. Practice submissions and progress require a connection.
