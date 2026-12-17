#!/usr/bin/env python3
"""Night Shift Operator mission patch: copy the patch card to /output/entry.png."""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.jpg"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / "entry.png"
    if dst.exists():
        dst.unlink()
    shutil.copyfile(SRC, dst)
    os.chmod(dst, 0o644)


if __name__ == "__main__":
    main()
