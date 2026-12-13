"""Text-to-Speech service — Piper (self-hosted, free, runs on CPU).

Piper synthesises natural speech from an ONNX voice model. Models are
downloaded per voice (e.g. ``en_US-lessac-medium``) into ``PIPER_VOICE_DIR``.

Heavy deps (piper-tts, onnxruntime) are imported lazily so the app boots fast.
"""

from __future__ import annotations

import io
import logging
import wave
from pathlib import Path

from app.config import settings

logger = logging.getLogger(__name__)

_SYNTH = None


def _resolve_voice_paths() -> tuple[Path, Path]:
    voice_dir = Path(settings.PIPER_VOICE_DIR)
    voice_dir.mkdir(parents=True, exist_ok=True)
    model_path = voice_dir / f"{settings.PIPER_VOICE_MODEL}.onnx"
    config_path = Path(settings.PIPER_VOICE_CONFIG) if settings.PIPER_VOICE_CONFIG \
        else voice_dir / f"{settings.PIPER_VOICE_MODEL}.onnx.json"
    return model_path, config_path


def _get_synth():
    global _SYNTH
    if _SYNTH is None:
        try:
            from piper import PiperVoice
        except ImportError as exc:
            raise RuntimeError(
                "piper-tts not installed. Run: pip install piper-tts"
            ) from exc
        model_path, config_path = _resolve_voice_paths()
        if not model_path.exists():
            raise RuntimeError(
                f"Piper voice model not found: {model_path}. "
                f"Download it from https://huggingface.co/rhasspy/piper-voices "
                f"and place it in {settings.PIPER_VOICE_DIR} as "
                f"{settings.PIPER_VOICE_MODEL}.onnx (+ .onnx.json)"
            )
        logger.info("Loading Piper voice '%s'...", settings.PIPER_VOICE_MODEL)
        _SYNTH = PiperVoice.load(
            str(model_path),
            config_path=str(config_path) if config_path.exists() else None,
        )
    return _SYNTH


def is_available() -> bool:
    try:
        import piper  # noqa: F401
        return True
    except ImportError:
        return False


def synthesize_to_wav(text: str, sample_rate: int = 22050) -> bytes:
    """Synthesise text to raw PCM16 WAV bytes (no headers)."""
    synth = _get_synth()
    buf = io.BytesIO()
    with wave.open(buf, "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(sample_rate)
        sample_rate = synth.synthesize_wav(text, wav)
    return buf.getvalue()


def synthesize_to_pcm(text: str, sample_rate: int = 22050) -> tuple[bytes, int]:
    """Return (raw PCM16 bytes, actual_sample_rate) for a spoken utterance.

    ``PiperVoice.synthesize`` yields :class:`AudioChunk` objects at the voice's
    native sample rate; we concatenate them and resample (if needed) so callers
    always get a single raw mono 16-bit PCM buffer at ``sample_rate``.
    """
    synth = _get_synth()
    pcm = bytearray()
    native_rate = 22050
    for sentence in _split_sentences(text):
        for chunk in synth.synthesize(sentence):
            native_rate = chunk.sample_rate
            pcm.extend(chunk.audio_int16_bytes)
    pcm = bytes(pcm)

    if native_rate != sample_rate and pcm:
        import audioop
        pcm = audioop.ratecv(pcm, 2, 1, native_rate, sample_rate, None)[0]
    return pcm, sample_rate


def save_wav(text: str, out_path: str, sample_rate: int = 22050) -> Path:
    """Synthesise and write a standard WAV file to disk (returns path)."""
    synth = _get_synth()
    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(out), "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(sample_rate)
        synth.synthesize_wav(text, wav)
    return out


def _split_sentences(text: str) -> list[str]:
    import re
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    return [p for p in parts if p]
