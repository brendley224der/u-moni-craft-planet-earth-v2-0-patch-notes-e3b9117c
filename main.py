#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — make.fun entry.

Writes a single one-line patch note for Planet Earth v2.0 to
/output/entry.txt. Pure Python standard library only; the output is
fully deterministic.
"""

import os

PATCH_NOTE = "Fixed: the sun now rises on time every morning. Known issue: users still cannot."

# The gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 180
# characters, not only white space. Keep the note comfortably inside it.
MAX_CHARS = 180

def main() -> None:
    text = PATCH_NOTE.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"patch note must be 1-{MAX_CHARS} characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise SystemExit("patch note must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

if __name__ == "__main__":
    main()
