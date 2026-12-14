"""Lead generation for agency subcontracting.

Automates the three things a machine does better than a person:

    1. discovery   - find candidate agencies across cities and niches
    2. enrichment  - verify the site loads, pull the real email and phone
    3. assembly    - write a personalised draft, one file per lead

It deliberately does NOT send. There is no send path in this module, by design.
Cold email at volume from a personal mailbox gets the mailbox throttled or
blocked, and a blocked address costs more than the leads are worth.

Stdlib only, no API keys, no network dependencies in the tested code paths.

    python leadgen.py find    --cities Patna,Ahemdabad --out raw.json
    python leadgen.py enrich  --in raw.json --out leads.json
    python leadgen.py draft   --in leads.json --out-dir drafts
    python leadgen.py export  --in leads.json --out leads.csv
"""

from __future__ import annotations

import argparse
import csv
import html as htmllib
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import asdict, dataclass, field
from pathlib import Path

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126 Safari/537.36"

# ---------------------------------------------------------------- extraction

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")

# Addresses that look like emails but are never a human: placeholder copy from
# themes, error trackers, and image filenames that the naive regex picks up.
EMAIL_JUNK = re.compile(
    r"(example\.(com|org)|yourdomain|domain\.com|email\.com|company\.com"
    r"|sentry|wixpress|\.(png|jpe?g|gif|svg|webp|css|js)$"
    r"|^(you|name|user|test|admin)@)",
    re.I,
)

OBFUSCATED = re.compile(
    r"([A-Za-z0-9._%+\-]+)\s*[\[\(\{]\s*at\s*[\]\)\}]\s*([A-Za-z0-9.\-]+)\s*[\[\(\{]\s*dot\s*[\]\)\}]\s*([A-Za-z]{2,})",
    re.I,
)

# Indian numbers are printed as "+91 96011 56736", "096011-56736" or "9601156736".
# The separator has to be allowed *inside* the ten digits, not only after the
# country code, or the common spaced form fails to match at all.
PHONE_RE = re.compile(r"(?:\+?91[\s\-]?)?([6-9](?:[\s\-]?\d){9})\b")

# Numbers that appear on thousands of Indian sites as placeholder copy. Keeping
# them would waste a phone call and make the output look untrustworthy.
PHONE_JUNK = {
    "9999999999", "9876543210", "1234567890", "8200000000",
    "8571428571", "9000000000", "1111111111", "0000000000",
    "9988776655", "9123456789",
}

TECH_TERMS = {
    "laravel": r"\blaravel\b",
    "php": r"\bphp\b",
    "python": r"\bpython\b",
    "django": r"\bdjango\b",
    "fastapi": r"\bfastapi\b",
    "node": r"\bnode(?:\.?js)?\b",
    "react": r"\breact(?:\.?js)?\b",
    "wordpress": r"\bwordpress\b",
    "shopify": r"\bshopify\b",
    "flutter": r"\bflutter\b",
    "ai": r"\b(ai|artificial intelligence|machine learning)\b",
}

DIRECTORY_HOSTS = re.compile(
    r"(goodfirms|clutch|techbehemoths|sortlist|designrush|topdevelopers"
    r"|selectedfirms|topsoftwarecompanies|f6s|itprofiles|companybench"
    r"|themanifest|superbcompanies|sulekha|justdial|indiamart|linkedin"
    r"|facebook|twitter|x\.com|youtube|wikipedia|glassdoor|ambitionbox"
    r"|naukri|quora|reddit|medium\.com|blogspot|wordpress\.com|github\.com"
    r"|upwork|fiverr|freelancer\.com|truelancer|google|bing|duckduckgo)",
    re.I,
)

_SCRIPT = re.compile(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>", re.I)
_TAGS = re.compile(r"<[^>]+>")
_TITLE = re.compile(r"<title[^>]*>([\s\S]*?)</title>", re.I)

# "Top 10 Web Development Companies in Patna (2026)" is a listicle, not a shop.
# It has an email and a phone like any agency, so it has to be caught by title.
LISTICLE = re.compile(
    r"^\s*(top\s+\d+|best\s+\d+|\d+\s+(best|top)\b)"
    r"|\btop\s+\d+\b.{0,40}\b(companies|agencies|developers|firms)\b",
    re.I,
)


def visible_text(html: str) -> str:
    """Strip script/style first. Without this, analytics bundles inject the word
    'ai' or 'react' into every page and every lead looks like a perfect match."""
    return re.sub(r"\s+", " ", htmllib.unescape(_TAGS.sub(" ", _SCRIPT.sub(" ", html)))).strip()


def decode_cloudflare(html: str) -> list[str]:
    """Cloudflare rewrites addresses as /cdn-cgi/l/email-protection#<hex>.

    The first byte of the hex is the XOR key. Decoding it is the difference
    between a lead with an email and a lead with nothing."""
    out = []
    for m in re.finditer(r'(?:data-cfemail="|/cdn-cgi/l/email-protection#)([0-9a-fA-F]{4,})', html):
        h = m.group(1)
        try:
            key = int(h[:2], 16)
            out.append("".join(chr(int(h[i:i + 2], 16) ^ key) for i in range(2, len(h), 2)))
        except ValueError:
            continue
    return out


def extract_emails(html: str) -> list[str]:
    found = set(decode_cloudflare(html))
    found.update(EMAIL_RE.findall(htmllib.unescape(html)))
    for local, domain, tld in OBFUSCATED.findall(html):
        found.add(f"{local}@{domain}.{tld}")
    clean = []
    for e in found:
        e = e.strip().strip(".").lower()
        if EMAIL_JUNK.search(e) or len(e) > 80:
            continue
        clean.append(e)
    return sorted(set(clean))


def extract_phones(html: str) -> list[str]:
    text = visible_text(html)
    out = []
    for m in PHONE_RE.finditer(text):
        d = re.sub(r"\D", "", m.group(1))
        if d in PHONE_JUNK or len(set(d)) <= 2:
            continue
        out.append("+91" + d)
    return sorted(set(out))


def detect_tech(html: str) -> list[str]:
    text = visible_text(html).lower()
    return sorted(name for name, pat in TECH_TERMS.items() if re.search(pat, text))


def title_of(html: str) -> str:
    m = _TITLE.search(html)
    return re.sub(r"\s+", " ", htmllib.unescape(m.group(1))).strip() if m else ""


# ------------------------------------------------------------------- scoring


def score(lead: dict) -> int:
    """0-100. Deliberately crude and explained, because a score nobody can
    reason about is just a number with a font."""
    pts = 0
    tech = set(lead.get("tech") or [])
    if "laravel" in tech:
        pts += 25          # the stack the user has three years in
    if "php" in tech:
        pts += 15
    if tech & {"python", "django", "fastapi"}:
        pts += 15
    if "wordpress" in tech and not tech & {"laravel", "php", "python"}:
        pts -= 15          # theme shops rarely subcontract backend work
    if lead.get("email"):
        pts += 20
    if lead.get("phone"):
        pts += 10
    if lead.get("contact_url"):
        pts += 10
    if re.search(r"patna|bihar", str(lead.get("city", "")), re.I):
        pts += 10          # visitable
    if lead.get("status") != 200:
        pts -= 40
    return max(0, min(100, pts))


def hook_for(lead: dict) -> str:
    """One clause the reader can verify about themselves.

    The city is only used when the site itself mentions it. Filling it in from
    the search query produces sentences like "you run a shop out of Patna" sent
    to a Hyderabad agency, which is the fastest way to be read as a mass mail.
    """
    tech = set(lead.get("tech") or [])
    city = lead.get("city") if lead.get("city_verified") else ""
    tail = f" out of {city}" if city else ""
    if "laravel" in tech:
        return f"you build Laravel work for clients{tail}"
    if tech & {"python", "django", "fastapi"}:
        return f"you take Python/Django projects{tail}"
    if "php" in tech:
        return f"you run PHP projects{tail}"
    if "node" in tech or "react" in tech:
        return f"you deliver web projects{tail}"
    return f"you run a development shop{tail}"


# ------------------------------------------------------------------ discovery


def fetch(url: str, timeout: int = 25) -> tuple[int, str]:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception:
        return 0, ""


def search(query: str, timeout: int = 25) -> list[str]:
    """DuckDuckGo's HTML endpoint. No key, no JS, and it does not rate-limit as
    hard as the alternatives when you keep it under a request per second."""
    status, body = fetch("https://html.duckduckgo.com/html/?q=" + urllib.parse.quote(query), timeout)
    if status != 200:
        return []
    hosts, urls = [], []
    for m in re.finditer(r"uddg=([^\"&]+)", body):
        u = urllib.parse.unquote(m.group(1))
        if not u.startswith("http"):
            continue
        host = urllib.parse.urlsplit(u).netloc.lower().removeprefix("www.")
        if not host or DIRECTORY_HOSTS.search(host):
            continue
        if host not in hosts:
            hosts.append(host)
            urls.append(u)
    return urls


DEFAULT_QUERIES = [
    "web development agency",
    "software development company",
    "laravel development company",
    "python development company",
    "custom software development company",
]

CONTACT_PATHS = ["/contact", "/contact-us", "/contact-us/", "/contact/", "/about", "/about-us", "/hire-us"]


@dataclass
class Lead:
    host: str
    url: str
    city: str = ""
    query: str = ""
    status: int = 0
    title: str = ""
    email: str = ""
    phone: str = ""
    tech: list[str] = field(default_factory=list)
    contact_url: str = ""
    city_verified: bool = False
    score: int = 0
    hook: str = ""


def enrich(lead: Lead) -> Lead:
    if not lead.url.startswith("http"):
        lead.url = "https://" + lead.url
    status, body = fetch(lead.url)
    lead.status = status
    if status != 200:
        lead.score = score(asdict(lead))
        return lead

    lead.title = title_of(body)[:120]
    lead.tech = detect_tech(body)
    lead.city_verified = bool(lead.city) and re.search(re.escape(lead.city), visible_text(body), re.I) is not None
    emails, phones = extract_emails(body), extract_phones(body)

    if not emails:
        base = "{0.scheme}://{0.netloc}".format(urllib.parse.urlsplit(lead.url))
        for path in CONTACT_PATHS:
            st, sub = fetch(base + path, timeout=15)
            if st != 200 or not sub:
                continue
            sub_emails = extract_emails(sub)
            if sub_emails:
                lead.contact_url = base + path
                emails = sub_emails
                lead.tech = lead.tech or detect_tech(sub)
                phones = phones or extract_phones(sub)
                break

    lead.email = emails[0] if emails else ""
    lead.phone = phones[0] if phones else ""
    lead.hook = hook_for(asdict(lead))
    lead.score = 0 if LISTICLE.search(lead.title) else score(asdict(lead))
    return lead


# -------------------------------------------------------------------- drafting

# ASCII only. A non-ASCII subject line in a raw .eml needs RFC 2047 encoded-word
# wrapping, and anything that skips that arrives as mojibake in the inbox.
SUBJECT = "Overflow Laravel/PHP work - 3 yrs production, can start this week"

TEMPLATE = """To: {email}
Subject: {subject}
X-Lead-Score: {score}

Hi {greeting},

I saw {hook} — I'm a backend engineer in Patna, 3+ years production
Laravel/PHP, and more recently Python/FastAPI with LLM and RAG work. I run a
multi-tenant SaaS in production today: payments, recurring billing, Docker on
Linux, incident response.

I take overflow work from agencies on contract — backend features, API
integrations, bug fixing, performance work. Happy to sign an NDA and work
entirely under your brand, so your client never sees my name.

Do you have a small task this month I could take at a fixed price? Something you
can judge the code on before committing to anything bigger.

Raushan Kumar
+91 <your number>
"""


def greeting_for(email: str) -> str:
    """Never 'Hi Info', and never 'Hi Digitalinfinityddis'.

    A wrong name is worse than no name, so anything that looks like a role, a
    company, or an auto-generated address falls back to 'there'. Only a
    human-shaped local part becomes a name.
    """
    local, _, domain = email.lower().partition("@")
    base = local.split("+")[0]
    domain_label = domain.split(".")[0] if domain else ""
    generic = {
        "info", "sales", "contact", "hello", "enquiry", "enquiries", "support",
        "business", "hr", "admin", "mail", "office", "team", "careers", "jobs",
    }
    looks_generated = (
        base in generic
        or base == domain_label
        or len(base) > 14
        or any(c.isdigit() for c in base)
    )
    if looks_generated:
        return "there"
    return base.replace(".", " ").replace("_", " ").title()


def render_draft(lead: Lead, subject: str = SUBJECT) -> str:
    return TEMPLATE.format(
        email=lead.email or "<no email found>",
        subject=subject,
        score=lead.score,
        greeting=greeting_for(lead.email or "info@"),
        hook=lead.hook or hook_for(asdict(lead)),
    )


# ------------------------------------------------------------------------- CLI


def cmd_find(args) -> None:
    cities = [c.strip() for c in args.cities.split(",") if c.strip()]
    queries = args.queries.split("|") if args.queries else DEFAULT_QUERIES
    seen: set[str] = set()
    leads: list[dict] = []
    for city in cities:
        for q in queries:
            full = f"{q} {city} India"
            urls = search(full)
            new = 0
            for u in urls:
                host = urllib.parse.urlsplit(u).netloc.lower().removeprefix("www.")
                if host in seen:
                    continue
                seen.add(host)
                leads.append(asdict(Lead(host=host, url=u, city=city, query=full)))
                new += 1
            print(f"  {city:<14} {q:<38} +{new:<3} total={len(leads)}")
            time.sleep(args.delay)
    Path(args.out).write_text(json.dumps(leads, indent=1), encoding="utf-8")
    print(f"\n{len(leads)} candidate hosts -> {args.out}")


def cmd_enrich(args) -> None:
    raw = json.loads(Path(args.infile).read_text(encoding="utf-8"))
    out: list[dict] = []
    for i, row in enumerate(raw, 1):
        lead = enrich(Lead(**{k: v for k, v in row.items() if k in Lead.__dataclass_fields__}))
        out.append(asdict(lead))
        if i % 10 == 0 or i == len(raw):
            print(f"  {i}/{len(raw)} enriched, {sum(1 for x in out if x['email'])} with a real email")
    out.sort(key=lambda x: -x["score"])
    Path(args.out).write_text(json.dumps(out, indent=1), encoding="utf-8")
    good = [x for x in out if x["email"] and x["status"] == 200]
    print(f"\n{len(good)}/{len(out)} usable (HTTP 200 + email) -> {args.out}")


def cmd_draft(args) -> None:
    leads = json.loads(Path(args.infile).read_text(encoding="utf-8"))
    outdir = Path(args.out_dir)
    outdir.mkdir(parents=True, exist_ok=True)
    skip = {h.strip().lower() for h in args.exclude.split(",") if h.strip()}
    rows = []
    n = 0
    for row in leads:
        lead = Lead(**{k: v for k, v in row.items() if k in Lead.__dataclass_fields__})
        if lead.host.lower() in skip:
            continue
        if lead.status != 200 or not lead.email or lead.score < args.min_score:
            continue
        n += 1
        slug = re.sub(r"[^a-z0-9]+", "-", lead.host).strip("-")[:40]
        (outdir / f"{n:02d}-{slug}.eml").write_text(render_draft(lead), encoding="utf-8")
        rows.append(f"| {n} | {lead.host} | {lead.email} | {lead.phone or '—'} | {lead.score} | {lead.hook} |")
    (outdir / "REVIEW.md").write_text(
        "# Review before sending\n\n"
        "Nothing here has been sent. Read each draft, delete the ones that do not\n"
        "ring true, edit the ones that do.\n\n"
        "| # | host | email | phone | score | hook |\n|---|---|---|---|---|---|\n"
        + "\n".join(rows) + "\n",
        encoding="utf-8",
    )
    print(f"{n} drafts -> {outdir}  (plus REVIEW.md)")


def cmd_export(args) -> None:
    leads = json.loads(Path(args.infile).read_text(encoding="utf-8"))
    fields = ["score", "host", "city", "email", "phone", "status", "title", "contact_url", "tech", "hook", "url"]
    with open(args.out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        for row in leads:
            row = dict(row, tech=";".join(row.get("tech") or []))
            w.writerow(row)
    print(f"{len(leads)} rows -> {args.out}")


def main() -> None:
    p = argparse.ArgumentParser(description="Find, verify and draft agency subcontracting leads. Never sends.")
    sub = p.add_subparsers(dest="cmd", required=True)

    f = sub.add_parser("find", help="discover candidate agency hosts")
    f.add_argument("--cities", default="Patna,Ahemdabad,Indore,Hyderabad,Bengaluru")
    f.add_argument("--queries", default="", help="pipe-separated; default is five service queries")
    f.add_argument("--delay", type=float, default=1.5)
    f.add_argument("--out", default="raw.json")
    f.set_defaults(func=cmd_find)

    e = sub.add_parser("enrich", help="verify each site and pull email/phone/tech")
    e.add_argument("--in", dest="infile", default="raw.json")
    e.add_argument("--out", default="leads.json")
    e.set_defaults(func=cmd_enrich)

    d = sub.add_parser("draft", help="write one .eml per usable lead")
    d.add_argument("--in", dest="infile", default="leads.json")
    d.add_argument("--out-dir", default="drafts")
    d.add_argument("--min-score", type=int, default=40)
    d.add_argument("--exclude", default="", help="comma-separated hosts already contacted")
    d.set_defaults(func=cmd_draft)

    x = sub.add_parser("export", help="flatten to CSV for a spreadsheet")
    x.add_argument("--in", dest="infile", default="leads.json")
    x.add_argument("--out", default="leads.csv")
    x.set_defaults(func=cmd_export)

    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
