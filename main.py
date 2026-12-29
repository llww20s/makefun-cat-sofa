#!/usr/bin/env python3
"""Entry for make.fun bounty: One Image: The Cat Who Definitely Didn't Touch the Sofa.

Decodes the bundled image (base85 JPEG in image_data.py) and writes it to
/output/entry.png (JPEG bytes are accepted by the gate, which checks for a
whole PNG or JPEG).
"""
import base64
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from image_data import IMAGE_B85

OUTPUT = "/output/entry.png"


MAX_BYTES = 1_048_576  # gate limit: 1 MiB


def validate(data: bytes) -> None:
    """Fail loudly if the bundled image would not pass the gate."""
    if not data or len(data) > MAX_BYTES:
        raise ValueError(f"image is {len(data)} bytes, gate allows 1..{MAX_BYTES}")
    is_jpeg = data[:3] == b"\xff\xd8\xff"
    is_png = data[:8] == b"\x89PNG\r\n\x1a\n"
    if not (is_jpeg or is_png):
        raise ValueError("bundled image is neither JPEG nor PNG")


def main() -> int:
    data = base64.b85decode(IMAGE_B85)
    validate(data)
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "wb") as fh:
        fh.write(data)
    print(f"wrote {OUTPUT} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
