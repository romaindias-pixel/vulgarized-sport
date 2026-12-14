import sys, os, subprocess
import cairocffi as cairo
from lib import W, H, make_pages
from tl import LINES, BOUND, TOTAL
import scenes

FPS = 30
k = int(sys.argv[1])
f0 = round(BOUND[k] * FPS); f1 = round(BOUND[k + 1] * FPS) if k + 1 in BOUND else round(TOTAL * FPS)
os.makedirs("parts", exist_ok=True)
tmp, final = f"parts/tmp_{k:02d}.mp4", f"parts/scene_{k:02d}.mp4"
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
pages = make_pages(LINES, ctx)
ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS),
                       "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-threads", "1", tmp],
                      stdin=subprocess.PIPE)
for f in range(f0, f1):
    t = f / FPS
    ctx.save(); ctx.set_source_rgb(0, 0, 0); ctx.paint(); scenes.draw_frame(ctx, t, pages, LINES); ctx.restore()
    surf.flush(); ff.stdin.write(bytes(surf.get_data()))
ff.stdin.close()
if ff.wait() == 0:
    os.replace(tmp, final); print("done", k, f1 - f0)
else:
    print("FAILED", k); sys.exit(1)
