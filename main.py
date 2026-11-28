#!/usr/bin/env python3
"""Publish the finished front page for the 27 November 2026 news image.

The artwork itself lives in the repository as ``entry.png`` -- a
1024x1024 newspaper front page with six verified stories from Friday
27 November 2026 (drawn by ``draw_image.py``; sources in SOURCES.md).
This script does not redraw anything and never touches the network:
it simply places a byte-identical copy of that finished page where the
grader expects it, so every run produces exactly the same file.

Usage: ``python3 main.py`` (optionally set MAKEFUN_OUTPUT_DIR).
Exit code 0 means the page was delivered; anything else is an error.
"""

from __future__ import annotations

import sys
from pathlib import Path

# Name of the environment variable the harness uses to point at the
# directory that should receive the deliverable, and the fallback used
# when the harness does not set it.
OUTPUT_DIR_ENV_VAR = "MAKEFUN_OUTPUT_DIR"
FALLBACK_OUTPUT_DIR = "/output"

# The finished artwork, sitting beside this file in the repository.
ARTWORK_FILENAME = "entry.png"


def repo_root() -> Path:
    """Directory holding this script (and therefore the artwork)."""
    return Path(__file__).resolve().parent


def destination_dir() -> Path:
    """Where the finished page should be delivered, per the harness."""
    import os

    raw = os.environ.get(OUTPUT_DIR_ENV_VAR, FALLBACK_OUTPUT_DIR)
    return Path(raw).expanduser()


def deliver_page(source: Path, target_folder: Path) -> Path:
    """Copy ``source`` into ``target_folder`` and hand back its new path.

    The destination folder is created when it does not exist yet, and
    the copy is done in chunks so the whole image is never held in
    memory at once.
    """
    target_folder.mkdir(parents=True, exist_ok=True)
    target = target_folder / source.name
    with source.open("rb") as incoming, target.open("wb") as outgoing:
        while True:
            chunk = incoming.read(1024 * 1024)
            if not chunk:
                break
            outgoing.write(chunk)
    return target


def run() -> int:
    """Deliver the front page; return a process exit code."""
    artwork = repo_root() / ARTWORK_FILENAME
    if not artwork.is_file():
        print(
            f"cannot deliver: {ARTWORK_FILENAME} is missing from {repo_root()}",
            file=sys.stderr,
        )
        return 1
    if artwork.stat().st_size == 0:
        print(f"cannot deliver: {ARTWORK_FILENAME} is empty", file=sys.stderr)
        return 1

    delivered = deliver_page(artwork, destination_dir())
    # Integrity check: a truncated copy must never pass as a delivery.
    if delivered.stat().st_size != artwork.stat().st_size:
        print(
            f"delivery failed: {delivered} is "
            f"{delivered.stat().st_size} bytes, expected "
            f"{artwork.stat().st_size}",
            file=sys.stderr,
        )
        return 2
    print(
        f"delivered {delivered} "
        f"({delivered.stat().st_size} bytes, "
        f"identical to {ARTWORK_FILENAME})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
