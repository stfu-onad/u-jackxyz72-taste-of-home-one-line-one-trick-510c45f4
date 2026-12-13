"""Taste of Home: One Line, One Trick — one dish, one home trick."""

import os
from pathlib import Path

LINE = (
    "Auntie's chicken adobo tastes like home because she adds the vinegar "
    "and refuses to stir for ten minutes — 'let it argue first' — so the "
    "sauce turns glossy, sharp and dark as cola."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
