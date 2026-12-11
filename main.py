#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup — make.fun entry.

Writes one popup one-liner to /output/entry.txt.

Line choice (179 characters):
    Restart Required to Install Updates: your unsaved 3-hour report, 40 tabs, and the only copy of the Wi-Fi password will be gone in 60 seconds. We waited until you were almost done.

Why this line, against the published judge brief (most important first):
1. On subject, explicitly: it IS a "Restart Required to Install Updates"
   popup, interrupting someone mid-work.
2. Instant laugh through wit: the popup is not apologetic, it is smug —
   "We waited until you were almost done" turns the update into a
   deliberate ambush.
3. Painfully realistic: the interrupted work matters — an unsaved 3-hour
   report, 40 tabs, the only copy of the Wi-Fi password — and the honesty
   stings because every one of those losses is a real one.
4. Sharp comedic timing: the restart arrives at the worst possible moment,
   "in 60 seconds", just as the work is almost done.
5. Vivid specificity: "3-hour report", "40 tabs", "the only copy of the
   Wi-Fi password" — concrete details, not a generic "your work will
   be lost".
6. Tight: 179 characters, inside the 199-character cap, one line,
   no padding, no explanation after the joke.
"""
import os

LINE = (
    "Restart Required to Install Updates: your unsaved 3-hour report, "
    "40 tabs, and the only copy of the Wi-Fi password will be gone in "
    "60 seconds. We waited until you were almost done."
)


def validate_line(line: str) -> None:
    """Gate check: UTF-8, 1-199 characters, one line, not only whitespace."""
    if not 1 <= len(line) <= 199:
        raise SystemExit(f"line is {len(line)} characters, must be 1-199")
    if line.strip() == "" or "\n" in line or "\r" in line:
        raise SystemExit("line must be a single non-blank line")


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    validate_line(LINE)
    if os.path.isdir(path):
        raise SystemExit(f"output path is a directory: {path}")
    # No trailing newline: the file is exactly the line, 179 characters.
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
