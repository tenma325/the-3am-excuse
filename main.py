#!/usr/bin/env python3
"""Entry for make.fun: The 3 AM Excuse.

The entry is one line under 200 characters: the most creative
excuse a hardware wallet gives for refusing to sign a
transaction at 3 AM. The wallet's refusal is not a glitch,
it is a philosophy. Every fortune in crypto history that was
lost at 3 AM was signed by someone awake enough to type and
too tired to read, and the wallet, which has guarded keys
through bull markets and group chats, declines to become
the pen in that particular story. It will sign at nine,
in daylight, after coffee, like a professional with a past.

Running this program writes the entry to /output/entry.txt,
falling back to ./output/entry.txt when /output is not
writable, and prints it to stdout as well.
"""

from pathlib import Path

ENTRY_TEXT = (
    "I refuse to sign at 3 a.m.; every lost fortune was signed "
    "by someone awake enough to type and too tired to read."
)

# The wallet has seen the 3 a.m. charts. It has also seen the
# 9 a.m. faces. It signs for the faces, not the charts.
SIGNING_RESUMES = "09:00"


def render_entry() -> str:
    """Return the excuse exactly as the wallet delivered it."""
    return ENTRY_TEXT


def one_line_excuse(text: str) -> bool:
    """Confirm the excuse is one line under 200 characters."""
    return "\n" not in text and len(text) < 200


def write_entry(text: str) -> Path:
    """Write the entry text to the output file and return its path."""
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target


def main() -> None:
    text = render_entry()
    assert one_line_excuse(text), "one line, under 200 characters"
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
