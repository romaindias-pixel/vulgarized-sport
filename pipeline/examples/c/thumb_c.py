from thumbkit import *
import scenes_c as S
surf, ctx = new(); t = 1.3
S.paint_bg(ctx, "day", lambda c: S.court_bg(c, False)); setc(ctx, OUT, 0.25); ctx.paint()
title(ctx, "1 MATCH", "3 DAYS?!", C["yellow"], C["white"])
S.scoreboard_games(ctx, W / 2, 900, 70, 68, 0.95, "5TH SET")
S.isner(ctx, t, 290, 1080, 0.62, "nervous", "point", (0.5, -0.3), 1.0)
S.mahut(ctx, t, 800, 1110, 0.52, "nervous", "point", (-0.5, -0.3), 1.0)
pill_kw = None
finish(surf, ctx, "tennis", "", "WIMBLEDON 2010", "ISNER vs MAHUT", C["green2"], "Isner Mahut miniature TikTok.png")
print("ok")
