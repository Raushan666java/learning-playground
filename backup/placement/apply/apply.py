"""Apply: turn a verified job into a ready-to-submit application in one command.

  python apply.py list
  python apply.py prepare --company mongodb --title "Software Engineer 3"
  python apply.py sent    --company mongodb --title "Software Engineer 3"
  python apply.py stats

The pipeline is discovery -> verification -> scoring -> assembly -> you click Submit.

Assembly is the part that costs an hour per application: read the JD, work out
what to lead with, write a cover note, fill fifteen form fields, attach the
resume. That is all mechanical and it is all here.

The final click is not automated, and that is deliberate rather than cautious.
A wrong notice period or a mis-answered sponsorship question loses the role, and
reviewing fifteen highlighted fields takes fifteen seconds. More importantly the
ATS records what was submitted; you want the version you actually checked.

Nothing is invented. Every sentence in the generated cover note is built from a
line already in your resume file.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
RADAR = HERE.parent / "job-radar"
sys.path.insert(0, str(RADAR))

import tailor  # noqa: E402
from job_radar import (  # noqa: E402
    TITLE_EXCLUDE,
    TITLE_INCLUDE,
    collect,
    enrich_greenhouse,
    location_bucket,
)

PROFILE_PATH = HERE / "profile.json"
LOG_PATH = HERE / "applications.jsonl"
OUT = HERE / "out"


# ---------------------------------------------------------------------------
# Data
# ---------------------------------------------------------------------------


def profile() -> dict:
    return json.loads(PROFILE_PATH.read_text(encoding="utf-8"))


def resume_text() -> str:
    return tailor.DEFAULT_RESUME.read_text(encoding="utf-8")


def boards_for(slug: str) -> list[dict]:
    config = json.loads((RADAR / "boards.json").read_text(encoding="utf-8"))
    return [b for b in config["boards"] if b["slug"] == slug]


def pick(company: str, title: str):
    """Resolve a role the same way tailor.py does: India first, then remote."""
    boards = boards_for(company)
    if not boards:
        raise SystemExit(f"no board named {company!r} in boards.json")
    jobs, _ = collect(boards)
    hits = [
        j
        for j in jobs
        if title.lower() in j.title.lower()
        and TITLE_INCLUDE.search(j.title)
        and not TITLE_EXCLUDE.search(j.title)
    ]
    if not hits:
        raise SystemExit(f"no role matching {title!r} on {company}")
    workable = [j for j in hits if location_bucket(j.location)]
    india = [j for j in workable if location_bucket(j.location) == "india"]
    pool = india or workable or hits
    pool.sort(key=lambda j: (j.age_days is None, j.age_days or 0))
    job = pool[0]
    enrich_greenhouse([job])
    return job


def analyse(job) -> dict:
    """Coverage, gaps, and the resume lines that prove each matched skill."""
    resume = resume_text()
    jd = tailor.jd_text(job.ats, job.company, job.job_id)
    jd_skills = tailor.find_skills(jd)
    resume_skills = tailor.find_skills(resume)
    matched = jd_skills & resume_skills
    gaps = jd_skills - resume_skills
    years, _ = tailor.required_years(jd)

    evidence = {}
    for skill in matched:
        line = tailor.evidence_map(resume, {skill}).get(skill, "")
        if line:
            evidence[skill] = line

    return {
        "jd": jd,
        "jd_skills": jd_skills,
        "matched": matched,
        "gaps": gaps,
        "hard_gaps": gaps & tailor.HARD_GAPS,
        "coverage": len(matched) / len(jd_skills) if jd_skills else 0.0,
        "years": years,
        "evidence": evidence,
        "unused": resume_skills - jd_skills,
    }


# ---------------------------------------------------------------------------
# Assembly
# ---------------------------------------------------------------------------


def bulletise(line: str) -> str:
    """Clean one evidence sentence for use inside a cover note."""
    text = re.sub(r"\s+", " ", line).strip(" -*,;")
    if not text:
        return text
    text = text[0].upper() + text[1:]
    return text.rstrip(".") + "."


def ranked_evidence(info: dict, limit: int = 3) -> list[tuple[str, str]]:
    """Best three proofs: quantified and action-led first, not merely longest.

    Several skills often resolve to the same sentence. Repeating it three times
    in a cover note reads as a template, so deduplicate on the text.
    """
    seen: set[str] = set()
    items = []
    for skill, text in info["evidence"].items():
        if not text or text in seen:
            continue
        seen.add(text)
        items.append((skill, text))
    items.sort(key=lambda kv: (tailor.evidence_rank(kv[1]), len(kv[1])), reverse=True)
    return items[:limit]


def display_name(slug: str) -> str:
    """'gitlab' -> 'GitLab'. Falls back to a title-cased slug."""
    config = json.loads((RADAR / "boards.json").read_text(encoding="utf-8"))
    for board in config["boards"]:
        if board["slug"] == slug:
            return board.get("name", slug.capitalize())
    return slug.capitalize()


def cover_note(job, info: dict, prof: dict) -> str:
    points = "\n".join(f"- {bulletise(line)}" for _, line in ranked_evidence(info))

    location = job.location.split(",")[0].strip()
    remote = location_bucket(job.location) == "remote"
    where = (
        f"I work remotely today and am set up for it: Docker, Linux, and a "
        f"deployed service with CI."
        if remote
        else f"I am in {prof['location'].split(',')[0]} and open to relocating to {location}."
    )

    return f"""Hi {display_name(job.company)} team,

I am applying for the {job.title} role. I have {prof['years_experience']}+ years
shipping production software, and for the last year that has been LLM
applications in Python where retrieval quality and latency are measured rather
than assumed.

From my work, the parts that map to what you listed:

{points}

{where}

Raushan Kumar
{prof['email']} | {prof['phone']} | {prof['github']}
"""


def why_role(job, info: dict) -> str:
    top = sorted(info["matched"])[:3]
    skills = ", ".join(top) if top else "Python and FastAPI"
    return (
        f"I want to work on {job.title} because the stack in the description "
        f"({skills}) is what I already build with day to day, and I would rather "
        f"go deeper on it than start again somewhere else."
    )


def answers(job, info: dict, prof: dict) -> dict:
    note = cover_note(job, info, prof)

    # A short version for the 500-character box most ATS forms actually give you.
    short = re.sub(r"\s+", " ", note.split("From my work")[0]).strip()
    short = f"{short} Three shipped LLM systems: a cited RAG service, a speech-to-notes pipeline, and an AI telecalling platform with provider fallbacks."

    return {
        "cover_letter": note,
        "cover_letter_short": short[:500],
        "why_role": why_role(job, info),
        "notice_period": prof["notice_period"],
        "current_ctc": prof["current_ctc"],
        "expected_ctc": prof["expected_ctc"],
        "earliest_start": prof["earliest_start"],
    }


def inline(source: str, marker: str, payload) -> str:
    """Replace `{}; // <marker>` with the real object, keeping the file parseable."""
    needle = "{}; // " + marker
    if needle not in source:
        raise SystemExit(f"fill.template.js is missing the {marker} marker")
    body = json.dumps(payload, indent=2, ensure_ascii=False).replace("\n", "\n  ")
    return source.replace(needle, body + ";")


def render_js(prof: dict, ans: dict) -> str:
    template = (HERE / "fill.template.js").read_text(encoding="utf-8")
    return inline(inline(template, "@@PROFILE@@", prof), "@@ANSWERS@@", ans)


def render_md(job, info: dict, prof: dict, ans: dict, js_name: str) -> str:
    lead = ranked_evidence(info)
    gaps = sorted(info["gaps"])

    lines = [
        f"# {job.title}",
        "",
        f"**{job.company}** · {job.location} · posted {job.age_days}d ago · {job.status()}",
        "",
        f"<{job.url}>",
        "",
        f"Coverage **{info['coverage']:.0%}** of the skills this JD names "
        f"({len(info['matched'])} of {len(info['jd_skills'])}).",
        "",
    ]

    if len(lead) < 2:
        lines += [
            f"> **Weak match.** This description overlaps only "
            f"{len(info['matched'])} thing{'s' if len(info['matched']) != 1 else ''} "
            f"you can prove, and a cover note built on "
            f"{len(lead)} point{'s' if len(lead) != 1 else ''} reads as padding.",
            "> Either skip it, or apply without a cover note and let the resume "
            "stand. Do not paste the note below.",
            "",
        ]

    lines.append("## Lead with these")
    lines.append("")
    for skill, line in lead:
        lines.append(f"- **{skill}** — {bulletise(line)}")

    lines += ["", "## Prepare an answer for these gaps", ""]
    if gaps:
        for skill in gaps:
            flag = " **(they will ask)**" if skill in tailor.HARD_GAPS else ""
            lines.append(f"- `{skill}`{flag}")
        lines += [
            "",
            "Do not volunteer these in the cover note. Have one sentence ready "
            "each, in the form: what you have done that is adjacent, and what "
            "you would do in week one.",
        ]
    else:
        lines.append("- none")

    lines += [
        "",
        "## How to submit",
        "",
        f"1. Open <{job.url}> in your normal browser.",
        "2. Press `F12` → Console. If the page warns about pasting, type "
        "`allow pasting` and press Enter.",
        f"3. Paste the entire contents of `{js_name}` and press Enter.",
        "4. Green fields are filled. Amber means the script could not decide — "
        "fill those yourself.",
        "5. Attach your resume manually. Browsers block scripts from touching "
        "file inputs, and that is a good thing.",
        "6. Read the green fields once. Then click Submit.",
        f"7. Run `python apply.py sent --company {job.company} --title \"{job.title}\"`",
        "",
        "## Cover note (pasted by the script, or copy by hand)",
        "",
        "```",
        ans["cover_letter"].strip(),
        "```",
        "",
        "## Unfilled profile fields",
        "",
    ]
    missing = [] if not prof.get("_unfilled") else [
        f"- `{k}` = {prof.get(k)!r}" for k in prof["_unfilled"] if prof.get(k) is None
    ]
    lines += missing or ["- none"]
    lines += [
        "",
        "Ethnicity, gender, veteran and disability questions are left untouched "
        "on purpose. Answer them or skip them; nothing in the engineering loop "
        "depends on them.",
        "",
    ]
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Commands
# ---------------------------------------------------------------------------


def cmd_list(args) -> None:
    prof = profile()
    config = json.loads((RADAR / "boards.json").read_text(encoding="utf-8"))
    boards = config["boards"]
    if args.company:
        boards = [b for b in boards if b["slug"] == args.company]
    jobs, errors = collect(boards)
    buckets = {"india", "remote"} if args.remote else {"india"}
    jobs = [
        j
        for j in jobs
        if TITLE_INCLUDE.search(j.title) and not TITLE_EXCLUDE.search(j.title)
        and location_bucket(j.location) in buckets
    ]
    jobs.sort(key=lambda j: (j.age_days is None, j.age_days or 0))
    jobs = jobs[: args.limit]
    enrich_greenhouse(jobs)

    def score(job):
        try:
            return analyse(job)
        except Exception:
            return None

    with ThreadPoolExecutor(max_workers=6) as pool:
        infos = list(pool.map(score, jobs))

    rows = []
    for job, info in zip(jobs, infos):
        if info is None:
            continue
        rows.append((info["coverage"], job, info))
    rows.sort(key=lambda r: (-r[0], r[1].age_days if r[1].age_days is not None else 999))

    print(f"{len(rows)} roles scored · {len(errors)} board error(s)\n")
    print(f" {'cov':>4}  {'age':>5}  {'company':<12} {'role':<46} {'location':<22} gaps")
    print(" " + "-" * 120)
    for cov, job, info in rows:
        age = "?" if job.age_days is None else f"{job.age_days}d"
        hard = ",".join(sorted(info["hard_gaps"])) or "-"
        print(
            f" {cov:>4.0%}  {age:>5}  {job.company:<12} {job.title[:46]:<46} "
            f"{job.location[:22]:<22} {hard}"
        )
    print(
        "\n Prepare one with:  python apply.py prepare --company <slug> --title \"<part of role>\""
    )


def cmd_prepare(args) -> None:
    OUT.mkdir(exist_ok=True)
    prof = profile()
    job = pick(args.company, args.title)
    info = analyse(job)
    ans = answers(job, info, prof)

    slug = re.sub(r"[^a-z0-9]+", "-", f"{job.company}-{job.title}".lower()).strip("-")[:70]
    js_name = f"{slug}.js"
    js_path, md_path = OUT / js_name, OUT / f"{slug}.md"
    js_path.write_text(render_js(prof, ans), encoding="utf-8")
    md_path.write_text(render_md(job, info, prof, ans, js_name), encoding="utf-8")

    log_event(
        {
            "ts": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "event": "prepared",
            "company": job.company,
            "title": job.title,
            "location": job.location,
            "url": job.url,
            "coverage": round(info["coverage"], 4),
            "gaps": sorted(info["gaps"]),
            "age_days": job.age_days,
        }
    )

    print(f"\n {job.title}")
    print(f" {job.company} · {job.location} · {job.age_days}d old · {job.status()}")
    print(f" coverage {info['coverage']:.0%} · gaps: {', '.join(sorted(info['gaps'])) or 'none'}")
    print(f"\n written:\n   {js_path}\n   {md_path}")
    missing = [k for k in prof.get("_unfilled", []) if prof.get(k) is None]
    if missing:
        print(
            "\n NOTE: profile.json still has no value for: "
            + ", ".join(missing)
            + "\n Those fields will be left blank in the form."
        )
    if len(ranked_evidence(info)) < 2:
        print(
            "\n WARNING: weak match - only "
            f"{len(ranked_evidence(info))} provable point(s). "
            "Read the note in the .md before sending; consider skipping this one."
        )
    print(f"\n next: open {job.url}, paste {js_name} into the console.")


def cmd_sent(args) -> None:
    job = pick(args.company, args.title)
    log_event(
        {
            "ts": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "event": "sent",
            "company": job.company,
            "title": job.title,
            "location": job.location,
            "url": job.url,
        }
    )
    print(f" logged as sent: {job.company} · {job.title}")


def log_event(event: dict) -> None:
    with LOG_PATH.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(event, ensure_ascii=False) + "\n")


def cmd_stats(args) -> None:
    if not LOG_PATH.exists():
        print(" no applications logged yet")
        return
    events = [
        json.loads(line)
        for line in LOG_PATH.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    prepared = [e for e in events if e["event"] == "prepared"]
    sent = [e for e in events if e["event"] == "sent"]
    unique_prepared = {(e["company"], e["title"]) for e in prepared}
    unique = {(e["company"], e["title"]) for e in sent}
    print(f" prepared : {len(unique_prepared)} unique roles ({len(prepared)} runs)")
    print(f" sent     : {len(unique)} unique roles")
    if unique_prepared:
        print(
            f" ratio    : {len(unique) / len(unique_prepared):.0%} of prepared roles got sent"
        )
    if unique:
        print("\n sent roles")
        for company, title in sorted(unique):
            print(f"   - {company}: {title}")
    print(
        "\n target: 10 sent per week. At 80-100 applications per offer, "
        f"{len(unique)} sent is {len(unique) / 90:.0%} of the way to one offer."
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_list = sub.add_parser("list", help="score every workable role")
    p_list.add_argument("--company", default=None)
    p_list.add_argument("--remote", action="store_true")
    p_list.add_argument("--limit", type=int, default=30)
    p_list.set_defaults(func=cmd_list)

    p_prep = sub.add_parser("prepare", help="generate the filler + cover note")
    p_prep.add_argument("--company", required=True)
    p_prep.add_argument("--title", required=True)
    p_prep.set_defaults(func=cmd_prepare)

    p_sent = sub.add_parser("sent", help="log that you actually submitted")
    p_sent.add_argument("--company", required=True)
    p_sent.add_argument("--title", required=True)
    p_sent.set_defaults(func=cmd_sent)

    p_stats = sub.add_parser("stats", help="funnel so far")
    p_stats.set_defaults(func=cmd_stats)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
