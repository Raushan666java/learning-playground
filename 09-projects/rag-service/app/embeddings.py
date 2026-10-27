"""Embedding providers.

The default provider is a deterministic hashing embedder so the service, the
test suite and the eval harness all run offline with no API key and no model
download. It is not a replacement for a trained model on large corpora, but on
small corpora it produces usable vectors and it makes latency measurements
reproducible.

Swap to a real model with RAG_EMBEDDING_PROVIDER=openai.
"""

from __future__ import annotations

import hashlib
import math
import re
from functools import lru_cache
from typing import Protocol

import numpy as np

_WORD = re.compile(r"[a-z0-9]+")

# Function words carry no retrieval signal. They are removed from *scoring*
# (reranker coverage, extractive sentence selection) but kept in the embedding
# and BM25 token streams, where document frequency already discounts them.
# Leaving them in scoring was measurably harmful: "how long do I have to ask for
# a refund" matched "do not open a public ticket" on the words do/to/a.
STOPWORDS = frozenset(
    """
    a an and are as at be been being but by can could did do does doing for from
    had has have having he her here hers him his how i if in into is it its just
    me more most my no nor not of off on once only or other our out over own same
    she should so some such than that the their them then there these they this
    those through to too under until up very was we were what when where which
    while who whom why will with would you your
    """.split()
)


# Suffix folding so that "refund" matches "refunds" and "issue" matches "issued".
# This is not a full Porter stemmer and does not need to be: it only has to be
# *consistent* between the query and the document, which is the only thing that
# affects matching. Anything more aggressive started merging unrelated words on
# this corpus ("billing"/"billet"), so the rules stay deliberately narrow.
_PLURAL_EXCEPTIONS = ("ss", "us", "is")


def stem(token: str) -> str:
    """Conservative suffix folding, consistent between query and document."""
    if len(token) <= 3 or token.isdigit():
        return token

    t = token

    if t.endswith("ies") and len(t) > 4:
        t = t[:-3] + "y"
    elif t.endswith(("sses", "shes", "ches", "xes", "zes")):
        t = t[:-2]
    elif not t.endswith(_PLURAL_EXCEPTIONS) and t.endswith("s"):
        t = t[:-1]

    for suffix in ("ing", "ed"):
        if t.endswith(suffix) and len(t) - len(suffix) >= 4:
            t = t[: -len(suffix)]
            # "shipped" -> "shipp" -> "ship"
            if len(t) > 3 and t[-1] == t[-2] and t[-1] not in "aeiou":
                t = t[:-1]
            break

    # Fold a silent trailing "e" so "issue" and "issued" converge on one form.
    if len(t) > 4 and t.endswith("e") and not t.endswith("ee"):
        t = t[:-1]

    return t


def tokenize(text: str) -> list[str]:
    return _WORD.findall(text.lower())


def content_tokens(text: str) -> list[str]:
    """Tokens that actually carry meaning for a support question."""
    return [
        stem(t) for t in tokenize(text) if t not in STOPWORDS and len(t) > 1
    ]


@lru_cache(maxsize=50_000)
def content_token_set(text: str) -> frozenset[str]:
    """Cached set form of `content_tokens`.

    Chunk text does not change after ingest, so re-stemming the same chunk on
    every query is pure waste. On the reference corpus this memoisation is what
    keeps p50 latency in the sub-millisecond range instead of ~4 ms, and the
    bound stops the cache from growing without limit on a long-lived server.
    """
    return frozenset(content_tokens(text))


class Embedder(Protocol):
    dim: int

    def embed(self, texts: list[str]) -> np.ndarray: ...


class HashingEmbedder:
    """Hashing trick over word unigrams + bigrams, L2-normalised.

    Deterministic across processes (md5, not Python's salted hash), which is
    what makes persisted indexes reproducible.
    """

    def __init__(self, dim: int = 512) -> None:
        if dim <= 0:
            raise ValueError("dim must be positive")
        self.dim = dim

    def _bucket(self, token: str) -> int:
        digest = hashlib.md5(token.encode("utf-8")).digest()
        return int.from_bytes(digest[:4], "little") % self.dim

    def embed(self, texts: list[str]) -> np.ndarray:
        out = np.zeros((len(texts), self.dim), dtype=np.float32)
        for row, text in enumerate(texts):
            tokens = tokenize(text)
            grams = tokens + [f"{a}_{b}" for a, b in zip(tokens, tokens[1:])]
            counts: dict[str, int] = {}
            for gram in grams:
                counts[gram] = counts.get(gram, 0) + 1
            for gram, count in counts.items():
                out[row, self._bucket(gram)] += 1.0 + math.log(count)
            norm = float(np.linalg.norm(out[row]))
            if norm > 0:
                out[row] /= norm
        return out


class OpenAIEmbedder:
    """Thin wrapper so the interface stays identical. Imported lazily."""

    def __init__(self, api_key: str, model: str = "text-embedding-3-small") -> None:
        from openai import OpenAI

        self._client = OpenAI(api_key=api_key)
        self._model = model
        self.dim = 1536

    def embed(self, texts: list[str]) -> np.ndarray:
        response = self._client.embeddings.create(model=self._model, input=texts)
        vectors = np.array([item.embedding for item in response.data], dtype=np.float32)
        norms = np.linalg.norm(vectors, axis=1, keepdims=True)
        norms[norms == 0] = 1.0
        return vectors / norms


def get_embedder(provider: str, dim: int = 512, api_key: str | None = None,
                 model: str = "text-embedding-3-small") -> Embedder:
    if provider == "hashing":
        return HashingEmbedder(dim=dim)
    if provider == "openai":
        if not api_key:
            raise ValueError("RAG_OPENAI_API_KEY is required for the openai embedder")
        return OpenAIEmbedder(api_key=api_key, model=model)
    raise ValueError(f"unknown embedding provider: {provider}")
