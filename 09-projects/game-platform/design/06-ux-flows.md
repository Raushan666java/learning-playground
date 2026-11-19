# 06 — UX flows and screens

Two clients, one visual language. Mobile is not a redesign: same components, same
colours, same words, `View` instead of `div`.

## 1. Design tokens (single source)

| Token | Value | Use |
|---|---|---|
| `--ink` | `#12131a` | primary text, board outlines |
| `--ink-soft` | `#4a4b57` | secondary text |
| `--surface` | `#ffffff` | cards, sheets |
| `--canvas` | `#f6f7fb` | app background |
| `--accent` | `#3d4bf0` | primary action, own turn highlight |
| `--accent-tint` | `#eef0ff` | selected chips, meters |
| `--ok` | `#12a150` | joined, saved, pass |
| `--warn` | `#d97706` | timer under 10 s, credit near cap |
| `--danger` | `#dc2626` | capture, illegal, locked |
| `--line` | `#dfe2ee` | 1px borders |
| radius | 12 px cards / 8 px chips / 999 px pills | — |
| space | 4 / 8 / 12 / 16 / 24 / 32 | 8-pt grid only |
| type | Inter 14/16/20/28, JetBrains Mono for codes and points | — |

Four Ludo seat colours: `a #dc2626`, `b #12a150`, `c #eab308`, `d #3d4bf0`. Seat
colour appears in exactly three places — piece, turn banner, leaderboard row — and
nowhere else. That consistency is what makes the board readable at 4 players.

## 2. Screen inventory

| # | Screen | Client | Purpose |
|---|---|---|---|
| S1 | Splash / session check | both | decide login vs home |
| S2 | Login / Register | both | phone + password |
| S3 | Home hub | both | two big cards: Play Ludo · Fantasy XI |
| S4 | Room: create / join by code | both | 6-char input with big targets |
| S5 | Ludo lobby | both | seats, ready, host start |
| S6 | Ludo board | both | the game |
| S7 | Result | both | winner, restart, share code |
| S8 | Match list | both | upcoming/live/finished tabs |
| S9 | Contest list | both | public + "join by code" |
| S10 | Squad builder | both | the state-heavy screen |
| S11 | My squads | both | list, points, status |
| S12 | Leaderboard | both | ranks + per-player breakdown |
| S13 | Profile | both | name, phone, games played |
| A1 | Admin: score entry | web only | grid of 22 players × 9 stat fields |
| A2 | Admin: finalize | web only | confirm + recompute |

Web-only admin is deliberate: running a match from a phone keyboard is a
punishment, and admins are you.

## 3. Core flow — Ludo (S3 → S7)

```
Home ──▶ Create room ──▶ code ABC123 shown + "Share" ──▶ Lobby (waiting)
                                                          │ 4 seats filled, host taps Start
                                                          ▼
                                              Board (turn banner: "Your turn — roll")
                                                          │ dice animates, server value lands
                                                          ▼
                                              "Move a token" → tap a token
                                                          │ capture / safe / home
                                                          ▼
                                              Result: winner + "Play again" / "Share"
```

Rules the UI must obey, because they're the whole point:

1. **The die is not clickable until the server says it's your turn.** Disabled
   state, not a hidden button.
2. **No client dice.** The animation reveals the value the server already chose;
   if the socket drops mid-animation, the snapshot wins.
3. **Only legal tokens are tappable.** Client-side legality is a *hint* for UX,
   never the authority — the server re-validates and the client renders the
   error.
4. **Timer visible.** A ring or bar on the turn banner; under 10 s it turns
   `--warn`. At 0 the server auto-skips and the banner changes player — the
   client does not skip locally.

## 4. Core flow — Fantasy (S8 → S12)

```
Home ──▶ Fantasy ──▶ Match list ──▶ Match detail ──▶ Contest list
                                                        │ pick public, or enter code
                                                        ▼
                                          Squad builder
                                          ┌────────────────────────────┐
                                          │ credits 62.5 / 100  ▓▓▓░░  │
                                          │ BAT 3  BOWL 3  AR 3  WK 2  │
                                          │ [players list, + / ✓ chips]│
                                          │ C / VC pills on picked rows│
                                          └────────────────────────────┘
                                                        │ Save (disabled until valid)
                                                        ▼
                                              My squads ──▶ Leaderboard
```

**Squad builder is the only genuinely hard screen.** Its state:

```ts
type BuilderState = {
  matchId: string;
  contestId: string;
  picks: string[];              // player ids, max 11
  captainId: string | null;
  viceCaptainId: string | null;
  roleFilter: 'ALL' | 'BAT' | 'BOWL' | 'AR' | 'WK';
  teamFilter: 'ALL' | 'A' | 'B';
};
```

Derived, never stored: `creditsUsed`, `countByTeam`, `countByRole`, `isValid`.
Storing derived values is how UIs drift out of sync with themselves.

Disablement rules the client must show *before* the server rejects:

| Condition | UI |
|---|---|
| 11 picked | all unpicked rows dim, "11/11" chip turns `--ok` |
| 7 from one team | 8th player of that team dims with reason "max 7 from one team" |
| credit cap reached | players above remaining credits dim with "over budget" |
| Save pressed while invalid | impossible — Save is disabled with the reason as its label |

Server still re-validates. The disabled button is courtesy; the 422 is law.

## 5. Empty, loading, error states

Every list has four states and all four get designed. This is the part juniors
skip and reviewers notice.

| Screen | Empty | Loading | Error | Offline |
|---|---|---|---|---|
| Match list | "No matches today — check back at 7 PM" | 3 skeleton cards | "Couldn't load matches" + Retry | last cached list + "offline" strip |
| Contest list | "No contests yet — create a private league" | skeletons | Retry | cached |
| My squads | "You haven't picked a team yet" + CTA | skeletons | Retry | cached |
| Leaderboard | "No squads in this contest" | skeletons | Retry | shows last snapshot with timestamp |
| Ludo board | — | "Connecting…" overlay | "Room not found" / "Room full" | "Reconnecting…" banner, board frozen, timer paused visually |

Copy rules: sentence case, no exclamation marks, never blame the user, always
say what to do next. "Room is full (4/4)" not "Error 4409".

## 6. Wireframes

### S6 — Ludo board (portrait, 4 players)

```
┌──────────────────────────────────────┐
│ ← ABC123        a ●●●  b ●●  00:14   │  ← seat chips + turn timer
├──────────────────────────────────────┤
│                                      │
│      ┌────────────────────┐          │
│      │                    │          │
│      │   15×15 board      │          │   board is one CSS grid;
│      │   tokens as 12px   │          │   no images, no canvas
│      │   circles, own     │          │   (v1) — crisp on every DPI
│      │   seat ringed      │          │
│      │                    │          │
│      └────────────────────┘          │
│                                      │
├──────────────────────────────────────┤
│  YOUR TURN            [ ⚄ ROLL ]     │  ← 64px tall primary action
└──────────────────────────────────────┘
```

### S10 — Squad builder (portrait)

```
┌──────────────────────────────────────┐
│ ← IND vs AUS        credits 62.5/100 │
│ ▓▓▓▓▓▓▓▓▓▓▓▓░░░░░░░░  11/11 picked   │
│ [ALL][BAT][BOWL][AR][WK]   [SAVE]    │
├──────────────────────────────────────┤
│ ✓ R Sharma   BAT  IND   9.0   [C]    │
│ ✓ V Kohli    BAT  IND   11.0  [VC]   │
│ + S Gill     BAT  IND   8.5          │
│ + J Bumrah   BOWL IND   9.5          │
├──────────────────────────────────────┤
│ 3/7 IND · 2/7 AUS · C and VC set     │
└──────────────────────────────────────┘
```

Picked rows float to the top, unpicked stay in credit order. Reordering by
selection is the one interaction that makes a 22-row list usable on a phone.

## 7. Web vs mobile — what actually differs

| Concern | Web (React + Vite) | Mobile (Expo RN) |
|---|---|---|
| Layout container | `div` + CSS grid | `View` + flexbox (default column) |
| Text | `<p>`, `<h2>` | `<Text>` (no inheritance — every string needs it) |
| Button | `<button>` | `<Pressable>` with `hitSlop={8}` |
| Board | CSS grid, `aspect-ratio: 1` | `View` grid + `useWindowDimensions` |
| Scroll | page scroll | `<ScrollView>` or `<FlatList>` |
| Code input | `<input maxLength={6}>` | same, plus `autoCapitalize="characters"` |
| Storage of token | `localStorage` | `expo-secure-store` |
| Back button | browser | Android hardware back → confirm leave room |
| Safe area | none | `SafeAreaView` everywhere |
| Haptics | none | `expo-haptics` on roll/capture (cheap delight) |

Shared: all types, all API calls, all validation hints, all copy, all colours.
The RN port of a screen is a mechanical rewrite, which is why week 4 is only one
week.

## 8. Accessibility minimums (not optional, not a phase)

- Every interactive element ≥ 44×44 px.
- Colour is never the only signal: turn = colour **and** the word "Your turn";
  capture = sound-off-safe text in the event log.
- Contrast ≥ 4.5:1 for body text; the four seat colours are used as fills with
  dark text or as rings, never as small text on white.
- `aria-label` on the die, tokens and every icon-only button on web;
  `accessibilityLabel` on the RN equivalents.
- Keyboard on web: `R` rolls, `1–4` move tokens, `Esc` opens leave confirm.
- Reduce-motion respected: dice and token movement become instant swaps.

## 9. What is deliberately ugly in v1

Being explicit stops scope creep:

- no animations beyond a 300 ms dice swap and a 150 ms token hop
- no sound
- no avatars — initials in a coloured circle
- no dark mode
- no onboarding tour
- no skeletons on the Ludo board (it's a socket, "Connecting…" is enough)

All six are week-8 polish. A working match without them beats a beautiful lobby
that can't start a game.
