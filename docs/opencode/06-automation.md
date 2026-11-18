# 06 — Automation

`opencode run "<prompt>"` executes a prompt headless and prints the result. That
single feature is what turns skills into scheduled jobs.

```
skills + scripts + `opencode run` + Task Scheduler = work that happens without you
```

---

## Manual run (the normal case)

```powershell
cd C:\xampp\htdocs\learning-playground

opencode run "Use the client-hunter skill. Run today's loop, write placement/marketing-automation/today.md, print the summary. Do not send anything."

opencode run "Use the content-batch skill. Build this week's batch from the most recent project commit and save it under placement/marketing-automation/content/."
```

Both are idempotent: run twice, get the same file for the same day.

---

## Scheduled runs

### Daily marketing loop — 7:00 PM

```powershell
$action = New-ScheduledTaskAction `
  -Execute "opencode" `
  -Argument 'run "Use the client-hunter skill. Run today''s loop, write placement/marketing-automation/today.md, print the summary. Do not send anything."' `
  -WorkingDirectory "C:\xampp\htdocs\learning-playground"

$trigger = New-ScheduledTaskTrigger -Daily -At 7:00PM

Register-ScheduledTask -TaskName "OpenCode-Marketing" -Action $action -Trigger $trigger
```

### Weekly content batch — Sunday 8:00 PM

```powershell
$action = New-ScheduledTaskAction `
  -Execute "opencode" `
  -Argument 'run "Use the content-batch skill. Build this week''s batch from the most recent project commit and save it under placement/marketing-automation/content/."' `
  -WorkingDirectory "C:\xampp\htdocs\learning-playground"

$trigger = New-ScheduledTaskTrigger -Weekly -DaysOfWeek Sunday -At 8:00PM

Register-ScheduledTask -TaskName "OpenCode-Content" -Action $action -Trigger $trigger
```

Check, run now, remove:

```powershell
Get-ScheduledTask -TaskName "OpenCode-*" | Format-Table TaskName, State
Start-ScheduledTask -TaskName "OpenCode-Marketing"
Unregister-ScheduledTask -TaskName "OpenCode-Marketing" -Confirm:$false
```

### Redirect the output to a file

Task Scheduler swallows stdout. To keep a log:

```powershell
$action = New-ScheduledTaskAction -Execute "cmd.exe" `
  -Argument '/c opencode run "Use the client-hunter skill..." >> placement\marketing-automation\run.log 2>&1' `
  -WorkingDirectory "C:\xampp\htdocs\learning-playground"
```

---

## Requirements for unattended runs

A scheduled run has no human to approve a tool call. If it hits a permission
prompt, it **stalls until timeout and produces nothing** — which looks like "the
automation is broken" but isn't. Two fixes:

1. **Narrow permission rules** in `opencode.json` (see
   [05-config-mcp.md](05-config-mcp.md#permissions)) — allow `python` inside
   `placement/marketing-automation`, keep `git` on `ask`.
2. **Test the exact command interactively first**, then schedule it. If it needs
   a prompt when you're watching, it will fail silently when you're not.

---

## Cost

Every scheduled run is a model call. It reads the skill, the CSV, and writes one
file — small, but not free.

| Schedule | Reality |
|---|---|
| Daily 7pm + weekly Sunday | fine; a few minutes a day |
| Hourly | wasteful — leads don't change hourly |
| Triggered by file change | worse; a `today.md` write triggers itself |

Set the schedule to the rate at which the *inputs* change. `leads.csv` changes
when you send messages, which is daily. Content changes weekly. Nothing here
needs to run every 10 minutes.

---

## What automation must not touch

| Never automate | Why |
|---|---|
| Sending WhatsApp / Instagram / LinkedIn DMs | Meta bans the number permanently; a banned number ends the channel |
| Replying to a live client | One wrong line ("ji ₹4,000 final hai") loses the deal — a personal 5-minute reply is your whole edge over agencies |
| Marking a deal `won` | Only confirmed money marks a deal won |
| Inventing leads, numbers, metrics | Confident fabricated output nobody can check is worse than no output |
| Committing or pushing without review | The automation is allowed to write `today.md`; you decide what enters git |

This is why the two skills are written with explicit "never" sections. Those
lines are the difference between an assistant and a liability.

---

## The upgrade path (only after 4 weeks of the manual loop)

1. **n8n:** Google Maps sweep → Sheets/CSV lead capture
2. **n8n:** new row → LLM drafts the message → your approval queue
3. **Postiz API:** publish the Sunday batch on a schedule
4. **FastAPI dashboard:** `daily_followups.py` as an endpoint + a page showing
   sent → replies → demos → closed (copy the Sampark AI structure)

Automate a process you have already run by hand. Automating an unproven process
produces confident output nobody can verify — and hides the real problem, which
is usually that you haven't sent the messages.
