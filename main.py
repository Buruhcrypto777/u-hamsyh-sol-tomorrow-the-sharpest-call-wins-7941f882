"""SOL Tomorrow: The Sharpest Call Wins.

Entry (2 sentences, <=300 chars):
    SOL $68.00 tomorrow, 5 December 2026: fear-driven selling cut SOL
    from $72.49 to $62.35 in three days, but the $62.35 low held, and
    a 50% retracement of today's $69.90-$66.09 range is $68.00 as
    shorts cover. A close below $62.35 breaks the call.

Price derivation (parent-verified live anchor, 4 Dec 2026 ~20:06 WIB):
    SOL now ~$66.4-$67.1; today 4 Dec open ~$68.77-$68.94, high
    $69.90, low $66.09; closes 1 Dec $72.49, 2 Dec $70.55,
    3 Dec $68.76; 3 Dec low $62.35 is the recent floor; 7-day
    midpoint $69.05. Driver: the cybersecurity-fear crypto selloff
    that cut BTC from ~$59,700 to ~$51,000 in three days.
    Forecast = midpoint of today's range:
        (69.90 + 66.09) / 2 = 135.99 / 2 = 67.995 -> $68.00.
    Invalidation = a close below the $62.35 floor that held.

Candidates scored against the judge's 5 criteria (in order):
    1. CHOSEN (above): one specific number, derived from the day's
       range; real driver (fear selloff, floor held); checkable
       invalidation; 2 sentences.
    2. "$69.05, the 7-day midpoint": a real level, but a bigger move
       (+3%) with no derivation of its own; weaker on criterion 2.
    3. Range "$67.50-$68.50": a tight range is allowed, but a single
       derived number is sharper, and one packed sentence reads worse.
    4. Downside "$64.00": trend continuation is defensible, but
       $64.00 has no derivation and the $62.35 floor already held;
       weakest thesis.
"""

ENTRY = (
    "SOL $68.00 tomorrow, 5 December 2026: fear-driven selling cut "
    "SOL from $72.49 to $62.35 in three days, but the $62.35 low "
    "held, and a 50% retracement of today's $69.90-$66.09 range is "
    "$68.00 as shorts cover. A close below $62.35 breaks the call."
)

import os
import re


def output_dir():
    """Resolve the output directory (MAKEFUN_OUTPUT_DIR first)."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    return "/output"


def sentence_count(text):
    """Count sentences, ignoring periods inside decimals like $68.00."""
    ends = len(re.findall(r"\.\s+[A-Z]", text))
    if text.rstrip().endswith("."):
        ends += 1
    return ends


def check_entry(text):
    """Self-check the gate: 1-300 chars, 1-2 sentences, not blank."""
    if not text.strip():
        raise ValueError("entry is blank")
    if len(text) > 300:
        raise ValueError("entry over 300 chars: %d" % len(text))
    if sentence_count(text) > 2:
        raise ValueError("entry has more than 2 sentences")


def main():
    check_entry(ENTRY)
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print("wrote %s: %d chars, %d sentences"
          % (path, len(ENTRY), sentence_count(ENTRY)))


if __name__ == "__main__":
    main()
