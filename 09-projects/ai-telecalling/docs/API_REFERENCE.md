# API Reference

All endpoints are served from `http://localhost:8000`. HTML pages return server-rendered HTML. API endpoints return JSON.

---

## Health & Info

### `GET /api/health`
Health check — database, Bland.ai, OpenAI status.

**Response:**
```json
{
  "status": "ok",
  "database": "mysql",
  "bland": true,
  "openai": true
}
```

### `GET /`
Welcome page with API links.

### `GET /docs`
Swagger UI (auto-generated from OpenAPI schema).

---

## Companies

### `POST /api/companies`
Create a company.

**Request:**
```json
{
  "name": "AI Academy",
  "description": "Online platform for AI/ML education",
  "website": "https://aiacademy.in",
  "location": "Bangalore, India",
  "contact_info": "sales@aiacademy.in"
}
```

**Response:** `{"id": 1, "status": "created"}`

### `GET /api/companies`
List all companies.

### `GET /api/companies/{id}`
Get company by ID.

---

## Products

### `POST /api/products`
Create a product for a company.

**Request:**
```json
{
  "company_id": 1,
  "name": "Enterprise Plan",
  "description": "Team learning platform",
  "features": "AI analytics, custom courses, API",
  "benefits": "50% faster onboarding",
  "pricing": "₹500/user/month",
  "demo_info": "Free 14-day trial"
}
```

**Response:** `{"id": 1, "status": "created"}`

### `GET /api/products`
List all products (optional `?company_id=1` filter).

---

## Target Customers

### `POST /api/targets`
Define a target customer profile.

**Request:**
```json
{
  "company_id": 1,
  "industry": "Technology",
  "business_size": "50-500 employees",
  "location": "India",
  "profile_description": "CTOs and Engineering Managers"
}
```

**Response:** `{"id": 1, "status": "created"}`

### `GET /api/targets`
List all target customer profiles.

---

## Agent Configs

### `POST /api/agents`
Create an agent config manually.

**Request:**
```json
{
  "company_id": 1,
  "product_id": 1,
  "target_customer_id": 1,
  "name": "Enterprise Outreach Agent",
  "language": "en",
  "tone": "consultative",
  "opening_script": "Hello! I'm calling from AI Academy...",
  "questions": "How are you approaching AI upskilling?",
  "objection_handling": "Too expensive: ROI within 3 months",
  "closing_script": "Thank you! I'll send a summary.",
  "rules": "Never make false claims",
  "conversation_flow": "1. Greet 2. Discover 3. Qualify 4. Book",
  "bland_voice": "maya"
}
```

**Response:** `{"id": 1, "status": "created"}`

### `POST /api/auto-generate/{company_id}`
Auto-generate an agent from company + product + target.

**Response:**
```json
{
  "agent_config_id": 1,
  "status": "generated",
  "knowledge_entries_added": 5
}
```

### `GET /api/agents`
List all agent configs.

### `GET /api/agents/{id}`
Get agent config with stats (total calls, completed, demos, transfers).

---

## Knowledge Base

### `POST /api/knowledge`
Add a knowledge entry.

**Request:**
```json
{
  "agent_config_id": 1,
  "category": "faq",
  "question": "What makes you different?",
  "answer": "We focus exclusively on AI/ML...",
  "priority": 1
}
```

**Response:** `{"id": 1, "status": "created"}`

### `GET /api/knowledge`
List knowledge entries (optional `?agent_config_id=1` filter).

---

## Chat

### `POST /api/chat`
Send a message to an agent (simulates a conversation turn).

**Request:**
```json
{
  "agent_config_id": 1,
  "message": "Hello! I'm calling from AI Academy about our Enterprise plan.",
  "lead_name": "Priya",
  "phone_number": "+919876543210"
}
```

**Response:**
```json
{
  "reply": "Hello! I'd be happy to learn more about your team's needs...",
  "state": "INTRODUCTION",
  "state_history": ["CALL_STARTED", "INTRODUCTION"],
  "tools_called": [
    {
      "tool": "transition_state",
      "args": {"new_state": "INTRODUCTION", "reason": "Lead agreed to talk"}
    }
  ],
  "usage": {"prompt_tokens": 850, "completion_tokens": 120, "total_tokens": 970, "estimated_cost": 0.0048}
}
```

### `GET /chat`
Browser-based chat UI for testing agents.

---

## Leads

### `POST /api/leads`
Create a lead.

**Request:**
```json
{
  "name": "Priya Sharma",
  "phone_number": "+919876543210",
  "email": "priya@techcorp.com",
  "company_name": "TechCorp",
  "source": "website",
  "language": "en",
  "notes": "Interested in enterprise plan"
}
```

**Response:** `{"id": 1, "status": "created"}`

### `GET /api/leads`
List leads (optional `?status=new` filter, `?limit=100`, `?offset=0`).

### `PUT /api/leads/{phone_number}`
Update a lead (status, notes, DND, follow-up date, score).

### `POST /api/leads/import`
Import leads from CSV. Upload file with columns: `name`, `phone` (or `phone_number`), `email`, `company`, `language`.

**Response:** `{"status": "ok", "total_rows": 150, "inserted": 148}`

---

## Calls

### `POST /api/calls`
Make an outbound call.

**Request:**
```json
{
  "agent_config_id": 1,
  "phone_number": "+919876543210",
  "lead_name": "Priya Sharma",
  "language": "en",
  "campaign_id": null
}
```

**Response:** `{"call_id": "abc123", "status": "queued", "message": "Call to +919876543210 initiated."}`

### `GET /api/calls`
List calls (`?limit=50`, `?offset=0`).

### `GET /api/calls/{call_id}`
Get call details + structured result.

### `GET /api/recordings/{call_id}`
Download call recording (MP3).

### `POST /webhooks/bland`
Bland.ai webhook receiver (called by Bland when call completes). Processes transcript, duration, recording, and triggers structured analysis.

---

## Campaigns

### `POST /api/campaigns`
Create a batch calling campaign.

**Request:**
```json
{
  "name": "Q3 Enterprise Outreach",
  "agent_config_id": 1,
  "phone_list": [
    {"phone": "+919876543210", "name": "Priya"},
    {"phone": "+919876543211", "name": "Rahul"}
  ],
  "description": "Outreach to enterprise prospects",
  "max_calls_per_day": 100,
  "max_attempts_per_lead": 3,
  "delay_between_calls": 5,
  "calling_days": ["mon", "tue", "wed", "thu", "fri"],
  "calling_hours_start": "10:00",
  "calling_hours_end": "18:00",
  "language": "en"
}
```

**Response:** `{"id": 1, "status": "draft", "total": 2}`

### `GET /api/campaigns`
List all campaigns.

### `GET /api/campaigns/{id}`
Get campaign details.

### `POST /api/campaigns/{id}/start`
Start a campaign (runs in background).

### `POST /api/campaigns/{id}/pause`
Pause a running campaign.

### `POST /api/campaigns/{id}/resume`
Resume a paused campaign.

---

## Dashboard

### `GET /dashboard`
Operator dashboard — stats, recent calls, cost analytics.

### `GET /dashboard/leads`
Lead management page with CSV upload.

### `GET /api/dashboard/stats`
Dashboard stats: total leads, calls, demos, active campaigns, costs.

---

## Error Responses

All error responses follow this format:
```json
{
  "detail": "Error message here"
}
```

**Common HTTP codes:**
- `400` — Bad request (missing required fields)
- `404` — Resource not found
- `429` — Daily budget limit reached
- `502` — External API error (Bland.ai, OpenAI)
