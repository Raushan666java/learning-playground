# Dream11 parity checklist — free-to-play build

"Just like Dream11" — yes, with one subtraction. This is the screen-by-screen
parity list, so you can see the app you're building is the real product shape,
not a toy.

**The subtraction:** no wallet, no entry fee, no cash prize. Not a preference —
paid contests were discontinued across the Indian market in August 2025 after
the Promotion and Regulation of Online Gaming Act, 2025. **Dream11 itself paused
paid contests, and they were over 90% of its revenue.** Real11-type apps cannot
legally run paid contests without a National Online Gaming Commission licence.

So in Nov 2026, "an app just like Dream11" *is* the free version. You're not
building a downgrade; you're building the only version that exists.

---

## Screen parity

| Dream11 screen | Your version | Difference |
|---|---|---|
| Match list (today/tomorrow/live) | same | none |
| Match detail: teams, playing XI, pitch/weather | same (manual admin entry) | no paid cricket API in week 5 |
| Contest list: Mega / Small / Head-to-head / Private | same, with `join_code` | no entry fee column; shows `entries joined` |
| Prize pool | **removed** | replaced by rank + "correct predictions" count |
| Create team: 11 players, 100 credits, role filters, max 7 per team | same | none |
| Captain ×2 / Vice-captain ×1.5 | same | none |
| My Teams (multiple squads per match) | same | none |
| Leaderboard: live points, rank, points breakdown per player | same | none |
| Points breakdown modal (runs/fours/sixes/wickets/bonus) | same | none |
| Wallet: deposit, withdraw, KYC/PAN | **removed entirely** | no payments code at all |
| Refer & earn cash | referral link → invite a friend to your private league | no cash |
| Notifications: match starting, team locked, rank change | same | push via Expo later |
| Profile: stats, contests played, win % | same | "wins" = league wins |

Everything a user *touches* is identical. What's missing is the money, and the
money is the only part that's criminal without a licence.

## The data the app needs (week 5 seed)

One match, seeded by hand — no external API:

```
match:  India vs Australia, starts 2026-12-20 19:00 IST
players: 22 (11 each) with name, team, role, credits 7.5–11.0
```

You can type this from any public squad list. A paid cricket data API is a
week-8 problem, not a week-5 problem.

## Rules that make it feel real (server-side, tested)

1. Exactly 11 players, ≤100 credits, ≤7 from one team
2. Exactly 1 captain, 1 vice-captain
3. Squad locked at `starts_at` — no edits after
4. One squad per user per contest (unique index)
5. Private contest joins only with the 6-char code
6. Leaderboard recomputed from `player_scores` — never stored as truth
7. Finalize is idempotent: running it twice gives the same result

## Where the money actually is (legal)

| Path | Reality |
|---|---|
| **Run a free app with ads/sponsorship** | Needs 50k+ users. Months of marketing, not a dev task. |
| **Build this app for a licensed operator / foreign operator** | The real freelance market: a fantasy platform build is a ₹50k–2L project. Sell the *build*, don't operate it. |
| **Operate paid contests yourself** | NOGC licence, KYC, AML, segregated funds, 28% GST on deposits. A company, not a solo dev. |
| **Build for an unlicensed operator** | You'd be aiding an offence under the same Act. Refuse these gigs. |

Your pitch, if you ever pitch this: *"I build the full fantasy stack — squad
builder, scoring engine, leaderboards, admin — for operators who already hold a
licence."* That sentence is legal, sellable, and true the day week 6 ends.

## Definition of done (week 6)

- [ ] signup/login, match list, contest list with entry counts
- [ ] squad builder with credit meter and role filters
- [ ] C/VC selection with multiplier shown live
- [ ] leaderboard with per-player point breakdown
- [ ] private league via 6-char code
- [ ] admin: paste scores → finalize → leaderboard updates
- [ ] 20+ scoring tests green
- [ ] no wallet, no payment SDK, no "prize" string anywhere in the codebase
