---
name: Client Hunter
description: Daily client-acquisition loop for Raushan's web/AI services. Reads placement/marketing-automation/leads.csv, computes who is due for first contact or follow-up, drafts the exact Hinglish message per stage, drafts proposals, and writes today's action list to placement/marketing-automation/today.md. Use when asked "who do I contact today", "run my marketing", "generate proposals", "follow up leads", or on a scheduled daily run.
---

# Client Hunter

Turn the lead sheet into today's sendable messages. Never send anything — the
human sends from their own WhatsApp. Never invent a phone number, business or
reply; only use what is in `leads.csv`.

## Inputs

- `placement/marketing-automation/leads.csv` — columns:
  `name,type,phone,source,first_contact,last_contact,stage,notes`
- Stages: `new → contacted → replied → demo → quote → won / lost / skip`

## Workflow

1. Run the deterministic planner first — do not hand-compute dates:

   ```bash
   cd placement/marketing-automation
   python daily_followups.py
   ```

   If it fails, read the traceback, fix only the script (never the CSV data),
   and re-run.

2. Read `leads.csv`. For any row that is `new` but has no message drafted by the
   script (e.g. unknown `type`), write one using `_default` in
   `daily_followups.py` as the tone reference: Hinglish, one question at the
   end, no price dump, under 60 words.

3. For every lead whose `stage` is `replied`, `demo` or `quote`, draft the next
   message per this ladder:
   - `replied` → send the demo link + setup price + "aaj confirm karein to 3 din me live"
   - `demo` → ask for the decision, restate 50% advance and what they must send
   - `quote` → one-line nudge with the deadline, no discount unless the user asks
4. For each `new` lead from a Google Maps sweep, also write the one-line
   follow-up question the user should expect (price, timing, "kaam ka example")
   so the user is not surprised mid-chat.
5. Write `placement/marketing-automation/today.md`:

   ```markdown
   # Today — <DATE>

   ## Send now (N messages)
   ### 1. <name> — <type> — <phone>  [stage]
   > message text

   ## Follow-ups due (M)
   ### ...

   ## Pipeline
   | stage | count |

   ## If someone replies, next message
   - price question → ...
   - "demo dikhao" → ...
   - "bahut mehnga hai" → ...
   ```

6. Print a 5-line summary in chat: messages to send, follow-ups due, total
   leads, any lead older than 14 days with no stage change (those are dead —
   suggest `lost`), and the single highest-value lead to prioritise.

## Proposal generation

Never write a proposal from scratch. Use the tested templates:

```bash
cd placement/marketing-automation
python proposal.py --client "<NAME>" --package site|fix|automation --price <N>
```

Then adjust only: client name, scope specifics the client mentioned, and the
delivery date. Keep the 50/50 payment terms and the 15-day fix window.

## Adding leads

```bash
python add_lead.py --name "<NAME>" --type gym|coaching|clinic|salon|restaurant|business \
  --phone <10-digit> --source google-maps --note "no website"
```

## Hard rules

- No sending, no automation of WhatsApp/Meta messages, ever.
- No fabricated leads, numbers, or client replies.
- Never mark a lead `won` without the user confirming 50% advance received.
- If the CSV has fewer than 20 leads, say so plainly: the bottleneck is lead
  volume, not messaging. Suggest a Google Maps sweep of a named category and
  area.
- Keep every message under 70 words. Long messages do not get replies.
