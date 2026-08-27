"""Conversation state machine — defines call flow states and transitions."""

from enum import Enum


class CallState(str, Enum):
    CALL_STARTED = "call_started"
    INTRODUCTION = "introduction"
    IDENTIFY_CUSTOMER = "identify_customer"
    DISCOVER_NEED = "discover_need"
    QUALIFY = "qualify"
    HANDLE_OBJECTION = "handle_objection"
    BOOK_DEMO = "book_demo"
    TRANSFER_TO_HUMAN = "transfer_to_human"
    CALL_ENDED = "call_ended"


TRANSITIONS = {
    CallState.CALL_STARTED: [CallState.INTRODUCTION],
    CallState.INTRODUCTION: [CallState.IDENTIFY_CUSTOMER],
    CallState.IDENTIFY_CUSTOMER: [CallState.DISCOVER_NEED],
    CallState.DISCOVER_NEED: [CallState.QUALIFY, CallState.HANDLE_OBJECTION],
    CallState.QUALIFY: [
        CallState.BOOK_DEMO,
        CallState.TRANSFER_TO_HUMAN,
        CallState.HANDLE_OBJECTION,
        CallState.CALL_ENDED,
    ],
    CallState.HANDLE_OBJECTION: [CallState.QUALIFY, CallState.CALL_ENDED],
    CallState.BOOK_DEMO: [CallState.CALL_ENDED],
    CallState.TRANSFER_TO_HUMAN: [CallState.CALL_ENDED],
    CallState.CALL_ENDED: [],
}

STATE_DESCRIPTIONS = {
    CallState.CALL_STARTED: "The call has just been connected.",
    CallState.INTRODUCTION: "Introduce yourself and the company. Be warm and professional.",
    CallState.IDENTIFY_CUSTOMER: "Learn who the customer is — name, role, company.",
    CallState.DISCOVER_NEED: "Understand their current situation, pain points, and needs.",
    CallState.QUALIFY: "Assess their interest level and fit. Determine if they're a good lead.",
    CallState.HANDLE_OBJECTION: "Address their concerns or objections respectfully.",
    CallState.BOOK_DEMO: "They're interested! Schedule a demo or next step.",
    CallState.TRANSFER_TO_HUMAN: "Transfer to a human sales agent for complex conversations.",
    CallState.CALL_ENDED: "Wrap up the call politely.",
}

TOOL_DEFINITIONS = [
    {
        "type": "function",
        "function": {
            "name": "transition_state",
            "description": "Move to the next conversation state based on the flow",
            "parameters": {
                "type": "object",
                "properties": {
                    "new_state": {
                        "type": "string",
                        "enum": [s.value for s in CallState],
                        "description": "The new conversation state",
                    },
                    "reason": {
                        "type": "string",
                        "description": "Why you're transitioning to this state",
                    },
                },
                "required": ["new_state", "reason"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "book_demo",
            "description": "Book a demo or meeting with the customer",
            "parameters": {
                "type": "object",
                "properties": {
                    "preferred_date": {"type": "string", "description": "Customer's preferred date"},
                    "preferred_time": {"type": "string", "description": "Customer's preferred time"},
                    "customer_name": {"type": "string", "description": "Customer's full name"},
                    "customer_phone": {"type": "string", "description": "Customer's phone number"},
                    "customer_email": {"type": "string", "description": "Customer's email if provided"},
                },
                "required": ["preferred_date", "preferred_time", "customer_name"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "transfer_to_human",
            "description": "Transfer the call to a human sales agent",
            "parameters": {
                "type": "object",
                "properties": {
                    "reason": {"type": "string", "description": "Why transferring"},
                    "priority": {
                        "type": "string",
                        "enum": ["low", "medium", "high", "urgent"],
                    },
                },
                "required": ["reason"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "update_lead_score",
            "description": "Update the lead score based on conversation",
            "parameters": {
                "type": "object",
                "properties": {
                    "score": {
                        "type": "integer",
                        "description": "Lead score 0-100",
                    },
                    "interest_level": {
                        "type": "string",
                        "enum": ["none", "low", "medium", "high"],
                    },
                    "sentiment": {
                        "type": "string",
                        "enum": ["negative", "neutral", "positive"],
                    },
                },
                "required": ["score"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "end_call",
            "description": "End the call gracefully",
            "parameters": {
                "type": "object",
                "properties": {
                    "reason": {"type": "string", "description": "Why ending the call"},
                    "outcome": {
                        "type": "string",
                        "enum": [
                            "not_interested", "demo_booked", "callback_requested",
                            "transferred", "voicemail", "wrong_number", "dnd_request",
                        ],
                    },
                },
                "required": ["reason", "outcome"],
            },
        },
    },
]
