"""Wordless standoff: robot vacuum vs one stubborn sock.

The picture ships in this repository as entry.png (1024x1024, wordless):
a cowboy-hatted robot vacuum with an angry red eye hovers its bristle
brush by a holster while one striped sock stands upright on the living
room rug, sweating but defiant, as a dust tumbleweed rolls between them
in the window sun. This program copies that picture to the output
folder as entry.png, using only the Python standard library, so it runs
in any bare python3 environment with no third-party packages.
"""

import os
from pathlib import Path


def output_dir() -> Path:
    """Where the grader expects the picture: $MAKEFUN_OUTPUT_DIR, else /output."""
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output")
    return Path.cwd() / "output"


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    data = source.read_bytes()

    dest_dir = output_dir()
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / "entry.png"
    # Write fresh bytes rather than copying the file with its mode: in the
    # grader the repository is read-only (0444), and a mode-preserving copy
    # would leave a read-only picture in the output folder.
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("entry.png beside main.py is not a PNG picture")
    dest.write_bytes(data)
    # The grader reads /output as a different user than the one running
    # this program, so the picture must be readable by anyone (0644).
    os.chmod(dest, 0o644)


if __name__ == "__main__":
    main()
