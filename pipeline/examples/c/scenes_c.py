from common import *

def court_bg(c, night=False):
    if night:
        vgrad(c, hexc("1E2350"), hexc("3D3F7A"), 0, 760)
        rr = random.Random(4)
        for i in range(50): sparkle(c, rr.uniform(0, W), rr.uniform(30, 560), rr.uniform(4, 9), 0.9)
    else:
        vgrad(c, hexc("8FDBF2"), hexc("D9F4FF"), 0, 760)
    # ivy wall
    rrect(c, -20, 560, W + 40, 200, 0); setc(c, hexc("2F7D4A") if not night else hexc("1D4D33")); c.fill()
    r = random.Random(2)
    for i in range(70):
        leafc = hexc("3E9B5C") if not night else hexc("265E3E")
        ellipse(c, r.uniform(0, W), r.uniform(570, 750), 18, 12); setc(c, leafc); c.fill()
    rrect(c, -20, 740, W + 40, 24, 0); fs(c, hexc("1D5A33"), lw=6)
    g1, g2 = (hexc("6CC16A"), hexc("5EB35C")) if not night else (hexc("3A6E45"), hexc("33623D"))
    rrect(c, -20, 760, W + 40, 1300, 0); setc(c, g1); c.fill()
    for i in range(0, 16, 2):
        rrect(c, -20 + i * 80, 760, 80, 1300, 0); setc(c, g2); c.fill()
    lc = C["white"] if not night else hexc("C9C4DA")
    c.move_to(140, 1250); c.line_to(300, 800); c.line_to(780, 800); c.line_to(940, 1250); setc(c, lc, 0.9); c.set_line_width(8); c.stroke()
    c.move_to(540, 800); c.line_to(540, 1250); c.stroke()
    # net
    rrect(c, 230, 880, 620, 90, 0); setc(c, OUT, 0.25); c.fill()
    for i in range(0, 620, 22):
        c.move_to(230 + i, 880); c.line_to(230 + i, 970); setc(c, C["white"], 0.35); c.set_line_width(2); c.stroke()
    rrect(c, 222, 872, 636, 16, 4); fs(c, C["white"], lw=5)
    for px in (222, 858):
        rrect(c, px - 10, 860, 20, 120, 4); fs(c, hexc("2F7D4A"), lw=5)

def racket(ctx, x, y, s=1.0, rot=0.0):
    with at(ctx, x, y, s, rot):
        rrect(ctx, -10, 0, 20, 110, 8); fs(ctx, C["purple"], lw=5)
        ellipse(ctx, 0, -70, 58, 74); fs(ctx, None, stroke=OUT, lw=16)
        ctx.save(); ellipse(ctx, 0, -70, 54, 70); ctx.clip()
        for i in range(-60, 61, 18):
            ctx.move_to(i, -150); ctx.line_to(i, 10); ctx.move_to(-60, -70 + i); ctx.line_to(60, -70 + i)
        setc(ctx, C["white"], 0.8); ctx.set_line_width(3); ctx.stroke(); ctx.restore()
        ellipse(ctx, 0, -70, 58, 74); fs(ctx, None, stroke=C["teal"], lw=8)

def isner(ctx, t, x, y, s=0.8, expr="smile", pose="point", look=(0, 0), sweat=0.0, blink=False, rk=True, rot=0.0):
    if s <= 0.01: return
    with at(ctx, x, y, s, rot, sx=s * 0.86):
        person(ctx, t, expr=expr, look=look, pose=pose, jersey="white", stripe="navy", helmet=False, hair_col="brown" if "brown" in C else "dkhair",
               shorts="white", sweat=sweat, blink=blink)
        if rk and pose == "point": racket(ctx, 220, 30, 1.0, 0.5)

def mahut(ctx, t, x, y, s=0.66, expr="smile", pose="point", look=(0, 0), sweat=0.0, blink=False, rk=True, rot=0.0):
    if s <= 0.01: return
    with at(ctx, x, y, s, rot, sx=-s):
        person(ctx, t, expr=expr, look=look, pose=pose, jersey="white", stripe="red", helmet=False, hair_col="dkhair",
               shorts="white", sweat=sweat, blink=blink, beard=True)
        if rk and pose == "point": racket(ctx, 220, 30, 1.0, 0.5)

C["brown"] = C["brown"]
C["brownsh"] = hexc("7A4A20")

def sky_disc(ctx, t, ph, night=False):
    """sun/moon on an arc, ph 0..1"""
    x = lerp(120, 960, ph); y = 380 - 260 * math.sin(PI * ph)
    if night:
        ellipse(ctx, x, y, 60, 60); fs(ctx, hexc("FFF6D6"), lw=6)
        ellipse(ctx, x + 24, y - 14, 50, 50); setc(ctx, hexc("1E2350")); ctx.fill()
    else:
        star(ctx, x, y, 92, 70, 14, t); fs(ctx, C["yellow"], lw=5)
        ellipse(ctx, x, y, 60, 60); fs(ctx, hexc("FFE680"), lw=6)

def zzz(ctx, x, y, t):
    for i in range(3):
        ph = (t * 0.8 + i / 3) % 1
        text(ctx, "Z", x + 40 * ph + i * 10, y - 120 * ph, int(30 + 30 * ph), fill=C["white"], stroke=OUT, lw=6, a=1 - ph)

def scoreboard_games(ctx, x, y, a, b, s=1.0, title="5TH SET", glitch=0.0, t=0.0):
    if s <= 0.01: return
    with at(ctx, x, y, s):
        panel(ctx, 0, 0, 760, 230, hexc("1D5A33"), r=26)
        text(ctx, title, 0, -78, 36, fill=C["white"], stroke=None, lw=0)
        text(ctx, "ISNER", -285, 12, 34, fill=C["white"], stroke=None, lw=0)
        text(ctx, "MAHUT", 285, 12, 34, fill=C["white"], stroke=None, lw=0)
        if glitch < 1:
            if glitch > 0 and math.sin(t * 70) > 0.2: return
            text(ctx, f"{a}", -105, 14, 96, fill=C["yellow"], stroke=None, lw=0)
            text(ctx, f"{b}", 105, 14, 96, fill=C["yellow"], stroke=None, lw=0)
            text(ctx, "-", 0, 4, 80, fill=C["white"], stroke=None, lw=0)
        else:
            rrect(ctx, -360, -40, 720, 130, 10); setc(ctx, C["black"]); ctx.fill()
            text(ctx, "ERROR", 0, 22, 70, fill=C["red"], stroke=None, lw=0)

def scene1(ctx, t):
    paint_bg(ctx, "day", lambda c: court_bg(c, False))
    tday = w(0, "days")
    cyc = (t / 1.1) % 1
    dark = 0.55 * max(0, math.sin(PI * ((t / 1.1) % 1))) if t < tday else 0
    sky_disc(ctx, t, cyc)
    isner(ctx, t, 300, 640, 0.8, "nervous", "point", (0.5, 0), 1.0)
    mahut(ctx, t, 780, 680, 0.66, "nervous", "point", (-0.5, 0), 1.0)
    n = min(3, 1 + int(t / 1.1))
    calendar(ctx, W / 2, 330, "TENNIS", f"DAY {n}", popin(t, 0.05, 0.3) * 0.9, 0.05 * math.sin(t * 3))
    if t >= tday:
        k = e_back(prog(t, tday, 0.35))
        text(ctx, "3 DAYS?!", W / 2, 560, int(110 * k) + 1, fill=C["yellow"], stroke=OUT, lw=12, shadow=8)

def scene2(ctx, t):
    paint_bg(ctx, "day", lambda c: court_bg(c, False))
    sky_disc(ctx, t, 0.25)
    tdark, tstop = w(2, "dark"), w(2, "stops")
    d = 0.6 * e_io(prog(t, tdark - 0.2, 0.8))
    if d > 0:
        setc(ctx, hexc("1E2350"), d); ctx.paint()
    year_badge(ctx, 180, 300, "2010", popin(t, w(1, "2010"), 0.3) * 0.75, -0.1)
    pill(ctx, 520, 300, "WIMBLEDON", C["green2"], 46, popin(t, w(1, "wimbledon"), 0.3))
    pill(ctx, 520, 410, "FIRST ROUND", C["purple"], 36, popin(t, w(1, "first"), 0.3) * (1 - prog(t, lstart(2) - 0.2, 0.2)))
    ti, tm = w(1, "john"), w(1, "nicolas")
    expr_i = "blink" if False else ("smile" if t < tstop else "nervous")
    isner(ctx, t, 300, 640, 0.8 * popin(t, w(1, "american") - 0.1, 0.35), "grin" if t < tdark else "nervous", "point", (0.5, 0))
    mahut(ctx, t, 780, 680, 0.66 * popin(t, w(1, "frenchman") - 0.1, 0.35), "grin" if t < tdark else "nervous", "point", (-0.5, 0))
    if t < lstart(2):
        flag(ctx, "usa", 300, 520, popin(t, w(1, "american"), 0.3) * 0.4, -0.08)
        flag(ctx, "france", 780, 560, popin(t, w(1, "frenchman"), 0.3) * 0.4, 0.08)
    name_tag(ctx, 300, 1110, "JOHN ISNER", None, popin(t, ti, 0.3) * 0.8, size=38)
    name_tag(ctx, 780, 1110, "NICOLAS MAHUT", None, popin(t, tm, 0.3) * 0.8, size=38)
    if t >= lstart(2) - 0.1:
        k = popin(t, lstart(2) - 0.1, 0.35)
        with at(ctx, 540, 470, k):
            panel(ctx, 0, 0, 520, 150, hexc("1D5A33"), r=24)
            text(ctx, "DAY 1 - SETS", 0, -36, 32, fill=C["white"], stroke=None, lw=0)
            s2 = t >= w(2, "two")
            text(ctx, "2 - 2" if s2 else "...", 0, 28, 64, fill=C["yellow"], stroke=None, lw=0)
    if t >= tstop:
        stamp_box(ctx, W / 2, 900, "PLAY SUSPENDED", e_back(prog(t, tstop, 0.3)) * 0.9, -0.1, C["red"], 66)

def games_at(t):
    keys = [(lstart(3), 0), (w(3, "ten"), 10), (w(3, "twenty"), 20), (w(3, "forty"), 40), (w(4, "47") - 0.3, 47)]
    for (t0, a0), (t1, a1) in zip(keys, keys[1:]):
        if t < t1:
            return int(lerp(a0, a1, clamp((t - t0) / (t1 - t0))))
    return 47

def scene3(ctx, t):
    tn = lstart(5) - 0.1
    night = t >= tn
    if night: paint_bg(ctx, "night", lambda c: court_bg(c, True))
    else: paint_bg(ctx, "day", lambda c: court_bg(c, False))
    if not night:
        sky_disc(ctx, t, clamp(0.1 + (t - lstart(3)) / 12, 0, 0.9))
    else:
        sky_disc(ctx, t, 0.7, True)
    calendar(ctx, 170, 300, "WIMBLEDON", "DAY 2", popin(t, lstart(3) - 0.05, 0.3) * 0.75, -0.08)
    g = games_at(t)
    t47 = w(4, "47")
    tgive = w(4, "gives")
    glitch = 0.0 if t < tgive else (0.5 if t < tgive + 0.7 else 1.0)
    scoreboard_games(ctx, 600, 470, g, g, popin(t, lstart(3) + 0.3, 0.35) * 0.82, "5TH SET", glitch, t)
    if t >= tgive + 0.7 and not night:
        puff(ctx, 860, 380, prog(t, tgive + 0.7, 1.2), 50, C["grey"])
        sparkle(ctx, 300, 400, 30 * abs(math.sin(t * 12)), 0.9, C["yellow"])
    if w(4, "programmed") <= t < tn:
        pill(ctx, 600, 660, "NEVER PROGRAMMED PAST 47!", C["red"], 34, popin(t, w(4, "programmed"), 0.3))
    if not night:
        sw = 1.0
        isner(ctx, t, 300, 720, 0.7, "nervous", "point", (0.5, -0.4), sw)
        mahut(ctx, t, 780, 750, 0.58, "nervous", "point", (-0.5, -0.4), sw)
    else:
        isner(ctx, t, 200, 1080, 0.6, "sad", "down", (0, 0), 0, True, False, -1.45)
        mahut(ctx, t, 880, 1080, 0.52, "sad", "down", (0, 0), 0, True, False, 1.45)
        zzz(ctx, 230, 990, t); zzz(ctx, 850, 990, t + 0.4)
        pill(ctx, W / 2, 690, "STILL NO WINNER", C["purple"], 46, popin(t, w(5, "still"), 0.3))

def scene4(ctx, t):
    tst = w(7, "eleven") - 0.2
    paint_bg(ctx, "day", lambda c: court_bg(c, False))
    sky_disc(ctx, t, 0.35)
    if t < tst:
        calendar(ctx, 170, 300, "WIMBLEDON", "DAY 3", popin(t, lstart(6) - 0.05, 0.3) * 0.75, -0.08)
        t70 = w(6, "70")
        a, b = (70, 68) if t >= t70 else (68, 68)
        scoreboard_games(ctx, 600, 470, a, b, popin(t, w(6, "6868") - 0.2, 0.35) * 0.82, "5TH SET")
        tw_ = w(6, "wins")
        won = t >= tw_
        jump = abs(math.sin(t * 8)) * 40 if won else 0
        isner(ctx, t, 300, 720 - jump, 0.7, "grin" if won else "nervous", "cheer" if won else "point", (0.4, -0.3), 0 if won else 1)
        mahut(ctx, t, 780, 750, 0.58, "sad" if won else "nervous", "down" if won else "point", (-0.4, 0.3), 1)
        if t >= t70:
            confetti(ctx, t, 6, 50, t70)
            burst(ctx, 600, 470, prog(t, t70, 0.5), 12, 120, 380)
    else:
        isner(ctx, t, 220, 800, 0.55, "grin", "flex", (0.3, -0.3), 0)
        mahut(ctx, t, 860, 820, 0.46, "smile", "flex", (-0.3, -0.3), 0)
        cards = [("11H 05", "TOTAL TIME", "eleven", C["red"]), ("183", "GAMES", "183", C["purple"]), ("100+", "ACES EACH", "100", C["orange"])]
        for i, (big, small, wd, col) in enumerate(cards):
            k = popin(t, w(7, wd) - 0.1, 0.35)
            if k <= 0.01: continue
            with at(ctx, W / 2 + (i - 1) * 40, 330 + i * 190, k, (i - 1) * 0.04):
                panel(ctx, 0, 0, 520, 160, col, r=30)
                text(ctx, big, 0, -14, 80, fill=C["white"], stroke=OUT, lw=10)
                text(ctx, small, 0, 54, 30, fill=C["white"], stroke=None, lw=0)

def scene5(ctx, t):
    trule = w(9, "since") - 0.15
    rays(ctx, W / 2, 700, 16, hexc("BFF0E2"), hexc("D6F7EC"), rot=t * 0.1)
    if t < trule:
        k = popin(t, lstart(8), 0.35)
        with at(ctx, W / 2, 620, k):
            panel(ctx, 0, 0, 940, 640, C["white"], r=36)
            text(ctx, "LONGEST EVER?", 0, -250, 48, fill=OUT, stroke=None, lw=0)
            bars = [("5TH SET ALONE", "8H 11", 8 + 11 / 60, C["red"], lstart(8) + 0.4), ("LONGEST MATCH BEFORE", "6H 33", 6 + 33 / 60, C["grey"], w(8, "full"))]
            for i, (lab, val, hours, col, t0) in enumerate(bars):
                y = -110 + i * 220
                text(ctx, lab, -400, y - 50, 34, fill=OUT, stroke=None, lw=0, align="l")
                p = e_out(prog(t, t0, 0.9))
                wd = 760 * hours / 8.2 * p
                if wd > 4:
                    rrect(ctx, -400, y, wd, 90, 20); fs(ctx, col, lw=6)
                if p > 0.6:
                    text(ctx, val, -400 + wd - 20, y + 46, 44, fill=C["white"], stroke=OUT, lw=8, align="r")
    else:
        k = popin(t, trule, 0.35)
        with at(ctx, W / 2, 600, k, -0.04):
            panel(ctx, 0, 0, 640, 520, C["green2"], r=24)
            rrect(ctx, -270, -220, 540, 440, 14); fs(ctx, C["offwhite"], lw=6)
            text(ctx, "RULE BOOK", 0, -160, 50, fill=OUT, stroke=None, lw=0)
            for i in range(3):
                rrect(ctx, -200, -80 + i * 50, 400, 16, 8); setc(ctx, C["grey"]); ctx.fill()
            kk = popin(t, w(9, "tie"), 0.35)
            if kk > 0.01:
                pill(ctx, 0, 130, "FINAL SET: TIE-BREAK", C["red"], 38, kk)
        stamp_box(ctx, 760, 330, "NEW RULE", e_back(prog(t, w(9, "changed"), 0.3)) if t >= w(9, "changed") else 0, 0.15, C["red"], 64)

def scene6(ctx, t):
    paint_bg(ctx, "day", lambda c: court_bg(c, False))
    sky_disc(ctx, t, 0.3)
    k = popin(t, w(10, "plaque") - 0.15, 0.4)
    if k > 0.01:
        with at(ctx, W / 2, 520, k):
            panel(ctx, 0, 0, 760, 460, hexc("C98B3A"), r=30)
            rrect(ctx, -350, -200, 700, 400, 20); fs(ctx, hexc("E0A85A"), lw=6)
            for sx in (-1, 1):
                for sy in (-1, 1):
                    ellipse(ctx, sx * 320, sy * 170, 12, 12); fs(ctx, hexc("8A5A20"), lw=4)
            text(ctx, "COURT 18", 0, -130, 52, fill=hexc("5A3A10"), stroke=None, lw=0)
            text(ctx, "ISNER v MAHUT", 0, -50, 50, fill=hexc("5A3A10"), stroke=None, lw=0)
            text(ctx, "6-4 3-6 6-7 7-6 70-68", 0, 30, 40, fill=hexc("5A3A10"), stroke=None, lw=0)
            text(ctx, "22-24 JUNE 2010", 0, 110, 36, fill=hexc("5A3A10"), stroke=None, lw=0)
    isner(ctx, t, 200, 900, 0.5, "grin", "wave", (0.4, -0.3), rk=False)
    mahut(ctx, t, 880, 920, 0.42, "grin", "wave", (-0.4, -0.3), rk=False)
    end_card(ctx, t, w(11, "which") - 0.15)

def scene7(ctx, t):
    thanks_page(ctx, t, len(TL_LINES) - 1, BOUND[7])


SCENES = {1: scene1, 2: scene2, 3: scene3, 4: scene4, 5: scene5, 6: scene6, 7: scene7}
draw_frame = make_draw_frame(SCENES)
