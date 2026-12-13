"""Pipeline orchestration: ingest and query.

The pipeline owns the write path (chunk -> embed -> index) and the read path
(embed query -> hybrid recall -> fuse -> rerank -> generate). Timing is captured
per stage because "why is it slow" is the first production question anyone asks.
"""

from __future__ import annotations

import time

import numpy as np

from .bm25 import BM25
from .chunking import chunk_document
from .config import Settings, settings as default_settings
from .embeddings import Embedder, get_embedder
from .generation import Answerer, get_answerer
from .retrieval import hybrid_search, rerank
from .store import VectorStore


class RAGPipeline:
    def __init__(
        self,
        settings: Settings | None = None,
        embedder: Embedder | None = None,
        answerer: Answerer | None = None,
    ) -> None:
        self.settings = settings or default_settings
        self.embedder = embedder or get_embedder(
            self.settings.embedding_provider,
            dim=self.settings.embedding_dim,
            api_key=self.settings.openai_api_key,
            model=self.settings.embedding_model,
        )
        self.answerer = answerer or get_answerer(
            self.settings.answerer,
            api_key=self.settings.openai_api_key,
            model=self.settings.openai_model,
        )
        self.store = VectorStore(dim=self.embedder.dim)
        self.bm25 = BM25()
        self.documents: set[str] = set()

    # ------------------------------------------------------------------ write

    def ingest(self, doc_id: str, text: str, page: int = 1) -> int:
        chunks = chunk_document(
            doc_id,
            text,
            size=self.settings.chunk_size,
            overlap=self.settings.chunk_overlap,
            page=page,
        )
        if not chunks:
            return 0

        vectors = self.embedder.embed([c.text for c in chunks])
        self.store.add(chunks, vectors)
        self.documents.add(doc_id)

        # BM25 statistics are corpus-wide, so refit after every write.
        # At production scale this becomes an incremental index or an external
        # search engine; here correctness is worth more than the microsecond.
        self.bm25.fit([c.text for c in self.store.chunks])
        return len(chunks)

    # ------------------------------------------------------------------- read

    def query(self, question: str, top_k: int | None = None) -> dict:
        top_k = top_k or self.settings.top_k
        timings: dict[str, float] = {}
        started = time.perf_counter()

        if len(self.store) == 0:
            return {
                "answer": "NOT_FOUND",
                "citations": [],
                "sources": [],
                "timings_ms": {"total": 0.0},
                "mode": getattr(self.answerer, "mode", "unknown"),
            }

        t0 = time.perf_counter()
        query_vector = self.embedder.embed([question])[0]
        timings["embed"] = (time.perf_counter() - t0) * 1000

        t0 = time.perf_counter()
        candidates = hybrid_search(
            self.store,
            self.bm25,
            question,
            query_vector,
            candidates=self.settings.candidates,
            rrf_k=self.settings.rrf_k,
        )
        timings["retrieve"] = (time.perf_counter() - t0) * 1000

        t0 = time.perf_counter()
        ranked = rerank(question, candidates, weight=self.settings.rerank_weight)
        timings["rerank"] = (time.perf_counter() - t0) * 1000

        selected = ranked[: min(top_k, self.settings.max_context_chunks * 2)]

        t0 = time.perf_counter()
        generated = self.answerer.answer(question, selected)
        timings["generate"] = (time.perf_counter() - t0) * 1000

        timings["total"] = (time.perf_counter() - started) * 1000

        sources = [
            {
                "chunk_id": record["chunk"].chunk_id,
                "doc_id": record["chunk"].doc_id,
                "page": record["chunk"].page,
                "score": round(record["score"], 4),
                "dense": round(record["dense"], 4),
                "bm25": round(record["bm25"], 4),
                "coverage": round(record["coverage"], 4),
                "snippet": record["chunk"].text[:240],
            }
            for record in selected
        ]

        return {
            "answer": generated["answer"],
            "citations": generated["citations"],
            "sources": sources,
            "timings_ms": {k: round(v, 3) for k, v in timings.items()},
            "mode": generated.get("mode", "unknown"),
        }

    def search(self, question: str, top_k: int | None = None) -> list[dict]:
        """Retrieval only - used by the eval harness and for debugging."""
        top_k = top_k or self.settings.top_k
        if len(self.store) == 0:
            return []
        query_vector = self.embedder.embed([question])[0]
        candidates = hybrid_search(
            self.store,
            self.bm25,
            question,
            query_vector,
            candidates=self.settings.candidates,
            rrf_k=self.settings.rrf_k,
        )
        ranked = rerank(question, candidates, weight=self.settings.rerank_weight)
        return [
            {
                "chunk_id": record["chunk"].chunk_id,
                "doc_id": record["chunk"].doc_id,
                "page": record["chunk"].page,
                "score": record["score"],
            }
            for record in ranked[:top_k]
        ]

    # ------------------------------------------------------------------ stats

    def stats(self) -> dict:
        return {
            "documents": len(self.documents),
            "chunks": len(self.store),
            "embedding_provider": self.settings.embedding_provider,
            "embedding_dim": self.embedder.dim,
            "answerer": self.settings.answerer,
            "chunk_size": self.settings.chunk_size,
            "chunk_overlap": self.settings.chunk_overlap,
            "top_k": self.settings.top_k,
        }
