"""Business knowledge base: the client's data IS the product.

Each client is one JSON file. You sell setup: filling this file with THEIR
services, prices, timings and FAQs, in their language. Nothing in the product
is generic - that is the entire differentiation against Rs 299/month platforms.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class BusinessProfile:
    business_id: str
    name: str
    greeting: str
    services: dict[str, str]  # service name -> price/details line
    faqs: dict[str, str]      # keyword -> answer (timing, trial, location, ...)
    booking_note: str

    def grounding_text(self) -> str:
        """Everything the AI may say, in one block - the whole knowledge base."""
        lines = [f"Business: {self.name}", "Services:"]
        lines += [f"- {name}: {details}" for name, details in self.services.items()]
        lines += [f"- FAQ {kw}: {answer}" for kw, answer in self.faqs.items()]
        lines.append(f"- Booking: {self.booking_note}")
        return "\n".join(lines)


def load_business(path: str | Path) -> BusinessProfile:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    return BusinessProfile(
        business_id=data["business_id"],
        name=data["name"],
        greeting=data["greeting"],
        services=data["services"],
        faqs=data["faqs"],
        booking_note=data["booking_note"],
    )
