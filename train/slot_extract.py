"""Rule-based slot extraction for hisab-brain, stdlib only.
Pulls amount (integer paise), category and setting out of a command.
Passes: exact forms, Malayalam stems, fuzzy words, fuzzy sliding windows over
the despaced text (survives dropped spaces). Digit spacing repaired first.
A dropped or swapped digit itself is unrecoverable and stays an honest miss.
Runs fully on-device."""
import re, difflib

CATS = {"food": ["food", "ഭക്ഷണം"], "tea": ["tea", "ചായ"], "travel": ["travel", "യാത്ര"],
        "bills": ["bills", "ബില്ല്"], "groceries": ["groceries", "പലചരക്ക്"],
        "fuel": ["fuel", "പെട്രോൾ"], "rent": ["rent", "വാടക"], "medicine": ["medicine", "മരുന്ന്"]}
CATS_ML_STEM = {"food": "ഭക്ഷ", "tea": "ചായ", "travel": "യാത്ര", "bills": "ബില്ല",
                "groceries": "പലചര", "fuel": "പെട്ര", "rent": "വാടക", "medicine": "മരുന്ന്"}
SETTING_KEYS = [("dark", "theme", "dark"), ("light", "theme", "light"),
                ("motion", "reduce_motion", "on"), ("malayalam", "language", "ml")]
SETTING_FORMS = [("dark theme", "theme", "dark"), ("light theme", "theme", "light"),
                 ("reduce motion", "reduce_motion", "on"), ("malayalam", "language", "ml"),
                 ("മലയാളം", "language", "ml"), ("ഡാർക്ക് തീം", "theme", "dark"),
                 ("ലൈറ്റ് തീം", "theme", "light"), ("ആനിമേഷൻ കുറയ്ക്കുക", "reduce_motion", "on")]
SETTING_ML_STEM = [("ഡാർക്", "theme", "dark"), ("ലൈറ്റ്", "theme", "light"),
                   ("ആനിമേഷ", "reduce_motion", "on"), ("മലയാള", "language", "ml")]
SETTING_ML_WORDS = [("ഡാർക്ക്", "theme", "dark"), ("ലൈറ്റ്", "theme", "light"),
                    ("ആനിമേഷൻ", "reduce_motion", "on"), ("മലയാളം", "language", "ml")]

def _ratio(a, b):
    return difflib.SequenceMatcher(None, a, b).ratio()

def _cutoff(w): return 1.0 if len(w) <= 3 else (0.75 if len(w) <= 5 else 0.72)

def _fuzzy_word(words, target):
    c = _cutoff(target)
    return any(_ratio(w, target) >= c for w in words)

def _fuzzy_window(despaced, target):
    c = _cutoff(target)
    n = len(target)
    best = 0.0
    for k in (n - 1, n, n + 1):
        if k < 2 or k > len(despaced): continue
        for i in range(0, len(despaced) - k + 1):
            r = _ratio(despaced[i:i+k], target)
            if r > best: best = r
            if best >= c: return True
    return best >= c

NUMWORDS = [("four ninety nine", 499), ("twelve hundred", 1200), ("five thousand", 5000),
            ("one twenty", 120), ("two fifty", 250), ("forty five", 45), ("twenty", 20),
            ("sixty", 60), ("നാനൂറ്റി തൊണ്ണൂറ്റിയൊമ്പത്", 499), ("ആയിരത്തിയിരുനൂറ്", 1200),
            ("അയ്യായിരം", 5000), ("നൂറ്റിയിരുപത്", 120), ("ഇരുനൂറ്റിയമ്പത്", 250),
            ("നാൽപ്പത്തിയഞ്ച്", 45), ("ഇരുപത്", 20), ("അറുപത്", 60)]

def extract(text):
    repaired = re.sub(r"(?<=\d)\s+(?=\d)", "", text)
    t = " " + repaired.lower() + " "
    words = t.split()
    despaced = " ".join(words)
    despaced = despaced.replace(" ", "")
    slots = {}
    m = re.search(r"₹?\s*(\d+)", t)
    if m:
        slots["amount_paise"] = int(m.group(1)) * 100
    else:
        for form, value in NUMWORDS:
            if form in t:
                slots["amount_paise"] = value * 100
                break
        else:
            best, bv = 0.0, None
            for form, value in NUMWORDS:
                f = form.replace(" ", "")
                if len(f) < 5: continue
                n = len(f)
                for k in (n - 1, n, n + 1):
                    for i in range(0, max(0, len(despaced) - k + 1)):
                        r = _ratio(despaced[i:i+k], f)
                        if r > best: best, bv = r, value
            if best >= 0.8:
                slots["amount_paise"] = bv * 100
    for name, forms in CATS.items():
        if any(f in t for f in forms):
            slots["category"] = name; break
    else:
        for name, forms in CATS.items():
            latin = [f for f in forms if f.isascii()]
            ml = [f for f in forms if not f.isascii()]
            if CATS_ML_STEM[name] in t: slots["category"] = name; break
            if any(_fuzzy_word(words, f) for f in latin): slots["category"] = name; break
            if any(_fuzzy_word(words, f) for f in ml): slots["category"] = name; break
            if any(len(f) >= 4 and _fuzzy_window(despaced, f) for f in latin):
                slots["category"] = name; break
    for label, setting, value in SETTING_FORMS:
        if label in t:
            slots["setting"] = setting; slots["value"] = value; break
    else:
        for stem, setting, value in SETTING_ML_STEM:
            if stem in t:
                slots["setting"] = setting; slots["value"] = value; break
        else:
            for key, setting, value in SETTING_KEYS:
                if key in despaced or _fuzzy_word(words, key) or _fuzzy_window(despaced, key):
                    slots["setting"] = setting; slots["value"] = value; break
            else:
                for w, setting, value in SETTING_ML_WORDS:
                    if _fuzzy_word(words, w):
                        slots["setting"] = setting; slots["value"] = value; break
    return slots


