# Entry line: 128 characters, within the 140-character limit.
import os
from pathlib import Path

LINE = (
    "Morning, love — coffee's ready at 6:40, your blue shirt is ironed, "
    "and yes, I ate the last dumpling, so breakfast is my apology."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
