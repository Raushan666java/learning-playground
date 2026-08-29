"""Voice agent orchestrator — glues STT → LLM → TTS into a callable voice loop.

This is a pure orchestration layer with no telephony coupling: the caller
streams the customer's audio in (or text), gets the agent's reply text and
audio out. The telephony bridge (SIP/LiveKit/WebSocket) handles transport.

Usage (WebSocket style):
    agent = VoiceAgent(agent_config, lead=lead)
    reply = await agent.process_audio(audio_pcm_bytes)      # -> {text, wav, state, ...}
    reply = await agent.process_text("I'm interested, tell me more")
"""

from __future__ import annotations

import logging
import time

from app.config import settings
from app.services.ai import llm, stt, tts
from app.services.ai.conversation import (
    TOOL_DEFINITIONS, TRANSITIONS, STATE_DESCRIPTIONS, CallState,
)

logger = logging.getLogger(__name__)


class VoiceAgent:
    """Stateful agent that turns speech into a spoken sales conversation."""

    def __init__(self, agent_config: dict | None = None, lead: dict | None = None,
                 system_extra: str = "", language: str = ""):
        self.agent_config = agent_config or {}
        self.lead = lead or {}
        self.system_extra = system_extra
        self.language = language or settings.DEFAULT_LANGUAGE
        self.state = CallState.CALL_STARTED
        self.messages: list[dict] = []
        self.lead_score = 50
        self.sentiment = "neutral"
        self.interest_level = "medium"
        self.tool_results: dict = {}
        self.start_time = time.time()
        self.call_id: str | None = None

    # ── LLM provider helpers ─────────────────────────────────────────────
    def _llm_available(self) -> bool:
        if settings.LLM_PROVIDER == "ollama":
            return True
        if settings.LLM_PROVIDER == "openai":
            return bool(settings.OPENAI_API_KEY and not settings.OPENAI_API_KEY.startswith("sk-xxx"))
        # auto
        return True

    def _build_system_prompt(self) -> str:
        company = settings.COMPANY_NAME
        base = (
            f"You are a professional, friendly AI sales assistant calling on behalf of {company}. "
            f"Conduct the call in {self.language or 'English (English)'.replace('(English)', 'English')}."
        )
        if self.agent_config.get("name"):
            base += (
                f"\nYour name is {self.agent_config['name']}. You are selling: "
                f"{self.agent_config.get('product_description', 'our product')}."
            )
        if self.agent_config.get("opening_script"):
            base += f"\nOpening script: {self.agent_config['opening_script']}"
        if self.agent_config.get("objection_handling"):
            base += f"\nCommon objections and how to handle them: {self.agent_config['objection_handling']}"
        if self.lead:
            base += (
                f"\nAbout the lead: name={self.lead.get('name', 'unknown')}, "
                f"company={self.lead.get('company_name', 'unknown')}, "
                f"phone={self.lead.get('phone_number', 'unknown')}."
            )
        if self.system_extra:
            base += f"\n{self.system_extra}"
        base += (
            f"\nCurrent context: you are in the conversation state '{self.state.value}'. "
            f"{STATE_DESCRIPTIONS.get(self.state, '')} "
            f"You may transition states using the available tools. Keep replies short, "
            f"conversational, and natural for spoken dialogue. Do not use markdown."
        )
        return base

    # ── Public interface ─────────────────────────────────────────────────
    async def process_text(self, user_text: str) -> dict:
        """One step of the conversation given transcribed text input."""
        self.messages.append({"role": "user", "content": user_text})

        result = await llm.chat(
            system_prompt=self._build_system_prompt(),
            messages=self.messages,
            tools=TOOL_DEFINITIONS,
            call_id=self.call_id,
        )

        reply = result.get("content") or ""
        self.messages.append({"role": "assistant", "content": reply})
        self._apply_tools(result.get("tool_calls") or [])

        return self._build_response(reply)

    async def process_audio(self, pcm_bytes: bytes, sample_rate: int = 16000) -> dict:
        """Transcribe speech audio, run the LLM step, and return reply + WAV."""
        transcript = stt.transcribe_audio_bytes(pcm_bytes, sample_rate=sample_rate)
        user_text = transcript.get("text", "").strip()

        if not user_text:
            return self._build_response(
                "I didn't catch that. Could you please repeat?"
            )

        step = await self.process_text(user_text)
        step["transcript"] = transcript
        return step

    async def synthesize_reply(self, text: str, sample_rate: int = 16000) -> dict:
        """Synthesise spoken audio for a reply (returns raw 16-bit PCM bytes)."""
        pcm = b""
        try:
            pcm, _ = tts.synthesize_to_pcm(text, sample_rate=sample_rate)
        except Exception as exc:
            logger.warning("TTS failed, replying text-only: %s", exc)
            pcm = b""
        return {"text": text, "wav": pcm, "audio": bool(pcm)}

    async def full_voice_step(self, pcm_bytes: bytes, sample_rate: int = 16000) -> dict:
        """Convenience: transcribe -> think -> speak in one call."""
        step = await self.process_audio(pcm_bytes, sample_rate=sample_rate)
        if step.get("audio"):
            return step
        audio = await self.synthesize_reply(step["text"])
        step.update(audio)
        return step

    # ── Internals ────────────────────────────────────────────────────────
    def _apply_tools(self, tool_calls: list[dict]) -> None:
        for tc in tool_calls:
            fn = tc.get("function")
            args = tc.get("arguments") or {}
            if fn == "transition_state":
                new_state = (args.get("new_state") or "").lower()
                try:
                    new_state_enum = CallState(new_state)
                except ValueError:
                    continue
                if new_state_enum in TRANSITIONS.get(self.state, []):
                    self.state = new_state_enum
                    self.tool_results["transition_state"] = args
                else:
                    logger.info("Rejected invalid transition %s -> %s", self.state.value, new_state)
            elif fn == "update_lead_score":
                if isinstance(args.get("score"), (int, float)):
                    self.lead_score = max(0, min(100, int(args["score"])))
                if args.get("interest_level"):
                    self.interest_level = args["interest_level"]
                if args.get("sentiment"):
                    self.sentiment = args["sentiment"]
            elif fn == "book_demo":
                self.tool_results["book_demo"] = args
                self.state = CallState.BOOK_DEMO
            elif fn == "transfer_to_human":
                self.tool_results["transfer_to_human"] = args
                self.state = CallState.TRANSFER_TO_HUMAN
            elif fn == "end_call":
                self.tool_results["end_call"] = args
                self.state = CallState.CALL_ENDED

    def _build_response(self, reply: str) -> dict:
        return {
            "text": reply,
            "state": self.state.value,
            "lead_score": self.lead_score,
            "sentiment": self.sentiment,
            "interest_level": self.interest_level,
            "tool_results": self.tool_results,
            "audio": False,
            "wav": b"",
            "provider": getattr(llm, "_last_provider", None),
        }

    @property
    def duration(self) -> float:
        return round(time.time() - self.start_time, 2)
