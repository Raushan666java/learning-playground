# Agent States

The AI telecalling agent uses a **9-state conversation state machine**. Each state represents a phase of the outbound call. The agent transitions between states based on the caller's responses and tool calls.

---

## State Definitions

### 1. `CALL_STARTED`
**Purpose:** Initial greeting when the call connects.

**Trigger:** Call is initiated (outbound call connects to lead).

**Agent behavior:**
- Greets the lead by name if available
- Introduces themselves and the company
- States the purpose of the call
- Asks if the lead has a moment to talk

**Transitions out:**
- → `INTRODUCTION` (when lead agrees to talk)
- → `CALL_ENDED` (when lead hangs up or says no)

**Example dialogue:**
> "Hello [Name], this is [Agent] from [Company]. I'm calling because [reason]. Do you have a quick moment?"

---

### 2. `INTRODUCTION`
**Purpose:** Confirm who you're speaking with and establish rapport.

**Trigger:** Lead agrees to talk after initial greeting.

**Agent behavior:**
- Confirms the lead's identity
- Briefly explains why they were contacted
- Asks a qualifying question to gauge interest

**Transitions out:**
- → `IDENTIFY_CUSTOMER` (when identity is confirmed)
- → `CALL_ENDED` (when lead is not the right person or wants to end)

**Example dialogue:**
> "Great! Just to confirm, am I speaking with [Name]? I'm reaching out because [reason]. Are you currently using any [product/service category]?"

---

### 3. `IDENTIFY_CUSTOMER`
**Purpose:** Learn about the lead's role, company, and current situation.

**Trigger:** Identity is confirmed during introduction.

**Agent behavior:**
- Asks about the lead's role and responsibilities
- Asks about their company size and industry
- Identifies their current solution (if any)

**Transitions out:**
- → `DISCOVER_NEED` (when enough context is gathered)
- → `TRANSFER_TO_HUMAN` (if lead is a high-value enterprise prospect)

**Example dialogue:**
> "Perfect. So [Name], can you tell me a bit about your role? Are you the person who handles [relevant decision area] at your company?"

---

### 4. `DISCOVER_NEED`
**Purpose:** Deep-dive into the lead's pain points, challenges, and goals.

**Trigger:** Customer identity and context established.

**Agent behavior:**
- Asks open-ended questions about challenges
- Probes for specific pain points
- Identifies budget range and timeline
- Understands their current workflow

**Transitions out:**
- → `QUALIFY` (when pain points are clear)
- → `HANDLE_OBJECTION` (when lead raises concerns)
- → `CALL_ENDED` (if lead is not interested)

**Example dialogue:**
> "I understand. What's the biggest challenge you're facing with [current solution]? How is that impacting your team's productivity?"

---

### 5. `QUALIFY`
**Purpose:** Assess lead quality and determine next steps.

**Trigger:** Pain points and needs are clearly understood.

**Agent behavior:**
- Summarizes what they've learned
- Asks about budget, timeline, and decision-making process
- Identifies if the lead is a decision-maker
- Updates lead score based on qualification criteria

**Transitions out:**
- → `BOOK_DEMO` (when lead is qualified and interested)
- → `TRANSFER_TO_HUMAN` (when lead needs human follow-up)
- → `HANDLE_OBJECTION` (when lead raises price/timing concerns)
- → `CALL_ENDED` (when lead is not a fit)

**Example dialogue:**
> "Let me summarize what I've heard: [summary]. Based on what you've told me, I think [product] could be a great fit. What does your evaluation timeline look like?"

---

### 6. `HANDLE_OBJECTION`
**Purpose:** Address the lead's concerns and objections.

**Trigger:** Lead raises any objection (price, timing, competitor, etc.).

**Agent behavior:**
- Acknowledges the concern
- Provides relevant counter-arguments from knowledge base
- Uses FAQ and objection handling scripts
- Attempts to reframe the objection

**Transitions out:**
- → `QUALIFY` (when objection is resolved)
- → `BOOK_DEMO` (when lead is still interested after resolution)
- → `CALL_ENDED` (when lead is not convinced)

**Example dialogue:**
> "I completely understand your concern about [price/timing/etc.]. Many of our clients felt the same way initially. Here's what they found: [counter-argument]. Would it help if I [offer]?"

---

### 7. `BOOK_DEMO`
**Purpose:** Schedule a demo or follow-up meeting.

**Trigger:** Lead is qualified and expresses interest.

**Agent behavior:**
- Confirms the lead wants to see a demo
- Proposes available time slots
- Collects preferred contact method
- Books the demo in the system

**Transitions out:**
- → `CALL_ENDED` (after demo is booked or lead declines)

**Example dialogue:**
> "Excellent! I'd love to set up a quick demo for you. We have slots available on [date/time]. Which works best for you?"

---

### 8. `TRANSFER_TO_HUMAN`
**Purpose:** Warm transfer to a human sales representative.

**Trigger:** Lead is high-value, has complex requirements, or specifically requests a human.

**Agent behavior:**
- Explains why they're transferring
- Provides context to the human rep
- Warmly transfers the call

**Transitions out:**
- → `CALL_ENDED` (after transfer is initiated)

**Example dialogue:**
> "You know what, [Name], I think you'd benefit from speaking with one of our specialists who can give you a more detailed walkthrough. Let me connect you with [Human Rep Name]. One moment please."

---

### 9. `CALL_ENDED`
**Purpose:** Final state — wrap up the call.

**Trigger:** Any state when the call should end (lead hangs up, demo booked, transfer complete, not interested, etc.).

**Agent behavior:**
- Thanks the lead for their time
- Confirms any next steps (demo, callback, etc.)
- Says goodbye

**Transitions out:** None (terminal state)

**Example dialogue:**
> "Thank you so much for your time, [Name]. [If demo booked: I've confirmed your demo for [date/time].] Have a great day!"

---

## State Transition Rules

| From State | Allowed Transitions |
|---|---|
| `CALL_STARTED` | `INTRODUCTION`, `CALL_ENDED` |
| `INTRODUCTION` | `IDENTIFY_CUSTOMER`, `CALL_ENDED` |
| `IDENTIFY_CUSTOMER` | `DISCOVER_NEED`, `TRANSFER_TO_HUMAN` |
| `DISCOVER_NEED` | `QUALIFY`, `HANDLE_OBJECTION`, `CALL_ENDED` |
| `QUALIFY` | `BOOK_DEMO`, `TRANSFER_TO_HUMAN`, `HANDLE_OBJECTION`, `CALL_ENDED` |
| `HANDLE_OBJECTION` | `QUALIFY`, `BOOK_DEMO`, `CALL_ENDED` |
| `BOOK_DEMO` | `CALL_ENDED` |
| `TRANSFER_TO_HUMAN` | `CALL_ENDED` |
| `CALL_ENDED` | *(none — terminal)* |

---

## State Tracking

Each call's state history is stored in the `call_results` table as a JSON array:

```json
[
  {"state": "CALL_STARTED", "timestamp": "2026-08-26T10:00:00Z"},
  {"state": "INTRODUCTION", "timestamp": "2026-08-26T10:00:15Z"},
  {"state": "IDENTIFY_CUSTOMER", "timestamp": "2026-08-26T10:01:00Z"},
  {"state": "DISCOVER_NEED", "timestamp": "2026-08-26T10:02:30Z"},
  {"state": "QUALIFY", "timestamp": "2026-08-26T10:04:00Z"},
  {"state": "BOOK_DEMO", "timestamp": "2026-08-26T10:05:30Z"},
  {"state": "CALL_ENDED", "timestamp": "2026-08-26T10:06:00Z"}
]
```

---

## File Reference

- **State machine logic:** `app/services/ai/conversation.py:21-36`
- **Allowed transitions dict:** `app/services/ai/conversation.py:38-60`
- **State tracking in DB:** `app/services/database.py` → `insert_call_result()`, `update_call()`
