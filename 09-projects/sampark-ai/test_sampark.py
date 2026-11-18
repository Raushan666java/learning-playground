"""Tests for Sampark AI. No network, no API key - the scripted path is the contract."""

from __future__ import annotations

import json

import pytest

from app.engine import ScriptedReplier
from app.knowledge import BusinessProfile, load_business
from app.leads import LeadStore

from pathlib import Path

BUSINESSES = Path(__file__).parent / "businesses"


def profile() -> BusinessProfile:
    return load_business(BUSINESSES / "demo-coaching.json")


def replier() -> ScriptedReplier:
    return ScriptedReplier()


# ------------------------------------------------------------------ knowledge

def test_business_profile_loads_from_json() -> None:
    loaded = profile()
    assert loaded.business_id == "demo-coaching"
    assert "Class 10 foundation" in loaded.services
    assert loaded.grounding_text().startswith("Business: Gyan Classes")


def test_grounding_contains_every_service_and_faq() -> None:
    grounded = profile().grounding_text()
    for service in profile().services:
        assert service in grounded
    for keyword in profile().faqs:
        assert keyword in grounded


# --------------------------------------------------------------------- engine

def test_greeting_gets_the_client_greeting() -> None:
    reply = replier().reply("hi", profile())
    assert reply.intent == "greeting"
    assert "Gyan Classes" in reply.text


def test_pricing_question_lists_real_services_and_prices() -> None:
    reply = replier().reply("fees kya hai?", profile())
    assert reply.intent == "pricing"
    assert "Rs 2500/month" in reply.text
    assert "Class 10 foundation" in reply.text


def test_hinglish_timing_question_hits_the_faq() -> None:
    reply = replier().reply("batch timing kya hai", profile())
    assert reply.intent == "timing"
    assert "6-8 AM" in reply.text


def test_booking_intent_returns_the_booking_note() -> None:
    # "admission" is a booking keyword but not a FAQ keyword: generic intent path
    reply = replier().reply("admission lena hai", profile())
    assert reply.intent == "booking"
    assert "number" in reply.text.lower() or "walk-in" in reply.text.lower() or "aapiye" in reply.text.lower()


def test_unknown_question_triggers_lead_capture() -> None:
    """The core sales mechanic: an unanswerable question becomes a follow-up."""
    reply = replier().reply("sir hostel facility hai kya?", profile())
    assert reply.intent == "lead_capture"
    assert reply.lead_required is True
    assert "number" in reply.text.lower()


def test_lead_capture_text_prompts_for_phone_without_inventing() -> None:
    reply = replier().reply("hostel hai kya", profile())
    assert "hostel" not in reply.text  # never answers from imagination


def test_every_intent_reply_is_nonempty() -> None:
    for message in ("hi", "fees", "timing", "trial join", "hostel hai?"):
        assert replier().reply(message, profile()).text.strip()


# ---------------------------------------------------------------------- leads

@pytest.fixture()
def store(tmp_path: Path) -> LeadStore:
    return LeadStore(tmp_path / "test.db")


def test_lead_is_stored_and_listed(store: LeadStore) -> None:
    lead_id = store.add("demo-coaching", "9199xxxxxxx", "hostel facility hai kya?")
    leads = store.list_for("demo-coaching")
    assert store.count("demo-coaching") == 1
    assert leads[0].id == lead_id
    assert leads[0].status == "new"
    assert "hostel" in leads[0].message


def test_leads_are_isolated_per_business(store: LeadStore) -> None:
    """Tenant isolation: one client can never see another client's leads."""
    store.add("demo-coaching", "9199xxxxxxx", "question A")
    store.add("demo-gym", "9188xxxxxxx", "question B")
    assert store.count("demo-coaching") == 1
    assert store.count("demo-gym") == 1
    assert store.list_for("demo-coaching")[0].message == "question A"


def test_both_demo_profiles_are_valid_json() -> None:
    for path in BUSINESSES.glob("*.json"):
        data = json.loads(path.read_text(encoding="utf-8"))
        assert {"business_id", "name", "greeting", "services", "faqs", "booking_note"} <= set(data)
