#!/usr/bin/env python3
"""Cron Job Confessions: a 140-character one-line excuse.

The cron job's confession: it misread "monthly" as "minutely" and
nobody corrected it for a whole month of minutes (43,200 runs).
"""

LINE = "I misread 'monthly' as 'minutely', and in my defence nobody corrected me for 43,200 runs."

# The brief caps the excuse at 140 characters, so enforce it in code:
# a line that ever grew past the cap should fail loudly, not silently ship.
assert len(LINE) <= 140, f"excuse is {len(LINE)} characters, over the 140 cap"


def main() -> None:
    print(LINE)


if __name__ == "__main__":
    main()
