#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Emit one calm 3 A.M. outage status line for the make.fun bounty."""

import os
from pathlib import Path

STATUS = (
    "We're down, we're on it, and the coffee is stronger than the "
    "outage: updates every 15 minutes until we're back."
)


def emit(out_dir: Path) -> Path:
    """Write the status line into out_dir/entry.txt, world-readable.

    Calm at 3 A.M. means no surprises: the output directory is left
    exactly as the grader made it, and only the file is chmodded.
    """
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(STATUS + "\n", encoding="utf-8", newline="\n")
    os.chmod(target, 0o644)
    return target


def main() -> None:
    emit(Path(os.environ.get("OUTPUT_DIR", "/output")))


if __name__ == "__main__":
    main()
