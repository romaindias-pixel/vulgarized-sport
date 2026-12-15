from common import *

def night_bg(c):
    vgrad(c, hexc("141A3D"), hexc("3A2F6E"), 0, 820)
    rr = random.Random(5)
    for i in range(45): sparkle(c, rr.uniform(0, W), rr.uniform(30, 380), rr.uniform(3, 8), 0.8)
    ellipse(c, 880, 200, 56, 56); fs(c, hexc("FFF6D6"), lw=6)
    ellipse(c, 902, 186, 48, 48); setc(c, hexc("1A2048")); c.fill()
    x = -20
    while x < W:
        bw = rr.uniform(70, 150); bh = rr.uniform(160, 420)
        rrect(c, x, 760 - bh, bw, bh + 10, 6); setc(c, hexc("252B5E")); c.fill()
        for yy in range(int(760 - bh + 20), 740, 36):
            for xx in range(int(x + 12), int(x + bw - 16), 28):
                if rr.random() < 0.55:
                    rrect(c, xx, yy, 14, 18, 2); setc(c, hexc("FFE29A"), 0.75); c.fill()
        x += bw + rr.uniform(4, 18)
    g = cairo.LinearGradient(0, 600, 0, 800); g.add_color_stop_rgba(0, 1, 0.9, 0.6, 0); g.add_color_stop_rgba(1, 1, 0.9, 0.6, 0.25)
    c.set_source(g); c.rectangle(0, 600, W, 200); c.fill()
    # wall + kerb + asphalt
    rrect(c, -20, 760, W + 40, 80, 0); fs(c, hexc("C9C4DA"), lw=7)
    for i in range(0, W, 240):
        rrect(c, i + 20, 775, 180, 48, 6); setc(c, [C["teal"], C["pink"], C["yellow"], C["purple"], C["orange"]][(i // 240) % 5]); c.fill()
    rrect(c, -20, 840, W + 40, 500, 0); setc(c, hexc("3B3A4E")); c.fill()
    for i in range(0, W + 80, 80):
        rrect(c, i - 20, 840, 40, 26, 0); setc(c, C["red"] if (i // 80) % 2 == 0 else C["white"]); c.fill()
    for i in range(0, W, 200):
        rrect(c, i + 40, 1040, 120, 14, 4); setc(c, C["white"], 0.7); c.fill()
    for x in (150, 930):
        g = cairo.RadialGradient(x, 300, 10, x, 300, 320)
        g.add_color_stop_rgba(0, 1, 1, 0.85, 0.35); g.add_color_stop_rgba(1, 1, 1, 0.85, 0)
        c.set_source(g); c.paint()

def studio_bg(c):
    vgrad(c, hexc("2A2152"), hexc("4B3C8C"), 0, H)
    for i in range(14):
        a = i * 2 * PI / 14
        c.move_to(540, 700); c.arc(540, 700, 2000, a, a + PI / 14); c.close_path()
    setc(c, C["white"], 0.04); c.fill()
    rrect(c, -20, 1000, W + 40, 900, 0); fs(c, hexc("1E1840"), lw=8)

def wheel_(ctx, x, y, r, rot):
    ellipse(ctx, x, y, r, r); fs(ctx, C["black"], lw=6)
    ellipse(ctx, x, y, r * 0.5, r * 0.5); fs(ctx, C["grey"], lw=4)
    for i in range(3):
        a = rot + i * 2 * PI / 3
        ctx.move_to(x + r * 0.2 * math.cos(a), y + r * 0.2 * math.sin(a)); ctx.line_to(x + r * 0.45 * math.cos(a), y + r * 0.45 * math.sin(a))
        fs(ctx, None, lw=4)

def f1car(ctx, x, y, s, col, col2, num, rot=0.0, spin=0.0, flip=False, helmet="yellow"):
    if s <= 0.01: return
    with at(ctx, x, y, s, rot, sx=-s if flip else None):
        ellipse(ctx, 0, 62, 260, 18); setc(ctx, OUT, 0.35); ctx.fill()
        # rear wing
        rrect(ctx, -238, -98, 22, 90, 4); fs(ctx, C["black"], lw=5)
        rrect(ctx, -262, -112, 80, 30, 6); fs(ctx, C[col2], lw=6)
        def body():
            ctx.move_to(-220, -50); ctx.line_to(-110, -64); ctx.curve_to(-60, -90, 10, -90, 40, -50)
            ctx.line_to(200, -14); ctx.curve_to(250, -6, 260, 10, 250, 20); ctx.line_to(-220, 24); ctx.close_path()
        cel(ctx, body, C[col], SHADE.get(col, OUT), 10, 6)
        rrect(ctx, -120, -20, 300, 16, 6); setc(ctx, C[col2]); ctx.fill()
        # front wing
        rrect(ctx, 196, 18, 92, 18, 6); fs(ctx, C[col2], lw=5)
        # helmet
        ellipse(ctx, -30, -82, 30, 28); fs(ctx, C[helmet], lw=6)
        rrect(ctx, -22, -96, 34, 16, 6); fs(ctx, C["black"], lw=4)
        ellipse(ctx, 70, -8, 30, 30); fs(ctx, C["white"], lw=5)
        text(ctx, num, 70, -6, 36, fill=OUT, stroke=None, lw=0)
        wheel_(ctx, -150, 26, 48, spin); wheel_(ctx, 160, 28, 44, spin)

def safety_car(ctx, x, y, s, t):
    with at(ctx, x, y, s):
        ellipse(ctx, 0, 70, 240, 18); setc(ctx, OUT, 0.35); ctx.fill()
        def body():
            ctx.move_to(-230, 40); ctx.line_to(-230, -10); ctx.curve_to(-200, -30, -120, -40, -90, -44)
            ctx.curve_to(-40, -110, 80, -110, 120, -50); ctx.line_to(220, -30); ctx.curve_to(250, -20, 250, 30, 230, 40); ctx.close_path()
        cel(ctx, body, C["white"], SHADE["white"], 10, 6)
        poly(ctx, [(-60, -50), (-30, -94), (40, -94), (90, -50)]); fs(ctx, hexc("9EE3F7"), lw=5)
        on = math.sin(t * 18) > 0
        rrect(ctx, -40, -118, 110, 24, 8); fs(ctx, C["orange"] if on else C["yellow"], lw=5)
        if on:
            g = cairo.RadialGradient(15, -106, 5, 15, -106, 160)
            g.add_color_stop_rgba(0, 1, 0.65, 0.2, 0.5); g.add_color_stop_rgba(1, 1, 0.65, 0.2, 0)
            ctx.set_source(g); ctx.arc(15, -106, 160, 0, 2 * PI); ctx.fill()
        text(ctx, "SAFETY CAR", -10, 6, 26, fill=OUT, stroke=None, lw=0)
        wheel_(ctx, -140, 40, 40, t * 20); wheel_(ctx, 150, 40, 40, t * 20)

def driver(ctx, t, x, y, s, who="alonso", expr="smile", pose="down", look=(0, 0), sx=None):
    if s <= 0.01: return
    if who == "alonso":
        kw = dict(jersey="yellow", stripe="blue", hair_col="dkhair", skin="skin3", shorts="blue")
    else:
        kw = dict(jersey="yellow", stripe="blue", hair_col="hair", skin="skin", shorts="blue")
    with at(ctx, x, y, s, 0, sx=sx):
        person(ctx, t, expr=expr, look=look, pose=pose, helmet=False, **kw)

def briatore(ctx, t, x, y, s, expr="smug", pose="down", look=(0, 0)):
    with at(ctx, x, y, s):
        person(ctx, t, expr=expr, look=look, pose=pose, jersey="suit", stripe="suit", helmet=False, hair_col="greyhair", skin="tan", shorts="suit")
        poly(ctx, [(-10, 90), (10, 90), (16, 190), (0, 210), (-16, 190)]); fs(ctx, C["white"], lw=4)
        shades(ctx)

def crash_fx(ctx, x, y, p, t):
    if p <= 0: return
    k = e_back(clamp(p * 3))
    star(ctx, x, y, 150 * k, 90 * k, 12, 0.2); fs(ctx, C["yellow"], lw=7)
    star(ctx, x, y, 90 * k, 55 * k, 12, 0.5); fs(ctx, C["orange"], lw=5)
    text(ctx, "CRASH!", x, y, int(52 * k) + 1, fill=C["white"], stroke=OUT, lw=8)
    for i in range(4):
        ph = (p * 1.5 + i * 0.25) % 1
        ellipse(ctx, x - 120 + i * 50 + 30 * ph, y - 120 - 160 * ph, 40 + 40 * ph, 40 + 40 * ph); fs(ctx, C["grey"], lw=5, a=0.9 * (1 - ph))

def checkered(ctx, x, y, s, t):
    with at(ctx, x, y, s, 0.1 * math.sin(t * 4)):
        rrect(ctx, -10, -20, 16, 320, 6); fs(ctx, C["brown"], lw=5)
        for i in range(6):
            for j in range(4):
                wv = 10 * math.sin(t * 8 + i * 0.7)
                rrect(ctx, 6 + i * 36, -20 + j * 36 + wv, 36, 36, 0); setc(ctx, OUT if (i + j) % 2 else C["white"]); ctx.fill()
        rrect(ctx, 6, -20 + 10 * math.sin(t * 8), 216, 144, 4); fs(ctx, None, lw=6)

def scene1(ctx, t):
    paint_bg(ctx, "night", night_bg)
    tcr, tpur = w(0, "crashed"), w(0, "purpose")
    # Piquet car crashed against wall (right)
    k6 = popin(t, w(0, "teammate") - 0.2, 0.3)
    if k6 > 0.01:
        f1car(ctx, 820, 860, 0.62 * k6, "yellow", "blue", "6", -0.5)
        crash_fx(ctx, 800, 760, prog(t, tcr - 0.1, 2.0), t)
    # Alonso car zooms across
    x = lerp(-300, 1300, (t * 0.55) % 1) if t < tcr else lerp(-300, 520, e_out(prog(t, tcr, 0.8)))
    f1car(ctx, x, 1000, 0.85, "yellow", "blue", "5", 0, t * 20)
    if t >= w(0, "win"):
        with at(ctx, 170, 560, popin(t, w(0, "win"), 0.3) * 1.1):
            trophy(ctx, 1.0)
    if t >= tpur:
        k = e_back(prog(t, tpur, 0.35))
        text(ctx, "ON PURPOSE?!", W / 2, 330, int(96 * k) + 1, fill=C["yellow"], stroke=OUT, lw=12, shadow=8)

def scene2(ctx, t):
    paint_bg(ctx, "night", night_bg)
    tr = lstart(2) - 0.1
    if t < tr:
        flag(ctx, "singapore", 200, 330, popin(t, w(1, "singapore"), 0.3) * 0.55, -0.08)
        year_badge(ctx, 870, 330, "2008", popin(t, w(1, "2008"), 0.3) * 0.75, 0.1)
        pill(ctx, W / 2, 560, "1ST NIGHT RACE", C["purple"], 56, popin(t, w(1, "first") - 0.05, 0.35))
        for i, (col, sp) in enumerate((("red", 0.62), ("silver", 0.5), ("yellow", 0.44))):
            x = lerp(-320, 1400, ((t - i * 0.4) * sp) % 1)
            f1car(ctx, x, 980 + i * 40, 0.6, col, "black" if col != "yellow" else "blue", str([1, 22, 5][i]), 0, t * 20,
                  helmet="white")
    else:
        paint_bg(ctx, "studio", studio_bg)
        driver(ctx, t, 300, 640, 0.85, "alonso", "smile" if t < w(2, "not") else "nervous", "down" if t < w(2, "not") else "shrug", (0.5, 0))
        name_tag(ctx, 300, 1060, "FERNANDO ALONSO", "RENAULT", popin(t, w(2, "fernando"), 0.3) * 0.75, size=38)
        k = popin(t, w(2, "starts"), 0.35)
        if k > 0.01:
            with at(ctx, 790, 560, k, 0.05):
                panel(ctx, 0, 0, 340, 300, C["black"], r=30)
                text(ctx, "GRID", 0, -90, 44, fill=C["white"], stroke=None, lw=0)
                text(ctx, "P15", 0, 30, 130, fill=C["yellow"], stroke=None, lw=0)
        if t >= w(2, "not"):
            pill(ctx, 790, 800, "NOT GREAT...", C["red"], 44, popin(t, w(2, "not"), 0.3))

def scene3(ctx, t):
    paint_bg(ctx, "night", night_bg)
    tsafe = lstart(4) - 0.1
    if t < tsafe:
        tp, tlap, twall = w(3, "pits"), w(3, "two"), w(3, "hits")
        lap = 12 if t < tlap else (13 if t < tlap + 0.6 else 14)
        digital(ctx, 830, 300, f"LAP {lap}", popin(t, lstart(3), 0.3) * 0.7, C["yellow"], size=80, wd=380)
        # pit box (left)
        kp = popin(t, tp - 0.15, 0.3)
        if kp > 0.01:
            with at(ctx, 260, 860, kp):
                for px in (-190, 190):
                    rrect(ctx, px - 10, -300, 20, 300, 4); fs(ctx, C["grey"], lw=5)
                rrect(ctx, -220, -330, 440, 90, 14); fs(ctx, C["yellow"], lw=7)
                text(ctx, "PIT LANE", 0, -284, 54, fill=OUT, stroke=None, lw=0)
        if t < tlap:
            px = lerp(1200, 260, e_out(prog(t, tp - 0.3, 1.2)))
            f1car(ctx, px, 1000, 0.7, "yellow", "blue", "5", 0, t * 20 * (1 - prog(t, tp + 0.5, 0.4)))
            if t >= tp + 0.8:
                pill(ctx, 640, 640, "VERY EARLY!", C["red"], 46, popin(t, tp + 0.8, 0.3))
        else:
            hit = t >= twall
            if not hit:
                x = lerp(-300, 760, e_in(prog(t, tlap, twall - tlap)))
                f1car(ctx, x, 980 - 100 * e_in(prog(t, twall - 0.5, 0.5)), 0.7, "yellow", "blue", "6", -0.3 * prog(t, twall - 0.5, 0.5), t * 20)
            else:
                f1car(ctx, 780, 870, 0.7, "yellow", "blue", "6", -0.5 + 0.05 * math.sin(t * 40) * (1 - prog(t, twall, 0.4)))
                crash_fx(ctx, 820, 770, prog(t, twall - 0.05, 2.0), t)
            name_tag(ctx, 380, 1160, "NELSON PIQUET JR.", "TEAMMATE", popin(t, w(3, "nelson"), 0.3) * 0.75, size=38)
    else:
        tfr = w(4, "front")
        kc = e_out(prog(t, tsafe, 0.8))
        safety_car(ctx, lerp(-300, 300, kc), 990, 0.8, t)
        pill(ctx, 300, 820, "SAFETY CAR!", C["orange"], 50, popin(t, w(4, "car"), 0.3))
        tpit = w(4, "pit")
        for i, col in enumerate(("red", "silver", "purple")):
            if t >= tpit:
                p = prog(t, tpit + i * 0.2, 0.7)
                f1car(ctx, lerp(760, 1400, e_in(p)), 1000 + i * 30 - 200 * p, 0.45, col, "black", "", 0, t * 20, helmet="white")
            else:
                f1car(ctx, 680 + i * 130, 1000 + i * 30, 0.45, col, "black", "", 0, t * 10, helmet="white")
        if t >= tpit:
            pill(ctx, 900, 820, "PIT STOP", C["grey"], 36, popin(t, tpit, 0.3), OUT)
        pos = 15 if t < tpit + 0.3 else max(1, int(round(lerp(15, 1, e_io(prog(t, tpit + 0.3, tfr - tpit - 0.2))))))
        with at(ctx, W / 2, 430, popin(t, w(4, "alonso") - 0.4, 0.35) if t < tpit + 0.3 else 1.0):
            panel(ctx, 0, 0, 480, 280, C["black"], r=30)
            text(ctx, "ALONSO", 0, -80, 44, fill=C["white"], stroke=None, lw=0)
            text(ctx, f"P{pos}", 0, 34, 130, fill=C["yellow"] if pos > 1 else C["green"], stroke=None, lw=0)
        if t >= tfr:
            burst(ctx, W / 2, 430, prog(t, tfr, 0.5), 12, 140, 380)

def scene4(ctx, t):
    tyr = w(6, "year") - 0.15
    if t < tyr:
        paint_bg(ctx, "night", night_bg)
        checkered(ctx, 120, 300, 1.0, t)
        tw_ = w(5, "wins")
        jump = abs(math.sin(t * 8)) * 30 if t < w(5, "pure") else 0
        driver(ctx, t, 540, 640 - jump, 0.82, "alonso", "grin" if t < w(5, "not") else "nervous", "lift", (0.3, -0.3))
        with at(ctx, 540, 470 - jump, 1.1):
            trophy(ctx, popin(t, tw_ - 0.1, 0.3))
        if t < w(5, "pure"): confetti(ctx, t, 3, 50, tw_)
        pill(ctx, 820, 330, "PURE LUCK?", C["green2"], 46, popin(t, w(5, "pure"), 0.3))
        tn = w(5, "not")
        if t >= w(5, "luck") + 0.2:
            k = popin(t, w(5, "luck") + 0.2, 0.35)
            with at(ctx, 800 + 20 * math.sin(t * 3), 620, k, -0.4):
                ellipse(ctx, 0, 0, 90, 90); fs(ctx, hexc("BFF0FF"), lw=10, a=0.9)
                rrect(ctx, -16, 90, 32, 150, 10); fs(ctx, C["brown"], lw=7)
            if t >= tn: text(ctx, "NOT EXACTLY...", 790, 840, 44, fill=C["white"], stroke=OUT, lw=10)
    else:
        paint_bg(ctx, "studio", studio_bg)
        calendar(ctx, 200, 330, "A YEAR LATER", "2009", popin(t, w(6, "year"), 0.3) * 0.8, -0.08)
        trv = w(6, "reveals")
        driver(ctx, t, 380, 680, 0.82, "piquet", "nervous" if t < trv else "shock", "point" if t >= trv else "down", (0.5, -0.3))
        name_tag(ctx, 380, 1090, "PIQUET", None, popin(t, w(6, "piquet"), 0.3) * 0.8, size=40)
        if t >= trv:
            k = popin(t, trv, 0.35)
            with at(ctx, 720, 420, k):
                speech(ctx, 0, 0, 560, 200, "", 40, tail=(-1, 1), fill=C["white"])
                text(ctx, "THE TEAM ASKED", 0, -32, 42, fill=OUT, stroke=None, lw=0)
                text(ctx, "ME TO CRASH!", 0, 30, 46, fill=C["red"], stroke=None, lw=0)
        tpu = w(6, "purpose")
        stamp_box(ctx, 760, 760, "ON PURPOSE", e_back(prog(t, tpu, 0.3)) * 0.95 if t >= tpu else 0, -0.12, C["red"], 70)

def scene5(ctx, t):
    paint_bg(ctx, "studio", studio_bg)
    tal = w(8, "alonso") - 0.15
    if t < tal:
        tb, tov = w(7, "banned"), w(7, "overturned")
        briatore(ctx, t, 300, 660, 0.85, "smug" if t < tb else ("shock" if t < tov else "grin"), "down" if t < tov else "flex", (0.4, 0))
        name_tag(ctx, 300, 1080, "FLAVIO BRIATORE", "TEAM BOSS", popin(t, w(7, "flavio"), 0.3) * 0.75, size=38)
        if t >= tb:
            k = e_back(prog(t, tb, 0.3))
            stamp_box(ctx, 740, 420, "BANNED FOR LIFE", k * 0.8, -0.12, C["red"], 70)
            if t >= tov:
                p = e_out(prog(t, tov, 0.4))
                ctx.move_to(740 - 330, 420 + 30); ctx.line_to(740 - 330 + 660 * p, 420 - 60 * p); fs(ctx, None, stroke=C["green"], lw=18)
        if t >= w(7, "court") - 0.3:
            k = popin(t, w(7, "court") - 0.3, 0.3)
            with at(ctx, 760, 700, k, -0.4 + 0.3 * math.sin(min(t - w(7, "court"), 0.5) * 12)):
                rrect(ctx, -90, -40, 180, 80, 16); fs(ctx, C["brown"], lw=7)
                rrect(ctx, -14, 30, 28, 200, 8); fs(ctx, C["brown"], lw=6)
            pill(ctx, 760, 920, "OVERTURNED", C["green2"], 48, popin(t, w(7, "court"), 0.3))
    else:
        tk = w(8, "knew")
        driver(ctx, t, 540, 640, 0.85, "alonso", "nervous", "shrug", (0, -0.3))
        for i in range(3):
            qmark(ctx, 300 + i * 240, 420 + 30 * math.sin(t * 4 + i), popin(t, tal + 0.2 + i * 0.12, 0.3))
        if t >= tk - 0.1:
            k = popin(t, tk - 0.1, 0.35)
            with at(ctx, 540, 300, k):
                speech(ctx, 0, 0, 600, 150, "I KNEW NOTHING!", 50, tail=(-1, 1), fill=C["white"])

def scene6(ctx, t):
    rays(ctx, W / 2, 640, 16, hexc("3A2F6E"), hexc("4B3C8C"), rot=t * 0.1)
    tcg = w(9, "crashgate")
    f1car(ctx, 540, 760, 0.9 * popin(t, lstart(9), 0.4), "yellow", "blue", "6", -0.3)
    if t >= tcg - 0.1:
        crash_fx(ctx, 600, 680, prog(t, tcg - 0.1, 2.5), t)
        k = e_back(prog(t, tcg - 0.1, 0.35))
        text(ctx, "CRASHGATE", W / 2, 400, int(118 * k) + 1, fill=C["red"], stroke=OUT, lw=16, shadow=10)
    tf, tfair = w(10, "fastest"), w(10, "fair")
    if t >= tf - 0.1:
        for i, (lab, col, tt0, ang) in enumerate((("FASTEST", C["red"], tf, -0.15), ("FAIR", C["green"], tfair, 0.15))):
            k = popin(t, tt0 - 0.1, 0.3)
            if k <= 0.01: continue
            with at(ctx, 300 + i * 480, 1000, k, ang):
                d = -1 if i == 0 else 1
                poly(ctx, [(-150 * d, -50), (110 * d, -50), (160 * d, 0), (110 * d, 50), (-150 * d, 50)]); fs(ctx, col, lw=7)
                text(ctx, lab, -10 * d, 2, 46, fill=C["white"], stroke=OUT, lw=8)
    end_card(ctx, t, w(11, "which") - 0.15)

def scene7(ctx, t):
    thanks_page(ctx, t, len(TL_LINES) - 1, BOUND[7])

SCENES = {1: scene1, 2: scene2, 3: scene3, 4: scene4, 5: scene5, 6: scene6, 7: scene7}
draw_frame = make_draw_frame(SCENES)
