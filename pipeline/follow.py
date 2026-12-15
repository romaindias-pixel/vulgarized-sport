"""Follow call-to-action (right after the hook) and thank-you line for the newest followers (end of the video).

The followers come from followers.json at the repository root (the owner fills it from the Instagram / TikTok app:
the platforms' APIs do not give follower names). Format:
  {"updated": "2026-12-15", "tiktok": [{"handle": "name", "say": "Name"}], "instagram": [...]}
"say" is how the voice pronounces the handle (optional: derived from the handle when missing).
"""
import json, os, re

# spoken right after the hook question (make_voice.py adds it to line 0 automatically)
CTA = "Follow us for more crazy sports stories!"
CTA_FR = "Abonne-toi pour plus d'histoires de sport folles !"


def _find(name="followers.json"):
    d = os.getcwd()
    for _ in range(6):
        p = os.path.join(d, name)
        if os.path.exists(p): return p
        d = os.path.dirname(d)
    p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), name)
    return p if os.path.exists(p) else None


def load():
    """{"tiktok": [...], "instagram": [...]} with at most the 3 newest followers per platform."""
    p = _find()
    data = json.load(open(p)) if p else {}
    out = {}
    for plat in ("tiktok", "instagram"):
        items = []
        for x in (data.get(plat) or [])[:3]:
            if isinstance(x, str): x = {"handle": x}
            h = x["handle"].lstrip("@").strip()
            if h: items.append({"handle": h, "say": x.get("say") or say_of(h)})
        out[plat] = items
    return out


def say_of(handle):
    s = re.sub(r"[\d_.]+", " ", handle).strip()
    return " ".join(p.capitalize() for p in s.split()) or handle


def _names(items, end):
    toks = []
    for i, x in enumerate(items):
        last = i == len(items) - 1
        p = end if last else ("" if i == len(items) - 2 else ",")
        toks.append("{@%s%s|%s%s}" % (x["handle"], p, x["say"], p))
        if i == len(items) - 2: toks.append("and")
    return " ".join(toks)


def thanks_line(scene=7):
    """Last voice line: thanks the newest followers by name (or everybody when followers.json is empty)."""
    f = load()
    tk, ig = f["tiktok"], f["instagram"]
    if not tk and not ig:
        return (scene, "Big thanks to all our new followers on TikTok and Instagram!",
                "Merci à tous nos nouveaux abonnés sur TikTok et Instagram !")
    fr = lambda items: ", ".join("@" + x["handle"] for x in items[:-1]) + (" et " if len(items) > 1 else "") + "@" + items[-1]["handle"]
    if tk and ig:
        return (scene, "Big thanks to our newest followers! On TikTok: " + _names(tk, "…") + " and on Instagram: " + _names(ig, "!"),
                "Merci à nos derniers abonnés ! Sur TikTok : " + fr(tk) + ", et sur Instagram : " + fr(ig) + " !")
    items, plat = (tk, "TikTok") if tk else (ig, "Instagram")
    return (scene, "Big thanks to our newest followers on " + plat + ": " + _names(items, "!"),
            "Merci à nos derniers abonnés sur " + plat + " : " + fr(items) + " !")
