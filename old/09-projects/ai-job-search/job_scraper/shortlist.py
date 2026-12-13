#!/usr/bin/env python3
"""Dedupe the raw scrape into one shortlist, scored against the profile.

This is a deterministic first pass. It replaces nothing in `/rank` - it exists so
that a human (or an agent) reads 30 postings instead of 300, and so the filter
rules are visible and reviewable rather than buried in a prompt.

Usage:
    python job_scraper/shortlist.py            # write job_scraper/shortlist.json
    python job_scraper/shortlist.py --table    # also print a table
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "job_scraper" / "raw"
OUT = ROOT / "job_scraper" / "shortlist.json"

sys.path.insert(0, str(ROOT / "tools"))
from job_key import make_key  # noqa: E402

# ------------------------------------------------------------------ title rules

# Hard rejects: not the job, or a downgrade that cannot be reframed.
REJECT_TITLE = re.compile(
    r"\b("
    r"intern|internship|trainee|fresher|graduate program|apprentice|"
    r"sales|business development|account executive|account manager|"
    r"recruiter|talent|hr |human resource|"
    r"data entry|annotation|annotator|labell?er|content moderator|"
    r"trainer|faculty|lecturer|teacher|"
    r"support engineer|helpdesk|help desk|"
    r"qa |test engineer|"
    r"director|vp |vice president|head of|chief|"
    r"principal|distinguished|staff "
    r")\b",
    re.IGNORECASE,
)

# Titles that are plausibly the target.
STRONG_TITLE = re.compile(
    r"\b("
    r"ai engineer|genai|generative ai|llm|rag|"
    r"applied ai|ai application|ai developer|ai software|"
    r"machine learning engineer|ml engineer|mle\b|"
    r"ai platform|ai infrastructure|ai solutions|"
    r"forward deployed|solutions engineer|"
    r"automation engineer|"
    r"prompt engineer|conversational ai|agentic"
    r")",
    re.IGNORECASE,
)

# Adjacent, worth reading but not the first call.
MEDIUM_TITLE = re.compile(
    r"\b("
    r"python|backend|back-end|full.?stack|software engineer|"
    r"data engineer|data scientist|nlp|"
    r"technical consultant|solution architect|"
    r"platform engineer|devops|mlops"
    r")\b",
    re.IGNORECASE,
)

# Experience bands that are a realistic ask for 3 years.
SENIORITY_PENALTY = re.compile(r"\b(senior|sr\.?|lead|architect|manager)\b", re.IGNORECASE)
JUNIOR_BONUS = re.compile(r"\b(junior|jr\.?|associate|entry)\b", re.IGNORECASE)

# Location scoring. Remote is best (no relocation, widest net).
LOCATION_SCORE = [
    (re.compile(r"\bremote\b", re.I), 20, "remote"),
    (re.compile(r"bengaluru|bangalore", re.I), 18, "Bengaluru"),
    (re.compile(r"hyderabad", re.I), 16, "Hyderabad"),
    (re.compile(r"pune", re.I), 14, "Pune"),
    (re.compile(r"mumbai", re.I), 13, "Mumbai"),
    (re.compile(r"gurugram|gurgaon|noida|delhi|ncr", re.I), 11, "NCR"),
    (re.compile(r"dubai|abu dhabi|united arab emirates|\buae\b", re.I), 12, "UAE"),
]

UAE = re.compile(r"dubai|abu dhabi|united arab emirates|\buae\b|sharjah", re.I)


def load_raw() -> list[dict]:
    rows: list[dict] = []
    for path in sorted(RAW.glob("*.json")):
        try:
            raw = path.read_bytes()
        except OSError:
            continue
        # PowerShell's `>` redirection writes UTF-16LE; bun writes UTF-8.
        for encoding in ("utf-8", "utf-16"):
            try:
                payload = json.loads(raw.decode(encoding))
                break
            except (UnicodeDecodeError, json.JSONDecodeError):
                continue
        else:
            continue
        source = "freehire" if path.name.startswith("fh_") else "linkedin"
        market = path.stem.split("_")[1] if source == "freehire" else path.stem.split("_")[1]
        for item in payload.get("results", []):
            url = item.get("url") or item.get("applyUrl") or ""
            rows.append(
                {
                    "title": (item.get("title") or "").strip(),
                    "company": (item.get("company") or "").strip(),
                    "location": (item.get("location") or "").strip(),
                    "date": item.get("date") or item.get("published") or "",
                    "url": url,
                    "id": str(item.get("id") or ""),
                    "source": source,
                    "market_query": market,
                }
            )
    return rows


def location_score(location: str) -> tuple[int, str]:
    for pattern, score, label in LOCATION_SCORE:
        if pattern.search(location):
            return score, label
    # Unlabelled location: assume India, neutral.
    return 5, "other"


def score(row: dict) -> tuple[int, list[str]]:
    notes: list[str] = []
    total = 0

    if REJECT_TITLE.search(row["title"]):
        return -999, ["reject: title"]

    if STRONG_TITLE.search(row["title"]):
        total += 50
    elif MEDIUM_TITLE.search(row["title"]):
        total += 28
        notes.append("adjacent title")
    else:
        total += 5
        notes.append("title unclear")

    loc, label = location_score(row["location"])
    total += loc
    row["region"] = label

    if SENIORITY_PENALTY.search(row["title"]):
        total -= 10
        notes.append("senior-sounding")
    if JUNIOR_BONUS.search(row["title"]):
        total += 4

    if row["region"] == "UAE":
        notes.append("UAE: verify visa sponsorship")

    # Company signal: the target lists from search-queries.md.
    company = row["company"].lower()
    for strong in (
        "sarvam", "krutrim", "fractal", "quantiphi", "tiger analytics",
        "haptik", "observe.ai", "yellow.ai", "uniphore", "gupshup",
        "razorpay", "phonepe", "swiggy", "flipkart", "meesho", "groww",
        "zoho", "freshworks", "postman", "careem", "talabat", "noon",
        "g42", "core42", "presight", "ai71", "emirates nbd", "mashreq",
    ):
        if strong in company:
            total += 12
            notes.append(f"target employer: {strong}")
            break
    for services in ("infosys", "tcs", "wipro", "accenture", "cognizant", "capgemini", "deloitte", "ey ", "pwc"):
        if services in company:
            total += 4
            notes.append("services/GCC")
            break

    return total, notes


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--table", action="store_true")
    args = parser.parse_args()

    rows = load_raw()
    seen: dict[str, dict] = {}
    for row in rows:
        if not row["title"] or not row["company"]:
            continue
        key = make_key(row["company"], row["title"], row["url"])
        value, notes = score(row)
        row["score"] = value
        row["notes"] = notes
        row["key"] = key
        existing = seen.get(key)
        if existing is None or row["score"] > existing["score"]:
            seen[key] = row

    kept = [r for r in seen.values() if r["score"] > -999]
    kept.sort(key=lambda r: (-r["score"], r["company"], r["title"]))

    OUT.write_text(json.dumps({"count": len(kept), "jobs": kept}, indent=2), encoding="utf-8")

    print(f"raw rows       : {len(rows)}")
    print(f"unique postings: {len(seen)}")
    print(f"after rejects  : {len(kept)}")
    print(f"written        : {OUT}")

    if args.table:
        print()
        print(f"{'score':>5}  {'region':<10} {'company':<28} title")
        print("-" * 110)
        for row in kept[:40]:
            print(f"{row['score']:>5}  {row['region']:<10} {row['company'][:27]:<28} {row['title'][:48]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
