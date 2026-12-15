RAUSHAN KUMAR
Backend Engineer | Python, Laravel/PHP, REST APIs, MySQL

Patna, Bihar, India (open to relocation: Mumbai, Bengaluru, Hyderabad, or remote)
raushan919962@gmail.com | +91-8789283403 | linkedin.com/in/raushan-kumar-477465250 | github.com/Raushan666java

PROFESSIONAL SUMMARY

Backend engineer with 3+ years building and operating production systems: a multi-tenant
Laravel 13 SaaS in daily commercial use, Python FastAPI services, and data-heavy REST APIs.
Owns a service end to end - schema design and migrations, API contracts and validation,
authentication, payment and webhook flows, Redis caching, containerised deployment, and
incident response on Linux. Also builds the AI-facing services on top of that backend -
FastAPI LLM APIs with structured output, retrieval and provider fallbacks.

CORE SKILLS

Languages: PHP 8.3, Python, SQL, JavaScript, Bash

Backend: Laravel 13, FastAPI, Eloquent ORM, Pydantic, REST API design, multi-tenant
architecture, queues and background jobs

Data: MySQL, PostgreSQL, Redis, schema design, migrations, composite indexes, query
optimisation, N+1 elimination

Security and Integration: JWT, Laravel Sanctum, role-based access control, webhook handling,
idempotency, UPI payments, WhatsApp Business API, n8n

Operations: Docker, docker-compose, Nginx, Linux VPS, Cloudflare Tunnels, Git, GitHub
Actions, release management, incident response

PROFESSIONAL EXPERIENCE

Full-Stack Developer | Givni Private Limited | 2024 - Present | Patna, India
Scope: multi-tenant Laravel SaaS (Laravel 13, PHP 8.3) serving fitness and gym businesses.
- Designed and shipped RP Fitness Gym ERP on Laravel 13 and MySQL: multi-tenant data model,
  membership lifecycle, recurring billing and a UPI payment flow, now in daily production
  use.
- Reduced API response times on high-read endpoints through query optimisation, composite
  indexing and Redis caching.
- Built a WhatsApp AI support pipeline (n8n workflows plus LLM prompts) handling 24/7
  enquiries and trainer scheduling, removing manual first-line support.
- Own production operations: Docker deployment, Nginx and Cloudflare Tunnels on Linux VPS,
  release rollouts and incident response.

Intern, Full-Stack Developer | Digital Innovations | 2023 - 2024 | Gurugram, India
- Maintained production Laravel applications and cut API response times through query
  redesign and index tuning.
- Built secure REST APIs with payment and messaging integrations, and supported release
  rollouts and production debugging.

PROJECTS

AI Telecalling Platform (TeleCall AI) | FastAPI, MySQL, Redis, OpenAI, Docker
- Modelled leads, campaigns, calls and transcripts in MySQL and exposed them through
  FastAPI, with per-campaign agent configuration and lead scoring driven by webhook events.
- Enforced a 9-state conversation machine with an explicit allowed-transition matrix, so
  invalid state jumps are rejected at the service layer rather than stored.
- Added transactional campaign guards - DND suppression, frequency caps, calling hours and
  daily and monthly budget limits - that auto-pause a campaign before it overspends.
- Abstracted the carrier and model behind a TelephonyProvider interface and an LLM
  dispatcher with an OpenAI-to-Ollama fallback, so either can be swapped without touching
  call logic.

RAG Document Assistant | FastAPI, LangChain, ChromaDB, Redis, Docker
- Built the service layer for a document question-answering API: validated PDF uploads,
  chunked and indexed with page metadata, and query endpoints returning answers with source
  file and page.
- Secured endpoints with JWT dependencies and kept conversation state in Redis with a TTL,
  so sessions expire without a cleanup job.

Speech-to-Notes Assistant | FastAPI, Pydantic, OpenAI, faster-whisper, Docker
- Built a 7-endpoint REST pipeline (upload, transcribe, summarise, draft email, list, fetch,
  delete) with Pydantic request and response contracts and audio format validation.
- Added a second speech-to-text path behind the same interface (hosted API with a local
  faster-whisper fallback), so provider downtime degrades service instead of stopping it.

Distributed AI Memory Server | FastAPI, ChromaDB, Cloudflare Tunnels, Hetzner VPS
- Self-hosted HTTP memory service for multi-agent systems: embedding writes and semantic
  retrieval with session-scoped namespaces, replacing a managed vector database dependency.

EDUCATION

Bachelor of Technology (B.Tech), Computer Science and Engineering
Maharshi Dayanand University (MDU), Rohtak, Haryana | 2023
