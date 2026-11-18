# OpenCode setup — documentation

Everything OpenCode can do on this machine, documented from the actual files on
disk — not from memory. Written 2026-11-18.

## Read in this order

| # | Doc | Answers |
|---|---|---|
| 1 | [01-inventory.md](01-inventory.md) | What is installed, where, and what loads from where |
| 2 | [02-skills.md](02-skills.md) | The 4 project skills + 65 global skills, and how to write a new one |
| 3 | [03-commands.md](03-commands.md) | `/learning` and the 64 gstack slash commands |
| 4 | [04-subagents.md](04-subagents.md) | The 78 subagent definitions and when to use each |
| 5 | [05-config-mcp.md](05-config-mcp.md) | `opencode.json`, `opencode.jsonc`, MCP servers, secrets |
| 6 | [06-automation.md](06-automation.md) | Headless `opencode run`, Task Scheduler, permissions |
| 7 | [07-troubleshooting.md](07-troubleshooting.md) | The problems this exact setup actually has |

## The setup in 60 seconds

Three layers load into every session:

```
1. GLOBAL      C:\Users\hiii\.config\opencode\
                 opencode.json      → MCP server (gbrain)
                 skills\            → 65 gstack skills
                 commands\          → 64 gstack slash commands
                              ↓
2. PROJECT     C:\xampp\htdocs\learning-playground\
                 AGENTS.md          → auto-loaded context (122 lines)
                 opencode.json      → instructions + cross-repo reference
                 opencode.jsonc     → skills path
                 .opencode\skills\  → 4 project skills (mentor, client-hunter,
                                      content-batch, technical-content-writer)
                 .opencode\command\ → /learning
                              ↓
3. THEORY REPO C:\xampp\htdocs\ai-engineering-journey\
                 .opencode\agents\  → 78 subagent role definitions
```

What that buys you, concretely:

- **`/learning`** → Socratic teaching session, logs to tracker and journals
- **`@mentor`** → same thing without the slash command
- **`client-hunter`** → turns `leads.csv` into today's sendable messages
- **`content-batch`** → one piece of real work into 4 channel posts
- **`technical-content-writer`** → verified, non-slop technical writing
- **78 subagents** → `code-reviewer`, `backend-architect`, `security-architect`...
- **`/review`, `/ship`, `/qa`, `/cso`** etc → the gstack engineering suite
- **`opencode run "..."`** → the same skills, headless, on a schedule

## Two gaps worth knowing up front

1. **No plugins installed anywhere.** `@opencode-ai/plugin` is a dependency in
   both `.opencode/package.json` files, but there is no `plugin/` directory and
   no plugin is registered. Nothing is hooking tool calls or mutating prompts.
2. **No project-level MCP server.** The only MCP server is the global `gbrain`
   entry, and its tools are not currently surfacing in the tool catalog. See
   [05-config-mcp.md](05-config-mcp.md#gbrain-configured-but-not-surfacing).

## Regenerate this documentation

The inventory is a set of PowerShell reads. To re-verify after changing
anything:

```powershell
# global
Get-Content "$env:USERPROFILE\.config\opencode\opencode.json" -Raw
(Get-ChildItem "$env:USERPROFILE\.config\opencode\skills" -Directory).Count      # 65
(Get-ChildItem "$env:USERPROFILE\.config\opencode\commands" -File).Count         # 64

# project
Get-Content .\opencode.json -Raw
Get-Content .\opencode.jsonc -Raw
(Get-ChildItem .\.opencode\skills -Directory).Count                               # 4
(Get-ChildItem ..\ai-engineering-journey\.opencode\agents -File).Count           # 78
```

If a number changes, update the table in
[01-inventory.md](01-inventory.md) — that file is the single source of truth.
