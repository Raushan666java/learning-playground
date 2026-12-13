"""Telephony bridge package — connects the voice agent to real phone calls.

Layers:
  - ``sip_bridge``: Twilio/Tata-SIP-compatible TwiML webhook responder.
  - ``stream_bridge``: WebSocket audio relay (LiveKit / Plivo Stream / Tata SIP
    media streams) feeding the VoiceAgent's STT->LLM->TTS loop.
"""
