# Fantasy XI — free prediction league (legal scope)

A Dream11-style fantasy cricket app with **no money, no entry fee, no cash
prizes**. Leaderboard only.

> **Status (Nov 19, 2026):** this is now the **fantasy module** of
> `../game-platform/`, built in weeks 5–6 of `../game-platform/PLAN.md`. The
> schema, rules and scoring engine below are unchanged — only the folder it
> lives in moves (`game-platform/backend/fantasy/`).

This file exists because the legal position decides the whole design, and getting
it wrong is not a "fix it later" problem.

---

## 1. Why this is free-to-play only

| Thing | Status in India (Nov 2026) |
|---|---|
| **Online lottery** | State-controlled. Only a minority of states permit lotteries at all, online sale is separately restricted, and operation needs a state licence. Not a solo-dev product. |
| **Fantasy with entry fee / cash prizes** | Covered by the **Promotion and Regulation of Online Gaming Act, 2025** (Act 32 of 2025, in force; Rules notified 22 April 2026). Platforms need a **National Online Gaming Commission licence** to collect deposits or run prize-based competitions. Unlicensed operation carries fines and imprisonment. |
| **Free-to-play fantasy (skill, no stakes)** | Permitted. Skill games including fantasy sports are recognised as permissible; the restrictions bite when money goes in or out. |
| **Lucky draw / spin-wheel for a shop** | Fine as a marketing tool with no purchase requirement — this is a different, sellable product (see §7). |

Two practical consequences even if you were licensed:

- **GST on deposits is 28%** — the unit economics of paid fantasy are brutal.
- **Payment gateways (Razorpay/Cashfree) and both app stores** treat real-money
  gaming as a restricted category. You'd be fighting three gates before your
  first user.

So: build it free-to-play, put it on your CV, and never take a rupee of entry
fee. If you ever want money in it, that's a lawyer + licence conversation, not a
code change.

**Not legal advice.** The Act is under challenge in the Supreme Court and rules
were notified recently — before any commercial launch, verify the current
position with a lawyer who does gaming work.

---

## 2. What the app does

```
Sign up (phone + password)
   ↓
Matches today        India vs Australia · starts 7:00 PM
   ↓
Pick 11 players      100 credits · max 7 from one team · 1 captain · 1 vice-captain
   ↓
Join a contest       public league or private league with a join code
   ↓
Match happens        admin enters scores (or CSV import)
   ↓
Leaderboard          points recomputed from the scoring engine
```

No wallet. No payments. No withdrawals. The fun is the leaderboard.

---

## 3. Data model (Postgres or SQLite for dev)

```sql
users(id, phone UNIQUE, name, password_hash, created_at)
matches(id, team_a, team_b, starts_at, status)          -- upcoming|live|finished
players(id, name, team, role)                            -- role: BAT|BOWL|AR|WK
match_players(match_id, player_id, credits, is_playing)  -- credits 7.5–11.0
contests(id, match_id, name, join_code, max_entries, is_private)
squads(id, user_id, contest_id, created_at, total_points)
squad_players(squad_id, player_id, is_captain, is_vice_captain)
player_scores(match_id, player_id, runs, balls, fours, sixes, wickets,
              overs_bowled, runs_conceded, catches, runouts, stumpings)
```

Why `match_players` holds `credits`: the same player costs different credits in
different matches, and that's what the squad validator checks.

## 4. The rules that must be enforced server-side

Never trust the client — these are the bugs that make a fantasy app look fake:

| Rule | Where |
|---|---|
| Exactly 11 players | `POST /squads` |
| Max 7 from one team | `POST /squads` |
| Total credits ≤ 100 | `POST /squads` |
| Exactly 1 captain, 1 vice-captain | `POST /squads` |
| All chosen players are in `match_players` for that match | `POST /squads` |
| Squad cannot be edited after `matches.starts_at` | `POST /squads` |
| One squad per user per contest | unique index |
| Private contest join requires the code | `POST /contests/{id}/join` |

## 5. Scoring engine — the part worth putting on your CV

A **pure function**: `score(squad, player_scores, match_players) -> int`. No DB,
no HTTP. That means it is unit-testable, which is exactly what a 3-year backend
dev should be showing instead of another CRUD app.

```python
# app/scoring.py
POINTS = {
    "run": 1,
    "four": 1,
    "six": 2,
    "wicket": 25,
    "catch": 8,
    "runout": 12,
    "stumping": 12,
}

def player_points(s: PlayerScore) -> int:
    pts = s.runs * POINTS["run"] + s.fours * POINTS["four"] + s.sixes * POINTS["six"]
    pts += s.wickets * POINTS["wicket"] + s.catches * POINTS["catch"]
    pts += s.runouts * POINTS["runout"] + s.stumpings * POINTS["stumping"]
    if s.runs >= 50: pts += 4          # half-century bonus
    if s.runs >= 100: pts += 8         # century bonus
    if s.wickets >= 3: pts += 4        # 3-wicket haul
    return pts

def squad_points(squad: Squad, scores: dict[int, PlayerScore]) -> int:
    total = 0
    for pick in squad.players:
        base = player_points(scores[pick.player_id])
        if pick.is_captain:
            total += base * 2
        elif pick.is_vice_captain:
            total += int(base * 1.5)
        else:
            total += base
    return total
```

Test it with hand-computed fixtures: a player with 54 runs + 2 fours + 1 six =
54 + 2 + 2 + 4 = 62; as captain = 124. If the engine has no tests, the whole app
is a guess.

## 6. API surface

```
POST   /auth/register            {phone, name, password} → {token}
POST   /auth/login               {phone, password}       → {token}

GET    /matches                  → upcoming/live matches
GET    /matches/{id}/players     → players + credits + team
GET    /matches/{id}/contests    → public contests, entry counts

POST   /contests/{id}/squads     {player_ids[], captain_id, vice_captain_id}
GET    /contests/{id}/leaderboard
GET    /me/squads
POST   /contests/{id}/join       {join_code}

POST   /admin/matches/{id}/scores     (admin token) bulk upsert
POST   /admin/matches/{id}/finalize   recompute leaderboards, status=finished
```

Admin endpoints are yours only — a fantasy app where users can post scores is a
fantasy app with fake results.

## 7. The legal sibling that actually makes money

Same tech, sellable tomorrow: **lucky-draw / spin-wheel coupon for shops**
(gyms, salons, coaching). Customer spins after a purchase, wins a discount
coupon, owner gets their phone number as a lead. No stakes, no money in, so it
sits outside the gaming regime — and it plugs straight into the Sampark AI lead
capture you already built. ₹5,000–8,000 setup for a Patna shop, and you can demo
it on your own phone.

## 8. Build order (mapped to the React track)

| Step | Work | Reuses |
|---|---|---|
| 1 | FastAPI domain + scoring engine + 20 tests, seed one match with 22 players | your existing strength |
| 2 | React: matches list → player picker → squad builder → leaderboard | `teaching/fullstack-react/` L1–L7 |
| 3 | React Native: same squad builder, thumb-friendly | L8–L10 |
| 4 | Admin score entry + finalize + deploy | P6 |

Realistic: **4–6 weeks part-time** after you finish the React basics — this is
3–4× the chat app. Don't make it your first React project; the squad builder has
selection state, credit math, validation and drag-free reordering all at once.

## 9. What makes it interview-worthy

Say these four things and you sound like an engineer, not a tutorial graduate:

1. "Squad validation is server-side with a unique index; the client is
   untrusted."
2. "Scoring is a pure function with 20 fixture tests — no DB in the test path."
3. "Recompute is idempotent: finalize can run twice and produce the same
   leaderboard."
4. "I chose free-to-play because paid fantasy needs an NOGC licence under the
   2025 Act — the product decision came from the law, not from the code."
