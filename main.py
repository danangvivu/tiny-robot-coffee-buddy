"""make.fun entry: copy the bundled artwork to /output/entry.png.

Deterministic, stdlib-only, no network. Runs twice -> identical bytes.
Validates the artwork before copying: it must be a real PNG, exactly
1024x1024, and at most 1 MiB, matching the competition gate.
"""
import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576


def validate_png(path):
    """Check PNG magic bytes and IHDR dimensions; return (width, height)."""
    with open(path, "rb") as f:
        header = f.read(33)
    if header[:8] != PNG_MAGIC:
        raise ValueError(f"{path}: not a PNG file")
    if header[12:16] != b"IHDR":
        raise ValueError(f"{path}: missing IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (1024, 1024):
        raise ValueError(f"{path}: expected 1024x1024, got {width}x{height}")
    return width, height


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "art.png")
    dst = os.path.join(out_dir, "entry.png")
    width, height = validate_png(src)
    size = os.path.getsize(src)
    if size > MAX_BYTES:
        raise ValueError(f"{src}: {size} bytes exceeds 1 MiB gate")
    shutil.copyfile(src, dst)
    if os.path.getsize(dst) != size:
        raise ValueError(f"{dst}: copy incomplete ({os.path.getsize(dst)} != {size})")
    print(f"wrote {dst} ({size} bytes, {width}x{height} PNG)")


if __name__ == "__main__":
    main()
