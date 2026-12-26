"""The Red Scarf Rescue.

A wordless comedy picture: one tiny determined hamster in a red rescue
scarf hauling a giant bakery croissant across a cozy kitchen counter
by a rope harness, one foot slipping on flour, crumbs trailing behind.

The picture ships beside this program as ``picture.png``. Running the
program copies it to ``entry.png`` in the output directory (the
``OUTPUT_DIR`` environment variable when set, otherwise ``/output``),
which is the single artifact the judge compares.
"""

import hashlib
import os
import shutil
import struct
import sys
from pathlib import Path

# Gate limits from the competition rules.
MAX_BYTES = 1_048_576  # 1 MiB
MAX_SIDE = 1024  # pixels, each side

PICTURE_NAME = "picture.png"
ENTRY_NAME = "entry.png"


def picture_path() -> Path:
    """Return the shipped picture, resolved next to this program."""
    return Path(__file__).resolve().parent / PICTURE_NAME


def output_path() -> Path:
    """Return where the entry image must be written."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    return Path(output_dir) / ENTRY_NAME


def png_dimensions(data: bytes) -> tuple[int, int]:
    """Read the width and height from a PNG header.

    Raises ValueError when the bytes are not a PNG at all, so a corrupt
    or swapped picture fails loudly instead of reaching the judge.
    """
    signature = b"\x89PNG\r\n\x1a\n"
    if len(data) < 24 or not data.startswith(signature):
        raise ValueError("picture is not a PNG file")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def check_picture(path: Path) -> None:
    """Hold the shipped picture to the gate: size and dimensions."""
    size = path.stat().st_size
    if size > MAX_BYTES:
        raise ValueError(f"picture is {size} bytes, over the 1 MiB gate")
    with path.open("rb") as handle:
        header = handle.read(24)
    width, height = png_dimensions(header)
    if width > MAX_SIDE or height > MAX_SIDE:
        raise ValueError(
            f"picture is {width}x{height}, over the {MAX_SIDE}px gate"
        )


def main() -> int:
    source = picture_path()
    if not source.is_file():
        print(f"missing shipped picture: {source}", file=sys.stderr)
        return 1
    check_picture(source)

    destination = output_path()
    # Create the output directory when needed, but never remove it:
    # on the grader it is a mount point.
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)

    # The judge must see exactly the shipped picture, byte for byte,
    # so confirm the copy before reporting success.
    source_digest = hashlib.sha256(source.read_bytes()).hexdigest()
    written_digest = hashlib.sha256(destination.read_bytes()).hexdigest()
    if source_digest != written_digest:
        print("copied entry does not match the shipped picture",
              file=sys.stderr)
        return 1
    print(f"wrote {destination} ({destination.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
