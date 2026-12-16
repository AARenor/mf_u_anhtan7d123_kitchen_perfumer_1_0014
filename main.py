"""Write one short kitchen perfume note for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "Kitchen scale at midnight: 4 g lemon, 1 g mint, 3 g grapefruit, 2 g ginger, 4.5 g cedarwood, 4 g sandalwood, 1.5 g incense, 60 g alcohol. Cap, dark cupboard, four weeks. One dab on the inner arm first. The room smells of nothing until the wrist moves."


def main() -> None:
    assert 1 <= len(TEXT) <= 280, len(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    dest = Path(out_dir)
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
