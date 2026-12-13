# Shabd

A daily Hindi word game in the Wordle mould. Six guesses, five letters, one word
a day. Single file, no build step, no dependencies, works offline on a phone.

"Shabd" is the Hindi word for word. The answers are Hindi words written in
Roman letters (PYAAR, KITAB, DHOOP), because that is how the audience actually
types on a phone keyboard.

## Why Hinglish and not Devanagari

Devanagari is a complex script: conjuncts like क्ष, त्र, ज्ञ and the matra
reordering in कि need proper text shaping. Most canvas and bitmap-text
renderers - including the ones inside game engines - do not do shaping, so
those glyphs come out as boxes or in the wrong order. HTML text gets shaping
from the browser for free, but Hinglish sidesteps the problem entirely and
matches real usage: almost nobody types Devanagari on a QWERTY phone keyboard.

It also means zero font loading, zero layout risk, and a file that renders
identically everywhere.

## Play it

Open `index.html` in any browser. That is the whole install.

```powershell
# optional, only if you want a local URL instead of a file:// path
python -m http.server 8000
# then open http://localhost:8000
```

## Rules

- One word per day, five letters, six guesses.
- Green: right letter, right place. Yellow: right letter, wrong place. Grey: not in the word.
- Each letter is counted individually - guessing five K's when the answer has
  one K gives exactly one coloured tile. This is the part most clones get wrong.
- A win increments the streak. A loss resets it. Coins are never refunded.
- The daily word rolls over at local midnight, not UTC.

## Coins

| Event | Coins |
| --- | --- |
| First visit | 15 |
| Hint (reveals one letter) | -5 |
| "Get 20 coins" | +20 |

Hints are the only sink. Fifteen coins buys three hints, which is enough to
feel useful and few enough that a stuck player will consider paying.

## Money

The important economics: **sell credits, not plays.** A INR 1 ticket is not
viable - the payment friction (opening a UPI app, confirming) costs the user
more attention than the game is worth, and at 2% gateway fee you net INR 0.98.
Selling 20 coins for INR 10 means one payment intent buys several hints.

The payment code is a stub. In `index.html`:

```js
function payForCoins() { ... }   // currently just adds 20 coins locally
```

That is the exact seam to replace. The correct flow for Razorpay:

1. Client: `POST /api/order` -> server creates a Razorpay order for 1000 paise and returns `order_id`.
2. Client: open Razorpay Checkout with that `order_id`.
3. On success the client receives `payment_id`, `order_id`, `signature`.
4. Client: `POST /api/verify`. The server recomputes
   `HMAC_SHA256(order_id + "|" + payment_id, key_secret)` and compares it to
   `signature`. Only on a match does the server credit the coins.

Step 4 is not optional. Crediting coins in the browser means anyone can open
devtools and give themselves infinite hints, and it means a forged callback
gets free product. The balance must live on the server and the client must
render what the server says.

For Telegram, the equivalent is a Mini App: the bot creates an invoice link in
XTR (Stars), answers the pre-checkout query, and credits coins from the
`successful_payment` update. Stars avoids gateway fees on small tickets, which
is why it suits a INR 10 product better than a card gateway.

## Legal - read this before adding prizes

India's **Promotion and Regulation of Online Gaming Act, 2025**, with the
Online Gaming Rules 2026, came into force on **1 May 2026**. It prohibits online
money gaming: any game played for stakes with winnings paid out. Offering,
operating, facilitating, advertising or promoting such a game is an offence.

What this means concretely:

- Charging for **content** is fine: hints, ad-free play, cosmetics, extra levels.
- Charging an **entry fee for a cash prize** is not. "Pay INR 10, win INR 100" is
  a criminal offence, and so is running ads for a platform that does it.
- Esports and free-to-play competitions are permitted.

This build only sells hints, which is content. Keep it that way.

## How the code is laid out

One file, in reading order:

| Section | What it does |
| --- | --- |
| `WORDS` | The 75-word answer bank |
| `gcd` / `STRIDE` / `answerForToday()` | Picks the word of the day |
| `state` | Current game, restored from `localStorage` |
| `scoreGuess()` | The green/yellow/grey algorithm |
| `buildGrid` / `buildKeyboard` / `paint*` | Rendering |
| `onKey` / `submit` | Input handling and guess submission |
| hint handler | Spends coins, reveals a letter |
| `copyText` / `shareText` | Emoji-grid sharing |
| `payForCoins` | Payment stub - wire your gateway here |

Progress is stored under `shabd.coins`, `shabd.streak`, `shabd.progress`,
`shabd.revealed` and `shabd.day`.

## The word of the day

The answer is a fixed rotation through the bank, not a hash of the date. A hash
looks random but can serve the same word twice in a week; a rotation guarantees
every word appears once before any repeats.

The stride must be coprime with the bank size or the rotation only visits
`size / gcd` words and most of the bank never ships. The stride is therefore
derived at load rather than hardcoded - adding words to a size divisible by 7
would otherwise silently break it.

To extend the bank, add five-letter words to `WORDS` and run the tests. The
rotation and the coprime guarantee are both asserted there.

## Tests

```bash
node test.mjs        # 21 unit tests, no dependencies
```

They read the real `index.html` and extract `scoreGuess`, `WORDS` and the daily
rotation out of it, so they test the shipped code rather than a copy. Covered:
duplicate-letter scoring, the word bank, and the rotation.

Browser tests, which drive the actual UI:

```powershell
python -m http.server 8000
# open http://localhost:8000/test.browser.html
```

50 assertions covering typing, backspace, row overflow, the hint spend, the buy
sheet, hardware keys being ignored behind a modal, and progress surviving a
reload. Serve over HTTP - `file://` blocks the iframe access they need.

## Deploy

Any static host: GitHub Pages, Cloudflare Pages, Netlify, or the same VPS that
runs your other projects. It is one file. `index.html` is the entry point.

## Known limits

This is a working demo, and these are the things that make it one:

- **Coins are client-side.** Editing `localStorage` grants free hints. Fine for
  a demo, not for real money. A server-side balance is the first thing to build.
- **Guesses are not validated against a dictionary.** Any five letters are
  accepted, so "ZZZZZ" is legal input. Fine for testing, unsatisfying to play.
- **No server means no shared state.** No leaderboard, no cross-device sync.
  Changing the device clock changes the word, and clearing storage resets
  progress.
- **The bank is small.** 75 words means a repeat every 75 days.
- **No analytics.** You cannot improve conversion you cannot measure.

## Next, in order

1. Server-side answer and progress, plus dictionary validation. Without this the
   game is not really a daily game.
2. A Star/hint economy that survives a page refresh on a second device.
3. Telegram Mini App wrapper - it removes the install step and makes Stars
   payments trivial.
4. Then Razorpay, once there are players to charge.

The game is maybe 10% of the work. The other 90% is getting the first 500
players, and no amount of code changes that.
