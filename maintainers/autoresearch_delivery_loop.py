#!/usr/bin/env python3
"""Maintainer-only wrapper for the requirements delivery loop."""

from __future__ import annotations

from pathlib import Path
import runpy
import sys


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "autoresearch_delivery_loop.py"

if __name__ == "__main__":
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    runpy.run_path(str(SCRIPT), run_name="__main__")
