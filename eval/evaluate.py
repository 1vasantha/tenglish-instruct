"""Compare base vs LoRA-tuned model on the held-out test split.

    python eval/evaluate.py --adapter outputs/tenglish-lora

Metrics
  classify / reasoning : exact match on the gold `answer`
  others               : chrF (sacrebleu) against the reference
  all                  : JSON-valid rate for classify, Latin-script rate (replies in Roman script, not Telugu script)
"""
import argparse, json, re
from collections import defaultdict
from pathlib import Path

import torch
from peft import PeftModel
from sacrebleu.metrics import CHRF
from transformers import AutoModelForCausalLM, AutoTokenizer

ROOT = Path(__file__).parent.parent
SYSTEM = "You are a helpful assistant that understands and replies in Tenglish (Telugu in English letters mixed with English)."
chrf = CHRF()


def load_test():
    p = ROOT / "data" / "processed" / "test.jsonl"
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]


@torch.no_grad()
def generate(model, tok, r, max_new=256):
    msgs = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": f"{r['instruction']}\n\n{r['input']}"}]
    ids = tok.apply_chat_template(msgs, add_generation_prompt=True, return_tensors="pt").to(model.device)
    out = model.generate(ids, max_new_tokens=max_new, do_sample=False, pad_token_id=tok.eos_token_id)
    return tok.decode(out[0][ids.shape[1]:], skip_special_tokens=True).strip()


def score(r, pred):
    if r["task"] == "classify":
        try:
            v = list(json.loads(re.search(r"\{.*\}", pred, re.S).group(0)).values())[0]
            return float(str(v).strip().lower() == r["answer"])
        except Exception:
            return 0.0
    if r["task"] == "reasoning":
        m = re.findall(r"final answer:\s*(.*)", pred, re.I)
        return float(bool(m) and r["answer"] in m[-1].replace(",", ""))
    return chrf.sentence_score(pred, [r["output"]]).score / 100


def latin_rate(pred):
    return float(not re.search(r"[\u0C00-\u0C7F]", pred))  # no Telugu-script characters


def run(model, tok, rows):
    per, valid, latin, preds = defaultdict(list), [], [], []
    for r in rows:
        p = generate(model, tok, r)
        preds.append({"id": r["id"], "task": r["task"], "input": r["input"], "ref": r["output"], "pred": p})
        per[r["task"]].append(score(r, p))
        latin.append(latin_rate(p))
        if r["task"] == "classify":
            try:
                json.loads(re.search(r"\{.*\}", p, re.S).group(0)); valid.append(1.0)
            except Exception:
                valid.append(0.0)
    summary = {t: sum(v) / len(v) for t, v in per.items()}
    summary["json_valid_rate"] = sum(valid) / max(1, len(valid))
    summary["roman_script_rate"] = sum(latin) / len(latin)
    summary["macro_avg"] = sum(summary[t] for t in per) / len(per)
    return summary, preds


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default="Qwen/Qwen2.5-1.5B-Instruct")
    ap.add_argument("--adapter", default="outputs/tenglish-lora")
    ap.add_argument("--out", default="eval/results")
    a = ap.parse_args()

    rows = load_test()
    tok = AutoTokenizer.from_pretrained(a.base)
    base = AutoModelForCausalLM.from_pretrained(a.base, torch_dtype=torch.float16, device_map="auto")
    base_sum, base_preds = run(base, tok, rows)
    tuned = PeftModel.from_pretrained(base, a.adapter)
    tuned_sum, tuned_preds = run(tuned, tok, rows)

    out = ROOT / a.out
    out.mkdir(parents=True, exist_ok=True)
    (out / "summary.json").write_text(json.dumps({"base": base_sum, "tuned": tuned_sum}, indent=2))
    (out / "predictions.json").write_text(json.dumps({"base": base_preds, "tuned": tuned_preds}, ensure_ascii=False, indent=2))

    keys = [k for k in base_sum if k != "macro_avg"] + ["macro_avg"]
    lines = ["| Metric | Base | Tuned | Δ |", "|---|---|---|---|"]
    for k in keys:
        lines.append(f"| {k} | {base_sum[k]:.3f} | {tuned_sum[k]:.3f} | {tuned_sum[k]-base_sum[k]:+.3f} |")
    (out / "results_table.md").write_text("\n".join(lines))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
