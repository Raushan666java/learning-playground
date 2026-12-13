# Daily marketing checklist — run this once per day (20 minutes)

Run from `placement/marketing-automation`:

```powershell
# 1. What do I do today? (prints new contacts + follow-ups + messages)
python daily_followups.py

# 2. Add the leads found on Google Maps (a few per day)
python add_lead.py --name "Fit Zone" --type gym --phone 9876543210 --note "no website"

# 3. One proposal, filled for you
python proposal.py --client "Client Name" --package site --price 8000
```

Then:
- [ ] Send every message the script printed (paste, 1:1, from your own number)
- [ ] Update `stage` and `last_contact` for those leads in `leads.csv`
- [ ] Add 5–10 new leads (Google Maps: no website = lead)
- [ ] Send one Truelancer/Upwork proposal
- [ ] Log: messages sent / replies / demos / closed

## Schedule it (Windows Task Scheduler) — so you never "forget"

Run once, in PowerShell as your user:

```powershell
$action = New-ScheduledTaskAction -Execute "python" `
  -Argument "daily_followups.py > today.txt" `
  -WorkingDirectory "C:\xampp\htdocs\learning-playground\placement\marketing-automation"
$trigger = New-ScheduledTaskTrigger -Daily -At 7:00PM
Register-ScheduledTask -TaskName "Marketing-Autopilot" -Action $action -Trigger $trigger
```

Every evening at 7pm your to-do list lands in `today.txt`. Reminder, not autopilot
of sending — you still press send.

## Weekly (Sunday, 2 hours)

- Write ONE post from the week's work → slice into LinkedIn / Medium / status / thread
- Schedule the week with Postiz (self-hosted) or Buffer free
- 15-min review: messages sent, reply rate, one change for next week
