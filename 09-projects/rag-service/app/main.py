"""FastAPI surface.

Run:  uvicorn app.main:app --reload
Docs: http://127.0.0.1:8000/docs
"""

from __future__ import annotations

from fastapi import Depends, FastAPI, Header, HTTPException, UploadFile

from .config import settings
from .pipeline import RAGPipeline
from .schemas import (
    DocumentIn,
    HealthOut,
    IngestOut,
    QueryIn,
    QueryOut,
    SearchOut,
    StatsOut,
)

pipeline = RAGPipeline()


def require_api_key(x_api_key: str | None = Header(default=None)) -> None:
    """Auth is opt-in: unset RAG_API_KEY for local development."""
    if settings.api_key and x_api_key != settings.api_key:
        raise HTTPException(status_code=401, detail="invalid or missing X-API-Key")


def create_app() -> FastAPI:
    app = FastAPI(
        title="RAG Service",
        description=(
            "Hybrid retrieval (dense + BM25, RRF-fused) with reranking, citations "
            "and per-stage latency. Runs offline with deterministic embeddings."
        ),
        version="1.0.0",
    )

    @app.get("/health", response_model=HealthOut)
    def health() -> HealthOut:
        return HealthOut(status="ok", chunks=len(pipeline.store))

    @app.get("/stats", response_model=StatsOut)
    def stats() -> StatsOut:
        return StatsOut(**pipeline.stats())

    @app.post(
        "/documents",
        response_model=IngestOut,
        dependencies=[Depends(require_api_key)],
    )
    def add_document(payload: DocumentIn) -> IngestOut:
        created = pipeline.ingest(payload.doc_id, payload.text, page=payload.page)
        if created == 0:
            raise HTTPException(status_code=422, detail="document produced no chunks")
        return IngestOut(doc_id=payload.doc_id, chunks_created=created)

    @app.post(
        "/documents/upload",
        response_model=IngestOut,
        dependencies=[Depends(require_api_key)],
    )
    async def upload_document(file: UploadFile) -> IngestOut:
        raw = await file.read()
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError:
            raise HTTPException(
                status_code=415, detail="only UTF-8 text and markdown are supported"
            )
        doc_id = (file.filename or "upload").rsplit("/", 1)[-1]
        created = pipeline.ingest(doc_id, text)
        if created == 0:
            raise HTTPException(status_code=422, detail="document produced no chunks")
        return IngestOut(doc_id=doc_id, chunks_created=created)

    @app.post(
        "/query",
        response_model=QueryOut,
        dependencies=[Depends(require_api_key)],
    )
    def query(payload: QueryIn) -> QueryOut:
        return QueryOut(**pipeline.query(payload.question, top_k=payload.top_k))

    @app.post(
        "/search",
        response_model=SearchOut,
        dependencies=[Depends(require_api_key)],
    )
    def search(payload: QueryIn) -> SearchOut:
        return SearchOut(results=pipeline.search(payload.question, top_k=payload.top_k))

    return app


app = create_app()
