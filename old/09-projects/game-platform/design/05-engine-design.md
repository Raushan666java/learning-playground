# 05 — Engine design (Ludo)

Mermaid source: [`diagrams/ludo-turn-sequence.mmd`](diagrams/ludo-turn-sequence.mmd).

## 1. The contract

```python
# platform/engine.py
class MoveError(Exception):
    def __init__(self, code: str, message: str = ""): ...

class GameEngine(Protocol):
    name: str
    min_players: int
    max_players: int

    def initial_state(self, players: list[str], seed: int) -> dict: ...
    def apply(self, state: dict, player_id: str, move: dict) -> dict: ...
    def is_over(self, state: dict) -> str | None: ...
    def view(self, state: dict, player_id: str | None) -> dict: ...
```

| Method | Contract |
|---|---|
| `initial_state` | deterministic given `(players, seed)`; no I/O |
| `apply` | pure: returns a NEW state; raises `MoveError` on any illegal move; never mutates input |
| `is_over` | returns winner id or `None`; no side effects |
| `view` | returns only what that player may see; `None` = spectator |

Purity is the requirement that makes everything else possible: tests without a
database, replays from a seed, and rules that can be reasoned about.

## 2. Ludo board model

```
positions[player][token] =
  -1          in the yard
  0..51       on the shared 52-square track (player-relative, 0 = own start)
  52..56      home column (5 cells, only this player can occupy)
  57          finished
```

| Constant | Value | Meaning |
|---|---|---|
| `TRACK = 52` | — | shared track length |
| `START_OFFSET` | `{a: 0, b: 13, c: 26, d: 39}` | where each player enters |
| `SAFE` | `{0, 8, 13, 21, 26, 34, 39, 47}` | absolute track squares where capture is impossible |
| `HOME_ENTRY` | `51` | last track square before the home column |
| `TOKENS = 4` | — | tokens per player |

Player-relative positions keep the engine symmetric: no special-casing player
`b`'s arithmetic anywhere. Convert to an absolute square only for capture checks:

```python
def absolute(player: str, pos: int) -> int:
    return (START_OFFSET[player] + pos) % TRACK
```

## 3. State

```python
{
  "players": ["a", "b", "c", "d"],
  "positions": {"a": [-1, -1, -1, -1], ...},
  "turn": "a",
  "phase": "awaiting_roll" | "awaiting_move",
  "dice": None,
  "sixes_in_row": 0,
  "status": "playing" | "finished",
  "winner": None,
  "seq": 0,
  "seed": 1234,
  "rolls": 0,
}
```

`phase` is explicit because `apply` is called with `roll` and with `move`. Without
it, "move when you haven't rolled" needs the presence/absence of `dice` to infer
state — fragile.

## 4. Rules, in validation order

`apply` checks these in order and returns the first failure:

| # | Rule | Error code |
|---|---|---|
| 1 | game is `playing` | `GAME_OVER` |
| 2 | actor is `state.turn` | `NOT_YOUR_TURN` |
| 3 | phase matches the move type | `WRONG_PHASE` |
| 4 | token index 0–3 | `ILLEGAL_MOVE` |
| 5 | token is movable given the dice | `TOKEN_NOT_MOVABLE` |
| 6 | destination ≤ 57 | `ILLEGAL_MOVE` |
| 7 | destination is not one's own occupied home cell | `ILLEGAL_MOVE` |

Then the post-move sequence, in this order:

| Step | Effect |
|---|---|
| a | move the token |
| b | if destination is on the track and holds an opponent token on a non-safe square, send that token to `-1`; emit `capture` event |
| c | if `dice == 6`: `sixes_in_row += 1`, else reset to 0 |
| d | if `sixes_in_row == 3`: forfeit turn (reset dice, next player), reset counter |
| e | else if `dice == 6`: same player keeps the turn |
| f | else: next player, `phase = awaiting_roll` |
| g | `seq += 1` |
| h | if all four tokens are `57`: `status = finished`, `winner = player` |

Order matters: capture before the turn exchange (b before e/f), or the extra turn
from a 6 can be awarded to the wrong player.

## 5. Turn flow

```mermaid
stateDiagram-v2
  [*] --> AwaitingRoll
  AwaitingRoll --> AwaitingMove: roll (server RNG) / dice set
  AwaitingRoll --> NextPlayer: roll = 6 and no movable token
  AwaitingMove --> AwaitingRoll: move / dice = 6
  AwaitingMove --> NextPlayer: move / dice != 6
  AwaitingMove --> NextPlayer: three sixes
  NextPlayer --> AwaitingRoll: advance turn
  AwaitingMove --> Finished: all four tokens home
  Finished --> [*]
```

The `AwaitingMove` transition on a 6 returns to `AwaitingRoll` **for the same
player** — that's the extra turn, expressed as a state transition rather than a
flag.

## 6. Determinism and replay

- `initial_state(players, seed)` stores the seed.
- `roll()` draws from a per-room RNG seeded once: `random.Random(seed)` advanced
  by `rolls`. Same seed + same move sequence = same game, forever.
- That gives you a replay test for free: record `(player, move)` pairs, re-apply,
  assert the final state matches.

In production the seed is `secrets.randbits(64)`; the determinism is for tests and
disputes, not for the live dice.

## 7. Test matrix

| Rule | Test | Given → Then |
|---|---|---|
| turn order | `test_rejects_move_out_of_turn` | b rolls on a's turn → `MoveError(NOT_YOUR_TURN)` |
| yard exit | `test_six_required_to_leave_yard` | roll 3, token in yard → `TOKEN_NOT_MOVABLE` |
| yard exit | `test_six_opens_yard` | roll 6, token in yard → position 0 |
| extra turn | `test_six_grants_extra_turn` | a rolls 6, moves → `turn == "a"` |
| three sixes | `test_three_sixes_forfeits_turn` | 6,6,6 → turn advances, `sixes_in_row == 0` |
| capture | `test_capture_sends_token_to_yard` | a lands on b's token → b token `-1`, event `capture` |
| safe square | `test_safe_square_cannot_be_captured` | a lands on star square with b → both stand |
| own token | `test_cannot_capture_own_token` | a lands on a's own token → allowed, no capture |
| home column | `test_home_column_requires_exact_roll` | needs 3, rolls 5 → `ILLEGAL_MOVE` |
| finishing | `test_token_finishes_on_exact_roll` | needs 3, rolls 3 → `57` |
| win | `test_all_four_home_declares_winner` | 4th token to `57` → `winner == player` |
| phase | `test_move_without_roll_is_rejected` | move in `awaiting_roll` → `WRONG_PHASE` |
| purity | `test_apply_does_not_mutate_input` | deep-compare input before/after |
| determinism | `test_same_seed_same_game` | same seed + moves → identical states |
| boundary | `test_engine_has_no_io_imports` | source of `games/*.py` contains no `fastapi`, `websocket`, `sqlalchemy` |
| fuzz | `test_random_legal_moves_never_crash` | 10k random legal moves → invariants hold |

Fuzz invariants worth asserting: every position in `[-1, 57]`; no two tokens of
different players on the same non-safe absolute square; `seq` strictly
increasing; a finished game never accepts moves.

## 8. Room integration (what the engine does not know)

| Concern | Owner |
|---|---|
| dice RNG source | room (seeds the engine's RNG) |
| turn timer / auto-skip | room (`asyncio` task per room) |
| disconnect grace | room (30 s, then skip) |
| broadcast | ws router (per-player `view`) |
| persistence of result | room → `game_results` |
| spectators | `view(state, None)` |

The engine never learns that WebSockets exist. That's the boundary that makes the
next game cheap.

## 9. Tambola sketch (week 5+, for contrast)

Same contract, different shape: `apply` handles host actions (`draw`, `claim`)
rather than player turns. Ticket generation is a pure function with its own
tests (3×9, 15 numbers, column ranges). It proves the interface generalises; it
is not part of v1.
