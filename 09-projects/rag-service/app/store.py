"""In-memory vector store with optional on-disk persistence.

Vectors are L2-normalised at write time, so cosine similarity is a plain dot
product. For a few hundred thousand chunks this is fast enough (a 100k x 512
float32 matrix is ~200 MB and a single matmul is milliseconds). The interface is
deliberately narrow so it can be swapped for pgvector, Qdrant or FAISS without
touching the pipeline.
"""

from __future__ import annotations

import json
from dataclasses import asdict
from pathlib import Path

import numpy as np

from .chunking import Chunk


class VectorStore:
    def __init__(self, dim: int) -> None:
        self.dim = dim
        self._vectors = np.zeros((0, dim), dtype=np.float32)
        self._chunks: list[Chunk] = []

    def __len__(self) -> int:
        return len(self._chunks)

    @property
    def chunks(self) -> list[Chunk]:
        return self._chunks

    @property
    def vectors(self) -> np.ndarray:
        return self._vectors

    def add(self, chunks: list[Chunk], vectors: np.ndarray) -> None:
        if len(chunks) != len(vectors):
            raise ValueError("chunks and vectors must be the same length")
        if vectors.size and vectors.shape[1] != self.dim:
            raise ValueError(f"expected dim {self.dim}, got {vectors.shape[1]}")
        if not chunks:
            return
        self._vectors = np.vstack([self._vectors, vectors.astype(np.float32)])
        self._chunks.extend(chunks)

    def search(self, query_vector: np.ndarray, k: int = 10) -> list[tuple[int, float]]:
        if not self._chunks:
            return []
        scores = self._vectors @ query_vector.astype(np.float32)
        k = min(k, len(scores))
        top = np.argpartition(-scores, k - 1)[:k]
        top = top[np.argsort(-scores[top])]
        return [(int(i), float(scores[i])) for i in top]

    def save(self, directory: str | Path) -> None:
        path = Path(directory)
        path.mkdir(parents=True, exist_ok=True)
        np.savez_compressed(path / "vectors.npz", vectors=self._vectors)
        payload = [asdict(c) for c in self._chunks]
        (path / "chunks.json").write_text(
            json.dumps(payload, ensure_ascii=True), encoding="utf-8"
        )
        (path / "meta.json").write_text(
            json.dumps({"dim": self.dim, "count": len(self._chunks)}), encoding="utf-8"
        )

    @classmethod
    def load(cls, directory: str | Path) -> "VectorStore":
        path = Path(directory)
        meta = json.loads((path / "meta.json").read_text(encoding="utf-8"))
        store = cls(dim=meta["dim"])
        vectors = np.load(path / "vectors.npz")["vectors"]
        raw = json.loads((path / "chunks.json").read_text(encoding="utf-8"))
        store._vectors = vectors.astype(np.float32)
        store._chunks = [Chunk(**item) for item in raw]
        return store
