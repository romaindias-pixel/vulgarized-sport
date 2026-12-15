import re, json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
from script_data import LINES
try:
    from script_data import EXTRA
except ImportError:
    EXTRA = {}
try:
    from script_data import NO_CTA  # set NO_CTA = True to skip the follow call-to-action after the hook
except ImportError:
    NO_CTA = False
from follow import CTA, CTA_FR

VOICE, SPEED = "af_heart", 1.1
k = Kokoro("models/kokoro-timed.onnx", "models/voices-v1.0.bin")
SR = 24000

def parse(line):
    words = []
    for tok in re.findall(r"\{[^}]*\}|\S+", line):
        if tok.startswith("{"):
            d, s = tok[1:-1].split("|")
            words.append((d, s))
        else:
            words.append((tok, tok))
    return words

def n_groups(spoken):
    ph = k.tokenizer.phonemize(spoken.replace("…", ""), "en-us")
    return len(ph.split())

def synth_segment(words):
    text = " ".join(s for _, s in words)
    audio, sr, tim = k.create_timed(text, VOICE, speed=SPEED, lang="en-us", sentence_pause=0.17, clause_pause=0.06)
    # group phoneme timings into space separated groups
    groups, cur = [], []
    for t in tim:
        if t.phoneme == " ":
            if cur: groups.append(cur); cur = []
        else:
            cur.append(t)
    if cur: groups.append(cur)
    counts = [n_groups(s) for _, s in words]
    out = []
    if sum(counts) == len(groups):
        gi = 0
        for (d, s), c in zip(words, counts):
            g = [p for grp in groups[gi:gi + c] for p in grp]
            gi += c
            speechy = [p for p in g if p.phoneme not in ",.!?…:;"] or g
            out.append({"w": d, "s": speechy[0].start, "e": speechy[-1].end})
    else:
        P = [p for grp in groups for p in grp if p.phoneme not in ",.!?…:;"]
        cs = [max(1, len(k.tokenizer.phonemize(s.replace("…", ""), "en-us").replace(" ", ""))) for _, s in words]
        sc = len(P) / sum(cs); acc = 0.0
        for (d, s), c in zip(words, cs):
            a0 = min(len(P) - 1, int(round(acc))); acc += c * sc
            a1 = min(len(P) - 1, max(a0, int(round(acc)) - 1))
            out.append({"w": d, "s": P[a0].start, "e": P[a1].end})
        print("approx", text)
    return audio, out

timeline, t = [], 0.08
chunks = []
prev_scene = None
for idx, (scene, line, fr) in enumerate(LINES):
    if prev_scene is not None:
        t += 0.30 if scene != prev_scene else 0.14
        t += EXTRA.get(idx, 0)
    prev_scene = scene
    words = parse(line)
    # split at words ending with ellipsis
    segs, cur = [], []
    for w in words:
        cur.append(w)
        if w[0].endswith("…"):
            segs.append(cur); cur = []
    if cur: segs.append(cur)
    line_words, lstart = [], t
    for si, seg in enumerate(segs):
        if si > 0: t += 0.30
        audio, wt = synth_segment(seg)
        chunks.append((t, audio))
        for w in wt:
            line_words.append({"w": w["w"], "s": round(t + w["s"], 3), "e": round(t + w["e"], 3)})
        t += len(audio) / SR
    entry = {"i": idx, "scene": scene, "fr": fr, "start": round(lstart, 3), "end": round(t, 3), "words": line_words}
    if idx == 0 and not NO_CTA:
        # follow call-to-action right after the hook question (same line index, so scenes/sfx indexes do not move)
        t += 0.32
        cs = t
        audio, wt = synth_segment(parse(CTA))
        chunks.append((t, audio))
        for w in wt:
            line_words.append({"w": w["w"], "s": round(t + w["s"], 3), "e": round(t + w["e"], 3)})
        t += len(audio) / SR
        entry["cta"] = {"s": round(cs, 3), "e": round(t, 3), "fr": CTA_FR}
        entry["end"] = round(t, 3)
    timeline.append(entry)

total = t + 1.3
buf = np.zeros(int(total * SR) + SR, dtype=np.float32)
for st, a in chunks:
    i = int(st * SR); buf[i:i + len(a)] += a
buf = buf[: int(total * SR)]
buf = buf / max(1e-6, np.abs(buf).max()) * 0.89
sf.write("audio/voice.wav", buf, SR)
json.dump({"total": round(total, 3), "lines": timeline}, open("timeline.json", "w"), indent=1, ensure_ascii=False)
print("total", total)
for L in timeline:
    print(L["scene"], L["start"], L["end"], " ".join(f"{w['w']}@{w['s']:.2f}" for w in L["words"]))
