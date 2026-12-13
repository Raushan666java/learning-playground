"""Proposal generator: never write a proposal from a blank page.

    python proposal.py --client "Gyan Classes" --package site --price 8000
    python proposal.py --client "Raj Gym" --package fix --price 500
    python proposal.py --client "Aptlogica" --package automation --price 15000

Copies a filled proposal to the clipboard is NOT done here on purpose --
just prints it so you paste it where the client is (Truelancer, Upwork,
WhatsApp). Edit the templates below once, then it is 10 seconds per proposal.
"""

from __future__ import annotations

import argparse

TEMPLATES = {
    "site": """Hi {client},

I will build this website end-to-end:

- Design + development (mobile-first, fast on 4G)
- Deployment with SSL on your hosting/domain
- WhatsApp / enquiry form connected
- Basic on-page SEO (title, description, Google-ready)
- 15 days of free fixes after handover

Fixed price: Rs {price}
Delivery: 3 days from content handover
Payment: 50% to start (Rs {half}), 50% on delivery
Revisions: 2 rounds included

What I need from you: business name, services with rates, timings, photos,
and a phone number for enquiries. Everything else I handle.

I am a backend developer with 3 years' experience. Happy to show a live demo
before you decide.

Raushan Kumar
""",
    "fix": """Hi {client},

I can fix this. Send me the error/issue and access (repo or hosting), and I
will diagnose it free and tell you exactly what is wrong and what it takes.

Fixed price for the fix: Rs {price}
Time: same day to 24 hours
Payment: after the fix works

If it turns out to be bigger than described, I will tell you before touching
anything -- no surprise bills.

Raushan Kumar
""",
    "automation": """Hi {client},

Here is what I would build for you:

- Automated replies to customer enquiries on WhatsApp (24/7, from your own
  rates/timings data)
- Every question it cannot answer becomes a captured lead with phone number
- Monthly report: what customers asked, how many leads
- Setup on your WhatsApp Business number, staff training included

Setup: Rs {price}
Monthly (hosting, updates, report): Rs {monthly}
First month: if missed enquiries do not reduce, full setup refunded.

I can show a working demo on your own business data before any payment.

Raushan Kumar
""",
}

DEFAULTS = {"site": 8000, "fix": 500, "automation": 12000}
MONTHLY = {"automation": 4000}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--client", required=True)
    parser.add_argument("--package", required=True, choices=TEMPLATES.keys())
    parser.add_argument("--price", type=int)
    args = parser.parse_args()

    price = args.price or DEFAULTS[args.package]
    text = TEMPLATES[args.package].format(
        client=args.client,
        price=f"{price:,}",
        half=f"{price // 2:,}",
        monthly=f"{MONTHLY.get(args.package, 0):,}",
    )
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
