"""Hybrid retrieval: run both rankers, fuse the rankings.

The fusion method here is Reciprocal Rank Fusion (RRF), and it is worth knowing
why it is the default choice rather than a score average.

BM25 scores and cosine similarities are not on the same scale. BM25 can be 14.2,
cosine can be 0.83. Averaging them means whichever scale happens to be larger
wins, and it changes per query, so you cannot tune it. RRF throws the scores away
and keeps only the RANKS:

    score(d) = sum over rankers of  1 / (k + rank_of_d)

with k = 60 from the original paper. The constant damps the influence of the very
top rank so one ranker cannot dominate on a single lucky hit.

This is why RRF is used in production: it needs no score calibration, it works
with any number of rankers, and it is one line of arithmetic.
"""

from __future__ import annotations

from dataclasses import dataclass

from .bm25 import BM25, Scored
from .vector import Hit, VectorIndex


@dataclass(frozen=True)
class Fused:
    chunk_id: str
    score: float
    rank_bm25: int | None
    rank_vector: int | None


def reciprocal_rank_fusion(
    rankings: list[list[str]],
    k: int = 60,
) -> list[Fused]:
    """rankings: one ordered list of chunk_ids per ranker."""
    scores: dict[str, float] = {}
    ranks: dict[str, dict[int, int]] = {}

    for ranker_index, ranking in enumerate(rankings):
        for position, chunk_id in enumerate(ranking, start=1):
            scores[chunk_id] = scores.get(chunk_id, 0.0) + 1.0 / (k + position)
            ranks.setdefault(chunk_id, {})[ranker_index] = position

    fused = [
        Fused(
            chunk_id=chunk_id,
            score=score,
            rank_bm25=ranks.get(chunk_id, {}).get(0),
            rank_vector=ranks.get(chunk_id, {}).get(1),
        )
        for chunk_id, score in scores.items()
    ]
    fused.sort(key=lambda item: (-item.score, item.chunk_id))
    return fused


class HybridIndex:
    """BM25 + vector, fused with RRF, with candidate expansion before fusion.

    The important detail: each ranker retrieves MORE candidates than the final k
    (here 3x). Fusing two lists of exactly k throws away the information that a
    chunk ranked 8th lexically and 2nd semantically - which is the signal RRF
    exists to capture.
    """

    def __init__(self) -> None:
        self.bm25 = BM25()
        self.vector = VectorIndex()
        self._fitted = False

    def fit(self, items: list[tuple[str, str]]) -> "HybridIndex":
        self.bm25.fit(items)
        self.vector = VectorIndex()
        self.vector.extend(items)
        self._fitted = True
        return self

    def search(self, query: str, k: int = 4, pool: int = 20) -> list[Fused]:
        if not self._fitted:
            raise RuntimeError("call fit() first")
        lexical: list[Scored] = self.bm25.search(query, k=pool)
        dense: list[Hit] = self.vector.search(query, k=pool)
        rankings = [
            [hit.chunk_id for hit in lexical],
            [hit.chunk_id for hit in dense],
        ]
        return reciprocal_rank_fusion(rankings)[:k]
