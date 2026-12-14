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
open(os.path.join(d, "make_audio.py"), "w").write(head + "\ndef wn(li, word, n): return ws(li, word)[n]\nB = BOUND\n" + sfx + "\n" + tail)
print("make_audio.py written")
