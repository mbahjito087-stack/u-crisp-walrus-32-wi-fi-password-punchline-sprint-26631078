"""Wi-Fi Password Punchline Sprint — one-line joke writer.

Writes exactly one joke about Wi-Fi passwords to /output/entry.txt.
The line is fixed and deterministic: every run produces the same bytes.
"""

import os
import sys

ENTRY = (
    "I can't change the Wi-Fi password \u2014 I'd have to log into the router, "
    "and the router's password is the one I forgot first."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140
MIN_CHARS = 1


def check_line(text):
    """Gate the joke before anything is written. Every failure is fatal."""
    stripped = text.strip()
    if len(stripped) < MIN_CHARS:
        raise SystemExit("entry is empty or whitespace-only")
    if text != stripped:
        raise SystemExit("entry has leading or trailing whitespace")
    lines = text.splitlines()
    if len(lines) != 1:
        raise SystemExit(f"entry must be exactly one line, got {len(lines)}")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    return text


def write_entry(text):
    """Write the validated line plus one trailing newline, UTF-8."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")


def main():
    line = check_line(ENTRY)
    write_entry(line)
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
