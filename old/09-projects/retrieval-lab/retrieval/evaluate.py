"""Evaluation: turn "it seems to work" into two numbers.

This is the file that gets you interviews. Every posting you shortlisted asks for
retrieval quality measurement. You now have it.

Ground truth here is (doc_id, page) rather than a chunk id, because chunk ids
change whenever you change a chunking strategy - and you want to compare
strategies. Page-level ground truth survives that.

Metrics implemented:

    Recall@k  did the correct page appear anywhere in the top k?
              The metric that matters for RAG: a chunk that is not retrieved
              can never be used to answer.

    MRR       mean of 1/rank of the first correct hit. Rewards putting the
              right page first, not just somewhere in the top k.

Both are computed per question and averaged. Run this file directly to print the
comparison table.
"""

from __future__ import annotations

from dataclasses import dataclass

from .chunking import Chunk, chunk_document, deduplicate
from .corpus import DOCUMENTS
from .hybrid import HybridIndex


@dataclass(frozen=True)
class Question:
    text: str
    doc_id: str
    page: int
    note: str = ""


# Fourteen questions, deliberately mixed. Read the `note` column: it tells you
# which retriever is supposed to win. If your hybrid does not beat BM25 on the
# paraphrase rows, your vector space is lexical - which, in this lab, it is.
QUESTIONS: tuple[Question, ...] = (
    Question("How long do card refunds take to settle?", "refund-policy", 2, "paraphrase"),
    Question("What does error E4021 mean?", "api-reference", 2, "exact token"),
    Question("What is the Enterprise rate limit and burst?", "api-reference", 3, "table"),
    Question("Who approves refunds above 25000 INR from UAE accounts?", "escalation", 2, "exact + name"),
    Question("How many documents per hour can the large cluster handle?", "product-spec", 2, "table"),
    Question("What happens if I reuse an idempotency key with a different payload?", "api-reference", 2, "paraphrase"),
    Question("Can I cancel after the order has shipped?", "refund-policy", 1, "paraphrase"),
    Question("What is the maximum upload size?", "product-spec", 1, "paraphrase"),
    Question("Who is the on-call engineer for the payments platform?", "escalation", 2, "paraphrase"),
    Question("What chunk size does the gateway recommend?", "product-spec", 3, "paraphrase"),
    # Hard rows: these share few or no tokens with the answer text. A lexical
    # retriever is expected to fail some of them. That failure is the lesson.
    Question("My money has not arrived after the approval - what do I do?", "refund-policy", 3, "zero overlap"),
    Question("Is a personalised item returnable?", "refund-policy", 3, "paraphrase"),
    Question("Which deployment has no failover?", "product-spec", 2, "exact token"),
    Question("What is the token lifetime before refresh?", "api-reference", 1, "paraphrase"),
)


def build_chunks(strategy: str = "structural") -> list[Chunk]:
    chunks: list[Chunk] = []
    for doc in DOCUMENTS:
        chunks.extend(chunk_document(doc, strategy=strategy, size=300))
    return chunks


def page_of(chunk_id: str) -> tuple[str, int]:
    """chunk_id looks like 'doc-id/p2/c0'."""
    doc_id, page_part = chunk_id.split("/")[:2]
    return doc_id, int(page_part[1:])


def recall_at_k(
    results: list[list[str]],
    k: int,
) -> float:
    """results: one ranked chunk_id list per question, in QUESTIONS order."""
    hits = 0
    for question, ranked in zip(QUESTIONS, results):
        wanted = (question.doc_id, question.page)
        if any(page_of(chunk_id) == wanted for chunk_id in ranked[:k]):
            hits += 1
    return hits / len(QUESTIONS)


def mrr(results: list[list[str]]) -> float:
    total = 0.0
    for question, ranked in zip(QUESTIONS, results):
        wanted = (question.doc_id, question.page)
        for position, chunk_id in enumerate(ranked, start=1):
            if page_of(chunk_id) == wanted:
                total += 1.0 / position
                break
    return total / len(QUESTIONS)


def run(strategy: str = "structural", k: int = 4) -> dict[str, dict[str, float]]:
    chunks = deduplicate(build_chunks(strategy))
    items = [(chunk.chunk_id, chunk.text) for chunk in chunks]

    index = HybridIndex().fit(items)

    lexical_results: list[list[str]] = []
    vector_results: list[list[str]] = []
    hybrid_results: list[list[str]] = []

    for question in QUESTIONS:
        lexical_results.append([hit.chunk_id for hit in index.bm25.search(question.text, k=k)])
        vector_results.append([hit.chunk_id for hit in index.vector.search(question.text, k=k)])
        hybrid_results.append([hit.chunk_id for hit in index.search(question.text, k=k)])

    return {
        "lexical (BM25)": {
            f"Recall@{k}": recall_at_k(lexical_results, k),
            "MRR": mrr(lexical_results),
        },
        "vector (hashed)": {
            f"Recall@{k}": recall_at_k(vector_results, k),
            "MRR": mrr(vector_results),
        },
        "hybrid (RRF)": {
            f"Recall@{k}": recall_at_k(hybrid_results, k),
            "MRR": mrr(hybrid_results),
        },
    }


def print_table(strategy: str = "structural", k: int = 4) -> None:
    results = run(strategy=strategy, k=k)
    chunks = deduplicate(build_chunks(strategy))
    print(f"strategy={strategy}  chunks={len(chunks)}  questions={len(QUESTIONS)}")
    print()
    print(f"{'retriever':<18} {'Recall@' + str(k):>10} {'MRR':>8}")
    print("-" * 38)
    for name, scores in results.items():
        print(f"{name:<18} {scores[f'Recall@{k}']:>10.2f} {scores['MRR']:>8.2f}")


if __name__ == "__main__":
    for candidate in ("fixed", "overlapping", "structural"):
        print_table(strategy=candidate)
        print()
