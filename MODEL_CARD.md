---
license: apache-2.0
base_model: Qwen/Qwen2.5-1.5B-Instruct
library_name: peft
language: [te, en]
tags: [telugu, code-mixed, tenglish, lora, qlora, instruction-tuning]
datasets: [lebakuvasantha1/tenglish-instruct]
---
# Tenglish-Instruct (LoRA adapter for Qwen2.5-1.5B-Instruct)

A LoRA adapter that adapts Qwen2.5-1.5B-Instruct to **Tenglish** (Telugu in English letters mixed with English): translation, Q&A, rewriting, summarisation, classification and everyday reasoning.

## Usage
```python
from transformers import AutoModelForCausalLM, AutoTokenizer
from peft import PeftModel
base = AutoModelForCausalLM.from_pretrained("Qwen/Qwen2.5-1.5B-Instruct", device_map="auto")
model = PeftModel.from_pretrained(base, "LebakuVasantha/tenglish-qwen2.5-1.5b-lora")
tok = AutoTokenizer.from_pretrained("Qwen/Qwen2.5-1.5B-Instruct")
```

## Training
QLoRA (4-bit NF4), r=16, alpha=32, all attention + MLP projections, 3 epochs, lr 2e-4, effective batch 16, loss on responses only. See the GitHub repo for code.

## Evaluation (held-out test split, greedy decoding)
_Paste `eval/results/results_table.md` here after running `eval/evaluate.py`._

## Limitations
Trained on a very small dataset; may hallucinate or mis-spell Telugu words; the test set is tiny. Not for medical, legal or financial advice.
