from common import *

def track_bg(c, stand_up=False):
    vgrad(c, hexc("9FDCF5"), hexc("E2F6FF"), 0, 420)
    crowd_stands(c, 300, 6, hexc("3B4BA8"), seed=21, alpha=0.55)
    rrect(c, -20, 740, W + 40, 26, 0); fs(c, C["white"], lw=6)
    rrect(c, -20, 760, W + 40, 1300, 0); setc(c, C["track"]); c.fill()
    for i in range(7):
        y = 800 + i * 70
        c.move_to(-20, y); c.line_to(W + 20, y); setc(c, C["white"], 0.85); c.set_line_width(6); c.stroke()
    rrect(c, -20, 1290, W + 40, 700, 0); setc(c, C["grass1"]); c.fill()

def finish_line(ctx, x):
    for i in range(14):
        rrect(ctx, x, 766 + i * 37, 26, 37, 0); setc(ctx, OUT if i % 2 else C["white"]); ctx.fill()
        rrect(ctx, x + 26, 766 + i * 37, 26, 37, 0); setc(ctx, C["white"] if i % 2 else OUT); ctx.fill()

def finish_banner(ctx, x, s=1.0):
    with at(ctx, x, 560, s):
        for px in (-150, 150):
            rrect(ctx, px - 10, 0, 20, 300, 4); fs(ctx, C["grey"], lw=5)
        rrect(ctx, -190, -50, 380, 100, 16); fs(ctx, C["red"], lw=7)
        text(ctx, "FINISH", 0, 2, 56, fill=C["white"], stroke=OUT, lw=8)

def derek(ctx, t, x, y, s, expr="smile", pose="down", look=(0, 0), rot=0.0, tears=0.0, sweat=0.0, sx=None):
    if s <= 0.01: return
    with at(ctx, x, y, s, rot, sx=sx):
        person(ctx, t, expr=expr, look=look, pose=pose, jersey="navy", stripe="red", helmet=False, skin="skin2", hair_col="dkhair",
               shorts="red", number="GB", tears=tears, sweat=sweat)

def jim(ctx, t, x, y, s, expr="smile", pose="down", look=(0, 0), rot=0.0, tears=0.0, sx=None):
    if s <= 0.01: return
    with at(ctx, x, y, s, rot, sx=sx):
        person(ctx, t, expr=expr, look=look, pose=pose, jersey="white", stripe="white", helmet=False, skin="skin2", hair_col="greyhair",
               shorts="navy", tears=tears)
        cap_hat(ctx, "white", 1)

def runner(ctx, t, x, y, s, jersey, stripe, skin="skin", hair="dkhair", expr="nervous", ph=0.0):
    b = abs(math.sin(t * 12 + ph)) * 20
    with at(ctx, x, y - b, s, 0.12 + 0.05 * math.sin(t * 12 + ph)):
        person(ctx, t, expr=expr, look=(1, 0), pose="cheer" if math.sin(t * 12 + ph) > 0 else "point", jersey=jersey, stripe=stripe,
               helmet=False, skin=skin, hair_col=hair, shorts="black", sweat=1.0)
    for i in range(3):
        ctx.move_to(x - s * 160 - i * 30, y + s * (60 + i * 80)); ctx.line_to(x - s * 320 - i * 30, y + s * (60 + i * 80))
        fs(ctx, None, stroke=C["white"], lw=8, a=0.8)

def arm_around(ctx, x1, y1, x2, y2, skin="skin2"):
    """x1,y1 = 'jim' shoulder anchor (person y + s*110); x2,y2 = far shoulder of derek (person y + s*110)"""
    y1 += 12; y2 -= 4
    thick_line(ctx, [(x1, y1), ((x1 + x2) / 2, min(y1, y2) - 6), (x2, y2)], C["white"], 30, 6)
    ellipse(ctx, x2 + 6, y2 + 4, 17, 17); fs(ctx, C[skin], lw=6)

def lane_dashes(ctx, t, speed=900):
    off = (t * speed) % 200
    for i in range(-1, 7):
        rrect(ctx, i * 200 - off, 1180, 110, 10, 4); setc(ctx, C["white"], 0.6); ctx.fill()

def standing_crowd(ctx, t, p):
    """overlay of standing fans (arms up) rising with p"""
    if p <= 0: return
    r = random.Random(31)
    for row in range(2):
        for i in range(12):
            x = i * 95 + row * 45 + r.uniform(-8, 8)
            y = lerp(800, 700 - row * 70, e_out(p)) + 6 * math.sin(t * 8 + i)
            col = r.choice([C["yellow"], C["pink"], C["teal"], C["orange"], C["white"], C["purple"]])
            ellipse(ctx, x, y, 30, 34); fs(ctx, col, lw=5)
            for sgn in (-1, 1):
                ctx.move_to(x + sgn * 20, y + 10); ctx.line_to(x + sgn * 38, y - 50 - 10 * math.sin(t * 10 + i)); fs(ctx, None, stroke=OUT, lw=8)

def scene1(ctx, t):
    paint_bg(ctx, "track", track_bg)
    t65 = w(0, "65000")
    standing_crowd(ctx, t, prog(t, t65 - 0.5, 0.8))
    finish_banner(ctx, 900, 0.8)
    x = lerp(300, 520, t / 6.3)
    hop = abs(math.sin(t * 5)) * 16
    derek(ctx, t, x, 760 - hop, 0.66, "sad", "down", (0.5, 0), 0.05, 1.0)
    jim(ctx, t, x - 150, 770, 0.68, "smile", "down", (0.5, -0.2))
    arm_around(ctx, x - 150 + 0.68 * 86, 770 + 0.68 * 110, x + 0.66 * 86, 760 - hop + 0.66 * 110)
    pill(ctx, 240, 300, "LAST PLACE", C["grey"], 44, popin(t, w(0, "last"), 0.3), OUT)
    if t >= t65:
        k = e_back(prog(t, t65, 0.35))
        text(ctx, "65,000", W / 2, 520, int(130 * k) + 1, fill=C["yellow"], stroke=OUT, lw=14, shadow=8)
        for i in range(5):
            ph = ((t - t65) * 0.6 + i * 0.2) % 1
            heart(ctx, 160 + i * 190, 700 - 300 * ph, 26, C["red"], 1 - ph)

def scene2(ctx, t):
    paint_bg(ctx, "track", track_bg)
    tinj = lstart(2) - 0.1
    year_badge(ctx, 880, 330, "1992", popin(t, w(1, "1992"), 0.3) * 0.75, 0.1)
    pill(ctx, 300, 300, "BARCELONA", C["orange"], 44, popin(t, w(1, "barcelona"), 0.3))
    flag(ctx, "uk", 200, 450, popin(t, w(1, "british"), 0.3) * 0.45, -0.08)
    mom = t >= w(2, "moment")
    if mom:
        spot(ctx, 540, 820, 420, 0.45)
    derek(ctx, t, 540, 780, 0.8, "grin" if t < tinj else ("nervous" if not mom else "grin"), "flex" if (t < tinj or mom) else "down", (0, -0.2))
    name_tag(ctx, 540, 1160, "DEREK REDMOND", "GREAT BRITAIN", popin(t, w(1, "derek"), 0.3) * 0.75, size=40)
    if t < tinj:
        medal(ctx, 820, 640 + 8 * math.sin(t * 3), popin(t, w(1, "medal"), 0.3) * 0.9, "gold", "?")
        pill(ctx, 820, 820, "400 M", C["blue"], 50, popin(t, w(1, "400"), 0.3))
    else:
        for i, (lab, wd, col, x, y) in enumerate((("INJURIES", "injuries", C["red"], 260, 600), ("OPERATIONS", "operations", C["purple"], 820, 640))):
            k = popin(t, w(2, wd) - 0.1, 0.3) * (1 - prog(t, w(2, "moment") - 0.1, 0.25))
            if k <= 0.01: continue
            with at(ctx, x, y, k, (i - 0.5) * 0.2):
                rrect(ctx, -60, -18, 120, 36, 8); fs(ctx, hexc("F3D2B0"), lw=5)
                rrect(ctx, -18, -60, 36, 120, 8); fs(ctx, hexc("F3D2B0"), lw=5)
            pill(ctx, x, y + 110, lab, col, 36, k)
        if mom:
            for i in range(5):
                sparkle(ctx, 540 + 260 * math.cos(t * 2 + i * 1.25), 760 + 220 * math.sin(t * 2 + i * 1.25), 24 * abs(math.sin(t * 5 + i)), 0.95, C["yellow"])
            pill(ctx, W / 2, 540, "HIS MOMENT", C["gold"], 54, popin(t, w(2, "moment"), 0.3), OUT)

OTHERS = [("yellow", "green", "skin", "dkhair", 0.6), ("teal", "white", "skin2", "dkhair", 1.7), ("white", "blue", "skin3", "hair", 2.9)]

def scene3(ctx, t):
    paint_bg(ctx, "track", track_bg)
    tbang, ttear, tfin, tgets = w(3, "bang"), w(4, "tears"), w(5, "finish"), w(5, "gets")
    pill(ctx, W / 2, 300, "SEMI-FINAL", C["purple"], 50, popin(t, lstart(3), 0.3) * (1 - prog(t, tbang, 0.2)))
    if tbang <= t < tbang + 0.8:
        k = e_back(prog(t, tbang, 0.3))
        star(ctx, 300, 330, 150 * k, 90 * k, 14); fs(ctx, C["yellow"], lw=7)
        text(ctx, "BANG!", 300, 330, int(64 * k) + 1, fill=C["red"], stroke=OUT, lw=8)
    if t < tbang:
        for i, (j, st, sk, hr, ph) in enumerate(OTHERS):
            player(ctx, t, 180 + i * 150, 700 + i * 40, 0.45, j, st, sk, hr, "nervous", "down", (1, 0), shorts="black")
        derek(ctx, t, 720, 820, 0.5, "nervous", "down", (1, 0))
        return
    run = t < ttear
    if run:
        lane_dashes(ctx, t)
        for i, (j, st, sk, hr, ph) in enumerate(OTHERS):
            runner(ctx, t, 260 + i * 60 + 40 * math.sin(t + ph), 700 + i * 40, 0.42, j, st, sk, hr, "nervous", ph)
        b = abs(math.sin(t * 12)) * 20
        with at(ctx, 720, 820 - b, 0.5, 0.12):
            person(ctx, t, expr="grin", look=(1, 0), pose="cheer" if math.sin(t * 12) > 0 else "point", jersey="navy", stripe="red",
                   helmet=False, skin="skin2", hair_col="dkhair", shorts="red", number="GB", sweat=1.0)
        pill(ctx, 720, 540, "BACK STRAIGHT", C["teal"], 38, popin(t, w(4, "back"), 0.3))
    else:
        # others run away to the finish
        po = prog(t, ttear, 2.0)
        finish_banner(ctx, 940, popin(t, tfin - 0.6, 0.3) * 0.75)
        for i, (j, st, sk, hr, ph) in enumerate(OTHERS):
            x = lerp(260 + i * 60, 1300 + i * 120, e_in(po))
            if x < 1250:
                runner(ctx, t, x, 700 + i * 40, 0.42, j, st, sk, hr, "grin", ph)
        up = t >= tgets
        if not up:
            k = prog(t, ttear, 0.4)
            derek(ctx, t, 600, 860 + 80 * e_out(k), 0.55, "sad", "shrug", (0, 0.3), 0.5 * e_out(k), 1.0 * k)
            star(ctx, 600 + 60, 860 + 230, 70 * e_back(prog(t, ttear, 0.3)), 40, 10); fs(ctx, C["red"], lw=6)
            text(ctx, "OUCH!", 600, 620, int(70 * e_back(prog(t, ttear, 0.3))) + 1, fill=C["white"], stroke=OUT, lw=10)
        else:
            hop = abs(math.sin((t - tgets) * 6)) * 50
            x = lerp(560, 640, prog(t, tgets, 3))
            derek(ctx, t, x, 820 - hop, 0.55, "sad", "down", (1, 0), -0.08, 1.0)
            if t >= w(5, "hops"):
                pill(ctx, x, 560, "ON ONE LEG", C["red"], 42, popin(t, w(5, "hops"), 0.3))

def scene4(ctx, t):
    paint_bg(ctx, "track", track_bg)
    tdad, tq = w(6, "dad"), lstart(7) - 0.1
    if t < tq:
        tpush = w(6, "pushes")
        # security guard knocked aside
        rot_g = -1.2 * e_out(prog(t, tpush, 0.5))
        with at(ctx, 300, 700 + 40 * e_out(prog(t, tpush, 0.5)), 0.55, rot_g):
            person(ctx, t, expr="shock" if t >= tpush else "smug", pose="down", jersey="yellow", stripe="orange", helmet=False, hair_col="dkhair", shorts="navy")
            cap_hat(ctx, "navy", 1)
        pill(ctx, 300, 520, "SECURITY", C["navy"], 36, popin(t, lstart(6), 0.3) * (1 - prog(t, tpush + 0.4, 0.3)))
        jx = lerp(-200, 560, e_out(prog(t, tpush - 0.3, 1.2)))
        jim(ctx, t, jx, 720, 0.68, "angry" if t < tdad else "sad", "point", (1, 0))
        derek(ctx, t, 860, 820 - abs(math.sin(t * 6)) * 30, 0.55, "sad", "down", (-0.5, 0), -0.06, 1.0)
        name_tag(ctx, 560, 1100, "HIS DAD, JIM", None, popin(t, tdad, 0.3) * 0.85, size=42)
    else:
        jim(ctx, t, 380, 720, 0.7, "sad", "down", (0.6, 0), tears=0.6)
        derek(ctx, t, 620, 740, 0.68, "sad", "down", (-0.6, 0), 0, 1.0)
        arm_around(ctx, 380 + 0.7 * 86, 720 + 0.7 * 110, 620 + 0.68 * 86, 740 + 0.68 * 110)
        k1 = popin(t, tq + 0.1, 0.35)
        if k1 > 0.01:
            with at(ctx, W / 2, 360, k1):
                speech(ctx, 0, 0, 900, 230, "", 40, tail=(-1, 1), fill=C["white"])
                text(ctx, "WE STARTED THIS TOGETHER...", 0, -40, 44, fill=OUT, stroke=None, lw=0)
                if t >= w(7, "going") - 0.2:
                    text(ctx, "...WE'LL FINISH IT TOGETHER.", 0, 34, 44, fill=C["red"], stroke=None, lw=0)

def scene5(ctx, t):
    paint_bg(ctx, "track", track_bg)
    toff = lstart(9) - 0.1
    if t < toff:
        t65 = w(8, "65000")
        standing_crowd(ctx, t, prog(t, t65 - 0.3, 0.8))
        finish_line(ctx, 880)
        x = lerp(300, 700, prog(t, lstart(8), 4.5))
        bob = abs(math.sin(t * 5)) * 14
        jim(ctx, t, x - 150, 760, 0.62, "grin" if t >= t65 else "smile", "down", (0.6, -0.2), tears=0.5)
        derek(ctx, t, x, 760 - bob, 0.6, "grin" if t >= t65 else "sad", "down", (0.6, 0), 0.05, 1.0)
        arm_around(ctx, x - 150 + 0.62 * 86, 760 + 0.62 * 110, x + 0.6 * 86, 760 - bob + 0.6 * 110)
        if t >= t65:
            k = e_back(prog(t, t65, 0.35))
            text(ctx, "65,000", W / 2, 560, int(120 * k) + 1, fill=C["yellow"], stroke=OUT, lw=14, shadow=8)
            for i in range(6):
                ph = ((t - t65) * 0.6 + i * 0.17) % 1
                heart(ctx, 120 + i * 170, 760 - 380 * ph, 28, C["red"], 1 - ph)
    else:
        tch = w(9, "champion")
        if t < w(9, "heart") - 0.1:
            k = popin(t, toff, 0.35)
            with at(ctx, W / 2, 520, k):
                panel(ctx, 0, 0, 860, 300, C["black"], r=30)
                text(ctx, "400 M - SEMI-FINAL", 0, -90, 40, fill=C["white"], stroke=None, lw=0)
                text(ctx, "REDMOND", -160, 20, 64, fill=C["grey"], stroke=None, lw=0)
                text(ctx, "DQ", 280, 20, 72, fill=C["red"], stroke=None, lw=0)
            stamp_box(ctx, W / 2, 760, "DISQUALIFIED", e_back(prog(t, w(9, "disqualified"), 0.3)) * 0.9 if t >= w(9, "disqualified") else 0, -0.1, C["grey"], 66)
        else:
            rays(ctx, W / 2, 620, 16, hexc("FFC94D"), hexc("FFD66E"), rot=t * 0.15)
            k = e_back(prog(t, w(9, "heart") - 0.1, 0.45))
            heart(ctx, W / 2, 660, 330 * k + 1, C["red"], lw=10)
            if t >= tch - 0.05:
                kk = e_back(prog(t, tch - 0.05, 0.35))
                text(ctx, "CHAMPION", W / 2, 600, int(110 * kk) + 1, fill=C["white"], stroke=OUT, lw=14, shadow=8)
                confetti(ctx, t, 17, 60, tch)

def scene6(ctx, t):
    vgrad(ctx, hexc("FF9A6B"), hexc("FFD9A0"), 0, 1000)
    ellipse(ctx, 540, 760, 260, 260); setc(ctx, hexc("FFE9A8")); ctx.fill()
    rrect(ctx, -20, 1000, W + 40, 900, 0); fs(ctx, C["track"], lw=8)
    heart(ctx, 540, 520 + 10 * math.sin(t * 3), 90 * popin(t, w(10, "people") - 0.1, 0.4) + 1, C["red"])
    jim(ctx, t, 400, 700, 0.7, "grin", "down", (0.6, -0.2))
    derek(ctx, t, 660, 710, 0.68, "grin", "down", (-0.6, -0.2))
    arm_around(ctx, 400 + 0.7 * 86, 700 + 0.7 * 110, 660 + 0.68 * 86, 710 + 0.68 * 110)
    end_card(ctx, t, w(11, "which") - 0.15)

def scene7(ctx, t):
    thanks_page(ctx, t, len(TL_LINES) - 1, BOUND[7])

SCENES = {1: scene1, 2: scene2, 3: scene3, 4: scene4, 5: scene5, 6: scene6, 7: scene7}
draw_frame = make_draw_frame(SCENES)
