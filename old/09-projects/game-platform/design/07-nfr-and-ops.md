# 07 — Non-functionals, security, ops

The parts nobody demos and everybody gets asked about in an interview.

## 1. Performance budgets

Numbers first, then design to hit them.

| Metric | Budget | Measured how |
|---|---|---|
| Move round-trip (client tap → both clients render) | **< 150 ms** p95 on 4G | timestamp in the move payload, logged server-side |
| WS reconnect + snapshot render | < 500 ms p95 | client measures connect → first paint of snapshot |
| REST p95 (leaderboard, 200 entries) | < 200 ms | `/metrics` timing middleware |
| First contentful paint (web) | < 1.5 s on 3G Fast | Lighthouse, once per week |
| JS bundle (web, gzipped) | **< 250 KB** | `vite build` report — no chart library, no UI kit |
| APK/IPA install size (Expo) | < 30 MB | Expo build output |
| Memory per room | < 200 KB | 4 players × 4 tokens × small dicts; rooms are cheap |
| Concurrent rooms per 1 vCPU process | **≥ 100** | load test in week 7 |

If a budget is missed, the fix is a design change, not "we'll optimise later".
The bundle one is the most likely to break: adding a component library blows
250 KB instantly. Build the six components by hand.

## 2. Security

### Auth

- Passwords: `argon2id` (or `bcrypt` cost 12). Never SHA-256, never unsalted.
- JWT HS256, 7-day expiry, `sub` = user id, `role` claim for admin.
- Secret from environment (`JWT_SECRET`), never committed, rotated by redeploy.
- No refresh tokens in v1 — 7 days is longer than a tournament.

### Authorisation — the whole list

| Action | Rule |
|---|---|
| Create/join room | any authenticated user |
| Start room | host only (first player, recorded on create) |
| Roll/move | the player whose `turn` it is, in that room, only |
| Create contest | any authenticated user; becomes `owner_id` |
| Join private contest | `join_code` match required |
| Submit squad | authenticated, own squad, match not started |
| Enter scores / finalize | `role == "admin"` in JWT |
| Read leaderboard | authenticated (no public scraping) |

Every one of these is checked **server-side**, in that order, and there is a test
per row. A fantasy app where the client decides its own points is a fake app.

### Transport and app surface

- HTTPS only; HSTS; `wss://` only in production (a mixed-content `ws://` is a
  silent security downgrade).
- CORS: exact origin list in prod (`https://<domain>`), `*` only in dev.
- Security headers: `X-Content-Type-Options: nosniff`,
  `X-Frame-Options: DENY`, `Referrer-Policy: no-referrer`,
  `Content-Security-Policy: default-src 'self'`.
- Rate limits per 04 §7, implemented in `app/limits.py`, backed by an in-memory
  counter keyed by IP + route (Redis later, not now).
- Input validation via Pydantic models everywhere — no raw `dict` bodies.
- SQL via SQLAlchemy bound parameters — no string-built SQL, ever.
- Logs never contain passwords, tokens, or full phone numbers (mask to
  `98******10`).

### Abuse cases worth naming

| Attack | Mitigation |
|---|---|
| Client sends a fake dice value | server ignores any client dice; `roll` takes no value |
| Client sends someone else's `player_id` | actor is derived from the JWT, never from the payload |
| Replay a captured move | `seq` check; stale seq is ignored and re-synced |
| Brute-force login | 5/min/IP + argon2 cost |
| Squad after lock | `matches.starts_at` compared to server clock |
| Enumerate private contests | join_code is 6 chars of `A-Z2-9` (32^6 ≈ 1.07e9), rate limited |
| SQL injection through `join_code` | bound parameters + `length = 6` check |

## 3. Reliability and failure modes

| Failure | Behaviour | User sees |
|---|---|---|
| WS drops | client reconnects with backoff (0.5s, 1s, 2s, 4s, cap 10s); snapshot restores | "Reconnecting…" banner, board frozen |
| Process restarts | in-memory rooms lost; results already persisted survive | "This room has ended" — acceptable in v1 (ADR-4) |
| DB down | auth and fantasy return 503; live Ludo rooms keep playing (no DB in the move path) | fantasy shows Retry; Ludo unaffected |
| Turn timer expires | server auto-skips (rolls, or skips an unplayable roll) | banner changes player |
| Duplicate move (network retry) | ignored by `seq` | nothing visible |
| Admin finalizes twice | idempotent recompute, identical leaderboard | nothing visible |
| Two tabs, same user, same room | second connection replaces the first (last-writer wins on connection) | older tab shows "opened elsewhere" |

That table is the honest v1: **a live match does not survive a deploy**. Writing
it down is better than discovering it during a demo.

## 4. Observability

Minimum viable, no vendor:

- **Structured JSON logs** per request: `ts, level, route, status, ms, user_id,
  room_code, seq`.
- **`/health`** → `{status, db, rooms, version}`; `/health/deep` pings the DB.
- **`/metrics`** — counters: rooms_active, moves_applied, moves_rejected by
  code, ws_connections, login_failures; histogram: move_latency_ms.
- **Event log per room** in memory (ring buffer of 100) — dump it when a bug is
  reported. This is the single most useful debugging artefact for a socket app.
- Log `MoveError.code` at INFO, not ERROR: a rejected illegal move is normal.

Interview-worthy sentence: *"rejections are logged with their rule code, so
'squad validation looks broken' is a query, not a debugging session."*

## 5. Deploy

```
/etc/nginx/sites-available/game
  server_name game.example.com
  /            → /var/www/game/web   (static SPA, try_files → index.html)
  /api/        → 127.0.0.1:8000
  /ws/         → 127.0.0.1:8000     (Upgrade + Connection headers, proxy_read_timeout 1h)
```

`systemd` unit runs `uvicorn app.main:app --host 127.0.0.1 --port 8000 --workers 1`.

**`--workers 1` is a requirement, not a preference**: rooms live in memory, so a
second worker means two disjoint worlds and players that can't see each other.
Horizontal scaling needs the Redis broker in 02 §7.

Deploy sequence (`deploy.sh`):

1. `git pull` on the server
2. `pip install -r requirements.txt`
3. `alembic upgrade head`
4. `npm ci && npm run build` in `web/` → copy `dist/` to `/var/www/game/web`
5. `systemctl restart game`
6. `curl -fsS localhost:8000/health` → fail loudly if not 200

Before every deploy: `pg_dump` to `/var/backups/game/$(date +%F).sql.gz`. A
migration without a backup in the same runbook step is how people lose tables.

## 6. Privacy and the legal line, enforced in code

Two greps that must return nothing:

```bash
grep -ri "razorpay\|cashfree\|stripe\|paytm" backend/ web/ mobile/
grep -ri "wallet\|deposit\|withdraw\|prize_pool\|entry_fee" backend/ web/ mobile/
```

Run them in CI. If a payment dependency ever appears, the build fails — that's
how a legal decision survives six months of future-you.

Data we hold: phone, name, password hash, picks, results. Nothing else. No
addresses, no PAN, no KYC documents, no payment data — because there is no
payment. A one-page privacy note in the app covers it; Play Store requires the
data-safety form to match reality, and this reality is easy to declare.

Deletion: `DELETE /api/me` cascades squads and room memberships. Store nothing
that can't be deleted.

## 7. Testing strategy

| Layer | What | Count target |
|---|---|---|
| Engine unit | every rule in 05 §7 | 20 (week 1) |
| Scoring unit | hand-computed fixtures, C/VC multipliers, bonuses | 20 (week 5) |
| Validator unit | each squad rule to its own error code | 8 |
| API integration | auth, create squad, join by code, leaderboard | 12 |
| WS integration | connect, roll, move, illegal move, reconnect snapshot | 6 |
| Boundary | no I/O imports in `games/` and `fantasy/scoring.py` | 2 |
| Manual | 4 tabs + 2 phones end-to-end | week 7 |

No coverage percentage target. The rule is: **any bug found twice gets a test
before the fix is merged.**

## 8. Cost

| Item | Monthly |
|---|---|
| VPS (2 vCPU, 2 GB, Hetzner/DigitalOcean) | $6–12 |
| Domain | ~$12/year |
| TLS | $0 (certbot) |
| Expo builds | $0 (local) / EAS free tier |
| Postgres | same VPS |
| **Total** | **under $15/month** |

That's the whole operating cost, and it's why this project is worth building:
portfolio-grade for the price of a Netflix subscription. It is not, and was never
going to be, a business — the money version is building this **for** an operator
(fantasy-league/PARITY.md §"Where the money actually is").
