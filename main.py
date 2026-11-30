"""Copy entry.txt to the make.fun output directory and verify by size.

Reads entry.txt next to this script, writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output), and verifies the copy
matches the source byte-for-byte in size.
"""

import hashlib
import os
import shutil


def sha256_of(path: str) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.txt")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")

    shutil.copyfile(src, dst)

    src_size = os.path.getsize(src)
    dst_size = os.path.getsize(dst)
    if src_size != dst_size:
        raise SystemExit(
            f"size mismatch: source {src_size} bytes, copy {dst_size} bytes"
        )

    src_hash = sha256_of(src)
    dst_hash = sha256_of(dst)
    if src_hash != dst_hash:
        raise SystemExit(
            f"sha256 mismatch: source {src_hash}, copy {dst_hash}"
        )

    print(f"copied entry.txt ({src_size} bytes, sha256 {src_hash}) to {dst}")


if __name__ == "__main__":
    main()
