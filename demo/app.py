"""Gradio demo. For a Hugging Face Space, set ADAPTER to your HF model id (e.g. 'yourname/tenglish-qwen2.5-1.5b-lora')."""
import os

import gradio as gr
import torch
from peft import PeftModel
from transformers import AutoModelForCausalLM, AutoTokenizer

BASE = "Qwen/Qwen2.5-1.5B-Instruct"
ADAPTER = os.environ.get("ADAPTER", "outputs/tenglish-lora")
SYSTEM = "You are a helpful assistant that understands and replies in Tenglish (Telugu in English letters mixed with English)."

tok = AutoTokenizer.from_pretrained(BASE)
model = AutoModelForCausalLM.from_pretrained(BASE, torch_dtype=torch.float32 if not torch.cuda.is_available() else torch.float16, device_map="auto")
model = PeftModel.from_pretrained(model, ADAPTER).eval()

TASKS = {
    "Translate English → Tenglish": "Translate this English sentence into natural Tenglish (Telugu written in English letters, mixed with English words).",
    "Translate Tenglish → English": "Translate this Tenglish sentence into plain English.",
    "Ask a question (Tenglish)": "Answer this question in simple Tenglish.",
    "Make it polite": "Rewrite this Tenglish message so that it sounds polite and respectful.",
    "Summarize": "Summarize this Tenglish paragraph in 1-2 short Tenglish sentences.",
}


def respond(task, text):
    msgs = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": f"{TASKS[task]}\n\n{text}"}]
    ids = tok.apply_chat_template(msgs, add_generation_prompt=True, return_tensors="pt").to(model.device)
    with torch.no_grad():
        out = model.generate(ids, max_new_tokens=256, do_sample=False, pad_token_id=tok.eos_token_id)
    return tok.decode(out[0][ids.shape[1]:], skip_special_tokens=True)


demo = gr.Interface(
    fn=respond,
    inputs=[gr.Dropdown(list(TASKS), value="Ask a question (Tenglish)", label="Task"), gr.Textbox(lines=4, label="Your text")],
    outputs=gr.Textbox(lines=6, label="Tenglish assistant"),
    title="Tenglish-Instruct 🇮🇳",
    description="Qwen2.5-1.5B fine-tuned for Telugu-English code-mixed text. Research demo; may make mistakes.",
    examples=[["Ask a question (Tenglish)", "UPI ante enti? Simple ga cheppu."],
              ["Translate English → Tenglish", "Please send me the report by evening."],
              ["Make it polite", "Repu leave kavali, ivvu."]],
)

if __name__ == "__main__":
    demo.launch()
