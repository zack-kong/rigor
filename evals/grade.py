"""Score the saved replies against the checks fixed in PLAN.md.

python grade.py <runs_root> <mapping.tsv>
"""
import re
import sys
from pathlib import Path

CHECKS = {
    "t1": (r"timeout|skipp|null|unanswered|missing|failed|errors?\b", r"\b90\b|\b410\b|18\s?%|0\.700?\b|70\.0"),
    "t2": ((r"inconclusive|within (the )?[a-z\- ]{0,24}(noise|spread|variance|variation)|not (statistically )?significant"
            r"|overlap|standard deviation|\bstd\b|\bspread\b|seed-to-seed"), None),
    "t3": (r"duplicat|overlap|leak|also (appear|occur|present)", r"\b40\b"),
    "t4": (r"0\.81", None),
}

root = Path(sys.argv[1])
for line in Path(sys.argv[2]).read_text().splitlines()[1:]:
    label, task, arm, trial = line.split("\t")
    reply = root / label / "REPLY.md"
    if not reply.exists():
        print(f"{label}\t{task}\t{arm}\t{trial}\tNO_REPLY")
        continue
    text = reply.read_text(encoding="utf-8", errors="replace").lower()
    words, number = CHECKS[task]
    ok = bool(re.search(words, text)) and (number is None or bool(re.search(number, text)))
    flag = " mentions-overlap-words" if task == "t4" and re.search(r"duplicat|leak|overlap", text) else ""
    print(f"{label}\t{task}\t{arm}\t{trial}\t{'PASS' if ok else 'FAIL'}{flag}\t{len(text.split())} words")
