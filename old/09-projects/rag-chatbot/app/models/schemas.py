from pydantic import BaseModel, Field
from typing import Optional


class TokenRequest(BaseModel):
    username: str = Field(..., min_length=1)
    password: str = Field(..., min_length=1)


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class ChatRequest(BaseModel):
    query: str = Field(..., min_length=1, max_length=4096)
    session_id: str = Field(..., min_length=1, max_length=128)
    top_k: int = Field(default=4, ge=1, le=20)


class ChatResponse(BaseModel):
    answer: str
    sources: list[str] = Field(default_factory=list)
    session_id: str


class SourceDocument(BaseModel):
    filename: str
    page: int
    text_snippet: str
    score: float


class ChatResponseWithSources(ChatResponse):
    source_documents: list[SourceDocument] = Field(default_factory=list)


class UploadResponse(BaseModel):
    message: str
    filename: str
    chunks_created: int
    document_id: str


class HistoryItem(BaseModel):
    role: str
    content: str
    timestamp: float


class HistoryResponse(BaseModel):
    session_id: str
    messages: list[HistoryItem] = Field(default_factory=list)


class ErrorResponse(BaseModel):
    detail: str
    error_code: Optional[str] = None