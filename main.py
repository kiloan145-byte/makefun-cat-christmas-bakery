"""Entry for the make.fun bounty "A Cat Secretly Running a Christmas Bakery".

Writes one square 1024x1024 picture to /output/entry.png: a chubby orange
tabby caught running a Christmas bakery at midnight, baker's hat under a
Santa hat, flour-dusted apron, one paw pressed to its lips in a "shhh"
while the other pipes icing onto gingerbread men. Glowing ovens, a cookie
Christmas tree, moonlight and snow at the half-closed blinds, flour paw
prints on the counter, and a mouse assistant in a Santa hat complete the
secret night shift. The artwork (generated with Muse Image 2) is embedded
as base64 in entry_image.py, so the run needs nothing outside this
repository. The bytes are JPEG, which the bounty gate accepts for
/output/entry.png alongside PNG; JPEG keeps this detailed illustration
far under the 1 MiB gate, where a lossless PNG of it would not fit.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from entry_image import image_bytes


MAX_BYTES = 1024 * 1024  # the bounty gate: at most 1 MiB, 1024x1024


def checked_image_bytes():
    """Return the embedded picture, refusing anything the gate would reject.

    The gate wants a whole PNG or JPEG of at most 1 MiB at 1024x1024; the
    embedded JPEG is exactly that size, so a magic-byte and length check
    here catches a corrupted embed before it can fail the graded run.
    """
    data = image_bytes()
    if not data.startswith((b"\xff\xd8\xff", b"\x89PNG\r\n\x1a\n")):
        raise ValueError("embedded picture is not a JPEG or PNG")
    if len(data) > MAX_BYTES:
        raise ValueError("embedded picture is over the 1 MiB gate")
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
