"""Write one pillow alibi line for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "There's a crack in the ceiling shaped like your boss. I kept your face turned away from it until 8:40. It's the least I could do, and I did exactly the least."


def output_dir() -> str:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return os.environ["MAKEFUN_OUTPUT_DIR"]
    return os.environ.get("OUTPUT_DIR", "/output")


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    dest = Path(output_dir())
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
