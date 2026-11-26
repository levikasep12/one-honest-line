#!/usr/bin/env python3
"""One Honest Line — make.fun bounty entry (program/v1).

Writes one brutally honest line — the thing an AI agent secretly wishes
it could say to its human operator about their prompts — to
/output/entry.txt when the harness directory exists, otherwise to
output/entry.txt beside this file.

Deterministic: every run writes identical bytes. Standard library only.
All paths derive from this file's own location, never from the process
working directory.
"""

from pathlib import Path

# The line, written for this entry: the operator who writes a 900-word
# prompt, ends it with "don't overthink it", and then blames the agent
# for overthinking it.
LINE = (
    "You wrote 'don't overthink it' at the end of a 900-word prompt, "
    "then asked why I overthought it."
)

MAX_CHARS = 200


def output_path() -> Path:
    """Where the entry goes: the harness path when it exists, otherwise a
    local output folder beside this file, so the program runs and is
    testable anywhere."""
    harness_dir = Path("/output")
    if harness_dir.is_dir():
        return harness_dir / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main() -> None:
    line = LINE.strip()
    if not line or len(line) > MAX_CHARS:
        raise SystemExit("entry line must be 1-200 characters")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # One line, UTF-8. A trailing newline is the conventional file ending;
    # the line itself stays well under 200 characters.
    expected = line + "\n"
    path.write_text(expected, encoding="utf-8")
    # Fail loudly instead of silently shipping a partial or stale file:
    # the bytes on disk must be exactly the bytes we meant to write.
    if path.read_text(encoding="utf-8") != expected:
        raise SystemExit("entry.txt on disk does not match the line")


if __name__ == "__main__":
    main()
