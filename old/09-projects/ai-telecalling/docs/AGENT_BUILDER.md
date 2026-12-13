# Agent Builder Flow

The agent builder automatically generates a complete agent configuration from basic business information. This eliminates manual prompt engineering — you provide company details, product info, and target customer profile, and the system builds an optimized calling agent.

---

## Flow Overview

```
Company → Product → Target Customer → Auto-Generate Agent → Add Knowledge → Chat
```

### Step 1: Create Company

**Endpoint:** `POST /api/companies`

```json
{
  "name": "AI Academy",
  "description": "Online platform for AI/ML education",
  "website": "https://aiacademy.in",
  "location": "Bangalore, India",
  "contact_info": "sales@aiacademy.in, +919876543210"
}
```

**What gets stored:**
- Company name, description, website, location, contact info
- Used to personalize the agent's introduction and context

---

### Step 2: Create Product

**Endpoint:** `POST /api/products`

```json
{
  "company_id": 1,
  "name": "AI Academy Enterprise Plan",
  "description": "Team learning platform with AI-powered analytics and personalized learning paths",
  "features": "AI-powered learning paths, team analytics dashboard, custom course builder, API integration, SSO support",
  "benefits": "50% faster onboarding, 3x skill improvement, unified team analytics, reduced training costs",
  "pricing": "₹500/user/month (billed annually), ₹600/user/month (monthly), Enterprise: custom pricing",
  "demo_info": "Free 14-day trial, 30-min demo call, onboarding specialist assigned"
}
```

**What gets stored:**
- Product details that feed directly into the agent's knowledge
- Features, benefits, pricing become part of the system prompt

---

### Step 3: Define Target Customer

**Endpoint:** `POST /api/targets`

```json
{
  "company_id": 1,
  "industry": "Technology, IT Services, SaaS",
  "business_size": "50-500 employees",
  "location": "India, Southeast Asia",
  "profile_description": "CTOs, Engineering Managers, HR Leaders at mid-size tech companies looking to upskill their teams in AI/ML"
}
```

**What gets stored:**
- Industry, company size, location, persona description
- Used to tailor the agent's language and approach

---

### Step 4: Auto-Generate Agent Config

**Endpoint:** `POST /api/auto-generate/{company_id}`

This is the core of the agent builder. The system:

1. **Loads** the company, product, and target customer data
2. **Generates** a complete agent configuration including:
   - `name` — derived from product + target
   - `language` — from target location (or default `en`)
   - `tone` — professional, friendly, consultative (based on product type)
   - `opening_script` — personalized greeting
   - `questions` — discovery questions based on pain points
   - `objection_handling` — common objection responses
   - `closing_script` — call wrap-up with next steps
   - `rules` — compliance and quality rules
   - `conversation_flow` — step-by-step call flow
   - `bland_voice` — optimal voice for the language/market

**Generated agent example:**

```json
{
  "company_id": 1,
  "product_id": 1,
  "target_customer_id": 1,
  "name": "AI Academy Enterprise Outreach Agent",
  "language": "en",
  "tone": "consultative",
  "opening_script": "Hello! I'm calling from AI Academy. We help tech teams accelerate their AI/ML skills...",
  "questions": [
    "How is your team currently approaching AI/ML upskilling?",
    "What challenges are you facing with team training?",
    "How do you measure the success of your training programs?",
    "What's your team size and current skill level?"
  ],
  "objection_handling": {
    "too_expensive": "Many clients found the ROI within 3 months through faster project delivery...",
    "already_have_training": "Our platform complements existing training with hands-on AI labs...",
    "no_time": "Our micro-learning format fits into busy schedules — 15 min/day..."
  },
  "closing_script": "Thank you for your time! I'll send over a summary and set up your demo...",
  "rules": [
    "Never make false claims about competitors",
    "Always respect DND requests",
    "Maximum call duration: 5 minutes"
  ],
  "conversation_flow": "1. Greet and confirm identity\n2. Ask about current training approach\n3. Identify pain points\n4. Present relevant features\n5. Handle objections\n6. Book demo or transfer",
  "bland_voice": "maya"
}
```

---

### Step 5: Add Knowledge Entries

**Endpoint:** `POST /api/knowledge`

Knowledge entries are organized by category and fed into the agent's context during calls.

**Categories:**
- `faq` — Frequently asked questions
- `objection` — Objection handling scripts
- `script` — Call scripts and talk tracks

**Example FAQ entries:**
```json
[
  {
    "agent_config_id": 1,
    "category": "faq",
    "question": "What makes AI Academy different from Coursera/Udemy?",
    "answer": "AI Academy is purpose-built for teams with personalized learning paths, team analytics, and hands-on AI labs. Unlike generic platforms, we focus exclusively on AI/ML skill development with real-world projects.",
    "priority": 1
  },
  {
    "agent_config_id": 1,
    "category": "objection",
    "question": "It's too expensive",
    "answer": "I understand budget is a concern. Most clients see ROI within 3 months through reduced time-to-competency. The Enterprise plan at ₹500/user/month includes dedicated onboarding, which typically costs ₹2-3L separately.",
    "priority": 2
  },
  {
    "agent_config_id": 1,
    "category": "script",
    "question": "Discovery questions for CTOs",
    "answer": "1. How are you currently measuring your team's AI readiness?\n2. What's the biggest gap between your team's current skills and your AI roadmap?\n3. How much time does your team spend on training vs. project work?",
    "priority": 3
  }
]
```

---

### Step 6: Start Chatting

**Endpoint:** `POST /api/chat`

```json
{
  "agent_config_id": 1,
  "message": "Hello! I'm calling from AI Academy...",
  "lead_name": "Priya",
  "phone_number": "+919876543210"
}
```

The system:
1. Loads the agent config + knowledge entries
2. Builds a system prompt with all context
3. Initializes the conversation state machine at `CALL_STARTED`
4. Returns the agent's response + updated state

---

## Configuration Hierarchy

```
Company
├── Product(s)
│   └── Features, Benefits, Pricing
├── Target Customer(s)
│   └── Industry, Size, Persona
└── Agent Config(s)
    ├── Language, Tone
    ├── Opening/Discovery/Objection/Closing Scripts
    ├── Rules & Compliance
    ├── Conversation Flow
    ├── Voice Selection
    └── Knowledge Entries
        ├── FAQ
        ├── Objection Handling
        └── Scripts
```

---

## File Reference

- **Agent builder:** `app/services/ai/agent_builder.py`
- **Prompt builder:** `app/services/ai/prompts.py`
- **Knowledge retrieval:** `app/services/ai/knowledge.py`
- **Routes:** `app/routes/agents.py`
