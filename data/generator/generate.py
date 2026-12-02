"""Synthetic command generator for the Hisab-only model.
Invented names, amounts and dates only. No real user data, ever.
Output: JSONL, one {"text","lang","label"} per line. Money is integer paise.
Usage: python data/generator/generate.py --seed 1 --n 5000 --out data/train.jsonl [--eval]

Train and eval templates use different wording on purpose: the eval split
measures generalization to phrasings the trainer never saw. When adding
train templates, do not copy eval template strings.
"""
import argparse, json, random
try:
    from noise import mutate
except ImportError:
    def mutate(rng, text):
        return text

CATS = [("food", "ഭക്ഷണം"), ("tea", "ചായ"), ("travel", "യാത്ര"), ("bills", "ബില്ല്"),
        ("groceries", "പലചരക്ക്"), ("fuel", "പെട്രോൾ"), ("rent", "വാടക"), ("medicine", "മരുന്ന്")]
PEOPLE = ["Anu", "Ravi", "Sana", "Joby", "Meera"]
WHEN = [("today", "ഇന്ന്"), ("yesterday", "ഇന്നലെ"), ("this month", "ഈ മാസം"), ("last month", "കഴിഞ്ഞ മാസം")]
NUMWORDS = {
 "en": {20: "twenty", 45: "forty five", 60: "sixty", 120: "one twenty",
        250: "two fifty", 499: "four ninety nine", 1200: "twelve hundred", 5000: "five thousand"},
 "ml": {20: "ഇരുപത്", 45: "നാൽപ്പത്തിയഞ്ച്", 60: "അറുപത്", 120: "നൂറ്റിയിരുപത്",
        250: "ഇരുനൂറ്റിയമ്പത്", 499: "നാനൂറ്റി തൊണ്ണൂറ്റിയൊമ്പത്", 1200: "ആയിരത്തിയിരുനൂറ്", 5000: "അയ്യായിരം"},
}
SETTINGS = [("dark theme", "ഡാർക്ക് തീം", "theme", "dark"), ("light theme", "ലൈറ്റ് തീം", "theme", "light"),
            ("reduce motion", "ആനിമേഷൻ കുറയ്ക്കുക", "reduce_motion", "on"),
            ("Malayalam", "മലയാളം", "language", "ml")]

# Two template sets: TRAIN and EVAL use different wording on purpose.
T = {
 "train": {
  "add_expense": [("spent {a} on {c}", "{c}ക്ക് {a} രൂപ ചെലവായി"), ("add expense {a} {c}", "{a} രൂപ {c} ചെലവ് ചേർക്കൂ"),
                  ("paid {a} for {c} {w}", "{w} {c}ക്ക് {a} രൂപ കൊടുത്തു"),
                  ("add {a} for {c}", "{c}വിന് {a} രൂപ"),
                  ("spent {a} rs on {c} {w}", "{w} {c}യിൽ {a} രൂപ പോയി"),
                  ("{a} on {c}", "{c} {a} ചെലവ് കുറിക്കൂ"),
                  ("record expense {a} {c}", "ചെലവ് രേഖപ്പെടുത്തൂ {a} {c}"),
                  ("{c}kku {a} roopa", "{a} roopa {c} chelavu"),
                  ("{c} cost {a}", "{a} രൂപ നഷ്ടമായി"),
                  ("spent {a} more on {c}", "{c}യ്ക്ക് വീണ്ടും {a} രൂപ പോയി"),
                  ("that {c} set me back {a}", "{c}വേണ്ടി {a} രൂപ പോയി"),
                  ("money went for {c}", "{c}യിൽ {a} രൂപ ചെലവാക്കി"),
                  ("{a} went to {c}", "{c}യ്ക്കായി {a} രൂപ ചെലവ്")],
  "add_income": [("got {a} salary", "ശമ്പളം {a} രൂപ കിട്ടി"), ("received {a} from {p}", "{p}യിൽ നിന്ന് {a} രൂപ കിട്ടി"),
                 ("income of {a}", "വരുമാനം കിട്ടി {a} രൂപ"),
                 ("salary came {a}", "ശമ്പളം വന്നു {a} രൂപ"),
                 ("add income {a}", "{a} രൂപ വരവ് ചേർക്കൂ"),
                 ("{p} sent me {a}", "{p} {a} രൂപ അയച്ചു"),
                 ("salary {a} kitti", "income {a} roopa vannu"),
                  ("{a} received {w}", "{w} {a} രൂപ ലഭിച്ചു"),
                  ("credit of {a}", "ക്രെഡിറ്റ് {a} രൂപ"),
                  ("{a} credited", "{a} രൂപ ക്രെഡിറ്റ് ആയി")],
  "query_spend": [("how much did I spend on {c} {w}", "{w} {c}ക്ക് എത്ര ചെലവായി"), ("{c} total {w}", "{w} {c} ആകെ എത്ര"),
                  ("spending on {c}", "{c} ചെലവ് {w} എത്ര"),
                  ("show {c} expenses", "{c} ചെലവുകൾ കാണിക്കൂ"),
                  ("{c} expense {w}", "{w} {c}യിൽ എത്ര പോയി"),
                  ("how much on {c}", "{c}യിൽ ചെലവ് എത്ര"),
                  ("{c} ethra chelavu", "{w} {c} aake ethra"),
                  ("expenses on {c}", "{c} ഖർച്ച് എത്ര"),
                  ("{c} expenses", "{c} ചെലവ് കാണൂ"),
                  ("what did {c} cost {w}", "{w} {c}യ്ക്ക് പോയ തുക"),
                  ("how much for {c} {w}", "{c}വേണ്ടി {w} എത്ര ചെലവായി"),
                  ("total expenses {c}", "{c}യുടെ ചെലവുകൾ ആകെ")],
  "query_balance": [("what is my balance", "എന്റെ ബാലൻസ് എത്ര"), ("how much money do I have", "എന്റെ കയ്യിൽ എത്ര പണം ഉണ്ട്"),
                    ("my balance", "ബാലൻസ് കാണിക്കൂ"),
                    ("check balance", "ബാലൻസ് നോക്കൂ"),
                    ("money in hand", "കയ്യിലുള്ള തുക"),
                    ("balance ethra", "balance kanikku"),
                  ("how much remains", "എത്ര ശേഷിക്കുന്നു"),
                  ("what is left", "ബാക്കി എത്ര രൂപ"),
                  ("remaining money", "ശേഷിക്കുന്ന പണം"),
                  ("how much do I have now", "എന്റെ പക്കൽ എത്ര രൂപ ഉണ്ട്"),
                  ("check my money", "എന്റെ തുക എത്ര"),
                  ("cash available", "കാഷ് എത്ര ഉണ്ട്"),
                  ("total money", "ആകെ തുക എത്ര")],
  "set_setting": [("turn on {s}", "{s} ഓണാക്കൂ"), ("set {s}", "{s} സെറ്റ് ചെയ്യൂ"),
                  ("switch on {s}", "{s} മാറ്റൂ"),
                  ("make it {s}", "{s} ഓൺ ചെയ്യൂ"),
                  ("{s} on cheyyu", "{s} set cheyyu"),
                  ("make {s} active", "{s} സജ്ജമാക്കൂ"),
                  ("start using {s}", "{s} ഉപയോഗിച്ച് തുടങ്ങൂ"),
                  ("open {s} mode", "{s} മോഡ് തുറക്കൂ"),
                  ("i need {s}", "എനിക്ക് {s} വേണം"),
                  ("apply {s}", "{s} പ്രയോഗിക്കൂ")],
  "delete_filter": [("delete all {c} entries", "എല്ലാ {c} എൻട്രികളും ഡിലീറ്റ് ചെയ്യൂ"), ("remove {c} entries {w}", "{w} {c} എൻട്രികൾ നീക്കം ചെയ്യൂ"),
                    ("erase {c}", "{c} കളയൂ"),
                    ("delete {c}", "{c} എൻട്രി ഡിലീറ്റ് ചെയ്യൂ"),
                    ("{c} entries delete cheyyu", "{c} ellam delete cheyyu"),
                  ("forget all {c}", "{c} മറന്ന് കളയൂ"),
                  ("drop {c} entries", "{c} എൻട്രി ഡ്രോപ്പ് ചെയ്യൂ"),
                  ("remove all {c} records", "{c} രേഖകൾ ഡിലീറ്റ് ചെയ്യൂ"),
                  ("wipe {c} entries", "{c}യിലെ എല്ലാം മായ്ക്ക് കളയൂ"),
                  ("forget the {c} ones", "{c} മറന്നേക്കൂ"),
                  ("clear all {c}", "{c} ക്ലിയർ ചെയ്യൂ")],
  "help": [("what can you do", "നീ എന്തൊക്കെ ചെയ്യും"), ("what is your duty", "നിന്റെ ജോലി എന്താണ്"),
           ("help me", "സഹായം വേണം"),
           ("i need help", "സഹായം ചെയ്യൂ"),
           ("show commands", "കമാൻഡുകൾ കാണിക്കൂ"),
           ("how do I use this", "ഇത് ഉപയോഗം എന്ത്"),
           ("help cheyyu", "sahayam venam"),
                  ("show me the options", "ഓപ്ഷൻസ് കാണിക്കൂ"),
                  ("i need guidance", "വഴി കാണിച്ച് തരൂ"),
                  ("guide", "ഗൈഡ് തരൂ"),
                  ("how to use", "ഉപയോഗിക്കാൻ പറയൂ"),
                  ("show help", "സഹായം കാണിക്കൂ"),
                  ("assist me", "എന്നെ സഹായിക്കൂ"),
                  ("what are your skills", "നീ എന്ത് ചെയ്യാനറിയും"),
                  ("how does it work", "ഇതിന്റെ വർക്കിംഗ് എന്താണ്"),
                  ("show me how", "ചെയ്യുന്ന രീതി കാണിക്കൂ"),
                  ("explain the app", "ആപ്പ് മനസ്സിലാക്കിത്തരൂ")],
  "out_of_scope": [("tell me a joke", "ഒരു തമാശ പറയൂ"), ("who won the match", "മത്സരം ആരാണ് ജയിച്ചത്"), ("write a poem", "ഒരു കവിത എഴുതൂ"),
                   ("what is the time", "സമയം എന്തായി"),
                   ("news today", "വാർത്തകൾ പറയൂ"),
                   ("play a song", "ഒരു പാട്ട് പാടൂ"),
                   ("order food online", "ടാക്സി വിളിക്കൂ"),
                   ("weather outside", "കാലാവസ്ഥ പറയൂ"),
                   ("will it rain", "മഴ വരുമോ"),
                   ("translate good morning", "ഇംഗ്ലീഷിൽ മാറ്റൂ"),
                   ("cricket score", "വാർത്ത കാണിക്കൂ"),
                   ("joke para", "song play cheyyu"),
                  ("i feel sad", "എനിക്ക് വിഷമം തോന്നുന്നു"),
                  ("i am tired", "എനിക്ക് ക്ഷീണം ഉണ്ട്"),
                  ("calculate 5 plus 5", "ഗണിതം ചെയ്ത് തരൂ"),
                  ("what is 10 plus 5", "രണ്ട് കൂടി മൂന്ന് എത്ര"),
                  ("book tickets", "ട്രെയിൻ ടിക്കറ്റ് എടുക്കൂ"),
                  ("movie time", "സിനിമ സമയം എത്ര"),
                  ("call my mother", "അച്ഛനെ വിളിക്കൂ"),
                  ("clean the room", "മുറി അടിച്ച് വാരൂ"),
                  ("cook rice", "ചോറ് വെക്കൂ")],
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
 },
 # Wider second eval: another wording set, kept separate so the seed-99
 # numbers stay comparable across iterations. Do not copy these strings
 # into train templates either.
 "evalwide": {
  "add_expense": [("{c} cost me {a}", "{c}യ്ക്കായി {a} രൂപ മുടക്കി"), ("{a} rs {c}", "{c} കാശ് {a} ചെലവ്"),
                  ("spent {a} in {c}", "{w} {c}യ്ക്ക് {a} രൂപ പോയി")],
  "add_income": [("{a} came in", "{a} രൂപ കയ്യിൽ വന്നു"), ("credit {a}", "{a} രൂപ അക്കൗണ്ടിൽ വന്നു"),
                 ("my salary is {a}", "{w} {a} രൂപ ശമ്പളം കിട്ടി")],
  "query_spend": [("what did I spend on {c}", "{c}യിൽ മുടക്കിയത് എത്ര"), ("expenses for {c}", "{c} ചെലവുകൾ എത്ര വന്നു"),
                  ("{c} how much {w}", "{w} {c} ക് എത്ര പോയി")],
  "query_balance": [("what remains", "ഇനി എത്ര ഉണ്ട്"), ("show my balance", "നിലവിലെ ബാക്കി എത്ര"),
                    ("current balance", "ബാക്കി തുക കാണിക്കൂ")],
  "set_setting": [("i want {s}", "{s} വേണം"), ("activate {s}", "{s} പ്രവർത്തിപ്പിക്കൂ")],
  "delete_filter": [("drop {c} records", "{c} രേഖകൾ നീക്കൂ"), ("forget {c}", "{c} എൻട്രികൾ മായ്ക്കൂ")],
  "help": [("how does this work", "ഇത് എങ്ങനെ വർക്ക് ചെയ്യും"), ("guide me", "ഗൈഡ് ചെയ്യൂ"),
           ("what are the options", "ഓപ്ഷനുകൾ എന്തൊക്കെ")],
  "out_of_scope": [("sing a song", "സിനിമ ടിക്കറ്റ് ബുക്ക് ചെയ്യൂ"), ("book movie tickets", "എനിക്ക് വിഷമം ഉണ്ട്"),
                   ("what is 25 plus 30", "രാവിലെ എന്റെ അമ്മയെ വിളിക്കൂ")],
 }}

# Manglish (Malayalam in Latin script). Train and eval sets differ on purpose.
MG = {
 "train": {
  "add_expense": ["{c} {a} roopa kazhinju", "{a} roopa {c}il poayi", "{c}kk {a} poyi",
                  "{c}yil {a} roopa poyi", "{a} {c}kk koduthu"],
  "add_income": ["{a} roopa kitti", "salary vannu {a}", "{p} {a} ayachu",
                 "enikku {a} roopa vannu", "paisa {a} kitti"],
  "query_spend": ["{c} ethra {w}", "{c} chelavu kanikku", "{w} {c} ethra poyi"],
  "query_balance": ["balance kanikku", "ethra baaki", "kaikayil ethra undu",
                    "mottham ethra", "kayyil ethra roopa", "balance para"],
  "set_setting": ["{s} on akku", "{s} venam"],
  "delete_filter": ["{c} delete cheyyu", "{c} entries neekku", "{c} maykku", "{c} ellam mayakku"],
  "help": ["help venam", "entha cheyyan pattuka", "commands kanikku",
           "enne sahayikkoo", "entha pani cheyyum", "sahayi kaanikku",
           "ningalkku entha pattum", "entha kazhiyum enikku"],
  "out_of_scope": ["pattu paadu", "joke parayuu", "weather engane",
                   "news parayu", "cricket score parayu", "kathha parayu"],
 },
 "eval": {
  "add_expense": ["{c}yil {a} mutakki", "{a} {c} spent"],
  "add_income": ["{a} income vannu", "enikku {a} kitti"],
  "query_spend": ["{c} aake ethra {w}", "{c} ethra chelav ayi"],
  "query_balance": ["baaki ethra", "balance entha"],
  "set_setting": ["{s} ittu", "{s} cheyyu"],
  "delete_filter": ["{c} maykkku", "{c} clear cheyyu"],
  "help": ["sahayam", "ningalkku entha kazhiyum"],
  "out_of_scope": ["cinema ticket book cheyyu", "kalavastha parayu"],
 }}

def make(rng, split):
    mg_split = "eval" if split == "evalmg" else "train"
    label = rng.choice(list(MG[mg_split] if split in ("trainmg", "evalmg") else T[split]))
    if split in ("trainmg", "evalmg"):
        lang = "mg"
        tpl = rng.choice(MG[mg_split][label])
    else:
        en, ml = rng.choice(T[split][label])
        lang = rng.choice(["en", "ml"])
        tpl = en if lang == "en" else ml
    ci = rng.randrange(len(CATS)); wi = rng.randrange(len(WHEN)); si = rng.randrange(len(SETTINGS))
    idx = 0 if lang in ("en", "mg") else 1
    rupees = rng.choice([20, 45, 60, 120, 250, 499, 1200, 5000])
    a_text = NUMWORDS[lang if lang == "ml" else "en"][rupees] if rng.random() < 0.25 else str(rupees)
    text = tpl.format(a=a_text, c=CATS[ci][idx], w=WHEN[wi][idx], p=rng.choice(PEOPLE), s=SETTINGS[si][idx])
    slots = {}
    if label in ("add_expense", "add_income"): slots["amount_paise"] = rupees * 100
    if label in ("add_expense", "query_spend", "delete_filter"): slots["category"] = CATS[ci][0]
    if label == "set_setting": slots["setting"] = SETTINGS[si][2]; slots["value"] = SETTINGS[si][3]
    return {"text": text, "lang": lang, "label": label, "slots": slots}

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=1); ap.add_argument("--n", type=int, default=5000)
    ap.add_argument("--out", required=True); ap.add_argument("--eval", action="store_true")
    ap.add_argument("--evalwide", action="store_true")
    ap.add_argument("--evalmg", action="store_true")
    ap.add_argument("--trainmg", action="store_true")
    ap.add_argument("--noise-frac", type=float, default=0.0,
                    help="fraction of train rows to typo-mutate (data augmentation)")
    ap.add_argument("--noise-passes", type=int, default=1,
                    help="mutation passes per selected train row (heavier corruption)")
    a = ap.parse_args()
    if a.trainmg:
        split = "trainmg"
    elif a.evalmg:
        split = "evalmg"
    else:
        split = "evalwide" if a.evalwide else ("eval" if a.eval else "train")
    rng = random.Random(a.seed)
    with open(a.out, "w", encoding="utf-8") as f:
        for _ in range(a.n):
            row = make(rng, split)
            if split == "train" and a.noise_frac > 0 and rng.random() < a.noise_frac:
                for _ in range(max(1, a.noise_passes)):
                    row["text"] = mutate(rng, row["text"])
            f.write(json.dumps(row, ensure_ascii=False) + "\n")




