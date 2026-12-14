---
name: Content Batch
description: Weekly content production for Raushan's marketing. Turns one real piece of work from the repo into a LinkedIn post, a Medium story, a WhatsApp status and a short thread, then writes them to placement/marketing-automation/content/<date>/ for scheduling. Use when asked "write my content", "batch content for the week", "turn this into a LinkedIn post", or on a weekly scheduled run.
---

# Content Batch

One piece of real work per week becomes four channel-native posts. The product
is consistency, not volume: 1 batch = 4 posts = a week of presence.

## Source material (pick ONE per batch)

Ranked by how well it converts for a services business:

1. A client problem solved this week (bug, deploy, missed-enquiry story)
2. A measurement or number from the repo (`retrieval-lab` Recall@k, cost per
   call in TeleCall AI, lead counts in `leads.csv`)
3. A teaching-track lesson rewritten for a business audience
4. A mistake and what it cost — highest engagement, hardest to write honestly

Read the actual source first (`git log --oneline -20`, the file itself). Never
invent a metric. If a number is needed and not in the repo, omit it.

## Workflow

1. Ask the user which source, unless a scheduled run specifies one. Default:
   the most recent commit touching a project folder.
2. Write the long version (Medium, 600–900 words) with:
   - specific first-person hook with a number or a failure
   - what was built / what broke
   - the concrete fix or decision
   - 3 takeaways a business owner (not a developer) can act on
3. Derive the other three:
   - **LinkedIn**: 5 short lines, hook first, one question last, no hashtags
     beyond 3, link in the first comment not the body
   - **WhatsApp status**: 2 lines max, ends with a soft CTA ("DM karein")
   - **Thread**: 5 posts, each under 220 chars, first post carries the hook
4. Save to `placement/marketing-automation/content/<YYYY-MM-DD>/`:
   `medium.md`, `linkedin.md`, `status.md`, `thread.md`, plus `source.md`
   recording which commit/file the batch came from.
5. Print the LinkedIn version in chat for immediate approval.

## Rules

- No engagement bait, no fake client stories, no invented numbers.
- No generic AI-tips content — every post must contain something only Raushan
  could write (his system, his client, his measurement).
- Never publish. The user schedules in Postiz/Buffer and presses send.
- Keep the teaching voice: explain the decision, not just the outcome.
