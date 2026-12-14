import sys, cairocffi as cairo
from lib import W, H, make_pages
from tl import LINES
import scenes
times = [float(x) for x in sys.argv[1:]]
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
pages = make_pages(LINES, ctx)
for t in times:
    ctx.save(); ctx.set_source_rgb(0, 0, 0); ctx.paint(); scenes.draw_frame(ctx, t, pages, LINES); ctx.restore()
    surf.write_to_png(f"prev/f_{t:06.2f}.png")
print("ok")
