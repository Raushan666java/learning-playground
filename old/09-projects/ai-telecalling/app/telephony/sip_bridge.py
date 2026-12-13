"""SIP bridge — webhooks that a telephony provider (Tata SIP, Twilio, Plivo)
invokes over HTTP to control a live call and relay audio.

This exposes a Twilio-style TwiML response so the same code works regardless
of which carrier backend you pick. The outer app can mount these endpoints
into its FastAPI router, then point the provider's "voice URL" at them.

Responses returned here are XML TwiML; the actual audio pipeline runs over a
separate WebSocket (see ``stream_bridge``).
"""

from __future__ import annotations

import logging

from fastapi import APIRouter, Request
from fastapi.responses import Response

from app.config import settings

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/telephony", tags=["telephony"])

_TWIML_NS = 'xmlns="http://www.w3.org/2001/xmlns" xmlns:xsd="http://www.w3.org/2001/XMLSchema" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"'

_TWIML_TEMPLATE = """<?xml version="1.0" encoding="UTF-8"?>
<Response>
  <Say voice="Polly.Aditi" language="{lang}">{greeting}</Say>
  <Stream url="{ws_url}">
    <Parameter name="callSid" value="{call_sid}"/>
    <Parameter name="language" value="{lang}"/>
  </Stream>
</Response>"""


def _twiML(content: str) -> Response:
    return Response(
        content=f'<?xml version="1.0" encoding="UTF-8"?>\n<Response>{content}</Response>',
        media_type="application/xml",
    )


@router.post("/voice")
async def voice_handler(request: Request):
    """Entry webhook: called when a call connects.

    Returns TwiML that speaks the agent's opening line, then opens a
    bidirectional audio stream to our WebSocket endpoint.
    """
    form = await request.form()
    call_sid = form.get("CallSid") or form.get("call_sid") or "unknown"
    language = settings.WHISPER_LANGUAGE or "en"
    greeting = f"Hello, this is {settings.COMPANY_NAME}. Do you have a moment to talk?"
    ws_url = f"wss://{request.headers.get('host', 'localhost')}/telephony/stream"
    return Response(
        content=_TWIML_TEMPLATE.format(
            lang=language, greeting=greeting, ws_url=ws_url, call_sid=call_sid
        ),
        media_type="application/xml",
    )


@router.get("/status")
async def status_callback(request: Request):
    """Webhook for call completion/status (recording URL, duration, cost)."""
    form = await request.query_params or await request.form()
    logger.info("Call status callback: %s", dict(form))
    # TODO: persist call outcome when we integrate the DB call lifecycle.
    return _twiML("")


@router.get("/health")
async def telephony_health():
    return {"status": "ok", "provider": "sip", "stream": "/telephony/stream"}
