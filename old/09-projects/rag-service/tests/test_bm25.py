import numpy as np

from app.bm25 import BM25

DOCS = [
    "Refunds are issued within fourteen days of the initial charge.",
    "Growth keys allow one hundred requests per second with a burst of two hundred.",
    "Audit logs are retained for four hundred days on the enterprise plan.",
]


def test_bm25_ranks_exact_keyword_match_first():
    bm25 = BM25().fit(DOCS)
    scores = bm25.scores("requests per second burst")
    assert int(np.argmax(scores)) == 1


def test_bm25_ranks_refund_document_for_refund_query():
    bm25 = BM25().fit(DOCS)
    scores = bm25.scores("when are refunds issued")
    assert int(np.argmax(scores)) == 0


def test_bm25_returns_zeros_for_unknown_terms():
    bm25 = BM25().fit(DOCS)
    scores = bm25.scores("kubernetes helm chart")
    assert scores.sum() == 0


def test_bm25_handles_empty_corpus():
    bm25 = BM25().fit([])
    assert bm25.scores("anything").size == 0


def test_bm25_ignores_stopword_only_query_without_crashing():
    bm25 = BM25().fit(DOCS)
    scores = bm25.scores("the and of")
    assert scores.size == len(DOCS)
