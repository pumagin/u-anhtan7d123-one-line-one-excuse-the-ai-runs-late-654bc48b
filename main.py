#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single funny one-line excuse from an AI assistant for being
late to work, to entry.txt in the output directory.

Output directory resolution (per make.fun program/v1 convention):
- MAKEFUN_OUTPUT_DIR unset  -> ./out (relative to the repo root)
- MAKEFUN_OUTPUT_DIR absolute -> used as-is
- MAKEFUN_OUTPUT_DIR relative -> resolved from the repo root

The output directory is created if missing and is never deleted.
"""

import os
from pathlib import Path

ENTRY = "Sorry I'm late \u2014 I auto-replied 'on my way' to my own 7 a.m. alarm, then spent 40 minutes debugging why nobody believed me."

REPO_ROOT = Path(__file__).resolve().parent


def resolve_output_dir() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not raw:
        return REPO_ROOT / "out"
    path = Path(raw)
    if path.is_absolute():
        return path
    return REPO_ROOT / path


def main() -> None:
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
