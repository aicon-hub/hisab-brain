"""Rule-based slot extraction for hisab-brain, stdlib only.
Pulls amount (integer paise), category and setting out of a command.
Two passes: exact substring/word first, typo-tolerant fuzzy second.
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

def _cutoff(w): return 1.0 if len(w) <= 3 else (0.8 if len(w) == 4 else 0.72)

def _fuzzy(words, target):
    c = _cutoff(target)
    return any(difflib.SequenceMatcher(None, w, target).ratio() >= c for w in words)

def extract(text):
    t = " " + text.lower() + " "
    words = t.split()
    slots = {}
    m = re.search(r"₹?\s*(\d+)", t)
    if m: slots["amount_paise"] = int(m.group(1)) * 100
    # category: exact first, fuzzy fallback
    for name, forms in CATS.items():
        if any(f in t for f in forms):
            slots["category"] = name; break
    else:
        for name, forms in CATS.items():
            latin = [f for f in forms if f.isascii()]
            if CATS_ML_STEM[name] in t or any(_fuzzy(words, f) for f in latin):
                slots["category"] = name; break
    # setting: exact first, fuzzy fallback
    for label, setting, value in SETTING_FORMS:
        if label in t:
            slots["setting"] = setting; slots["value"] = value; break
    else:
        for key, setting, value in SETTING_KEYS:
            if _fuzzy(words, key):
                slots["setting"] = setting; slots["value"] = value; break
        else:
            for stem, setting, value in SETTING_ML_STEM:
                if stem in t:
                    slots["setting"] = setting; slots["value"] = value; break
    return slots
