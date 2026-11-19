# 08 — Architecture decision records

Nine decisions. Each one records what we chose, what we rejected, and what would
make us revisit. A change to any of these is an edit here first, then code.

Format: **Context → Decision → Alternatives rejected → Consequences → Revisit when.**

---

## ADR-1 — Free-to-play only; no money anywhere in the product

**Context.** "Build something like Dream11." The Promotion and Regulation of
Online Gaming Act, 2025 (Act 32 of 2025; Rules notified 22 Apr 2026) requires a
National Online Gaming Commission licence to collect deposits or run
prize-based competitions; unlicensed operation is punishable by fines **and
imprisonment**. Dream11 paused paid contests in Aug 2025 — over 90% of revenue —
for this reason. 28% GST on deposits, plus app-store and payment-gateway
restrictions on real-money gaming, make paid contests a company-scale problem.

**Decision.** No wallet, no entry fee, no cash prize, no payment SDK, no
`prize`/`wallet`/`deposit` strings. "Contest" means a scoring group. CI greps for
payment symbols and fails the build (07 §6).

**Rejected.** (a) Paid contests — needs a licence we don't have. (b) Building for
an unlicensed operator — aiding an offence. (c) "Free entry, cash prize funded by
ads" — still a prize-based competition; still gated.

**Consequences.** Simpler product (no KYC, AML, refunds, disputes, fraud), legal
to publish, and the portfolio story is stronger ("the scope came from the law").
Weaker retention loop: no stakes, so the fun must come from friends and
leaderboards.

**Revisit when.** Never for v1. Commercially, the route is *building for* a
licensed or foreign operator — a freelance project, not this repo's product.

---

## ADR-2 — Games are plugins behind a four-method interface

**Context.** Multiple games (Ludo, Tambola, later fantasy) in one app. The
default failure is copy-paste per game: three auth systems, three bug sets,
abandonment at game two.

**Decision.** `platform/engine.py` defines `GameEngine`: `initial_state`,
`apply`, `is_over`, `view`. The platform owns players, rooms, turns, timers,
reconnect and broadcast. `games/*` knows nothing about sockets, DB or HTTP.

**Rejected.** (a) Separate service/app per game — triples ops for zero benefit at
this scale. (b) One big `if game == "ludo"` branch tree — unmaintainable by game
three. (c) A generic rules DSL — over-engineering before two engines exist.

**Consequences.** Adding Tambola touches only `games/tambola.py` + a registry
entry. Engines are pure → tests need no DB, no server, no ports. Slight
indirection cost: every move goes through one function, which is exactly where
you want the audit point.

**Revisit when.** A game needs sub-frame timing (action games). Then the contract
gains a tick/step concept — but that game isn't in scope.

---

## ADR-3 — Server-authoritative state; clients send intent only

**Context.** Every client-side game has the same two bugs: cheatable dice and
desynced boards.

**Decision.** The client never computes a dice value, never validates its own
move, never holds authoritative state. It sends `{type: "roll"}` or
`{type: "move", token: 2}` and renders what comes back. `apply` validates turn,
phase, legality and bonds; illegal moves raise `MoveError` and change nothing.

**Rejected.** (a) Client-authoritative with server spot-checks — cheatable and
trust-based. (b) Optimistic client rendering with rollback — extra complexity for
a turn-based game where 150 ms is imperceptible.

**Consequences.** One source of truth; reconnect is trivial (send a snapshot);
cheating requires compromising the server. Cost: every interaction needs a round
trip — acceptable at < 150 ms.

**Revisit when.** A realtime action game (carrom) where prediction matters. Then
add prediction to that client only, never to the platform.

---

## ADR-4 — Rooms in memory, results in the database; single process

**Context.** Live match state changes many times per second; a result matters
forever. Persisting every move costs a DB write per tap for no product value.

**Decision.** Room state lives in a dict in the API process. On finish (or
forfeit), write one `game_results` row. Run **one uvicorn worker**.

**Rejected.** (a) Persist every move — write amplification, but replay for free.
(b) Redis from day one — an extra service to run and debug before 100 rooms
exist. (c) Postgres as the room store — a DB round trip inside the move path.

**Consequences.** A deploy or crash kills live rooms. Acceptable: v1 has no paying
users and no tournaments. `--workers 1` is mandatory (07 §5) — two workers means
two worlds.

**Revisit when.** > 100 concurrent rooms, or a second API instance is needed.
Then: serialize room state to Redis, broadcast via pub/sub, sticky upgrade by
`room_code`. Estimated as 2–3 days of work, deliberately not done now.

---

## ADR-5 — WebSocket for live games, REST for fantasy

**Context.** Two modules with different clocks.

**Decision.** Ludo: `wss://.../ws/rooms/{code}`. Fantasy: REST only. Auth
identical (JWT in both).

**Rejected.** (a) WS for fantasy too — polls an event-driven domain, adds
reconnect logic to a page that doesn't need it. (b) Polling for Ludo — a 1 s poll
either feels laggy or melts the server; 4 players × 1 req/s is silly.

**Consequences.** Two transport paths means two error surfaces, but each is small
and the engine is shared. Sequenced: WS in week 2, fantasy REST in week 5.

**Revisit when.** Fantasy grows live scoring (points updating ball-by-ball).
Then push updates over WS to leaderboard subscribers, keeping squads REST.

---

## ADR-6 — Expo for React Native

**Context.** Need a mobile client in week 4, on a Windows machine, without an
iOS build pipeline.

**Decision.** Expo (managed workflow). No native modules, no custom builds.

**Rejected.** (a) Bare React Native — native toolchain debugging on Windows for
zero feature gain. (b) Flutter/React-free — a second language and a second mental
model for a 1-week client. (c) A mobile web app (PWA) — no haptics, weaker
background handling, and "React Native" is on the CV list.

**Consequences.** Same JS/TS as web; `expo-haptics`, `expo-secure-store` cover the
native needs. Some native libraries unavailable — none needed.

**Revisit when.** A store submission needs a native module Expo can't provide.

---

## ADR-7 — Scoring is a pure function, tested with hand-computed fixtures

**Context.** Fantasy points are the product. A stored, incrementally-updated
total is how leaderboards silently drift.

**Decision.** `player_points(score) -> int` and `squad_points(squad, scores) ->
int`. No DB, no clock, no HTTP. Integer arithmetic only. 20 fixtures computed by
hand on paper first.

**Rejected.** (a) Compute points in SQL — untestable without a database, painful
to change. (b) Incremental updates on each score change — fast, but one missed
event corrupts the total forever. (c) Float points — 1.5× multipliers invite
rounding disputes; use integers and document the floor.

**Consequences.** Leaderboard is derived from source data; `finalize` recomputes
and is idempotent. Recompute of 10k squads is a few seconds — fine at this scale.
`total_points` column is a cache, not truth, and says so in the schema comment.

**Revisit when.** > 100k squads per contest. Then materialize with an indexed
`(contest_id, total_points desc)` and recompute asynchronously.

---

## ADR-8 — Postgres in production, SQLite in development; Alembic for migrations

**Context.** Local dev should start in one command; production needs concurrent
writes and real types.

**Decision.** SQLAlchemy models validated against SQLite (dev) and Postgres
(prod). Alembic migrations committed with the code that needs them. `jsonb` in
prod, `JSON` in SQLite.

**Rejected.** (a) Postgres everywhere — a service to install on a Windows dev box
for a solo project. (b) SQLite in production — no concurrent writers, no real
`timestamptz`. (c) No migrations, `create_all()` in prod — schema changes become
manual, undocumented, and eventually destructive.

**Consequences.** Two-dialect discipline: avoid Postgres-only syntax in models.
UUID: `gen_random_uuid()` in PG, `uuid4` default in Python for portability.

**Revisit when.** A feature needs a PG-only type (`jsonb` querying, FTS). Then use
it behind a dialect check.

---

## ADR-9 — Hand-built UI, no component library

**Context.** Web bundle budget is 250 KB. Mobile is a mechanical port of the
same six components.

**Decision.** Six components written by hand: `Button`, `Card`, `Chip`, `Meter`,
`Field`, `EmptyState`. Tokens in one file, consumed by CSS variables on web and a
plain object in RN.

**Rejected.** (a) MUI/AntD/Chakra — 100–300 KB gzipped before your first screen,
and a visual language that doesn't port to RN anyway. (b) Tailwind — great on
web, useless in RN, so the token layer would be written twice. (c) NativeBase —
solves RN only, splits the design system in two.

**Consequences.** ~2 days of component work in week 3, then every screen is fast.
Bundle lands well under budget. Cost: no free date-picker/table — admin uses plain
inputs, which is fine for a tool only you use.

**Revisit when.** A screen genuinely needs a complex widget (drag-and-drop
reordering). Then adopt exactly that one, not a whole kit.

---

## Decision log summary

| ADR | Decision | Type |
|---|---|---|
| 1 | Free-to-play only | product/legal |
| 2 | Games as plugins | architecture |
| 3 | Server-authoritative | correctness |
| 4 | Memory rooms, single process | architecture (deferred scaling) |
| 5 | WS for Ludo, REST for fantasy | architecture |
| 6 | Expo | tooling |
| 7 | Pure scoring, integer points | correctness |
| 8 | PG prod / SQLite dev | tooling |
| 9 | Hand-built UI | performance |

Two of these (1 and 3) are the ones to defend in an interview. The others are
taste; those two are load-bearing.
