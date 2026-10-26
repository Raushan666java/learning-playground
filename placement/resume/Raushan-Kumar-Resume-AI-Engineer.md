RAUSHAN KUMAR
AI Engineer | Python, LLM Applications, RAG, FastAPI

Patna, Bihar, India (open to relocation: Mumbai, Bengaluru, Hyderabad, or remote)
raushan919962@gmail.com | +91-8789283403 | linkedin.com/in/raushan-kumar-477465250 | github.com/Raushan666java

PROFESSIONAL SUMMARY

AI Engineer with 3+ years of professional software delivery, focused on LLM applications in
Python. Built a FastAPI retrieval-augmented generation (RAG) service on LangChain and
ChromaDB that answers with page-level citations, a speech-to-notes pipeline that turns
recordings into validated JSON action items, and an AI telecalling platform with
provider-agnostic LLM and telephony layers. Backs that with a production Laravel 13
multi-tenant SaaS and Docker-deployed services on Linux. Looking for AI engineering work
where retrieval accuracy, latency and cost per request are measured rather than assumed.

CORE SKILLS

Languages: Python, SQL, PHP, JavaScript, Bash

AI and LLM: LLM application design, prompt engineering (system prompt templating,
structured JSON output, temperature control), tool and function calling, RAG (chunking,
embeddings, top-k retrieval, citations), LangChain, OpenAI API, Ollama (self-hosted),
embeddings, vector search

Vector and Data: ChromaDB, Redis, MySQL, PostgreSQL, schema design, indexing, SQL query
optimisation

APIs and Backend: FastAPI, Pydantic validation, JWT auth, REST API design, webhooks, n8n,
multi-tenant architecture

Platform and DevOps: Docker, docker-compose, Linux VPS, Nginx, Cloudflare Tunnels, Git,
GitHub Actions, Laravel 13, PHP 8.3

PROFESSIONAL EXPERIENCE

Full-Stack Developer | Givni Private Limited | 2024 - Present | Patna, India
Scope: multi-tenant Laravel SaaS (Laravel 13, PHP 8.3) serving fitness and gym businesses.
- Built a WhatsApp AI support pipeline (n8n workflows plus LLM prompts) handling 24/7
  enquiries and trainer scheduling, removing manual first-line support.
- Shipped RP Fitness Gym ERP into daily production: UPI payments, membership lifecycle and
  recurring billing.
- Own production operations: Docker deployments, Nginx and Cloudflare Tunnels on Linux VPS,
  release rollouts and incident response.

Intern, Full-Stack Developer | Digital Innovations | 2023 - 2024 | Gurugram, India
- Maintained production Laravel applications, cut API response times through query redesign
  and index tuning, and built secure REST APIs with payment and messaging integrations.

PROJECTS

RAG Document Assistant | FastAPI, LangChain, ChromaDB, OpenAI Embeddings, Redis, Docker
- Indexed PDFs into a Chroma vector store using 1,000-character chunks with 200-character
  overlap and page-level metadata, so every answer returns its source file and page.
- Built the retrieval chain (top-4 similarity search plus a stuff-documents prompt) with an
  explicit cannot-answer rule to suppress hallucination, and Redis session history with TTL.
- Shipped as JWT-protected FastAPI upload and chat endpoints, containerised with Docker and
  docker-compose.

Speech-to-Notes Assistant | FastAPI, OpenAI, faster-whisper, Pydantic, Docker
- Built a transcription, summarisation and email-draft pipeline over 7 REST endpoints with
  Pydantic request and response contracts.
- Two speech-to-text paths (hosted API plus local faster-whisper fallback) and upload
  validation, so a provider outage degrades instead of failing.
- Forced JSON output via response_format json_object at temperature 0.3, with a parser
  fallback so malformed model output still returns a usable summary; extracts action items
  with assignee, priority and deadline.

AI Telecalling Platform (TeleCall AI) | FastAPI, OpenAI, Ollama, MySQL, React, Docker
- Outbound AI calling platform: lead import, per-campaign agent configuration, scheduling,
  transcript analysis and lead scoring.
- Kept model and carrier replaceable behind two interfaces: a TelephonyProvider abstraction
  (Bland.ai implemented, Twilio and Exotel pluggable) and an LLM layer that falls back from
  OpenAI to self-hosted Ollama.
- A 9-state conversation machine blocks illegal transitions; a post-call prompt at low
  temperature extracts structured outcomes; DND, frequency caps, calling hours and budget
  guards auto-pause campaigns. Cost model: INR 6.75 per call managed versus INR 0.18
  self-hosted.

Distributed AI Memory Server | FastAPI, ChromaDB, Cloudflare Tunnels, Hetzner VPS
- Self-hosted persistent memory for multi-agent systems: embedding writes and semantic
  retrieval over HTTP with session-scoped namespaces, removing managed vector database cost.

EDUCATION

Bachelor of Technology (B.Tech), Computer Science and Engineering
Maharshi Dayanand University (MDU), Rohtak, Haryana | 2023

---
INTERNAL NOTE - delete before sending: full audit in AUDIT-REPORT.md. ApexPillar, OnRoute
and the Construction ERP were removed at your request on 2026-10-26; that also removed the
9-app, GST/TDS and Razorpay/Cashfree/Twilio evidence. See section 9 of the audit for what
that costs and how to restore it without naming the company.
