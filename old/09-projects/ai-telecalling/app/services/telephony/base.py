"""Telephony abstraction — provider-agnostic calling interface."""

from abc import ABC, abstractmethod


class TelephonyProvider(ABC):
    @abstractmethod
    async def make_call(self, phone_number: str, task: str, voice: str = "maya",
                        record: bool = True, max_duration: int = 300,
                        language: str = "en", metadata: dict = None,
                        transfer_to: str = None) -> dict:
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
