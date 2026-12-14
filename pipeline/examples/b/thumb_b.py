from thumbkit import *
import scenes_b as S
surf, ctx = new(); t = 1.3
S.paint_bg(ctx, "court", S.court_bg); setc(ctx, OUT, 0.25); ctx.paint()
title(ctx, "3 SECONDS", "PLAYED 3 TIMES?!", C["yellow"], C["white"])
S.digital(ctx, W / 2, 880, "0:03", 1.0, size=120, wd=380)
S.rewind_icon(ctx, 790, 820, 0.9)
S.usa(ctx, t, 270, 1060, 0.72, "angry", "shrug", (0.5, -0.3))
S.ussr(ctx, t, 810, 1060, 0.72, "grin", "cheer", (-0.5, -0.3))
S.flag(ctx, "usa", 160, 900, 0.4, -0.1); S.flag(ctx, "ussr", 930, 980, 0.4, 0.1)
finish(surf, ctx, "basketball", "", "MUNICH 1972", "USA vs USSR", C["navy"], "USA URSS 1972 miniature TikTok.png")
print("ok")
