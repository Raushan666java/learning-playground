"""Hybrid retrieval: dense + BM25, fused with Reciprocal Rank Fusion, then reranked.

Stage 1 (recall)   - pull `candidates` chunks from both rankers.
Stage 2 (fusion)   - RRF, which needs no score calibration between the two
                     rankers because it only uses rank position.
Stage 3 (precision)- a cheap lexical-coverage reranker. In production this slot
                     is a cross-encoder (ms-marco / bge-reranker); the interface
                     is the same, only the scorer changes.
"""

from __future__ import annotations

import numpy as np

from .bm25 import BM25
from .embeddings import content_token_set
from .store import VectorStore


def rrf_fuse(
    rankings: list[list[int]],
    weights: list[float] | None = None,
    k: int = 60,
) -> dict[int, float]:
    """Reciprocal Rank Fusion over several ranked lists of chunk indices."""
    if weights is None:
        weights = [1.0] * len(rankings)
    if len(weights) != len(rankings):
        raise ValueError("weights must match rankings")

    fused: dict[int, float] = {}
    for ranking, weight in zip(rankings, weights):
        for position, index in enumerate(ranking):
            fused[index] = fused.get(index, 0.0) + weight / (k + position + 1)
    return fused


def _top_indices(scores: np.ndarray, n: int) -> list[int]:
    if scores.size == 0:
        return []
    n = min(n, scores.size)
    top = np.argpartition(-scores, n - 1)[:n]
    top = top[np.argsort(-scores[top])]
    return [int(i) for i in top]


def lexical_coverage(query: str, text: str) -> float:
    query_terms = content_token_set(query)
    if not query_terms:
        return 0.0
    return len(query_terms & content_token_set(text)) / len(query_terms)


def hybrid_search(
    store: VectorStore,
    bm25: BM25,
    query: str,
    query_vector: np.ndarray,
    candidates: int = 20,
    rrf_k: int = 60,
) -> list[dict]:
    """Return fused candidate chunks with their component scores."""
    if len(store) == 0:
        return []

    dense_hits = store.search(query_vector, k=candidates)
    dense_scores = {idx: score for idx, score in dense_hits}
    dense_ranking = [idx for idx, _ in dense_hits]

    bm25_scores = bm25.scores(query)
    lexical_ranking = _top_indices(bm25_scores, candidates)

    fused = rrf_fuse([dense_ranking, lexical_ranking], k=rrf_k)

    ranked = sorted(fused.items(), key=lambda item: -item[1])
    out = []
    for index, fused_score in ranked[:candidates]:
        out.append(
            {
                "index": index,
                "chunk": store.chunks[index],
                "fused": fused_score,
                "dense": dense_scores.get(index, 0.0),
                "bm25": float(bm25_scores[index]) if index < bm25_scores.size else 0.0,
            }
        )
    return out


def rerank(query: str, candidates: list[dict], weight: float = 0.4) -> list[dict]:
    """Blend normalised RRF score with query-term coverage in the chunk."""
    if not candidates:
        return []

    peak = max(c["fused"] for c in candidates) or 1.0
    for candidate in candidates:
        coverage = lexical_coverage(query, candidate["chunk"].text)
        candidate["coverage"] = coverage
        candidate["score"] = (1.0 - weight) * (candidate["fused"] / peak) + weight * coverage

    return sorted(candidates, key=lambda c: -c["score"])
