"""Build make_audio.py in a video folder: synth+music head (audio_base.py), the folder's sfx.py, and the mix tail."""
import sys, os
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "audio_base.py")).read().split("\n")
head = "\n".join(src[:228])
tail = "\n".join(src[254:])
tail = tail.replace("dk = np.ones(N)\npass", "dk = np.ones(N)\nfor a_, b_ in DK_WIN: dk[int(a_ * SR):int(b_ * SR)] = 0")
tail = tail.replace("ydip = np.ones(N)", "ydip = np.ones(N)\nfor a_, b_ in YDIP: ydip[int(a_ * SR):int(b_ * SR)] = 0.35\nydip = np.convolve(ydip, np.ones(int(0.3 * SR)) / int(0.3 * SR), 'same')")
d = sys.argv[1]
sfx = open(os.path.join(d, "sfx.py")).read()
auto = '''
# automatic: follow call-to-action after the hook, and the follower names on the thank-you page
_cta = _L[0].get("cta")
if _cta: put(sfx, _cta["s"] - 0.05, pop(800, 0.4)); put(sfx, _cta["s"] + 0.1, ding(1568, 0.25)); put(sfx, _cta["e"] - 0.2, pop(1000, 0.3))
for _x in _L[-1]["words"]:
    if _x["w"].startswith("@"): put(sfx, _x["s"] - 0.08, pop(900, 0.4)); put(sfx, _x["s"] + 0.05, ding(1760, 0.18))
'''
open(os.path.join(d, "make_audio.py"), "w").write(head + "\ndef wn(li, word, n): return ws(li, word)[n]\nB = BOUND\n" + sfx + "\n" + auto + "\n" + tail)
print("make_audio.py written")
