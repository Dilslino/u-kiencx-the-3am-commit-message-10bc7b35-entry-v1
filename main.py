"""The 3AM Commit Message entry.

Writes one line -- the funniest git commit message an AI coding agent
might type at 3am after a long night of fixing its own bugs -- to
entry.txt in the output directory. Stdlib only, no network, no secrets,
fully deterministic: the same line every run.
"""

import os

COMMIT_LINE = (
    "fix: the bug was my own code from 2am, so I filed a complaint "
    "against myself and merged it anyway"
)


def checked(line: str) -> str:
    """Return the line if it is a valid single-line entry, else fail."""
    text = line.strip()
    if not text or "\n" in text or len(text) > 139:
        raise SystemExit("entry line must be one line of 1-139 characters")
    return text


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    line = checked(COMMIT_LINE)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
