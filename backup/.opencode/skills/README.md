# Project skills

Four skills live here. Full documentation: [`docs/opencode/02-skills.md`](../../docs/opencode/02-skills.md).

| Skill | Fires on | Writes |
|---|---|---|
| `mentor` | "learning", "/learning", "teach me", "revise" | `tracker/study_tracker.py` entries, master revision notes |
| `client-hunter` | "run my marketing", "who do I contact today", "follow up leads" | `placement/marketing-automation/today.md` |
| `content-batch` | "write my content", "batch content for the week" | `placement/marketing-automation/content/<date>/` |
| `technical-content-writer` | any technical article, docs page, tutorial, README | (guidance only) |

Layout rule: one folder per skill, `SKILL.md` inside it, optional
`references/` beside it. Deeper nesting stops discovery.

Register a new directory in `opencode.jsonc`:

```jsonc
{ "skills": ["./.opencode/skills"] }
```

Edit the skill file when output is wrong — never the generated output.
