# 03 — Commands

A command is a saved prompt you invoke with `/`. OpenCode reads
`<config>/commands/*.md` (global) and `.opencode/command/*.md` (project).

**Skill vs command:** a skill is knowledge the agent loads when the task
matches. A command is a prompt *you* fire explicitly. All 64 gstack commands are
thin wrappers that load the matching skill.

---

## What exists

| Scope | Path | Count |
|---|---|---|
| Global | `C:\Users\hiii\.config\opencode\commands\` | 64 (`gstack-*.md`) |
| Project | `C:\xampp\htdocs\learning-playground\.opencode\command\` | 1 (`learning.md`) |

Note the directory names: plural `commands` globally, singular `command` in the
project. Both are read.

---

## `/learning` — the one that matters daily

`.opencode/command/learning.md` (complete):

```markdown
---
description: Start or continue the interactive placement learning session with full context
agent: build
---

Start a teaching session with me. Follow the mentor skill exactly.

First: silently load full context from `CURRENT-STATE.md` (the live resume marker —
read this FIRST), `AGENTS.md`, `journals/revision-notes-MASTER-ALL-SESSIONS.md`, and
`placement/END-TO-END-PLACEMENT-PLAN.md`. Also run `python tracker/study_tracker.py`
to read current progress and any open practice questions.

Then:
1. Greet me briefly with a 2-line status: what we last did, and what's next.
2. Ask whether I want to **continue the plan** or **pick a topic** (Python, DSA, ML,
   GenAI, system design, interview English).
3. Teach ONE concept deeply (plain words + tiny code + PHP→Python mapping), then give
   a 5–7 question numbered drill.
4. Grade each answer, praise the rights, fix the wrongs with a one-line rule to recite.
5. After the drill: log answers via `python tracker/study_tracker.py log <qid> "<ans>"`,
   log mastered skills, append the lesson to the master revision notes, then commit and push.

Keep it interactive and one concept at a time. Never lecture walls of text.

Topic I want (optional): $ARGUMENTS
```

Two things to notice, because they're the pattern for every good command:

- **`$ARGUMENTS`** — `/learning DSA arrays` passes "DSA arrays" in
- **`agent: build`** — pins the command to an agent; `subtask: true` would run
  it in a child session instead

### When to use `/learning` vs `@mentor`

| You want | Use |
|---|---|
| Start a session from cold | `/learning` — loads `CURRENT-STATE.md` first, then asks continue-or-pick |
| Ask a specific teaching question mid-conversation | just ask, the mentor skill fires on "teach me" |
| Teach without the full context load | mention `@mentor` |

---

## The gstack commands

All 64 follow one shape:

```markdown
---
description: "Use when you review this PR's diff."
agent: build
subtask: false
---
<!-- gstack-managed command (./setup --host opencode): edits are overwritten -->
Load the `review` skill with the skill tool and follow its instructions.

$ARGUMENTS
```

That comment matters: **`gstack` regenerates these files on upgrade.** Edit the
skill in `skills/gstack-*/`, never the command — your edit will be overwritten.

Full list of invocable commands:

```
/gstack  /gstack-autoplan  /gstack-benchmark  /gstack-benchmark-models
/gstack-browse  /gstack-canary  /gstack-captain  /gstack-careful
/gstack-claude-code  /gstack-codex  /gstack-context-restore
/gstack-context-save  /gstack-cso  /gstack-design-consultation
/gstack-design-html  /gstack-design-motion  /gstack-design-review
/gstack-design-shotgun  /gstack-deslop-shared-libs  /gstack-devex-review
/gstack-diagram  /gstack-document-generate  /gstack-document-release
/gstack-eval-plan  /gstack-freeze  /gstack-guard  /gstack-health
/gstack-investigate  /gstack-ios-clean  /gstack-ios-design-review
/gstack-ios-fix  /gstack-ios-qa  /gstack-ios-sync  /gstack-land-and-deploy
/gstack-landing-report  /gstack-learn  /gstack-make-pdf  /gstack-modernize
/gstack-office-hours  /gstack-open-gstack-browser  /gstack-pair-agent
/gstack-plan-ceo-review  /gstack-plan-design-review  /gstack-plan-devex-review
/gstack-plan-eng-review  /gstack-plan-tune  /gstack-qa  /gstack-qa-only
/gstack-retro  /gstack-review  /gstack-runaway-stopper  /gstack-scrape
/gstack-setup-browser-cookies  /gstack-setup-deploy  /gstack-setup-gbrain
/gstack-ship  /gstack-skillify  /gstack-spec  /gstack-sync-gbrain
/gstack-test-audit  /gstack-ubicloud  /gstack-unfreeze  /gstack-upgrade
/gstack-verify  /gstack-write-skill
```

### The eleven worth knowing for your work

| Command | What it actually does for you |
|---|---|
| `/gstack-review` | Reviews a diff for bugs that pass CI and break production |
| `/gstack-verify` | Runs checks + tests in a loop until green |
| `/gstack-ship` | Merges base, runs tests, bumps version/changelog, pushes, opens PR |
| `/gstack-investigate` | Root-cause debugging — refuses to fix without a cause |
| `/gstack-qa` | Tests the app and commits verified fixes atomically |
| `/gstack-cso` | Security audit with reproduction, not vibes |
| `/gstack-codex` | Independent second opinion from the Codex CLI |
| `/gstack-make-pdf` | Markdown → publication-quality PDF (your resume path) |
| `/gstack-context-save` / `-restore` | Save/restore working state across sessions |
| `/gstack-plan-eng-review` | Locks an architecture before you write code |
| `/gstack-write-skill` | Writes/improves a skill without bloat — use this for the 4 project skills |

Skip the iOS, Drupal, WordPress, Feishu and blockchain ones — they need hardware
or platforms you don't have.

---

## Adding your own command

```markdown
---
description: One line shown in the command list
agent: build
---

<the prompt, with $ARGUMENTS wherever the user's text goes>
```

Save as `.opencode/command/<name>.md` → `/name` works in the next session.

Three commands worth adding here:

| Name | Prompt |
|---|---|
| `/today` | "Read `CURRENT-STATE.md` and `tracker/` and tell me the 3 things to do today, in order, with time estimates." |
| `/apply` | "Pick the next unsent application from `10-interview-prep/`, tailor the CV section, and print the cover letter. Do not submit." |
| `/money` | "Use the client-hunter skill. Run today's loop and print only the messages to send — no explanation." |

These are copies of prompts you already type; that's the entire criterion for
making one.
