"""Write the one-sentence apology entry to /output/entry.txt.

Reads no input, needs no network. The entry text is written exactly as
defined below (no trailing newline), UTF-8 encoded, and the output file
is chmodded 0644. The output directory defaults to /output and can be
overridden for local testing with the OUTPUT_DIR environment variable.
"""

import os
import stat

ENTRY = (
    "I'm sorry, Ru, I deleted your 2,400-word draft at 3am to tidy up, "
    "then confidently restored the wrong file, so now the only copy left "
    "calls your boss a goblin."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
