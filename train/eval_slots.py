"""Slot extraction accuracy on held-out sets. Appends to eval/report.md.
Usage: python train/eval_slots.py data/eval/eval.jsonl[,more.jsonl...]"""
import json, sys, os
from slot_extract import extract

lines = ["\n# Slot extraction\n"]
for path in sys.argv[1].split(","):
    rows = [json.loads(l) for l in open(path, encoding="utf-8")]
    gold_rows = [r for r in rows if r.get("slots")]
    if not gold_rows: continue
    key_ok = {}; key_n = {}
    for r in gold_rows:
        got = extract(r["text"])
        for k, v in r["slots"].items():
            key_n[k] = key_n.get(k, 0) + 1
            if got.get(k) == v: key_ok[k] = key_ok.get(k, 0) + 1
    name = os.path.basename(path).replace(".jsonl", "").replace("_", " ")
    lines.append(f"## {name}: slot accuracy on {len(gold_rows)} commands with slots\n")
    lines.append("| slot | accuracy |\n|---|---|")
    for k in sorted(key_n):
        lines.append(f"| {k} | {key_ok.get(k,0)/key_n[k]:.3f} |")
    lines.append("")
with open("eval/report.md", "a", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")
print("\n".join(lines))
