# State Machine

The conversation state machine governs how the AI agent progresses through a call. It enforces valid transitions and tracks the full conversation lifecycle.

---

## State Diagram

```
                          ┌─────────────────┐
                          │   CALL_STARTED   │
                          └────────┬────────┘
                                   │
                          ┌────────▼────────┐
                   ┌──────│  INTRODUCTION   │──────┐
                   │      └────────┬────────┘      │
                   │               │               │
                   │      ┌────────▼─────────┐    │
                   │      │IDENTIFY_CUSTOMER │    │
                   │      └────────┬─────────┘    │
                   │               │               │
                   │      ┌────────▼─────────┐    │
                   │      │  DISCOVER_NEED   │    │
                   │      └──┬──────────┬────┘    │
                   │         │          │         │
                   │  ┌──────▼───┐  ┌───▼──────────┐
                   │  │ QUALIFY  │  │HANDLE_OBJECTION│
                   │  └──┬───┬──┘  └───┬──────┬────┘
                   │     │   │         │      │
                   │     │   └────┬────┘      │
                   │     │        │           │
                   │  ┌──▼──────┐ │     ┌─────▼──────────┐
                   │  │BOOK_DEMO│ │     │TRANSFER_TO_HUMAN│
                   │  └────┬────┘ │     └───────┬────────┘
                   │       │      │             │
                   │       │   ┌──▼─────────────▼──┐
                   └───────┴──▶│    CALL_ENDED     │
                               └───────────────────┘
```

---

## Allowed Transitions Matrix

| From / To | CALL_STARTED | INTRODUCTION | IDENTIFY_CUSTOMER | DISCOVER_NEED | QUALIFY | HANDLE_OBJECTION | BOOK_DEMO | TRANSFER_TO_HUMAN | CALL_ENDED |
|---|---|---|---|---|---|---|---|---|---|
| **CALL_STARTED** | — | ✅ | — | — | — | — | — | — | ✅ |
| **INTRODUCTION** | — | — | ✅ | — | — | — | — | — | ✅ |
| **IDENTIFY_CUSTOMER** | — | — | — | ✅ | — | — | — | ✅ | — |
| **DISCOVER_NEED** | — | — | — | — | ✅ | ✅ | — | — | ✅ |
| **QUALIFY** | — | — | — | — | — | ✅ | ✅ | ✅ | ✅ |
| **HANDLE_OBJECTION** | — | — | — | — | ✅ | — | ✅ | — | ✅ |
| **BOOK_DEMO** | — | — | — | — | — | — | — | — | ✅ |
| **TRANSFER_TO_HUMAN** | — | — | — | — | — | — | — | — | ✅ |
| **CALL_ENDED** | — | — | — | — | — | — | — | — | — |

---

## Transition Rules (from code)

```python
VALID_TRANSITIONS = {
    "CALL_STARTED":         ["INTRODUCTION", "CALL_ENDED"],
    "INTRODUCTION":         ["IDENTIFY_CUSTOMER", "CALL_ENDED"],
    "IDENTIFY_CUSTOMER":    ["DISCOVER_NEED", "TRANSFER_TO_HUMAN"],
    "DISCOVER_NEED":        ["QUALIFY", "HANDLE_OBJECTION", "CALL_ENDED"],
    "QUALIFY":              ["BOOK_DEMO", "TRANSFER_TO_HUMAN", "HANDLE_OBJECTION", "CALL_ENDED"],
    "HANDLE_OBJECTION":     ["QUALIFY", "BOOK_DEMO", "CALL_ENDED"],
    "BOOK_DEMO":            ["CALL_ENDED"],
    "TRANSFER_TO_HUMAN":    ["CALL_ENDED"],
    "CALL_ENDED":           [],
}
```

---

## State Data

Each state carries associated data that is stored in the call record:

| State | Data Collected |
|---|---|
| `CALL_STARTED` | Lead name, phone, language, campaign context |
| `INTRODUCTION` | Lead confirmed identity, reason for call acknowledged |
| `IDENTIFY_CUSTOMER` | Role, company size, industry, current solution |
| `DISCOVER_NEED` | Pain points, challenges, goals, current workflow |
| `QUALIFY` | Budget, timeline, decision-maker status, competitor info |
| `HANDLE_OBJECTION` | Objection type, resolution attempt, knowledge base used |
| `BOOK_DEMO` | Preferred date/time, product interest, notes |
| `TRANSFER_TO_HUMAN` | Transfer reason, priority, context summary |
| `CALL_ENDED` | Outcome, summary, follow-up date, lead score |

---

## State History Example

```json
{
  "call_id": "abc123",
  "state_history": [
    {"state": "CALL_STARTED", "timestamp": "2026-08-26T10:00:00Z"},
    {"state": "INTRODUCTION", "timestamp": "2026-08-26T10:00:15Z", "data": {"identity_confirmed": true}},
    {"state": "IDENTIFY_CUSTOMER", "timestamp": "2026-08-26T10:01:00Z", "data": {"role": "CTO", "company_size": "200"}},
    {"state": "DISCOVER_NEED", "timestamp": "2026-08-26T10:02:30Z", "data": {"pain_points": ["slow onboarding", "no AI training"]}},
    {"state": "QUALIFY", "timestamp": "2026-08-26T10:04:00Z", "data": {"budget": "₹5-10L", "timeline": "2 weeks", "decision_maker": true}},
    {"state": "BOOK_DEMO", "timestamp": "2026-08-26T10:05:30Z", "data": {"demo_date": "2026-08-28", "demo_time": "14:00"}},
    {"state": "CALL_ENDED", "timestamp": "2026-08-26T10:06:00Z", "data": {"outcome": "demo_booked", "lead_score": 85}}
  ]
}
```

---

## File Reference

- **Transition logic:** `app/services/ai/conversation.py:21-60`
- **Tool execution & state updates:** `app/services/ai/conversation.py:62-118`
- **State stored in DB:** `app/services/database.py` → `call_results.state_history`
