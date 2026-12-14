"""Emit the contest entry from line.txt into the configured output directory.

Reads line.txt relative to this script's directory and writes an identical,
world-readable (0644) entry.txt to MAKEFUN_OUTPUT_DIR (defaulting to /output),
producing deterministic byte-for-byte output from any working directory.
"""

import os
from pathlib import Path

DEFAULT_OUTPUT_DIR = "/output"


def resolve_output_dir() -> Path:
    """Return the target output directory from MAKEFUN_OUTPUT_DIR or /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR)


def main() -> None:
    """Copy line.txt verbatim to entry.txt in the output directory."""
    # Resolve line.txt beside main.py so execution works from any working directory.
    source = Path(__file__).resolve().parent / "line.txt"

    # Ensure the configured output directory exists before writing entry.txt.
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)

    # Write raw bytes verbatim for deterministic output and set world-readable 0644 permissions.
    entry_path = out_dir / "entry.txt"
    entry_path.write_bytes(source.read_bytes())
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
