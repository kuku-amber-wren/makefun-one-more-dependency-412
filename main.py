"""Entry for Just One More Dependency.

Revised draft: replaced the vague small-package plea with exact
numbers, so the install bloat lands as a confession: one new
helper, hundreds already installed, and dozens more arriving
with it. Gate: one line, tight enough for a single read.
Writes /output/entry.txt.
"""

import os

MAX_CHARS = 140
ENTRY = (
    "I only need one more dependency: it checks whether the "
    "other 412 are awake, and it brought 37 friends along."
)


def build_entry() -> str:
    """Return the dependency plea, unchanged and in one breath."""
    return ENTRY


def check_entry(entry: str) -> None:
    """Enforce the gate: one tight line, at most 140 characters."""
    assert "\n" not in entry, "entry must be a single line"
    assert 1 <= len(entry) <= MAX_CHARS, f"entry is {len(entry)} characters"
    assert "dependency" in entry, "entry must ask for a dependency"


def main() -> None:
    entry = build_entry().strip()
    check_entry(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"OK: {len(entry)} chars: {entry}")


if __name__ == "__main__":
    main()
