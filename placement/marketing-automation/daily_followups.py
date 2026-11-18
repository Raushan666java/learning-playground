"""Daily marketing autopilot for a solo freelancer.

Reads leads.csv, then prints exactly two things:

    1. WHO TO CONTACT TODAY   (new leads never contacted)
    2. WHO TO FOLLOW UP       (contacted 2+ days ago, not closed)
    3. READY-TO-PASTE MESSAGES for each, in Hinglish, stage-aware.

No API keys, no sending, no account bans. It automates the THINKING and the
TYPOING; you still press send. Cold messaging must stay 1:1 and manual --
WhatsApp/Meta ban automation that sends to strangers, and a banned number ends
the channel permanently.

    python daily_followups.py                # today
    python daily_followups.py --date 2026-11-20
    python daily_followups.py --quota 10     # cap how many to message

Stages: new -> contacted -> replied -> demo -> quote -> won / lost
"""

from __future__ import annotations

import argparse
import csv
import sys
from dataclasses import dataclass
from datetime import date, datetime, timedelta
from pathlib import Path

CSV_PATH = Path(__file__).parent / "leads.csv"

NEW_PER_DAY = 10          # fresh first-contact messages per day
FOLLOWUP_AFTER_DAYS = 2   # no reply -> follow up after this many days
SECOND_FOLLOWUP_DAYS = 5
CLOSE_STAGES = {"won", "lost", "skip"}

# ---------------------------------------------------------------- messages

FIRST_CONTACT = {
    "gym": (
        "Namaste {name} ji, main Raushan — website developer. Aapki {name} ki "
        "Google listing dekhi, website nahi hai. Customers membership rates aur "
        "timing dekhne ke liye site dhundhte hain. Main 3 din me simple "
        "professional website bana deta hoon — mobile pe fast, WhatsApp button, "
        "Google pe ready. Rs 8,000 se shuru. 1 min ka demo dikha doon?"
    ),
    "coaching": (
        "Namaste {name} ji, main Raushan — website developer. Admission season "
        "me parents aapke courses, fees aur batch timing Google pe dekhna "
        "chahte hain — aapki website nahi hai. Main 3 din me site bana deta "
        "hoon: courses, fees, timing, enquiry form. Rs 8,000 se. Demo dikha doon?"
    ),
    "_default": (
        "Namaste {name} ji, main Raushan — website developer. Aapke business ki "
        "Google listing dekhi, website nahi hai. Customers details dekhne ke "
        "liye site dhundhte hain. Main 3 din me professional website bana deta "
        "hoon — mobile fast, WhatsApp button, Google ready. Rs 8,000 se shuru. "
        "Demo dikha doon?"
    ),
}

FOLLOWUP_1 = (
    "{name} ji, kal message kiya tha website ke baare me. Ek demo bhej doon? "
    "Aapke business ka naam use karke 2 min me bana dunga — bilkul free, "
    "dekhne me koi kharcha nahi. Pasand aaye to aage baat karenge."
)

FOLLOWUP_2 = (
    "{name} ji, last message. Website ka koi kaam aaj hi chahiye to bata "
    "dijiye — nahi to main list se hata dunga, koi dikkat nahi. "
    "Dhanyavaad, Raushan."
)

REPLIED_NEXT = (
    "{name} ji, demo ready hai: [DEMO LINK]. Isme aapke rates, timing aur "
    "enquiry form hai. Setup Rs 8,000 + hosting yearly. Aaj confirm karein to "
    "3 din me live. Koi sawaal ho to poochhiye."
)

DEMO_NEXT = (
    "{name} ji, demo dekha kaisa laga? Agar theek hai to main aaj hi shuru "
    "karta hoon — 50% advance (Rs 4,000), baaki delivery pe. Content (rates, "
    "timing, photos) WhatsApp kar dijiye, baaki main sambhal lunga."
)


# ---------------------------------------------------------------- model

@dataclass
class Lead:
    name: str
    type: str
    phone: str
    source: str
    first_contact: date | None
    last_contact: date | None
    stage: str
    notes: str

    @property
    def days_since(self) -> int | None:
        if self.last_contact is None:
            return None
        return (TODAY - self.last_contact).days


def parse_date(value: str) -> date | None:
    value = (value or "").strip()
    if not value:
        return None
    return datetime.strptime(value, "%Y-%m-%d").date()


def load(path: Path) -> list[Lead]:
    leads: list[Lead] = []
    with path.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            leads.append(
                Lead(
                    name=row["name"].strip(),
                    type=row.get("type", "").strip(),
                    phone=row.get("phone", "").strip(),
                    source=row.get("source", "").strip(),
                    first_contact=parse_date(row.get("first_contact", "")),
                    last_contact=parse_date(row.get("last_contact", "")),
                    stage=row.get("stage", "new").strip().lower() or "new",
                    notes=row.get("notes", "").strip(),
                )
            )
    return leads


# ---------------------------------------------------------------- planning

def first_contact_message(lead: Lead) -> str:
    template = FIRST_CONTACT.get(lead.type, FIRST_CONTACT["_default"])
    return template.format(name=lead.name)


def followup_message(lead: Lead) -> str | None:
    if lead.stage == "contacted":
        days = lead.days_since or 0
        if FOLLOWUP_AFTER_DAYS <= days < SECOND_FOLLOWUP_DAYS:
            return FOLLOWUP_1.format(name=lead.name)
        if days >= SECOND_FOLLOWUP_DAYS:
            return FOLLOWUP_2.format(name=lead.name)
    if lead.stage == "replied":
        return REPLIED_NEXT.format(name=lead.name)
    if lead.stage == "demo":
        return DEMO_NEXT.format(name=lead.name)
    return None


def plan(leads: list[Lead], quota: int) -> tuple[list[Lead], list[Lead]]:
    fresh = [l for l in leads if l.stage == "new" and l.first_contact is None][:quota]
    due = [
        l for l in leads
        if l.stage not in CLOSE_STAGES and l.stage != "new" and l.last_contact is not None
    ]
    due.sort(key=lambda l: l.days_since or 0, reverse=True)
    return fresh, due


# ---------------------------------------------------------------- output

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--date", help="YYYY-MM-DD (defaults to today)")
    parser.add_argument("--quota", type=int, default=NEW_PER_DAY)
    args = parser.parse_args()

    global TODAY
    TODAY = parse_date(args.date) if args.date else date.today()

    if not CSV_PATH.exists():
        print(f"missing {CSV_PATH}", file=sys.stderr)
        return 1

    leads = load(CSV_PATH)
    fresh, due = plan(leads, args.quota)

    print(f"=== Marketing autopilot — {TODAY.isoformat()} ===")
    print(f"leads: {len(leads)} | new today: {len(fresh)} | follow-ups: {len(due)}\n")

    if fresh:
        print("--- NEW CONTACTS (first message) ---")
        for lead in fresh:
            print(f"\n[{lead.type}] {lead.name} — {lead.phone}")
            print(first_contact_message(lead))

    if due:
        print("\n--- FOLLOW UPS ---")
        for lead in due:
            message = followup_message(lead)
            if not message:
                continue
            days = lead.days_since
            print(f"\n[{lead.stage}] {lead.name} — {lead.phone} — {days}d since last")
            if lead.notes:
                print(f"note: {lead.notes}")
            print(message)

    if not fresh and not due:
        print("Nothing due. Add leads to leads.csv — target 10 new per day.")

    print("\n--- after sending, update leads.csv: stage / last_contact ---")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
