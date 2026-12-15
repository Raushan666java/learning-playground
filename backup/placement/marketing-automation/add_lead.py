"""Add a lead in one line, without opening Excel.

    python add_lead.py --name "Fit Zone" --type gym --phone 9876543210 --source google-maps
    python add_lead.py --name "Sunrise Clinic" --type clinic --phone 9876500000 --note "no website"

Appends to leads.csv with stage=new, first_contact empty -- the daily
follow-up engine picks it up on the next run.
"""

from __future__ import annotations

import argparse
import csv
from datetime import date
from pathlib import Path

CSV_PATH = Path(__file__).parent / "leads.csv"
HEADER = ["name", "type", "phone", "source", "first_contact", "last_contact", "stage", "notes"]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--name", required=True)
    parser.add_argument("--type", default="business")
    parser.add_argument("--phone", required=True)
    parser.add_argument("--source", default="google-maps")
    parser.add_argument("--note", default="")
    args = parser.parse_args()

    exists = CSV_PATH.exists()
    with CSV_PATH.open("a", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        if not exists:
            writer.writerow(HEADER)
        writer.writerow(
            [args.name, args.type, args.phone, args.source, "", "", "new", args.note]
        )

    print(f"added: {args.name} ({args.type}) {args.phone}")
    print("run: python daily_followups.py")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
