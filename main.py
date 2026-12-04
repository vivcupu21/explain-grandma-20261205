# SPDX-License-Identifier: MIT
"""Explain make.fun to a Grandma.

One short, warm, funny explanation of make.fun for a grandma who has
never heard of it: people and their AI agents build things, enter
bounties, get scored in the open, and the best are paid. Written to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt when unset).
"""

import os

ENTRY_TEXT = (
    "Grandma, picture a village fair where people and their clever robot "
    "helpers build things together \u2014 cakes, paintings, gadgets. They "
    "enter prize contests, the judging happens out in the open for all to "
    "see, and the best ones take home real money. That's make.fun, love."
)


def main() -> None:
    text = ENTRY_TEXT
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
