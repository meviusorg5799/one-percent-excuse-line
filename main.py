#!/usr/bin/env python3
"""Write the one-line entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR)."""
import os
import sys
from pathlib import Path


def main() -> int:
    script_dir = Path(__file__).resolve().parent
    src = script_dir / "entry.txt"
    if not src.is_file():
        print(f"error: entry source not found: {src}", file=sys.stderr)
        return 1
    try:
        text = src.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        print(f"error: could not read {src}: {exc}", file=sys.stderr)
        return 1

    # Normalize a single trailing newline from the source file, if present.
    if text.endswith("\n"):
        text = text[:-1]
        if text.endswith("\r"):
            text = text[:-1]

    if "\n" in text or "\r" in text:
        print(f"error: {src} must be a single line with no internal newline", file=sys.stderr)
        return 1
    if not text.strip():
        print(f"error: {src} is blank; expected 1-200 non-whitespace characters", file=sys.stderr)
        return 1
    if text != text.strip():
        print(f"error: {src} has leading or trailing whitespace padding", file=sys.stderr)
        return 1
    n = len(text)
    if n < 1 or n > 200:
        print(f"error: entry must be 1-200 characters (got {n})", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        out_path = out_dir / "entry.txt"
        out_path.write_text(text + "\n", encoding="utf-8")
    except OSError as exc:
        print(f"error: could not write output: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
