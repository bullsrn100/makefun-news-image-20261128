"""Write the 28 November 2026 world-news image to the output directory.

The entry image is a newspaper front page held in this repository
(frontpage.jpg). The program copies it byte-for-byte to entry.png in
the output directory, with no network and no other input.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "frontpage.jpg")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, target)
    # Verify the copy: same size as the source and a JPEG image
    # (the rules allow JPEG bytes under the entry.png name).
    source_size = os.path.getsize(SOURCE)
    copied_size = os.path.getsize(target)
    with open(target, "rb") as handle:
        magic = handle.read(3)
    if copied_size != source_size or magic != b"\xff\xd8\xff":
        os.remove(target)
        raise SystemExit("entry.png failed verification after copy")
    print(f"wrote {target} ({copied_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
