"""Vector search mechanics, with an embedding you can read.

You cannot download a real embedding model here, and you should not want to for
this lesson. What you need to understand is the part that is the same no matter
which model you use:

    text -> vector -> normalise -> cosine similarity -> top-k

`HashedEmbedding` below is a real, used-in-production technique (feature
hashing). It maps words and word pairs into a fixed-size vector. It is honest
about what it is: a LEXICAL vector space. It captures which words you used, not
what you meant.

That distinction is the lesson. A learned model such as OpenAI's
text-embedding-3-small replaces the hashing with trained weights, so it captures
meaning instead of words. **Nothing else in this file changes.** The cosine
function, the normalisation, the index and the top-k are identical. That is why
"which embedding model" is a much smaller question than people think, and why
"how do you search the vectors" is a much bigger one.
"""

from __future__ import annotations

import hashlib
import math
from dataclasses import dataclass

from .bm25 import tokenize

DIM = 512


def _bucket(token: str) -> tuple[int, int]:
    """Hash a token to (index, sign).

    The sign matters. Without it, unrelated tokens that collide in the same
    bucket only ever add to each other's score, and the vector becomes biased
    upward. Signed hashing makes collisions cancel on average instead.
    """
    digest = hashlib.blake2b(token.encode("utf-8"), digest_size=8).digest()
    value = int.from_bytes(digest, "big")
    index = value % DIM
    sign = 1 if (value >> 63) & 1 else -1
    return index, sign


def embed(text: str) -> list[float]:
    """Feature-hashed bag of unigrams and bigrams, L2-normalised.

    Unigrams give recall (any matching word contributes).
    Bigrams give precision ("payment method" is not the same as "payment").
    """
    tokens = tokenize(text)
    vector = [0.0] * DIM

    for token in tokens:
        index, sign = _bucket(token)
        vector[index] += sign * 1.0

    for left, right in zip(tokens, tokens[1:]):
        index, sign = _bucket(f"{left}_{right}")
        vector[index] += sign * 0.5

    return _normalise(vector)


def _normalise(vector: list[float]) -> list[float]:
    norm = math.sqrt(sum(value * value for value in vector))
    if norm == 0.0:
        return vector
    return [value / norm for value in vector]


def cosine(a: list[float], b: list[float]) -> float:
    """Cosine similarity for already-normalised vectors is just a dot product.

    That is why production vector databases store normalised vectors and use dot
    product: it is one multiply-add per dimension instead of a division at the
    end, and it lets them use SIMD instructions.
    """
    return sum(x * y for x, y in zip(a, b))


@dataclass(frozen=True)
class Hit:
    chunk_id: str
    score: float


class VectorIndex:
    """A brute-force index. Deliberately not a real ANN index.

    Brute force is O(n) per query and fine to ~100k chunks. Above that you move
    to HNSW or IVF, and the trade changes from "slow" to "approximate": ANN
    indexes can miss a true nearest neighbour. If an interviewer asks why you
    would use one anyway, the answer is latency and cost, and you accept a small
    recall loss for it.
    """

    def __init__(self) -> None:
        self._ids: list[str] = []
        self._vectors: list[list[float]] = []

    def add(self, chunk_id: str, text: str) -> None:
        self._ids.append(chunk_id)
        self._vectors.append(embed(text))

    def extend(self, items: list[tuple[str, str]]) -> None:
        for chunk_id, text in items:
            self.add(chunk_id, text)

    def search(self, query: str, k: int = 4) -> list[Hit]:
        query_vector = embed(query)
        scores = [
            Hit(chunk_id, cosine(query_vector, vector))
            for chunk_id, vector in zip(self._ids, self._vectors)
        ]
        scores = [hit for hit in scores if hit.score > 0.0]
        scores.sort(key=lambda hit: (-hit.score, hit.chunk_id))
        return scores[:k]

    def __len__(self) -> int:
        return len(self._ids)
