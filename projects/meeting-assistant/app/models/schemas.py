from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from enum import Enum


class AudioFormat(str, Enum):
    mp3 = "mp3"
    wav = "wav"
    m4a = "m4a"
    ogg = "ogg"
    webm = "webm"


class MeetingStatus(str, Enum):
    uploaded = "uploaded"
    transcribing = "transcribing"
    transcribed = "transcribed"
    summarizing = "summarizing"
    completed = "completed"
    failed = "failed"


class UploadResponse(BaseModel):
    meeting_id: str
    filename: str
    duration_seconds: Optional[float] = None
    audio_format: AudioFormat
    file_size_bytes: int
    status: MeetingStatus = MeetingStatus.uploaded
    message: str = "File uploaded successfully"


class TranscriptionResponse(BaseModel):
    meeting_id: str
    transcript: str
    language: str = "en"
    segments: Optional[List[dict]] = None
    duration_seconds: float
    word_count: int
    processing_time_ms: float


class ActionItem(BaseModel):
    task: str
    assignee: Optional[str] = None
    priority: str = "medium"
    deadline: Optional[str] = None


class SummaryResponse(BaseModel):
    meeting_id: str
    title: str
    date: str
    duration_minutes: float
    summary: str
    key_points: List[str]
    action_items: List[ActionItem]
    decisions: Optional[List[str]] = None
    attendees: Optional[List[str]] = None


class EmailDraftRequest(BaseModel):
    meeting_id: str
    recipients: List[str] = Field(default=["team@example.com"])
    tone: str = Field(default="professional", regex="^(professional|casual|formal)$")
    include_minutes: bool = True


class EmailDraftResponse(BaseModel):
    meeting_id: str
    subject: str
    body: str
    recipients: List[str]
    tone: str


class MeetingInfo(BaseModel):
    meeting_id: str
    filename: str
    status: MeetingStatus
    created_at: datetime
    duration_seconds: Optional[float] = None
    has_transcript: bool = False
    has_summary: bool = False


class ErrorResponse(BaseModel):
    error: str
    detail: Optional[str] = None
