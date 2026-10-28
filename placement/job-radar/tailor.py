"""Tailor: compare one real job description against your resume, mechanically.

Run:  python tailor.py --company gitlab --title "Intermediate Backend"
      python tailor.py --company stripe --title "Payin"

This is the half of "auto apply" that is actually worth building.

Auto-submitting is a bad trade: it breaks the terms of service of LinkedIn,
Naukri and most ATS portals, it gets accounts restricted, and it produces
high-volume, untailored applications - which is the behaviour that hires worst.
Recruiters see the same resume 40 times a week and can tell within ten seconds.

What actually costs you time is reading a 900-word job description, deciding
whether you are a fit, and rewriting six bullets. That is the part this script
does: it turns the judgement into a number you can check, and it shows you the
exact gaps instead of leaving you to guess.

It prints:
  1. required years, from the JD text
  2. coverage: how many of the skills the JD names can you actually prove
  3. gaps: JD skills that appear nowhere in your resume
  4. overclaims: resume skills the JD never mentions (drop them for this one)
  5. evidence: the resume lines that already contain the JD's own words
  6. a verdict you are allowed to disagree with

Nothing is generated or invented. Every line it quotes comes from your file.
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from job_radar import (  # noqa: E402
    collect,
    fetch_detail,
    http_json,
    TITLE_INCLUDE,
    TITLE_EXCLUDE,
    location_bucket,
)

HERE = Path(__file__).resolve().parent
DEFAULT_RESUME = HERE.parent / "resume" / "Raushan-Kumar-Resume-AI-Engineer.md"

# ---------------------------------------------------------------------------
# Lexicon. Canonical skill -> the strings a job description uses for it.
# Curated on purpose: TF-IDF over a JD surfaces "team", "work" and "business".
# ---------------------------------------------------------------------------

LEXICON: dict[str, list[str]] = {
    # languages
    "python": ["python"],
    "sql": ["sql"],
    "php": ["php", "laravel"],
    "javascript": ["javascript", "js"],
    "typescript": ["typescript"],
    "go": ["golang", "\\bgo\\b"],
    "java": ["\\bjava\\b"],
    "bash": ["bash", "shell scripting"],
    # ai / llm
    "llm": ["llm", "large language model", "genai", "generative ai"],
    "rag": ["rag", "retrieval augmented", "retrieval-augmented", "grounding"],
    "prompt engineering": ["prompt engineering", "prompt design", "system prompt"],
    "embeddings": ["embedding"],
    "vector search": ["vector search", "vector database", "vector store", "semantic search"],
    "langchain": ["langchain", "llamaindex", "langgraph"],
    "openai api": ["openai", "gpt-4", "gpt-3", "anthropic", "claude"],
    "fine-tuning": ["fine-tun", "finetun", "lora", "peft"],
    "agents": ["agentic", "ai agent", "tool use", "tool calling", "function calling"],
    "pytorch": ["pytorch", "torch"],
    "tensorflow": ["tensorflow"],
    "huggingface": ["hugging face", "huggingface", "transformers"],
    "nlp": ["nlp", "natural language processing"],
    "evaluation": ["eval", "evaluation", "offline eval", "regression test", "golden set"],
    "guardrails": ["guardrail", "safety filter", "hallucination"],
    # backend
    "fastapi": ["fastapi"],
    "django": ["django"],
    "flask": ["flask"],
    "rest": ["rest api", "restful", "rest "],
    "graphql": ["graphql"],
    "grpc": ["grpc"],
    "microservices": ["microservice"],
    "celery": ["celery"],
    "kafka": ["kafka"],
    "rabbitmq": ["rabbitmq", "\\bsqs\\b", "message queue"],
    "redis": ["redis"],
    "websocket": ["websocket", "socket.io"],
    "webhooks": ["webhook"],
    # data
    "postgresql": ["postgres", "postgresql"],
    "mysql": ["mysql", "mariadb"],
    "mongodb": ["mongodb", "\\bmongo\\b"],
    "chromadb": ["chroma"],
    "pinecone": ["pinecone", "qdrant", "weaviate", "pgvector", "milvus"],
    "elasticsearch": ["elasticsearch", "opensearch"],
    "spark": ["spark", "pyspark"],
    "airflow": ["airflow", "dagster", "prefect"],
    "dbt": ["dbt"],
    "schema design": ["schema design", "data model", "normalisation", "normalization"],
    # infra
    "docker": ["docker"],
    "kubernetes": ["kubernetes", "k8s", "eks", "gke"],
    "aws": ["\\baws\\b", "amazon web services"],
    "gcp": ["\\bgcp\\b", "google cloud"],
    "azure": ["\\bazure\\b"],
    "terraform": ["terraform", "infrastructure as code", "\\biac\\b"],
    "ci/cd": ["ci/cd", "continuous integration", "github actions", "gitlab ci"],
    "nginx": ["nginx"],
    "linux": ["linux", "unix"],
    "observability": ["observability", "monitoring", "prometheus", "grafana", "opentelemetry"],
    # engineering practice
    "testing": ["unit test", "pytest", "jest", "test coverage", "tdd"],
    "system design": ["system design", "distributed system", "architecture design"],
    "scalability": ["scalab", "high volume", "high throughput"],
    "latency": ["latency", "p95", "p99", "response time"],
    "caching": ["caching", "\\bcache\\b"],
    "rate limiting": ["rate limit", "throttl"],
    "idempotency": ["idempot", "exactly once", "at least once"],
    "concurrency": ["concurren", "race condition", "transaction isolation", "locking"],
    "multi-tenant": ["multi-tenant", "multitenant", "tenant isolation"],
    "code review": ["code review", "pull request"],
}

# Skills that mean a different ecosystem if the JD insists on them.
HARD_GAPS = {"go", "java", "spark", "kubernetes"}


def compile_lexicon() -> dict[str, re.Pattern]:
    return {
        name: re.compile("|".join(aliases), re.IGNORECASE)
        for name, aliases in LEXICON.items()
    }


PATTERNS = compile_lexicon()


def find_skills(text: str) -> set[str]:
    return {name for name, pat in PATTERNS.items() if pat.search(text)}


def strip_html(markup: str) -> str:
    text = html.unescape(markup or "")
    text = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", text, flags=re.S | re.I)
    text = re.sub(r"<li[^>]*>", "\n- ", text, flags=re.I)
    text = re.sub(r"</(p|div|h[1-6]|li|tr)>", "\n", text, flags=re.I)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"[ \t]+", " ", text)
    return re.sub(r"\n{3,}", "\n\n", text).strip()


def jd_text(ats: str, slug: str, job_id: str, fallback_html: str = "") -> str:
    if ats == "greenhouse":
        return strip_html(fetch_detail(ats, slug, job_id).get("content", ""))
    if ats == "ashby":
        payload = http_json(f"https://api.ashbyhq.com/posting-api/job-board/{slug}")
        for job in payload.get("jobs", []):
            if str(job.get("id")) == str(job_id):
                return job.get("descriptionPlain") or strip_html(
                    job.get("descriptionHtml", "")
                )
        return ""
    if ats == "lever":
        payload = http_json(f"https://api.lever.co/v0/postings/{slug}/{job_id}")
        parts = [payload.get("descriptionPlain") or "", payload.get("additionalPlain") or ""]
        for group in payload.get("lists") or []:
            parts.append(group.get("text", ""))
            parts.append(strip_html(group.get("content", "")))
        return "\n".join(p for p in parts if p)
    return strip_html(fallback_html)


def required_years(jd: str) -> tuple[int | None, str]:
    """Lowest number of years the JD actually requires, plus the sentence."""
    hits = []
    for match in re.finditer(
        r"(\d{1,2})\s*(?:\+|plus)?\s*(?:-|to)?\s*(\d{1,2})?\s*(?:\+)?\s*"
        r"(?:years?|yrs?)(?:\s+of)?(?:\s+[a-z ]{0,30})?(?:experience)?",
        jd,
        re.IGNORECASE,
    ):
        n = int(match.group(1))
        if 0 < n <= 15:
            hits.append((n, match.group(0).strip()))
    if not hits:
        return None, ""
    n, sentence = min(hits, key=lambda x: x[0])
    return n, sentence


def resume_lines(resume: str) -> list[str]:
    return [line.strip(" -*\t") for line in resume.splitlines() if line.strip()]


HEADING = re.compile(r"^[A-Z][A-Z0-9 &/+-]{2,}$")


def _sections(resume: str) -> dict[str, list[str]]:
    """Split the resume on all-caps headings (CORE SKILLS, PROJECTS, ...)."""
    out: dict[str, list[str]] = {}
    current: str | None = None
    for line in resume.splitlines():
        stripped = line.strip()
        if stripped and HEADING.match(stripped) and len(stripped) < 60:
            current = stripped
            out.setdefault(current, [])
            continue
        if current is not None:
            out[current].append(line)
    return out


def resume_units(
    resume: str, sections: tuple[str, ...] = ("PROFESSIONAL EXPERIENCE", "PROJECTS")
) -> list[str]:
    """Resume cut into claim-sized units: whole bullets, wrapped lines rejoined.

    Evidence has to come from work, not from the CORE SKILLS block. A skills
    list is a claim you made once; a bullet is a claim you can be asked to
    defend for ten minutes.
    """
    secs = _sections(resume)
    picked: list[str] = []
    for wanted in sections:
        for name, lines in secs.items():
            # Match the whole heading, not its first word: "PROFESSIONAL
            # EXPERIENCE" must not drag in "PROFESSIONAL SUMMARY".
            if name.startswith(wanted):
                picked.extend(lines)
    if not picked:
        picked = [l for n, ls in secs.items() if n != "CORE SKILLS" for l in ls]

    units: list[str] = []
    current: list[str] = []

    def flush() -> None:
        if current:
            units.append(re.sub(r"\s+", " ", " ".join(current)).strip())
            current.clear()

    for line in picked:
        stripped = line.strip()
        if stripped.startswith("- "):
            flush()
            current.append(stripped[2:].strip())
        elif not stripped:
            flush()
        else:
            current.append(stripped)
    flush()

    # Drop project and role header lines, which are not evidence:
    #   "RAG Document Assistant | FastAPI, ChromaDB, ..."
    #   "Full-Stack Developer | Givni | 2024 - Present | Patna"
    return [
        u
        for u in units
        if len(u) > 40
        and u.count(" | ") < 2
        and not (u.count(" | ") == 1 and "." not in u)
    ]


def _sentence_for(unit: str, pattern: re.Pattern) -> str:
    for part in re.split(r"(?<=[.;])\s+", unit):
        if pattern.search(part):
            return part.strip()
    return unit


def evidence_map(resume: str, skills: set[str]) -> dict[str, str]:
    """skill -> the one sentence from your work that proves it, verbatim."""
    units = resume_units(resume)
    out: dict[str, str] = {}
    for skill in sorted(skills):
        for unit in units:
            if PATTERNS[skill].search(unit):
                out[skill] = _sentence_for(unit, PATTERNS[skill]).rstrip(".")
                break
    return out


def evidence_rank(sentence: str) -> float:
    """Prefer concrete, quantified, action-led sentences for a cover note."""
    score = 0.0
    if re.search(r"\d", sentence):
        score += 2
    if re.match(r"(?i)(built|shipped|designed|reduced|cut|owned|led|wrote|migrated)", sentence):
        score += 1.5
    if 60 <= len(sentence) <= 220:
        score += 1
    if len(sentence) > 260:
        score -= 1
    return score


def evidence_lines(resume: str, skills: set[str]) -> list[tuple[str, list[str]]]:
    """Kept for the CLI report: units and every skill they contain."""
    out = []
    for unit in resume_units(resume):
        found = sorted(s for s in skills if PATTERNS[s].search(unit))
        if found:
            out.append((unit, found))
    return out


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--company", required=True, help="board slug, e.g. gitlab")
    parser.add_argument("--title", required=True, help="substring of the role title")
    parser.add_argument("--resume", default=str(DEFAULT_RESUME))
    parser.add_argument("--my-years", type=int, default=3)
    args = parser.parse_args()

    boards = [
        b
        for b in json.loads((HERE / "boards.json").read_text(encoding="utf-8"))["boards"]
        if b["slug"] == args.company
    ]
    if not boards:
        raise SystemExit(f"no board named {args.company!r} in boards.json")

    jobs, _ = collect(boards)
    hits = [
        j
        for j in jobs
        if args.title.lower() in j.title.lower()
        and TITLE_INCLUDE.search(j.title)
        and not TITLE_EXCLUDE.search(j.title)
    ]
    if not hits:
        raise SystemExit(f"no role matching {args.title!r} on {args.company}")

    # Same location rule as job_radar: India first, then genuinely remote.
    # A "Remote, Poland" role is not remote for someone in Patna.
    workable = [j for j in hits if location_bucket(j.location)]
    india = [j for j in workable if location_bucket(j.location) == "india"]
    pool = india or workable
    if not pool:
        print(f"note: none of the {len(hits)} matches are workable from India:")
        for j in hits[:5]:
            print(f"   - {j.title}  [{j.location}]")
        pool = hits
    if len(pool) > 1:
        print(f"{len(pool)} workable roles match; picking the newest.\n")
        pool.sort(key=lambda j: (j.age_days is None, j.age_days or 0))
    job = pool[0]

    resume = Path(args.resume).read_text(encoding="utf-8")
    jd = jd_text(job.ats, job.company, job.job_id)
    if not jd:
        raise SystemExit("could not fetch the description for this posting")

    jd_skills = find_skills(jd)
    resume_skills = find_skills(resume)
    matched = jd_skills & resume_skills
    gaps = jd_skills - resume_skills
    unused = resume_skills - jd_skills
    coverage = len(matched) / len(jd_skills) if jd_skills else 0.0
    years, years_sentence = required_years(jd)

    print("=" * 84)
    print(f" {job.title}")
    print(f" {job.company} | {job.location} | posted {job.age_days}d ago | {job.status()}")
    print(f" {job.url}")
    print("=" * 84)

    print(f"\n JD length        : {len(jd):,} chars")
    print(f" JD names         : {len(jd_skills)} trackable skills")
    print(f" You prove        : {len(matched)}")
    print(f" Coverage         : {coverage:.0%}")
    if years:
        note = "in range" if years <= args.my_years + 1 else "above your level"
        print(f" Years asked      : {years}+  ({note}; you have {args.my_years})")
        print(f"   from: \"{years_sentence}\"")
    else:
        print(" Years asked      : not stated")

    print("\n" + "-" * 84)
    print(" YOU PROVE (this is what your resume should lead with)")
    print("-" * 84)
    proven = evidence_map(resume, matched)
    for skill in sorted(matched):
        print(f"   [x] {skill:<18} {proven.get(skill, '')[:80]}")

    print("\n" + "-" * 84)
    print(" GAPS (the JD names it, your resume never does)")
    print("-" * 84)
    if gaps:
        for skill in sorted(gaps):
            flag = "  <- hard gap" if skill in HARD_GAPS else ""
            print(f"   [ ] {skill}{flag}")
    else:
        print("   none")

    print("\n" + "-" * 84)
    print(" NOT MENTIONED BY THIS JD (keep it out; every extra word dilutes)")
    print("-" * 84)
    print("   " + (", ".join(sorted(unused)) or "none"))

    print("\n" + "-" * 84)
    print(" EVIDENCE: resume lines that already use the JD's own words")
    print("-" * 84)
    for line, found in evidence_lines(resume, jd_skills)[:10]:
        print(f"   - {line[:120]}")
        print(f"     matches: {', '.join(found)}")

    print("\n" + "=" * 84)
    hard = gaps & HARD_GAPS
    if coverage < 0.35:
        verdict = "SKIP - you would be guessing at more than half the JD"
    elif hard:
        verdict = (
            f"APPLY, but expect the {', '.join(sorted(hard))} question - "
            "decide your answer before you send"
        )
    elif coverage >= 0.55 and (years is None or years <= args.my_years + 1):
        verdict = "APPLY - strong on paper, tailor the top three bullets"
    else:
        verdict = "APPLY - stretch; name the gaps in your cover note before they ask"
    print(f" VERDICT: {verdict}")
    print("=" * 84)
    print(
        "\n Coverage is a prompt, not a rule. It counts words, not depth: you can\n"
        " be at 70% and still fail the screen, or at 30% and get hired because\n"
        " one project is exactly what the team needs."
    )


if __name__ == "__main__":
    main()
