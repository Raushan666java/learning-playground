"""Voice stack API — inspect self-hosted AI readiness and test the voice loop.

These endpoints let the frontend Settings page and the operator verify that
the speech stack (faster-whisper + Piper + Ollama) is installed and reachable,
plus run a text-based round-trip through the VoiceAgent for smoke testing.
"""

import logging

from fastapi import APIRouter

from app.config import settings
from app.services.ai import stt, tts, llm

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/voice", tags=["voice"])


@router.get("/status")
async def voice_status():
    """Report which components of the self-hosted voice stack are ready."""
    return {
        "llm_provider": settings.LLM_PROVIDER,
        "ollama": {
            "configured": bool(settings.OLLAMA_BASE_URL),
            "reachable": llm.is_ollama_available(),
            "model": settings.OLLAMA_MODEL,
            "models": llm.list_ollama_models(),
            "cost": "₹0 (self-hosted)",
        },
        "stt": {
            "engine": settings.STT_ENGINE,
            "model": settings.WHISPER_MODEL,
            "device": settings.WHISPER_DEVICE,
            "installed": stt.is_available(),
            "cost": "₹0 (self-hosted)",
        },
        "tts": {
            "engine": settings.TTS_ENGINE,
            "voice_model": settings.PIPER_VOICE_MODEL,
            "installed": tts.is_available(),
            "cost": "₹0 (self-hosted)",
        },
    }
