"""Pydantic models — request/response shapes for the API."""

from pydantic import BaseModel, Field
from typing import Optional


# ── Company ───────────────────────────────────────────────────

class CreateCompanyRequest(BaseModel):
    name: str
    description: Optional[str] = None
    website: Optional[str] = None
    location: Optional[str] = None
    contact_info: Optional[str] = None


# ── Product ───────────────────────────────────────────────────

class CreateProductRequest(BaseModel):
    company_id: int
    name: str
    description: Optional[str] = None
    features: Optional[str] = None
    benefits: Optional[str] = None
    pricing: Optional[str] = None
    demo_info: Optional[str] = None


# ── Target Customer ───────────────────────────────────────────

class CreateTargetCustomerRequest(BaseModel):
    company_id: int
    industry: Optional[str] = None
    business_size: Optional[str] = None
    location: Optional[str] = None
    profile_description: Optional[str] = None


# ── Agent Config ──────────────────────────────────────────────

class CreateAgentConfigRequest(BaseModel):
    company_id: int
    name: str
    product_id: Optional[int] = None
    target_customer_id: Optional[int] = None
    language: str = "en"
    tone: str = "professional"
    opening_script: Optional[str] = None
    questions: Optional[str] = None
    objection_handling: Optional[str] = None
    closing_script: Optional[str] = None
    rules: Optional[str] = None
    conversation_flow: Optional[str] = None
    bland_voice: str = "maya"


# ── Knowledge ─────────────────────────────────────────────────

class CreateKnowledgeRequest(BaseModel):
    agent_config_id: int
    category: str = "faq"
    question: str
    answer: str
    priority: int = 0


# ── Lead ──────────────────────────────────────────────────────

class CreateLeadRequest(BaseModel):
    name: str
    phone_number: str
    email: Optional[str] = None
    company_name: Optional[str] = None
    source: Optional[str] = None
    language: str = "en"
    notes: Optional[str] = None


class UpdateLeadRequest(BaseModel):
    status: Optional[str] = None
    notes: Optional[str] = None
    follow_up_date: Optional[str] = None
    dnd: Optional[bool] = None
    dnd_reason: Optional[str] = None
    lead_score: Optional[int] = None


# ── Campaign ──────────────────────────────────────────────────

class CreateCampaignRequest(BaseModel):
    name: str
    agent_config_id: int
    description: Optional[str] = None
    phone_list: list[dict] = Field(..., description='[{"phone": "+91...", "name": "..."}]')
    schedule_start: Optional[str] = None
    schedule_end: Optional[str] = None
    calling_days: Optional[list[str]] = None
    calling_hours_start: str = "10:00"
    calling_hours_end: str = "18:00"
    max_calls_per_day: int = 1000
    max_attempts_per_lead: int = 3
    retry_delay_hours: int = 24
    delay_between_calls: int = 5
    language: str = "en"


# ── Call ──────────────────────────────────────────────────────

class MakeCallRequest(BaseModel):
    phone_number: str
    agent_config_id: int
    lead_name: str = "the customer"
    context: str = ""
    language: str = "en"
    campaign_id: Optional[int] = None
    use_openai_prompt: bool = False


class CallResponse(BaseModel):
    call_id: str
    status: str
    message: str


# ── Chat ──────────────────────────────────────────────────────

class ChatMessage(BaseModel):
    role: str = "user"
    content: str


class ChatRequest(BaseModel):
    agent_config_id: int
    messages: list[ChatMessage]
    customer_name: str = "Test User"


class ChatResponse(BaseModel):
    reply: str
    current_state: str
    lead_score: int
    tools_called: list[str] = []


# ── Bland Webhook ─────────────────────────────────────────────

class BlandWebhookPayload(BaseModel):
    call_id: str
    status: str
    to: Optional[str] = None
    from_: Optional[str] = None
    direction: Optional[str] = None
    duration: Optional[float] = None
    price: Optional[float] = None
    concatenated_transcript: Optional[str] = None
    summary: Optional[str] = None
    recording_url: Optional[str] = None
    metadata: Optional[dict] = None
