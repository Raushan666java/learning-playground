"""Currency helpers — costs are stored in USD; we surface them in INR (₹)."""

from app.config import settings


def usd_to_inr(value: float) -> float:
    """Convert a USD amount to INR using the configured rate."""
    try:
        return round(float(value) * settings.USD_TO_INR, 2)
    except (TypeError, ValueError):
        return 0.0


def inr_float(value: float) -> float:
    """Alias for usd_to_inr, used where the source value is a USD float."""
    return usd_to_inr(value)
