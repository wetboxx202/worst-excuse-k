#!/usr/bin/env python3
"""Print the entry."""

from pathlib import Path

print((Path(__file__).parent / "EXCUSE.md").read_text(encoding="utf-8"))
