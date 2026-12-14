# Scheduled agent — what OpenCode can and cannot automate

## The honest split

| Task | Automatable by an OpenCode agent? | Why |
|---|---|---|
| Read leads, decide who to message | **yes, fully** | deterministic script + skill rules |
| Write the message / proposal / content | **yes, fully** | templates + skill instructions |
| Sweep a category list into new leads | **mostly** | can draft rows; you paste numbers in (it must not invent phones) |
| Write `today.md`, update stage columns | **yes** | file writes |
| Deploy the landing page | **yes** | ssh/scp/docker via shell |
| Send WhatsApp / Instagram / LinkedIn messages | **no** | platform ban risk + no authenticated account for the agent |
| Reply to a live client | **no, by design** | a wrong reply costs the deal; your 5-minute personal answer is the advantage |
| Guarantee clients | **no** | nothing guarantees demand |

So the automation covers everything up to "press send". That is 90% of the
time cost, and it is the part people quit over.

## Skills installed (project scope)

```
.opencode/skills/client-hunter/SKILL.md   # daily leads → messages + proposals
.opencode/skills/content-batch/SKILL.md   # one piece of work → 4 posts
```

Both are auto-discovered from the repo root. In a session just say
"run my marketing" or mention `@client-hunter`.

## Manual trigger (normal use)

```powershell
cd C:\xampp\htdocs\learning-playground
opencode run "Use the client-hunter skill. Run today's loop, write placement/marketing-automation/today.md, print the summary. Do not send anything."
```

## Daily scheduled run (Windows Task Scheduler)

```powershell
$action = New-ScheduledTaskAction `
  -Execute "opencode" `
  -Argument 'run "Use the client-hunter skill. Run today''s loop, write placement/marketing-automation/today.md, print the summary. Do not send anything."' `
  -WorkingDirectory "C:\xampp\htdocs\learning-playground"

$trigger = New-ScheduledTaskTrigger -Daily -At 7:00PM
Register-ScheduledTask -TaskName "OpenCode-Marketing" -Action $action -Trigger $trigger
```

Every evening at 7pm `today.md` is regenerated with the day's messages and
follow-ups. You open it, paste, send.

If the scheduled run stalls on a permission prompt, allow the specific file and
shell actions in `opencode.json` (permissions rules: `{action, resource,
effect}`) — see <https://opencode.ai/docs/config>. Do not blanket-allow
everything; allow `python` inside `placement/marketing-automation` only.

## Weekly scheduled run (content)

```powershell
$action = New-ScheduledTaskAction `
  -Execute "opencode" `
  -Argument 'run "Use the content-batch skill. Build this week''s batch from the most recent project commit and save it under placement/marketing-automation/content/."' `
  -WorkingDirectory "C:\xampp\htdocs\learning-playground"
$trigger = New-ScheduledTaskTrigger -Weekly -DaysOfWeek Sunday -At 8:00PM
Register-ScheduledTask -TaskName "OpenCode-Content" -Action $action -Trigger $trigger
```

## Costs and safety

- Each scheduled run is a model call — a few minutes and a small token cost.
  Daily + weekly is fine; hourly is wasteful.
- The skills are written to never send, never invent contacts, and never mark a
  deal `won` without your confirmation.
- Review the first three scheduled outputs before trusting it. If a draft is
  wrong, fix the skill file (that is the tuning surface), not the output.
- Keep `leads.csv` in git. Free backup, and `git diff` shows exactly what the
  automation changed each day.

## What to add only after 4 weeks

1. n8n: Google Maps → Sheets capture (semi-automatic lead entry)
2. Postiz API: publish the Sunday batch on a schedule
3. `daily_followups.py` → FastAPI endpoint + simple dashboard page (you have
   the Sampark AI pattern to copy)

Automate a process you have already run by hand. Automating a process you have
not run just produces confident output nobody can check.
