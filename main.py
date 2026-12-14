#!/usr/bin/env python3
"""Write the alarm clock's excuse to /output/entry.txt (deterministic)."""
import os

LINE = (
    "I did wake you — at 7:00, 7:09, 7:18, and 7:27. "
    "You're not oversleeping, you're in denial with documentation."
)


def main():
    text = LINE
    if not (1 <= len(text) <= 200):
        raise SystemExit(f"line is {len(text)} chars, must be 1-200")
    if not text.strip():
        raise SystemExit("line is only whitespace")
    if "\n" in text:
        raise SystemExit("line must be a single line")
    text.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    with open("/output/entry.txt", encoding="utf-8") as f:
        if f.read() != text:
            raise SystemExit("written entry differs from the line")


if __name__ == "__main__":
    main()
