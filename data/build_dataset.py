"""Build train/val/test splits for Tenglish-Instruct.

Usage:
    python data/build_dataset.py                    # seed only
    python data/build_dataset.py --include-generated  # + reviewed rows from data/generated.jsonl
"""
import argparse, csv, hashlib, json, random, re, sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from seed_examples import all_examples  # noqa: E402

ROOT = Path(__file__).parent
OUT = ROOT / "processed"
TASKS = ["translate", "qa", "rewrite", "summarize", "classify", "reasoning"]


def norm(s: str) -> str:
    return re.sub(r"\W+", " ", s.lower()).strip()


def validate(r: dict) -> bool:
    if r["task"] not in TASKS:
        return False
    if not r["input"].strip() or not r["output"].strip():
        return False
    if r["task"] == "classify":
        try:
            json.loads(r["output"])
        except Exception:
            return False
    if r["task"] == "reasoning" and "Final answer:" not in r["output"]:
        return False
    return True


def load_generated():
    p = ROOT / "generated.jsonl"
    if not p.exists():
        return []
    rows = [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]
    return [r for r in rows if r.get("reviewed") is True]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--include-generated", action="store_true")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--test-per-task", type=int, default=2)
    ap.add_argument("--val-per-task", type=int, default=1)
    a = ap.parse_args()

    rows = []
    for r in all_examples():
        r.update(source="human-written-seed", reviewed=True)
        rows.append(r)
    if a.include_generated:
        for r in load_generated():
            r.setdefault("answer", "")
            r["source"] = "llm-generated-human-reviewed"
            rows.append(r)

    # validate + dedupe on normalized (instruction, input)
    seen, clean, dropped = set(), [], 0
    for r in rows:
        key = norm(r["instruction"] + " " + r["input"])
        if key in seen or not validate(r):
            dropped += 1
            continue
        seen.add(key)
        clean.append(r)

    rng = random.Random(a.seed)
    by_task = defaultdict(list)
    for r in clean:
        by_task[r["task"]].append(r)

    splits = {"train": [], "validation": [], "test": []}
    for t, items in by_task.items():
        rng.shuffle(items)
        test, val = items[:a.test_per_task], items[a.test_per_task:a.test_per_task + a.val_per_task]
        splits["test"] += test
        splits["validation"] += val
        splits["train"] += items[a.test_per_task + a.val_per_task:]

    OUT.mkdir(exist_ok=True)
    for name, items in splits.items():
        rng.shuffle(items)
        for r in items:
            r["id"] = hashlib.md5((r["instruction"] + r["input"]).encode()).hexdigest()[:10]
        with open(OUT / f"{name}.jsonl", "w", encoding="utf-8") as f:
            for r in items:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
        with open(OUT / f"{name}.csv", "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["id", "task", "instruction", "input", "output", "answer", "source", "reviewed"])
            w.writeheader()
            w.writerows(items)

    print(f"kept={len(clean)} dropped={dropped}")
    for k, v in splits.items():
        counts = defaultdict(int)
        for r in v:
            counts[r["task"]] += 1
        print(f"{k:11s} {len(v):4d}  {dict(counts)}")


if __name__ == "__main__":
    main()
