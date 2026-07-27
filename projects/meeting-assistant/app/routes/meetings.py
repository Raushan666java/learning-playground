import os
import uuid
import time
import json
from pathlib import Path
from datetime import datetime
from typing import List, Optional

from fastapi import APIRouter, UploadFile, File, Form, HTTPException, Query

from app.models.schemas import (
    UploadResponse,
    TranscriptionResponse,
    SummaryResponse,
    EmailDraftRequest,
    EmailDraftResponse,
    ActionItem,
    MeetingInfo,
    MeetingStatus,
    AudioFormat,
)
from app.services.stt import SpeechToTextService
from app.services.summarizer import MeetingSummarizer
from app.services.emailer import EmailService

router = APIRouter(prefix="/meetings", tags=["meetings"])

stt_service = SpeechToTextService()
summarizer = MeetingSummarizer()
email_service = EmailService()

MAX_FILE_SIZE = 100 * 1024 * 1024
ALLOWED_EXTENSIONS = {".mp3", ".wav", ".m4a", ".ogg", ".webm"}

_meetings_store: dict = {}


def _validate_audio(filename: str, file_bytes: bytes):
    ext = Path(filename).suffix.lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported audio format '{ext}'. Allowed: {', '.join(ALLOWED_EXTENSIONS)}",
        )
    if len(file_bytes) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=400,
            detail=f"File too large. Maximum size is {MAX_FILE_SIZE // (1024*1024)}MB",
        )


def _get_audio_format(filename: str) -> AudioFormat:
    ext = Path(filename).suffix.lower().lstrip(".")
    try:
        return AudioFormat(ext)
    except ValueError:
        return AudioFormat.mp3


@router.post("/upload", response_model=UploadResponse)
async def upload_audio(file: UploadFile = File(...)):
    file_bytes = await file.read()
    _validate_audio(file.filename, file_bytes)

    meeting_id = str(uuid.uuid4())

    duration = stt_service.get_audio_duration(file_bytes)

    _meetings_store[meeting_id] = {
        "id": meeting_id,
        "filename": file.filename,
        "file_bytes": file_bytes,
        "duration_seconds": duration,
        "audio_format": _get_audio_format(file.filename),
        "file_size_bytes": len(file_bytes),
        "status": MeetingStatus.uploaded,
        "created_at": datetime.utcnow(),
        "transcript": None,
        "summary": None,
    }

    return UploadResponse(
        meeting_id=meeting_id,
        filename=file.filename,
        duration_seconds=duration if duration > 0 else None,
        audio_format=_get_audio_format(file.filename),
        file_size_bytes=len(file_bytes),
        status=MeetingStatus.uploaded,
        message="Audio file uploaded. Use /transcribe to start transcription.",
    )


@router.post("/transcribe/{meeting_id}", response_model=TranscriptionResponse)
async def transcribe_meeting(meeting_id: str):
    meeting = _meetings_store.get(meeting_id)
    if not meeting:
        raise HTTPException(status_code=404, detail="Meeting not found")

    meeting["status"] = MeetingStatus.transcribing

    try:
        start = time.time()
        text, duration, segments = stt_service.transcribe(
            meeting["file_bytes"], meeting["filename"]
        )
        elapsed = (time.time() - start) * 1000

        meeting["transcript"] = text
        meeting["duration_seconds"] = duration
        meeting["status"] = MeetingStatus.transcribed

        return TranscriptionResponse(
            meeting_id=meeting_id,
            transcript=text,
            language="en",
            segments=segments,
            duration_seconds=duration,
            word_count=len(text.split()),
            processing_time_ms=round(elapsed, 2),
        )
    except Exception as e:
        meeting["status"] = MeetingStatus.failed
        raise HTTPException(status_code=500, detail=f"Transcription failed: {str(e)}")


@router.post("/summarize/{meeting_id}", response_model=SummaryResponse)
async def summarize_meeting(
    meeting_id: str,
    attendees: Optional[str] = Form(None),
):
    meeting = _meetings_store.get(meeting_id)
    if not meeting:
        raise HTTPException(status_code=404, detail="Meeting not found")

    if not meeting.get("transcript"):
        raise HTTPException(
            status_code=400,
            detail="Meeting has not been transcribed yet. Call /transcribe first.",
        )

    meeting["status"] = MeetingStatus.summarizing

    attendee_list = [a.strip() for a in attendees.split(",") if a.strip()] if attendees else None

    try:
        duration_min = (meeting.get("duration_seconds") or 0) / 60
        title = summarizer.generate_title(meeting["transcript"])

        summary = summarizer.summarize(
            transcript=meeting["transcript"],
            title=title,
            duration_minutes=duration_min,
            attendees=attendee_list,
        )

        summary.meeting_id = meeting_id
        meeting["summary"] = summary
        meeting["status"] = MeetingStatus.completed

        return summary
    except Exception as e:
        meeting["status"] = MeetingStatus.failed
        raise HTTPException(status_code=500, detail=f"Summarization failed: {str(e)}")


@router.post("/email-draft", response_model=EmailDraftResponse)
async def generate_email_draft(request: EmailDraftRequest):
    meeting = _meetings_store.get(request.meeting_id)
    if not meeting:
        raise HTTPException(status_code=404, detail="Meeting not found")

    summary = meeting.get("summary")
    if not summary:
        raise HTTPException(
            status_code=400,
            detail="Meeting has not been summarized yet. Call /summarize first.",
        )

    try:
        draft = email_service.generate_draft(
            summary=summary,
            recipients=request.recipients,
            tone=request.tone,
            include_minutes=request.include_minutes,
        )
        draft.meeting_id = request.meeting_id
        return draft
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Email draft generation failed: {str(e)}")


@router.get("/", response_model=List[MeetingInfo])
async def list_meetings():
    return [
        MeetingInfo(
            meeting_id=m["id"],
            filename=m["filename"],
            status=m["status"],
            created_at=m["created_at"],
            duration_seconds=m.get("duration_seconds"),
            has_transcript=m.get("transcript") is not None,
            has_summary=m.get("summary") is not None,
        )
        for m in _meetings_store.values()
    ]


@router.get("/{meeting_id}", response_model=MeetingInfo)
async def get_meeting(meeting_id: str):
    meeting = _meetings_store.get(meeting_id)
    if not meeting:
        raise HTTPException(status_code=404, detail="Meeting not found")

    return MeetingInfo(
        meeting_id=meeting["id"],
        filename=meeting["filename"],
        status=meeting["status"],
        created_at=meeting["created_at"],
        duration_seconds=meeting.get("duration_seconds"),
        has_transcript=meeting.get("transcript") is not None,
        has_summary=meeting.get("summary") is not None,
    )


@router.get("/{meeting_id}/transcript")
async def get_transcript(meeting_id: str):
    meeting = _meetings_store.get(meeting_id)
    if not meeting:
        raise HTTPException(status_code=404, detail="Meeting not found")
    if not meeting.get("transcript"):
        raise HTTPException(status_code=404, detail="Transcript not available")
    return {"meeting_id": meeting_id, "transcript": meeting["transcript"]}


@router.get("/{meeting_id}/summary", response_model=SummaryResponse)
async def get_summary(meeting_id: str):
    meeting = _meetings_store.get(meeting_id)
    if not meeting:
        raise HTTPException(status_code=404, detail="Meeting not found")
    if not meeting.get("summary"):
        raise HTTPException(status_code=404, detail="Summary not available")
    return meeting["summary"]


@router.delete("/{meeting_id}")
async def delete_meeting(meeting_id: str):
    if meeting_id not in _meetings_store:
        raise HTTPException(status_code=404, detail="Meeting not found")
    del _meetings_store[meeting_id]
    return {"message": f"Meeting {meeting_id} deleted"}
