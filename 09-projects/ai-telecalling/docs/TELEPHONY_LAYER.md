# Telephony Layer

The telephony layer provides a **provider-agnostic abstraction** for making phone calls. Any SIP/VoIP/AI telephony provider can be plugged in by implementing the `TelephonyProvider` interface.

---

## Architecture

```
app/services/telephony/
├── base.py      ← Abstract TelephonyProvider interface
├── bland.py     ← Bland.ai implementation
└── (future)     ← Twilio, Exotel, Tata SIP, etc.
```

---

## Abstract Interface

```python
class TelephonyProvider(ABC):
    @abstractmethod
    async def make_call(
        self,
        phone_number: str,      # E.164 format: +919876543210
        task: str,              # System prompt / call instructions
        voice: str = "maya",    # Voice ID
        record: bool = True,    # Record the call
        max_duration: int = 300,# Max seconds
        language: str = "en",   # BCP-47 language code
        metadata: dict = None,  # Custom data passed through
        transfer_to: str = None # Transfer number
    ) -> dict:
        pass

    @abstractmethod
    async def get_call_status(self, call_id: str) -> dict:
        pass

    @abstractmethod
    async def download_recording(self, recording_url: str, call_id: str) -> str | None:
        pass

    @abstractmethod
    async def verify_connection(self) -> bool:
        pass
```

---

## Bland.ai Implementation

### `make_call()`
**API:** `POST https://api.bland.ai/v1/calls`

**Payload:**
```json
{
  "phone_number": "+919876543210",
  "task": "You are calling Priya from AI Academy about our Enterprise plan...",
  "voice": "maya",
  "record": true,
  "max_duration": 300,
  "reduce_latency": true,
  "answered_by_enabled": true,
  "language": "en",
  "metadata": {"agent_config_id": 1, "lead_id": 5, "campaign_id": 2},
  "transfer_list": {"default": "+919876543210"}
}
```

**Response:**
```json
{
  "call_id": "abc123-def456",
  "status": "queued"
}
```

### `get_call_status()`
**API:** `GET https://api.bland.ai/v1/calls/{call_id}`

Returns call status, duration, transcript, recording URL, price.

### `download_recording()`
Downloads MP3 recording from Bland's URL and saves to `recordings/` directory.

### `verify_connection()`
**API:** `GET https://api.bland.ai/v1/me`

Checks if the API key is valid and the service is reachable.

---

## Webhook Flow

When a Bland.ai call completes, it sends a POST to `/webhooks/bland`:

```
Bland.ai → POST /webhooks/bland → Update call record → Analyze transcript → Update lead
```

**Webhook payload:**
```json
{
  "call_id": "abc123",
  "status": "completed",
  "concatenated_transcript": "AI: Hello! ... Lead: Hi ...",
  "summary": "Call about Enterprise plan",
  "duration": 120,
  "price": 0.05,
  "recording_url": "https://storage.bland.ai/recordings/abc123.mp3",
  "to": "+919876543210"
}
```

**Processing steps:**
1. Update call record with duration, price, recording URL
2. Download recording to local storage
3. If duration < `MIN_VOICEMAIL_DURATION` → mark as voicemail, skip analysis
4. Run structured analysis (OpenAI parses transcript → lead_status, sentiment, score)
5. Update lead record with results
6. Store transcript

---

## Adding a New Provider

### Step 1: Implement the interface

```python
# app/services/telephony/twilio_provider.py
from app.services.telephony.base import TelephonyProvider

class TwilioProvider(TelephonyProvider):
    async def make_call(self, phone_number, task, voice="alice",
                        record=True, max_duration=300, language="en",
                        metadata=None, transfer_to=None) -> dict:
        # Twilio API call here
        pass

    async def get_call_status(self, call_id: str) -> dict:
        pass

    async def download_recording(self, recording_url: str, call_id: str) -> str | None:
        pass

    async def verify_connection(self) -> bool:
        pass
```

### Step 2: Update the config

```python
# app/config.py
TELEPHONY_PROVIDER: str = "bland"  # or "twilio", "exotel", "tata"
```

### Step 3: Update routes to use the configured provider

```python
# app/routes/calls.py
from app.config import settings

if settings.TELEPHONY_PROVIDER == "twilio":
    from app.services.telephony.twilio_provider import TwilioProvider
    provider = TwilioProvider()
else:
    from app.services.telephony.bland import bland_provider
    provider = bland_provider
```

---

## Provider Comparison

| Feature | Bland.ai | Twilio | Exotel | Tata SIP |
|---|---|---|---|---|
| Setup complexity | Low | Medium | Medium | High |
| AI voice built-in | Yes | No | No | No |
| Indian phone numbers | Yes | Yes | Yes | Yes |
| Cost/minute | ~₹4.50 | ₹0.90-1.60 | ₹0.50 | ₹0.12 |
| Webhook support | Yes | Yes | Yes | Custom |
| Recording | Yes | Yes | Yes | Custom |
| Transfer support | Yes | Yes | Yes | Yes |

---

## File Reference

- **Interface:** `app/services/telephony/base.py`
- **Bland.ai:** `app/services/telephony/bland.py`
- **Call initiation:** `app/routes/calls.py:22-68`
- **Webhook handler:** `app/routes/calls.py:71-156`
