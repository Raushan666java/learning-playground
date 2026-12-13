# Game platform — Ludo, Tambola, Fantasy (free-to-play)

One platform, several games, **no money in or out**. This is the architecture
for "an app with multiple games" done in a way that doesn't collapse at game
number three.

Read the legal section first — it removes half the features you were imagining
(wallets, entry fees, cash prizes) and therefore half the work.

---

## 1. Legal scope (same law as `fantasy-league/`)

| Product | Status, Nov 2026 |
|---|---|
| Ludo / carrom / board games, **free**, no stakes | Fine. Skill games are permitted. |
| Same games with **entry fee / cash prize** | Illegal without a **National Online Gaming Commission licence** under the **Promotion and Regulation of Online Gaming Act, 2025** (Act 32 of 2025; Rules notified 22 Apr 2026). Unlicensed = fines + imprisonment. |
| Online lottery / housie **with money** | State-licensed territory; effectively closed to you. |
| Housie/Tambola **free**, for an event, no stakes | Fine, and sellable (see §7). |

So: no wallet, no deposits, no payouts. Leaderboards, rooms, friends, codes.
Not legal advice; verify with a gaming lawyer before charging anyone.

---

## 2. Why "multiple games" is a platform problem, not a game problem

The mistake is building Ludo, then copy-pasting for Carrom, then copy-pasting for
Tambola — three codebases, three login systems, three bug sets.

The right shape: **the platform knows nothing about any game.** It knows
players, rooms, turns, timers and messages. Each game is a plugin that answers
four questions.

```
                    ┌──────────── platform ────────────┐
 React web ─┐       │  auth · lobby · rooms · turns     │
            ├──WS──▶│  reconnect · timers · leaderboard │
 RN mobile ─┘       └───────────────┬──────────────────┘
                                    │ GameEngine interface
                    ┌───────────────┼───────────────┐
                 ludo.py        tambola.py        fantasy/ (async)
```

## 3. The four-method contract

Every game implements the same four methods. This one interface is the whole
architecture — and it's the thing to explain in an interview.

```python
# platform/engine.py
from typing import Protocol, Any

class GameEngine(Protocol):
    name: str
    min_players: int
    max_players: int

    def initial_state(self, players: list[str], seed: int) -> dict: ...
    def apply(self, state: dict, player_id: str, move: dict) -> dict: ...
    def is_over(self, state: dict) -> str | None: ...          # winner id or None
    def view(self, state: dict, player_id: str) -> dict: ...   # what THIS player may see
```

Why each one exists:

| Method | Guarantees |
|---|---|
| `initial_state(players, seed)` | Deterministic setup — same seed + same players = same game. Makes replay and tests possible. |
| `apply(state, player_id, move)` | **Server-authoritative.** Validates turn, legality and bounds; raises on an illegal move. The client only sends intent. |
| `is_over(state)` | One place decides a winner — not scattered across handlers. |
| `view(state, player_id)` | Hidden information: in a card game you must not broadcast everyone's hand. Even in Ludo, `view` stops you leaking future dice. |

Everything else (rooms, reconnect, timers) lives in the platform.

## 4. The pieces that make it feel real

These are what separate "toy" from "app", and they're all platform-level:

| Feature | Implementation |
|---|---|
| **Server dice/RNG** | `secrets.randbelow(6) + 1` on the server. Client clicks "roll"; server decides. A client-side dice is a cheatable dice. |
| **Turn timer** | Server sets `turn_deadline`; a background task auto-plays or skips on expiry. |
| **Reconnect** | On WebSocket connect, send a full `view()` snapshot. The client never holds truth — it renders state. Phone locks, user comes back, game continues. |
| **Disconnect grace** | 30s before auto-skip; drop the room when empty. |
| **Room codes** | 6-char code for private rooms. Simpler than matchmaking and more useful for friends/family. |
| **Idempotent moves** | Every move carries a `seq` number; a duplicate (bad network retry) is ignored, not applied twice. |
| **Spectator view** | `view(state, spectator_id)` with `player_id=None`. Nearly free once `view` exists. |

## 5. Game 1 — Ludo (do this first)

Turn-based, deterministic, no physics. That's why it's first: the hard part is
the platform, not the game.

**State:**

```python
{
  "players": ["a", "b", "c", "d"],
  "positions": {"a": [-1, -1, -1, -1], ...},   # -1 = in yard, 0..51 = track, 52..57 = home column
  "turn": "a",
  "dice": None,
  "consecutive_sixes": 0,
  "status": "playing" | "finished",
  "winner": None,
  "seq": 0,
}
```

**Rules to implement (and test):**

1. Roll a 6 to leave the yard.
2. Moving onto an opponent's token on a non-safe square sends it back to the yard.
3. Safe squares (the 8 starred positions) cannot be captured.
4. Rolling a 6 grants another turn; three 6s in a row forfeits the turn.
5. Reaching home requires the exact roll.
6. First player to bring all four tokens home wins.

**Writing it, in this order — no sockets until all tests pass:**

```python
# tests/test_ludo.py
def test_six_required_to_leave_yard(): ...
def test_capture_sends_token_home(): ...
def test_no_capture_on_safe_square(): ...
def test_three_sixes_forfeits_turn(): ...
def test_exact_roll_required_to_finish(): ...
def test_winner_when_all_four_home(): ...
```

A Ludo engine with ~20 tests and no WebSocket code is a genuinely impressive
artefact — it proves you separate rules from transport.

**Then** wrap it: `WS /ws/rooms/{code}` → join, roll, move, reconnect.

## 6. Game 2 — Tambola / Housie (cheap, social, sellable)

Easier than Ludo and more fun at a family event.

**Ticket generation** is the interview-worthy bit — a valid 3×9 ticket has:
- exactly 15 numbers, 5 per row
- column ranges: col 1 = 1–9, cols 2–8 = tens, col 9 = 80–90
- no duplicates, each column sorted ascending

```python
def generate_ticket(rng) -> list[list[int | None]]:
    # 1. choose how many numbers each column contributes (total 15, each col 1..3)
    # 2. choose which 5 cells per row are filled
    # 3. sample numbers within each column's range
    # 4. sort each column
```

**Claims are server-validated:** "early five", "line 1/2/3", "full house" must
be checked against the drawn set — the client is not trusted.

**Host controls:** draw next number, pause, end. Host is just another role in the
room, not a separate app.

## 7. The version of this that makes money

**Online Housie for an event.** Kitty party, coaching annual day, Diwali office
event, club fundraiser.

- No stakes → outside the gaming regime
- ₹5,000–15,000 per event, paid by the organiser, not the players
- Ticket links via WhatsApp; players join on a phone browser, no install
- Prize money (if any) comes from the organiser, not from you — and keep that
  explicit in writing: you're the software vendor, not the game operator

That's a real Patna-market product with your skills, and it reuses the Tambola
engine. Ludo is the portfolio piece; Housie-for-events is the invoice.

## 8. Carrom — the honest verdict

Carrom is **physics**, not rules. That means:

- an authoritative 2D physics simulation (planck.js / box2d) at a fixed 60 Hz
- server-side simulation + client prediction and reconciliation
- mobile performance, touch aiming, and physics desync bugs
- ~2–3 weeks for a *single-player vs bot* version before multiplayer exists

It is 5× Ludo's effort and 20× its bug surface. Do it last, or never. If you
want the feel of it cheaply: a local, offline, single-player carrom prototype
(canvas + planck.js), no server, no rooms. Not part of this platform.

**Order of games: Tambola (easiest, sellable) → Ludo (engine + rooms) → Fantasy
(async, already specced) → Carrom (probably never).**

## 9. Phases

| Phase | Work | Output |
|---|---|---|
| 1 | `GameEngine` protocol + Ludo engine + 20 tests | pure Python, `pytest` green |
| 2 | Rooms + WebSocket gateway + reconnect + timers | 4 phones in one room, no sockets leaking into game code |
| 3 | React board + lobby (uses `teaching/fullstack-react/`) | playable in a browser |
| 4 | React Native client (same components, `View`/`Pressable`) | playable on 4 phones |
| 5 | Tambola engine + host controls + ticket generator | sellable event product |
| 6 | Deploy (nginx + `/ws` proxy + wss) | live, HTTPS, 4G |

**Realistic: 6–8 weeks part-time for phases 1–4.** Phase 5 is one more week.

## 10. Four things to say in an interview

1. "Games are plugins behind a four-method interface — the platform has no
   game-specific code, so adding Tambola didn't touch the room logic."
2. "The server is authoritative: dice and move validity are server-side, clients
   send intent only."
3. "The engine is deterministic given a seed, so every game is replayable and
   testable without a socket."
4. "Reconnect sends a full state snapshot; the client holds no truth, so a locked
   phone doesn't lose the match."

## 11. Scaling truth

In-memory rooms per process is fine to ~100 concurrent games on one small VPS.
Beyond that you need Redis pub/sub for cross-process broadcast, sticky sessions
for WebSockets, and a real state store. **Do not build that yet.** Premature
multi-process WebSocket infrastructure is the classic way this project dies
before game one is playable.
