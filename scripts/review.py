"""Quick terminal reviewer. y = accept, n = reject, e = edit output, q = save & quit."""
import json
from pathlib import Path

P = Path(__file__).parent.parent / "data" / "generated.jsonl"
rows = [json.loads(l) for l in P.read_text(encoding="utf-8").splitlines() if l.strip()]
todo = [r for r in rows if r.get("reviewed") is False]
print(f"{len(todo)} rows to review")
for i, r in enumerate(todo, 1):
    print(f"\n[{i}/{len(todo)}] {r['task']}\n  INSTR : {r['instruction']}\n  INPUT : {r['input']}\n  OUTPUT: {r['output']}")
    c = input("y/n/e/q > ").strip().lower()
    if c == "q":
        break
    if c == "y":
        r["reviewed"] = True
    elif c == "e":
        r["output"] = input("new output: ").replace("\\n", "\n")
        r["reviewed"] = True
    elif c == "n":
        r["reviewed"] = "rejected"
P.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n", encoding="utf-8")
print("saved")
