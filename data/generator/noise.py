"""Robustness eval: mutate held-out commands with seeded typos and format noise.
Reads a JSONL eval file, writes a noisier one with the same labels.
Mutations (seeded): drop a random letter, swap two adjacent letters,
remove spaces, drop punctuation. Each row gets 0-2 mutations.
Usage: python data/generator/noise.py data/eval/eval_wide.jsonl data/eval/eval_noisy.jsonl --seed 5
"""
import json, random, sys, argparse

def mutate(rng, text):
    ops = []
    if len(text) > 6: ops += ["drop", "swap"]
    if " " in text: ops.append("nospace")
    ops.append("nopunct")
    if not ops: return text
    for op in rng.sample(ops, k=rng.randint(1, min(2, len(ops)))):
        if op == "drop" and len(text) > 6:
            i = rng.randrange(1, len(text) - 1)
            text = text[:i] + text[i+1:]
        elif op == "swap" and len(text) > 6:
            i = rng.randrange(1, len(text) - 2)
            text = text[:i] + text[i+1] + text[i] + text[i+2:]
        elif op == "nospace":
            parts = text.split(" ", 1)
            text = parts[0] + parts[1].replace(" ", "") if len(parts) == 2 else text
        elif op == "nopunct":
            text = text.replace("?", "").replace(".", "")
    return text

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("src"); ap.add_argument("out"); ap.add_argument("--seed", type=int, default=5)
    a = ap.parse_args()
    rng = random.Random(a.seed)
    rows = [json.loads(l) for l in open(a.src, encoding="utf-8")]
    with open(a.out, "w", encoding="utf-8") as f:
        for r in rows:
            r["text"] = mutate(rng, r["text"])
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
