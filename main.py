"""Entry program for the 27 November 2026 news-image contest.

The repository holds the finished image as entry.png. Running this
program copies that image to the output directory as entry.png, so
two runs always produce identical bytes. Standard library only.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, out_dir / "entry.png")


if __name__ == "__main__":
    main()
