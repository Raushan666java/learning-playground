import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.meetings import router as meetings_router

app = FastAPI(
    title="AI Meeting Assistant API",
    description="Upload meeting audio, get transcripts, summaries, action items, and email drafts powered by Whisper + LLM.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=os.getenv("CORS_ORIGINS", "*").split(","),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(meetings_router, prefix="/api/v1")


@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "meeting-assistant"}
