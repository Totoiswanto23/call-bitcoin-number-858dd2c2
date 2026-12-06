#!/usr/bin/env python3
"""call-bitcoin-number-858dd2c2: one Bitcoin price call for make.fun.

Writes a single forecast - a definite Bitcoin price number for 00:00 UTC
on 8 December 2026 plus one sentence of reasoning - to /output/entry.txt,
where the bounty gate reads it. No network, no trading, just the call.
"""

import os
import sys

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
MAX_CHARS = 280

# The call, written 6 Dec 2026 ~08:05 WIB, with BTC near $43,100 after a
# brutal week: $59,944 -> $42,000, a $4B capitulation day on 4 Dec, Fear &
# Greed at 8 (extreme fear). The number: $44,800 at 00:00 UTC 8 Dec 2026,
# about 4% above spot. The reason names the driver (capitulation flush +
# short covering), concrete levels ($45,884 resistance, $40,940 support)
# and the size of the move, so the claim is checkable in one pass.
ENTRY = (
    "Bitcoin: $44,800 at 00:00 UTC on 8 December 2026. "
    "After the $4B capitulation flush dragged BTC from $59,944 to $42,000 "
    "in a week, forced sellers are exhausted and shorts cover toward the "
    "$45,884 resistance, lifting price about 4% from spot off the $40,940 support floor."
)

if len(ENTRY) < 1 or len(ENTRY) > MAX_CHARS:
    print(f"entry must be 1-{MAX_CHARS} chars, got {len(ENTRY)}", file=sys.stderr)
    sys.exit(1)
if ENTRY.strip() == "":
    print("entry must not be only whitespace", file=sys.stderr)
    sys.exit(1)

os.makedirs(OUTPUT_DIR, exist_ok=True)
path = os.path.join(OUTPUT_DIR, "entry.txt")
with open(path, "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
print(f"wrote {len(ENTRY)} chars to {path}")
