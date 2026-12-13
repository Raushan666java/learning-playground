# Cost Model

Complete cost breakdown in ₹ for every provider combination. All calculations assume **1.5 minute average call duration**.

---

## Cost Per Minute by Provider

### Telephony

| Provider | Cost/Minute | Cost/Call (1.5 min) | Notes |
|---|---|---|---|
| **Twilio** | ₹1.60 | ₹2.40 | US number, outbound India |
| **Twilio (India number)** | ₹0.90 | ₹1.35 | Local Indian number |
| **Exotel** | ₹0.50 | ₹0.75 | Indian telephony provider |
| **Tata SIP 500 UL** | ₹0.12 | ₹0.18 | SIP trunk, cheapest Indian |
| **Bland.ai** | ~₹4.50 | ~₹6.75 | Includes AI voice + telephony |

### AI (STT + LLM + TTS)

| Provider | Cost/Minute | Cost/Call (1.5 min) | Notes |
|---|---|---|---|
| **OpenAI Realtime API** | ₹3.60 | ₹5.40 | All-in-one (STT+LLM+TTS) |
| **OpenAI GPT-4o + Whisper + TTS** | ₹2.70 | ₹4.05 | Separate STT/LLM/TTS |
| **OpenAI GPT-4o-mini + Whisper + TTS** | ₹0.45 | ₹0.68 | Budget OpenAI stack |
| **Deepgram + GPT-4o + ElevenLabs** | ₹2.25 | ₹3.38 | Best quality, expensive |
| **Deepgram + Claude + ElevenLabs** | ₹2.00 | ₹3.00 | Alternative quality stack |
| **Self-hosted (whisper + Ollama + Piper)** | ₹0.00 | ₹0.00 | Runs on your VPS (free) |

---

## Complete Stack Cost Per Call

| Stack | Telephony | AI | Total/Call | Monthly (500 calls/day) |
|---|---|---|---|---|
| **Bland.ai (all-in-one)** | — | — | ₹6.75 | ₹1,01,250 |
| **Twilio + OpenAI GPT-4o** | ₹2.40 | ₹4.05 | ₹6.45 | ₹96,750 |
| **Twilio + OpenAI GPT-4o-mini** | ₹2.40 | ₹0.68 | ₹3.08 | ₹46,200 |
| **Exotel + OpenAI GPT-4o-mini** | ₹0.75 | ₹0.68 | ₹1.43 | ₹21,450 |
| **Tata SIP + OpenAI GPT-4o-mini** | ₹0.18 | ₹0.68 | ₹0.86 | ₹12,900 |
| **Tata SIP + Self-hosted AI** | ₹0.18 | ₹0.00 | ₹0.18 | ₹2,700 |
| **Exotel + Self-hosted AI** | ₹0.75 | ₹0.00 | ₹0.75 | ₹11,250 |

---

## Monthly Cost at Different Volumes

### At ₹0.18/call (Tata SIP + Self-hosted AI)

| Calls/Day | Calls/Month | Monthly Cost | Daily Cost |
|---|---|---|---|
| 100 | 3,000 | ₹540 | ₹18 |
| 200 | 6,000 | ₹1,080 | ₹36 |
| 500 | 15,000 | ₹2,700 | ₹90 |
| 700 | 21,000 | ₹3,780 | ₹126 |
| 1000 | 30,000 | ₹5,400 | ₹180 |

### At ₹0.86/call (Tata SIP + GPT-4o-mini)

| Calls/Day | Calls/Month | Monthly Cost | Daily Cost |
|---|---|---|---|
| 100 | 3,000 | ₹2,580 | ₹86 |
| 200 | 6,000 | ₹5,160 | ₹172 |
| 500 | 15,000 | ₹12,900 | ₹430 |
| 700 | 21,000 | ₹18,060 | ₹602 |

---

## VPS Cost for Self-Hosted AI

Running all AI components on your own VPS:

| Component | RAM | CPU | Monthly VPS Cost |
|---|---|---|---|
| **faster-whisper** (STT) | 2GB | 2 cores | — |
| **Ollama + Llama 3.1 8B** (LLM) | 8GB | 4 cores | — |
| **Piper** (TTS) | 512MB | 1 core | — |
| **Total VPS** | 11GB | 4 cores | ₹800-1,500 |

**VPS providers (India):**
- DigitalOcean: $12/mo (~₹1,000) for 8GB
- Hetzner: €6/mo (~₹550) for 8GB
- AWS Lightsail: $10/mo (~₹830) for 8GB
- Your own server: ₹0

---

## Recommended Stack for ₹5,000/month

| Component | Choice | Monthly Cost |
|---|---|---|
| Telephony | Tata SIP 500 UL | ₹2,700 (500 calls/day) |
| AI (VPS) | Self-hosted whisper + Ollama + Piper | ₹800 (VPS) |
| **Total** | | **₹3,500** |

**Remaining budget:** ₹1,500 for SMS, recording storage, monitoring.

---

## Hidden Costs to Consider

| Item | Cost | Notes |
|---|---|---|
| Recording storage | ₹0.02/GB/month | S3 or local |
| SMS follow-ups | ₹0.20-0.50/SMS | After calls |
| Monitoring | ₹0-500/month | Grafana/Datadog |
| Number rental | ₹100-500/month | If using virtual numbers |
| API rate limits | ₹0 | But causes retries |

---

## Cost Tracking in Code

The system tracks costs in the `openai_usage` table:

```python
# In brain.py
await database.insert_openai_usage(
    call_id=call_id,
    model="gpt-4o",
    prompt_tokens=usage["prompt_tokens"],
    completion_tokens=usage["completion_tokens"],
    total_tokens=usage["total_tokens"],
    estimated_cost=usage["estimated_cost"],
    purpose="conversation",
)
```

**Dashboard shows:**
- Today's cost
- This month's cost
- Cost per call average
- Cost by agent/purpose
- Budget utilization percentage

---

## File Reference

- **Cost tracking:** `app/services/ai/brain.py:87-95`
- **Budget guard:** `app/routes/calls.py:23-25`, `app/routes/campaigns.py:120-124`
- **Cost queries:** `app/services/database.py` → `get_today_cost()`, `get_month_cost()`, `get_cost_analytics()`
- **Config:** `app/config.py:33-35` → `DAILY_BUDGET_LIMIT`, `MONTHLY_BUDGET_LIMIT`
