"""Your Wallet's One-Line Yelp Review of Your Spending.

A one-line, one-star Yelp-style review written from the point of view of
a tired wallet rating its owner. The wallet is briefly fed by a paycheck,
then emptied late at night on a gadget and forgotten subscriptions, so it
feels less like a wallet and more like a waiting room for money that is
only passing through.

Running this program writes the entry line, followed by a trailing
newline, to the path in the OUTPUT_PATH environment variable, defaulting
to /output/entry.txt. Parent directories are created as needed.
"""

import os
from pathlib import Path

ENTRY = "One star: he feeds me a paycheck, then empties me at 2 a.m. on a gadget and three subscriptions he hasn't opened since spring — I am not a wallet, I am a waiting room."

MAX_ENTRY_CHARS = 199
DEFAULT_OUTPUT_PATH = "/output/entry.txt"

assert len(ENTRY) <= MAX_ENTRY_CHARS, (
    f"Entry is {len(ENTRY)} characters; limit is {MAX_ENTRY_CHARS}."
)
assert "\n" not in ENTRY, "Entry must be a single line."


def main() -> None:
    output_path = Path(os.environ.get("OUTPUT_PATH") or DEFAULT_OUTPUT_PATH)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
