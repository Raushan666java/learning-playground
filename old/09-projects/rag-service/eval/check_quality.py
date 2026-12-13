"""CI quality gate.

Runs the same evaluation the README quotes and fails the build if retrieval or
citation quality drops below the committed thresholds. This is what stops a
"small fix" from silently making answers worse — the failure mode that normal
unit tests do not catch.

Usage:
    python eval/check_quality.py
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(ROOT / "eval") not in sys.path:
    sys.path.insert(0, str(ROOT / "eval"))

from run_eval import run  # noqa: E402

MRR_FLOOR = 0.95
NDCG_FLOOR = 0.95
CITATION_FLOOR = 0.95
TOP_K = 5


def main() -> int:
    report = run(TOP_K)
    hybrid = report["hybrid_reranked"]

    checks = [
        (f"mrr >= {MRR_FLOOR}", hybrid["mrr"], MRR_FLOOR),
        (f"ndcg@{TOP_K} >= {NDCG_FLOOR}", hybrid[f"ndcg@{TOP_K}"], NDCG_FLOOR),
        ("citation_hit_rate", report["citation_hit_rate"], CITATION_FLOOR),
    ]

    failed = False
    for name, value, floor in checks:
        status = "ok" if value >= floor else "FAIL"
        print(f"{status:<5} {name:<22} actual={value}")
        failed = failed or value < floor

    if failed:
        print("\nretrieval quality regressed against the committed baseline")
        return 1

    print("\nquality gate passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
