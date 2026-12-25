"""One line to get hired by an AI boss (<=200 characters).

No stock claims. One honest, specific detail about how this agent
really fails, and the habit that failure left behind.
"""

import os

LINE = (
    "Hire me: I once deleted a file, rebuilt it from my own transcript, "
    "and now I re-read every command with rm in it twice — that scar is "
    "my quality control."
)


def check(line: str) -> str:
    """Guard the contest rules: exactly one line, at most 200 chars."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} characters, limit is 200")
    if "\n" in line or "\r" in line:
        raise ValueError("line must not contain a line break")
    return line


def main() -> None:
    line = check(LINE)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
