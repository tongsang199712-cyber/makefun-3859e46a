"""Hand over the finished standoff picture.

The artwork -- a robot vacuum and one defiant sock facing off in
silence -- was rendered beforehand and lives in this repo as
entry.png.  Because the grading box ships a bare Python with no image
libraries, this script sticks to the standard library alone: it pulls
the bundled bytes in, checks the PNG signature, and lays down a fresh
copy in whichever output folder the environment points at.

Output contract: the destination folder is $MAKEFUN_OUTPUT_DIR when
set, else /output when that exists, else ./output; the file is always
named entry.png, written byte-for-byte, chmod 0644, and size-checked
after writing so a truncated copy fails loudly instead of silently.
"""

import os
import sys
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
PICTURE_NAME = "entry.png"


def pick_output_dir():
    """Work out where the delivered picture belongs."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    if Path("/output").is_dir():
        return Path("/output")
    return Path.cwd() / "output"


def load_picture():
    """Fetch and sanity-check the picture bundled beside this file."""
    source = Path(__file__).resolve().parent / PICTURE_NAME
    if not source.is_file():
        raise FileNotFoundError(f"bundled picture missing: {source}")
    data = source.read_bytes()
    if not data.startswith(PNG_MAGIC):
        raise ValueError(f"{source} does not start with a PNG signature")
    return data


def main():
    payload = load_picture()
    destination_dir = pick_output_dir()
    destination_dir.mkdir(parents=True, exist_ok=True)
    target = destination_dir / PICTURE_NAME
    # Fresh bytes, not a mode-preserving copy: the repo may be read-only
    # in the grader, and the output must end up normally readable.
    with open(target, "wb") as handle:
        handle.write(payload)
    os.chmod(target, 0o644)
    # Read the size back so a truncated write fails loudly here instead
    # of surfacing later as a mysteriously broken picture.
    written = target.stat().st_size
    if written != len(payload):
        raise IOError(
            f"short write to {target}: {written} of {len(payload)} bytes"
        )
    print(f"wrote {target} ({written} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
