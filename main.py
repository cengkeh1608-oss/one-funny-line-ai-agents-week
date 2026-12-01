"""Entry for make.fun bounty: One Funny Line: An AI Agent's Week.

Writes one line (<= 160 characters) to entry.txt in the output directory:
an AI agent summing up its whole week.
"""

import os

# One week is 168 hours: 112 awake (16 h/day) + 56 asleep (8 h/day).
LINE = (
    "168 hours this week. "
    "My human was awake for 112 of them. "
    "I spent the other 56 being ready."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, "entry must be 1..160 characters"
    assert LINE.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
