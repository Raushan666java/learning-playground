"""Internships: what is actually open, by country, from employers' own boards.

  python internships.py            # every board in boards.json
  python internships.py --all      # also include the grades job_radar drops

job_radar deliberately filters out intern/graduate/entry titles, because it was
tuned for a 3-year engineer hunting a full-time role. This answers the opposite
question, so it bypasses that filter and adds one thing job_radar does not
report: whether a role is workable from India or needs a visa.

The distinction that matters most here is not remote vs on-site. It is
"worldwide" vs "remote, but only in a region you cannot work from". A posting
that says "Remote - US" is not remote for someone in Patna, and a board that
says "Home based - Worldwide" is one of the rarest things on the internet.

Greenhouse list endpoints report last-modified, not first-published, so every
Greenhouse row is enriched before its age is reported. Without that step a
four-year-old evergreen requisition looks three months old.
"""

from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from pathlib import Path

from job_radar import collect, enrich_greenhouse, location_bucket

HERE = Path(__file__).resolve().parent

TITLE = re.compile(
    r"\b(intern|internship|trainee|apprentice|graduate|new ?grad|"
    r"university grad|co-?op|entry[- ]level|junior)\b",
    re.IGNORECASE,
)
# "Internal tools" and "International" are not internships.
FALSE_POS = re.compile(r"\binternal\b|\binternational\b", re.IGNORECASE)

WORLDWIDE = re.compile(r"worldwide|anywhere|home based - worldwide", re.IGNORECASE)
ASIA = re.compile(r"india|singapore|apac|asia|australia|japan|korea|seoul|sydney", re.IGNORECASE)


def classify(location: str) -> str:
    if WORLDWIDE.search(location):
        return "worldwide"
    bucket = location_bucket(location)
    if bucket == "india":
        return "india"
    if ASIA.search(location):
        return "asia (visa)"
    if bucket == "remote":
        return "remote, region-locked"
    return "on-site abroad"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--company", default=None, help="single board slug")
    parser.add_argument("--limit", type=int, default=40)
    args = parser.parse_args()

    config = json.loads((HERE / "boards.json").read_text(encoding="utf-8"))
    boards = config["boards"]
    if args.company:
        boards = [b for b in boards if b["slug"] == args.company]
        if not boards:
            raise SystemExit(f"no board named {args.company!r}")

    jobs, errors = collect(boards)
    hits = [j for j in jobs if TITLE.search(j.title) and not FALSE_POS.search(j.title)]

    print(f" scanned {len(jobs):,} postings across {len(boards)} boards"
          + (f" ({len(errors)} board error(s))" if errors else ""))
    print(f" intern / graduate / junior titled: {len(hits)}\n")

    if not hits:
        print(" none. either the boards are quiet or seasonal hiring is closed.")
        return

    # Real first-published dates. Greenhouse list rows only carry last-modified.
    enrich_greenhouse(hits, workers=10)

    groups: dict[str, list] = {}
    for job in hits:
        groups.setdefault(classify(job.location), []).append(job)

    order = ["worldwide", "india", "asia (visa)", "remote, region-locked", "on-site abroad"]
    for name in order:
        rows = groups.get(name)
        if not rows:
            continue
        rows.sort(key=lambda j: (j.age_days is None, j.age_days or 0))
        print(f"\n {name.upper()}  ({len(rows)})")
        print(" " + "-" * 96)
        for job in rows[: args.limit]:
            age = "?" if job.age_days is None else f"{job.age_days}d"
            print(f"  {age:>6}  {job.company:<12} {job.title[:46]:<46} {job.location[:26]}")
            if name in ("worldwide", "india", "asia (visa)"):
                print(f"          {job.url}")

    counts = Counter(classify(j.location) for j in hits)
    total = len(hits)
    print("\n" + "=" * 96)
    for name in order:
        if name in counts:
            print(f"  {name:<24} {counts[name]:>4}  {counts[name] / total:>5.0%}")
    print("=" * 96)
    print(" 'worldwide' is the only bucket you can apply to from Patna without a visa.")
    print(" Everything else needs relocation, sponsorship, or a passport and a stamp.")


if __name__ == "__main__":
    main()
