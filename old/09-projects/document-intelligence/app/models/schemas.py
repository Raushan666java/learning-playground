from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from enum import Enum


class DocumentType(str, Enum):
    pdf = "pdf"
    docx = "docx"
    pptx = "pptx"
    txt = "txt"


class ChunkStrategy(str, Enum):
    fixed = "fixed"
    recursive = "recursive"
    semantic = "semantic"


class UploadResponse(BaseModel):
    document_id: str
    filename: str
    document_type: DocumentType
    page_count: Optional[int] = None
    chunk_count: int
    status: str = "indexed"
    message: str = "Document processed and indexed successfully"


class AskRequest(BaseModel):
    document_id: str
    question: str = Field(..., min_length=1, max_length=2000)
    top_k: int = Field(default=5, ge=1, le=20)


class Citation(BaseModel):
    chunk_id: str
    text: str
    page_number: Optional[int] = None
    score: float


class AskResponse(BaseModel):
    question: str
    answer: str
    citations: List[Citation]
    processing_time_ms: float


class SummarizeRequest(BaseModel):
    document_id: str
    max_length: int = Field(default=500, ge=100, le=4000)
    include_bullet_points: bool = True


class SummarizeResponse(BaseModel):
    document_id: str
    filename: str
    summary: str
    bullet_points: Optional[List[str]] = None
    word_count: int


class DocumentInfo(BaseModel):
    document_id: str
    filename: str
    document_type: DocumentType
    page_count: Optional[int] = None
    chunk_count: int
    created_at: datetime
    size_bytes: int


class ErrorResponse(BaseModel):
    error: str
    detail: Optional[str] = None
