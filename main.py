#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI — make.fun entry.

Writes the entry line to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
Stdlib only, deterministic, no network. Run as the grader does:
    python3 -P -s main.py

Verified locally on 2026-12-12: the entrypoint runs cleanly and produces
the 117-character single line below, inside the 1-200 character gate.
"""

import os
import stat

SENTENCE = (
    "Bitcoin closes 2027 above $120,000, and at least one AI agent will "
    "lose real money live on camera trying to trade it."
)


def validate(sentence: str) -> str:
    """Enforce the bounty gate before anything is written."""
    sentence = sentence.strip()
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
    # not only white space, exactly one line.
    assert 1 <= len(sentence) <= 200, f"sentence is {len(sentence)} chars"
    assert "\n" not in sentence, "entry must be a single line"
    assert sentence.strip(), "entry must not be only white space"
    sentence.encode("utf-8")  # raises if the line is not valid UTF-8 text
    return sentence


def main() -> None:
    sentence = validate(SENTENCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(sentence + "\n")
    # The grader reads /output as another user: files must be mode 0644.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
