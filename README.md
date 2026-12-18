<<<<<<< HEAD
# Tenglish-Instruct 🇮🇳
**Instruction data + a QLoRA fine-tune for Telugu–English code-mixed text ("Tenglish")**: Telugu written in English letters, mixed with English, the way people actually type on WhatsApp.
Built for the HackCulture **Adaptive Intelligence Challenge**.

## Why
Most LLMs handle formal English or native-script Telugu, but everyday Tenglish ("Repu leave kavali, ivvu") is underserved. Adapting a small open model to it makes assistants usable for millions of people who type this way.

## What's inside
| Path | What |
|---|---|
| `data/seed_examples.py` | 68 hand-written examples, 6 tasks (translate, QA, rewrite, summarize, classify, reasoning) |
| `data/build_dataset.py` | validate → dedupe → stratified train/val/test → JSONL + CSV |
| `scripts/expand_with_llm.py`, `scripts/review.py` | scale up with an LLM, **human-review before release** |
| `train/train_qlora.py` | QLoRA on Qwen2.5-1.5B-Instruct (free T4) |
| `eval/evaluate.py` | base vs tuned on the held-out test split |
| `demo/app.py` | Gradio demo (HF Space ready) |
| `tenglish_pipeline.ipynb` | one-click Colab/Kaggle notebook |

## Reproduce (about 25 min on a T4)
```bash
pip install -r requirements.txt
python data/build_dataset.py
python train/train_qlora.py --epochs 3 --out outputs/tenglish-lora
python eval/evaluate.py --adapter outputs/tenglish-lora   # writes eval/results/results_table.md
ADAPTER=outputs/tenglish-lora python demo/app.py
```

## Scale the dataset (recommended before submitting)
```bash
export ANTHROPIC_API_KEY=...
python scripts/expand_with_llm.py --per-task 40   # ~240 candidates, all reviewed=False
python scripts/review.py                          # accept / reject / edit by hand
python data/build_dataset.py --include-generated  # only reviewed rows are released
```

## Results
Fill in from `eval/results/results_table.md` after you run evaluation:

| Metric | Base | Tuned | Δ |
|---|---|---|---|
| _run eval/evaluate.py and paste here_ | | | |

## Limitations
Small dataset (v0.1); Tenglish spelling is not standardised; test set is only 12 items so differences are indicative, not statistically strong; not for medical/legal/financial advice.

## License
Data: CC BY 4.0. Code: MIT. Base model: Qwen2.5-1.5B-Instruct (Apache 2.0).
=======
# tenglish-instruct
>>>>>>> ff1c9319eb82df14f6d925a870c99d63543f7487
