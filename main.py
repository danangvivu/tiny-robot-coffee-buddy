"""make.fun entry: copy the bundled artwork to /output/entry.png.

Deterministic, stdlib-only, no network. Runs twice -> identical bytes.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "art.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    assert size <= 1_048_576, f"entry.png too large: {size} bytes"
    print(f"wrote {dst} ({size} bytes)")


if __name__ == "__main__":
    main()
