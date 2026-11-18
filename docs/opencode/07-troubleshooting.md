# 07 — Troubleshooting this exact setup

Problems that have actually occurred here, with the fix. Nothing speculative.

---

## 1. Non-ASCII text looks like garbage in PowerShell output

**Symptom:** you print a skill file and see `Teaching �+' grading`, `₹60 LPA`
becomes `?,160 LPA`, `—` becomes `�?"`.

**The files are fine.** Verified: `mentor/SKILL.md` is 2,770 bytes of valid
UTF-8 with no replacement characters. The corruption is the PowerShell console
codepage on output, not the file.

**Use instead:**

```powershell
$env:PYTHONIOENCODING="utf-8"; python -X utf8 -c "print(open('.opencode/skills/mentor/SKILL.md',encoding='utf-8').read()[:400])"
```

or just open the file with a file viewer/editor. Never "fix" a file because the
console showed mojibake — you'll corrupt what was already correct.

---

## 2. `git push` reports exit code 1 but the push worked

**Symptom:** every push ends with `Exit code: 1`.

**It succeeded.** Git writes progress to stderr, and the shell wrapper reports
stderr as failure. The real check is the last line:

```
ebb973a..fc23b89  main -> main
```

`old..new main -> main` means the remote moved. If you see
`Everything up-to-date`, there was nothing to send. If you see `rejected`, that's
a real failure (pull/rebase first).

---

## 3. `.opencode/package.json` is gitignored

`.opencode/.gitignore`:

```
node_modules
package.json
package-lock.json
bun.lock
```

**Consequence:** a fresh clone has the skills (they're tracked) but no
`package.json`, so `@opencode-ai/plugin` must be reinstalled before any plugin
can work. Skills and commands don't need it — only plugins do.

**Also:** the two repos disagree on the version:

| Repo | `@opencode-ai/plugin` |
|---|---|
| learning-playground | `1.18.33` |
| ai-engineering-journey | `1.18.3` |

Nothing breaks today (no plugins exist). If you add one, align both to
`opencode --version` and stop gitignoring `package.json`.

---

## 4. A new skill doesn't appear

Check in this order — it is almost always #1 or #2:

1. **Frontmatter** — `---` on line 1, `name:` and `description:`, closing `---`.
   A missing `description` makes the skill invisible.
2. **Location** — must be `.opencode/skills/<id>/SKILL.md`. A folder deeper than
   one level stops discovery.
3. **Registration** — the directory must be listed in `opencode.jsonc`
   (`"skills": ["./.opencode/skills"]`).
4. **Stale session** — the skill list is read at session start. Start a new
   session.

Verify without guessing:

```powershell
opencode run "list the skills you can see with a one-line description of each"
```

---

## 5. A gstack edit disappears

**Symptom:** you edit `commands/gstack-review.md`, run `gstack` upgrade, and the
change is gone.

The file's second line says it:

```
<!-- gstack-managed command (./setup --host opencode): edits are overwritten -->
```

Edit the skill (`skills/gstack-review/SKILL.md`), never the command wrapper.

---

## 6. gbrain tools don't exist even though the config is valid

Configured in the global `opencode.json`, `enabled: true`, but `context_pack` /
`recall` / `remember` are absent from the tool list.

Do not build work on top of it until the tools appear. Diagnose by running the
server command by hand (exact command in
[05-config-mcp.md](05-config-mcp.md#gbrain-configured-but-not-surfacing)).
Most likely causes, in order: bun path moved after an upgrade, gbrain CLI errors
on start, or the OpenCode background server started before the config was
written.

---

## 7. A scheduled `opencode run` produces nothing

Three causes, all common:

1. **Permission prompt with no human** — stalls, times out, exits. Fix with
   narrow permission rules, or run the exact command interactively first.
2. **Working directory** — Task Scheduler defaults to `System32`.
   `-WorkingDirectory` is not optional.
3. **`opencode` not on `PATH` for the scheduled user** — use the absolute path
   from `where.exe opencode` in `-Execute`.

Check with:

```powershell
Get-ScheduledTaskInfo -TaskName "OpenCode-Marketing" | Format-List LastRunTime, LastTaskResult
```

`LastTaskResult` 0 means clean; `0x1` is a generic app failure (almost always #1).

---

## 8. Two config files set the same key

Both `opencode.json` and `opencode.jsonc` are read in this repo. Today they
don't collide (`instructions`/`references` vs `skills`). If you add `skills` to
`opencode.json` as well, behaviour depends on merge order — keep each key in
exactly one file.

---

## 9. Skills that will disappoint if you try them

| Skill | Why it won't work here |
|---|---|
| `gstack-ios-qa` / `-ios-fix` / `-ios-sync` / `-ios-clean` | needs a physical iPhone/iPad over USB |
| `gstack-open-gstack-browser`, `-browse`, `-scrape` | need a browser session/extension set up |
| `gstack-ubicloud` | needs Ubicloud credentials and quota |
| `gstack-benchmark-models` | needs Codex CLI + Gemini + OpenRouter keys |
| `gstack-codex`, `gstack-claude-code` | need those CLIs installed and authenticated |
| `gstack-qa`, `gstack-land-and-deploy` | need a running app and a deploy target |

That's not a defect — the suite is broad and your setup uses a slice of it. The
honest shortlist for this repo is in
[03-commands.md](03-commands.md#the-eleven-worth-knowing-for-your-work).

---

## 10. The real failure mode: no output file

`client-hunter` and `content-batch` both write into
`placement/marketing-automation/`. If a run finishes with a chat summary but no
file, check:

```powershell
Get-ChildItem placement\marketing-automation -Filter *.md
Get-ChildItem placement\marketing-automation\content -Recurse -ErrorAction SilentlyContinue |
  Select-Object -First 20 FullName
```

A summary with no file means the skill's "Write `<path>`" step was skipped — fix
the skill's workflow numbering, not the chat.
