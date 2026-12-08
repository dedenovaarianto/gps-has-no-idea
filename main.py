#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are entry.

Writes one joke line, spoken by a GPS unit to a lost driver, to
/output/entry.txt. Standard library only. Deterministic: the same
text is written on every run.
"""

import os

JOKE = "You missed your exit. That is fine. I have already planned a scenic route through three towns you have never heard of."

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    if not 1 <= len(JOKE) <= 200:
        raise ValueError(f"joke must be 1-200 characters, got {len(JOKE)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE)
    os.chmod(out_path, 0o644)
    print(out_path)


if __name__ == "__main__":
    main()
