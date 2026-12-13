# 02 — Architecture

Mermaid sources: [`diagrams/architecture.mmd`](diagrams/architecture.mmd),
[`diagrams/deployment.mmd`](diagrams/deployment.mmd),
[`diagrams/ludo-turn-sequence.mmd`](diagrams/ludo-turn-sequence.mmd).

## 1. Level 1 — System context

```mermaid
graph LR
  P[Player] -->|plays, resumes| S[Game Platform]
  H[Host / Admin] -->|creates room, enters scores| S
  F[Fantasy player] -->|picks squad, joins league| S
  S -->|reads squads, writes results| DB[(Database)]
  O[Operator -- you] -->|deploys, monitors| S
```

Three humans, one system, one database. No third-party runtime dependency in v1
(no cricket API, no payment provider, no SMS gateway).

## 2. Level 2 — Containers

| Container | Tech | State | Talks to |
|---|---|---|---|
| **Web SPA** | React 18 + Vite | none (local cache only) | REST `/api`, WSS `/ws` |
| **Mobile app** | React Native via Expo | none | REST `/api`, WSS `/ws` |
| **API process** | FastAPI + uvicorn | none | Postgres/SQLite |
| **WS gateway** | same FastAPI process, separate router | in-memory room registry | engines, DB (results only) |
| **Engines** | pure Python modules | none (state passed in) | nothing |
| **Database** | Postgres (prod) / SQLite (dev) | durable | — |
| **Edge** | nginx + certbot | — | proxies `/api`, `/ws`, serves SPA |

Single process in v1. REST and WS live in the same app so a move can be applied
and broadcast without a network hop, and so one deploy ships both.

## 3. Level 3 — Components

```mermaid
graph TD
  subgraph api[FastAPI app]
    A[auth: register, login, JWT deps]
    R[rooms: create, join, lifecycle]
    W[ws: connect, message router, broadcast]
    L[leaderboard: read model]
    AD[admin: scores, finalize, room control]
    subgraph plat[platform]
      E[engine protocol] 
      ST[store: sessions, results]
    end
    subgraph games[games]
      LU[ludo]
      TA[tambola - later]
    end
    subgraph fan[fantasy]
      SQ[squad validation]
      SC[scoring - pure]
      RT[routes]
    end
  end
  W --> R
  R --> E
  E --> LU
  E --> TA
  RT --> SQ
  RT --> SC
  A --> ST
  L --> ST
  AD --> SC
  W -->|view per player| W
```

Component rules that keep this buildable by one person:

1. **`games/*` imports nothing from `app/*`.** No DB, no FastAPI, no WebSocket.
   Enforced with a test that greps imports.
2. **`ws` owns transport, `rooms` owns lifecycle, `engine` owns rules.** A bug
   should have exactly one address.
3. **`fantasy/scoring.py` is pure.** Same rule as engines.

## 4. Runtime flow — one move

```mermaid
sequenceDiagram
  participant C as Client A
  participant W as WS gateway
  participant R as Room
  participant E as Ludo engine
  participant D as DB
  C->>W: {"type":"roll","seq":41}
  W->>W: auth token, resolve room+player
  W->>R: apply intent
  R->>E: apply(state, player, move)
  E-->>R: new state | error
  alt legal
    R->>R: seq += 1, arm turn timer
    R-->>W: state
    W-->>C: {"type":"state","seq":42,"view":{...}}
    W-->>C: broadcast to other players (per-player view)
  else illegal
    E-->>R: MoveError(code)
    R-->>C: {"type":"error","code":"NOT_YOUR_TURN"}
  end
  opt game finished
    R->>D: insert game_result
  end
```

Four properties this flow guarantees:

- the client never computes a legal move or a dice value
- an illegal move changes nothing (no partial state)
- every accepted move increments `seq` exactly once
- a finished game leaves a durable row

## 5. Why the box lines are where they are

| Boundary | Reason |
|---|---|
| Engine separated from room | rules become testable without sockets; the platform can host any game |
| Rooms in memory, results in DB | a live match is ephemeral; a result is history. Persisting every move would add a DB write per click for zero product value |
| REST for fantasy, WS for Ludo | fantasy advances on events (score entry), Ludo on seconds. Using WS for fantasy would add reconnect logic to a page that doesn't need it |
| One process, two routers | avoids inter-process broadcast until there's a reason (see ADR-4) |
| Expo, not bare RN | same runtime, 10% of the setup (ADR-6) |

## 6. Code layout ↔ components

```
backend/
├── app/main.py            app factory, CORS, router mounting, /health
├── app/auth.py            register, login, JWT encode/decode, deps
├── app/rooms.py           RoomRegistry: create, join, start, expire
├── app/ws.py              /ws/rooms/{code}: connect, dispatch, broadcast
├── app/admin.py           score entry, finalize, room control
├── platform/engine.py     GameEngine protocol + MoveError + base types
├── platform/store.py      session, users, results (SQLAlchemy)
├── games/ludo.py          rules, no I/O
├── fantasy/{models,squads,scoring,routes}.py
└── tests/{test_ludo,test_scoring,test_auth,test_rooms}.py
```

## 7. What would change at scale (documented, not built)

| Trigger | Change |
|---|---|
| >100 concurrent rooms | Redis pub/sub for broadcast, sticky sessions per room, room state serialized to Redis |
| >1 API instance | JWT stays stateless (already true); sessions move to Redis; WS needs a shared broker |
| >10k fantasy users | leaderboard becomes a materialized table recomputed on finalize; add indexes on `(contest_id, total_points DESC)` |
| Realtime scoring feed | replace admin entry with a provider adapter behind the same `player_scores` interface |

None of this is in v1 (ADR-4).
