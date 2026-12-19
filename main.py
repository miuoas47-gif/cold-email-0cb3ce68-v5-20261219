#!/usr/bin/env python3
"""Write one reusable cold-email subject-line formula and one filled example."""

import os
from pathlib import Path

ENTRY = (
    "Formula: [Name], [observed leak] costing [Company] [lost metric]; "
    "[specific fix] in [timeframe]? "
    "Example: Maya, missed after-hours calls costing Bright Dental "
    "~18 bookings/month; automated text-back in 7 days?"
)


def main() -> int:
    output_dir = (
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
