from thumbkit import *
import scenes_e as S
surf, ctx = new(); t = 1.3
S.paint_bg(ctx, "track", S.track_bg); setc(ctx, OUT, 0.25); ctx.paint()
title(ctx, "FINISHED LAST", "AS A HERO", C["yellow"], C["white"])
for i in range(5): S.heart(ctx, 150 + i * 195, 860 + 40 * (i % 2), 34, C["red"])
S.jim(ctx, t, 380, 1000, 0.8, "smile", "down", (0.6, -0.2), tears=0.6)
S.derek(ctx, t, 660, 1010, 0.78, "sad", "down", (-0.4, 0), 0, 1.0)
S.arm_around(ctx, 380 + 0.8 * 86, 1000 + 0.8 * 110, 660 + 0.78 * 86, 1010 + 0.78 * 110)
finish(surf, ctx, "athletics", "", "BARCELONA 1992", "DEREK REDMOND & HIS DAD", C["blue"], "Derek Redmond miniature TikTok.png")
print("ok")
