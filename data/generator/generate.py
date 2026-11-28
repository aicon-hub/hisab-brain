"""Synthetic command generator for the Hisab-only model.
Invented names, amounts and dates only. No real user data, ever.
Output: JSONL, one {"text","lang","label"} per line. Money is integer paise.
Usage: python data/generator/generate.py --seed 1 --n 5000 --out data/train.jsonl [--eval]
"""
import argparse, json, random

CATS = [("food", "ഭക്ഷണം"), ("tea", "ചായ"), ("travel", "യാത്ര"), ("bills", "ബില്ല്"),
        ("groceries", "പലചരക്ക്"), ("fuel", "പെട്രോൾ"), ("rent", "വാടക"), ("medicine", "മരുന്ന്")]
PEOPLE = ["Anu", "Ravi", "Sana", "Joby", "Meera"]
WHEN = [("today", "ഇന്ന്"), ("yesterday", "ഇന്നലെ"), ("this month", "ഈ മാസം"), ("last month", "കഴിഞ്ഞ മാസം")]
SETTINGS = [("dark theme", "ഡാർക്ക് തീം", "theme", "dark"), ("light theme", "ലൈറ്റ് തീം", "theme", "light"),
            ("reduce motion", "ആനിമേഷൻ കുറയ്ക്കുക", "reduce_motion", "on"),
            ("Malayalam", "മലയാളം", "language", "ml")]

# Two template sets: TRAIN and EVAL use different wording on purpose.
T = {
 "train": {
  "add_expense": [("spent {a} on {c}", "{c}ക്ക് {a} രൂപ ചെലവായി"), ("add expense {a} {c}", "{a} രൂപ {c} ചെലവ് ചേർക്കൂ"),
                  ("paid {a} for {c} {w}", "{w} {c}ക്ക് {a} രൂപ കൊടുത്തു")],
  "add_income": [("got {a} salary", "ശമ്പളം {a} രൂപ കിട്ടി"), ("received {a} from {p}", "{p}യിൽ നിന്ന് {a} രൂപ കിട്ടി")],
  "query_spend": [("how much did I spend on {c} {w}", "{w} {c}ക്ക് എത്ര ചെലവായി"), ("{c} total {w}", "{w} {c} ആകെ എത്ര")],
  "query_balance": [("what is my balance", "എന്റെ ബാലൻസ് എത്ര"), ("how much money do I have", "എന്റെ കയ്യിൽ എത്ര പണം ഉണ്ട്")],
  "set_setting": [("turn on {s}", "{s} ഓണാക്കൂ"), ("set {s}", "{s} സെറ്റ് ചെയ്യൂ")],
  "delete_filter": [("delete all {c} entries", "എല്ലാ {c} എൻട്രികളും ഡിലീറ്റ് ചെയ്യൂ"), ("remove {c} entries {w}", "{w} {c} എൻട്രികൾ നീക്കം ചെയ്യൂ")],
  "help": [("what can you do", "നീ എന്തൊക്കെ ചെയ്യും"), ("what is your duty", "നിന്റെ ജോലി എന്താണ്")],
  "out_of_scope": [("tell me a joke", "ഒരു തമാശ പറയൂ"), ("who won the match", "മത്സരം ആരാണ് ജയിച്ചത്"), ("write a poem", "ഒരു കവിത എഴുതൂ")],
 },
 "eval": {
  "add_expense": [("{c} {a} rupees", "{c} {a} രൂപ"), ("bought {c} for {a}", "{a} രൂപയ്ക്ക് {c} വാങ്ങി")],
  "add_income": [("income {a}", "വരുമാനം {a} രൂപ"), ("{p} gave me {a}", "{p} എനിക്ക് {a} രൂപ തന്നു")],
  "query_spend": [("{c} spending {w}?", "{w} {c} ചെലവ്?"), ("total spent on {c} {w}", "{w} {c}ക്ക് ചെലവായ തുക")],
  "query_balance": [("balance please", "ബാലൻസ് പറയൂ"), ("how much is left", "എത്ര ബാക്കി ഉണ്ട്")],
  "set_setting": [("enable {s}", "{s} ഇടൂ"), ("change to {s}", "{s} ആക്കൂ")],
  "delete_filter": [("clear {c} entries", "{c} എൻട്രികൾ ഒഴിവാക്കൂ"), ("wipe all {c}", "{c} എല്ലാം മായ്ക്കൂ")],
  "help": [("help", "സഹായം"), ("what do you do", "നീ എന്ത് ചെയ്യും")],
  "out_of_scope": [("what is the weather", "കാലാവസ്ഥ എങ്ങനെ"), ("translate hello to French", "ഹലോ ഫ്രഞ്ചിൽ പറയൂ")],
 }}

def make(rng, split):
    label = rng.choice(list(T[split]))
    en, ml = rng.choice(T[split][label])
    lang = rng.choice(["en", "ml"])
    tpl = en if lang == "en" else ml
    ci = rng.randrange(len(CATS)); wi = rng.randrange(len(WHEN)); si = rng.randrange(len(SETTINGS))
    idx = 0 if lang == "en" else 1
    rupees = rng.choice([20, 45, 60, 120, 250, 499, 1200, 5000])
    text = tpl.format(a=rupees, c=CATS[ci][idx], w=WHEN[wi][idx], p=rng.choice(PEOPLE), s=SETTINGS[si][idx])
    slots = {}
    if label in ("add_expense", "add_income"): slots["amount_paise"] = rupees * 100
    if label in ("add_expense", "query_spend", "delete_filter"): slots["category"] = CATS[ci][0]
    if label == "set_setting": slots["setting"] = SETTINGS[si][2]; slots["value"] = SETTINGS[si][3]
    return {"text": text, "lang": lang, "label": label, "slots": slots}

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=1); ap.add_argument("--n", type=int, default=5000)
    ap.add_argument("--out", required=True); ap.add_argument("--eval", action="store_true")
    a = ap.parse_args()
    rng = random.Random(a.seed)
    with open(a.out, "w", encoding="utf-8") as f:
        for _ in range(a.n):
            f.write(json.dumps(make(rng, "eval" if a.eval else "train"), ensure_ascii=False) + "\n")
