# RAUSHAN KUMAR

**AI Engineer** · Python · LLMs · RAG · Agents · Laravel/PHP backend · 3+ yrs production

Patna, India — open to relocation (Mumbai / Bengaluru / Hyderabad) and remote
hello@apexpillar.tech · +91-XXXXXXXXXX · linkedin.com/in/raushan-kumar-477465250 · github.com/Raushan666java · apexpillar.tech

---

## SUMMARY

AI Engineer with 3+ years of production software experience, now specialising in LLM
applications built on a backend foundation. Ships production Laravel systems (9 applications
across Laravel 10–13) as well as an **AI telecalling platform** — FastAPI, LLM-driven
conversation, provider-agnostic telephony. Also builds RAG retrieval over vector databases,
agent workflows and Docker deployments on Linux. Author of a 1,900+ lesson open-source AI
engineering curriculum. Looking for an AI Engineer role where backend reliability and LLM
delivery both matter.

---

## TECHNICAL SKILLS

| | |
|---|---|
| **Languages** | Python, PHP, TypeScript, JavaScript, SQL, Java, Bash |
| **AI / LLM** | RAG, prompt engineering, tool & function calling, LangGraph, LangChain, MCP, OpenAI API, Anthropic API, embeddings, vector search, Whisper |
| **Laravel / PHP** | Laravel 10–13 (PHP 8.1–8.3), Eloquent, queues & jobs, Sanctum, Spatie permission / activity-log / media-library, Yajra DataTables, Maatwebsite Excel, DomPDF + spatie-pdf + FPDI, Laravel AI SDK, laravel/mcp |
| **Backend** | FastAPI, REST APIs, Spring Boot, n8n, webhooks, third-party integrations |
| **Data** | PostgreSQL, MySQL, ChromaDB (vector database), Redis (predis), SQL query optimisation |
| **DevOps** | Docker, Git / GitHub, GitHub Actions, Linux VPS, Nginx, Cloudflare Tunnels |
| **Integrations** | Razorpay, Cashfree, Twilio (SMS + voice), Pusher broadcasting, WhatsApp Business API |
| **Practices** | System design, OOP, data structures & algorithms (Python), API security, multi-tenant SaaS |

---

## EXPERIENCE

### Full-Stack Developer — Givni Private Limited
**2024 – Present · Patna, India**

- Built and shipped **RP Fitness Gym ERP** (Laravel, MySQL, Vue) now running daily operations for hundreds of active members, including UPI payment processing and automated membership lifecycle.
- Designed a **WhatsApp AI support pipeline** (n8n + LLM prompts) handling 24/7 customer inquiries and trainer scheduling, removing manual first-line support.
- Owned production deployment, scaling and maintenance of multi-tenant Laravel SaaS (Laravel 13, PHP 8.3) on Linux VPS with Docker, Nginx and Cloudflare Tunnels.
- Improved API response times through query optimisation, indexing and caching on high-read endpoints.

### Founder & Lead Developer — ApexPillar Technologies
**2022 – Present · Remote**

- Grew a solo freelance practice into a studio shipping AI-powered SaaS: ERPs, automation pipelines and LLM-backed tools.
- Delivered **9 production Laravel applications** (Laravel 10–13, PHP 8.1–8.3) for construction, insurance, matrimony, energy and CRM clients — role-based access (Spatie Permission), audit trails, PDF/Excel document pipelines (DomPDF, spatie-pdf, FPDI, Maatwebsite) and Razorpay / Cashfree / Twilio integrations.
- Delivered **Pragati Construction ERP**, digitising legacy resource and finance tracking for a construction business.
- Built **Purvanchal Flow Studio**, an automated media pipeline (ACE-Step, YuE, MoneyPrinterTurbo) covering script → audio → captions → render → publish.
- Launched **Biodata AI Generator** (Laravel + DOMPDF + LLM) producing personalised documents instantly.

### Intern, Full-Stack Developer — Digital Innovations
**2023 – 2024 · Gurugram, India**

- Maintained and optimised high-traffic Laravel applications, improving API response times via database query design.
- Developed secure REST APIs and integrated payment and messaging gateways.

---

## PROJECTS

### AI Telecalling Platform — TeleCall AI
*FastAPI · MySQL · React + TypeScript · Bland.ai · OpenAI · Docker*

Outbound AI calling platform that runs scripted sales conversations end to end: lead
import, per-campaign agent configuration, scheduling, call execution, transcript analysis
and lead scoring, with an operations dashboard.

- Abstracted telephony behind a `TelephonyProvider` interface (Bland.ai implemented;
  Twilio, Exotel and Tata SIP pluggable), so the campaign engine switches carrier without
  touching call logic.
- Enforced conversation correctness with a **9-state machine** and an explicit
  allowed-transition matrix (introduction → identify → discover → qualify → handle
  objection → book demo or transfer to human), blocking illegal jumps mid-call.
- Built the webhook pipeline that ingests completed calls, stores recordings, and uses an
  LLM to extract structured outcomes — interest level, sentiment, demo booked, callback —
  back onto the lead record.
- Added operational guardrails that auto-pause campaigns: DND suppression, per-lead
  frequency caps, calling-hour windows, retry delays and daily/monthly budget limits.
- Instrumented per-call token and cost tracking, and modelled the stack down from
  ~₹6.75/call on a managed provider to ~₹0.18/call with self-hosted Whisper + Ollama + Piper.

### Distributed AI Memory Server
*FastAPI · ChromaDB · Cloudflare Tunnels · Hetzner VPS*

Self-hosted persistent memory layer for multi-agent systems. Exposes embedding write and
semantic retrieval over HTTP with session-scoped namespaces, giving agents long-term recall
across sessions without managed vector-DB cost or vendor lock-in.

### ApexERP — AI-First Business Suite
*Laravel · n8n · OpenAI · WhatsApp Business API*

WhatsApp-driven ERP for small businesses in emerging markets, running in production at a
fitness facility. Handles UPI payments, membership automation and a context-aware support
bot that resolves tier-1 customer questions without staff involvement.

### 1,900+ Lesson AI Engineering Knowledge Base
*Python · TypeScript · MkDocs · Docusaurus · GitHub Pages*

Open-source curriculum spanning Python, DSA, ML/DL, LLMs, RAG, agent systems, MLOps and
system design, with programmatic diagram generation and a deployed documentation site.
Built to make a self-taught transition auditable and reusable by other engineers.

---

## EDUCATION

**B.Tech, Computer Science** — Bihar, India — 2023

---

## WRITING & OPEN SOURCE

| Domain | Scope |
|---|---|
| AI engineering & LLM systems | RAG architectures, LangGraph state machines, MCP integrations, agent loops |
| Java & Spring Boot | 20,000+ lines: OOP, concurrency, JVM internals, Spring DI, microservices |
| Laravel ecosystem | 54 chapters, from framework basics to AI SDK and MCP server integration |
| CS fundamentals | DSA bank (125+ problems), advanced SQL tuning guide (75+ problems) |

---

> **Fill before sending:** phone number, and any metric marked in `RESUME-PLAYBOOK.md`
> §6 (the "numbers to confirm" list). Never ship an invented number — interviewers verify.
