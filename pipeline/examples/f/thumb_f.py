from thumbkit import *
import scenes_f as S
surf, ctx = new(); t = 1.3
S.paint_bg(ctx, "studio", S.studio_bg); setc(ctx, OUT, 0.15); ctx.paint()
title(ctx, "FOOTBALL'S BIGGEST", "DOPING SCANDAL?", C["yellow"], C["white"])
S.comment_card(ctx, W / 2, 900, 0.82)
S.diego(ctx, t, 330, 1110, 0.55, "shock", "shrug", (0.4, -0.3))
S.tube(ctx, 760, 1250, 0.75, C["red"], 0.7, 0.1)
stamp_box(ctx, 760, 1180, "POSITIVE", 0.75, -0.15, C["red"], 70)
finish(surf, ctx, "football", "", "USA 1994", "MARADONA", C["cblue"], "Maradona miniature TikTok.png")
print("ok")
