# 05 — Config and MCP

Three config files control everything. Two are in the repo, one is global.

| File | Scope | Contents |
|---|---|---|
| `C:\Users\hiii\.config\opencode\opencode.json` | every session | one MCP server (`gbrain`) |
| `C:\Users\hiii\.config\opencode\service.json` | local server | a password |
| `learning-playground\opencode.json` | this repo | `instructions` + `references` |
| `learning-playground\opencode.jsonc` | this repo | `skills` path |

Everything else is defaults.

---

## `learning-playground\opencode.json`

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

**`instructions`** — files injected into every session's context, in order.
Currently that's ~3 files including the master revision notes, which grow as you
learn. That has a cost: every session pays those tokens before you ask anything.

Practical consequence: keep the revision notes **summary-shaped** (one-liners per
lesson, not transcripts), or move the full text into `journals/` and inject only
an index. `AGENTS.md` at 122 lines is fine; a 5,000-line revision log is not.

**`references`** — a named pointer to another repo, so the agent knows the theory
repo exists and what it's for. It does not clone or index anything.

---

## `learning-playground\opencode.jsonc`

```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "skills": ["./.opencode/skills"]
}
```

Registers the project skill directory. `.jsonc` is used because it allows
comments; both `.json` and `.jsonc` are read, so keep `skills` in exactly one of
them to avoid ambiguity.

If you add a second skill directory, append it to this array rather than nesting
folders — nesting one level deeper stops discovery.

---

## Global `opencode.json` — the MCP server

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

`type: "local"` means OpenCode spawns the command as a child process and speaks
MCP over stdio.

### gbrain: configured but not surfacing

The entry is valid and `enabled: true`, yet the gbrain memory tools do **not**
appear in this session's tool catalog. Treat gbrain as unavailable until you see
`context_pack` / `recall` / `remember` listed. Do not plan work that depends on
it.

To diagnose, in order:

1. Does the CLI path exist?
   ```powershell
   Test-Path "C:\Users\hiii\AppData\Roaming\npm\node_modules\bun\bin\bun.exe"
   Test-Path "C:\Users\hiii\gbrain\src\cli.ts"
   ```
2. Does it start on its own?
   ```powershell
   & "C:\Users\hiii\AppData\Roaming\npm\node_modules\bun\bin\bun.exe" `
     "C:\Users\hiii\gbrain\src\cli.ts" serve --surface starter --advertise verbs
   ```
   If it errors, fix that first — OpenCode is only the messenger.
3. Restart the OpenCode background server (`--standalone` runs a private one),
   then open a fresh session.

**Cheap improvement:** the `command` array hardcodes the bun path. If npm or bun
upgrades relocate it, the server silently dies. `"command": ["bun", "run", ...]`
(or `bunx`) is more durable, since it resolves from `PATH`.

---

## Secrets

`service.json` contains the local server password:

```json
{ "password": "<32 characters>" }
```

Rules:

- It lives in your user profile, **outside** both git repos. Keep it that way.
- Never paste it into a chat, a commit, an issue, or a screenshot.
- If it ever leaks: stop OpenCode, regenerate that file, restart. Nothing else
  depends on the old value.

---

## Not configured (and how to add it if you need it)

### Permissions

There are no permission rules anywhere, so behaviour is the V2 default: **allow
everything, ask only before reading `*.env`**. That's why nothing prompts today —
and exactly why an unattended run can do more than you meant it to.

For scheduled runs, add an ordered `permissions` array (V2 field name; V1 used
`permission` / `bash` / `task`):

```jsonc
{
  "permissions": [
    { "action": "shell", "resource": "*", "effect": "ask" },
    { "action": "shell", "resource": "python *", "effect": "allow" },
    { "action": "shell", "resource": "git status *", "effect": "allow" },
    { "action": "shell", "resource": "git diff *", "effect": "allow" },
    { "action": "shell", "resource": "git push *", "effect": "deny" },
    { "action": "read", "resource": "*", "effect": "allow" },
    { "action": "edit", "resource": "*.env", "effect": "deny" }
  ]
}
```

Rules to remember:

- Three fields only: `action`, `resource`, `effect` (`allow` / `deny` / `ask`)
- **Last matching rule wins**, so broad rule first, exceptions after
- Wildcards: `*` = any characters including `/`, `?` = one character; patterns
  match the whole path, backslashes normalize to `/`, Windows is case-insensitive
- A shell pattern ending in ` *` also matches the bare command
  (`git status *` covers `git status`)
- No match → `ask`
- If any resource in an operation is denied, the whole operation is denied

So the block above means: ask before any shell command, but allow `python`,
block `git push`, and never let an edit touch a `.env`.

### A pinned model

No `model` key, so the client's selection wins. To pin per repo:

```json
{ "model": "provider/model-id" }
```

Look the exact ID up rather than guessing — a wrong ID fails at session start.

### A formatter / linter hook

No plugins, so nothing runs after edits. If you want `ruff` or `php-cs-fixer`
applied automatically, that's a plugin in `.opencode/plugin/`, not a config key.

### Project MCP servers

None. If you later want a filesystem or browser MCP server, add it to the
project `opencode.json` under `mcp` so it travels with the repo.
