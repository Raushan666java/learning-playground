RAUSHAN KUMAR
AI Engineer | Python, LLM Applications, RAG, FastAPI | Production Backend

Patna, Bihar, India (open to relocation: Mumbai, Bengaluru, Hyderabad, or remote)
raushan919962@gmail.com | +91-8789283403 | linkedin.com/in/raushan-kumar-477465250 | github.com/Raushan666java | apexpillar.tech

PROFESSIONAL SUMMARY

AI Engineer with 3+ years of production software delivery, focused on LLM applications in
Python. Built a FastAPI retrieval-augmented generation (RAG) service on LangChain and
ChromaDB with page-level citations, and an AI telecalling platform with provider-agnostic
LLM and telephony layers, a 9-state conversation machine and per-call cost instrumentation.
Backs that AI work with 9 production business applications shipped on Laravel 10-13 and
PHP 8.1-8.3. Looking for AI engineering work where retrieval accuracy, latency and cost
per request are measured rather than assumed.

CORE SKILLS

Languages: Python, SQL, PHP, JavaScript, Bash

AI and LLM: LLM application design, prompt engineering (templated system prompts,
structured JSON output), tool and function calling, RAG (chunking, embeddings, top-k
retrieval, citations), LangChain, OpenAI API, Ollama (self-hosted), embeddings, vector
search

Vector and Data: ChromaDB, Redis, MySQL, PostgreSQL, schema design, indexing, SQL query
optimisation

APIs and Backend: FastAPI, Pydantic validation, JWT auth, REST API design, webhooks, n8n,
multi-tenant architecture

Platform and DevOps: Docker, docker-compose, Linux VPS, Nginx, Cloudflare Tunnels, Git,
GitHub Actions, Laravel 10-13, PHP 8.1-8.3

PROFESSIONAL EXPERIENCE

Full-Stack Developer | Givni Private Limited | 2024 - Present | Patna, India
Scope: multi-tenant Laravel SaaS (Laravel 13, PHP 8.3) serving fitness and gym businesses.
- Built a WhatsApp AI support pipeline (n8n workflows plus LLM prompts) handling 24/7
  enquiries and trainer scheduling, removing manual first-line support.
- Shipped RP Fitness Gym ERP into daily production: UPI payments, membership lifecycle and
  recurring billing.
- Own production operations: Docker deployments, Nginx and Cloudflare Tunnels on Linux VPS,
  release rollouts and incident response.

Founder and Lead Developer | ApexPillar Technologies | 2022 - Present | Remote
Scope: 9 client applications across construction, outdoor advertising, insurance,
matrimony and CRM domains.
- Delivered 9 production applications on Laravel 10-13 and PHP 8.1-8.3 with role-based
  access control, audit trails, GST invoicing and PDF/Excel document pipelines.
- Integrated Razorpay, Cashfree and Twilio with idempotent webhook handling, so payment and
  messaging events are never double-processed.
- Cut N+1 query load on admin screens with eager loading, composite indexes and Redis
  caching.

Intern, Full-Stack Developer | Digital Innovations | 2023 - 2024 | Gurugram, India
- Maintained production Laravel applications, cut API response times through query
  redesign and index tuning, and built secure REST APIs with payment and messaging
  integrations.

PROJECTS

RAG Document Assistant | FastAPI, LangChain, ChromaDB, OpenAI Embeddings, Redis, Docker
- Indexed uploaded PDFs into a Chroma vector store using 1,000-character chunks with
  200-character overlap and page-level metadata, so every answer returns its source file
  and page number.
- Built the retrieval chain (top-4 similarity search plus a stuff-documents prompt) with an
  explicit cannot-answer instruction to suppress hallucination, and Redis-backed session
  history with TTL.
- Exposed it as JWT-protected FastAPI upload and chat endpoints, containerised with a
  Dockerfile and docker-compose.

AI Telecalling Platform (TeleCall AI) | FastAPI, OpenAI, Ollama, MySQL, React, Docker
- Outbound AI calling platform: lead import, per-campaign agent configuration, scheduling,
  transcript analysis and lead scoring.
- Kept the model and carrier replaceable behind two interfaces: a TelephonyProvider
  abstraction (Bland.ai implemented, Twilio and Exotel pluggable) and an LLM layer that
  falls back from OpenAI to self-hosted Ollama.
- A 9-state conversation machine blocks illegal transitions; a post-call prompt at low
  temperature extracts structured outcomes; DND, frequency caps, calling hours and budget
  guards auto-pause campaigns. Cost model: INR 6.75 per call managed versus INR 0.18
  self-hosted.

Distributed AI Memory Server | FastAPI, ChromaDB, Cloudflare Tunnels, Hetzner VPS
- Self-hosted persistent memory for multi-agent systems: embedding writes and semantic
  retrieval over HTTP with session-scoped namespaces, removing managed vector database
  cost.

Enterprise ERP Systems - Construction and Outdoor Advertising | Laravel 10-12,
PHP 8.1-8.3, MySQL
- Construction ERP across 90+ models: projects, contractors, GST, TDS, retention, payroll
  and attendance, tool allocation ledger, bank loans and EMIs.
- Outdoor advertising ERP: job card to invoice workflow with client confirmation forms,
  site and location bookings, printing and mounting costs, review approvals and GST
  invoicing.

EDUCATION

Bachelor of Technology (B.Tech), Computer Science and Engineering
Maharshi Dayanand University (MDU), Rohtak, Haryana | 2023

---
INTERNAL NOTE - delete before sending: audit report is in AUDIT-AI-COE.md. Confirm the
open questions in section 8 before claiming TypeScript, Java, Spring Boot, LangGraph, MCP,
Anthropic API, Whisper or any user-count metric again.
