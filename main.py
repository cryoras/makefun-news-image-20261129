#!/usr/bin/env python3
"""Write the frozen, original Sunday edition without network or font dependencies.

Python 3.13 entrypoint. MAKEFUN_OUTPUT_DIR is the harness's local-test override;
the production default is /output. Rebuild the artwork separately with render.py.
"""

import os
from pathlib import Path
import shutil
import struct


def main():
    root = Path(__file__).resolve().parent
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    source = root / "entry.png"
    # Reject a missing/truncated or accidentally replaced asset before publishing.
    header = source.read_bytes()[:24]
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png must be the frozen PNG artwork")
    if struct.unpack(">II", header[16:24]) != (1024, 1024):
        raise ValueError("entry.png must be 1024 by 1024 pixels")
    if source.stat().st_size > 1048576:
        raise ValueError("entry.png exceeds the one-MiB competition limit")
    shutil.copyfile(source, destination / "entry.png")


if __name__ == "__main__":
    main()
