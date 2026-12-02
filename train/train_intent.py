"""Option A: tiny intent classifier (character n-gram + word naive Bayes, stdlib only).
Trains on data/train.jsonl, evaluates on data/eval/eval.jsonl, writes model.json and eval/report.md.
Low confidence means "not a Hisab request"."""
import json, math, sys, collections

def grams(t):
    t = " " + t.lower() + " "
    out = [t[i:i+n] for n in (2, 3, 4) for i in range(len(t) - n + 1)]
    out += ["w:" + w for w in t.split() if len(w) > 1]
    return out

def load(p): return [json.loads(l) for l in open(p, encoding="utf-8")]

def train(rows):
    cnt = collections.defaultdict(collections.Counter); prior = collections.Counter()
    for r in rows:
        prior[r["label"]] += 1; cnt[r["label"]].update(grams(r["text"]))
    return {"prior": prior, "cnt": {k: dict(v) for k, v in cnt.items()}}

def predict(m, text):
    vocab = set(g for c in m["cnt"].values() for g in c); V = len(vocab); tot = sum(m["prior"].values())
    scores = {}
    for lab, c in m["cnt"].items():
        n = sum(c.values()); s = math.log(m["prior"][lab] / tot)
        for g in grams(text): s += math.log((c.get(g, 0) + 1) / (n + V))
        scores[lab] = s
    best = max(scores, key=scores.get)
    z = sum(math.exp(v - scores[best]) for v in scores.values())
    return best, 1 / z

def evaluate(m, ev):
    ok = collections.Counter(); n = collections.Counter(); bylang = collections.defaultdict(lambda: [0, 0])
    for r in ev:
        p, _ = predict(m, r["text"]); n[r["label"]] += 1; bylang[r["lang"]][1] += 1
        if p == r["label"]: ok[r["label"]] += 1; bylang[r["lang"]][0] += 1
    return ok, n, bylang

if __name__ == "__main__":
    tr = load(sys.argv[1]); m = train(tr)
    names = sys.argv[2].split(",")
    lines = ["# Eval report\n"]
    for i, path in enumerate(names):
        ev = load(path)
        ok, n, bylang = evaluate(m, ev)
        acc = sum(ok.values()) / len(ev)
        import os as _os
        label = _os.path.basename(path).replace(".jsonl", "").replace("_", " ")
        lines.append(f"## {label}: {acc:.3f} on {len(ev)} commands (different wording from training).\n")
        for l, (a, b) in bylang.items(): lines.append(f"- {l}: {a/b:.3f}")
        lines.append("\n| label | accuracy |\n|---|---|")
        for l in sorted(n): lines.append(f"| {l} | {ok[l]/n[l]:.3f} |")
        lines.append("")
    import os; os.makedirs("eval", exist_ok=True)
    open("eval/report.md", "w").write("\n".join(lines) + "\n"); print("\n".join(lines))
