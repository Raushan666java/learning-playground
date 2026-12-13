"""Bland.ai telephony provider."""

import httpx
import logging
from pathlib import Path
from app.config import settings
from app.services.telephony.base import TelephonyProvider

logger = logging.getLogger(__name__)


class BlandProvider(TelephonyProvider):
    def __init__(self):
        self.api_key = settings.BLAND_API_KEY
        self.base_url = settings.BLAND_BASE_URL

    def _headers(self):
        return {"authorization": self.api_key, "Content-Type": "application/json"}

    async def make_call(self, phone_number: str, task: str, voice: str = "maya",
                        record: bool = True, max_duration: int = 300,
                        language: str = "en", metadata: dict = None,
                        transfer_to: str = None) -> dict:
        payload = {
            "phone_number": phone_number,
            "task": task,
            "voice": voice,
            "record": record,
            "max_duration": max_duration,
            "reduce_latency": True,
            "answered_by_enabled": True,
        }
        if language and language != "en":
            payload["language"] = language
        if metadata:
            payload["metadata"] = metadata
        if transfer_to:
            payload["transfer_list"] = {"default": transfer_to}

        async with httpx.AsyncClient(timeout=30.0) as client:
            resp = await client.post(f"{self.base_url}/calls", headers=self._headers(), json=payload)
            resp.raise_for_status()
            result = resp.json()
            logger.info(f"Bland: call {result.get('call_id')} → {phone_number}")
            return result

    async def get_call_status(self, call_id: str) -> dict:
        async with httpx.AsyncClient(timeout=15.0) as client:
            resp = await client.get(f"{self.base_url}/calls/{call_id}", headers=self._headers())
            resp.raise_for_status()
            return resp.json()

    async def download_recording(self, recording_url: str, call_id: str) -> str | None:
        if not recording_url:
            return None
        recordings_dir = Path(settings.RECORDINGS_DIR)
        recordings_dir.mkdir(parents=True, exist_ok=True)
        save_path = recordings_dir / f"{call_id}.mp3"
        if save_path.exists():
            return str(save_path)
        try:
            async with httpx.AsyncClient(timeout=60.0) as client:
                resp = await client.get(recording_url)
                resp.raise_for_status()
                save_path.write_bytes(resp.content)
                logger.info(f"Recording saved: {save_path}")
                return str(save_path)
        except Exception as e:
            logger.error(f"Recording download failed: {e}")
            return None

    async def verify_connection(self) -> bool:
        try:
            async with httpx.AsyncClient(timeout=10.0) as client:
                resp = await client.get(f"{self.base_url}/me", headers=self._headers())
                return resp.status_code == 200
        except Exception:
            return False


bland_provider = BlandProvider()
