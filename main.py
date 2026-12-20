#!/usr/bin/env python3
"""Write the guilty-cat entry image to /output/entry.png.

The picture ships beside this program as entry.png: a tabby cat under a
desk-lamp interrogation spotlight, one paw raised in an oath, the other
hidden behind its back and dripping coffee, a knocked-over mug in front.
Standard library only; the bytes are validated before they are copied.
"""

import pathlib
import struct
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576
WANT = (1024, 1024)


def load_picture():
    here = pathlib.Path(__file__).resolve().parent
    data = (here / "entry.png").read_bytes()
    if not data.startswith(PNG_MAGIC):
        raise SystemExit("entry.png is not a PNG")
    if len(data) > MAX_BYTES:
        raise SystemExit(f"entry.png is {len(data)} bytes, over 1 MiB")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != WANT:
        raise SystemExit(f"entry.png is {width}x{height}, want 1024x1024")
    return data


def main():
    data = load_picture()
    target = pathlib.Path("/output/entry.png")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    except OSError:
        target = pathlib.Path("output/entry.png")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    print(f"wrote {target} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
