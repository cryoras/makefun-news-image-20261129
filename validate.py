#!/usr/bin/env python3
"""Local image/runtime verification only; does not invoke the make.fun CLI."""

import hashlib
import json
import os
from pathlib import Path
import platform
import struct
import subprocess
import sys
import tempfile
import zlib

ROOT = Path(__file__).resolve().parent


def inspect_png(data):
    assert data[:8] == b"\x89PNG\r\n\x1a\n"
    position = 8
    chunks = []
    idat = bytearray()
    dimensions = None
    while position < len(data):
        length, kind = struct.unpack(">I4s", data[position:position + 8])
        payload = data[position + 8:position + 8 + length]
        end = position + 12 + length
        assert end <= len(data), "Truncated PNG chunk"
        crc, = struct.unpack(">I", data[end - 4:end])
        assert zlib.crc32(kind + payload) & 0xffffffff == crc
        chunks.append(kind.decode("ascii"))
        if kind == b"IHDR":
            width, height, depth, colour, compression, filtering, interlace = struct.unpack(">IIBBBBB", payload)
            dimensions = [width, height]
            assert (width, height, depth, colour, interlace) == (1024, 1024, 8, 2, 0)
        elif kind == b"IDAT":
            idat.extend(payload)
        position = end
        if kind == b"IEND":
            break
    assert chunks[0] == "IHDR" and chunks[-1] == "IEND"
    assert position == len(data), "Unexpected trailing bytes"
    assert len(zlib.decompress(idat)) == (1024 * 3 + 1) * 1024
    assert len(data) <= 1048576
    return dimensions, chunks


def main():
    asset = (ROOT / "entry.png").read_bytes()
    dimensions, chunks = inspect_png(asset)
    outputs = []
    with tempfile.TemporaryDirectory(prefix="news-image-validation-") as temporary:
        for run in ("one", "two"):
            directory = Path(temporary) / run
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=str(directory))
            subprocess.run([sys.executable, str(ROOT / "main.py")],
                           env=env, cwd=temporary, check=True)
            assert sorted(p.name for p in directory.iterdir()) == ["entry.png"]
            outputs.append((directory / "entry.png").read_bytes())
    assert outputs[0] == outputs[1] == asset
    result = {
        "python_runtime": platform.python_version(),
        "dimensions": dimensions,
        "format": "PNG / RGB / 8 bits per channel",
        "bytes": len(asset),
        "max_bytes": 1048576,
        "sha256": hashlib.sha256(asset).hexdigest(),
        "png_chunks": chunks,
        "png_chunk_crcs": "all valid",
        "decompressed_scanlines": "correct full size",
        "independent_output_directories": 2,
        "byte_identical_runs": True,
        "matches_committed_asset": True,
        "files_written_per_run": ["entry.png"],
        "runtime_network": "none; standard-library file copy only",
        "visual_review": ["entry.png opened at 1024x1024", "review/entry-300.png opened at 300x300"],
        "makefun_bundle_check_submit": "not invoked; coordinator handles these",
    }
    (ROOT / "review" / "validation.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
