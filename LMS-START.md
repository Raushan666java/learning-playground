# Study Loop developer pilot

This first slice of the [LMS plan](LMS-PLAN.md) serves one PostgreSQL lesson through Laravel Rust 0.3.0. The Expo app checks three maximum-subarray exercises locally. A wrong answer reveals the running sums and allows another try. Progress lasts only while the lesson is open.

## Run the API

Use Rust 1.99 or newer, Node 22.22 or newer and a dedicated empty PostgreSQL database. In Bash, set DATABASE_URL to its PostgreSQL URL before running these commands. Keep the token private. The server reads LMS_PILOT_TOKEN from the process environment.

```bash
cd backend
export APP_ENV=local
export APP_KEY="base64:$(openssl rand -base64 32)"
export LMS_PILOT_TOKEN="$(openssl rand -hex 32)"
cargo build --locked
target/debug/study-api migrate
node smoke.mjs
printf 'Pilot token  %s\n' "$LMS_PILOT_TOKEN"
target/debug/study-api serve --host 127.0.0.1 --port 8000
```

The smoke test starts two successive servers on port 18762. It verifies access and rejection of the old token after restart. GET /up is public. GET /api/v1/lessons/kadane requires a Bearer token. Generate a new token and restart to revoke access. This private development setup has no multi-user identity, rate limiting or per-device revocation. Keep it off the public internet.

## Run the app

In another terminal, with an Android emulator and Expo Go available, run the following from the repository root.

```bash
cd mobile
npm ci
npm test
npm run android
```

The Android emulator uses 10.0.2.2 to reach the host. For a physical Android device connected by USB, run `adb reverse tcp:8000 tcp:8000` and start Expo with `EXPO_PUBLIC_API_URL=http://127.0.0.1:8000 npx expo start`. Use a trusted HTTPS origin for other devices. Never include the pilot token in Expo public configuration. Enter it on the opening screen.

Verify that an invalid token fails, then open the lesson. Try 5 on the first drill to see the carry trace. Complete the series with 7, -1 and 4. Check the retry action. Use `npx expo export --platform android --platform ios` to check bundling. Native installation and physical device testing are separate steps.
