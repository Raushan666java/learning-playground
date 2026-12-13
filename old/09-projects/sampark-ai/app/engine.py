"""Reply engine: grounded answers, intent routing, lead capture on fallback.

Two implementations of the same interface:

    ScriptedReplier  - rules + templates. Works with NO API key. This is what
                       you demo with before a client signs, and the fallback
                       when the LLM is down. Deterministic, testable.
    LLMReplier       - grounded on the business profile, strict "answer only
                       from this data" prompt. Degrades to scripted on any
                       failure - a client's receptionist never goes silent.

The design rule from the agent module applies: the LLM may phrase the answer,
but the KNOWLEDGE and the LIMITS live in code and data.
"""

from __future__ import annotations

from dataclasses import dataclass

from .knowledge import BusinessProfile

GREETING_WORDS = ("hi", "hello", "hey", "namaste", "hii", "start", "नमस्ते")
PRICING_WORDS = ("price", "fees", "fee", "cost", "kitna", "kitne", "charge", "rate", "package", "fees kya")
TIMING_WORDS = ("timing", "time", "hours", "open", "close", "kab", "schedule", "batch", "shift")
BOOKING_WORDS = ("book", "join", "trial", "enroll", "admission", "appointment", "slot", "visit", "demo")

LEAD_CAPTURE_PROMPT = (
    "Ye sawaal main owner ke liye note kar liya hai - turant jawab mil jayega. "
    "Aapka WhatsApp number de dijiye taaki hum aapse contact kar sakein?"
)


@dataclass(frozen=True)
class Reply:
    intent: str
    text: str
    lead_required: bool = False


class ScriptedReplier:
    """Rules + templates. Deterministic. The offline default."""

    def reply(self, message: str, profile: BusinessProfile) -> Reply:
        text = message.lower().strip()

        if len(text) <= 40 and any(word in text for word in GREETING_WORDS):
            return Reply("greeting", profile.greeting)

        if any(word in text for word in PRICING_WORDS):
            services = "\n".join(
                f"• {name}: {details}" for name, details in profile.services.items()
            )
            return Reply("pricing", f"{profile.name} - rates:\n{services}")

        for keyword, answer in profile.faqs.items():
            if keyword in text:
                return Reply(keyword, answer)

        if any(word in text for word in TIMING_WORDS):
            return Reply("timing", profile.faqs.get("timing", LEAD_CAPTURE_PROMPT))

        if any(word in text for word in BOOKING_WORDS):
            return Reply("booking", profile.booking_note)

        return Reply("lead_capture", LEAD_CAPTURE_PROMPT, lead_required=True)


class LLMReplier:
    """Grounded on the profile; degrades to ScriptedReplier on any failure."""

    def __init__(self, model: str = "gpt-4o-mini") -> None:
        self.model = model
        self._fallback = ScriptedReplier()

    def reply(self, message: str, profile: BusinessProfile) -> Reply:
        try:
            from openai import OpenAI  # optional dependency
        except ImportError:
            return self._fallback.reply(message, profile)

        import os

        api_key = os.environ.get("OPENAI_API_KEY")
        if not api_key:
            return self._fallback.reply(message, profile)

        system = (
            "You are the WhatsApp receptionist of an Indian business. Answer ONLY "
            "from the business data below. Reply in the language of the question "
            "(Hinglish is normal). If the data does not contain the answer, do not "
            "invent anything - reply exactly by asking for the customer's phone "
            "number so the owner can follow up.\n\n"
            f"{profile.grounding_text()}"
        )
        try:
            client = OpenAI(api_key=api_key)
            response = client.chat.completions.create(
                model=self.model,
                temperature=0.0,
                max_tokens=300,
                messages=[
                    {"role": "system", "content": system},
                    {"role": "user", "content": message},
                ],
            )
            text = (response.choices[0].message.content or "").strip()
            if not text:
                return self._fallback.reply(message, profile)
            return Reply("answered", text)
        except Exception:
            # Receptionist never goes silent: degrade, do not crash.
            return self._fallback.reply(message, profile)
