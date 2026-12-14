import cairocffi as cairo
from lib import *
from sportbanner import sport_banner

def new():
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    return surf, ctx

def title(ctx, l1, l2, c1=None, c2=None, y1=495, y2=685):
    sz = 190
    while text_w(ctx, l1, sz) > 980: sz -= 4
    text(ctx, l1, W / 2, y1, sz, fill=c1 or C["yellow"], stroke=OUT, lw=22, shadow=14)
    sz2 = 130
    while text_w(ctx, l2, sz2) > 990: sz2 -= 4
    text(ctx, l2, W / 2, y2, sz2, fill=c2 or C["white"], stroke=OUT, lw=16, shadow=10)

def finish(surf, ctx, sport, name, stamp, pill_txt, pill_col, out):
    from common import pill
    pill(ctx, W / 2, 1515, pill_txt, pill_col, 44)
    stamp_box(ctx, W / 2, 1625, stamp, 0.85, -0.06, C["red"], 70)
    sport_banner(ctx, W / 2, 318, sport, 1.0)
    surf.write_to_png(out)
