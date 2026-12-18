"""QLoRA fine-tune of Qwen2.5-1.5B-Instruct on Tenglish-Instruct. Runs on a free Colab/Kaggle T4.

    python train/train_qlora.py --epochs 3 --out outputs/tenglish-lora
"""
import argparse, json
from pathlib import Path

import torch
from datasets import Dataset
from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training
from transformers import (AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig,
                          DataCollatorForSeq2Seq, Trainer, TrainingArguments)

ROOT = Path(__file__).parent.parent
SYSTEM = "You are a helpful assistant that understands and replies in Tenglish (Telugu in English letters mixed with English)."


def load(split):
    p = ROOT / "data" / "processed" / f"{split}.jsonl"
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]


def to_messages(r):
    return [{"role": "system", "content": SYSTEM},
            {"role": "user", "content": f"{r['instruction']}\n\n{r['input']}"}]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default="Qwen/Qwen2.5-1.5B-Instruct")
    ap.add_argument("--out", default="outputs/tenglish-lora")
    ap.add_argument("--epochs", type=float, default=3)
    ap.add_argument("--lr", type=float, default=2e-4)
    ap.add_argument("--max_len", type=int, default=512)
    ap.add_argument("--no_4bit", action="store_true", help="use bf16/fp16 LoRA instead of QLoRA")
    a = ap.parse_args()

    tok = AutoTokenizer.from_pretrained(a.base)
    if tok.pad_token is None:
        tok.pad_token = tok.eos_token

    def encode(r):
        prompt = tok.apply_chat_template(to_messages(r), tokenize=False, add_generation_prompt=True)
        p_ids = tok(prompt, add_special_tokens=False)["input_ids"]
        o_ids = tok(r["output"] + tok.eos_token, add_special_tokens=False)["input_ids"]
        ids = (p_ids + o_ids)[: a.max_len]
        labels = ([-100] * len(p_ids) + o_ids)[: a.max_len]
        return {"input_ids": ids, "attention_mask": [1] * len(ids), "labels": labels}

    train = Dataset.from_list([encode(r) for r in load("train")])
    val = Dataset.from_list([encode(r) for r in load("validation")])

    kwargs = {}
    if not a.no_4bit:
        kwargs["quantization_config"] = BitsAndBytesConfig(
            load_in_4bit=True, bnb_4bit_quant_type="nf4", bnb_4bit_use_double_quant=True,
            bnb_4bit_compute_dtype=torch.float16)
    model = AutoModelForCausalLM.from_pretrained(a.base, torch_dtype=torch.float16, device_map="auto", **kwargs)
    if not a.no_4bit:
        model = prepare_model_for_kbit_training(model)
    model = get_peft_model(model, LoraConfig(
        r=16, lora_alpha=32, lora_dropout=0.05, task_type="CAUSAL_LM",
        target_modules=["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj"]))
    model.print_trainable_parameters()

    args = TrainingArguments(
        output_dir=a.out, num_train_epochs=a.epochs, learning_rate=a.lr,
        per_device_train_batch_size=4, gradient_accumulation_steps=4,
        warmup_ratio=0.05, lr_scheduler_type="cosine", logging_steps=2,
        eval_strategy="epoch", save_strategy="no", fp16=True, report_to="none",
        optim="paged_adamw_8bit" if not a.no_4bit else "adamw_torch")
    trainer = Trainer(model=model, args=args, train_dataset=train, eval_dataset=val,
                      data_collator=DataCollatorForSeq2Seq(tok, padding=True, label_pad_token_id=-100))
    trainer.train()
    model.save_pretrained(a.out)
    tok.save_pretrained(a.out)
    print("saved adapter to", a.out)


if __name__ == "__main__":
    main()
