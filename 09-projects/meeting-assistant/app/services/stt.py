import os
import tempfile
import time
from pathlib import Path
from typing import List, Dict, Optional, Tuple


class SpeechToTextService:
    def __init__(self):
        self.api_key = os.getenv("OPENAI_API_KEY", "")
        self.model = os.getenv("WHISPER_MODEL", "whisper-1")
        self._use_local = os.getenv("USE_LOCAL_WHISPER", "false").lower() == "true"

    def transcribe(self, file_bytes: bytes, filename: str) -> Tuple[str, float, Optional[List[Dict]]]:
        if self._use_local:
            return self._transcribe_local(file_bytes, filename)
        return self._transcribe_api(file_bytes, filename)

    def _transcribe_api(self, file_bytes: bytes, filename: str) -> Tuple[str, float, Optional[List[Dict]]]:
        try:
            from openai import OpenAI
        except ImportError:
            raise ImportError("openai is required. Install with: pip install openai")

        client = OpenAI(api_key=self.api_key)

        with tempfile.NamedTemporaryFile(delete=False, suffix=Path(filename).suffix) as tmp:
            tmp.write(file_bytes)
            tmp_path = tmp.name

        try:
            with open(tmp_path, "rb") as audio_file:
                start = time.time()
                transcript = client.audio.transcriptions.create(
                    model=self.model,
                    file=audio_file,
                    response_format="verbose_json",
                    language="en",
                )
                elapsed = (time.time() - start) * 1000

            text = transcript.text
            duration = getattr(transcript, "duration", 0) or 0

            segments = []
            if hasattr(transcript, "segments") and transcript.segments:
                for seg in transcript.segments:
                    segments.append({
                        "start": seg.get("start", 0),
                        "end": seg.get("end", 0),
                        "text": seg.get("text", ""),
                        "confidence": seg.get("confidence", 1.0),
                    })

            return text, float(duration), segments if segments else None
        finally:
            os.unlink(tmp_path)

    def _transcribe_local(self, file_bytes: bytes, filename: str) -> Tuple[str, float, Optional[List[Dict]]]:
        try:
            from faster_whisper import WhisperModel
        except ImportError:
            raise ImportError(
                "faster-whisper is required for local transcription. "
                "Install with: pip install faster-whisper"
            )

        model_size = os.getenv("LOCAL_WHISPER_MODEL", "base")
        device = os.getenv("WHISPER_DEVICE", "cpu")
        compute_type = "int8" if device == "cpu" else "float16"

        model = WhisperModel(model_size, device=device, compute_type=compute_type)

        with tempfile.NamedTemporaryFile(delete=False, suffix=Path(filename).suffix) as tmp:
            tmp.write(file_bytes)
            tmp_path = tmp.name

        try:
            start = time.time()
            segments, info = model.transcribe(tmp_path, language="en")
            elapsed = (time.time() - start) * 1000

            text_parts = []
            segment_list = []
            for seg in segments:
                text_parts.append(seg.text)
                segment_list.append({
                    "start": seg.start,
                    "end": seg.end,
                    "text": seg.text,
                    "confidence": getattr(seg, "confidence", 1.0),
                })

            text = " ".join(text_parts)
            duration = info.duration if info else 0

            return text, float(duration), segment_list if segment_list else None
        finally:
            os.unlink(tmp_path)

    def get_audio_duration(self, file_bytes: bytes) -> float:
        try:
            import io
            import wave
            try:
                with io.BytesIO(file_bytes) as buf:
                    with wave.open(buf, "r") as w:
                        frames = w.getnframes()
                        rate = w.getframerate()
                        return frames / float(rate)
            except Exception:
                pass
            try:
                from pydub import AudioSegment
                with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
                    tmp.write(file_bytes)
                    tmp_path = tmp.name
                try:
                    audio = AudioSegment.from_file(tmp_path)
                    return len(audio) / 1000.0
                finally:
                    os.unlink(tmp_path)
            except ImportError:
                pass
        except Exception:
            pass
        return 0.0
