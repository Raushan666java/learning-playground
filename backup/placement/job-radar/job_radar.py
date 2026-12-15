"""Job radar: find live roles on employers' own ATS boards.

Run:  python job_radar.py                 # India only (default)
      python job_radar.py --remote        # also location-agnostic remote
      python job_radar.py --company gitlab
      python job_radar.py --all           # no filters, just everything
      python job_radar.py --max-age 10    # posted in the last 10 days

What this does, and what it deliberately does not do.

It DOES:
  - query the public job-board APIs that Greenhouse, Lever and Ashby expose
    (the same endpoints the company's own careers page calls)
  - normalise them into one shape
  - filter to roles that match a 3-year backend/AI profile in India or remote
  - for Greenhouse roles, fetch the detail record to get `first_published` and
    `application_deadline`, because the list endpoint only exposes `updated_at`
    and "last modified" is not "posted"
  - flag a role EXPIRED when its own deadline has passed
  - write a markdown table you can work through

It does NOT submit applications. Auto-submitting violates the terms of service
of LinkedIn, Naukri and most ATS portals, gets accounts restricted, and - the
real problem - it produces the exact behaviour that hires worst: high volume,
no tailoring, no idea which role you applied to. A hiring manager can tell.

The bottleneck was never typing speed. It was not knowing which of 4,600
listings were real, recent, still open, and relevant. That is what this removes.
"""

from __future__ import annotations

import argparse
import json
import re
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, asdict
from datetime import date, datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent

# ---------------------------------------------------------------------------
# Filters - tuned for a 3-year backend engineer moving into AI
# ---------------------------------------------------------------------------

TITLE_INCLUDE = re.compile(
    r"\b(ai|ml|machine learning|llm|genai|generative|nlp|applied scientist|"
    r"data scientist|data engineer|backend|back-end|python|platform engineer|"
    r"software engineer|software developer|full[- ]?stack|mlops)\b",
    re.IGNORECASE,
)

# Levels and functions that will not interview a 3-year backend/AI candidate.
TITLE_EXCLUDE = re.compile(
    r"\b(staff|principal|director|vp|head of|chief|manager|intern|internship|"
    r"new grad|graduate|entry level|recruiter|account executive|sales|marketing|"
    r"solutions (engineer|consultant)|customer engineer|support engineer|"
    r"technical writer|product manager|designer|analyst)\b",
    re.IGNORECASE,
)

# India-based roles.
INDIA = re.compile(
    r"(india|bengaluru|bangalore|hyderabad|pune|mumbai|gurgaon|gurugram|"
    r"noida|delhi|chennai|patna)",
    re.IGNORECASE,
)
GLOBAL_REMOTE = re.compile(r"(remote|anywhere|worldwide|distributed)", re.IGNORECASE)

# "Remote - US" is not remote for someone in Patna. Anything naming a region you
# cannot work from is filtered out, even if the word "remote" appears.
NOT_WORKABLE = re.compile(
    r"(uk|united kingdom|emea|europe|poland|germany|france|spain|netherlands|"
    r"canada|united states|u\.s\.|usa|\bus\b|macedonia|brazil|mexico|singapore|"
    r"australia|japan|korea|apac|san francisco|new york|seattle|chicago|austin|"
    r"boston|denver|los angeles|nyc|bay area|palo alto|mountain view|toronto)",
    re.IGNORECASE,
)


def location_bucket(location: str) -> str | None:
    """'india', 'remote', or None if not workable from India."""
    if INDIA.search(location):
        return "india"
    if GLOBAL_REMOTE.search(location) and not NOT_WORKABLE.search(location):
        return "remote"
    return None


@dataclass
class Job:
    company: str
    title: str
    location: str
    url: str
    ats: str = ""
    job_id: str = ""
    posted: str | None = None          # first published, when the board tells us
    updated: str | None = None         # last modified, always available
    deadline: str | None = None        # application_deadline, when published
    age_days: int | None = None

    def status(self) -> str:
        if self.deadline:
            left = (date.fromisoformat(self.deadline) - date.today()).days
            if left < 0:
                return "EXPIRED"
            if left <= 7:
                return f"closes in {left}d"
        return "open"

    def key(self) -> str:
        return self.url.rstrip("/").lower()


# ---------------------------------------------------------------------------
# Adapters - one per ATS. Each returns a list of normalised dicts.
# ---------------------------------------------------------------------------


def http_json(url: str, timeout: int = 20, attempts: int = 3):
    """GET JSON, retrying transient failures.

    Public job boards time out occasionally under normal load - one flaky
    response should not silently remove a company from the results.
    """
    last: Exception | None = None
    for attempt in range(attempts):
        request = urllib.request.Request(
            url,
            headers={
                "User-Agent": "Mozilla/5.0 (job-radar)",
                "Accept": "application/json",
            },
        )
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                return json.loads(response.read().decode("utf-8", "replace"))
        except (urllib.error.HTTPError,) as exc:
            if exc.code < 500:
                raise
            last = exc
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            last = exc
        if attempt + 1 < attempts:
            time.sleep(1.5 * (attempt + 1))
    assert last is not None
    raise last


def parse_date(value) -> str | None:
    if value is None:
        return None
    if isinstance(value, (int, float)):
        # Lever returns epoch milliseconds.
        return datetime.fromtimestamp(value / 1000, tz=timezone.utc).date().isoformat()
    text = str(value).replace("Z", "+00:00")
    try:
        return datetime.fromisoformat(text).date().isoformat()
    except ValueError:
        return None


def age_of(iso: str | None) -> int | None:
    if not iso:
        return None
    posted = datetime.fromisoformat(iso).replace(tzinfo=timezone.utc)
    return (datetime.now(timezone.utc) - posted).days


def fetch_greenhouse(slug: str) -> list[dict]:
    payload = http_json(f"https://boards-api.greenhouse.io/v1/boards/{slug}/jobs")
    out = []
    for job in payload.get("jobs", []):
        out.append(
            {
                "company": slug,
                "ats": "greenhouse",
                "job_id": str(job.get("id", "")),
                "title": job.get("title", ""),
                "location": (job.get("location") or {}).get("name", ""),
                "url": job.get("absolute_url", ""),
                # The list endpoint has no first_published. Do not pretend it does.
                "posted": None,
                "updated": parse_date(job.get("updated_at")),
            }
        )
    return out


def fetch_lever(slug: str) -> list[dict]:
    payload = http_json(f"https://api.lever.co/v0/postings/{slug}?mode=json")
    out = []
    for job in payload:
        categories = job.get("categories") or {}
        created = parse_date(job.get("createdAt"))
        out.append(
            {
                "company": slug,
                "ats": "lever",
                "job_id": str(job.get("id", "")),
                "title": job.get("text", ""),
                "location": categories.get("location", "") or "",
                "url": job.get("hostedUrl", ""),
                "posted": created,
                "updated": created,
            }
        )
    return out


def fetch_ashby(slug: str) -> list[dict]:
    payload = http_json(f"https://api.ashbyhq.com/posting-api/job-board/{slug}")
    out = []
    for job in payload.get("jobs", []):
        if job.get("isListed") is False:
            continue
        locations = [job.get("location") or ""]
        for extra in job.get("secondaryLocations") or []:
            if isinstance(extra, dict):
                locations.append(extra.get("location", "") or "")
        published = parse_date(job.get("publishedAt"))
        out.append(
            {
                "company": slug,
                "ats": "ashby",
                "job_id": str(job.get("id", "")),
                "title": job.get("title", ""),
                "location": ", ".join(x for x in locations if x),
                "url": job.get("jobUrl", ""),
                "posted": published,
                "updated": published,
            }
        )
    return out


ADAPTERS = {
    "greenhouse": fetch_greenhouse,
    "lever": fetch_lever,
    "ashby": fetch_ashby,
}


def fetch_detail(ats: str, slug: str, job_id: str) -> dict:
    """Full record for one posting. Only Greenhouse needs a second call."""
    if ats == "greenhouse":
        return http_json(
            f"https://boards-api.greenhouse.io/v1/boards/{slug}/jobs/{job_id}"
        )
    return {}


def enrich_greenhouse(jobs: list[Job], workers: int = 8) -> None:
    """Fill in first_published + application_deadline for Greenhouse rows.

    Cheap enough on the filtered set (tens of rows). Doing it on all 4,600
    postings would be thousands of requests for data nobody reads.
    """
    targets = [j for j in jobs if j.ats == "greenhouse" and j.job_id]

    def one(job: Job) -> None:
        try:
            detail = fetch_detail("greenhouse", job.company, job.job_id)
        except (urllib.error.URLError, TimeoutError, ValueError):
            return
        job.posted = parse_date(detail.get("first_published")) or job.posted
        job.deadline = parse_date(detail.get("application_deadline"))

    with ThreadPoolExecutor(max_workers=workers) as pool:
        list(pool.map(one, targets))

    for job in targets:
        job.age_days = age_of(job.posted)


# ---------------------------------------------------------------------------
# Collection
# ---------------------------------------------------------------------------


def collect(boards: list[dict]) -> tuple[list[Job], list[str]]:
    jobs: list[Job] = []
    errors: list[str] = []

    for board in boards:
        ats, slug = board["ats"], board["slug"]
        adapter = ADAPTERS.get(ats)
        if adapter is None:
            errors.append(f"{ats}/{slug}: unsupported ats")
            continue
        try:
            for raw in adapter(slug):
                if not raw["url"]:
                    continue
                jobs.append(
                    Job(
                        company=slug,
                        title=raw["title"],
                        location=raw["location"],
                        url=raw["url"],
                        ats=ats,
                        job_id=raw["job_id"],
                        posted=raw["posted"],
                        updated=raw["updated"],
                        age_days=age_of(raw["posted"] or raw["updated"]),
                    )
                )
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, ValueError) as exc:
            errors.append(f"{ats}/{slug}: {type(exc).__name__}")

    return jobs, errors


def matches(job: Job, buckets: set[str]) -> bool:
    if not TITLE_INCLUDE.search(job.title):
        return False
    if TITLE_EXCLUDE.search(job.title):
        return False
    return location_bucket(job.location) in buckets


# ---------------------------------------------------------------------------
# Output
# ---------------------------------------------------------------------------


def to_markdown(jobs: list[Job], total: int, errors: list[str], buckets: set[str]) -> str:
    lines = [
        "# Job radar",
        "",
        f"Generated {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}",
        "",
        f"- fetched **{total}** postings from the employers' own boards",
        f"- matched **{len(jobs)}** after title + location filters "
        f"({', '.join(sorted(buckets))})",
        "",
        "| Company | Role | Location | Posted | Status | Link |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for job in jobs:
        posted = "unknown" if job.age_days is None else f"{job.age_days}d ago"
        lines.append(
            f"| {job.company} | {job.title} | {job.location or '-'} | {posted} "
            f"| {job.status()} | [apply]({job.url}) |"
        )
    lines.append("")
    lines.append(
        "> `Posted` is first-published where the board exposes it (Lever, Ashby) "
        "or where the Greenhouse detail record provides `first_published`. "
        "`Status` is only as good as the board: a blank deadline means the "
        "employer did not publish one, not that the role never expires."
    )
    if errors:
        lines += ["", "## Boards that failed", ""]
        lines += [f"- {e}" for e in errors]
    lines.append("")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--all", action="store_true", help="skip filters")
    parser.add_argument("--remote", action="store_true",
                        help="also include location-agnostic remote roles")
    parser.add_argument("--limit", type=int, default=60)
    parser.add_argument("--company", default=None,
                        help="only this board slug, e.g. gitlab")
    parser.add_argument("--max-age", type=int, default=None,
                        help="drop postings older than N days")
    parser.add_argument("--out", default=str(HERE / "latest.md"))
    args = parser.parse_args()

    config = json.loads((HERE / "boards.json").read_text(encoding="utf-8"))
    boards = config["boards"]
    if args.company:
        boards = [b for b in boards if b["slug"] == args.company]
        if not boards:
            raise SystemExit(f"no board named {args.company!r}")
    jobs, errors = collect(boards)

    total = len(jobs)
    buckets = {"india", "remote"} if args.remote else {"india"}
    if not args.all:
        jobs = [j for j in jobs if matches(j, buckets)]
    if args.max_age is not None:
        jobs = [j for j in jobs if j.age_days is not None and j.age_days <= args.max_age]

    # Newest first; unknown dates last.
    jobs.sort(key=lambda j: (j.age_days is None, j.age_days or 0))
    jobs = jobs[: args.limit]

    # One extra request per Greenhouse row to learn when it was really posted.
    enrich_greenhouse(jobs)
    jobs.sort(key=lambda j: (j.age_days is None, j.age_days or 0))

    Path(args.out).write_text(
        to_markdown(jobs, total, errors, buckets), encoding="utf-8"
    )
    Path(HERE / "latest.json").write_text(
        json.dumps([{**asdict(j), "status": j.status()} for j in jobs], indent=2),
        encoding="utf-8",
    )

    print(f" boards queried : {len(boards)}")
    print(f" postings seen  : {total}")
    print(f" matched        : {len(jobs)}   (buckets: {', '.join(sorted(buckets))})")
    if errors:
        print(f" board errors   : {len(errors)} ({', '.join(errors[:3])})")
    print()
    for job in jobs:
        age = "  ?" if job.age_days is None else f"{job.age_days:>3}d"
        print(
            f" {age}  {job.company:<12} {job.title[:60]:<60} "
            f"{job.location[:26]:<26} {job.status()}"
        )
    print(f"\n written to {args.out}")


if __name__ == "__main__":
    main()
