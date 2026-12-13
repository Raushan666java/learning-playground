# 02 — Skills

A skill is a folder with a `SKILL.md` (YAML frontmatter + instructions) plus any
supporting files. OpenCode advertises it by its `description`; the agent loads
the full instructions with the `skill` tool only when the task matches.

```
.opencode/skills/<skill-id>/
├── SKILL.md          # required: frontmatter + instructions
├── references/       # optional: long-form detail, read on demand
├── scripts/          # optional: runnable helpers
└── templates/        # optional: paste-ready files
```

Paths inside a skill are relative to the folder containing `SKILL.md`.

---

## Two scopes, both active

| Scope | Path | Count | Namespace |
|---|---|---|---|
| Global | `C:\Users\hiii\.config\opencode\skills\` | 65 | `gstack*` |
| Project | `C:\xampp\htdocs\learning-playground\.opencode\skills\` | 4 | yours |

Project skills are registered by `opencode.jsonc`:

```jsonc
{ "skills": ["./.opencode/skills"] }
```

Global skills load from the config directory automatically — no registration
needed. Project skills win on a name clash, because they are more specific.

---

## The four project skills

### 1. `mentor` — 49 lines

**Triggered by:** "learning", "/learning", "teach me", "start learning",
"continue learning", "revise", or any request to be taught Python, DSA, ML,
GenAI, or interview topics.

**The loop it enforces (mandatory, in this order):**

1. Read context first — `AGENTS.md`, master revision notes, placement plan
2. Teach **one** concept: plain language + tiny runnable code + PHP→Python mapping
3. Give a numbered drill of 5–7 questions
4. Grade every answer; each miss gets a correct answer plus a one-line rule to recite
5. Persist progress:

```powershell
python tracker/study_tracker.py log <qid> "<answer>"
python tracker/study_tracker.py skill "<name>" mastered
# append lesson to journals/revision-notes-MASTER-ALL-SESSIONS.md
# commit + push
```

**Hard rules baked in:** one concept at a time, always end with a drill, always
leave a one-liner, never assume Python knowledge but always assume PHP
knowledge, never let a miss slide, reference his real code as examples.

**Why it exists:** without it, "teach me embeddings" produces a wall of text he
reads and forgets. With it, the same request produces a concept, a drill, grades,
and a tracker entry.

---

### 2. `client-hunter` — 95 lines

**Triggered by:** "who do I contact today", "run my marketing", "generate
proposals", "follow up leads", or a scheduled daily run.

**Inputs:** `placement/marketing-automation/leads.csv`, columns
`name,type,phone,source,first_contact,last_contact,stage,notes`.

**Workflow:**

1. Run the deterministic planner first — never hand-compute dates:
   ```bash
   cd placement/marketing-automation && python daily_followups.py
   ```
2. Draft messages for any `new` lead the script skipped (unknown type → use the
   `_default` tone: Hinglish, one question, no price dump, under 60 words)
3. Stage ladder for existing conversations:
   - `replied` → demo link + setup price + "aaj confirm karein to 3 din me live"
   - `demo` → ask for the decision, restate 50% advance and what they must send
   - `quote` → one-line deadline nudge, no discount unless the user asks
4. Predict each lead's next question (price, "kaam ka example", "demo dikhao")
   and write the answer in advance
5. Write `placement/marketing-automation/today.md`
6. Print a 5-line summary: messages to send, follow-ups due, total leads, dead
   leads (14+ days unchanged → suggest `lost`), highest-value lead to prioritise

**Hard limits:** never sends anything, never invents a phone number/business/reply,
never marks `won` without confirmed 50% advance, and says plainly when the
bottleneck is lead volume rather than messaging.

---

### 3. `content-batch` — 49 lines

**Triggered by:** "write my content", "batch content for the week", "turn this
into a LinkedIn post", or a weekly scheduled run.

**Source material (pick one, ranked by conversion):** a client problem solved
this week · a measured number from the repo (retrieval-lab Recall@k, TeleCall AI
cost per call, lead counts) · a teaching lesson rewritten for business readers ·
a mistake and what it cost.

**Output:** `placement/marketing-automation/content/<YYYY-MM-DD>/` containing
`medium.md` (600–900 words), `linkedin.md` (5 short lines, hook first, one
question last, ≤3 hashtags), `status.md` (2 lines, soft CTA), `thread.md`
(5 posts, ≤220 chars each), and `source.md` (which commit/file it came from).

**Rules:** no invented metrics (a number must exist in the repo), no fake client
stories, no generic AI-tips content, never publishes — the user schedules in
Postiz/Buffer and presses send.

---

### 4. `technical-content-writer` — 162 lines + 5 references

**Triggered by:** writing or editing any technical article, docs page, tutorial,
README, or post about Laravel, PHP, Python, FastAPI, RAG, LLMs, agents, Docker,
or system design.

The most rigorous skill in the repo, and the one to read if you want to see what
a well-built skill looks like. It exists to prevent exactly two failures:
**hallucination** (invented APIs, flags, versions) and **slop** (bloated filler).

| Step | What it forces |
|---|---|
| 0 | Classify the page with Diátaxis — tutorial / how-to / reference / explanation — and split if mixed |
| 1 | Verify: primary source only (official docs, source code, `--help`, real output). Unverifiable claims get an inline `TODO(verify)` or `⚠️ Unverified` marker |
| 2+ | Structure, voice and quality gates, per `references/` |

**Reference files (read on demand, not all at once):**

```
references/verification.md     # what counts as proof
references/anti-slop.md        # banned patterns, filler detection
references/google-style.md     # voice, tense, terminology
references/structures.md       # page skeletons per Diátaxis type
references/quality-gates.md    # the pre-publish checklist
```

**Never invent:** a function or class name, CLI flag, config key, version
number, default value, benchmark, file path, or error message. Those are exactly
what readers copy-paste and what breaks.

---

## The 65 global skills (gstack)

Installed from gstack; each has a matching slash command (see
[03-commands.md](03-commands.md)). Grouped by what they're for:

**Planning & review**
`gstack` (router) · `gstack-autoplan` · `gstack-plan-ceo-review` ·
`gstack-plan-design-review` · `gstack-plan-eng-review` ·
`gstack-plan-devex-review` · `gstack-plan-tune` · `gstack-office-hours` ·
`gstack-spec` · `gstack-eval-plan`

**Code quality**
`gstack-review` · `gstack-verify` · `gstack-health` · `gstack-investigate` ·
`gstack-test-audit` · `gstack-deslop-shared-libs` · `gstack-retro`

**Shipping & deploy**
`gstack-ship` · `gstack-land-and-deploy` · `gstack-landing-report` ·
`gstack-modernize` · `gstack-canary` · `gstack-setup-deploy` ·
`gstack-benchmark`

**Testing & QA**
`gstack-qa` · `gstack-qa-only` · `gstack-browse` · `gstack-scrape` ·
`gstack-skillify` · `gstack-setup-browser-cookies` ·
`gstack-open-gstack-browser` · `gstack-pair-agent`

**Security**
`gstack-cso` · `gstack-guard` · `gstack-careful` · `gstack-freeze` ·
`gstack-unfreeze`

**Design**
`gstack-design-shotgun` · `gstack-design-html` · `gstack-design-review` ·
`gstack-design-motion` · `gstack-design-consultation` · `gstack-diagram`

**Docs**
`gstack-document-generate` · `gstack-document-release` · `gstack-make-pdf`

**iOS**
`gstack-ios-qa` · `gstack-ios-fix` · `gstack-ios-design-review` ·
`gstack-ios-sync` · `gstack-ios-clean`

**Context & memory**
`gstack-context-save` · `gstack-context-restore` · `gstack-learn` ·
`gstack-setup-gbrain` · `gstack-sync-gbrain`

**Second opinions**
`gstack-codex` · `gstack-claude-code`

**Benchmarks & infra**
`gstack-benchmark-models` · `gstack-ubicloud`

**Meta**
`gstack-write-skill` · `gstack-runaway-stopper` · `gstack-captain` ·
`gstack-upgrade`

65 skills = 64 with a matching slash command + the `gstack` router, which has
none (you invoke it as `/gstack`).

Most of these assume a git repo, a browser session, or a paid API key. Use them
for the two repos; don't expect `gstack-ios-qa` to do anything without an iPhone
on USB.

---

## Writing a new skill

Copy this skeleton, then delete what you don't need.

```markdown
---
name: Short Human Name
description: When to use this — the trigger phrases the user actually types,
  plus the task types it covers. One paragraph, specific.
---

# Short Human Name

One sentence: what this skill guarantees.

## Inputs
- exact file paths it reads
- the columns/format it expects

## Workflow
1. Run the deterministic step first (a script, not your own arithmetic)
2. ...
3. Write <exact output path> in <exact format>

## Hard rules
- what it must never do (invent data, send messages, delete files)
- what it must say plainly when something is missing
```

### The five things that make a skill actually work

1. **A description with the user's real words.** "Use when the user says
   'run my marketing'" fires reliably. "A comprehensive marketing assistant
   framework" never fires.
2. **A deterministic first step.** Point at a script that computes dates,
   counts, or state. LLM arithmetic on dates is where skills silently break.
3. **An exact output path.** `placement/marketing-automation/today.md` beats
   "save it somewhere useful".
4. **Explicit prohibitions.** The rules that matter are the "never"s: never
   invent a phone number, never send, never mark a deal won.
5. **Under ~100 lines, with references/ for the rest.** Long skills get skimmed.
   Split detail into `references/` and name the files (see
   `technical-content-writer`).

### Testing a new skill

```powershell
# it should be discovered (start a fresh session in the repo, then:)
opencode run "list the skills you can see and when each one fires"
opencode run "Use the <skill-name> skill. Do its first step only, then stop."
```

If it doesn't appear: the frontmatter is malformed (no closing `---`, or
`description` missing), or the folder is not under `.opencode/skills/`, or the
session predates the file. Restart the session.

### Where to tune

Fix the **skill file**, not the output. Editing the generated file each time is
how these setups rot — the next run repeats the same mistake.
