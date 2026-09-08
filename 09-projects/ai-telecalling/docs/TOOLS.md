# Tool Definitions

The AI agent has **5 tools** it can invoke during a conversation. These tools are defined as OpenAI function-calling schemas and are available to the LLM at every turn. The agent decides when to call each tool based on the conversation context.

---

## Tool 1: `transition_state`

**Purpose:** Move the conversation to the next logical state.

**When to use:** When the agent has gathered enough information to move forward, or when the conversation naturally shifts.

**Schema:**
```json
{
  "name": "transition_state",
  "description": "Transition the conversation to a new state when you have enough information to move forward.",
  "parameters": {
    "type": "object",
    "properties": {
      "new_state": {
        "type": "string",
        "enum": [
          "CALL_STARTED",
          "INTRODUCTION",
          "IDENTIFY_CUSTOMER",
          "DISCOVER_NEED",
          "QUALIFY",
          "HANDLE_OBJECTION",
          "BOOK_DEMO",
          "TRANSFER_TO_HUMAN",
          "CALL_ENDED"
        ],
        "description": "The new conversation state"
      },
      "reason": {
        "type": "string",
        "description": "Why you are transitioning to this state"
      }
    },
    "required": ["new_state", "reason"]
  }
}
```

**Example call:**
```json
{
  "new_state": "DISCOVER_NEED",
  "reason": "Lead confirmed identity and expressed interest in learning more about our product"
}
```

---

## Tool 2: `book_demo`

**Purpose:** Book a demo appointment with the lead.

**When to use:** When the lead is qualified and wants to see a product demo or schedule a follow-up.

**Schema:**
```json
{
  "name": "book_demo",
  "description": "Book a demo appointment with the lead. Only call when they explicitly agree to see a demo.",
  "parameters": {
    "type": "object",
    "properties": {
      "lead_name": {
        "type": "string",
        "description": "Full name of the lead"
      },
      "phone_number": {
        "type": "string",
        "description": "Phone number of the lead"
      },
      "preferred_date": {
        "type": "string",
        "description": "Preferred date for the demo (YYYY-MM-DD)"
      },
      "preferred_time": {
        "type": "string",
        "description": "Preferred time for the demo (HH:MM)"
      },
      "product_name": {
        "type": "string",
        "description": "Product or service to demo"
      },
      "notes": {
        "type": "string",
        "description": "Additional notes about the lead's requirements"
      }
    },
    "required": ["lead_name", "phone_number", "preferred_date", "preferred_time", "product_name"]
  }
}
```

**Example call:**
```json
{
  "lead_name": "Priya Sharma",
  "phone_number": "+919876543210",
  "preferred_date": "2026-08-28",
  "preferred_time": "14:00",
  "product_name": "AI Academy Platform",
  "notes": "Interested in enterprise plan, team of 50 developers"
}
```

---

## Tool 3: `transfer_to_human`

**Purpose:** Transfer the call to a human sales representative.

**When to use:** When the lead is high-value, has complex requirements, specifically requests a human, or when the AI cannot handle the conversation.

**Schema:**
```json
{
  "name": "transfer_to_human",
  "description": "Transfer the call to a human sales representative when the lead needs personalized attention.",
  "parameters": {
    "type": "object",
    "properties": {
      "reason": {
        "type": "string",
        "description": "Why the transfer is needed"
      },
      "priority": {
        "type": "string",
        "enum": ["low", "medium", "high", "urgent"],
        "description": "Priority level for the transfer"
      },
      "context_summary": {
        "type": "string",
        "description": "Brief summary of the conversation so far for the human rep"
      }
    },
    "required": ["reason", "priority", "context_summary"]
  }
}
```

**Example call:**
```json
{
  "reason": "Lead is CTO of a 500-person company and wants custom pricing",
  "priority": "high",
  "context_summary": "Priya Sharma, CTO at TechCorp. Currently using CompetitorX. Budget ₹50L/year. Wants enterprise API integration. Decision maker. Demo requested for Aug 28."
}
```

---

## Tool 4: `update_lead_score`

**Purpose:** Update the lead's qualification score based on conversation signals.

**When to use:** Whenever the agent gathers new qualifying information (budget, authority, need, timeline).

**Schema:**
```json
{
  "name": "update_lead_score",
  "description": "Update the lead's score based on qualification signals gathered during conversation.",
  "parameters": {
    "type": "object",
    "properties": {
      "score": {
        "type": "integer",
        "description": "New lead score (0-100)",
        "minimum": 0,
        "maximum": 100
      },
      "reason": {
        "type": "string",
        "description": "Why you set this score"
      },
      "pain_points": {
        "type": "array",
        "items": {"type": "string"},
        "description": "Pain points identified during conversation"
      },
      "budget_range": {
        "type": "string",
        "description": "Estimated budget range"
      },
      "timeline": {
        "type": "string",
        "description": "Decision timeline (e.g., 'within 1 month')"
      }
    },
    "required": ["score", "reason"]
  }
}
```

**Example call:**
```json
{
  "score": 85,
  "reason": "Decision maker, clear pain points, budget confirmed, demo requested, timeline within 2 weeks",
  "pain_points": ["manual reporting", "slow onboarding", "no AI integration"],
  "budget_range": "₹5-10L/year",
  "timeline": "within 2 weeks"
}
```

---

## Tool 5: `end_call`

**Purpose:** End the call gracefully.

**When to use:** When the conversation is complete, the lead is not interested, or the call should be wrapped up.

**Schema:**
```json
{
  "name": "end_call",
  "description": "End the call. Thank the lead and wrap up the conversation.",
  "parameters": {
    "type": "object",
    "properties": {
      "outcome": {
        "type": "string",
        "enum": [
          "demo_booked",
          "callback_requested",
          "not_interested",
          "wrong_number",
          "voicemail",
          "dnd",
          "completed"
        ],
        "description": "The outcome of the call"
      },
      "summary": {
        "type": "string",
        "description": "Brief summary of the call"
      },
      "follow_up_date": {
        "type": "string",
        "description": "Follow-up date if callback was requested (YYYY-MM-DD)"
      }
    },
    "required": ["outcome", "summary"]
  }
}
```

**Example call:**
```json
{
  "outcome": "demo_booked",
  "summary": "Priya Sharma, CTO at TechCorp. Interested in AI Academy enterprise plan. Demo booked for Aug 28 at 2 PM. Budget ₹5-10L/year. Pain points: manual reporting, slow onboarding.",
  "follow_up_date": "2026-08-28"
}
```

---

## Tool Calling Flow

1. **LLM receives** the conversation history + tool definitions
2. **LLM decides** if a tool call is needed (or responds with text)
3. **System executes** the tool call (updates state/DB)
4. **Tool result** is injected back into the conversation as a tool response
5. **LLM continues** with the updated context
6. **Repeat** until `end_call` is invoked

---

## File Reference

- **Tool definitions:** `app/services/ai/conversation.py:14-19`
- **Tool execution:** `app/services/ai/conversation.py:62-118`
- **OpenAI function calling integration:** `app/services/ai/brain.py:45-85`
