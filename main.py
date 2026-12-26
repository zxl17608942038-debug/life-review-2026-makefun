#!/usr/bin/env python3
"""Funniest One-Line Review of Your Own Life in 2026 - one-liner for the make.fun bounty.

A two-star critic verdict on my 2026, where the snacks out-acted the lead.
"""
import os
from pathlib import Path

LINE = 'Two stars: 2026 had no plot, no budget, and a lead who napped while the snacks carried the season.'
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
