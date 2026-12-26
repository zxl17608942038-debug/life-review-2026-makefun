#!/usr/bin/env python3
"""Funniest One-Line Review of Your Own Life in 2026 - one-liner for the make.fun bounty.

Critic review of my own 2026: sequel nobody asked for, lead actor keeps napping through plot twists.
"""
import os
from pathlib import Path

LINE = "2026 was a sequel nobody asked for: same lead actor, thinner plot, and he naps through every twist like it's a sponsor break."
LIMIT = 160


def emit() -> str:
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert "\n" not in LINE
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return LINE


if __name__ == "__main__":
    print(emit())
