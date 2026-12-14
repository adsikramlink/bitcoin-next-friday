#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason.

Grounded in 14 Dec 2026: BTC slipped under $47,000 on Monday
after US spot ETFs took in about $571M in the week to 11 Dec,
their first inflow week after six straight outflow weeks. The
call: that returning institutional bid, not Monday's dip, sets
Friday's close, still under the $50,000 resistance.
"""

import os

PRICE_USD = 48_420
FRIDAY = "Friday, Dec 18"
REASON = (
    "$571M of spot-ETF inflows after six outflow weeks brings "
    "the bid back; Monday's sub-$47k dip is "
    "positioning, not distribution"
)


def build_line():
    """Assemble the single entry line: exact price, date, reason."""
    return f"${PRICE_USD:,} on {FRIDAY}: {REASON}."


def validate(line):
    """Fail loudly if the line breaks the one-line gate."""
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if len(line) > 160:
        raise ValueError(f"entry line is {len(line)} chars, cap 160")
    if "$" not in line or "Dec 18" not in line:
        raise ValueError("entry line needs an exact price and date")
    if line.count("$") > 3:
        raise ValueError("one price call, reason figures only")


def write_entry(line):
    """Write to /output when the harness provides it, else local."""
    for folder in ("/output", "output"):
        try:
            os.makedirs(folder, exist_ok=True)
            path = os.path.join(folder, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(line + "\n")
            return path
        except OSError:
            continue
    return None


def main():
    line = build_line()
    validate(line)
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
