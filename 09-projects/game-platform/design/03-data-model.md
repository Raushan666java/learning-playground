# 03 — Data model

Mermaid source: [`diagrams/erd.mmd`](diagrams/erd.mmd).

## 1. ERD

```mermaid
erDiagram
  USERS ||--o{ SQUADS : owns
  USERS ||--o{ ROOM_MEMBERS : joins
  MATCHES ||--o{ MATCH_PLAYERS : fields
  PLAYERS ||--o{ MATCH_PLAYERS : appears
  MATCHES ||--o{ CONTESTS : hosts
  CONTESTS ||--o{ SQUADS : contains
  SQUADS ||--o{ SQUAD_PLAYERS : picks
  MATCH_PLAYERS ||--o{ SQUAD_PLAYERS : chosen
  MATCHES ||--o{ PLAYER_SCORES : records
  PLAYERS ||--o{ PLAYER_SCORES : scores
  MATCHES ||--o{ GAME_RESULTS : produces

  USERS {
    uuid id PK
    text phone UK
    text name
    text password_hash
    timestamptz created_at
  }
  MATCHES {
    uuid id PK
    text team_a
    text team_b
    timestamptz starts_at
    text status
  }
  PLAYERS {
    uuid id PK
    text name
    text team
    text role
  }
  MATCH_PLAYERS {
    uuid match_id FK
    uuid player_id FK
    numeric credits
    bool is_playing
  }
  CONTESTS {
    uuid id PK
    uuid match_id FK
    text name
    text join_code UK
    int max_entries
    uuid owner_id FK
  }
  SQUADS {
    uuid id PK
    uuid user_id FK
    uuid contest_id FK
    int total_points
    timestamptz created_at
  }
  SQUAD_PLAYERS {
    uuid squad_id FK
    uuid player_id FK
    bool is_captain
    bool is_vice_captain
  }
  PLAYER_SCORES {
    uuid match_id FK
    uuid player_id FK
    int runs
    int balls
    int fours
    int sixes
    int wickets
    int catches
    int runouts
    int stumpings
  }
  GAME_RESULTS {
    uuid id PK
    text room_code
    text game
    text winner_id
    jsonb summary
    timestamptz finished_at
  }
  ROOM_MEMBERS {
    uuid id PK
    text room_code
    uuid user_id FK
    timestamptz joined_at
    text seat
  }
```

`ROOM_MEMBERS` exists only for post-game history and "who played" — the live
room is in memory.

## 2. DDL (Postgres; SQLite-compatible subset)

```sql
create table users (
  id            uuid primary key default gen_random_uuid(),
  phone         text not null unique check (phone ~ '^[6-9][0-9]{9}$'),
  name          text not null check (length(name) between 2 and 60),
  password_hash text not null,
  created_at    timestamptz not null default now()
);

create table matches (
  id        uuid primary key default gen_random_uuid(),
  team_a    text not null,
  team_b    text not null,
  starts_at timestamptz not null,
  status    text not null default 'upcoming'
            check (status in ('upcoming','live','finished'))
);

create table players (
  id   uuid primary key default gen_random_uuid(),
  name text not null,
  team text not null,
  role text not null check (role in ('BAT','BOWL','AR','WK'))
);

create table match_players (
  match_id  uuid not null references matches(id) on delete cascade,
  player_id uuid not null references players(id),
  credits   numeric(4,1) not null check (credits between 7.5 and 11.0),
  is_playing boolean not null default true,
  primary key (match_id, player_id)
);

create table contests (
  id          uuid primary key default gen_random_uuid(),
  match_id    uuid not null references matches(id) on delete cascade,
  name        text not null,
  join_code   text not null unique check (length(join_code) = 6),
  max_entries int  not null default 100 check (max_entries > 0),
  owner_id    uuid references users(id)
);

create table squads (
  id           uuid primary key default gen_random_uuid(),
  user_id      uuid not null references users(id) on delete cascade,
  contest_id   uuid not null references contests(id) on delete cascade,
  total_points int  not null default 0,
  created_at   timestamptz not null default now(),
  unique (user_id, contest_id)          -- one squad per user per contest
);

create table squad_players (
  squad_id       uuid not null references squads(id) on delete cascade,
  player_id      uuid not null references players(id),
  is_captain     boolean not null default false,
  is_vice_captain boolean not null default false,
  primary key (squad_id, player_id)
);

create unique index one_captain_per_squad
  on squad_players (squad_id) where is_captain;
create unique index one_vice_captain_per_squad
  on squad_players (squad_id) where is_vice_captain;

create table player_scores (
  match_id  uuid not null references matches(id) on delete cascade,
  player_id uuid not null references players(id),
  runs int not null default 0 check (runs >= 0),
  balls int not null default 0 check (balls >= 0),
  fours int not null default 0 check (fours >= 0),
  sixes int not null default 0 check (sixes >= 0),
  wickets int not null default 0 check (wickets between 0 and 10),
  catches int not null default 0 check (catches >= 0),
  runouts int not null default 0 check (runouts >= 0),
  stumpings int not null default 0 check (stumpings >= 0),
  primary key (match_id, player_id)
);

create table game_results (
  id          uuid primary key default gen_random_uuid(),
  room_code   text not null,
  game        text not null,
  winner_id   uuid references users(id),
  summary     jsonb not null default '{}'::jsonb,
  finished_at timestamptz not null default now()
);

create table room_members (
  id        uuid primary key default gen_random_uuid(),
  room_code text not null,
  user_id   uuid not null references users(id),
  seat      text not null,
  joined_at timestamptz not null default now()
);
```

## 3. Indexes and why

| Index | Query it serves |
|---|---|
| `users(phone)` unique | login lookup, duplicate signup |
| `squads(user_id, contest_id)` unique | "one squad per contest" AND the my-teams list |
| `squads(contest_id, total_points desc)` | leaderboard read (add in week 6 when the list grows) |
| `match_players(match_id)` | squad builder player list |
| `contests(match_id)` | contest list per match |
| `contests(join_code)` unique | join by code — O(1) instead of a scan |
| partial unique on `is_captain` / `is_vice_captain` | exactly one C and one VC, enforced by the database, not by hope |

## 4. Constraints that prevent the classic bugs

| Bug | Prevented by |
|---|---|
| Two squads for one user in one contest | `unique (user_id, contest_id)` |
| Two captains | partial unique index |
| Duplicate player in a squad | composite PK `(squad_id, player_id)` |
| A pick from another match | validated in code (FK can't express it) + credits come from `match_players` |
| Points drifting from scores | `squads.total_points` is a **cache**; `finalize` recomputes from `player_scores` and is idempotent |
| Score entry for a nonexistent player | composite PK on `player_scores` |

## 5. Time and money conventions

- **All timestamps are UTC** (`timestamptz`), rendered in IST at the client. The
  server never trusts a client clock.
- **No money columns exist.** No `amount`, `balance`, `wallet`, `prize`. A
  reviewer can verify the legal scope with a grep (see 07 §6).
- `squads.total_points` is `int`; scoring uses integer arithmetic only — no
  floats in points, ever.

## 6. Migration policy

- Dev: SQLite file, `create_all()` for speed.
- Prod: Postgres + Alembic. One migration per schema change, committed with the
  code that needs it.
- No destructive migration without a backup taken in the same runbook step.
