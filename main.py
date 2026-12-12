"""Entry for make.fun bounty: The 3 A.M. Refactor Commit Message, in One Line.

Writes the one-line commit message to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR if set, otherwise /output), where the judge reads it.
Standard library only; deterministic output.
"""

import os

LINE = (
    "refactor: renamed `do_not_touch.py` to `touch_gently.py` "
    "at 3:08 a.m. and touched it 214 times."
)


def check_gate(text: str) -> None:
    """Fail loudly if the text would miss the gate: UTF-8, 1-160 chars,
    not only whitespace, and a single line."""
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    check_gate(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    # Read back and verify exactly what the judge will see.
    with open(path, "rb") as handle:
        written = handle.read().decode("utf-8")
    if written != LINE + "\n":
        raise RuntimeError("entry.txt read-back does not match the shipped line")
    check_gate(written.strip())


if __name__ == "__main__":
    main()
