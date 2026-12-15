from common import *

DEN, DENS = "dkred", "white"

def beach_bg(c):
    vgrad(c, hexc("8ED9F2"), hexc("FFE7BF"), 0, 900)
    ellipse(c, 860, 300, 90, 90); setc(c, hexc("FFF0A8")); c.fill()
    rrect(c, -20, 780, W + 40, 260, 0); setc(c, hexc("3FB0D8")); c.fill()
    for i in range(6):
        c.move_to(40 + i * 180, 860); c.curve_to(70 + i * 180, 845, 100 + i * 180, 845, 130 + i * 180, 860)
        setc(c, C["white"], 0.6); c.set_line_width(6); c.stroke()
    rrect(c, -20, 1040, W + 40, 900, 0); fs(c, hexc("F3D59A"), lw=8)
    for px, sc in ((90, 1.0), (1000, 0.85)):
        with at(c, px, 1060, sc):
            c.move_to(0, 0); c.curve_to(10, -200, 30, -380, 60, -520); fs(c, None, stroke=OUT, lw=34)
            c.move_to(0, 0); c.curve_to(10, -200, 30, -380, 60, -520); fs(c, None, stroke=C["brown"], lw=22)
            for a in (-2.6, -2.0, -1.3, -0.6, 0.0):
                with at(c, 60, -520, 1.0, a):
                    c.move_to(0, 0); c.curve_to(60, -50, 140, -40, 200, 20); c.curve_to(130, -10, 60, 0, 0, 0); c.close_path(); fs(c, C["green"], lw=6)

def studio_bg(c):
    vgrad(c, hexc("FFD9E2"), hexc("FFF3E6"), 0, H)
    for i in range(12):
        ctx_y = 140 + i * 110
        c.move_to(-20, ctx_y); c.line_to(W + 20, ctx_y - 80); setc(c, C["white"], 0.35); c.set_line_width(26); c.stroke()

def storm_bg(c):
    vgrad(c, hexc("8C93AD"), hexc("D5D8E4"), 0, H)
    for x, y, s in ((230, 300, 1.4), (800, 250, 1.2), (540, 420, 1.0)):
        with at(c, x, y, s):
            for cx, cy, r in ((-60, 10, 44), (0, -14, 60), (64, 8, 46), (20, 24, 42), (-30, 26, 38)):
                c.new_sub_path(); c.arc(cx, cy, r, 0, 2 * PI)
            setc(c, hexc("6E7590")); c.fill()
    rrect(c, -20, 1100, W + 40, 900, 0); fs(c, hexc("9AA0B8"), lw=8)

def kitchen_bg(c):
    setc(c, hexc("CFF3E8")); c.paint()
    for i in range(0, 12):
        for j in range(0, 9):
            rrect(c, j * 124 + (i % 2) * 62 - 40, 480 + i * 40, 120, 36, 4); setc(c, C["white"], 0.5); c.fill()
    # window
    rrect(c, 380, 150, 320, 260, 16); fs(c, hexc("9EE3F7"), lw=10)
    ellipse(c, 620, 230, 40, 40); setc(c, hexc("FFF0A8")); c.fill()
    c.move_to(540, 150); c.line_to(540, 410); c.move_to(380, 280); c.line_to(700, 280); fs(c, None, lw=8)
    # upper cabinets
    for x in (40, 200, 760, 920):
        rrect(c, x, 140, 140, 260, 10); fs(c, C["yellow"], lw=7)
        ellipse(c, x + 120, 270, 9, 9); fs(c, OUT, None)
    # counter
    rrect(c, -20, 880, W + 40, 50, 6); fs(c, hexc("E9E3F5"), lw=8)
    rrect(c, -20, 930, W + 40, 400, 0); fs(c, C["teal"], lw=8)
    for x in range(20, W, 180):
        rrect(c, x, 960, 150, 210, 10); fs(c, hexc("3FD3C4"), lw=6)
        rrect(c, x + 50, 980, 50, 12, 6); fs(c, OUT, None)
    # tap
    c.move_to(940, 880); c.line_to(940, 800); c.curve_to(940, 770, 1000, 770, 1000, 800); fs(c, None, stroke=OUT, lw=20)
    c.move_to(940, 880); c.line_to(940, 800); c.curve_to(940, 770, 1000, 770, 1000, 800); fs(c, None, stroke=C["silver"], lw=10)

def check(ctx, x, y, s=1.0, good=True):
    with at(ctx, x, y, s):
        ellipse(ctx, 0, 0, 34, 34); fs(ctx, C["green"] if good else C["red"], lw=6)
        if good:
            ctx.move_to(-16, 0); ctx.line_to(-4, 13); ctx.line_to(17, -12)
        else:
            ctx.move_to(-12, -12); ctx.line_to(12, 12); ctx.move_to(12, -12); ctx.line_to(-12, 12)
        fs(ctx, None, stroke=C["white"], lw=8)

def coach(ctx, t, x, y, s, expr="smile", pose="down", look=(0, 0), sx=None):
    with at(ctx, x, y, s, 0, sx=sx):
        person(ctx, t, expr=expr, look=look, pose=pose, jersey="white", stripe="dkred", helmet=False, hair_col="greyhair", shorts="navy")
        glasses(ctx)

def kitchen_icon(ctx, x, y, s):
    if s <= 0.01: return
    with at(ctx, x, y, s):
        rrect(ctx, -110, -20, 220, 26, 4); fs(ctx, C["white"])
        rrect(ctx, -100, 6, 200, 80, 6); fs(ctx, C["teal"])
        for xx in (-60, 0, 60):
            rrect(ctx, xx - 18, 30, 36, 8, 4); fs(ctx, OUT, None)
        ctx.move_to(40, -20); ctx.line_to(40, -70); ctx.curve_to(40, -90, 80, -90, 80, -70); fs(ctx, None, lw=10)
        rrect(ctx, -110, -130, 90, 80, 8); fs(ctx, C["yellow"], lw=6)

def scene1(ctx, t):
    paint_bg(ctx, "beach", beach_bg)
    te = w(0, "euro")
    land = te + 0.25
    flag(ctx, "denmark", 200, 330, popin(t, 0.1, 0.35) * 0.6, 0.08 * math.sin(t * 2))
    year_badge(ctx, 870, 330, "EURO", popin(t, te, 0.3) * 0.8, 0.1)
    got = t >= land
    expr = "smug" if t < land else ("shock" if t < land + 0.5 else "grin")
    with at(ctx, 540, 640, 0.95):
        person(ctx, t, expr=expr, pose="hold" if got else "shrug", jersey=DEN, stripe=DENS, helmet=False, hair_col="hair", number="10")
        if not got: shades(ctx)
    if t > te - 0.4:
        p = prog(t, te - 0.4, 0.65)
        ty = lerp(-250, 800, e_back(p, 1.2)) if not got else 800 + 4 * math.sin(t * 6)
        with at(ctx, 540, ty, 1.15, 0.0 if got else 0.6 * (1 - p)):
            trophy(ctx, 1.0)
        if got:
            for i in range(3): sparkle(ctx, 450 + i * 90, 560 - 30 * i, 22 * abs(math.sin(t * 5 + i)), 0.9)
    tq = w(0, "there")
    if t > tq - 0.1:
        k = e_back(prog(t, tq - 0.1, 0.35))
        text(ctx, "?!", 820, 560, int(150 * k) + 1, fill=C["yellow"], stroke=OUT, lw=12, shadow=8)

def scene2(ctx, t):
    th = w(2, "holiday") - 0.1
    if t < th:
        paint_bg(ctx, "studio", studio_bg)
        year_badge(ctx, 880, 290, "1992", popin(t, w(1, "1992"), 0.3) * 0.75, 0.12)
        k = popin(t, lstart(1) + 0.05, 0.35)
        if k > 0.01:
            with at(ctx, W / 2, 500, k):
                panel(ctx, 0, 0, 860, 380, C["white"], r=36)
                text(ctx, "QUALIFYING GROUP", 0, -136, 44, fill=OUT, stroke=None, lw=0)
                for i, (nm, fl, good, tw) in enumerate((("YUGOSLAVIA", "yugoslavia", True, "denmark"), ("DENMARK", "denmark", False, "second"))):
                    kk = popin(t, w(1, tw) + 0.1 * i, 0.3)
                    if kk <= 0.01: continue
                    yy = -40 + i * 120
                    with at(ctx, 0, yy, kk):
                        rrect(ctx, -390, -48, 780, 96, 20); fs(ctx, hexc("FFF3D6") if i == 0 else hexc("FFE0E0"), lw=5)
                        text(ctx, f"{i + 1}.", -350, 2, 46, fill=OUT, stroke=None, lw=0)
                        flag(ctx, fl, -250, 0, 0.26)
                        text(ctx, nm, -180, 2, 50, fill=OUT, stroke=None, lw=0, align="l")
                        check(ctx, 330, 0, 1.0, i == 0)
        tq = w(1, "qualify")
        sad = t >= tq
        player(ctx, t, 540, 860, 0.6, DEN, DENS, "skin", "hair", "sad" if sad else "smile", "down", (0, 0.3 if sad else 0))
        stamp_box(ctx, W / 2, 560, "NOT QUALIFIED", e_back(prog(t, tq, 0.3)) * 0.95 if sad else 0, -0.12, C["red"], 70)
    else:
        paint_bg(ctx, "beach", beach_bg)
        tc = w(2, "coach")
        # umbrella
        with at(ctx, 250, 560, 1.0):
            ctx.move_to(0, -150); ctx.line_to(0, 330); fs(ctx, None, stroke=OUT, lw=14)
            for i in range(6):
                a0 = PI + i * PI / 6
                ctx.move_to(0, -150); ctx.arc(0, -150, 240, a0, a0 + PI / 6); ctx.close_path()
                fs(ctx, C["red"] if i % 2 == 0 else C["white"], lw=6)
        bounce = abs(math.sin(t * 7)) * 14
        with at(ctx, 250, 690 - bounce, 0.72):
            person(ctx, t, expr="grin", pose="cheer", jersey=DEN, stripe=DENS, helmet=False, hair_col="hair")
            shades(ctx)
        tk = w(2, "kitchen")
        ck = popin(t, tc - 0.1, 0.35)
        coach(ctx, t, 780, 700, 0.72 * ck, "smile" if t < tk else "grin", "point" if t >= tk else "down", (0.3, -0.4) if t >= tk else (0, 0))
        name_tag(ctx, 780, 1060, "THE COACH", None, popin(t, tc, 0.3) * 0.8, size=38)
        kk = popin(t, tk - 0.25, 0.4)
        if kk > 0.01:
            with at(ctx, 760, 330, kk):
                for i, (bx, by, br) in enumerate(((-20, 150, 14), (-40, 190, 9))):
                    ellipse(ctx, bx, by, br, br); fs(ctx, C["white"], lw=5)
                ellipse(ctx, 0, 0, 230, 140); fs(ctx, C["white"], lw=7)
                kitchen_icon(ctx, 20, 10, 0.9)
            pill(ctx, 760, 520, "NEW KITCHEN", C["teal"], 38, kk)
        text(ctx, "HOLIDAY!", 540, 330, int(96 * e_back(prog(t, th + 0.1, 0.35))) + 1, fill=C["yellow"], stroke=OUT, lw=12, shadow=8) if t < tc else None

def scene3(ctx, t):
    tcall = w(4, "denmark") - 0.1
    if t < tcall:
        paint_bg(ctx, "storm", storm_bg)
        td = w(3, "days")
        calendar(ctx, 220, 640, "DAYS LEFT", "10", popin(t, td, 0.3) * 0.9, -0.08)
        ty, tb, twar = w(3, "yugoslavia"), w(3, "banned"), w(3, "war")
        k = popin(t, ty - 0.1, 0.35)
        banned = t >= tb
        drop = e_in(prog(t, tb + 0.6, 0.6)) if banned else 0
        flag(ctx, "yugoslavia", 640, 720 + drop * 60, k * 1.2, (0.06 * math.sin(t * 3)) if not banned else 0.1 * drop)
        if banned:
            stamp_box(ctx, 640, 720, "BANNED", e_back(prog(t, tb, 0.3)) * 1.05, -0.14, C["red"], 90)
        if t >= twar - 0.1:
            a = (math.sin(t * 30) > 0.3) * 1.0
            with at(ctx, 540, 300, 1.0):
                poly(ctx, [(-10, 40), (40, 40), (10, 110), (50, 110), (-20, 220), (0, 130), (-40, 130)]); fs(ctx, C["yellow"], lw=6, a=max(0.3, a))
    else:
        paint_bg(ctx, "beach", beach_bg)
        tc, tp, tin = w(4, "call"), w(4, "pack"), w(4, "in")
        ring = t - tc if tc <= t < tp else 0
        answered = t >= tp - 0.1
        coach(ctx, t, 300, 660, 0.8, "shock" if t < tin else "grin", "wave" if answered else "down", (0.6, -0.3))
        if answered:
            with at(ctx, 300 + 0.8 * 150, 660 - 0.8 * 40, 0.32, 0.3):
                phone(ctx, 0, 0, 1.0, 0)
        else:
            phone(ctx, 760, 470, popin(t, tc - 0.25, 0.3) * 1.1, ring)
        for i, (x, col) in enumerate(((680, "orange"), (900, "purple"))):
            kk = popin(t, tp + i * 0.15, 0.3)
            if kk <= 0.01: continue
            jump = abs(math.sin(t * 8 + i)) * 40
            player(ctx, t, x, 600 - jump, 0.55 * kk, DEN, DENS, "skin", "hair" if i == 0 else "dkhair", "grin", "cheer")
            suitcase(ctx, x, 980 - jump * 0.6, 0.7 * kk, col, 0.1 * math.sin(t * 6 + i))
        pill(ctx, W / 2, 330, "YOU'RE IN!", C["green2"], 64, popin(t, tin, 0.35))
        if t >= tin: confetti(ctx, t, 5, 50, tin)

RESULTS = [("ENGLAND", "england", "0-0", "DRAW", "grey", (5, "england")),
           ("SWEDEN", "sweden", "0-1", "LOSS", "red", (5, "sweden")),
           ("FRANCE", "france", "2-1", "WIN", "green", (6, "france")),
           ("NETHERLANDS", "netherlands", "PENS", "WIN", "green", (6, "netherlands"))]

def scene4(ctx, t):
    paint_bg(ctx, "pitch", lambda c: stadium_bg(c))
    tdraw = w(5, "draw") - 0.25
    if t < tdraw + 0.3:
        out = e_in(prog(t, tdraw, 0.3))
        pill(ctx, W / 2 - out * 1200, 420, "NO PREPARATION", C["purple"], 52, popin(t, lstart(5), 0.3))
        pill(ctx, W / 2 + out * 1200, 560, "NOBODY BELIEVES IN THEM", C["red"], 44, popin(t, w(5, "nobody"), 0.3))
    k = popin(t, tdraw, 0.35)
    if k > 0.01:
        with at(ctx, W / 2, 470, k):
            panel(ctx, 0, 0, 940, 520, C["white"], r=36)
            for i, (nm, fl, sc, res, col, (li, wd)) in enumerate(RESULTS):
                kk = popin(t, w(li, wd), 0.3)
                if kk <= 0.01: continue
                yy = -186 + i * 124
                with at(ctx, 0, yy, kk):
                    rrect(ctx, -440, -52, 880, 104, 22); fs(ctx, hexc("F4F1FB"), lw=5)
                    flag(ctx, fl, -370, 0, 0.27)
                    text(ctx, nm, -300, 2, 38, fill=OUT, stroke=None, lw=0, align="l")
                    text(ctx, sc, 205, 2, 44, fill=OUT, stroke=None, lw=0)
                    pill(ctx, 350, 0, res, C[col], 32)
    tf, tn, tpen = w(6, "france"), w(6, "netherlands"), w(6, "penalties")
    expr = "nervous" if t < w(5, "sweden") else ("sad" if t < tf else "grin")
    pose = "shrug" if t < w(5, "sweden") else ("down" if t < tf else ("flex" if t < tpen else "cheer"))
    jump = abs(math.sin(t * 8)) * 30 if t >= tpen else 0
    player(ctx, t, 540, 860 - jump, 0.62, DEN, DENS, "skin", "hair", expr, pose, (0, -0.2), number="10", sweat=1.0 if t < tf else 0)
    if t >= tpen:
        burst(ctx, 540, 880, prog(t, tpen, 0.5), 12, 60, 340, C["yellow"])
        confetti(ctx, t, 8, 40, tpen)

def scene5(ctx, t):
    paint_bg(ctx, "pitch", lambda c: stadium_bg(c))
    tfin, tg, twc = w(7, "final"), w(7, "germany"), w(7, "world")
    t1, t2, tz, tch = w(8, "two"), w(8, "goals"), w(8, "zero"), w(8, "champions")
    ds = (1 if t >= t1 else 0) + (1 if t >= t2 else 0)
    scoreboard(ctx, W / 2, 330, "DEN", "GER", ds, 0, popin(t, lstart(7), 0.35) * 0.95, "THE FINAL", "denmark", "germany")
    win = t >= tch
    jump = abs(math.sin(t * 8)) * 34 if win else 0
    player(ctx, t, 290, 760 - jump, 0.82, DEN, DENS, "skin", "hair", "grin" if ds else "nervous", "lift" if win else ("flex" if ds else "down"), (0.5, 0), number="10")
    gk = popin(t, tg - 0.1, 0.35)
    gexpr = "smug" if t < t1 else ("shock" if t < tz + 0.6 else "sad")
    player(ctx, t, 790, 760, 0.82 * gk, "white", "black", "skin", "hair", gexpr, "down", (-0.5, 0), shorts="black", sx=-0.82 * gk)
    pill(ctx, 790, 610, "WORLD CHAMPIONS", C["gold"], 32, popin(t, twc, 0.3) * (1 - prog(t, t1, 0.3)), OUT)
    for tt_, i in ((t1, 0), (t2, 1)):
        if tt_ <= t < tt_ + 0.8:
            p = prog(t, tt_, 0.8)
            football(ctx, lerp(300, 1050, e_out(p)), 900 - 300 * math.sin(PI * p), 38, t * 12)
            burst(ctx, 540, 330, p, 10, 80, 300, C["yellow"])
    if win:
        with at(ctx, 290, 535 - jump, 1.15):
            trophy(ctx, 1.0)
        confetti(ctx, t, 9, 70, tch)
        pill(ctx, W / 2, 1172, "GOTHENBURG - 26 JUNE 1992", C["purple"], 34, popin(t, tch + 0.3, 0.3))

def scene6(ctx, t):
    paint_bg(ctx, "kitchen", kitchen_bg)
    tdec = w(9, "decorator")
    coach(ctx, t, 320, 640, 0.78, "grin", "hold", (0.4, 0))
    with at(ctx, 320, 640 + 0.78 * 175, 0.95):
        trophy(ctx, 1.0)
    k = popin(t, tdec - 0.15, 0.35)
    if k > 0.01:
        with at(ctx, 780, 640, 0.78 * k):
            person(ctx, t, expr="grin", pose="wave", jersey="white", stripe="teal", helmet=False, hair_col="dkhair", shorts="white", beard=True)
            cap_hat(ctx, "teal", 1)
            with at(ctx, 175, -40, 1.0, -0.3 + 0.2 * math.sin(t * 6)):
                rrect(ctx, -8, 0, 16, 120, 6); fs(ctx, C["brown"], lw=5)
                rrect(ctx, -70, -40, 140, 50, 18); fs(ctx, C["pink"], lw=6)
        name_tag(ctx, 780, 1060, "PRO DECORATOR", None, popin(t, tdec + 0.1, 0.3) * 0.75, size=38)
        for i in range(4):
            sparkle(ctx, 160 + i * 250, 330 + 60 * (i % 2), 26 * abs(math.sin(t * 4 + i)), 0.9)
    tb, tn = w(10, "best"), w(10, "never")
    pill(ctx, W / 2, 520, "BEST PLANS = NO PLANS", C["red"], 46, popin(t, tn - 0.2, 0.35))
    if t >= tn: confetti(ctx, t, 11, 40, tn)
    end_card(ctx, t, w(11, "which") - 0.15)

def scene7(ctx, t):
    thanks_page(ctx, t, len(TL_LINES) - 1, BOUND[7])

SCENES = {1: scene1, 2: scene2, 3: scene3, 4: scene4, 5: scene5, 6: scene6, 7: scene7}
draw_frame = make_draw_frame(SCENES)
