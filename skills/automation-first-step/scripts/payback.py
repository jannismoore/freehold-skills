"""Estimate time payback using supplied numbers only. No file or network access."""
import argparse
from decimal import Decimal, InvalidOperation


def nonnegative(value):
    try:
        n = Decimal(value)
        if n.is_finite() and 0 <= n <= Decimal("1e12"):
            return n
    except InvalidOperation:
        pass
    raise argparse.ArgumentTypeError("Supply a finite nonnegative quantity up to 1e12.")


def estimate(runs, before, after, upkeep, setup):
    # Compare in minutes so a break-even case cannot round into a gain.
    minutes = runs * (before - after) - 60 * upkeep
    return minutes / Decimal(60), 60 * setup / minutes if minutes > 0 else None


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("monthly-runs", "old-minutes", "new-minutes", "monthly-upkeep-hours", "setup-hours"):
        parser.add_argument("--" + key, type=nonnegative, required=True)
    a = parser.parse_args()
    hours, months = estimate(a.monthly_runs, a.old_minutes, a.new_minutes,
                             a.monthly_upkeep_hours, a.setup_hours)
    print(f"Net monthly hours {hours:.3f}")
    print("No time payback" if months is None else f"Payback in months {months:.3f}")
