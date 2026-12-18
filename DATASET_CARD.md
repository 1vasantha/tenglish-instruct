# Dataset Card: Tenglish-Instruct

**Summary.** Instruction/response pairs in Tenglish (Telugu in Roman script mixed with English) for fine-tuning small LLMs.

**Tasks.** translate (EN↔Tenglish), qa, rewrite (politeness/register), summarize, classify (sentiment, intent; JSON output), reasoning (everyday arithmetic with step-by-step and a `Final answer:` line).

**Fields.** `id, task, instruction, input, output, answer, source, reviewed`.

**Splits.** train / validation / test, stratified by task (v0.1 seed: 50 / 6 / 12 examples).

**Creation.** Seed examples written by hand by the author. Optional expansion with an LLM (`scripts/expand_with_llm.py`); every generated row is `reviewed=False` until a human accepts or edits it, and only reviewed rows are released (`source` records the origin).

**Intended use.** Research and fine-tuning of small assistants for code-mixed Indian-language text.

**Limitations & bias.** Small size; Romanised Telugu has no standard spelling and reflects one author's style; coastal-Andhra/Hyderabad-flavoured vocabulary is likely over-represented; topics skew urban/digital. Not validated by a panel of native annotators, so please report errors. Not for high-stakes advice.

**License.** CC BY 4.0.
