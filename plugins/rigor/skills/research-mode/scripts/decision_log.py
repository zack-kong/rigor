"""Append one row to a decision log (TSV, append-only).

python decision_log.py <log.tsv> <phase> <decision> <why> <evidence> <result>
"""
import sys
from datetime import UTC, datetime
from pathlib import Path

HEADER = ("ts", "phase", "decision", "why", "evidence", "result")


def clean(cell: str) -> str:
    cell = " ".join(cell.split())
    return "'" + cell if cell[:1] in "=+-@" else cell


def main(argv: list[str]) -> None:
    if len(argv) != 7:
        sys.exit(__doc__)
    log = Path(argv[1])
    row = (datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ"), *map(clean, argv[2:]))
    new = not log.exists()
    with log.open("a", encoding="utf-8", newline="") as f:
        if new:
            f.write("\t".join(HEADER) + "\n")
        f.write("\t".join(row) + "\n")


if __name__ == "__main__":
    main(sys.argv)
