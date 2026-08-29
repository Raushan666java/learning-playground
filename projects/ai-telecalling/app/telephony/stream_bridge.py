"""Stream bridge — real-time audio WebSocket endpoint.

The carrier (Twilio Media Streams, Plivo Stream, Tata SIP media engine) sends
customer audio frames (mulaw/16kHz) over a WebSocket. We:

  1. Buffer audio until an utterance boundary (VAD via silence detection),
  2. Run the VoiceAgent (STT -> LLM -> TTS),
  3. Stream the reply audio back over the same socket.

This endpoint is intentionally transport-only: all intelligence lives in
:class:`app.services.ai.voice_agent.VoiceAgent`.
"""

from __future__ import annotations

import asyncio
import base64
import json
import logging

from fastapi import APIRouter, WebSocket

from app.services.ai import voice_agent as voice_agent_mod
from app.services.ai.voice_agent import VoiceAgent

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/telephony", tags=["telephony"])

# Registry of active agents keyed by call_sid so other parts of the app
# (e.g. SIP voice handler) can hand off an existing session or inspect state.
ACTIVE_AGENTS: dict[str, VoiceAgent] = {}


class _InboundFlow:
    """Accumulates inbound audio and detects end-of-utterance by silence."""

    def __init__(self, sample_rate: int = 16000, silence_ms: int = 700,
                 min_utterance_ms: int = 300):
        self.sample_rate = sample_rate
        self.silence_frames = int(silence_ms * sample_rate / 1000)
        self.min_frames = int(min_utterance_ms * sample_rate / 1000)
        self.buf: list[bytes] = []
        self.total_frames = 0
        self.silent_frames = 0

    def add(self, pcm: bytes) -> bool:
        """Add audio; returns True when an utterance boundary is reached."""
        self.buf.append(pcm)
        frames = len(pcm) // 2
        self.total_frames += frames
        level = _rms(pcm)
        if level < 300:  # silence threshold for 16-bit PCM
            self.silent_frames += frames
        else:
            self.silent_frames = 0
        if self.total_frames >= self.min_frames and self.silent_frames >= self.silence_frames:
            return True
        return False

    def flush(self) -> bytes:
        data = b"".join(self.buf)
        self.buf = []
        self.total_frames = 0
        self.silent_frames = 0
        return data


def _rms(pcm: bytes) -> float:
    if not pcm:
        return 0.0
    n = len(pcm) // 2
    import struct
    samples = struct.unpack(f"<{n}h", pcm)
    if not samples:
        return 0.0
    return (sum(s * s for s in samples) / len(samples)) ** 0.5


def _decode_media(event: dict, codec: str) -> bytes:
    payload = event.get("media", {}).get("payload", "")
    raw = base64.b64decode(payload)
    if codec == "audio/mulaw":
        # mu-law 8-bit -> 16-bit PCM
        import array
        out = array.array("h")
        for b in raw:
            out.append(_ulaw2lin(b))
        return out.tobytes()
    return raw  # assume already 16-bit PCM


def _ulaw2lin(ulaw_byte: int) -> int:
    # Standard mu-law to linear (G.711) decode.
    u = ~ulaw_byte & 0xFF
    t = (((u & 0x0F) << 3) + 0x84) << ((u & 0x70) >> 4)
    return -t if (u & 0x80) else t


@router.websocket("/stream")
async def stream_endpoint(ws: WebSocket):
    await ws.accept()
    call_sid = "unknown"
    agent: VoiceAgent | None = None
    flow = _InboundFlow()
    codec = "audio/mulaw"

    try:
        while True:
            message = await ws.receive_text()
            try:
                event = json.loads(message)
            except json.JSONDecodeError:
                continue

            etype = event.get("event")

            if etype == "connected":
                logger.info("Media stream connected")

            elif etype == "start":
                call_sid = (
                    event.get("start", {})
                    .get("customParameters", {})
                    .get("callSid", "unknown")
                )
                codec = event.get("start", {}).get("mediaFormat", {}).get("codec", "audio/mulaw")
                # Load the agent for this call (fresh conversation each call).
                agent_config = {"name": "AI Assistant", "product_description": "our course"}
                agent = VoiceAgent(agent_config=agent_config)
                agent.call_id = call_sid
                ACTIVE_AGENTS[call_sid] = agent
                audio = await agent.synthesize_reply(
                    f"Hello! This is {agent_config['name']}. Thanks for taking my call."
                )
                await _send_audio(ws, audio["wav"], codec)

            elif etype == "media" and agent is not None:
                pcm = _decode_media(event, codec)
                if flow.add(pcm):
                    utterance = flow.flush()
                    if utterance:
                        asyncio.create_task(_handle_utterance(ws, agent, utterance, codec))

            elif etype == "stop":
                break

    except Exception as exc:
        logger.info("Stream ended for %s: %s", call_sid, exc)
    finally:
        ACTIVE_AGENTS.pop(call_sid, None)
        try:
            await ws.close()
        except Exception:
            pass


async def _handle_utterance(ws: WebSocket, agent: VoiceAgent, pcm: bytes, codec: str) -> None:
    try:
        step = await agent.process_audio(pcm, sample_rate=16000)
        reply_text = step["text"]
        if step.get("audio") and step.get("wav"):
            reply_pcm = step["wav"]
        else:
            reply_pcm = (await agent.synthesize_reply(reply_text, sample_rate=16000))["wav"]
        if reply_pcm:
            await _send_audio(ws, reply_pcm, codec)
    except Exception as exc:
        logger.exception("Error processing utterance: %s", exc)


async def _send_audio(ws: WebSocket, pcm: bytes, codec: str) -> None:
    if not pcm:
        return
    if codec == "audio/mulaw":
        import array
        mulaw = bytes(_lin2ulaw(s) for s in array.array("h", pcm))
        payload = base64.b64encode(mulaw).decode()
    else:
        payload = base64.b64encode(pcm).decode()

    await ws.send_text(json.dumps({
        "event": "media",
        "media": {"payload": payload},
    }))


def _lin2ulaw(sample: int) -> int:
    # Standard linear to mu-law (G.711) encode.
    sample = max(-32768, min(32767, sample))
    sign = 0xFF if sample < 0 else 0x7F
    if sample < 0:
        sample = -sample
    if sample > 32635:
        sample = 32635
    c = [0xFF, 0xDF, 0xBF, 0x7F, 0xEF, 0xAF, 0x6F, 0x2F]
    for i in range(8):
        bias = 0x84 << i
        if sample <= bias + (0x20 << i):
            return c[i] + ((sample - bias) >> (i + 3))
        sample -= bias
    return 0x7F
