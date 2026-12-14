from thumbkit import *
import scenes_a as S
surf, ctx = new(); t = 1.3
S.paint_bg(ctx, "beach", S.beach_bg); setc(ctx, OUT, 0.25); ctx.paint(); confetti(ctx, 2.0, 13, 40)
title(ctx, "FROM HOLIDAY", "TO CHAMPIONS?!", C["yellow"], C["white"])
S.flag(ctx, "denmark", 200, 900, 0.55, -0.1)
with at(ctx, 540, 960, 0.95):
    person(ctx, t, expr="grin", pose="hold", jersey="dkred", stripe="white", helmet=False, hair_col="hair", number="10")
    S.shades(ctx)
with at(ctx, 540, 1125, 1.15): trophy(ctx, 1.0)
S.suitcase(ctx, 860, 1330, 0.9, "orange", 0.08)
finish(surf, ctx, "football", "", "EURO 1992", "DENMARK", C["red"], "Denmark miniature TikTok.png")
print("ok")
