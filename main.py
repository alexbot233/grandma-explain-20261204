"""Write the make.fun grandma explanation to $OUT_DIR/entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Make.fun is like a village baking contest: folks bring their computer "
    "helpers, bake real little programs and websites, and enter them for a cash "
    "prize. Every entry is tasted out in the open, and the best bakers get paid. "
    "Your cookies would still win, Grandma."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
