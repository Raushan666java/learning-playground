# 04 — API contract

REST for fantasy and auth, WebSocket for live rooms. Both under one domain.

## 1. Conventions

| Rule | Value |
|---|---|
| Base path | `/api` for REST, `/ws` for sockets |
| Content type | `application/json; charset=utf-8` |
| Auth | `Authorization: Bearer <jwt>` (HS256, 7-day expiry) |
| Errors | `{"error": {"code": "...", "message": "...", "details": {...}}}` |
| Success codes | 200 read, 201 created, 204 no content |
| Error codes | 400 validation, 401 unauthenticated, 403 not allowed, 404 missing, 409 conflict, 422 semantic rule broken, 429 rate limited, 500 server |
| Time | ISO-8601 UTC strings (`2026-12-20T13:30:00Z`) |
| Ids | UUIDv4 strings |
| Versioning | path prefix if it ever breaks: `/api/v2`. Not now |

Malformed body → 400. Well-formed but rule-breaking (11 players required) → 422
with the rule name in `details.rule`. That split matters: the client shows
different UI for "we sent garbage" vs "you picked 10 players".

## 2. Auth

### `POST /api/auth/register`

```json
{ "phone": "9876543210", "name": "Raushan", "password": "min8chars" }
```
→ `201`
```json
{ "token": "eyJ...", "user": { "id": "uuid", "name": "Raushan" } }
```

### `POST /api/auth/login`

```json
{ "phone": "9876543210", "password": "min8chars" }
```
→ `200` `{ "token": "...", "user": {...} }` · `401 INVALID_CREDENTIALS`

Phone is the identifier: it's what an Indian user remembers, and it gates
nothing (no SMS in v1 — that's an upgrade, not a dependency).

## 3. Fantasy

| Method | Path | Purpose |
|---|---|---|
| `GET` | `/api/matches?status=upcoming` | match list |
| `GET` | `/api/matches/{id}` | match + teams |
| `GET` | `/api/matches/{id}/players` | players with credits, role, team |
| `GET` | `/api/matches/{id}/contests` | contests + entry counts |
| `POST` | `/api/contests` | create contest (owner only) |
| `POST` | `/api/contests/{id}/join` | join with `{"join_code":"AB12CD"}` |
| `POST` | `/api/contests/{id}/squads` | create squad |
| `GET` | `/api/contests/{id}/leaderboard` | ranked squads |
| `GET` | `/api/me/squads` | my squads, all contests |

### Create squad

```json
{
  "player_ids": ["uuid", "..."],
  "captain_id": "uuid",
  "vice_captain_id": "uuid"
}
```

Validation, in this exact order (first failure returned):

| # | Rule | Code | Rule name |
|---|---|---|---|
| 1 | 11 players, no duplicates | 422 | `SQUAD_SIZE` |
| 2 | all players in this match | 422 | `PLAYER_NOT_IN_MATCH` |
| 3 | ≤ 7 from one team | 422 | `TEAM_LIMIT` |
| 4 | credits total ≤ 100 | 422 | `CREDIT_LIMIT` |
| 5 | captain and vice-captain are in the squad and differ | 422 | `CAPTAIN_INVALID` |
| 6 | match has not started | 409 | `SQUAD_LOCKED` |
| 7 | no existing squad for this user in this contest | 409 | `SQUAD_EXISTS` |

Response `201`:
```json
{ "id": "uuid", "credits_used": 98.5, "players": [...], "total_points": 0 }
```

### Leaderboard

```json
{
  "contest_id": "uuid",
  "entries": [
    { "rank": 1, "user": "Raushan", "squad_id": "uuid", "points": 412 },
    { "rank": 2, "user": "Amit",   "squad_id": "uuid", "points": 398 }
  ],
  "updated_at": "2026-12-20T18:40:00Z"
}
```

Ranks are competition ranks (1,2,2,4). Points come from the scoring engine, never
from a stored client value.

## 4. Admin

| Method | Path | Purpose |
|---|---|---|
| `POST` | `/api/admin/matches/{id}/scores` | bulk upsert `player_scores` |
| `POST` | `/api/admin/matches/{id}/finalize` | lock match, recompute, mark finished |
| `POST` | `/api/admin/rooms` | create room (also available to players) |
| `GET` | `/api/admin/health` | queue counts, room count, db ping |

Admin auth: `users.role = 'admin'` claim inside the JWT. No separate login, no
shared password. Finalize is idempotent — call it twice, same leaderboard.

## 5. WebSocket protocol

### Connect

```
wss://<host>/ws/rooms/{code}?token=<jwt>
```

Auth happens on connect: invalid/expired token → close `4401`. Unknown code →
close `4404`. Room full → close `4409`. Accepted → server immediately sends a
`snapshot`.

### Envelope

Every message is `{"type": "...", ...}`. Unknown `type` is ignored (forward
compatibility), not an error.

**Client → server**

| Type | Payload | Notes |
|---|---|---|
| `roll` | `{"seq": 41}` | asks the server for a dice value |
| `move` | `{"token": 2, "seq": 42}` | `token` is the index 0–3 |
| `ping` | `{}` | keeps proxies awake; server replies `pong` |
| `leave` | `{}` | voluntary exit; seat stays for reconnect |

**Server → client**

| Type | Payload |
|---|---|
| `snapshot` | `{"seq": 42, "view": {...}, "deadline": "2026-...Z"}` |
| `state` | `{"seq": 43, "view": {...}, "deadline": "...", "last": {"player": "a", "move": {...}}}` |
| `event` | `{"name": "capture", "data": {"by": "a", "victim": "b"}}` |
| `error` | `{"code": "NOT_YOUR_TURN", "message": "...", "seq": 42}` |
| `pong` | `{}` |

### Ordering and duplicate protection

- Server is authoritative on `seq`. A client `seq` lower than the room's current
  `seq` is treated as a retry: ignored, and the server re-sends the current
  `state`.
- Broadcasts are per-player `view(state, player_id)`. Never one payload for
  everyone — that's how hidden information leaks.

### Close codes

| Code | Meaning | Client behaviour |
|---|---|---|
| `4401` | bad/expired token | re-login, then reconnect |
| `4404` | unknown room | show "room not found" |
| `4409` | room full | show "room is full" |
| `4410` | server shutting down | reconnect with backoff |
| `1006` | network drop | reconnect immediately (snapshot covers the gap) |

### Reconnect contract

1. Client reconnects with the same token.
2. Server sends `snapshot` with current `seq` and `deadline`.
3. Client discards local state and renders the snapshot.
4. Any moves missed while offline are simply absent — the snapshot is truth.

No event replay, no move log in v1. A snapshot is cheaper and cannot drift.

## 6. Error code catalogue (client-facing)

```
INVALID_CREDENTIALS   INVALID_TOKEN      NOT_YOUR_TURN
WRONG_PHASE           ILLEGAL_MOVE       TOKEN_NOT_MOVABLE
SQUAD_SIZE            TEAM_LIMIT         CREDIT_LIMIT
CAPTAIN_INVALID       SQUAD_LOCKED       SQUAD_EXISTS
PLAYER_NOT_IN_MATCH   MATCH_NOT_FOUND    ROOM_NOT_FOUND
ROOM_FULL             RATE_LIMITED       INTERNAL
```

Every code has exactly one meaning. The client switches on the code, never on
the message text.

## 7. Rate limits (per IP, per minute)

| Endpoint | Limit |
|---|---|
| `POST /auth/login` | 5 |
| `POST /auth/register` | 3 |
| `POST /contests/{id}/squads` | 10 |
| WS `roll`/`move` | 60 (a human cannot exceed this) |

429 with `Retry-After`. Limits live in one place (`app/limits.py`) so they're
auditable, not scattered through handlers.
