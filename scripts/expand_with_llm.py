"""Expand the seed set with an LLM (few-shot), marking every row reviewed=False.

    export ANTHROPIC_API_KEY=...
    python scripts/expand_with_llm.py --per-task 40
    python scripts/review.py            # accept/reject rows by hand (aim for >= 20%)
    python data/build_dataset.py --include-generated

Only rows with reviewed=True ever enter the released dataset.
"""
import argparse, json, os, random, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "data"))
from seed_examples import all_examples  # noqa: E402

try:
    import anthropic
except ImportError:
    sys.exit("pip install anthropic")

MODEL = os.environ.get("EXPAND_MODEL", "claude-sonnet-5-5")
TOPICS = ["college life", "banking and UPI", "travel and trains", "cooking and food", "festivals", "health basics",
          "shopping and delivery", "office and work", "farming and weather", "mobile and internet", "cricket and movies",
          "household budgeting", "government forms and documents"]

SYSTEM = ("You write training data for a Telugu-English code-mixed (Tenglish) assistant. Tenglish = Telugu written in "
          "English letters mixed with English words, as people type on WhatsApp. Be natural, accurate and safe. "
          "No medical/legal certainty; suggest professionals when needed. Return ONLY a JSON list.")


def make_prompt(task, shots, n, topics):
    ex = json.dumps([{k: s[k] for k in ("instruction", "input", "output", "answer")} for s in shots], ensure_ascii=False, indent=1)
    return (f"Task type: {task}\nTopics to cover: {', '.join(topics)}\n\nExamples:\n{ex}\n\n"
            f"Write {n} NEW, different examples of the same task type, same keys and the same instruction wording style. "
            "For classify, output must be the same JSON-string format as the examples. For reasoning, outputs must be "
            "correct arithmetic and end with 'Final answer: ...'; `answer` is the bare value. Return a JSON list only.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--per-task", type=int, default=40)
    ap.add_argument("--batch", type=int, default=10)
    ap.add_argument("--out", default=str(Path(__file__).parent.parent / "data" / "generated.jsonl"))
    a = ap.parse_args()

    client = anthropic.Anthropic()
    seeds = {}
    for r in all_examples():
        seeds.setdefault(r["task"], []).append(r)

    with open(a.out, "a", encoding="utf-8") as f:
        for task, items in seeds.items():
            made = 0
            while made < a.per_task:
                shots = random.sample(items, min(4, len(items)))
                topics = random.sample(TOPICS, 3)
                resp = client.messages.create(model=MODEL, max_tokens=4000, system=SYSTEM,
                                              messages=[{"role": "user", "content": make_prompt(task, shots, a.batch, topics)}])
                text = "".join(b.text for b in resp.content if b.type == "text").strip()
                text = text.removeprefix("```json").removesuffix("```").strip()
                try:
                    rows = json.loads(text)
                except json.JSONDecodeError:
                    continue
                for r in rows:
                    r.update(task=task, reviewed=False, source="llm-generated")
                    r.setdefault("answer", "")
                    f.write(json.dumps(r, ensure_ascii=False) + "\n")
                    made += 1
            print(task, made)


if __name__ == "__main__":
    main()
