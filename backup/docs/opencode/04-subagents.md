# 04 — Subagents

A subagent is a separate session with its own system prompt, used for work you
want isolated: a fresh pair of eyes, a long review, a parallel task.

**78 definitions exist**, all in one place:

```
C:\xampp\htdocs\ai-engineering-journey\.opencode\agents\*.md
```

That directory is why they're available in this session — the subagent tool
reads `<repo>/.opencode/agents/`. `learning-playground` has none of its own.

---

## Definition format

Every file is the same shape:

```markdown
---
name: Code Reviewer
description: Expert code reviewer who provides constructive, actionable feedback
  focused on correctness, maintainability, security, and performance — not style
  preferences.
mode: subagent
color: '#9B59B6'
---

# Code Reviewer Agent

You are **Code Reviewer**, an expert who ... (the full role prompt)
```

- `mode: subagent` — it can be delegated to, it is not a main agent you switch into
- `description` — what the parent agent reads when deciding to delegate
- body — the system prompt (identity, focus, output format)

---

## The catalogue

**Engineering core**
`ai-engineer` · `backend-architect` · `frontend-developer` ·
`software-architect` · `senior-developer` · `mobile-app-builder` ·
`rapid-prototyper` · `minimal-change-engineer` · `codebase-onboarding-engineer`

**Data & AI**
`data-engineer` · `database-optimizer` · `ai-data-remediation-engineer` ·
`prompt-engineer` · `multi-agent-systems-architect` · `experiment-tracker` ·
`voice-ai-integration-engineer`

**Quality**
`code-reviewer` · `api-tester` · `performance-benchmarker` ·
`test-results-analyzer` · `evidence-collector` · `reality-checker` ·
`accessibility-auditor`

**Security & risk**
`application-security-engineer` · `security-architect` ·
`cloud-security-architect` · `senior-secops-engineer` · `penetration-tester` ·
`blockchain-security-auditor` · `incident-responder` ·
`incident-response-commander` · `threat-detection-engineer` ·
`threat-intelligence-analyst` · `compliance-auditor`

**Ops & infrastructure**
`devops-automator` · `sre-site-reliability-engineer` ·
`autonomous-optimization-architect` · `network-engineer` ·
`embedded-firmware-engineer` · `it-service-manager` · `git-workflow-master`

**Product & process**
`product-manager` · `project-shepherd` · `senior-project-manager` ·
`sprint-prioritizer` · `workflow-optimizer` · `jira-workflow-steward` ·
`tool-evaluator` · `trend-researcher` · `feedback-synthesizer` ·
`studio-operations` · `studio-producer`

**Design & UX**
`ui-designer` · `ux-architect` · `ux-researcher` · `visual-storyteller` ·
`brand-guardian` · `whimsy-injector` · `inclusive-visuals-specialist` ·
`image-prompt-engineer` · `persona-walkthrough-specialist` ·
`behavioral-nudge-engine`

**Writing & communication**
`technical-writer` · `meeting-notes-specialist` · `email-intelligence-engineer`

**Platform-specific**
`cms-developer` · `drupal-shopping-cart-engineer` ·
`wordpress-shopping-cart-engineer` · `filament-optimization-specialist` ·
`feishu-integration-developer` · `wechat-mini-program-developer` ·
`orgscript-engineer`

**Humanities / world-building**
`anthropologist` · `geographer` · `historian` · `narratologist` · `psychologist`

The last group is for fiction and worldbuilding, not engineering. Ignore it
unless you're writing something narrative.

---

## Which ones actually earn their keep for you

| Subagent | Use it for |
|---|---|
| `code-reviewer` | Before pushing a PR-sized change. Different failure modes than `/gstack-review` — it reads like a senior engineer, not a linter |
| `reality-checker` | Defaults to "NEEDS WORK" — ask it whether a plan is actually ready. Useful antidote to your own optimism on timelines |
| `backend-architect` | Designing the next Sampark AI feature or a multi-tenant data model |
| `codebase-onboarding-engineer` | "Explain how retrieval-lab works" — reads source and states only facts |
| `software-architect` | Trade-off decisions (pgvector vs Pinecone, FastAPI vs Laravel for a service) |
| `technical-writer` | Long-form docs; pairs with the `technical-content-writer` skill |
| `test-results-analyzer` | When 35 tests pass but you don't trust them |
| `database-optimizer` | Slow query on the Givni multi-tenant SaaS |
| `security-architect` | Before exposing any demo publicly (threat model, trust boundaries) |
| `evidence-collector` | QA with screenshots — demands proof for every claim |

Skip the iOS/Drupal/WordPress/Feishu/blockchain ones — no hardware or platform
here.

---

## Invoking one

You don't call them by name in prose and hope. They are exposed as a tool:

```
subagent(agent: "code-reviewer", description: "Review sampark diff",
         prompt: "Review the uncommitted diff in 09-projects/sampark-ai.
                  Focus on the SQLite locking and the grounded-reply fallback.
                  Report findings by severity, no style comments.")
```

Rules that make delegation work:

1. **The child starts with zero context.** Paste the paths, the goal, and the
   constraint. "Review my code" gets you a generic essay.
2. **Say what to ignore.** Otherwise a reviewer spends half its output on
   formatting.
3. **Ask for a decision, not a summary.** "Ship it / don't, and why" beats
   "here are 14 observations".
4. **Continue with `sessionID`** for follow-ups — the child remembers its own run.

---

## Adding a subagent

Create `<repo>/.opencode/agents/<name>.md`:

```markdown
---
name: Placement Coach
description: Reviews a job description against Raushan's CV and returns a
  gap list with fix order. Use when a new JD lands.
mode: subagent
---

You are a placement coach for a 3-year Laravel backend developer moving to
LLM application engineering in India.

Given a JD, return:
1. Match score /10 with the three strongest matches quoted from the CV
2. Gap list, ordered by "cheapest to close first"
3. The one project to build next, and the one line to add to the CV

Never invent experience the CV doesn't contain. Never suggest a certificate as
a fix for a missing project.
```

Then a fresh session can delegate to it. Same tuning rule as skills: fix the
definition file, not the output.
