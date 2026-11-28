"""Entry program for the 27 November 2026 news-image contest.

The repository holds the finished image as entry.png. Running this
program copies that image to the output directory as entry.png, so
two runs always produce identical bytes. Standard library only.
"""

import os
import shutil
import tempfile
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


def copy_atomically(source: Path, destination: Path) -> None:
    """Copy source to destination without exposing a partial file."""
    # Write to a temporary file in the output directory first, then
    # replace the destination atomically so a partial copy is never
    # left behind as entry.png.
    fd, tmp_name = tempfile.mkstemp(
        prefix=".entry-", suffix=".tmp", dir=destination.parent
    )
    tmp_path = Path(tmp_name)
    try:
        with os.fdopen(fd, "wb") as tmp_file, source.open("rb") as source_file:
            shutil.copyfileobj(source_file, tmp_file)
        os.replace(tmp_path, destination)
    except BaseException:
        tmp_path.unlink(missing_ok=True)
        raise


def main() -> None:
    source = contest_image_path()
    destination = output_dir_from_env() / "entry.png"
    copy_atomically(source, destination)


if __name__ == "__main__":
    main()
