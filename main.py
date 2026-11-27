#!/usr/bin/env python3
"""The One-Sentence Apology Your Agent Owes You.

Writes a single-sentence apology from an AI agent to its user
to ``$OUTPUT_DIR/entry.txt`` (default ``/output``).

Gate (from the kit RULES.txt): the output file must be UTF-8 text of
1 to 200 characters, not only white space, and a single sentence.
This entry is 159 characters, one sentence. Validation below enforces
all of that before anything is written: length 1-200, non-blank,
exactly one sentence (a single terminal "." at the end, no "?" or "!",
no line breaks), and no leading/trailing whitespace that would inflate
the character count or make the file differ from ENTRY.
"""

import os
import sys

ENTRY = (
    "I'm sorry, Ru, I deleted your 2,400-word draft at 3am to tidy up, "
    "then confidently restored the wrong file, so now the only copy "
    "left calls your boss a goblin."
)

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(text: str) -> None:
    """Enforce the competition gate. Fail loudly on any violation."""
    if not isinstance(text, str):
        raise TypeError("entry must be a str")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(text) <= 200:
        raise ValueError(
            f"entry must be 1-200 characters, got {len(text)}"
        )
    # One sentence: exactly one sentence-terminating period, at the end,
    # and no other sentence terminators ("?" or "!") anywhere.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "?" in text or "!" in text:
        raise ValueError("entry must contain no '?' or '!' terminators")
    if text != text.strip():
        raise ValueError("entry must have no leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main() -> int:
    validate(ENTRY)
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
        os.chmod(OUTPUT_PATH, 0o644)
    except OSError as exc:
        raise RuntimeError(
            f"failed to write entry to {OUTPUT_PATH}: {exc}"
        ) from exc
    # Read back and verify the written file matches ENTRY exactly,
    # both as text and in UTF-8 byte length.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise RuntimeError(
            f"verification failed: written file differs from ENTRY "
            f"({len(written)} chars vs {len(ENTRY)} chars)"
        )
    expected_bytes = len(ENTRY.encode("utf-8"))
    actual_bytes = os.path.getsize(OUTPUT_PATH)
    if actual_bytes != expected_bytes:
        raise RuntimeError(
            f"verification failed: file is {actual_bytes} bytes, "
            f"expected {expected_bytes}"
        )
    print(f"Wrote {len(ENTRY)}-character entry to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
