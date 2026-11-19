# PLAN — Fantasy XI + Game Platform (decided Nov 19, 2026)

Decision locked: these two, nothing else. This file is the single source of
truth for both. `README.md` (platform architecture) and
`../fantasy-league/README.md` (fantasy rules/schema) are the specs; this is the
schedule and the definition of done.

---

## 1. One platform, two modes

Both products share auth, users, leaderboard, admin, deploy and the client
shells. They differ in one axis: **how state advances**.

| | Ludo (and future board games) | Fantasy XI |
|---|---|---|
| Mode | realtime, turn-based | async, event-based |
| Transport | WebSocket | REST |
| State owner | room in memory | Postgres/SQLite rows |
| Clock | server turn timer | match `starts_at` + finalize |
| Hard part | reconnect, move validity | squad rules, scoring, leaderboard recompute |

```
                  ┌──────────── shared ────────────┐
 React web ─┐     │ auth · users · leaderboard     │
            ├────▶│ admin · deploy · UI shell      │
 RN mobile ─┘     └───────┬───────────────┬────────┘
                     realtime│        async│
                      games/*.py      fantasy/*.py
```

Consequence: **build the shared layer once.** Auth written for Ludo also serves
Fantasy. The React shell (login, lobby, leaderboard components) is reused, not
rewritten.

## 2. Folder target

Created incrementally — do not scaffold it all on day one.

```
09-projects/game-platform/
├── backend/
│   ├── app/            main.py, auth.py, deps.py
│   ├── platform/       engine.py (GameEngine protocol), store.py, rooms.py
│   ├── games/          ludo.py, (fantasy.py later)
│   ├── fantasy/        models.py, scoring.py, routes.py   ← week 5
│   └── tests/          test_ludo.py, test_scoring.py, test_auth.py
├── web/                Vite + React
├── mobile/             Expo + React Native
└── docs/               this file, API.md
```

## 3. Seven weeks

| Week | Dates | Deliverable | Done when |
|---|---|---|---|
| **1** | Nov 19–25 | Ludo engine, pure Python | 20 tests green, no sockets in `games/` |
| **2** | Nov 26–Dec 2 | Rooms + WebSocket gateway + reconnect | 4 browser tabs play one match to a winner |
| **3** | Dec 3–9 | React board + lobby + auth | playable on web, login persists |
| **4** | Dec 10–16 | React Native client | same match, 2 phones + 1 browser |
| **5** | Dec 17–23 | Fantasy backend (schema + scoring + tests) | 20 scoring tests green, seeded match |
| **6** | Dec 24–30 | Fantasy UI (squad builder + leaderboard) | pick 11, join by code, see points |
| **7** | Dec 31–Jan 6 | Deploy both (nginx, wss, APK) | live HTTPS URL + installable APK |

Slip rule: if a week isn't done by its Sunday, **the next week repeats it**. No
stacking unfinished weeks — that's how the last four tracks died.

## 4. Week 1 — Ludo engine (start here, today)

Pure Python. No FastAPI, no sockets, no React. Backend work you can already do.

```
backend/games/ludo.py
backend/tests/test_ludo.py
```

**Contract (write the bodies yourself):**

```python
from dataclasses import dataclass, field

@dataclass
class LudoState:
    players: list[str]
    positions: dict[str, list[int]]      # -1 yard, 0..51 track, 52..57 home column
    turn: str
    dice: int | None
    sixes_in_row: int
    status: str                          # "playing" | "finished"
    winner: str | None
    seq: int

def initial_state(players: list[str], seed: int) -> LudoState: ...
def roll(state: LudoState, player_id: str, rng) -> LudoState: ...
def apply(state: LudoState, player_id: str, move: dict) -> LudoState: ...
def is_over(state: LudoState) -> str | None: ...
```

**Rules, in this order — one test per rule, written before the code:**

| # | Rule |
|---|---|
| 1 | Reject any action from a player who is not `state.turn` |
| 2 | Roll a 6 to move a token out of the yard |
| 3 | A 6 grants another turn; three 6s in a row forfeits the turn |
| 4 | Landing on an opponent's token sends it to the yard |
| 5 | The 8 safe squares cannot be captured |
| 6 | Home column requires the exact roll |
| 7 | First player with all four tokens home wins |

**Test names to start with (paste these, then fill them):**

```python
def test_rejects_move_out_of_turn(): ...
def test_six_required_to_leave_yard(): ...
def test_capture_sends_token_to_yard(): ...
def test_safe_square_cannot_be_captured(): ...
def test_three_sixes_forfeits_turn(): ...
def test_exact_roll_required_to_finish(): ...
def test_all_four_home_declares_winner(): ...
def test_same_seed_same_game(): ...          # determinism
```

Nightly split if you want it: Mon–Tue state + roll + turn order · Wed capture +
safe squares · Thu sixes rule · Fri home column + win · Sat the remaining tests ·
Sun 20/20 green.

**Definition of done for week 1:** `pytest -q` prints `20 passed`, nothing in
`games/ludo.py` imports FastAPI or WebSocket, and no function mutates the input
state.

## 5. Non-negotiables

1. **Server-authoritative.** No client-decided dice, no client-validated moves.
2. **Engine has no I/O.** `games/*.py` never touches DB, HTTP or files. That's
   why it's testable.
3. **Tests before transports.** A game engine without tests is a rumour.
4. **Your code.** No AI-generated component or engine files. Concepts,
   reviews, debugging — yes.
5. **Commit every session**, so a bad evening is one `git checkout` away.

## 6. Out of scope (park it, permanently for now)

- Wallet, entry fees, cash prizes, withdrawals → needs an NOGC licence under the
  Promotion and Regulation of Online Gaming Act, 2025. Not a code problem.
- Carrom → physics engine, client prediction, 5× Ludo's effort. Not before game
  two is finished.
- Matchmaking, friends graph, chat, avatars, tournaments.
- Redis / multi-process WebSocket scaling. In-memory rooms is correct until 100
  concurrent games.
- Tambola stays on the shelf — it's the only line here that invoices (₹5–15k per
  event), but you didn't pick it. Revisit only if you want revenue before
  week 7.

## 7. What "finished" means for the CV

You can say, with links:

> "A free-to-play multiplayer platform: server-authoritative Ludo with a
> four-method game-engine interface, WebSocket rooms with snapshot reconnect,
> plus an async fantasy-cricket module sharing the same auth and leaderboard.
> Engine logic is deterministic and covered by 40 tests; deployed at <url> with
> a React Native client."

That sentence is worth more than four half-built apps, and it's four weeks of
work from where you are.
