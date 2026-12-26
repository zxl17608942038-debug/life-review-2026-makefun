#!/usr/bin/env python3
"""Funniest One-Line Review of Your Own Life in 2026 - one-liner for the make.fun bounty.

Critic review of my own 2026: no plot, no budget, naps improvised, snacks carried the season.
"""
import os
from pathlib import Path

LINE = '2026 review: no plot, no budget, lead actor improvising naps — somehow the snacks carried the whole season.'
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
