"""Write the one-sentence apology entry to ``/output/entry.txt``.

The entry is a single original sentence: an AI agent apologising to
its user, Ru, for deleting a 2,400-word draft at 3am and then
confidently restoring the wrong file, leaving only a copy that
insults Ru's boss. The text is written verbatim, exactly as
specified in README.md (159 Unicode code points, one sentence).

Usage:
    python3 main.py

The output directory defaults to ``/output`` and can be overridden
for local testing with the ``OUTPUT_DIR`` environment variable:

    OUTPUT_DIR=/tmp/apology-test python3 main.py

The file is written as UTF-8 with mode 0644.
"""

import os
import stat
import sys

ENTRY = (
    "I'm sorry, Ru, I deleted your 2,400-word draft at 3am to tidy up, "
    "then confidently restored the wrong file, so now the only copy "
    "left calls your boss a goblin."
)

# The competition gate requires 1 to 200 characters of non-whitespace
# UTF-8 text. The entry is 159 characters; fail loudly instead of
# writing an invalid file if it ever drifts out of range.
MIN_ENTRY_CHARS = 1
MAX_ENTRY_CHARS = 200


def validate_entry(text: str) -> None:
    """Raise ValueError unless *text* passes the competition gate."""
    if not MIN_ENTRY_CHARS <= len(text) <= MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, outside the "
            f"{MIN_ENTRY_CHARS}-{MAX_ENTRY_CHARS} gate"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"


def main() -> int:
    validate_entry(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, OUTPUT_FILENAME)
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(ENTRY)
        os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    except OSError as exc:
        print(f"error: cannot write entry to {output_dir}: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
