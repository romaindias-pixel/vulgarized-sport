"""Original music + cartoon sound effects, all synthesized here (no samples, no copyright)."""
import numpy as np, soundfile as sf
from scipy.signal import resample_poly, butter, sosfilt
from tl import w, lstart, lend, TOTAL, BOUND

SR = 48000
N = int(TOTAL * SR) + SR
rng = np.random.default_rng(7)

def tt(d): return np.arange(int(d * SR)) / SR
def env_ad(n, a=0.005, d=0.3):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / d)
def hp(x, f): return sosfilt(butter(2, f, "hp", fs=SR, output="sos"), x)
def lp(x, f): return sosfilt(butter(2, f, "lp", fs=SR, output="sos"), x)
def bp(x, lo, hi): return sosfilt(butter(2, [lo, hi], "bp", fs=SR, output="sos"), x)
def tvlp(x, fc):
    a = 1 - np.exp(-2 * np.pi * np.asarray(fc) / SR)
    y = np.zeros_like(x); s1 = 0.0; s2 = 0.0
    for i in range(len(x)):
        s1 += a[i] * (x[i] - s1); s2 += a[i] * (s1 - s2); y[i] = s2
    return y
def put(buf, t0, x, g=1.0):
    i = int(t0 * SR)
    if i < 0: x = x[-i:]; i = 0
    if i >= len(buf): return
    j = min(len(buf), i + len(x))
    buf[i:j] += x[: j - i] * g
def mtof(m): return 440 * 2 ** ((m - 69) / 12)

# ---------------- MUSIC: light marimba/pizz groove, 112 bpm ----------------
BPM = 112; beat = 60 / BPM
music = np.zeros(N); drums = np.zeros(N)
def marimba(f, d=0.5, v=1.0):
    t = tt(d)
    x = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.28) + 0.35 * np.sin(2 * np.pi * f * 3.93 * t) * np.exp(-t / 0.05)
    x += 0.1 * np.sin(2 * np.pi * f * 9.2 * t) * np.exp(-t / 0.012)
    return x * np.minimum(1, t / 0.002) * v
def bass(f, d=0.45, v=1.0):
    t = tt(d)
    x = np.sin(2 * np.pi * f * t) + 0.25 * np.sin(4 * np.pi * f * t)
    return np.tanh(1.6 * x) * np.exp(-t / 0.35) * np.minimum(1, t / 0.006) * v
def shaker(v=1.0):
    n = rng.standard_normal(int(0.07 * SR))
    return hp(n, 6000) * env_ad(len(n), 0.01, 0.025) * v
def kick(v=1.0):
    t = tt(0.25); f = 50 + 90 * np.exp(-t / 0.03)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.12) * v
def clap(v=1.0):
    n = rng.standard_normal(int(0.18 * SR))
    return bp(n, 900, 3000) * env_ad(len(n), 0.002, 0.05) * v

# C  Am  F  G  (midi roots)  ; voicings for arpeggios
prog = [(48, [60, 64, 67, 72]), (45, [57, 60, 64, 69]), (41, [57, 60, 65, 69]), (43, [55, 59, 62, 67])]
arp = [0, 2, 1, 3, 2, 1, 3, 2]  # 8 eighths per bar
melody = [72, None, 76, None, 74, 72, None, 69, 72, None, 69, None, 67, None, None, None,
          69, None, 72, None, 74, None, 72, 69, 67, None, 71, None, 74, None, None, None]
bar = 4 * beat
nbars = int(TOTAL / bar) + 2
for b in range(nbars):
    t0 = b * bar
    root, ch = prog[b % 4]
    for i in range(8):
        put(music, t0 + i * beat / 2, marimba(mtof(ch[arp[i]]), 0.45, 0.55 if i % 2 == 0 else 0.4))
    for i, off in enumerate([0, 1.5, 2, 3.5]):
        put(music, t0 + off * beat, bass(mtof(root + (12 if off == 3.5 else 0)), 0.4, 0.9))
    for i in range(16):
        put(drums, t0 + i * beat / 4, shaker(0.25 if i % 2 else 0.12))
    put(drums, t0, kick(0.5)); put(drums, t0 + 2 * beat, kick(0.45))
    put(drums, t0 + beat, clap(0.18)); put(drums, t0 + 3 * beat, clap(0.18))
    if b >= 2:  # glockenspiel melody comes in after 2 bars
        for i in range(8):
            m = melody[(b % 4) * 8 + i]
            if m:
                t = tt(0.6); f = mtof(m + 12)
                g = (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t / 0.1)) * np.exp(-t / 0.35)
                put(music, t0 + i * beat / 2, g, 0.22)

# ---------------- SFX ----------------
sfx = np.zeros(N)
def pop(f0=500, v=1.0):
    t = tt(0.09); f = f0 + 900 * t / 0.09
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env_ad(len(t), 0.002, 0.03) * v
def whoosh(d=0.35, v=1.0, lo=300, hi=3000):
    n = rng.standard_normal(int(d * SR)); t = tt(d)
    out = np.zeros_like(n); seg = int(0.02 * SR)
    for k in range(0, len(n), seg):
        c = lo + (hi - lo) * np.sin(np.pi * k / len(n))
        out[k:k + seg] = bp(n[k:k + seg + 400], c * 0.7, c * 1.3)[:len(out[k:k + seg])]
    return out * np.sin(np.pi * t / d) ** 2 * v * 1.5
def boing(f0=180, d=0.5, v=1.0):
    t = tt(d); f = f0 * (1 + 0.5 * np.sin(2 * np.pi * 14 * t) * np.exp(-t / 0.2)) * (1 + 0.6 * np.exp(-t / 0.05))
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.22) * v
def slide(f0, f1, d=0.5, v=1.0):
    t = tt(d); f = f0 * (f1 / f0) ** (t / d) * (1 + 0.02 * np.sin(2 * np.pi * 6 * t))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.05 * rng.standard_normal(len(t))
    return x * np.minimum(1, t / 0.03) * np.minimum(1, (d - t) / 0.06) * v
def thud(v=1.0, d=0.5):
    t = tt(d); f = 40 + 70 * np.exp(-t / 0.05)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.18)
    x += lp(rng.standard_normal(len(t)), 900) * np.exp(-t / 0.05) * 0.6
    return np.tanh(2 * x) * v
def ding(f=1320, v=1.0, d=1.2):
    t = tt(d)
    x = sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t / (dd)) for a, r, dd in [(1, 1, 0.6), (0.5, 2.0, 0.3), (0.3, 2.76, 0.18), (0.2, 5.4, 0.08)])
    return x * np.minimum(1, t / 0.002) * v
def buzzer(v=1.0, d=0.45):
    t = tt(d); x = np.sign(np.sin(2 * np.pi * 110 * t)) + 0.5 * np.sign(np.sin(2 * np.pi * 116 * t))
    return lp(x, 2500) * np.minimum(1, t / 0.01) * np.minimum(1, (d - t) / 0.03) * v * 0.5
def beep(f=1000, d=0.12, v=1.0):
    t = tt(d); return np.sign(np.sin(2 * np.pi * f * t)) * 0.4 * np.minimum(1, (d - t) / 0.01) * v
def squish(v=1.0, d=0.35):
    t = tt(d); f = 90 + 60 * np.sin(2 * np.pi * 9 * t) + 120 * (t / d)
    x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.6 + 0.4 * lp(rng.standard_normal(len(t)), 600)
    return lp(x, 1400) * np.sin(np.pi * t / d) * v
def stamp(v=1.0):
    n = rng.standard_normal(int(0.12 * SR))
    return thud(0.9, 0.35) + np.pad(lp(n, 3000) * env_ad(len(n), 0.001, 0.02), (0, int(0.23 * SR))) * 0.8 * v
def squeak(v=1.0, d=0.12, f=2400):
    t = tt(d); fr = f + 500 * np.sin(2 * np.pi * 30 * t)
    return np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.sin(np.pi * t / d) * 0.5 * v
def rewind(d=0.6, v=1.0):
    t = tt(d); f = 300 + 1800 * (t / d) ** 1.5
    x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.3 + 0.3 * hp(rng.standard_normal(len(t)), 3000)
    return lp(x, 5000) * np.sin(np.pi * t / d) * v
def splat(v=1.0):
    n = rng.standard_normal(int(0.4 * SR)); t = tt(0.4)
    return lp(n, 1500) * np.exp(-t / 0.08) * v + thud(0.4, 0.4)[:len(n)] * 0.5
def bell(v=1.0):
    out = np.zeros(int(0.8 * SR))
    for k in range(2):
        x = ding(2600, 1, 0.5) + ding(3410, 0.6, 0.5)
        out[int(k * 0.16 * SR):int(k * 0.16 * SR) + len(x)] += x[: len(out) - int(k * 0.16 * SR)]
    return out * v * 0.5
def tada(v=1.0):
    out = np.zeros(int(1.2 * SR))
    for k, m in enumerate([60, 64, 67, 72]):
        t = tt(1.0 - k * 0.06); f = mtof(m + 12)
        x = (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(4 * np.pi * f * t) + 0.25 * np.sin(6 * np.pi * f * t)) * np.exp(-t / 0.5)
        i = int(k * 0.06 * SR); out[i:i + len(x)] += x * 0.3
    return out * v
def drumroll(d=1.2, v=1.0):
    out = np.zeros(int(d * SR)); k = 0.0
    while k < d - 0.03:
        n = rng.standard_normal(int(0.06 * SR))
        x = bp(n, 1500, 7000) * env_ad(len(n), 0.001, 0.03) * (0.3 + 0.7 * k / d)
        i = int(k * SR); out[i:i + len(x)] += x[: len(out) - i]; k += 0.035
    return out * v
def crash(v=1.0):
    n = rng.standard_normal(int(1.6 * SR)); t = tt(1.6)
    x = hp(n, 3500) * np.exp(-t / 0.5) * 0.7 * v; th = thud(1.0, 0.6) * 0.8 * v
    x[:len(th)] += th
    return x
def stinger(v=1.0):  # "dun dun DUN"
    out = np.zeros(int(2.0 * SR))
    for k, (m, d, st) in enumerate([(50, 0.25, 0.0), (49, 0.25, 0.3), (46, 1.3, 0.6)]):
        t = tt(d); f = mtof(m)
        x = sum(np.sin(2 * np.pi * f * h * t) / h for h in range(1, 7))
        x = lp(x, 1800) * np.minimum(1, t / 0.02) * np.minimum(1, (d - t) / 0.08)
        i = int(st * SR); out[i:i + len(x)] += x * 0.6
    return out * v
def wahwah(v=1.0):
    out = np.zeros(int(1.3 * SR))
    for k, (m, d) in enumerate([(55, 0.32), (54, 0.32), (53, 0.6)]):
        t = tt(d); f = mtof(m) * (1 + 0.012 * np.sin(2 * np.pi * 6 * t) * (k == 2))
        x = sum(np.sin(2 * np.pi * np.cumsum(f * h) / SR) / h for h in range(1, 6))
        x = tvlp(x, 500 + 1400 * np.sin(np.pi * t / d)) * np.minimum(1, t / 0.03) * np.minimum(1, (d - t) / 0.05)
        i = int(k * 0.34 * SR); out[i:i + len(x)] += x * 0.45
    return out * v
def rumble(d=1.5, v=1.0):
    t = tt(d); return lp(rng.standard_normal(len(t)), 160) * np.sin(np.pi * t / d) * 3 * v
def poof(v=1.0):
    n = rng.standard_normal(int(0.25 * SR)); return bp(n, 400, 2500) * env_ad(len(n), 0.005, 0.06) * v
def flaps(d=0.8, v=1.0):
    out = np.zeros(int(d * SR)); k = 0.0
    while k < d - 0.05:
        n = rng.standard_normal(int(0.05 * SR))
        x = bp(n, 300, 1500) * env_ad(len(n), 0.003, 0.015); i = int(k * SR); out[i:i + len(x)] += x; k += 0.07
    return out * v


def slosh(v=1.0, d=0.45):
    t = tt(d); n = lp(rng.standard_normal(len(t)), 900)
    return n * (0.5 + 0.5 * np.sin(2 * np.pi * 7 * t)) * np.sin(np.pi * t / d) * v * 2.5
def crack(v=1.0):
    t = tt(0.25); n = rng.standard_normal(len(t))
    return (hp(n, 1500) * np.exp(-t / 0.02) + np.sin(2 * np.pi * 2200 * t) * np.exp(-t / 0.01) * 0.5) * v
def crowd(d=1.4, v=1.0):
    t = tt(d); n = rng.standard_normal(len(t))
    x = bp(n, 300, 1200) * 0.7 + bp(rng.standard_normal(len(t)), 900, 2500) * 0.3
    return x * np.minimum(1, t / 0.08) * np.exp(-np.maximum(0, t - 0.4) / (d * 0.5)) * v * 2
def heartbeat(v=1.0):
    out = np.zeros(int(0.6 * SR))
    for k in (0, 0.22):
        t = tt(0.15); x = np.sin(2 * np.pi * 55 * t) * np.exp(-t / 0.05); i = int(k * SR); out[i:i + len(x)] += x
    return out * v
def harp(v=1.0):
    out = np.zeros(int(1.6 * SR))
    for k, m in enumerate([72, 76, 79, 84, 88]):
        x = ding(mtof(m), 0.5, 0.8); i = int(k * 0.09 * SR); out[i:i + len(x)] += x[: len(out) - i]
    return out * v

def whistle(v=1.0, d=0.5):
    t = tt(d); f = 2600 * (1 + 0.04 * np.sign(np.sin(2 * np.pi * 28 * t)))
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.minimum(1, t / 0.01) * np.minimum(1, (d - t) / 0.03) * v * 0.5
def splash(v=1.0, d=0.35):
    n = rng.standard_normal(int(d * SR)); t = tt(d)
    return (bp(n, 600, 6000) * np.exp(-t / 0.09) + lp(n, 400) * np.exp(-t / 0.05)) * v
def bubbles(v=1.0, d=0.8):
    out = np.zeros(int(d * SR)); k = 0.0
    while k < d - 0.08:
        t = tt(0.06); f = rng.uniform(500, 1200) * (1 + 3 * t / 0.06)
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.02); i = int(k * SR); out[i:i + len(x)] += x; k += rng.uniform(0.05, 0.14)
    return out * v * 0.5
def crickets(v=1.0, d=1.4):
    out = np.zeros(int(d * SR)); k = 0.0
    while k < d - 0.1:
        t = tt(0.05); x = np.sin(2 * np.pi * 4300 * t) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 70 * t))) * np.sin(np.pi * t / 0.05)
        i = int(k * SR); out[i:i + len(x)] += x; k += 0.32
    return out * v * 0.35
def alarm(v=1.0, d=0.8):
    t = tt(d); x = np.sign(np.sin(2 * np.pi * 1800 * t)) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 14 * t)))
    return lp(x, 4000) * np.minimum(1, (d - t) / 0.05) * v * 0.25

from tl import LINES as _L, norm as _norm
def ws(li, word):
    return [x["s"] for x in _L[li]["words"] if _norm(x["w"]).startswith(_norm(word))]

B = BOUND
for k in range(2, 7): put(sfx, B[k] - 0.18, whoosh(0.4, 0.3))
put(sfx, 0.03, whoosh(0.4, 0.3)); put(sfx, 0.05, whistle(0.4, 0.4))
for i in range(3): put(sfx, 0.05 + i * 0.15, pop(600 + i * 120, 0.45)); put(sfx, w(0, "three") + i * 0.18, pop(800 + i * 120, 0.3))
put(sfx, w(1, "tuilagis"), pop(700, 0.4))
for i in range(6): put(sfx, w(1, "six") + i * 0.1, pop(450 + i * 70, 0.4))
put(sfx, w(2, "very"), boing(150, 0.6, 0.5)); put(sfx, w(2, "very") + 0.65, thud(0.7, 0.5))
put(sfx, w(3, "five"), pop(650, 0.4)); put(sfx, w(3, "samoa"), ding(1568, 0.35))
put(sfx, w(3, "leicester"), whistle(0.4, 0.4)); put(sfx, w(3, "leicester") + 0.1, crowd(1.2, 0.35))
put(sfx, w(4, "tackling") + 0.05, thud(1.0, 0.6)); put(sfx, w(4, "tackling") + 0.1, boing(200, 0.5, 0.4)); put(sfx, w(4, "tackling") + 0.15, crowd(1.4, 0.45))
put(sfx, w(5, "manu"), pop(700, 0.4)); put(sfx, w(5, "national"), tada(0.4))
put(sfx, w(6, "holiday") - 0.2, whoosh(1.0, 0.45, 300, 2500))
put(sfx, w(6, "deported"), stamp(0.7)); put(sfx, w(6, "deported") + 0.25, buzzer(0.3))
put(sfx, w(7, "fights"), crowd(1.6, 0.45))
put(sfx, w(7, "stays"), ding(1320, 0.4)); put(sfx, w(7, "england"), whistle(0.4, 0.4))
put(sfx, w(7, "sixty"), tada(0.5))
put(sfx, w(8, "perpignan"), pop(600, 0.4)); put(sfx, w(8, "posolo"), pop(800, 0.4))
for i, tg in enumerate(ws(9, "grows")): put(sfx, tg, boing(260 - i * 50, 0.5, 0.45))
put(sfx, w(9, "150") + 0.05, thud(1.0, 0.6)); put(sfx, w(9, "150") + 0.1, boing(120, 0.7, 0.4))
put(sfx, w(10, "2024"), pop(600, 0.4)); put(sfx, w(10, "france"), whistle(0.4, 0.4)); put(sfx, w(10, "france") + 0.1, crowd(1.5, 0.45))
put(sfx, w(10, "uncle"), ding(1568, 0.4))
for wd in ("samoa", "england", "france"): put(sfx, w(11, wd), pop(700, 0.45))
put(sfx, w(11, "one"), tada(0.5))
put(sfx, w(12, "family"), ding(1320, 0.35))
put(sfx, w(13, "which"), pop(700, 0.45)); put(sfx, w(13, "next"), ding(1760, 0.4))

# ---------------- MIX ----------------
v, vsr = sf.read("audio/voice.wav")
voice = resample_poly(v, SR, vsr)[:N]
voice = np.pad(voice, (0, N - len(voice)))
# music: duck under the voice, dip before the big "yes"
env = np.abs(voice); win = int(0.25 * SR)
env = np.convolve(env, np.ones(win) / win, "same")
duck = 1 - 0.45 * np.clip(env / 0.04, 0, 1)
ydip = np.ones(N)
fade = np.ones(N); fi = int(0.6 * SR); fade[:fi] = np.linspace(0, 1, fi)
fo = int(2.0 * SR); e = int(TOTAL * SR); fade[e - fo:e] = np.linspace(1, 0, fo); fade[e:] = 0
dk = np.ones(N)
pass
dk = np.convolve(dk, np.ones(int(0.3 * SR)) / int(0.3 * SR), "same")
music = music + drums * dk
music = lp(music, 7000) / np.abs(music).max()
mix = voice * 1.0 + music * 0.13 * duck * ydip * fade + sfx * 0.55
mix = mix[: int(TOTAL * SR)]
mix = np.tanh(mix * 1.1) / np.tanh(1.1)
mix = mix / np.abs(mix).max() * 0.95
sf.write("audio/mix.wav", np.stack([mix, mix], 1).astype(np.float32), SR)
print("ok", len(mix) / SR)
