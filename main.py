"""Describe Your Cat in One Line — make.fun entry.

Writes one line describing the entrant's cat to /output/entry.txt.
Chosen from 8 candidates (see CANDIDATES.md): the black cat who sleeps
inside the empty rice cooker — one exact detail no other cat could wear.
"""

import os

ENTRY = (
    "My black cat sleeps inside the empty rice cooker, and every time "
    "I lift the lid he blinks at me like I opened his bedroom door "
    "without knocking."
)
# Verified: 144 characters, one line, within the 1-200 gate (RULES.txt).

assert "\n" not in ENTRY, "entry must be a single line"
assert 1 <= len(ENTRY) <= 200, f"entry must be 1-200 chars, got {len(ENTRY)}"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
