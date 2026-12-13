# Database Schema

MySQL 8.0 database `ai_telecalling` with **12 tables**. All tables use `AUTO_INCREMENT` primary keys and `TIMESTAMP` defaults.

---

## Entity Relationship

```
companies ─┬─ products
            ├─ target_customers
            └─ agent_configs ──── knowledge_entries
                    │
                    ├─ campaigns
                    ├─ calls ─┬─ call_results
                    │         └─ call_transcripts
                    └─ leads
                    
call_block_rules (standalone)
openai_usage (standalone, references calls)
```

---

## Tables

### 1. `companies`
Business information for the agent builder.

| Column | Type | Description |
|---|---|---|
| `id` | INT PK | Auto-increment |
| `name` | VARCHAR(200) | Company name |
| `description` | TEXT | What the company does |
| `website` | VARCHAR(300) | Company website |
| `location` | VARCHAR(200) | HQ location |
| `contact_info` | TEXT | Phone, email, address |
| `created_at` | TIMESTAMP | Record creation |

---

### 2. `products`
Products/services offered by a company.

| Column | Type | Description |
|---|---|---|
| `id` | INT PK | Auto-increment |
| `company_id` | INT FK → companies | Parent company |
| `name` | VARCHAR(200) | Product name |
| `description` | TEXT | Product description |
| `features` | TEXT | Key features |
| `benefits` | TEXT | Customer benefits |
| `pricing` | TEXT | Pricing details |
| `demo_info` | TEXT | Demo/trial info |
| `created_at` | TIMESTAMP | Record creation |

---

### 3. `target_customers`
Who the company wants to call.

| Column | Type | Description |
|---|---|---|
| `id` | INT PK | Auto-increment |
| `company_id` | INT FK → companies | Parent company |
| `industry` | VARCHAR(200) | Target industry |
| `business_size` | VARCHAR(100) | Company size |
| `location` | VARCHAR(200) | Target geography |
| `profile_description` | TEXT | Persona description |
| `created_at` | TIMESTAMP | Record creation |

---

### 4. `agent_configs`
Dynamic agent configurations — the core of the AI telecalling system.

| Column | Type | Description |
|---|---|---|
| `id` | INT PK | Auto-increment |
| `company_id` | INT FK → companies | Parent company |
| `product_id` | INT FK → products | Product being sold |
| `target_customer_id` | INT FK → target_customers | Target persona |
| `name` | VARCHAR(200) | Agent name |
| `language` | VARCHAR(10) | BCP-47 code (default: `en`) |
| `tone` | VARCHAR(100) | Personality (default: `professional`) |
| `opening_script` | TEXT | Call opening |
| `questions` | TEXT | Discovery questions |
| `objection_handling` | TEXT | Objection responses |
| `closing_script` | TEXT | Call closing |
| `rules` | TEXT | Compliance rules |
| `conversation_flow` | TEXT | Step-by-step flow |
| `bland_voice` | VARCHAR(100) | Voice ID (default: `maya`) |
| `is_active` | BOOLEAN | Enabled flag |
| `created_at` | TIMESTAMP | Record creation |

---

### 5. `knowledge_entries`
FAQ, objection handling, and scripts for each agent.

| Column | Type | Description |
|---|---|---|
| `id` | INT PK | Auto-increment |
| `agent_config_id` | INT FK → agent_configs | Parent agent |
| `category` | VARCHAR(50) | `faq`, `objection`, or `script` |
| `question` | TEXT | The question/objection/scenario |
| `answer` | TEXT | The response/talk track |
| `priority` | INT | Display order (higher = first) |

---

### 6. `leads`
People we call.

| Column | Type | Description |
|---|---|---|
| `id` | INT PK | Auto-increment |
| `name` | VARCHAR(100) | Lead name |
| `phone_number` | VARCHAR(30) UNIQUE | Phone (E.164) |
| `email` | VARCHAR(200) | Email address |
| `company_name` | VARCHAR(200) | Company name |
| `source` | VARCHAR(100) | Where lead came from |
| `status` | VARCHAR(30) | `new`, `contacted`, `interested`, `demo_booked`, `not_interested` |
| `language` | VARCHAR(10) | Preferred language |
| `lead_score` | INT | 0-100 qualification score |
| `last_call_id` | INT | Most recent call |
| `dnd` | BOOLEAN | Do Not Disturb flag |
| `dnd_reason` | VARCHAR(200) | Why they opted out |
| `follow_up_date` | VARCHAR(30) | Next follow-up date |
| `notes` | TEXT | Free-form notes |
| `call_count` | INT | Total calls made |
| `last_called_at` | TIMESTAMP | Last call timestamp |
| `created_at` | TIMESTAMP | Record creation |
| `updated_at` | TIMESTAMP | Auto-updated on change |

---

### 7. `campaigns`
Batch calling campaigns.

| Column | Type | Description |
|---|---|---|
| `id` | INT PK | Auto-increment |
| `name` | VARCHAR(200) | Campaign name |
| `agent_config_id` | INT FK → agent_configs | Agent to use |
| `description` | TEXT | Campaign description |
| `phone_list` | JSON | Array of {phone, name} |
| `status` | VARCHAR(30) | `draft`, `running`, `paused`, `completed`, `failed` |
| `language` | VARCHAR(10) | Call language |
| `total_count` | INT | Total leads |
| `completed_count` | INT | Calls made |
| `failed_count` | INT | Failed calls |
| `max_calls_per_day` | INT | Daily cap |
| `max_attempts_per_lead` | INT | Retry limit per lead |
| `delay_between_calls` | INT | Seconds between calls |
| `retry_delay_hours` | INT | Hours before retry |
| `calling_days` | JSON | Array of day abbreviations |
| `calling_hours_start` | VARCHAR(10) | Start time (HH:MM) |
| `calling_hours_end` | VARCHAR(10) | End time (HH:MM) |
| `created_at` | TIMESTAMP | Record creation |
| `updated_at` | TIMESTAMP | Auto-updated on change |

---

### 8. `calls`
Individual call records.

| Column | Type | Description |
|---|---|---|
| `id` | INT PK | Auto-increment |
| `call_id` | VARCHAR(200) UNIQUE | External call ID (Bland.ai) |
| `lead_id` | INT FK → leads | Who was called |
| `agent_config_id` | INT FK → agent_configs | Agent used |
| `campaign_id` | INT FK → campaigns | Campaign (if any) |
| `direction` | VARCHAR(20) | `outbound` or `inbound` |
| `status` | VARCHAR(30) | `queued`, `ringing`, `in-progress`, `completed`, `failed`, `voicemail` |
| `duration_seconds` | INT | Call duration |
| `bland_cost` | FLOAT | Cost from Bland.ai |
| `recording_url` | TEXT | Remote recording URL |
| `recording_local_path` | VARCHAR(500) | Local MP3 path |
| `started_at` | TIMESTAMP | Call start |
| `ended_at` | TIMESTAMP | Call end |
| `created_at` | TIMESTAMP | Record creation |

---

### 9. `call_results`
Structured analysis of completed calls.

| Column | Type | Description |
|---|---|---|
| `id` | INT PK | Auto-increment |
| `call_id` | VARCHAR(200) FK → calls | Parent call |
| `lead_status` | VARCHAR(50) | Outcome: `demo_booked`, `interested`, `not_interested`, `callback_requested`, `dnd` |
| `interest_level` | VARCHAR(20) | `high`, `medium`, `low` |
| `sentiment` | VARCHAR(20) | `positive`, `neutral`, `negative` |
| `pain_points` | JSON | Array of identified pain points |
| `current_solution` | VARCHAR(300) | What they're using now |
| `budget` | VARCHAR(200) | Budget information |
| `decision_maker` | BOOLEAN | Is the lead a decision maker |
| `demo_requested` | BOOLEAN | Did they ask for a demo |
| `callback_required` | BOOLEAN | Do they want a callback |
| `lead_score` | INT | 0-100 score |
| `summary` | TEXT | Call summary |
| `key_points` | JSON | Array of key discussion points |
| `state_history` | JSON | Array of state transitions with timestamps |
| `created_at` | TIMESTAMP | Record creation |

---

### 10. `call_transcripts`
Full conversation transcripts.

| Column | Type | Description |
|---|---|---|
| `id` | INT PK | Auto-increment |
| `call_id` | VARCHAR(200) FK → calls | Parent call |
| `transcript` | LONGTEXT | Full conversation text |
| `created_at` | TIMESTAMP | Record creation |

---

### 11. `call_block_rules`
Rules for blocking specific numbers or patterns.

| Column | Type | Description |
|---|---|---|
| `id` | INT PK | Auto-increment |
| `rule_type` | VARCHAR(50) | `dnd_list`, `time_window`, `frequency_cap` |
| `value` | VARCHAR(500) | Phone number, pattern, or rule value |
| `reason` | VARCHAR(300) | Why this rule exists |
| `is_active` | BOOLEAN | Enabled flag |
| `created_at` | TIMESTAMP | Record creation |

---

### 12. `openai_usage`
Token usage and cost tracking for every OpenAI API call.

| Column | Type | Description |
|---|---|---|
| `id` | INT PK | Auto-increment |
| `call_id` | VARCHAR(200) | Associated call (if any) |
| `model` | VARCHAR(50) | Model used (e.g., `gpt-4o`) |
| `prompt_tokens` | INT | Input tokens |
| `completion_tokens` | INT | Output tokens |
| `total_tokens` | INT | Total tokens |
| `estimated_cost` | FLOAT | Cost in USD |
| `purpose` | VARCHAR(100) | `conversation`, `analysis`, `auto_generate` |
| `created_at` | TIMESTAMP | Record creation |

---

## Key Queries

**Today's cost:**
```sql
SELECT COALESCE(SUM(estimated_cost), 0) FROM openai_usage
WHERE DATE(created_at) = CURDATE();
```

**Leads by status:**
```sql
SELECT status, COUNT(*) as cnt FROM leads GROUP BY status;
```

**Calls by agent:**
```sql
SELECT a.name, COUNT(*) as calls, 
       SUM(CASE WHEN cr.lead_status = 'demo_booked' THEN 1 ELSE 0 END) as demos
FROM calls c
JOIN agent_configs a ON c.agent_config_id = a.id
LEFT JOIN call_results cr ON c.call_id = cr.call_id
GROUP BY a.id;
```

**Campaign progress:**
```sql
SELECT name, status, completed_count, failed_count,
       (completed_count + failed_count) as total_attempted,
       JSON_LENGTH(phone_list) as total_leads
FROM campaigns;
```

---

## File Reference

- **Schema definition:** `app/services/database.py:27-120`
- **All helper functions:** `app/services/database.py:121-850`
- **Connection pool:** `app/services/database.py:122-135`
