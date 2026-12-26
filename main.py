"""Low, Slow, Shattering Crust - one-line recipe for make.fun."""

import os
from pathlib import Path

LINE = (
    "Mayonnaise edge to edge on thick sourdough, sharp cheddar plus a little "
    "mozzarella, lowest heat 4 minutes a side under a lid, rest 1 minute, "
    "then slice."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
