"""Entry program for the 27 November 2026 news-image contest.

The repository holds the finished image as entry.png. Running this
program copies that image to the output directory as entry.png, so
two runs always produce identical bytes. Standard library only.
"""

import os
import shutil
from pathlib import Path


def contest_image_path() -> Path:
    """Return the finalized contest image stored beside this program.

    The repository's entry.png is the finished artwork. This program
    does not regenerate, resize, or otherwise alter the image bytes;
    it only copies that finalized file to the output directory.
    """
    source = Path(__file__).resolve().parent / "entry.png"
    if not source.is_file():
        raise FileNotFoundError(f"missing contest image: {source}")
    return source


def output_dir_from_env() -> Path:
    """Return the output directory, honoring MAKEFUN_OUTPUT_DIR."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir


def main() -> None:
    source = contest_image_path()
    destination = output_dir_from_env() / "entry.png"
    shutil.copyfile(source, destination)


if __name__ == "__main__":
    main()
