"""Okapi BM25 - the lexical half of hybrid retrieval.

Dense vectors are good at paraphrase ("reset password" ~ "forgot credentials")
and bad at exact tokens (error codes, product names, IDs). BM25 is the inverse.
Running both and fusing the ranks is why hybrid retrieval beats either alone.
"""

from __future__ import annotations

import math
from collections import Counter

import numpy as np

from .embeddings import tokenize


class BM25:
    def __init__(self, k1: float = 1.5, b: float = 0.75) -> None:
        self.k1 = k1
        self.b = b
        self._doc_freqs: list[Counter[str]] = []
        self._doc_len: list[int] = []
        self._avgdl: float = 0.0
        self._idf: dict[str, float] = {}

    def fit(self, documents: list[str]) -> "BM25":
        self._doc_freqs = [Counter(tokenize(doc)) for doc in documents]
        self._doc_len = [sum(c.values()) for c in self._doc_freqs]
        self._avgdl = (sum(self._doc_len) / len(self._doc_len)) if self._doc_len else 0.0

        df: Counter[str] = Counter()
        for freqs in self._doc_freqs:
            df.update(freqs.keys())

        n = len(self._doc_freqs)
        self._idf = {
            term: math.log(1.0 + (n - freq + 0.5) / (freq + 0.5))
            for term, freq in df.items()
        }
        return self

    def scores(self, query: str) -> np.ndarray:
        if not self._doc_freqs:
            return np.zeros(0, dtype=np.float32)

        terms = tokenize(query)
        out = np.zeros(len(self._doc_freqs), dtype=np.float32)
        if not terms or self._avgdl == 0:
            return out

        for i, freqs in enumerate(self._doc_freqs):
            dl = self._doc_len[i]
            total = 0.0
            for term in terms:
                tf = freqs.get(term, 0)
                if tf == 0:
                    continue
                idf = self._idf.get(term, 0.0)
                denom = tf + self.k1 * (1.0 - self.b + self.b * dl / self._avgdl)
                total += idf * (tf * (self.k1 + 1.0)) / denom
            out[i] = total
        return out
