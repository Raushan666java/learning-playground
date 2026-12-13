# Sampark AI — the AI receptionist that never misses an enquiry

For Patna SMBs: coaching institutes, gyms, clinics, salons, brokers. The client's
customers ask on WhatsApp at 9pm — fees, batch timing, trial, slots. Nobody
replies until the owner is free. Sampark AI answers **instantly, in their
language, from the client's own data**, and every question it can't answer
becomes a **captured lead** with the customer's number.

## What the client buys

| | |
|---|---|
| Instant AI replies 24/7 from their own services/prices/timings | no enquiry goes cold |
| Every unanswered question → captured lead with phone number | follow-up list grows by itself |
| Owner dashboard (leads + stats) | sees what customers actually ask |
| Hindi + English + Hinglish | their real customers' language |

## What you sell (pricing)

| | Price |
|---|---|
| Setup: fill THEIR knowledge base, connect WhatsApp, train staff | ₹10–15k one-time |
| Hosting + prompt updates + monthly "what customers asked" report | ₹3–5k/month |

Plumbing: an existing WhatsApp BSP white-label (₹1,199/mo, 10 sub-accounts) or
the client's own BSP account. Your product is the AI layer on top — that's what
₹299/month platforms don't do.

## Run it locally

```
cd 09-projects/sampark-ai
pip install -r requirements.txt
uvicorn app.main:app --reload
# POST /chat {"business_id": "demo-coaching", "message": "fees kya hai?"}
```

Without `OPENAI_API_KEY` it runs the deterministic scripted engine (the demo
path). With a key, replies are LLM-phrased but grounded to the client's data,
degrading to scripted on any failure — a receptionist never goes silent.

## Architecture in one line for interviews

Grounded reply engine (LLM optional, scripted fallback) over per-tenant JSON
knowledge bases, with SQLite lead capture and tenant-isolated lead lists —
12 tests, no network required.

## Files

- `app/knowledge.py` — the client's data IS the product (one JSON per client)
- `app/engine.py` — intent routing, grounded answers, lead-capture fallback
- `app/leads.py` — SQLite lead store, tenant-isolated
- `app/main.py` — FastAPI: /chat, /leads, /stats
- `businesses/*.json` — two working demo tenants (coaching, gym)
- `sales/` — outreach scripts, one-pager, 2-minute demo script
