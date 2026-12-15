# 01 — Inventory: what is actually installed

Verified by reading the filesystem on 2026-11-18. Every path here is real and
every count was produced by `Get-ChildItem`, not estimated.

---

## Layer 1 — Global config

**Path:** `C:\Users\hiii\.config\opencode\`

| File / dir | Contents |
|---|---|
| `opencode.json` | `$schema` + a single `mcp.gbrain` entry. Nothing else — no model, no theme, no permissions, no plugins |
| `service.json` | `{ "password": "<32-char secret>" }` — the local background server's password |
| `skills\` | **65 directories**: `gstack` (router) + 64 `gstack-*` |
| `commands\` | **64 files**: all `gstack-*.md` |

There is **no global `AGENTS.md`** and **no global `plugin\` directory**.

### `opencode.json` (global, complete)

```json
{
  "$schema": "https://opencode.ai/config.json",
  "mcp": {
    "gbrain": {
      "type": "local",
      "command": [
        "C:\\Users\\hiii\\AppData\\Roaming\\npm\\node_modules\\bun\\bin\\bun.exe",
        "C:\\Users\\hiii\\gbrain\\src\\cli.ts",
        "serve",
        "--surface",
        "starter",
        "--advertise",
        "verbs"
      ],
      "enabled": true
    }
  }
}
```

That is the whole global configuration. Everything else about how sessions
behave comes from the two project repos.

---

## Layer 2 — `learning-playground` (the working repo)

**Path:** `C:\xampp\htdocs\learning-playground\`

| Path | Lines / count | Role |
|---|---|---|
| `AGENTS.md` | 122 lines, 6.5 KB | Auto-loaded context: two-repo universe, owner profile, current progress, shell quirks |
| `opencode.json` | 3 instruction files + 1 reference | Loads extra context, declares the theory repo |
| `opencode.jsonc` | 1 key | Points skills at `./.opencode/skills` |
| `.opencode\skills\` | **4** | `mentor`, `client-hunter`, `content-batch`, `technical-content-writer` |
| `.opencode\command\` | **1** | `learning.md` → the `/learning` command |
| `.opencode\package.json` | — | `@opencode-ai/plugin@1.18.33` (declared, unused) |
| `.opencode\.gitignore` | — | ignores `node_modules`, `package.json`, `package-lock.json`, `bun.lock` |
| `.opencode\node_modules\` | — | installed, gitignored |

### `opencode.json` (project, complete)

```json
{
  "$schema": "https://opencode.ai/config.json",
  "instructions": [
    "AGENTS.md",
    "journals/revision-notes-MASTER-ALL-SESSIONS.md",
    "placement/END-TO-END-PLACEMENT-PLAN.md"
  ],
  "references": {
    "journey": {
      "repository": "Raushan666java/ai-engineering-journey",
      "description": "The 24-module AI Engineering theory course. Use for chapter content, module context, and theory references."
    }
  }
}
```

So a session in this repo starts with four pieces of context before you type
anything: `AGENTS.md`, the master revision notes, the placement plan, and a
pointer to the theory repo.

### `opencode.jsonc` (project, complete)

```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "skills": ["./.opencode/skills"]
}
```

`.jsonc` allows comments and is the file that actually registers the project
skill directory.

### Skills present

```
.opencode\skills\
├── client-hunter\SKILL.md                     95 lines
├── content-batch\SKILL.md                     49 lines
├── mentor\SKILL.md                            49 lines
└── technical-content-writer\
    ├── SKILL.md                              162 lines
    └── references\
        ├── anti-slop.md
        ├── google-style.md
        ├── quality-gates.md
        ├── structures.md
        └── verification.md
```

### Plugin version mismatch (real, low impact)

| Repo | `@opencode-ai/plugin` |
|---|---|
| learning-playground | `1.18.33` |
| ai-engineering-journey | `1.18.3` |

Neither is used by any plugin, so nothing breaks — but if you ever add a plugin,
align both to the CLI version first (`opencode --version`).

---

## Layer 3 — `ai-engineering-journey` (the theory repo)

**Path:** `C:\xampp\htdocs\ai-engineering-journey\`

| Path | Count | Role |
|---|---|---|
| `.opencode\agents\` | **78** `.md` files | Subagent role definitions, one per specialty |
| `.opencode\package.json` | — | `@opencode-ai/plugin@1.18.3` (declared, unused) |
| `.opencode\node_modules\` | — | installed, gitignored |

Those 78 files are what the subagent tool exposes in this session — e.g.
`code-reviewer`, `backend-architect`, `security-architect`,
`codebase-onboarding-engineer`, `technical-writer`, `test-results-analyzer`.
See [04-subagents.md](04-subagents.md).

No `skills\`, no `command\`, no `plugin\` in this repo.

---

## What is NOT configured (so you stop looking for it)

| Not present | Consequence |
|---|---|
| Custom model / provider config | Sessions use whatever model the client picks |
| `permission` rules | Every tool call is prompted per the default policy |
| Plugin hooks (`tool.execute.before`, etc.) | No automatic linting/guarding on tool calls |
| Project MCP servers | Only the global `gbrain` entry exists |
| Themes / keybinds / formatter config | Client defaults |
| Global `AGENTS.md` | Context is per-repo only |

The upside of this thin setup: nothing fails mysteriously. If something behaves
oddly, it is almost always one of the seven issues in
[07-troubleshooting.md](07-troubleshooting.md).
