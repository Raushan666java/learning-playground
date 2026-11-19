# 01 — Product and scope

## 1. One sentence

A free-to-play multiplayer games platform — server-authoritative Ludo first,
fantasy cricket second — with a web client and a mobile client on one backend.

## 2. Users

| Persona | Who | What they need |
|---|---|---|
| **Player (web)** | 18–35, plays with friends on a laptop during a call | join a room by code, no install, resume after a refresh |
| **Player (mobile)** | same person on a phone, on 4G | one-tap join, survives screen lock and network flap |
| **Host / admin** | Ravi — the person running the game | create room, start match, enter/import scores, finalize |
| **Fantasy player** | cricket fan in a WhatsApp group | pick 11 under a credit cap, join a private league by code, see points |

No persona has a wallet. There is no payment surface anywhere in the product
(see §5).

## 3. Scope — v1 (the 7 weeks in PLAN.md)

**Ludo**
- 2–4 players, one room, one match
- room code join, no matchmaking
- server dice, turn timer, auto-skip on timeout
- capture, safe squares, exact-roll home, three-sixes rule
- reconnect via full state snapshot
- win detection and a result row persisted

**Fantasy cricket**
- signup/login, match list, contest list
- squad builder: 11 players, 100 credits, ≤7 per team, C/VC
- private league by code, leaderboard with per-player breakdown
- admin score entry + idempotent finalize

**Shared**
- auth (phone + password, JWT)
- leaderboard read model
- one deploy: nginx, HTTPS, `/api`, `/ws`, static web build

## 4. Non-scope — v1 explicitly

| Not built | Why |
|---|---|
| Matchmaking, friends, chat, avatars, tournaments | platform needs users before it needs features |
| Ludo variants (quick mode, power-ups) | one ruleset, correct, tested |
| Carrom | physics engine, 5× effort (see game-platform README §8) |
| Multi-sport fantasy (football, kabaddi) | schema supports it; UI does not |
| Redis / multi-process WS fan-out | in-memory rooms is correct to ~100 concurrent |
| Push notifications | after week 7 |
| Admin web UI | CLI/curl is enough until a stranger is using it |

## 5. Refusals — product decisions, not backlog items

**No entry fee, no deposits, no cash prizes, no wallet.** The Promotion and
Regulation of Online Gaming Act, 2025 (Act 32 of 2025; Rules notified 22 Apr
2026) requires a National Online Gaming Commission licence to collect deposits
or run prize-based competitions; unlicensed operation is punishable with fines
and imprisonment. Dream11 paused paid contests in Aug 2025 — over 90% of its
revenue — for exactly this reason.

Consequences baked into this design:

- no payment SDK in any dependency list
- no `wallet`, `prize`, `deposit`, `withdraw` tables or strings
- the word "contest" means a scoring group, not a stake
- nothing in the UI implies a payout

**No unlicensed-operator builds either.** A freelance gig to build paid contests
for an unlicensed operator is aiding an offence. Licensed or foreign operators
only.

## 6. Success criteria

Not downloads. These five are measurable in week 7:

| # | Criterion | Target |
|---|---|---|
| 1 | A 4-player Ludo match completes end-to-end in a browser | yes, 4 tabs |
| 2 | A phone joins the same match and finishes it | yes, 2 phones + 2 tabs |
| 3 | Phone screen locked for 60 s, opened, match resumed correctly | yes |
| 4 | Fantasy: pick 11, join by code, see final points after finalize | yes |
| 5 | Engine test suite | ≥ 40 tests, no DB or network in the test path |

If #1–#3 pass, the platform is real. #4 makes it a portfolio piece. #5 is what
makes an interviewer take it seriously.

## 7. Vocabulary (used consistently in every doc)

| Term | Meaning here |
|---|---|
| **Room** | one live match instance, addressed by a 6-char code |
| **Engine** | a pure Python game module implementing `GameEngine` |
| **View** | the per-player projection of state; the only thing a client sees |
| **Snapshot** | a full `view()` sent on connect/reconnect |
| **Seq** | monotonically increasing state version, used for dedupe and ordering |
| **Contest** | a fantasy scoring group; never a stake |
| **Finalize** | the admin action that locks a match and recomputes leaderboards |
