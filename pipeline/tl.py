import json
import os
TL = json.load(open(os.path.join(os.getcwd(), "timeline.json")))
TOTAL = TL["total"]
LINES = TL["lines"]

def norm(s):
    return "".join(ch for ch in s.lower() if ch.isalnum())

def w(li, word, which="s"):
    """start (or end) time of the first word in line li that starts with `word`"""
    for x in LINES[li]["words"]:
        if norm(x["w"]).startswith(norm(word)):
            return x[which]
    raise KeyError((li, word))

def lstart(li): return LINES[li]["start"]
def lend(li): return LINES[li]["end"]

# scene boundaries: scene k (1..10) starts a bit before its first line
SCENES = sorted(set(L["scene"] for L in LINES))
BOUND = {}
for k in SCENES:
    first = min(L["start"] for L in LINES if L["scene"] == k)
    BOUND[k] = 0.0 if k == 1 else round(first - 0.12, 3)
BOUND[max(SCENES) + 1] = TOTAL

def scene_range(k):
    return BOUND[k], BOUND[k + 1]
