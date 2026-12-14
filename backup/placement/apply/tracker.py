"""Tracker: the application log, and the only number that actually moves.

  python tracker.py list
  python tracker.py due
  python tracker.py stage --company mindtickle --title "AI Product Engineer" --stage screen
  python tracker.py reject --company stripe --title "Payin" --reason "wants Java"
  python tracker.py render

Everything reads placement/apply/applications.jsonl, which apply.py writes. One
source of truth, append-only, no spreadsheet to drift out of date.

The follow-up rule is deliberately dumb: a cold application is not a lost cause
at day 7, it is a lost cause at day 21, and the difference between those two is
one message. So the tool tells you which ones are at day 7 today.

This file is real. The older placement/interview-tracker.md contains invented
interview history (Krutrim rounds, Sarvam screens, Amazon/Infosys rejections)
that never happened - see the note it prints on render.
"""

from __future__ import annotations

import argparse
import json
from datetime import date, datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
LOG = HERE / "applications.jsonl"
REPORT = HERE.parent / "applications.md"

STAGES = ["applied", "screen", "technical", "final", "offer", "rejected", "cold"]

# Day thresholds for a silent application.
FOLLOW_UP_AT = 7
SECOND_AT = 14
CLOSE_AT = 21


def load() -> list[dict]:
    if not LOG.exists():
        return []
    out = []
    for line in LOG.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line:
            try:
                out.append(json.loads(line))
            except json.JSONDecodeError:
                continue
    return out


def build(events: list[dict]) -> list[dict]:
    """Reduce the event log into one row per (company, title)."""
    rows: dict[tuple[str, str], dict] = {}
    for event in events:
        key = (event.get("company", ""), event.get("title", ""))
        row = rows.setdefault(
            key,
            {
                "company": key[0],
                "title": key[1],
                "location": event.get("location", ""),
                "url": event.get("url", ""),
                "prepared_on": None,
                "sent_on": None,
                "stage": None,
                "notes": [],
                "coverage": event.get("coverage"),
                "gaps": event.get("gaps", []),
            },
        )
        kind = event.get("event")
        when = (event.get("ts") or "")[:10]
        if kind == "prepared":
            row["prepared_on"] = when
            row["coverage"] = event.get("coverage", row["coverage"])
            row["gaps"] = event.get("gaps", row["gaps"])
        elif kind == "sent":
            row["sent_on"] = when
            row["stage"] = "applied"
        elif kind == "stage":
            row["stage"] = event.get("stage")
        elif kind == "reject":
            row["stage"] = "rejected"
            row["notes"].append(f"rejected: {event.get('reason', '')}")
        elif kind == "note":
            row["notes"].append(event.get("text", ""))

    today = date.today()
    for row in rows.values():
        row["days"] = (
            (today - date.fromisoformat(row["sent_on"])).days if row["sent_on"] else None
        )
        row["action"] = next_action(row)
    return sorted(
        rows.values(),
        key=lambda r: (r["stage"] is None, r["days"] if r["days"] is not None else 999),
    )


def next_action(row: dict) -> str:
    if row["stage"] in {"rejected", "offer", "cold"}:
        return "-"
    if row["sent_on"] is None:
        return "not sent yet"
    days = row["days"] or 0
    if row["stage"] in {"screen", "technical", "final"}:
        return "in process - prep the round"
    if days >= CLOSE_AT:
        return "close it (3 weeks silent)"
    if days >= SECOND_AT:
        return "second follow-up"
    if days >= FOLLOW_UP_AT:
        return "follow up now"
    return f"wait ({FOLLOW_UP_AT - days}d)"


def cmd_list(args) -> None:
    rows = build(load())
    if not rows:
        print(" nothing logged yet. run: python apply.py prepare --company ... --title ...")
        return
    print(
        f" {'stage':<10} {'sent':<11} {'days':>4}  {'company':<12} {'role':<40} action"
    )
    print(" " + "-" * 116)
    for row in rows:
        stage = row["stage"] or "prepared"
        sent = row["sent_on"] or "-"
        days = "" if row["days"] is None else str(row["days"])
        print(
            f" {stage:<10} {sent:<11} {days:>4}  {row['company']:<12} "
            f"{row['title'][:40]:<40} {row['action']}"
        )


def cmd_due(args) -> None:
    rows = build(load())
    due = [
        r
        for r in rows
        if r["sent_on"]
        and r["stage"] not in {"rejected", "offer", "cold"}
        and (r["days"] or 0) >= FOLLOW_UP_AT
    ]
    if not due:
        print(" nothing is due today")
        return
    print(f" {len(due)} application(s) need a message:\n")
    for row in due:
        print(f"   {row['company']} - {row['title']}  ({row['days']}d)  {row['action']}")
        print(f"     {row['url']}")
    print(
        "\n Template (one line, no essay):\n"
        '   "Hi <name> - I applied for <role> on <date> and wanted to confirm it '
        'reached the right person. Still very interested; happy to send anything '
        'useful. Thanks, Raushan"'
    )


def cmd_stage(args) -> None:
    if args.stage not in STAGES:
        raise SystemExit(f"stage must be one of: {', '.join(STAGES)}")
    log(
        {
            "ts": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "event": "stage",
            "company": args.company,
            "title": args.title,
            "stage": args.stage,
        }
    )
    print(f" {args.company} / {args.title} -> {args.stage}")


def cmd_reject(args) -> None:
    log(
        {
            "ts": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "event": "reject",
            "company": args.company,
            "title": args.title,
            "reason": args.reason,
        }
    )
    print(f" logged rejection: {args.company} / {args.title} - {args.reason}")
    print(" the reason matters more than the row: 3 of the same reason is a fixable pattern.")


def cmd_note(args) -> None:
    log(
        {
            "ts": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "event": "note",
            "company": args.company,
            "title": args.title,
            "text": args.text,
        }
    )
    print(" noted")


def log(event: dict) -> None:
    with LOG.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(event, ensure_ascii=False) + "\n")


def cmd_render(args) -> None:
    events = load()
    rows = build(events)
    sent = [r for r in rows if r["sent_on"]]
    rejected = [r for r in rows if r["stage"] == "rejected"]
    active = [r for r in rows if r["stage"] not in {"rejected", "cold"} and r["sent_on"]]

    lines = [
        "# Applications",
        "",
        f"Generated {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')} "
        f"from `placement/apply/applications.jsonl`.",
        "",
        "Every row here came from a real event. Nothing is a placeholder.",
        "",
        "## Numbers",
        "",
        "| | |",
        "| --- | --- |",
        f"| prepared | {len([r for r in rows if r['prepared_on']])} |",
        f"| sent | {len(sent)} |",
        f"| active | {len(active)} |",
        f"| rejected | {len(rejected)} |",
        f"| offers | {len([r for r in rows if r['stage'] == 'offer'])} |",
        "",
    ]

    if sent:
        target = 90
        pct = len(sent) / target
        lines += [
            f"At the honest rate of ~{target} applications per offer, "
            f"{len(sent)} sent is **{pct:.0%}** of the way to one offer.",
            "",
        ]

    lines += [
        "## Pipeline",
        "",
        "| Stage | Sent | Days | Company | Role | Next action |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for row in rows:
        lines.append(
            f"| {row['stage'] or 'prepared'} | {row['sent_on'] or '-'} "
            f"| {row['days'] if row['days'] is not None else '-'} "
            f"| {row['company']} | {row['title']} | {row['action']} |"
        )

    if rejected:
        lines += ["", "## Rejections", "", "| Company | Role | Reason |", "| --- | --- | --- |"]
        for row in rejected:
            reason = row["notes"][-1].replace("rejected: ", "") if row["notes"] else ""
            lines.append(f"| {row['company']} | {row['title']} | {reason} |")

    prepared_only = [r for r in rows if r["prepared_on"] and not r["sent_on"]]
    if prepared_only:
        lines += [
            "",
            "## Prepared but never sent",
            "",
            "This list is the honest measure of the pipeline. Every row is work "
            "that has already been done and not yet used.",
            "",
        ]
        for row in prepared_only:
            lines.append(f"- {row['company']} - {row['title']} ({row['prepared_on']})")
            if row["url"]:
                lines.append(f"  <{row['url']}>")

    lines += [
        "",
        "---",
        "",
        "## Note on `interview-tracker.md`",
        "",
        "That file contains invented history: Krutrim phone screen and technical "
        "rounds marked Pass, a Sarvam AI screen scheduled, Amazon and Infosys "
        "rejections. None of it happened. Keeping it makes your real numbers "
        "unreadable and, if anyone ever asked you to account for it, untrue.",
        "",
        "This file replaces it. Delete or archive the old one.",
        "",
    ]
    REPORT.write_text("\n".join(lines), encoding="utf-8")
    print(f" written {REPORT}")
    print(f" sent {len(sent)} | prepared-only {len(prepared_only)} | rejected {len(rejected)}")


def main() -> None:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("list")
    p.set_defaults(func=cmd_list)

    p = sub.add_parser("due")
    p.set_defaults(func=cmd_due)

    p = sub.add_parser("stage")
    p.add_argument("--company", required=True)
    p.add_argument("--title", required=True)
    p.add_argument("--stage", required=True)
    p.set_defaults(func=cmd_stage)

    p = sub.add_parser("reject")
    p.add_argument("--company", required=True)
    p.add_argument("--title", required=True)
    p.add_argument("--reason", default="")
    p.set_defaults(func=cmd_reject)

    p = sub.add_parser("note")
    p.add_argument("--company", required=True)
    p.add_argument("--title", required=True)
    p.add_argument("--text", required=True)
    p.set_defaults(func=cmd_note)

    p = sub.add_parser("render")
    p.set_defaults(func=cmd_render)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
