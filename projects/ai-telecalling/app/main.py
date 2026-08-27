"""AI Telecalling Platform — FastAPI Entry Point

Run: uvicorn app.main:app --reload --port 8000

This is YOUR company's AI telecalling system.
Not a SaaS — owned and operated by you.
"""

import logging
from contextlib import asynccontextmanager
from pathlib import Path
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.services.database import init_db, close_pool
from app.routes import agents, knowledge, chat, leads, calls, campaigns, dashboard, voice
from app.telephony import sip_bridge, stream_bridge

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-7s | %(name)s | %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger("telecalling")


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Initializing MySQL database...")
    await init_db()
    logger.info("Database ready.")
    logger.info("AI Telecalling Platform is LIVE.")
    yield
    logger.info("Shutting down...")
    await close_pool()


app = FastAPI(
    title="AI Telecalling Platform",
    description="Your company's AI-powered virtual telecalling department",
    version="2.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(agents.router)
app.include_router(knowledge.router)
app.include_router(chat.router)
app.include_router(leads.router)
app.include_router(calls.router)
app.include_router(campaigns.router)
app.include_router(dashboard.router)
app.include_router(voice.router)
app.include_router(sip_bridge.router)
app.include_router(stream_bridge.router)


FRONTEND_DIST = Path(__file__).resolve().parent.parent / "frontend" / "dist"


@app.get("/")
async def root():
    # Serve the React SPA when a production build exists
    if FRONTEND_DIST.exists() and (FRONTEND_DIST / "index.html").exists():
        return FileResponse(FRONTEND_DIST / "index.html")
    return {
        "name": "AI Telecalling Platform",
        "version": "2.0.0",
        "description": "Your company's own AI telecalling department",
        "endpoints": {
            "dashboard_api": "/api/dashboard",
            "api_docs": "/docs",
            "health": "/api/health",
        },
        "frontend": "React SPA (frontend/)",
        "features": [
            "Agent Builder — dynamic company/product/target config",
            "Conversation State Machine — structured call flow",
            "Knowledge Base — FAQ, objection handling, scripts",
            "Telephony Abstraction — Bland.ai, swappable to Tata SIP",
            "Campaign Engine — bulk calling with scheduling",
            "Call Blocking — DND, time windows, frequency caps",
            "Structured Results — lead score, sentiment, pain points",
            "Cost Analytics — telephony + AI tracking",
            "Recordings — download + playback",
            "Multilingual — 10 Indian languages",
        ],
    }


@app.get("/health")
async def health_check():
    return {"status": "ok"}


# ── Serve React SPA (production build) ──────────────────────────
if FRONTEND_DIST.exists():
    app.mount("/assets", StaticFiles(directory=FRONTEND_DIST / "assets"), name="assets")

    @app.get("/{full_path:path}")
    async def serve_spa(full_path: str):
        file_path = FRONTEND_DIST / full_path
        if full_path and file_path.is_file():
            return FileResponse(file_path)
        return FileResponse(FRONTEND_DIST / "index.html")
