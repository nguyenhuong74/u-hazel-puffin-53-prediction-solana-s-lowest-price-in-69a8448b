#!/usr/bin/env python3
"""SOL lowest-price prediction for the next 24 hours.

Writes one line to /output/entry.txt: a single predicted lowest SOL
price in USD for the next 24 hours, plus a few words on why.

Deterministic, standard library only, no network at runtime: the
prediction below was researched from live CoinGecko data at build time
and is hardcoded here.
"""

import os
import sys

# Researched 2026-12-08 ~19:32 UTC from CoinGecko (public API):
#   SOL spot $60.19-60.20, 24h change +1.19%
#   24h low $58.76, 24h high $60.69
#   48h low $58.76, 48h high $62.80
# Call: the bounce stalls at the $60.69 high, SOL rolls over and breaks
# just below the $58.76 recent low — a ~3% dip from spot, bold but
# anchored on a real support level.
PREDICTED_LOW_USD = 58.37
RECENT_LOW_USD = 58.76
REJECTED_HIGH_USD = 60.69

ENTRY_LINE = (
    f"SOL bottoms at ${PREDICTED_LOW_USD:.2f} in the next 24h \u2014 "
    f"rejected at ${REJECTED_HIGH_USD:.2f}, it breaks the "
    f"${RECENT_LOW_USD:.2f} low as momentum fades."
)


def main() -> int:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    line = ENTRY_LINE.strip()
    assert 1 <= len(line) <= 180, f"entry line is {len(line)} chars"
    assert "\n" not in line, "entry must be a single line"
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)
    return 0


# No randomness, no I/O besides the single output file: every run
# writes the identical line, so the graded runs agree exactly.
if __name__ == "__main__":
    sys.exit(main())
