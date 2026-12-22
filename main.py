"""Write the night-shift cat picture to /output/entry.png.

The picture ships in this repository as night-shift-cat.jpg (1024x1024
JPEG, under the 1 MiB gate). The gate accepts a whole PNG or JPEG at
/output/entry.png, so the program copies those exact bytes there,
which keeps every run byte-for-byte identical.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "night-shift-cat.jpg")
DESTINATION = "/output/entry.png"


def check_gate(path: str) -> None:
    """Fail loudly if the shipped picture would miss the gate."""
    size = os.path.getsize(path)
    if size > 1024 * 1024:
        raise ValueError(f"picture is {size} bytes, over the 1 MiB gate")
    with open(path, "rb") as handle:
        magic = handle.read(3)
    if magic != b"\xff\xd8\xff":
        raise ValueError("picture is not a JPEG")


def main() -> None:
    check_gate(SOURCE)
    os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
    shutil.copyfile(SOURCE, DESTINATION)


if __name__ == "__main__":
    main()
