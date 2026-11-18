# Marketing autopilot — for you, on you

Goal: stop *deciding* what to do for marketing each day. The system decides,
you send. 20 minutes, same time daily.

Rule that shapes everything below: **automate the thinking and the typing, never
the sending.** Cold WhatsApp/Meta messages must stay 1:1 from your own number —
platforms ban automated outreach and a banned number kills the channel for good.
Everything upstream of "press send" is fair game.

---

## Automation 1 — Follow-up engine (BUILT, works today)

`daily_followups.py` + `leads.csv`.

```
cd placement/marketing-automation
python daily_followups.py            # today's list + ready-to-paste messages
python daily_followups.py --quota 10 # cap new contacts
```

What it does: reads your lead sheet, prints (a) new leads to message, (b)
follow-ups due by stage and age, (c) the exact Hinglish message for each.

Stage machine: `new → contacted → replied → demo → quote → won/lost`
- contacted + 2 days, no reply → nudge #1
- contacted + 5 days → final message, then `lost` (keeps list clean)
- replied → demo link message
- demo → close with 50% advance ask

After sending, you edit two columns (`stage`, `last_contact`). That's the only
manual bookkeeping in the whole system.

**Where leads come from (10 min/day):** Google Maps search → open listings →
no website link = lead → add to CSV. Gyms, coaching, clinics, salons,
restaurants, CA offices, interior designers.

## Automation 2 — Content batching (2 hours, one day a week)

Do not "post daily". Batch once, publish automatically-ish:

1. Sunday: write ONE piece from the week's real work (a bug you fixed, a
   client message, a lesson from the teaching track). 600–900 words.
2. Slice it into 4 outputs with a single prompt:
   - LinkedIn post (hook + 5 bullets + question)
   - Medium story (the full piece, paywalled)
   - WhatsApp status (2 lines)
   - X/Twitter thread (5 tweets)
3. Schedule with **Postiz** (self-hosted, free) or Buffer free tier → posts
   Mon/Wed/Fri automatically. You approve once, it ships all week.

This is the piece you can genuinely automate with n8n later:
`Schedule (Sun 8pm) → LLM node (repurpose prompt) → Google Sheet draft row →
your approval → Postiz API`. Build it only AFTER 4 weeks of manual batching —
otherwise you're automating a process you haven't proven.

## Automation 3 — Proposal generator (30 min setup, saves 10 min/proposal)

Keep 3 proposal templates as text files (bug-fix / new site / automation).
A one-file script fills business name + scope + price:

```
python proposal.py --client "Gyan Classes" --package site --price 8000
→ prints the full proposal text, ready to paste into Truelancer/Upwork/WhatsApp
```

Paste-ready beats perfect. Never write a proposal from a blank page.

---

## The daily 20-minute loop (what you actually do)

| Min | Action |
|---|---|
| 0–2 | `python daily_followups.py` → see today's list |
| 2–12 | Send the 10 new + all due follow-ups (paste the generated text) |
| 12–15 | Update `stage` / `last_contact` in the CSV |
| 15–18 | Add 5–10 new leads from Google Maps (no website = lead) |
| 18–20 | One Truelancer/Upwork proposal from the template |

That's it. No deciding, no "what should I post", no binging marketing videos.

## Weekly review (Sunday, 15 min)

- leads added, messages sent, replies, demos, quotes, closed
- reply rate = replies / messages. Below 5%? The message is the problem, not
  the market. Above 10%? Increase volume.
- One number matters: **messages sent per day.** Everything else follows it.

## What NOT to automate

- Sending cold WhatsApp/Meta messages (ban risk, and it's spam)
- Auto-replying to clients with AI (one wrong answer costs the deal; reply
  yourself in 5 minutes — that's your selling advantage over agencies)
- Scraping lead lists from JustDial/IndiaMART (ToS + your number gets flagged)

## Upgrade path (only after 4 weeks of the manual loop)

1. n8n: Google Maps → Sheets lead capture (one workflow)
2. n8n: Sheet row added → draft message via LLM → your approval queue
3. Postiz API: scheduled content from the Sunday batch
4. A dashboard page showing funnel numbers (you already have FastAPI + the
   Sampark AI codebase to copy the pattern from)
