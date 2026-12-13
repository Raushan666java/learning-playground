"""BM25, implemented from scratch. No dependencies.

You are not learning BM25 to use it. You are learning it because it is the thing
that saves you when a user asks about "error E4021" and your embedding model
returns three documents about billing.

BM25 is a keyword ranker. Its scoring has three ideas in it:

  1. Rare words matter more than common words.     -> IDF
  2. Longer documents contain more words by luck.  -> length normalisation, b
  3. A word repeated 10 times is not 10x as useful. -> saturation, k1

That is the whole algorithm. If you can explain those three lines, you can
explain BM25 in an interview better than most people who use it daily.
"""

from __future__ import annotations

import math
import re
from collections import Counter
from dataclasses import dataclass

_TOKEN = re.compile(r"[a-z0-9]+(?:[._-][a-z0-9]+)*")

STOPWORDS = frozenset(
    """a an and are as at be been but by can could did do does for from had has have
    how i if in into is it its may might must no not of on or our should so than
    that the their them then there these they this to was we were what when where
    which while who why will with would you your""".split()
)


def tokenize(text: str) -> list[str]:
    """Lowercase, keep identifiers whole, drop stopwords.

    Keeping `4021` inside `e4021` matters: splitting on the letter would lose the
    only part of the token that carries meaning.
    """
    return [t for t in _TOKEN.findall(text.lower()) if t not in STOPWORDS]


@dataclass(frozen=True)
class Scored:
    chunk_id: str
    score: float


class BM25:
    def __init__(self, k1: float = 1.5, b: float = 0.75) -> None:
        self.k1 = k1
        self.b = b
        self._tokens: list[list[str]] = []
        self._ids: list[str] = []
        self._df: Counter[str] = Counter()
        self._avg_len: float = 0.0

    def fit(self, documents: list[tuple[str, str]]) -> "BM25":
        """documents: list of (chunk_id, text)."""
        self._ids = [doc_id for doc_id, _ in documents]
        self._tokens = [tokenize(text) for _, text in documents]
        self._df = Counter()
        for tokens in self._tokens:
            self._df.update(set(tokens))
        self._avg_len = (
            sum(len(t) for t in self._tokens) / len(self._tokens) if self._tokens else 0.0
        )
        return self

    def _idf(self, term: str) -> float:
        """BM25's probabilistic IDF, floored at zero.

        The floor matters: a term appearing in more than half the corpus gets a
        negative raw IDF, which would make it actively repel relevant chunks.
        Floors at a small positive number keep it neutral instead.
        """
        n = len(self._tokens)
        df = self._df.get(term, 0)
        return max(0.0, math.log((n - df + 0.5) / (df + 0.5) + 1.0))

    def search(self, query: str, k: int = 4) -> list[Scored]:
        terms = tokenize(query)
        if not terms:
            return []

        scores: list[float] = []
        for tokens in self._tokens:
            counts = Counter(tokens)
            length = len(tokens)
            score = 0.0
            for term in terms:
                tf = counts.get(term, 0)
                if not tf:
                    continue
                # saturation: repeated occurrences give diminishing returns
                denom = tf + self.k1 * (1 - self.b + self.b * length / (self._avg_len or 1))
                score += self._idf(term) * (tf * (self.k1 + 1)) / denom
            scores.append(score)

        ranked = sorted(
            (Scored(self._ids[i], s) for i, s in enumerate(scores) if s > 0),
            key=lambda item: (-item.score, item.chunk_id),
        )
        return ranked[:k]
