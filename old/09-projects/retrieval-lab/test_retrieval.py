"""Tests for the retrieval lab. No network, no API key, deterministic.

    python -m pytest test_retrieval.py -q

Every test here encodes a claim from the lesson. If a test fails, the claim in
the lesson is no longer true - which is the point of having them.
"""

from __future__ import annotations

import math

import pytest

from retrieval.bm25 import BM25, tokenize
from retrieval.chunking import (
    Chunk,
    chunk_fixed,
    chunk_overlapping,
    chunk_structural,
    deduplicate,
)
from retrieval.corpus import API_REFERENCE, REFUND_POLICY, Page
from retrieval.evaluate import QUESTIONS, mrr, page_of, recall_at_k
from retrieval.hybrid import reciprocal_rank_fusion
from retrieval.vector import DIM, VectorIndex, cosine, embed

# ------------------------------------------------------------------ chunking


def test_fixed_chunking_can_split_a_sentence_in_half() -> None:
    """The boundary bug, demonstrated rather than described.

    A sentence that straddles the cut appears in neither chunk in full, so no
    chunk can answer a question about it.
    """
    sentence = "the refund settles in five days"
    text = "A" * 90 + " " + sentence + " " + "B" * 90
    page = Page(number=1, text=text)
    chunks = chunk_fixed("doc", page, size=100)

    assert len(chunks) >= 2
    assert not any(sentence in chunk.text for chunk in chunks)


def test_overlapping_chunking_recovers_the_split_sentence() -> None:
    text = "A" * 90 + " the refund settles in five days " + "B" * 90
    page = Page(number=1, text=text)
    chunks = chunk_overlapping("doc", page, size=100, overlap=40)

    assert any("refund settles in five days" in chunk.text for chunk in chunks)


def test_overlap_creates_duplicate_text_across_chunks() -> None:
    """The cost nobody mentions: adjacent chunks share text."""
    page = Page(number=1, text="x" * 400)
    chunks = chunk_overlapping("doc", page, size=100, overlap=50)

    # last 50 chars of chunk 0 are the first 50 chars of chunk 1
    assert chunks[0].text[-50:] == chunks[1].text[:50]


def test_deduplicate_removes_identical_chunks() -> None:
    a = Chunk("a", "doc", 1, "same   text here", 0)
    b = Chunk("b", "doc", 1, "same text   here", 10)
    assert len(deduplicate([a, b])) == 1


def test_overlap_must_be_smaller_than_size() -> None:
    """Otherwise the step is zero and the loop never advances."""
    page = Page(number=1, text="hello")
    with pytest.raises(ValueError):
        chunk_overlapping("doc", page, size=100, overlap=100)


def test_every_chunk_carries_its_page_number() -> None:
    """This is what makes page-level citations survive retrieval."""
    chunks = chunk_structural(REFUND_POLICY.doc_id, REFUND_POLICY.pages[1], max_chars=200)
    assert chunks
    assert all(chunk.page == 2 for chunk in chunks)


def test_structural_chunking_keeps_a_table_paragraph_together() -> None:
    """The table block is shorter than the cap, so it must not be split."""
    page = REFUND_POLICY.pages[0]
    chunks = chunk_structural("doc", page, max_chars=2000)
    joined = "\n".join(chunk.text for chunk in chunks)
    assert "Refund and Cancellation Policy" in joined
    # one chunk holds the whole page, because it fits
    assert len(chunks) == 1


def test_structural_chunking_hard_cuts_an_oversized_paragraph() -> None:
    """Honest limitation: a paragraph bigger than the cap still splits."""
    page = Page(number=1, text="word " * 500)  # ~2500 chars, no blank lines
    chunks = chunk_structural("doc", page, max_chars=300)
    assert len(chunks) > 1
    assert all(len(chunk.text) <= 300 for chunk in chunks)


def test_chunk_ids_are_unique_within_a_page() -> None:
    page = Page(number=1, text="para one\n\npara two\n\npara three")
    chunks = chunk_structural("doc", page, max_chars=12)
    assert len({chunk.chunk_id for chunk in chunks}) == len(chunks)

# ---------------------------------------------------------------------- bm25


def test_tokenize_keeps_error_codes_whole() -> None:
    assert "e4021" in tokenize("What does E4021 mean?")


def test_tokenize_drops_stopwords() -> None:
    tokens = tokenize("what is the rate limit")
    assert "the" not in tokens
    assert "is" not in tokens
    assert "rate" in tokens


def test_bm25_ranks_the_exact_code_first() -> None:
    """The case that breaks dense retrieval, and the reason hybrid exists."""
    docs = [
        ("a", "E4021 Currency not supported for this merchant account"),
        ("b", "E4290 Rate limit exceeded, retry after Retry-After"),
        ("c", "Refunds take five to seven business days"),
    ]
    index = BM25().fit(docs)
    hits = index.search("What does error E4021 mean?", k=3)
    assert hits[0].chunk_id == "a"


def test_bm25_returns_nothing_for_an_unmatched_query() -> None:
    index = BM25().fit([("a", "refunds take five days")])
    assert index.search("kubernetes ingress", k=3) == []


def test_bm25_returns_nothing_for_an_empty_query() -> None:
    index = BM25().fit([("a", "refunds take five days")])
    assert index.search("the and of", k=3) == []


def test_bm25_idf_is_never_negative() -> None:
    """A term in every document must be neutral, not repelling."""
    index = BM25().fit([("a", "common word"), ("b", "common word")])
    assert index._idf("common") >= 0.0


def test_bm25_saturation_limits_repetition() -> None:
    """Repeating a term 10x must not score 10x one occurrence."""
    index = BM25().fit([("a", "refund"), ("b", "refund " * 10), ("c", "unrelated text")])
    once = index.search("refund", k=3)
    scores = {hit.chunk_id: hit.score for hit in once}
    assert scores["b"] / scores["a"] < 3.0


def test_bm25_is_deterministic_for_ties() -> None:
    index = BM25().fit([("b", "refund"), ("a", "refund")])
    assert [hit.chunk_id for hit in index.search("refund", k=2)] == ["a", "b"]

# -------------------------------------------------------------------- vector


def test_identical_text_has_cosine_one() -> None:
    vector = embed("refunds settle in five days")
    assert math.isclose(cosine(vector, vector), 1.0, rel_tol=1e-9)


def test_embeddings_are_normalised() -> None:
    vector = embed("refunds settle in five days")
    assert math.isclose(math.sqrt(sum(v * v for v in vector)), 1.0, rel_tol=1e-9)


def test_different_text_has_lower_similarity_than_same_text() -> None:
    a = embed("card refunds settle in five to seven business days")
    b = embed("card refunds settle in five to seven business days")
    c = embed("enterprise rate limit is six thousand per minute")
    assert cosine(a, b) > cosine(a, c)


def test_embedding_dimension_is_fixed() -> None:
    assert len(embed("anything at all")) == DIM


def test_empty_text_produces_a_zero_vector_not_an_error() -> None:
    """Normalising a zero vector would divide by zero; it must be handled."""
    vector = embed("the and of")
    assert len(vector) == DIM
    assert all(value == 0.0 for value in vector)


def test_vector_index_returns_at_most_k() -> None:
    index = VectorIndex()
    index.extend([(f"c{i}", f"document number {i} about refunds") for i in range(10)])
    assert len(index.search("document refunds", k=3)) == 3


def test_lexical_vectors_miss_morphological_variants() -> None:
    """A real limitation of a lexical vector space, and of hashed embeddings.

    "refund" and "refunds" are different tokens, so a query using one finds
    nothing for text using the other. A learned embedding model handles this
    because it was trained on meaning, not on token identity.
    """
    index = VectorIndex()
    index.add("a", "card refunds settle in five days")
    assert index.search("refund", k=1) == []
    assert index.search("refunds", k=1)[0].chunk_id == "a"


def test_vector_index_finds_the_matching_document() -> None:
    index = VectorIndex()
    index.add("refund", "card refunds settle in five to seven business days")
    index.add("limit", "enterprise rate limit is six thousand per minute")
    assert index.search("how long do refunds take", k=1)[0].chunk_id == "refund"

# -------------------------------------------------------------------- hybrid


def test_rrf_prefers_a_document_both_rankers_like() -> None:
    """The mechanism: agreement beats a single strong opinion."""
    fused = reciprocal_rank_fusion([
        ["only_bm25", "agreed"],
        ["agreed", "only_vector"],
    ])
    assert fused[0].chunk_id == "agreed"


def test_rrf_records_each_ranker_position() -> None:
    fused = reciprocal_rank_fusion([["a", "b"], ["b", "a"]])
    by_id = {item.chunk_id: item for item in fused}
    assert by_id["a"].rank_bm25 == 1
    assert by_id["a"].rank_vector == 2


def test_rrf_scores_are_symmetric_for_reversed_rankings() -> None:
    fused = reciprocal_rank_fusion([["a", "b"], ["b", "a"]])
    assert math.isclose(fused[0].score, fused[1].score, rel_tol=1e-12)


def test_rrf_handles_an_empty_ranking() -> None:
    assert reciprocal_rank_fusion([[], []]) == []
    assert [item.chunk_id for item in reciprocal_rank_fusion([["a"], []])] == ["a"]

# ---------------------------------------------------------------- evaluation


def test_page_of_parses_a_chunk_id() -> None:
    assert page_of("refund-policy/p2/c3") == ("refund-policy", 2)


def test_recall_counts_a_hit_anywhere_in_the_top_k() -> None:
    """Recall@k is about presence, not position. That is what makes it the RAG metric."""
    question = QUESTIONS[0]
    results = [["refund-policy/p9/c0"] for _ in QUESTIONS]
    results[0] = [f"{question.doc_id}/p{question.page}/c0"]
    assert recall_at_k(results, k=4) == pytest.approx(1 / len(QUESTIONS))


def test_recall_is_zero_when_nothing_matches() -> None:
    results = [["wrong-doc/p9/c0"] for _ in QUESTIONS]
    assert recall_at_k(results, k=4) == 0.0


def test_mrr_rewards_rank_one_over_rank_three() -> None:
    question = QUESTIONS[0]
    first = [["wrong/p1/c0"] for _ in QUESTIONS]
    first[0] = [f"{question.doc_id}/p{question.page}/c0"] + ["wrong/p1/c0"] * 3

    third = [["wrong/p1/c0"] for _ in QUESTIONS]
    third[0] = ["wrong/p1/c0", "wrong/p1/c1", f"{question.doc_id}/p{question.page}/c0"]

    assert mrr(first) > mrr(third)


def test_mrr_is_zero_when_no_correct_page_is_found() -> None:
    results = [["wrong-doc/p9/c0"] for _ in QUESTIONS]
    assert mrr(results) == 0.0


def test_every_question_points_at_a_real_page() -> None:
    """Guards the ground truth itself: a typo here silently fakes the benchmark."""
    from retrieval.corpus import DOCUMENTS

    pages = {(doc.doc_id, page.number) for doc in DOCUMENTS for page in doc.pages}
    for question in QUESTIONS:
        assert (question.doc_id, question.page) in pages, question
