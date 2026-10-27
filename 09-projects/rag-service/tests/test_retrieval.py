import numpy as np

from app.bm25 import BM25
from app.chunking import chunk_document
from app.embeddings import HashingEmbedder
from app.retrieval import hybrid_search, lexical_coverage, rerank, rrf_fuse
from app.store import VectorStore

DOCS = {
    "refund.md": "Refunds are issued within fourteen days of the initial charge. "
                 "Cancellation stops future renewals.",
    "ratelimit.md": "Growth keys allow one hundred requests per second with a burst "
                    "of two hundred. A rejected request returns HTTP 429.",
}


def build_store():
    embedder = HashingEmbedder(dim=512)
    store = VectorStore(dim=512)
    for doc_id, text in DOCS.items():
        chunks = chunk_document(doc_id, text, size=200, overlap=20)
        store.add(chunks, embedder.embed([c.text for c in chunks]))
    bm25 = BM25().fit([c.text for c in store.chunks])
    return store, bm25, embedder


def test_rrf_fuse_rewards_agreement_between_rankers():
    fused = rrf_fuse([[1, 2, 3], [2, 1, 3]], k=60)
    assert set(fused) == {1, 2, 3}
    assert fused[1] == fused[2]
    assert fused[1] > fused[3]


def test_rrf_fuse_requires_matching_weights():
    import pytest

    with pytest.raises(ValueError):
        rrf_fuse([[1], [2]], weights=[1.0])


def test_lexical_coverage_is_fraction_of_query_terms_present():
    assert lexical_coverage("refund window", "the refund window is short") == 1.0
    assert lexical_coverage("refund kubernetes", "the refund window") == 0.5
    assert lexical_coverage("", "anything") == 0.0


def test_hybrid_search_surfaces_the_rate_limit_document():
    store, bm25, embedder = build_store()
    query = "what HTTP status is returned when the rate limit is hit"
    results = hybrid_search(store, bm25, query, embedder.embed([query])[0], candidates=10)
    bm25.fit([c.text for c in store.chunks])
    reranked = rerank(query, results)
    assert reranked[0]["chunk"].doc_id == "ratelimit.md"


def test_rerank_blends_coverage_and_fused_score():
    store, bm25, embedder = build_store()
    query = "refund within fourteen days"
    results = hybrid_search(store, bm25, query, embedder.embed([query])[0], candidates=10)
    reranked = rerank(query, results, weight=0.5)
    assert reranked[0]["chunk"].doc_id == "refund.md"
    assert 0.0 <= reranked[0]["coverage"] <= 1.0
    assert reranked[0]["score"] >= reranked[-1]["score"]


def test_hybrid_search_on_empty_store_returns_empty():
    store = VectorStore(dim=8)
    bm25 = BM25().fit([])
    assert hybrid_search(store, bm25, "anything", np.zeros(8, dtype=np.float32)) == []


def test_stopwords_do_not_create_false_coverage():
    # Regression: this pair previously scored 1.0 because of "do", "to", "a", "for".
    question = "how long do I have to ask for a refund"
    unrelated = "Do not open a public support ticket for a vulnerability."
    assert lexical_coverage(question, unrelated) == 0.0


def test_relevant_sentence_still_matches_after_stopword_filtering():
    question = "how long do I have to ask for a refund"
    relevant = "Refunds are issued within fourteen days of the initial charge."
    assert lexical_coverage(question, relevant) > 0.0
