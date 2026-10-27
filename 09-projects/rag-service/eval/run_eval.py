"""Retrieval evaluation harness.

Reports two configurations over the same corpus so the delta is attributable to a
specific design choice rather than to the corpus:

  baseline : dense vector search only
  hybrid   : dense + BM25, RRF fusion, then the reranker

Metrics: recall@k, MRR, nDCG@k (binary relevance, one relevant document per query),
plus latency percentiles for the full hybrid path.

Usage:
    python eval/run_eval.py
    python eval/run_eval.py --top-k 5 --json
"""

from __future__ import annotations

import argparse
import json
import math
import statistics
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app.config import Settings  # noqa: E402
from app.pipeline import RAGPipeline  # noqa: E402


def load_corpus(corpus_dir: Path) -> list[tuple[str, str]]:
    documents = []
    for path in sorted(corpus_dir.glob("*.md")):
        documents.append((path.name, path.read_text(encoding="utf-8")))
    if not documents:
        raise SystemExit(f"no documents found in {corpus_dir}")
    return documents


def load_queries(path: Path) -> list[dict]:
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line:
            rows.append(json.loads(line))
    return rows


def recall_at_k(found: list[str], expected: str, k: int) -> float:
    return 1.0 if expected in found[:k] else 0.0


def reciprocal_rank(found: list[str], expected: str) -> float:
    for position, doc_id in enumerate(found, start=1):
        if doc_id == expected:
            return 1.0 / position
    return 0.0


def ndcg_at_k(found: list[str], expected: str, k: int) -> float:
    for position, doc_id in enumerate(found[:k], start=1):
        if doc_id == expected:
            return 1.0 / math.log2(position + 1)
    return 0.0


def percentile(values: list[float], pct: float) -> float:
    if not values:
        return 0.0
    ordered = sorted(values)
    index = min(len(ordered) - 1, max(0, round((pct / 100) * (len(ordered) - 1))))
    return ordered[index]


def run(top_k: int) -> dict:
    settings = Settings(
        embedding_provider="hashing",
        answerer="extractive",
        top_k=top_k,
    )
    pipeline = RAGPipeline(settings=settings)

    corpus = load_corpus(ROOT / "data" / "corpus")
    for doc_id, text in corpus:
        pipeline.ingest(doc_id, text)

    queries = load_queries(ROOT / "eval" / "dataset.jsonl")

    hybrid_hits, dense_hits = [], []
    latencies: list[float] = []
    citation_hits = 0

    for row in queries:
        expected = row["expected_doc"]

        started = time.perf_counter()
        results = pipeline.search(row["question"], top_k=top_k)
        latencies.append((time.perf_counter() - started) * 1000)

        hybrid_hits.append([r["doc_id"] for r in results])

        query_vector = pipeline.embedder.embed([row["question"]])[0]
        dense = pipeline.store.search(query_vector, k=top_k)
        dense_hits.append([pipeline.store.chunks[i].doc_id for i, _ in dense])

        answer = pipeline.query(row["question"], top_k=top_k)
        if any(c.startswith(expected) for c in answer["citations"]):
            citation_hits += 1

    def summarise(hits: list[list[str]]) -> dict:
        n = len(queries)
        return {
            f"recall@{top_k}": round(sum(recall_at_k(h, q["expected_doc"], top_k)
                                        for h, q in zip(hits, queries)) / n, 4),
            "mrr": round(sum(reciprocal_rank(h, q["expected_doc"])
                             for h, q in zip(hits, queries)) / n, 4),
            f"ndcg@{top_k}": round(sum(ndcg_at_k(h, q["expected_doc"], top_k)
                                       for h, q in zip(hits, queries)) / n, 4),
        }

    return {
        "corpus_documents": len(corpus),
        "chunks": len(pipeline.store),
        "queries": len(queries),
        "top_k": top_k,
        "baseline_dense_only": summarise(dense_hits),
        "hybrid_reranked": summarise(hybrid_hits),
        "citation_hit_rate": round(citation_hits / len(queries), 4),
        "latency_ms": {
            "p50": round(statistics.median(latencies), 2),
            "p95": round(percentile(latencies, 95), 2),
            "max": round(max(latencies), 2),
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--top-k", type=int, default=5)
    parser.add_argument("--json", action="store_true", help="print raw JSON only")
    args = parser.parse_args()

    report = run(args.top_k)

    if args.json:
        print(json.dumps(report, indent=2))
        return

    print("=" * 58)
    print(" RAG retrieval evaluation")
    print("=" * 58)
    print(f" corpus docs : {report['corpus_documents']}")
    print(f" chunks      : {report['chunks']}")
    print(f" queries     : {report['queries']}   top_k = {report['top_k']}")
    print("-" * 58)
    print(f" {'metric':<14}{'dense only':>14}{'hybrid':>14}")
    for metric in report["baseline_dense_only"]:
        base = report["baseline_dense_only"][metric]
        hyb = report["hybrid_reranked"][metric]
        print(f" {metric:<14}{base:>14.4f}{hyb:>14.4f}")
    print("-" * 58)
    print(f" citation hit rate : {report['citation_hit_rate']:.4f}")
    print(f" latency p50 / p95 : {report['latency_ms']['p50']} ms / "
          f"{report['latency_ms']['p95']} ms")
    print("=" * 58)


if __name__ == "__main__":
    main()
