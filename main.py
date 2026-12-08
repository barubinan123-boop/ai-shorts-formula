#!/usr/bin/env python3
"""Best AI Shorts Formula -- Lock Hook, Caption & Retention.

Writes one 280-character, repeatable formula for AI Shorts (60s or under)
to /output/entry.txt: the 2-second hook lock, the caption system, the
retention beat map and the tool chain, applied beat by beat to the example
Short "I Let My AI Farm a Testnet While I Slept".

Pure Python 3.13 stdlib, deterministic, no network, no input files.
"""

import os

ENTRY = "0-2s: 06:00 alarm +$4.12, 'My AI farmed while I slept.' Loop: 05:00 broke it. Caps word-by-word Anton42 low, yellow $/times. 02:00 claimed, 03:30 staked, 05:00 sold-crashed, 27s $128.40, 'Tomorrow: gas or glory?' GPT-4o/Adam.7/CapCut42/9:16/30fps. Next: same alarm, new hour/fail."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry length {len(text)} is outside 1-280 characters")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
