#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason.

Prediction grounded in the week ending 11 Dec 2026: US spot Bitcoin
ETFs took in about $571M net, ending a six-week outflow streak, while
BTC recovered from roughly $45,000 toward $48,500 by 13 Dec. One exact
Friday-close figure, one flow-based reason, nothing hedged.
"""
import os

PRICE_USD = 49_870
FRIDAY = "Friday, Dec 18"
REASON = (
    "$571M of weekly spot-ETF inflows ended a six-week outflow "
    "streak, and that returning bid carries into Friday's close"
)


def build_line() -> str:
    """Assemble the single entry line: exact price, date, one reason."""
    line = f"${PRICE_USD:,} on {FRIDAY}: {REASON}."
    return line


def validate(line: str) -> None:
    """Fail loudly if the line breaks the bounty gate (1-160 chars)."""
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if len(line) > 160:
        raise ValueError(f"entry line is {len(line)} chars, cap is 160")
    if "$" not in line or "Dec 18" not in line:
        raise ValueError("entry line needs an exact price and the date")


def main() -> None:
    line = build_line()
    validate(line)
    os.makedirs("output", exist_ok=True)
    with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)
    print(f"({len(line)} characters)")


if __name__ == "__main__":
    main()
