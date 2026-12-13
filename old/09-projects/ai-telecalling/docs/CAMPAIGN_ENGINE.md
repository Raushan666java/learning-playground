# Campaign Engine

The campaign engine manages batch outbound calling campaigns. It handles scheduling, blocking rules, DND compliance, and automatic retry logic.

---

## Campaign Lifecycle

```
Draft → Running → Paused → Running (resume)
                  ↓
              Completed
                  ↓
              Failed (on error)
```

### States

| State | Description |
|---|---|
| `draft` | Campaign created but not started |
| `running` | Actively making calls |
| `paused` | Temporarily stopped (can resume) |
| `completed` | All leads processed |
| `failed` | Fatal error during execution |

---

## Campaign Configuration

```json
{
  "name": "Q3 Enterprise Outreach",
  "agent_config_id": 1,
  "phone_list": [
    {"phone": "+919876543210", "name": "Priya"},
    {"phone": "+919876543211", "name": "Rahul"}
  ],
  "max_calls_per_day": 100,
  "max_attempts_per_lead": 3,
  "delay_between_calls": 5,
  "calling_days": ["mon", "tue", "wed", "thu", "fri"],
  "calling_hours_start": "10:00",
  "calling_hours_end": "18:00",
  "retry_delay_hours": 24,
  "language": "en"
}
```

---

## Campaign Runner

The campaign runner executes in a **FastAPI BackgroundTask**. For each lead in the phone list:

### Step 1: Check Pause/Stop
```python
if not _active[cid]:
    break  # Campaign was paused
```

### Step 2: Check Budget
```python
today_cost = await database.get_today_cost()
if today_cost >= settings.DAILY_BUDGET_LIMIT:
    _active[cid] = False
    await database.update_campaign(cid, status="paused")
    break
```

### Step 3: Check Calling Hours
```python
if not _is_within_calling_hours(c):
    # Outside allowed calling window
    # Pause until next window
    _active[cid] = False
    await database.update_campaign(cid, status="paused")
    break
```

**Calling hours check:**
- Current day must be in `calling_days`
- Current time must be between `calling_hours_start` and `calling_hours_end`

### Step 4: Check Daily Limit
```python
if completed >= c.get("max_calls_per_day", 1000):
    break  # Hit daily cap
```

### Step 5: Check Lead Block Rules
```python
if lead and _should_skip_lead(lead, c):
    continue  # Skip this lead
```

**Skip conditions:**
- Lead has `dnd = true`
- Lead's `call_count >= max_attempts_per_lead`

### Step 6: Make Call
```python
result = await bland_provider.make_call(
    phone_number=phone,
    task=task_prompt,
    voice=agent.get("bland_voice", "maya"),
    language=c.get("language", "en"),
    metadata={"campaign_id": cid, "agent_config_id": c["agent_config_id"],
               "lead_id": lead_id, "entry_index": i},
    transfer_to=settings.COMPANY_PHONE,
)
```

### Step 7: Record & Wait
```python
await database.insert_call(call_id, lead_id, c["agent_config_id"],
                            "outbound", campaign_id=cid)
completed += 1
await database.update_campaign(cid, completed_count=completed)
await asyncio.sleep(delay)  # delay_between_calls seconds
```

---

## Blocking Rules

### DND (Do Not Disturb)
Leads marked as `dnd = true` are automatically skipped. DND can be set:
- Via `PUT /api/leads/{phone}` with `{"dnd": true}`
- By the agent during a call (tool: `end_call` with outcome `dnd`)
- Via CSV import with a `dnd` column

### Frequency Cap
`max_attempts_per_lead` limits how many times a lead can be called across all campaigns. Default: 3.

### Time Window
`calling_days` + `calling_hours_start/end` restrict when calls are made. The runner pauses automatically outside these windows.

### Budget Guard
Campaigns pause when `DAILY_BUDGET_LIMIT` is reached, regardless of remaining leads.

---

## Lead Lifecycle During Campaign

```
new → contacted → interested → demo_booked
                 → not_interested
                 → callback_requested → contacted (retry)
```

**Auto-update from call results:**
- `demo_requested = true` → lead status = `demo_booked`
- `interest_level = high` → lead status = `interested`
- `interest_level = low` → lead status = `not_interested`
- `callback_required = true` → lead status = `contacted` (for retry)

---

## Pause/Resume Behavior

**Pause:**
- Sets `_active[cid] = False`
- Current call finishes naturally
- Runner breaks out of the loop
- Campaign status → `paused`

**Resume:**
- Sets `_active[cid] = True`
- Launches new background task
- Runner continues from where it left off (uses `completed_count`)

---

## File Reference

- **Campaign routes:** `app/routes/campaigns.py`
- **Campaign runner:** `app/routes/campaigns.py:101-185`
- **Calling hours check:** `app/routes/campaigns.py:78-90`
- **Lead skip logic:** `app/routes/campaigns.py:93-98`
- **DB operations:** `app/services/database.py` → `insert_campaign()`, `update_campaign()`, `get_campaign()`
