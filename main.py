#!/usr/bin/env python3
"""Entry program for the make.fun bounty "One Line, 2027: The Bold Bitcoin
and AI Call" (u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f).

Writes one bold, checkable prediction about Bitcoin and AI in 2027 to the
output directory: a single line of at most 180 characters, no hedges.

The call was written for this bounty on 6 December 2026 from live market
data checked that morning: Bitcoin traded at $43,718 (CoinGecko), down
about 42% in thirty days from ~$75,775, after the NSA/CISA/White House
joint statement of 2 December urging faster post-quantum migration, a
record $4 billion of realized losses on 3 December (Glassnode), and
$3.62 billion of liquidations in 24 hours. The AI side is grounded in
news from the same week: Coinbase for Agents (launched 3 November, Wallet
MCP 4 December) lets AI agents trade onchain on a user's behalf, and
Interactive Brokers (3 December) lets clients authorize AI agents to
execute trades without confirming each order. The call therefore stakes
the first $1 billion AI trade with no human in the loop against a June
2027 reclaim of $100,000, with the crash from $76,000 as the reference.

The output directory is taken from the MAKEFUN_OUTPUT_DIR environment
variable when set, otherwise it defaults to /output. The output file is
named entry.txt and the directory is created when it does not exist.
The program writes the text exactly once, then verifies the written file
is UTF-8 text of 1 to 180 characters, as the bounty gate requires, and
fails with a clear error otherwise.

Standard library only, no network access, no input files, no clock reads:
the output is a fixed string, so repeated runs are byte-identical.
"""

import os
import sys

# The bounty gate: /output/entry.txt must be UTF-8 text of 1 to 180
# characters, not only white space.
MIN_CHARS = 1
MAX_CHARS = 180

# Where the entry goes: MAKEFUN_OUTPUT_DIR when set, else /output.
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_ENV_VAR = "MAKEFUN_OUTPUT_DIR"
ENTRY_NAME = "entry.txt"

# The call: one bold prediction about Bitcoin and AI in 2027.
# 165 characters, inside the 1-180 gate.
ENTRY_TEXT = (
    "Bitcoin reclaims $100,000 by June 2027 while AI agents close their "
    "first $1 billion trade with no human in the loop \u2014 the crash "
    "from $76,000 was the last cheap seat."
)


def main() -> int:
    text = ENTRY_TEXT
    encoded = text.encode("utf-8")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        print(
            f"error: entry is {len(text)} chars, outside the "
            f"{MIN_CHARS}-{MAX_CHARS} gate",
            file=sys.stderr,
        )
        return 1
    output_dir = os.environ.get(OUTPUT_ENV_VAR) or DEFAULT_OUTPUT_DIR
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, ENTRY_NAME)
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    with open(destination, "rb") as handle:
        written = handle.read()
    if written != encoded:
        print("error: written entry does not match the call", file=sys.stderr)
        return 1
    print(f"wrote {destination} ({len(encoded)} bytes, {len(text)} chars)")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
