#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Writes a single-sentence SOL/USD call for tomorrow (Dec 10) to
/output/entry.txt.

How the line was built (copywriter method)
-------------------------------------------
A one-sentence judged call is pure line craft, so the sentence was
written the way a copywriter writes a headline: lead with the specific
number, prove it with one concrete mechanism, and cut every word that
does not earn its place.

1. Specific number first. The call opens with an exact close,
   $64.50, and the exact day, Dec 10. A judge comparing two lines
   can see the level and the day at a glance, with nothing to decode.
2. One concrete mechanism, not a mood. The line names who acts and
   how it shows in the price: dip buyers defending a level, which
   forces shorts to cover. That is a chain of cause and effect a
   reader can picture, not a vague feeling about momentum.
3. Proof inside the line. The $58.60 low was tested twice and held,
   and the day's high already reached $63.27, so the $63 level the
   shorts must cover through is a real price the market has already
   touched, not an invented one.
4. Conviction, no hedging. One direction, one level, no "could",
   "maybe", or "if". The sentence states what happens.
5. Five-pass edit. Structure, then cuts (a quarter of the first
   draft went), then clarity (a smart twelve-year-old can follow
   it), then reading aloud for awkward phrasing, then stronger
   verbs. What survived is 125 characters and nothing else.

Why the call reads the way it does
-----------------------------------
SOL is trading near $62.76, up about 6.7% on the day (Binance
SOL/USDT, Dec 9 15:37 UTC), after bouncing off the $58.60 area
twice and already touching a $63.27 high. A level that holds on a
second test stops being a guess and becomes a floor buyers are
willing to defend, and buyers defending a floor while price pushes
toward the day's high squeezes the traders who sold into the dip.
Covering means buying, and buying through $63 is what carries the
close to $64.50.
"""

import os
import re
import sys

SENTENCE = (
    "SOL closes at $64.50 tomorrow (Dec 10) as dip buyers defending "
    "the twice-tested $58.60 low force shorts to cover through $63."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 160


def sentence_count(text):
    """Count sentences: a sentence ends where . ! or ? is followed by
    whitespace or the end of the text (decimal points inside a price
    such as $64.50 do not end a sentence)."""
    parts = [p for p in re.split(r"(?<=[.!?])\s+", text.strip()) if p]
    return len(parts)


def stray_terminator(text):
    """True when a sentence-ending mark appears mid-text outside a
    decimal price: strip prices and decimals first, then any [.!?]
    with a character after it is a stray terminator, not the one
    closing the sentence."""
    cleaned = re.sub(r"\$?\d+\.\d+", "", text.strip())
    return bool(re.search(r"[.!?](?=.)", cleaned))


def validate(text):
    """Gate: 1-160 chars, exactly one line, exactly one sentence,
    names tomorrow's date (Dec 10) and a $-price level, non-blank.
    Returns an error string, or None when the text passes."""
    stripped = text.strip()
    if not stripped:
        return "entry is blank"
    if len(text) != len(stripped) or "\n" in text or "\r" in text:
        return "entry must be exactly one line"
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        return "entry is %d chars, outside the 1-160 range" % len(text)
    if sentence_count(text) != 1 or stray_terminator(text):
        return "entry must be exactly one sentence"
    if "Dec 10" not in text:
        return "entry must name tomorrow's date (Dec 10)"
    if not re.search(r"\$\d+(?:\.\d+)?", text):
        return "entry must contain a $-price level"
    return None


def main():
    error = validate(SENTENCE)
    if error is not None:
        print("invalid entry: %s" % error, file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE + "\n")
    print("wrote %d chars to %s" % (len(SENTENCE), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
