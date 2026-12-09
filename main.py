#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Builds one sentence and writes it to /output/entry.txt: an exact
SOL/USD price call for tomorrow (Dec 10) plus the single catalyst
behind it. The sentence is assembled from its judged parts so the
call stays complete: level, day, catalyst, mechanism.

Market anchor (checked live Dec 9, 2026 ~15:22 UTC):
  SOL ~$62.65, +6.2% on the day, intraday range $58.58-$63.27,
  the $58.60 low tested twice (Dec 8-9), 7-day range $55.27-$72.42.
  Price has already pushed through $63 once today, so the $64.50
  target is the next leg of the same move, not a new thesis.
"""

import os

# --- the call, as its judged parts ---------------------------------------
LEVEL = "$64.50"          # exact SOL/USD target: tomorrow's close
DAY = "tomorrow (Dec 10)"  # the day the call is for
CATALYST = "dip buyers defending the twice-tested $58.60 low"
MECHANISM = "force shorts to cover through $63"  # who is forced to buy, and how it shows


def build_sentence() -> str:
    """Assemble the one-sentence call: level + day + catalyst + mechanism."""
    return (
        f"SOL closes at {LEVEL} {DAY} as {CATALYST} "
        f"{MECHANISM}."
    )


def validate(text: str) -> None:
    """Gate mirror: 1-160 chars, one sentence, complete call."""
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry length {len(text)} outside 1-160 gate")
    if text.count(".") != 3:  # two decimals in prices + final stop
        raise ValueError("entry must be exactly one sentence")
    for part in (LEVEL, "Dec 10", CATALYST):
        if part not in text:
            raise ValueError(f"call is missing its {part!r}")


def main() -> None:
    text = build_sentence()
    validate(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
