"""Request/response models. Kept separate so the pipeline stays framework-free."""

from __future__ import annotations

from pydantic import BaseModel, Field


class DocumentIn(BaseModel):
    doc_id: str = Field(..., min_length=1, max_length=200, examples=["return-policy"])
    text: str = Field(..., min_length=1, examples=["Refunds are issued within 14 days..."])
    page: int = Field(1, ge=1)


class IngestOut(BaseModel):
    doc_id: str
    chunks_created: int


class QueryIn(BaseModel):
    question: str = Field(..., min_length=1, max_length=2000)
    top_k: int | None = Field(None, ge=1, le=20)


class Source(BaseModel):
    chunk_id: str
    doc_id: str
    page: int
    score: float
    dense: float
    bm25: float
    coverage: float
    snippet: str


class QueryOut(BaseModel):
    answer: str
    citations: list[str]
    sources: list[Source]
    timings_ms: dict[str, float]
    mode: str


class SearchOut(BaseModel):
    results: list[dict]


class HealthOut(BaseModel):
    status: str
    chunks: int


class StatsOut(BaseModel):
    documents: int
    chunks: int
    embedding_provider: str
    embedding_dim: int
    answerer: str
    chunk_size: int
    chunk_overlap: int
    top_k: int
