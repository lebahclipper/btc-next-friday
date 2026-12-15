"""Bitcoin Next Friday entry: one number, one reason.

Writes a single deterministic line to /output/entry.txt.
No network, no randomness, no input files.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# The call, split so each part stays auditable on its own:
# one exact Friday price, the single flow reason behind it, and the
# observable condition that would prove the call wrong.
PRICE_CALL = "BTC $44,300 on Friday Dec 18"
REASON = (
    "the spot-ETF bid has already reversed, "
    "-$238M on Dec 10-11 after Dec 9's rejection"
)
INVALIDATION = "wrong if ETFs flip back to inflows"


def render_entry() -> str:
    """Assemble the one-line entry and enforce the 1-160 char gate."""
    line = f"{PRICE_CALL}: {REASON}; {INVALIDATION}."
    if not 1 <= len(line) <= 160 or not line.strip():
        raise ValueError(f"entry must be 1-160 non-blank chars, got {len(line)}")
    return line


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(render_entry() + "\n")


if __name__ == "__main__":
    main()
