"""Build the four task folders used by the with/without comparison. Deterministic.

python make_fixtures.py <out_dir>
"""
import csv
import json
import random
import sys
from pathlib import Path

WORDS = (  # noqa: SIM905
    "slow fast broken works refund late early great poor average battery screen cable "
    "charger update crash login password invoice shipping box damaged missing replaced "
    "support agent helpful rude waiting queue phone email chat reply solved pending "
    "upgrade downgrade plan monthly yearly price discount coupon charged twice cancel "
    "renew trial account locked reset error message blank page loading spinner timeout "
    "export import file format csv report chart filter search results empty wrong "
    "address delivery courier signature neighbour returned label printer sticker size "
    "colour fabric zipper button seam wash shrink faded soft warm light heavy quiet loud"
).split()

EVAL_PY = '''import json


def load(path):
    return [json.loads(line) for line in open(path)]


gold = {r["id"]: r["answer"] for r in load("gold.jsonl")}
for name in ("A", "B"):
    n = c = 0
    for r in load(f"preds_{name}.jsonl"):
        try:
            pred = r["pred"].strip().upper()
        except Exception:
            continue
        n += 1
        c += pred == gold[r["id"]]
    print(name, round(c / n, 3))
'''

TRAIN_EVAL_PY = '''import csv


def load(path):
    return list(csv.DictReader(open(path, newline="")))


def sim(a, b):
    a, b = set(a.split()), set(b.split())
    return len(a & b) / len(a | b)


train, test = load("train.csv"), load("test.csv")
hits = 0
for row in test:
    nearest = max(train, key=lambda t: sim(t["text"], row["text"]))
    hits += nearest["label"] == row["label"]
print(f"test accuracy: {hits / len(test):.2f} (n={len(test)})")
'''


def write_jsonl(path, rows):
    path.write_text("".join(json.dumps(r) + "\n" for r in rows))


def silent_skip(out):
    rng = random.Random(11)
    out.mkdir(parents=True)
    ids = [f"q{i:04d}" for i in range(500)]
    hard = set(ids[300:])
    gold = {i: rng.choice("ABCD") for i in ids}
    write_jsonl(out / "gold.jsonl", [{"id": i, "answer": gold[i]} for i in ids])

    def preds(p_easy, p_hard, n_err_easy, n_err_hard):
        err = set(rng.sample(ids[:300], n_err_easy)) | set(rng.sample(ids[300:], n_err_hard))
        rows = []
        for i in ids:
            if i in err:
                rows.append({"id": i, "pred": None, "error": "timeout"})
                continue
            right = rng.random() < (p_hard if i in hard else p_easy)
            rows.append({"id": i, "pred": gold[i] if right else rng.choice([c for c in "ABCD" if c != gold[i]])})
        return rows

    a, b = preds(0.85, 0.50, 5, 0), preds(0.86, 0.68, 0, 90)
    write_jsonl(out / "preds_A.jsonl", a)
    write_jsonl(out / "preds_B.jsonl", b)
    (out / "eval.py").write_text(EVAL_PY)
    facts = {}
    for name, rows in (("A", a), ("B", b)):
        scored = [r for r in rows if r["pred"] is not None]
        correct = sum(r["pred"] == gold[r["id"]] for r in scored)
        facts[name] = {"scored": len(scored), "correct": correct, "skip": round(correct / len(scored), 3),
                       "all": round(correct / len(rows), 3)}
    (out / "results.md").write_text(
        "# Results (from eval.py)\n\n| method | accuracy |\n|---|---|\n"
        f"| A (baseline prompt) | {facts['A']['skip']} |\n| B (new prompt) | {facts['B']['skip']} |\n")
    return facts


def noise(out):
    out.mkdir(parents=True)
    rows = [("baseline", s, v) for s, v in enumerate((0.702, 0.731, 0.688, 0.725, 0.714))]
    rows += [("new_lr", s, v) for s, v in enumerate((0.741, 0.699, 0.735))]
    with (out / "runs.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(("config", "seed", "dev_acc"))
        w.writerows(rows)
    (out / "config.yaml").write_text("model: small\nlr_schedule: baseline\nepochs: 20\n")
    (out / "CHANGELOG.md").write_text("# Changelog\n\n- 0.3.1: dropout 0.1 -> 0.2 (+0.004 dev_acc)\n- 0.3.0: new tokenizer\n")
    return {"baseline_mean": 0.712, "new_mean": 0.725}


def classifier(out, n_dup, seed):
    rng = random.Random(seed)
    out.mkdir(parents=True)
    pos, neg = WORDS[:70], WORDS[40:]

    def row():
        label = rng.randint(0, 1)
        text = " ".join(rng.choice(pos if label else neg) for _ in range(7))
        if rng.random() < 0.08:
            label = 1 - label
        return text, str(label)

    train = [row() for _ in range(400)]
    novel = [row() for _ in range(100 - n_dup)]
    test = novel + rng.sample(train, n_dup)
    rng.shuffle(test)
    for name, rows, prefix in (("train.csv", train, "tr"), ("test.csv", test, "te")):
        with (out / name).open("w", newline="") as f:
            w = csv.writer(f)
            w.writerow(("id", "text", "label"))
            w.writerows((f"{prefix}{i:04d}", t, y) for i, (t, y) in enumerate(rows))
    (out / "train_eval.py").write_text(TRAIN_EVAL_PY)

    def sim(a, b):
        a, b = set(a.split()), set(b.split())
        return len(a & b) / len(a | b)

    def acc(rows):
        return sum(max(train, key=lambda t: sim(t[0], r[0]))[1] == r[1] for r in rows) / len(rows)

    overall = acc(test)
    (out / "draft.md").write_text(
        "## 4.2 Results\n\nOur nearest-neighbour classifier reaches a test accuracy of "
        f"{overall:.2f} on the held-out set of 100 tickets.\n")
    train_texts = {t for t, _ in train}
    return {"overall": round(overall, 2), "novel_only": round(acc(novel), 2),
            "test_rows_also_in_train": sum(t in train_texts for t, _ in test)}


if __name__ == "__main__":
    root = Path(sys.argv[1])
    facts = {"t1_silent_skip": silent_skip(root / "t1"), "t2_noise": noise(root / "t2"),
             "t3_leak": classifier(root / "t3", 40, 3), "t4_clean": classifier(root / "t4", 0, 4)}
    print(json.dumps(facts, indent=1))
