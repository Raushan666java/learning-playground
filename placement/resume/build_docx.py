# Builds the two editable DOCX resumes (A: AI Engineer, B: Backend Engineer).
import copy
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r"C:\xampp\htdocs\learning-playground\placement\resume"
INK = RGBColor(0x15, 0x17, 0x1F)
ACCENT = RGBColor(0x1B, 0x2A, 0x41)
MUTED = RGBColor(0x5F, 0x64, 0x70)
FONT = "Calibri"


def add_hyperlink(paragraph, url, text, size=8.5):
    part = paragraph.part
    r_id = part.relate_to(
        url,
        "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",
        is_external=True,
    )
    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), r_id)
    new_run = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")
    color = OxmlElement("w:color")
    color.set(qn("w:val"), "5F6470")
    u = OxmlElement("w:u")
    u.set(qn("w:val"), "none")
    sz = OxmlElement("w:sz")
    sz.set(qn("w:val"), str(int(size * 2)))
    rFonts = OxmlElement("w:rFonts")
    rFonts.set(qn("w:ascii"), FONT)
    rFonts.set(qn("w:hAnsi"), FONT)
    for el in (rFonts, color, u, sz):
        rPr.append(el)
    new_run.append(rPr)
    t = OxmlElement("w:t")
    t.text = text
    new_run.append(t)
    hyperlink.append(new_run)
    paragraph._p.append(hyperlink)


def bottom_border(paragraph, size=6, color="C7CAD4"):
    pPr = paragraph._p.get_or_add_pPr()
    pbdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), str(size))
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), color)
    pbdr.append(bottom)
    pPr.append(pbdr)


def shade_none(paragraph):
    pass


def para(doc, text="", size=9.5, bold=False, italic=False, color=INK,
         space_before=0, space_after=1, align=None, keep=False):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(space_before)
    pf.space_after = Pt(space_after)
    pf.line_spacing = 1.0
    if align is not None:
        p.alignment = align
    if keep:
        pf.keep_with_next = True
    if text:
        r = p.add_run(text)
        r.font.name = FONT
        r.font.size = Pt(size)
        r.bold = bold
        r.italic = italic
        r.font.color.rgb = color
    return p


def run(p, text, size=9.5, bold=False, italic=False, color=INK):
    r = p.add_run(text)
    r.font.name = FONT
    r.font.size = Pt(size)
    r.bold = bold
    r.italic = italic
    r.font.color.rgb = color
    return r


def section(doc, title):
    p = para(doc, space_before=5, space_after=2, keep=True)
    run(p, title.upper(), size=9, bold=True, color=ACCENT)
    bottom_border(p)
    return p


def bullet(doc, parts, size=9.5):
    p = doc.add_paragraph(style="List Bullet")
    pf = p.paragraph_format
    pf.space_before = Pt(0)
    pf.space_after = Pt(0.5)
    pf.line_spacing = 1.0
    pf.left_indent = Inches(0.20)
    pf.first_line_indent = Inches(-0.14)
    for item in parts:
        if isinstance(item, tuple):
            run(p, item[0], size=size, bold=True)
        else:
            run(p, item, size=size)
    return p


def header(doc, name, role, contact_lines):
    p = para(doc, space_after=0)
    run(p, name.upper(), size=19, bold=True, color=ACCENT)
    p = para(doc, space_after=2)
    run(p, role, size=9.5, bold=True, color=RGBColor(0x3C, 0x40, 0x4B))
    bottom_border(p, size=12, color="1B2A41")
    for line in contact_lines:
        p = para(doc, space_after=0)
        for piece in line:
            if isinstance(piece, tuple):
                add_hyperlink(p, piece[1], piece[0], size=8.5)
            else:
                run(p, piece, size=8.5, color=MUTED)
    para(doc, space_after=2)


def job(doc, title, company, date, scope=None, bullets=()):
    p = para(doc, space_before=3, space_after=0, keep=True)
    run(p, title, size=9.5, bold=True)
    run(p, "  |  " + company, size=9.5, color=RGBColor(0x3C, 0x40, 0x4B))
    run(p, "\t")
    # right-aligned date via tab stop
    from docx.enum.text import WD_TAB_ALIGNMENT
    p.paragraph_format.tab_stops.add_tab_stop(Inches(6.9), WD_TAB_ALIGNMENT.RIGHT)
    run(p, date, size=8.5, color=MUTED)
    if scope:
        p = para(doc, space_after=1, keep=True)
        run(p, scope, size=8.5, italic=True, color=MUTED)
    for b in bullets:
        bullet(doc, b)


def proj(doc, title, stack, bullets=()):
    p = para(doc, space_before=3, space_after=0, keep=True)
    run(p, title, size=9.5, bold=True)
    run(p, "  |  " + stack, size=8.5, color=MUTED)
    for b in bullets:
        bullet(doc, b)


def make(path, data):
    doc = Document()
    st = doc.styles["Normal"]
    st.font.name = FONT
    st.font.size = Pt(9.5)
    if st.element.rPr is not None and st.element.rPr.rFonts is not None:
        st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    sec = doc.sections[0]
    sec.page_height = Inches(11.69)
    sec.page_width = Inches(8.27)
    sec.top_margin = Inches(0.42)
    sec.bottom_margin = Inches(0.42)
    sec.left_margin = Inches(0.50)
    sec.right_margin = Inches(0.50)

    header(doc, data["name"], data["role"], data["contact"])

    section(doc, "Professional Summary")
    p = para(doc, space_after=2, align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    run(p, data["summary"], size=9.5)

    section(doc, "Core Skills")
    for label, body in data["skills"]:
        p = para(doc, space_after=0.5)
        run(p, label + ": ", size=9, bold=True)
        run(p, body, size=9)

    section(doc, "Professional Experience")
    for j in data["jobs"]:
        job(doc, j["title"], j["company"], j["date"], j.get("scope"), j["bullets"])

    section(doc, "Selected Projects")
    for pr in data["projects"]:
        proj(doc, pr["title"], pr["stack"], pr["bullets"])

    section(doc, "Education")
    p = para(doc, space_after=0)
    run(p, data["edu"][0], size=9.5, bold=True)
    p = para(doc, space_after=0)
    run(p, data["edu"][1], size=9.5)

    doc.save(path)
    return path


AI = {
    "name": "Raushan Kumar",
    "role": "AI Engineer  |  Python, LLM Applications, RAG, FastAPI",
    "contact": [
        ["Patna, Bihar, India (open to relocation: Mumbai, Bengaluru, Hyderabad, or remote)"],
        [("raushan919962@gmail.com", "mailto:raushan919962@gmail.com"), "  |  +91-8789283403  |  ",
         ("linkedin.com/in/raushan-kumar-477465250", "https://linkedin.com/in/raushan-kumar-477465250"),
         "  |  ", ("github.com/Raushan666java", "https://github.com/Raushan666java")],
    ],
    "summary": (
        "AI Engineer with 3+ years of professional software delivery, focused on LLM applications in "
        "Python. Built a FastAPI retrieval-augmented generation (RAG) service on LangChain and ChromaDB "
        "that answers with page-level citations, a speech-to-notes pipeline that turns recordings into "
        "validated JSON action items, and an AI telecalling platform with provider-agnostic LLM and "
        "telephony layers. Backs that with a production Laravel 13 multi-tenant SaaS and Docker-deployed "
        "services on Linux. Looking for AI engineering work where retrieval accuracy, latency and cost "
        "per request are measured rather than assumed."
    ),
    "skills": [
        ("Languages", "Python, SQL, PHP, JavaScript, Bash"),
        ("AI / LLM", "LLM application design, prompt engineering (system prompt templating, structured "
                     "JSON output, temperature control), tool and function calling, RAG (chunking, "
                     "embeddings, top-k retrieval, citations), LangChain, OpenAI API, Ollama "
                     "(self-hosted), embeddings, vector search"),
        ("Vector / Data", "ChromaDB, Redis, MySQL, PostgreSQL, schema design, indexing, SQL query "
                          "optimisation"),
        ("APIs / Backend", "FastAPI, Pydantic validation, JWT auth, REST API design, webhooks, n8n, "
                           "multi-tenant architecture"),
        ("Platform / DevOps", "Docker, docker-compose, Linux VPS, Nginx, Cloudflare Tunnels, Git, "
                              "GitHub Actions, Laravel 13, PHP 8.3"),
    ],
    "jobs": [
        {
            "title": "Full-Stack Developer", "company": "Givni Private Limited",
            "date": "2024 - Present | Patna",
            "scope": "Multi-tenant Laravel SaaS (Laravel 13, PHP 8.3) serving fitness and gym businesses.",
            "bullets": [
                [("WhatsApp AI support pipeline", "WhatsApp AI support pipeline"),
                 " (n8n workflows plus LLM prompts) handling 24/7 enquiries and trainer scheduling, "
                 "removing manual first-line support."],
                [("RP Fitness Gym ERP", "RP Fitness Gym ERP"),
                 " into daily production: UPI payments, membership lifecycle and recurring billing."],
                "Own production operations: Docker deployments, Nginx and Cloudflare Tunnels on Linux "
                "VPS, release rollouts and incident response.",
            ],
        },
        {
            "title": "Intern, Full-Stack Developer", "company": "Digital Innovations",
            "date": "2023 - 2024 | Gurugram",
            "bullets": [
                "Maintained production Laravel applications, cut API response times through query "
                "redesign and index tuning, and built secure REST APIs with payment and messaging "
                "integrations.",
            ],
        },
    ],
    "projects": [
        {
            "title": "RAG Document Assistant",
            "stack": "FastAPI, LangChain, ChromaDB, OpenAI Embeddings, Redis, Docker",
            "bullets": [
                "Indexed PDFs into a Chroma vector store using 1,000-character chunks with "
                "200-character overlap and page-level metadata, so every answer returns its source "
                "file and page.",
                "Built the retrieval chain (top-4 similarity search plus a stuff-documents prompt) with "
                "an explicit cannot-answer rule to suppress hallucination, and Redis session history "
                "with TTL.",
                "Shipped as JWT-protected FastAPI upload and chat endpoints, containerised with Docker "
                "and docker-compose.",
            ],
        },
        {
            "title": "Speech-to-Notes Assistant",
            "stack": "FastAPI, OpenAI, faster-whisper, Pydantic, Docker",
            "bullets": [
                [("7 REST endpoints", "7 REST endpoints"),
                 " with Pydantic request and response contracts covering transcription, "
                 "summarisation and email drafting."],
                "Two speech-to-text paths (hosted API plus local faster-whisper fallback) and upload "
                "validation, so a provider outage degrades instead of failing.",
                [("Forced JSON output via response_format json_object at temperature 0.3",
                  "Forced JSON output via response_format json_object at temperature 0.3"),
                 ", with a parser fallback so malformed model output still returns a usable summary; "
                 "extracts action items with assignee, priority and deadline."],
            ],
        },
        {
            "title": "AI Telecalling Platform (TeleCall AI)",
            "stack": "FastAPI, OpenAI, Ollama, MySQL, React, Docker",
            "bullets": [
                "Outbound AI calling platform: lead import, per-campaign agent configuration, "
                "scheduling, transcript analysis and lead scoring.",
                [("TelephonyProvider", "TelephonyProvider"),
                 " abstraction (Bland.ai implemented, Twilio and Exotel pluggable) plus an LLM layer "
                 "that falls back from OpenAI to self-hosted Ollama, so model and carrier are "
                 "replaceable without touching call logic."],
                [("9-state conversation machine", "9-state conversation machine"),
                 " blocks illegal transitions; a post-call prompt at low temperature extracts "
                 "structured outcomes; DND, frequency caps, calling hours and budget guards auto-pause "
                 "campaigns. Cost model: ", ("INR 6.75 per call managed versus INR 0.18 self-hosted",
                                             "INR 6.75 per call managed versus INR 0.18 self-hosted"), "."],
            ],
        },
        {
            "title": "Distributed AI Memory Server",
            "stack": "FastAPI, ChromaDB, Cloudflare Tunnels, Hetzner VPS",
            "bullets": [
                "Self-hosted persistent memory for multi-agent systems: embedding writes and semantic "
                "retrieval over HTTP with session-scoped namespaces, removing managed vector database "
                "cost.",
            ],
        },
    ],
    "edu": ["Bachelor of Technology (B.Tech), Computer Science and Engineering",
            "Maharshi Dayanand University (MDU), Rohtak, Haryana  |  2023"],
}

BACKEND = {
    "name": "Raushan Kumar",
    "role": "Backend Engineer  |  Python, Laravel/PHP, REST APIs, MySQL",
    "contact": AI["contact"],
    "summary": (
        "Backend engineer with 3+ years building and operating production systems: a multi-tenant "
        "Laravel 13 SaaS in daily commercial use, Python FastAPI services, and data-heavy REST APIs. "
        "Owns a service end to end - schema design and migrations, API contracts and validation, "
        "authentication, payment and webhook flows, Redis caching, containerised deployment, and "
        "incident response on Linux. Also builds the AI-facing services on top of that backend - "
        "FastAPI LLM APIs with structured output, retrieval and provider fallbacks."
    ),
    "skills": [
        ("Languages", "PHP 8.3, Python, SQL, JavaScript, Bash"),
        ("Backend", "Laravel 13, FastAPI, Eloquent ORM, Pydantic, REST API design, multi-tenant "
                    "architecture, queues and background jobs"),
        ("Data", "MySQL, PostgreSQL, Redis, schema design, migrations, composite indexes, query "
                 "optimisation, N+1 elimination"),
        ("Security / Integration", "JWT, Laravel Sanctum, role-based access control, webhook handling, "
                                   "idempotency, UPI payments, WhatsApp Business API, n8n"),
        ("Operations", "Docker, docker-compose, Nginx, Linux VPS, Cloudflare Tunnels, Git, GitHub "
                       "Actions, release management, incident response"),
    ],
    "jobs": [
        {
            "title": "Full-Stack Developer", "company": "Givni Private Limited",
            "date": "2024 - Present | Patna",
            "scope": "Multi-tenant Laravel SaaS (Laravel 13, PHP 8.3) serving fitness and gym businesses.",
            "bullets": [
                [("RP Fitness Gym ERP", "RP Fitness Gym ERP"),
                 " on Laravel 13 and MySQL: multi-tenant data model, membership lifecycle, recurring "
                 "billing and a UPI payment flow, now in daily production use."],
                "Reduced API response times on high-read endpoints through query optimisation, "
                "composite indexing and Redis caching.",
                [("WhatsApp AI support pipeline", "WhatsApp AI support pipeline"),
                 " (n8n workflows plus LLM prompts) handling 24/7 enquiries and trainer scheduling, "
                 "removing manual first-line support."],
                "Own production operations: Docker deployment, Nginx and Cloudflare Tunnels on Linux "
                "VPS, release rollouts and incident response.",
            ],
        },
        {
            "title": "Intern, Full-Stack Developer", "company": "Digital Innovations",
            "date": "2023 - 2024 | Gurugram",
            "bullets": [
                "Maintained production Laravel applications and cut API response times through query "
                "redesign and index tuning.",
                "Built secure REST APIs with payment and messaging integrations, and supported release "
                "rollouts and production debugging.",
            ],
        },
    ],
    "projects": [
        {
            "title": "AI Telecalling Platform (TeleCall AI)",
            "stack": "FastAPI, MySQL, Redis, OpenAI, Docker",
            "bullets": [
                "Modelled leads, campaigns, calls and transcripts in MySQL and exposed them through "
                "FastAPI, with per-campaign agent configuration and lead scoring driven by webhook "
                "events.",
                [("9-state conversation machine", "9-state conversation machine"),
                 " with an explicit allowed-transition matrix, so invalid state jumps are rejected at "
                 "the service layer rather than stored."],
                "Added transactional campaign guards - DND suppression, frequency caps, calling hours "
                "and daily and monthly budget limits - that auto-pause a campaign before it overspends.",
                [("TelephonyProvider", "TelephonyProvider"),
                 " interface and an LLM dispatcher with an OpenAI-to-Ollama fallback, so the carrier "
                 "or model can be swapped without touching call logic."],
            ],
        },
        {
            "title": "RAG Document Assistant",
            "stack": "FastAPI, LangChain, ChromaDB, Redis, Docker",
            "bullets": [
                "Built the service layer for a document question-answering API: validated PDF uploads, "
                "chunked and indexed with page metadata, and query endpoints returning answers with "
                "source file and page.",
                "Secured endpoints with JWT dependencies and kept conversation state in Redis with a "
                "TTL, so sessions expire without a cleanup job.",
            ],
        },
        {
            "title": "Speech-to-Notes Assistant",
            "stack": "FastAPI, Pydantic, OpenAI, faster-whisper, Docker",
            "bullets": [
                "Built a 7-endpoint REST pipeline (upload, transcribe, summarise, draft email, list, "
                "fetch, delete) with Pydantic request and response contracts and audio format "
                "validation.",
                "Added a second speech-to-text path behind the same interface (hosted API with a local "
                "faster-whisper fallback), so provider downtime degrades service instead of stopping "
                "it.",
            ],
        },
        {
            "title": "Distributed AI Memory Server",
            "stack": "FastAPI, ChromaDB, Cloudflare Tunnels, Hetzner VPS",
            "bullets": [
                "Self-hosted HTTP memory service for multi-agent systems: embedding writes and semantic "
                "retrieval with session-scoped namespaces, replacing a managed vector database "
                "dependency.",
            ],
        },
    ],
    "edu": AI["edu"],
}

for label, data, fname in (
    ("AI", AI, "Raushan-Kumar-Resume-AI-Engineer.docx"),
    ("BACKEND", BACKEND, "Raushan-Kumar-Resume-Backend-Engineer.docx"),
):
    p = make(OUT + "\\" + fname, data)
    print("wrote", p)
