"""Speech-to-Text service — faster-whisper (self-hosted, free).

Heavy dependencies (ctranslate2, faster-whisper) are imported lazily so the
FastAPI app boots even when the models / packages aren't installed yet.
"""

from __future__ import annotations

import io
import logging

from app.config import settings

logger = logging.getLogger(__name__)

_MODEL = None


def _resolve_device() -> str:
    if settings.WHISPER_DEVICE != "auto":
        return settings.WHISPER_DEVICE
    try:
        import torch
        return "cuda" if torch.cuda.is_available() else "cpu"
    except Exception:
        return "cpu"


def _resolve_compute() -> str:
    if settings.WHISPER_COMPUTE_TYPE != "auto":
        return settings.WHISPER_COMPUTE_TYPE
    if _resolve_device() == "cuda":
        return "float16"
    return "int8"


def _get_model():
    global _MODEL
    if _MODEL is None:
        try:
            from faster_whisper import WhisperModel
        except ImportError as exc:
            raise RuntimeError(
                "faster-whisper not installed. Run: pip install faster-whisper"
            ) from exc
        logger.info("Loading faster-whisper model '%s' on %s (%s)...",
                    settings.WHISPER_MODEL, _resolve_device(), _resolve_compute())
        _MODEL = WhisperModel(
            settings.WHISPER_MODEL,
            device=_resolve_device(),
            compute_type=_resolve_compute(),
        )
    return _MODEL


def is_available() -> bool:
    try:
        import faster_whisper  # noqa: F401
        return True
    except ImportError:
        return False


def transcribe_audio_bytes(audio_bytes: bytes, sample_rate: int = 16000) -> dict:
    """Transcribe raw PCM16 audio bytes (16 kHz mono).

    Returns ``{text, language, language_probability, segments, duration}``.
    """
    model = _get_model()
    audio_io = io.BytesIO(audio_bytes)
    language = settings.WHISPER_LANGUAGE or None

    segments_iter, info = model.transcribe(
        audio_io,
        sample_rate=sample_rate,
        language=language,
        beam_size=5,
    )

    segments = []
    text_parts = []
    for seg in segments_iter:
        segments.append({
            "start": round(seg.start, 2),
            "end": round(seg.end, 2),
            "text": seg.text.strip(),
            "no_speech_prob": round(seg.no_speech_prob, 3),
        })
        text_parts.append(seg.text)

    return {
        "text": " ".join(text_parts).strip(),
        "language": info.language,
        "language_probability": round(info.language_probability, 3),
        "duration": round(info.duration, 2),
        "segments": segments,
    }


def transcribe_file(path: str) -> dict:
    """Transcribe a WAV/MP3 file directly from disk."""
    model = _get_model()
    language = settings.WHISPER_LANGUAGE or None
    segments_iter, info = model.transcribe(path, language=language, beam_size=5)

    segments = []
    text_parts = []
    for seg in segments_iter:
        segments.append({
            "start": round(seg.start, 2),
            "end": round(seg.end, 2),
            "text": seg.text.strip(),
            "no_speech_prob": round(seg.no_speech_prob, 3),
        })
        text_parts.append(seg.text)

    return {
        "text": " ".join(text_parts).strip(),
        "language": info.language,
        "language_probability": round(info.language_probability, 3),
        "duration": round(info.duration, 2),
        "segments": segments,
    }
