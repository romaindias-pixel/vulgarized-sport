from common import *

def torso_path(ctx):
    ctx.move_to(-92, 110); ctx.curve_to(-96, 86, -60, 84, -30, 84); ctx.line_to(30, 84); ctx.curve_to(60, 84, 96, 86, 92, 110)
    ctx.line_to(76, 270); ctx.curve_to(40, 282, -40, 282, -76, 270); ctx.close_path()

def diego(ctx, t, x, y, s, expr="smile", pose="down", look=(0, 0), rot=0.0, tears=0.0, sweat=0.0, armb=True, sx=None, legs=True):
    if s <= 0.01: return
    with at(ctx, x, y, s, rot, sx=sx):
        person(ctx, t, expr=expr, look=look, pose=pose, jersey="white", stripe="white", helmet=False, skin="skin3", hair=False,
               shorts="black", tears=tears, sweat=sweat, legs=legs)
        ctx.save(); torso_path(ctx); ctx.clip()
        for sx_ in (-56, 0, 56):
            rrect(ctx, sx_ - 14, 80, 28, 210, 0); setc(ctx, C["cblue"]); ctx.fill()
        ctx.restore()
        torso_path(ctx); fs(ctx, None, lw=7)
        ctx.move_to(-26, 86); ctx.line_to(0, 118); ctx.line_to(26, 86); fs(ctx, None, lw=6)
        rrect(ctx, -34, 180, 68, 56, 10); setc(ctx, C["white"]); ctx.fill()
        text(ctx, "10", 0, 210, 50, fill=OUT, stroke=None, lw=0)
        if armb: armband(ctx, -104, 150)
        curls(ctx)


DOWN = [((-86, 110), (-104, 190), (-98, 262)), ((86, 110), (104, 190), (98, 262))]

def reach_pose(side, hand, k):
    """arms down, except one arm (side +1 = right, -1 = left) reaching to `hand` (local coords), blended by k"""
    i = 1 if side > 0 else 0
    sh, el0, hd0 = DOWN[i]
    hd = (lerp(hd0[0], hand[0], k), lerp(hd0[1], hand[1], k))
    mx, my = (sh[0] + hd[0]) / 2, (sh[1] + hd[1]) / 2
    el = (lerp(el0[0], mx - side * 6, k), lerp(el0[1], my + 14, k))
    arms = list(DOWN); arms[i] = (sh, el, hd)
    return arms

def hold_hands(xa, ya, sa, xb, yb, sb, k):
    """a (left) gives its right hand, b (right) its left hand; returns both poses and the meeting point"""
    mx = ((xa + sa * 86) + (xb - sb * 86)) / 2
    my = ((ya + sa * 222) + (yb + sb * 222)) / 2
    pa = reach_pose(1, ((mx - 8 - xa) / sa, (my - ya) / sa), k)
    pb = reach_pose(-1, ((mx + 8 - xb) / sb, (my - yb) / sb), k)
    return pa, pb, (mx, my)

def nurse(ctx, t, x, y, s, expr="smile", pose="down", look=(0, 0)):
    with at(ctx, x, y, s):
        person(ctx, t, expr=expr, look=look, pose=pose, jersey="nurse", stripe="nurse", helmet=False, hair_col="hair", shorts="nurse")
        poly(ctx, [(-52, -76), (52, -76), (40, -118), (-40, -118)]); fs(ctx, C["white"], lw=6)
        heart(ctx, 0, -96, 11, C["pink"], lw=3)

def comment_card(ctx, x, y, s=1.0, glow=0.0, t=0.0):
    if s <= 0.01: return
    with at(ctx, x, y, s):
        if glow > 0:
            rrect(ctx, -500, -165, 1000, 330, 50); setc(ctx, C["yellow"], 0.6 * glow); ctx.set_line_width(26); ctx.stroke()
        panel(ctx, 0, 0, 960, 300, C["white"], r=40)
        pill(ctx, -270, -150, "REPLY TO Z'S COMMENT", C["red"], 30)
        ellipse(ctx, -390, -40, 54, 54); fs(ctx, hexc("E6E3EE"), lw=5)
        text(ctx, "Z", -300, -70, 40, fill=hexc("8C8799"), stroke=None, lw=0, font=FONT_P, bold=True, align="l")
        for i, ln in enumerate(("Have there ever been any doping scandals in", "football? If yes wich one is the biggest?")):
            text(ctx, ln, -300, -10 + i * 50, 31, fill=OUT, stroke=None, lw=0, font=FONT_P, bold=True, align="l")
        heart(ctx, 400, 90, 20, C["red"], lw=3)
        text(ctx, "1", 440, 92, 34, fill=hexc("8C8799"), stroke=None, lw=0, font=FONT_P, bold=True)

def pitch(c):
    stadium_bg(c, sky=("7FD3EE", "CDEFFA"))
    for sx in (860, 1060):
        rrect(c, sx - 7, 470, 14, 330, 4); fs(c, C["white"], lw=5)
    rrect(c, 860, 470, 210, 14, 4); fs(c, C["white"], lw=5)
    for i in range(6):
        c.move_to(860 + i * 40, 484); c.line_to(870 + i * 40, 800); setc(c, C["white"], 0.6); c.set_line_width(3); c.stroke()

def studio_bg(c):
    vgrad(c, hexc("CDEBFF"), hexc("F2FAFF"), 0, H)
    for i in range(14):
        a = i * 2 * PI / 14
        c.move_to(540, 700); c.arc(540, 700, 2000, a, a + PI / 14); c.close_path()
    setc(c, hexc("74ACDF"), 0.12); c.fill()
    rrect(c, -20, 1060, W + 40, 900, 0); fs(c, hexc("A9D2F2"), lw=8)

def lab_bg(c):
    setc(c, hexc("E3F6FF")); c.paint()
    for i in range(0, 13):
        for j in range(0, 10):
            rrect(c, j * 120 - 10, 140 + i * 70, 112, 62, 6); setc(c, C["white"], 0.6); c.fill()
    rrect(c, -20, 1000, W + 40, 60, 6); fs(c, hexc("C9C4DA"), lw=8)
    rrect(c, -20, 1060, W + 40, 900, 0); fs(c, hexc("9AA0B8"), lw=8)

def tube(ctx, x, y, s, col, fill=0.7, rot=0.0):
    with at(ctx, x, y, s, rot):
        ctx.save(); rrect(ctx, -34, -150, 68, 300, 34); ctx.clip()
        rrect(ctx, -40, 150 - 300 * fill, 80, 300, 0); setc(ctx, col); ctx.fill(); ctx.restore()
        rrect(ctx, -34, -150, 68, 300, 34); fs(ctx, None, lw=7)
        rrect(ctx, -46, -170, 92, 30, 10); fs(ctx, C["grey"], lw=6)
        ctx.move_to(-16, -120); ctx.line_to(-16, 60); fs(ctx, None, stroke=C["white"], lw=6, a=0.7)

def plane(ctx, x, y, s, rot=0.0):
    with at(ctx, x, y, s, rot):
        ctx.move_to(-160, 0); ctx.curve_to(-160, -36, 120, -40, 170, -10); ctx.curve_to(190, 0, 190, 20, 160, 26); ctx.line_to(-150, 26); ctx.close_path(); fs(ctx, C["white"], lw=7)
        poly(ctx, [(-20, 0), (60, 0), (-40, 110), (-90, 110)]); fs(ctx, C["cblue"], lw=6)
        poly(ctx, [(-120, -10), (-90, -10), (-140, -90), (-170, -90)]); fs(ctx, C["cblue"], lw=6)
        for i in range(5):
            ellipse(ctx, -60 + i * 44, -8, 10, 10); fs(ctx, hexc("9EE3F7"), lw=3)

def scene1(ctx, t):
    paint_bg(ctx, "studio", studio_bg)
    l1 = lstart(1)
    glow = 0.5 + 0.5 * math.sin(t * 8) if l1 - 0.1 <= t < lend(1) else 0
    comment_card(ctx, W / 2, 330, popin(t, 0.05, 0.4) * (1.0 + 0.04 * glow), glow, t)
    tk, td = w(0, "kicked"), w(0, "doping")
    out = t >= tk
    diego(ctx, t, 540, 740, 0.72 * popin(t, w(0, "best") - 0.1, 0.35), "grin" if not out else "shock", "flex" if not out else "shrug", (0, -0.3))
    if out:
        stamp_box(ctx, 820, 640, "OUT!", e_back(prog(t, tk, 0.3)) * 1.0, 0.15, C["red"], 90)
    if t >= td and t < l1 - 0.1:
        k = e_back(prog(t, td, 0.35))
        text(ctx, "DOPING?!", 260, 640, int(80 * k) + 1, fill=C["yellow"], stroke=OUT, lw=12, shadow=8)
    if t >= w(1, "here"):
        k = e_back(prog(t, w(1, "here"), 0.35))
        pill(ctx, 260, 640, "HERE IT IS", C["green2"], 44, k)

def scene2(ctx, t):
    paint_bg(ctx, "pitch", pitch)
    tg, tsc, tscr = w(3, "greece"), w(3, "scores"), w(3, "screams")
    if t < tscr - 0.1:
        flag(ctx, "usa", 190, 300, popin(t, w(2, "usa"), 0.3) * 0.5, -0.08)
        year_badge(ctx, 890, 300, "1994", popin(t, w(2, "1994"), 0.3) * 0.75, 0.1)
        if t < tg - 0.1:
            diego(ctx, t, 520, 720, 0.82, "grin", "flex", (0, -0.2))
            name_tag(ctx, 520, 1120, "DIEGO MARADONA", "ARGENTINA CAPTAIN", popin(t, w(2, "diego"), 0.3) * 0.75, size=40)
            flag(ctx, "argentina", 520, 470, popin(t, w(2, "argentina"), 0.3) * 0.45, 0.05)
        else:
            flag(ctx, "greece", 540, 470, popin(t, tg - 0.1, 0.3) * 0.45, 0.05)
            kick = t >= tsc - 0.3
            diego(ctx, t, 400, 720, 0.78, "grin", "point" if kick else "down", (1, 0))
            if kick:
                p = prog(t, tsc - 0.3, 0.7)
                football(ctx, lerp(520, 960, e_out(p)), lerp(1000, 640, e_out(p)), 38, t * 14)
                if p >= 1:
                    burst(ctx, 960, 640, prog(t, tsc + 0.4, 0.6), 12, 80, 260)
                    text(ctx, "GOAL!", 900, 380, int(100 * e_back(prog(t, tsc + 0.4, 0.3))) + 1, fill=C["yellow"], stroke=OUT, lw=12, shadow=8)
    else:
        rays(ctx, W / 2, 700, 18, hexc("74ACDF"), hexc("A9D2F2"), rot=t * 0.2)
        sh = 8 * math.sin(t * 50)
        k = e_back(prog(t, tscr - 0.1, 0.35))
        with at(ctx, W / 2 + sh, 720, 4.0 * k + 0.01):
            head(ctx, t, "shock", (0, 0), helmet=False, hair=False, skin="skin3")
            curls(ctx)
        # camera viewfinder
        for sx in (-1, 1):
            for sy in (-1, 1):
                cx, cy = W / 2 + sx * 440, 700 + sy * 470
                ctx.move_to(cx, cy - sy * 90); ctx.line_to(cx, cy); ctx.line_to(cx - sx * 90, cy); fs(ctx, None, stroke=C["white"], lw=14)
        if math.sin(t * 6) > 0:
            ellipse(ctx, 150, 290, 18, 18); fs(ctx, C["red"], lw=4)
        text(ctx, "REC", 210, 292, 40, fill=C["white"], stroke=OUT, lw=8, align="l")
        for i in range(3):
            ctx.move_to(W / 2 + 230 + i * 30, 900 - i * 40); ctx.line_to(W / 2 + 330 + i * 40, 880 - i * 60)
            fs(ctx, None, stroke=C["white"], lw=10)

def scene3(ctx, t):
    tdest = lstart(5) - 0.1
    if t < tdest:
        paint_bg(ctx, "pitch", pitch)
        scoreboard(ctx, W / 2, 300, "ARG", "NGA", 2, 1, popin(t, w(4, "beats") - 0.2, 0.35) * 0.9, "NEXT GAME", "argentina", "nigeria")
        tn, th = w(4, "nurse"), w(4, "hand")
        kn = popin(t, tn - 0.15, 0.35)
        nx = lerp(1200, 680, e_out(prog(t, tn - 0.15, 0.8)))
        kh = e_io(prog(t, th - 0.45, 0.4))
        pa, pb, (mx, my) = hold_hands(400, 720, 0.75, nx, 730, 0.72, kh)
        diego(ctx, t, 400, 720, 0.75, "grin" if t < tn else "nervous", pa if kh > 0 else "down", (0.6, 0))
        if kn > 0.01:
            nurse(ctx, t, nx, 730, 0.72, "smile", pb if kh > 0 else "down", (-0.6, 0))
            name_tag(ctx, nx, 1110, "THE NURSE", None, popin(t, tn + 0.1, 0.3) * 0.75, size=38)
        if kh >= 1:
            heart(ctx, mx, my - 70, 26 * popin(t, th - 0.05, 0.3) + 1, C["pink"])
    else:
        paint_bg(ctx, "lab", lab_bg)
        with at(ctx, 820, 640, 1.0):
            rrect(ctx, -170, -330, 340, 660, 16); fs(ctx, hexc("8E6CF0"), lw=8)
            ellipse(ctx, 120, 20, 16, 16); fs(ctx, C["yellow"], lw=5)
            pill(ctx, 0, -380, "DOPING CONTROL", C["red"], 38, popin(t, w(5, "doping") - 0.1, 0.3))
        p = prog(t, tdest, 2.2)
        x = lerp(160, 480, e_io(p))
        b = abs(math.sin(t * 7)) * 10
        pa, pb, _ = hold_hands(x, 720 - b, 0.7, x + 200, 730 - b * 0.5, 0.68, 1.0)
        diego(ctx, t, x, 720 - b, 0.7, "nervous", pa, (1, 0), sweat=1.0)
        nurse(ctx, t, x + 200, 730 - b * 0.5, 0.68, "smile", pb, (1, 0))
        pill(ctx, 340, 330, "RANDOM TEST", C["purple"], 46, popin(t, w(5, "random"), 0.3))

def scene4(ctx, t):
    paint_bg(ctx, "lab", lab_bg)
    tpos, tfive, teph = w(6, "positive"), w(6, "five"), w(6, "ephedrine")
    tbl = lstart(7) - 0.1
    if t < tbl:
        red = prog(t, lstart(6), max(0.2, tpos - lstart(6)))
        col = tuple(lerp(a, b, red) for a, b in zip(hexc("FFE680"), hexc("FF5A5F")))
        tube(ctx, 540, 640, 1.2, col, 0.7, 0.05 * math.sin(t * 3))
        if t >= tpos:
            stamp_box(ctx, W / 2, 400, "POSITIVE", e_back(prog(t, tpos, 0.3)), -0.12, C["red"], 90)
        for i in range(5):
            k = popin(t, tfive + i * 0.1, 0.25)
            if k <= 0.01: continue
            x = 160 + i * 190
            tube(ctx, x, 980, 0.4 * k, C["red"], 0.6, 0.1 * (i - 2))
        pill(ctx, 230, 640, "x5", C["orange"], 60, popin(t, tfive, 0.3))
        pill(ctx, 820, 600, "EPHEDRINE", C["red"], 44, popin(t, teph, 0.3))
        pill(ctx, 820, 720, "BANNED STIMULANT", C["purple"], 34, popin(t, w(6, "banned"), 0.3))
    elif t < lstart(8) - 0.1:
        diego(ctx, t, 330, 700, 0.75, "nervous", "point", (0.6, 0), sweat=1.0)
        k = popin(t, w(7, "energy") - 0.2, 0.35)
        if k > 0.01:
            with at(ctx, 760, 700, k * 1.6, 0.1 * math.sin(t * 4)):
                def bolt():
                    poly(ctx, [(-8, -40), (18, -40), (4, -10), (22, -10), (-12, 40), (-2, 4), (-20, 4)]); fs(ctx, C["yellow"], lw=4)
                can(ctx, C["teal"], hexc("1E9C90"), "ENERGY", C["purple"], 1.0, True, 26, bolt)
        pill(ctx, 330, 330, "IT WAS THE DRINK!", C["white"], 40, popin(t, w(7, "blames"), 0.3), OUT)
    else:
        th, tb = w(8, "home"), w(8, "banned")
        diego(ctx, t, 300, 700, 0.75, "sad", "down", (0.4, 0.3), tears=1.0)
        suitcase(ctx, 300, 1010, 0.6, "orange")
        stamp_box(ctx, W / 2, 360, "TOO LATE", e_back(prog(t, lstart(8), 0.3)) * 0.8 * (1 - prog(t, tb - 0.2, 0.2)), -0.1, C["red"], 66)
        if t >= th - 0.3:
            p = prog(t, th - 0.3, 3.0)
            plane(ctx, lerp(620, 1300, e_in(p)), lerp(760, 300, e_in(p)), 0.9, -0.3)
            pill(ctx, 760, 900, "SENT HOME", C["cblue"], 44, popin(t, th - 0.1, 0.3))
        if t >= tb:
            stamp_box(ctx, W / 2, 380, "BANNED 15 MONTHS", e_back(prog(t, tb, 0.3)) * 0.85, -0.1, C["red"], 66)

def scene5(ctx, t):
    tq, tl = lstart(10) - 0.1, lstart(11) - 0.1
    if t < tq:
        paint_bg(ctx, "pitch", pitch)
        scoreboard(ctx, W / 2, 300, "ARG", "ROU", 2, 3, popin(t, lstart(9), 0.35) * 0.9, "KNOCKOUT ROUND", "argentina", "romania")
        player(ctx, t, 330, 740, 0.7, "white", "cblue", "skin3", "dkhair", "sad", "down", (0, 0.3), number="9", tears=1.0)
        player(ctx, t, 760, 740, 0.7, "rbyellow", "blue", "skin", "dkhair", "grin", "cheer", (0, -0.3), shorts="blue")
        if t >= w(9, "knocked"):
            stamp_box(ctx, 330, 560, "OUT", e_back(prog(t, w(9, "knocked"), 0.3)) * 0.8, -0.12, C["red"], 70)
    elif t < tl:
        paint_bg(ctx, "studio", studio_bg)
        diego(ctx, t, 330, 700, 0.78, "sad", "down", (0.4, 0.3), tears=1.0)
        k = popin(t, w(10, "they") - 0.2, 0.35)
        if k > 0.01:
            with at(ctx, 700, 420, k):
                speech(ctx, 0, 0, 620, 220, "", 40, tail=(-1, 1), fill=C["white"])
                text(ctx, "THEY CUT OFF", 0, -36, 54, fill=OUT, stroke=None, lw=0)
                text(ctx, "MY LEGS!", 0, 34, 60, fill=C["red"], stroke=None, lw=0)
    else:
        paint_bg(ctx, "studio", studio_bg)
        spot(ctx, 540, 700, 460, 0.55)
        with at(ctx, 540, 380, 1.0, 0.04 * math.sin(t * 2)):
            ctx.move_to(0, -60); ctx.line_to(0, -10); fs(ctx, None, stroke=C["grey"], lw=8)
            ctx.move_to(-150, 70); ctx.line_to(0, -10); ctx.line_to(150, 70); fs(ctx, None, stroke=C["grey"], lw=10)
            with at(ctx, 0, 210, 2.6):
                pts = [(-30, -56), (-70, -40), (-92, 0), (-66, 14), (-56, -6), (-56, 64), (56, 64), (56, -6), (66, 14), (92, 0), (70, -40), (30, -56), (0, -38)]
                poly(ctx, pts); fs(ctx, C["white"], lw=4)
                ctx.save(); poly(ctx, pts); ctx.clip()
                for sx_ in (-40, 0, 40):
                    rrect(ctx, sx_ - 10, -60, 20, 130, 0); setc(ctx, C["cblue"]); ctx.fill()
                ctx.restore(); poly(ctx, pts); fs(ctx, None, lw=4)
                rrect(ctx, -26, -4, 52, 44, 8); setc(ctx, C["white"]); ctx.fill()
                text(ctx, "10", 0, 18, 36, fill=OUT, stroke=None, lw=0)
        pill(ctx, W / 2, 1000, "LAST GAME FOR ARGENTINA", C["purple"], 42, popin(t, w(11, "last"), 0.3))

def scene6(ctx, t):
    rays(ctx, W / 2, 700, 16, hexc("FFC94D"), hexc("FFD66E"), rot=t * 0.1)
    tg = w(12, "got") - 0.1
    comment_card(ctx, W / 2, 380, popin(t, lstart(12) - 0.1, 0.35) * 0.95, 0, t)
    k = e_back(prog(t, w(12, "z") - 0.1, 0.35)) if t >= w(12, "z") - 0.1 else 0
    if k > 0:
        text(ctx, "THANKS, Z!", W / 2, 720, int(130 * k) + 1, fill=C["red"], stroke=OUT, lw=14, shadow=10)
        for i in range(5):
            ph = ((t - lstart(12)) * 0.6 + i * 0.2) % 1
            heart(ctx, 160 + i * 190, 1050 - 260 * ph, 26, C["red"], 1 - ph)
    end_card(ctx, t, tg, "GOT A", "QUESTION?", "DROP IT IN THE COMMENTS")

def ico_note(ctx):
    ctx.move_to(-8, 22); ctx.line_to(-8, -26); ctx.curve_to(4, -14, 18, -14, 24, -24); fs(ctx, None, stroke=C["white"], lw=9)
    ellipse(ctx, -20, 22, 14, 11); fs(ctx, C["white"], None)

def ico_camera(ctx):
    rrect(ctx, -28, -16, 56, 40, 8); fs(ctx, None, stroke=C["white"], lw=7)
    rrect(ctx, -12, -26, 24, 12, 4); fs(ctx, C["white"], None)
    ellipse(ctx, 0, 4, 11, 11); fs(ctx, None, stroke=C["white"], lw=6)

def ico_play(ctx):
    poly(ctx, [(-12, -20), (-12, 20), (22, 0)]); fs(ctx, C["white"], None)

FOLLOW = [("TIKTOK", "@vulgarized.sport", C["teal"], ico_note, "tiktok"),
          ("INSTAGRAM", "@vulgarized.sport", C["pink"], ico_camera, "instagram"),
          ("YOUTUBE", "@VulgarizedSport", C["red"], ico_play, "youtube")]

def scene7(ctx, t):
    t0 = BOUND[7]
    vgrad(ctx, hexc("1E1A2B"), hexc("2E2552"), 0, H)
    rr = random.Random(7)
    for i in range(36):
        sparkle(ctx, rr.uniform(0, W), rr.uniform(60, 1200), rr.uniform(5, 11) * (0.6 + 0.4 * abs(math.sin(t * 2 + i))), 0.7)
    k = e_back(prog(t, t0 + 0.05, 0.4))
    text(ctx, "FOLLOW", W / 2, 250, int(96 * k) + 1, fill=C["yellow"], stroke=OUT, lw=12, shadow=8)
    k2 = e_back(prog(t, w(13, "vulgarized") - 0.05, 0.4))
    sz = 116
    while text_w(ctx, "VULGARIZED SPORT", sz) > 980: sz -= 4
    text(ctx, "VULGARIZED SPORT", W / 2, 380, int(sz * k2) + 1, fill=C["white"], stroke=OUT, lw=14, shadow=10)
    for i, (name, handle, col, ico, wd) in enumerate(FOLLOW):
        kk = popin(t, w(13, wd) - 0.1, 0.35)
        if kk <= 0.01: continue
        y = 580 + i * 200
        with at(ctx, W / 2, y, kk):
            panel(ctx, 0, 0, 900, 160, C["offwhite"], r=40)
            ellipse(ctx, -350, 0, 56, 56); fs(ctx, col, lw=6)
            with at(ctx, -350, 0, 1.0): ico(ctx)
            text(ctx, name, -260, -30, 46, fill=OUT, stroke=None, lw=0, align="l")
            text(ctx, handle, -260, 32, 38, fill=col if col != C["pink"] else C["pshade"], stroke=None, lw=0, align="l", font=FONT_P, bold=True)
            bp = 1 + 0.06 * math.sin(t * 7 + i)
            with at(ctx, 330, 0, bp):
                rrect(ctx, -96, -34, 192, 68, 34); fs(ctx, C["red"], lw=5)
                text(ctx, "+ FOLLOW", 0, 2, 24, fill=C["white"], stroke=None, lw=0)

SCENES = {1: scene1, 2: scene2, 3: scene3, 4: scene4, 5: scene5, 6: scene6, 7: scene7}
draw_frame = make_draw_frame(SCENES)
