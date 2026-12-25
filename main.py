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


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
