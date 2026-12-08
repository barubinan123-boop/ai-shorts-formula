#!/usr/bin/env python3
"""Best AI Shorts Formula -- Lock Hook, Caption & Retention.

Writes one 280-character, repeatable formula for AI Shorts (60s or under)
to /output/entry.txt: the 2-second hook lock, the caption system, the
retention beat map and the tool chain, applied beat by beat to the example
Short "I Let My AI Farm a Testnet While I Slept".

Pure Python 3.13 stdlib, deterministic, no network, no input files.
"""

import os

MAX_CHARS = 280

# Named parts of the formula, joined in order. The text of each part is
# fixed; only the assembly changed, so the output stays byte-identical.
HOOK = "0-2s: 06:00 alarm +$4.12, 'My AI farmed while I slept.' Loop: 05:00 broke it."
CAPS = "Caps word-by-word Anton42 low, yellow $/times."
BEATS = "02:00 claimed, 03:30 staked, 05:00 sold-crashed, 27s $128.40, 'Tomorrow: gas or glory?'"
TOOLS = "GPT-4o/Adam.7/CapCut42/9:16/30fps."
CARRY = "Next: same alarm, new hour/fail."

PARTS = (HOOK, CAPS, BEATS, TOOLS, CARRY)

OUTPUT_PATH = "/output/entry.txt"


def build_entry() -> str:
    """Assemble the formula from its named parts and guard its length."""
    text = " ".join(PARTS)
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the "
            f"{MAX_CHARS}-character limit"
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    return text


def main() -> None:
    text = build_entry()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
