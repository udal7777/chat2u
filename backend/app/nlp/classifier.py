import json, os
from pathlib import Path

INTENTS_PATH = Path(__file__).parent / "intents.json"
with open(INTENTS_PATH, "r") as f:
    INTENTS = json.load(f)["intents"]

# Keyword-based simple classifier
KEYWORD_MAP = {}
for it in INTENTS:
    name = it["name"]
    for ex in it.get("examples", []):
        for tok in ex.lower().split():
            if len(tok) > 2:
                KEYWORD_MAP.setdefault(tok, set()).add(name)

def classify_intent(text: str):
    t = text.lower()
    hits = {}
    for tok in t.split():
        if tok in KEYWORD_MAP:
            for intent in KEYWORD_MAP[tok]:
                hits[intent] = hits.get(intent, 0) + 1
    if hits:
        best = max(hits.items(), key=lambda x: x[1])
        return best[0], 0.9
    return "fallback", 0.0
