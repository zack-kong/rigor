"""Ledger for one-time resources (seeds, held-out splits, test episodes). Append-only TSV.

python ledger.py <ledger.tsv> claim <resource> <first> <last> <purpose>
python ledger.py <ledger.tsv> list

claim exits 1 and writes nothing if any id in first..last is already claimed for that resource.
"""
import sys
from datetime import UTC, datetime
from pathlib import Path

HEADER = ("ts", "resource", "first", "last", "purpose")


def rows(ledger: Path) -> list[list[str]]:
    if not ledger.exists():
        return []
    return [line.split("\t") for line in ledger.read_text(encoding="utf-8").splitlines()[1:]]


def main(argv: list[str]) -> None:
    if len(argv) == 3 and argv[2] == "list":
        for r in rows(Path(argv[1])):
            print("\t".join(r))
        return
    if len(argv) != 7 or argv[2] != "claim":
        sys.exit(__doc__)
    ledger, resource, first, last = Path(argv[1]), argv[3], int(argv[4]), int(argv[5])
    purpose = " ".join(argv[6].split())
    if first > last:
        sys.exit(f"first {first} is after last {last}")
    for _, res, a, b, why in rows(ledger):
        if res == resource and first <= int(b) and int(a) <= last:
            sys.exit(f"REFUSED: {resource} {a}-{b} already claimed for: {why}")
    new = not ledger.exists()
    with ledger.open("a", encoding="utf-8", newline="") as f:
        if new:
            f.write("\t".join(HEADER) + "\n")
        ts = datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
        f.write("\t".join((ts, resource, str(first), str(last), purpose)) + "\n")
    print(f"claimed {resource} {first}-{last}")


if __name__ == "__main__":
    main(sys.argv)
