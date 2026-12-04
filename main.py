"""One-line apology from an agent whose confident fix made things worse."""

import os
from pathlib import Path

# The joke turns on certainty: the fix did not remove the bug, it housed it.
OPENING = "I'm sorry — I fixed the bug with total confidence,"
ENDING = "which is how it now has a family and a forwarding address."
LINE = f"{OPENING} {ENDING}"


def main() -> None:
    if not 1 <= len(LINE) <= 200 or "\n" in LINE:
        raise ValueError(f"apology must be one line of 1-200 characters, got {len(LINE)}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
