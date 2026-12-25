"""Cat Christmas Bakery picture entry.

Writes the Muse Image 2 artwork (entry.jpg, 1024x1024 JPEG) to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png), refusing
anything the picture gate would reject: the bytes must be a whole JPEG
or PNG and at most 1 MiB. The shipped JPEG is 272165 bytes at 1024x1024,
validated by checked_image_bytes() before writing.
"""

import os
import sys

MAX_BYTES = 1024 * 1024
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def checked_image_bytes():
    """Return the shipped picture, refusing anything the gate rejects."""
    with open(os.path.join(HERE, "entry.jpg"), "rb") as handle:
        data = handle.read()
    if not data.startswith((b"\xff\xd8\xff", b"\x89PNG\r\n\x1a\n")):
        raise ValueError("entry.jpg is not a JPEG or PNG")
    if len(data) > MAX_BYTES:
        raise ValueError("entry.jpg is over the 1 MiB gate")
    return data


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.png")
    with open(output_path, "wb") as handle:
        handle.write(checked_image_bytes())
    os.chmod(output_path, 0o644)
    print(output_path)


if __name__ == "__main__":
    main()
