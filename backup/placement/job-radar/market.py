"""Market: measure the job market instead of guessing at it.

Run:  python market.py            # measure now, compare with the last snapshot
      python market.py --save     # write today's snapshot for next week's diff

The radar answers "what can I apply to". This answers "what does the market
actually look like", using the same 24 public boards as the sample.

Be honest about the sample: these are AI-first and developer-tool companies
that happen to publish on Greenhouse, Lever or Ashby. It is not the whole
Indian market. It is a fixed, repeatable sample, which is what makes the
week-over-week comparison meaningful at all.

What it reports:
  1. where the jobs are, by bucket (India / remote / not workable from India)
  2. how much of this sample is AI work versus ordinary backend work
  3. the seniority mix, because "AI is booming" is useless if every role
     wants 7 years
  4. how many India roles a 3-year candidate can actually enter
  5. the change since the previous snapshot
"""

from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from datetime import date
from pathlib import Path

from job_radar import (
    collect,
    enrich_greenhouse,
    location_bucket,
    TITLE_EXCLUDE,
)

HERE = Path(__file__).resolve().parent
SNAPSHOTS = HERE / "snapshots"

AI = re.compile(
    r"\b(ai|ml|machine learning|llm|genai|generative|nlp|applied scientist|"
    r"data scientist|mlops|agent|rag)\b",
    re.IGNORECASE,
)
BACKEND = re.compile(
    r"\b(backend|back-end|software engineer|software developer|platform engineer|"
    r"full[- ]?stack|python|infrastructure|sre|devops)\b",
    re.IGNORECASE,
)
DATA = re.compile(r"\b(data engineer|analytics engineer|data platform)\b", re.IGNORECASE)

SENIORITY = [
    ("intern", re.compile(r"\b(intern|internship|trainee)\b", re.IGNORECASE)),
    ("junior", re.compile(r"\b(junior|graduate|new grad|entry|associate|i{1,2}\b)", re.IGNORECASE)),
    ("staff+", re.compile(r"\b(staff|principal|distinguished|architect|fellow)\b", re.IGNORECASE)),
    ("manager", re.compile(r"\b(manager|director|head of|vp|chief)\b", re.IGNORECASE)),
    ("senior", re.compile(r"\b(senior|sr\.?|lead)\b", re.IGNORECASE)),
]


def family(title: str) -> str:
    if AI.search(title):
        return "ai/ml"
    if DATA.search(title):
        return "data"
    if BACKEND.search(title):
        return "backend"
    return "other"


def level(title: str) -> str:
    for name, pattern in SENIORITY:
        if pattern.search(title):
            return name
    return "unspecified"


def pct(part: int, whole: int) -> str:
    return f"{part / whole:.0%}" if whole else "-"


def bar(part: int, whole: int, width: int = 28) -> str:
    filled = round(width * part / whole) if whole else 0
    return "#" * filled + "." * (width - filled)


def previous_snapshot() -> dict | None:
    if not SNAPSHOTS.exists():
        return None
    files = sorted(SNAPSHOTS.glob("*.json"))
    return json.loads(files[-1].read_text(encoding="utf-8")) if files else None


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--save", action="store_true", help="write today's snapshot")
    parser.add_argument("--remote", action="store_true", help="include remote roles")
    args = parser.parse_args()

    config = json.loads((HERE / "boards.json").read_text(encoding="utf-8"))
    jobs, errors = collect(config["boards"])

    buckets = Counter(location_bucket(j.location) or "not workable" for j in jobs)
    total = len(jobs)

    print("=" * 78)
    print(f" market sample: {total:,} live postings from {len(config['boards'])} employers' own boards")
    print(f" measured {date.today().isoformat()}" + (f" | {len(errors)} board error(s)" if errors else ""))
    print("=" * 78)

    print("\n 1. WHERE THE JOBS ARE\n")
    for name, count in buckets.most_common():
        print(f"   {name:<14} {count:>6,}  {pct(count, total):>4}  {bar(count, total)}")
    print(
        "\n   India is a small slice of a board set that is mostly US-headquartered.\n"
        "   That is a property of this sample, not a claim about Indian hiring."
    )

    india = [j for j in jobs if location_bucket(j.location) == "india"]
    remote = [j for j in jobs if location_bucket(j.location) == "remote"]

    print("\n 2. WHAT KIND OF WORK IS ADVERTISED\n")
    print(f"   {'family':<12} {'all':>7} {'india':>7}")
    for fam in ("ai/ml", "backend", "data", "other"):
        all_n = sum(1 for j in jobs if family(j.title) == fam)
        ind_n = sum(1 for j in india if family(j.title) == fam)
        print(f"   {fam:<12} {all_n:>7,} {ind_n:>7,}")

    print("\n 3. SENIORITY MIX (all postings)\n")
    for name, _ in [("intern", 0), ("junior", 0), ("unspecified", 0), ("senior", 0), ("staff+", 0), ("manager", 0)]:
        count = sum(1 for j in jobs if level(j.title) == name)
        print(f"   {name:<12} {count:>6,}  {pct(count, total):>4}  {bar(count, total)}")

    print("\n 4. WHAT A 3-YEAR CANDIDATE CAN ACTUALLY ENTER\n")
    excluding = [j for j in jobs if TITLE_EXCLUDE.search(j.title)]
    engineering = ("ai/ml", "backend", "data")
    # Count only engineering families. A "Senior Specialist, Payroll" in Gurugram
    # is an India posting, but it is not a job this person can take, and counting
    # it would flatter the number.
    in_bucket = [j for j in india + remote if family(j.title) in engineering]
    enterable = [j for j in in_bucket if not TITLE_EXCLUDE.search(j.title)]
    print(f"   India + remote buckets           {len(india) + len(remote):>5,}")
    print(f"   ... that are engineering roles   {len(in_bucket):>5,}")
    print(f"   ... and open to 3 years          {len(enterable):>5,}")
    print(f"   of which AI/ML                   {sum(1 for j in enterable if family(j.title) == 'ai/ml'):>5,}")
    print(f"   filtered out as too senior       {len(excluding):>5,}  ({pct(len(excluding), total)} of everything)")

    if enterable:
        enrich_greenhouse(enterable[:40])
        fresh = [j for j in enterable if j.age_days is not None and j.age_days <= 14]
        print(f"   posted in the last 14 days    {len(fresh):>6,}")
        print("\n   the newest 12:\n")
        enterable.sort(key=lambda j: (j.age_days is None, j.age_days or 0))
        for j in enterable[:12]:
            age = "?" if j.age_days is None else f"{j.age_days}d"
            print(f"     {age:>4}  {j.company:<12} {j.title[:44]:<44} {j.location[:22]}")

    print("\n 5. THE HIRING COMPANIES, NOT THE JOBS\n")
    by_company = Counter(j.company for j in india)
    print(f"   {len(by_company)} of {len(config['boards'])} boards have any India posting")
    for name, count in by_company.most_common(10):
        print(f"   {name:<14} {count:>4} India postings")

    prev = previous_snapshot()
    if prev:
        print("\n 6. CHANGE SINCE LAST SNAPSHOT\n")
        for key, now in (
            ("total", total),
            ("india", len(india)),
            ("remote", len(remote)),
            ("enterable", len(enterable)),
        ):
            was = prev.get(key)
            if was is None:
                continue
            delta = now - was
            arrow = "=" if delta == 0 else ("+" if delta > 0 else "")
            print(f"   {key:<12} {was:>6,} -> {now:>6,}   {arrow}{delta}")
        print(f"   snapshot from {prev.get('date')}")

    if args.save:
        SNAPSHOTS.mkdir(exist_ok=True)
        path = SNAPSHOTS / f"{date.today().isoformat()}.json"
        path.write_text(
            json.dumps(
                {
                    "date": date.today().isoformat(),
                    "total": total,
                    "india": len(india),
                    "remote": len(remote),
                    "enterable": len(enterable),
                    "families": {
                        fam: sum(1 for j in jobs if family(j.title) == fam)
                        for fam in ("ai/ml", "backend", "data", "other")
                    },
                    "companies_with_india": len(by_company),
                },
                indent=2,
            ),
            encoding="utf-8",
        )
        print(f"\n snapshot written {path}")

    print("\n" + "=" * 78)
    print(" Read this as a sample, not a census. It is repeatable, which is what")
    print(" makes the week-over-week column worth more than any single number.")
    print("=" * 78)


if __name__ == "__main__":
    main()
