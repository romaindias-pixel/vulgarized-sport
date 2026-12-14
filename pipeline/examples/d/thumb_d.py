from thumbkit import *
import scenes_d as S
surf, ctx = new(); t = 1.3
S.paint_bg(ctx, "night", S.night_bg); setc(ctx, OUT, 0.25); ctx.paint()
title(ctx, "CRASHED", "ON PURPOSE?!", C["yellow"], C["white"])
S.f1car(ctx, 730, 1230, 0.85, "yellow", "blue", "6", -0.45)
S.crash_fx(ctx, 770, 1110, 0.2, 1.0)
S.driver(ctx, t, 250, 1020, 0.6, "alonso", "grin", "lift", (0.3, -0.3))
with at(ctx, 250, 905, 0.9): trophy(ctx, 1.0)
finish(surf, ctx, "f1", "", "SINGAPORE 2008", "CRASHGATE", C["purple"], "Crashgate miniature TikTok.png")
print("ok")
