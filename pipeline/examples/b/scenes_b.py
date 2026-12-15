from common import *

def court_bg(c):
    vgrad(c, hexc("FFE9C7"), hexc("FFD9A8"), 0, 760)
    crowd_stands(c, 360, 4, hexc("5B4BA8"), seed=11)
    rrect(c, -20, 680, W + 40, 30, 0); fs(c, C["white"], lw=6)
    rrect(c, -20, 700, W + 40, 1300, 0); setc(c, hexc("E7A867")); c.fill()
    for i in range(0, 14):
        y = 700 + i * 70
        c.move_to(-20, y); c.line_to(W + 20, y); setc(c, hexc("C98A4B"), 0.6); c.set_line_width(4); c.stroke()
    c.new_sub_path(); c.arc(540, 1250, 300, PI, 2 * PI); setc(c, C["white"], 0.8); c.set_line_width(8); c.stroke()

def hall_bg(c):
    vgrad(c, hexc("D9CCFF"), hexc("F3EEFF"), 0, H)
    for i in range(5):
        rrect(c, 60 + i * 200, 180, 120, 900, 10); setc(c, C["white"], 0.4); c.fill()
    rrect(c, -20, 1000, W + 40, 900, 0); fs(c, hexc("B9A6F0"), lw=8)

def hoop(ctx, x, y, s=1.0):
    """rim center at (x, y)"""
    with at(ctx, x, y, s):
        rrect(ctx, 70, -10, 22, 700, 6); fs(ctx, C["grey"], lw=6)
        rrect(ctx, 20, -170, 100, 200, 10); fs(ctx, C["white"], lw=7)
        rrect(ctx, 45, -90, 50, 60, 4); fs(ctx, None, stroke=C["red"], lw=6)
        for i in range(5):
            ctx.move_to(-56 + i * 26, 0); ctx.line_to(-44 + i * 20, 80); fs(ctx, None, stroke=C["white"], lw=5)
        ctx.move_to(-50, 40); ctx.line_to(46, 40); fs(ctx, None, stroke=C["white"], lw=4)
        ellipse(ctx, 0, 0, 62, 14); fs(ctx, None, stroke=C["orange"], lw=10)

def usa(ctx, t, x, y, s, expr="smile", pose="down", look=(0, 0), hair="dkhair", skin="skin", sx=None, armb=False):
    if s <= 0.01: return
    with at(ctx, x, y, s, 0, sx=sx):
        person(ctx, t, expr=expr, look=look, pose=pose, jersey="white", stripe="navy", helmet=False, skin=skin, hair_col=hair, shorts="navy", number="USA")
        if armb: armband(ctx)

def ussr(ctx, t, x, y, s, expr="smile", pose="down", look=(0, 0), sx=None):
    if s <= 0.01: return
    with at(ctx, x, y, s, 0, sx=sx):
        person(ctx, t, expr=expr, look=look, pose=pose, jersey="dkred", stripe="white", helmet=False, hair_col="hair", shorts="dkred")

def official(ctx, t, x, y, s, expr="smug", pose="point", look=(0, 0), sx=None):
    if s <= 0.01: return
    with at(ctx, x, y, s, 0, sx=sx):
        person(ctx, t, expr=expr, look=look, pose=pose, jersey="suit", stripe="suit", helmet=False, hair_col="greyhair", shorts="suit")
        poly(ctx, [(-10, 90), (10, 90), (16, 190), (0, 210), (-16, 190)]); fs(ctx, C["red"], lw=4)
        glasses(ctx)

def rewind_icon(ctx, x, y, s=1.0, a=1.0):
    if s <= 0.01: return
    with at(ctx, x, y, s):
        ellipse(ctx, 0, 0, 70, 70); fs(ctx, C["purple"], lw=7)
        for dx in (-26, 10):
            poly(ctx, [(dx + 24, -26), (dx + 24, 26), (dx - 14, 0)]); fs(ctx, C["white"], lw=4)

def clock_txt(sec):
    return f"0:0{max(0, min(9, int(math.ceil(sec - 1e-6))))}"

def sign(ctx, x, y, txt, col, s=1.0, rot=0.0):
    if s <= 0.01: return
    with at(ctx, x, y, s, rot):
        ctx.move_to(0, 40); ctx.line_to(0, 170); fs(ctx, None, stroke=C["brown"], lw=12)
        wd = text_w(ctx, txt, 40) + 44
        rrect(ctx, -wd / 2, -46, wd, 92, 10); fs(ctx, col, lw=6)
        text(ctx, txt, 0, 0, 40, fill=OUT, stroke=None, lw=0)

def scene1(ctx, t):
    paint_bg(ctx, "court", court_bg)
    t3a, t3b = wn(0, "three", 0), wn(0, "three", 1)
    # clock runs 3 -> 0 then rewinds, three times
    cyc = 1.05
    p = (t - 0.3) / cyc
    n = int(clamp(p, 0, 2.999)); f = clamp(p - n, 0, 1) if p < 3 else 1.0
    sec = 3 * (1 - f) if p < 3 else 0
    rew = (0.8 < f < 1.0) and p < 3
    digital(ctx, W / 2, 470, clock_txt(sec if not rew else 3), popin(t, 0.05, 0.3) * 1.1, size=130, wd=420)
    rewind_icon(ctx, 840, 300, (1.0 if rew else 0.0) * 0.9)
    for i in range(3):
        tk = 0.3 + (i + 1) * cyc - 0.2
        pill(ctx, 270 + i * 270, 670, f"x{i + 1}", C["orange"], 52, popin(t, tk, 0.25))
    usa(ctx, t, 300, 840, 0.6, "shock" if t > 1.4 else "smile", "shrug", (0.4, -0.4))
    ussr(ctx, t, 780, 840, 0.6, "nervous", "shrug", (-0.4, -0.4))
    if t >= t3b:
        k = e_back(prog(t, t3b, 0.35))
        text(ctx, "3 TIMES?!", W / 2, 300, int(110 * k) + 1, fill=C["yellow"], stroke=OUT, lw=12, shadow=8)

def scene2(ctx, t):
    paint_bg(ctx, "court", court_bg)
    tf = lstart(2) - 0.05
    mv = e_io(prog(t, tf, 0.5))
    year_badge(ctx, 170, 300, "1972", popin(t, w(1, "1972"), 0.3) * 0.75 * (1 - mv), -0.1)
    pill(ctx, 170, 420, "MUNICH", C["purple"], 38, popin(t, w(1, "munich"), 0.3) * (1 - mv))
    # 63-0 counters
    k = popin(t, w(1, "never"), 0.35) * (1 - e_in(prog(t, tf, 0.3)))
    if k > 0.01:
        cnt = int(round(63 * e_out(prog(t, w(1, "never") + 0.2, w(1, "63") - w(1, "never") - 0.2))))
        with at(ctx, 640, 330, k):
            panel(ctx, -150, 0, 260, 220, C["green2"], r=30)
            text(ctx, "WINS", -150, -60, 40, fill=C["white"], stroke=None, lw=0)
            text(ctx, str(cnt), -150, 30, 110, fill=C["white"], stroke=OUT, lw=10)
            kk = popin(t, w(1, "zero"), 0.3)
            if kk > 0.01:
                with at(ctx, 170, 0, kk):
                    panel(ctx, 0, 0, 260, 220, C["red"], r=30)
                    text(ctx, "LOSSES", 0, -60, 40, fill=C["white"], stroke=None, lw=0)
                    text(ctx, "0", 0, 30, 110, fill=C["white"], stroke=OUT, lw=10)
    bob = 6 * math.sin(t * 4)
    usa(ctx, t, lerp(540, 300, mv), 780 + bob, 0.75, "smug" if t < tf else "smile", "flex" if t < tf else "down", (0.5 * mv, 0))
    ks = popin(t, w(2, "soviet") - 0.15, 0.35)
    ussr(ctx, t, 790, 780, 0.75 * ks, "smug", "flex", (-0.5, 0))
    if mv > 0:
        flag(ctx, "usa", 300, 330, mv * 0.6, -0.05)
        flag(ctx, "ussr", 790, 330, ks * 0.6, 0.05)
        pill(ctx, W / 2, 540, "THE FINAL", C["red"], 50, popin(t, w(2, "final"), 0.3))

def scene3(ctx, t):
    paint_bg(ctx, "court", court_bg)
    ts1, ts2 = w(3, "makes"), w(3, "throws")
    us = 48 + (1 if t >= ts1 + 0.7 else 0) + (1 if t >= ts2 + 0.7 else 0)
    scoreboard(ctx, W / 2, 290, "USA", "USSR", us, 49, 0.9, None, "usa", "ussr")
    tbz, tw_ = w(4, "buzzer"), w(5, "wait")
    tback = wn(5, "three", 0)
    if t < tbz - 0.6: sec = 3
    elif t < tback: sec = 3 * (1 - prog(t, tbz - 0.6, 0.6))
    else: sec = 3
    col = hexc("FF6B5E") if sec > 0 else C["yellow"]
    digital(ctx, W / 2, 485, clock_txt(sec), 1.0, col, size=90, wd=300)
    if t < lstart(4):
        hoop(ctx, 830, 660, 0.9)
        for tsh in (ts1, ts2):
            if tsh <= t < tsh + 0.7:
                p = prog(t, tsh, 0.7)
                basketball(ctx, lerp(330, 830, p), lerp(740, 660, p) - 300 * math.sin(PI * p), 34, t * 10)
        holding = not any(tsh <= t < tsh + 0.7 for tsh in (ts1, ts2))
        usa(ctx, t, 330, 820, 0.65, "nervous" if t < ts2 + 0.7 else "grin", "lift", (0.5, -0.6), hair="hair")
        if holding and t < ts2 + 0.7:
            basketball(ctx, 330, 740, 34)
        name_tag(ctx, 330, 1150, "DOUG COLLINS", None, popin(t, w(3, "doug"), 0.3) * 0.8, size=38)
        if t >= ts2 + 0.7:
            burst(ctx, W / 2, 290, prog(t, ts2 + 0.7, 0.5), 12, 100, 320)
    else:
        cel_ = tbz <= t < tw_
        jump = abs(math.sin(t * 8)) * 34 if cel_ else 0
        for i, (x, hair, skin) in enumerate(((230, "hair", "skin"), (470, "dkhair", "skin2"))):
            usa(ctx, t, x, 800 - jump * (1 if i == 0 else 0.7), 0.6, "grin" if cel_ else ("shock" if t >= tw_ else "smile"),
                "cheer" if cel_ else ("shrug" if t >= tw_ else "down"), (0.4, -0.3), hair=hair, skin=skin)
        if cel_: confetti(ctx, t, 4, 50, tbz)
        ko = popin(t, w(5, "official") - 0.1, 0.35)
        official(ctx, t, 810, 790, 0.62 * ko, "smug", "point", (-0.5, -0.6), sx=-0.62 * ko)
        if t >= tback:
            rewind_icon(ctx, 810, 485, e_back(prog(t, tback, 0.3)) * 0.8)
        ta = w(5, "again")
        if t >= ta:
            k = e_back(prog(t, ta, 0.35))
            text(ctx, "AGAIN?!", W / 2, 640, int(120 * k) + 1, fill=C["yellow"], stroke=OUT, lw=12, shadow=8)

def scene4(ctx, t):
    tap = w(7, "appeal") - 0.15
    if t < tap:
        paint_bg(ctx, "court", court_bg)
        t51 = w(6, "51")
        so, uu = (51, 50) if t >= t51 else (49, 50)
        scoreboard(ctx, W / 2, 290, "USA", "USSR", uu, so, 0.9, None, "usa", "ussr")
        pill(ctx, W / 2, 470, "THIRD TRY", C["orange"], 48, popin(t, w(6, "third"), 0.3))
        hoop(ctx, 900, 600, 0.8)
        tl_, tlay = w(6, "long"), w(6, "layup")
        jumpb = 60 * math.sin(PI * prog(t, tlay - 0.1, 0.8)) if t >= tlay - 0.1 else 0
        ussr(ctx, t, 740, 800 - jumpb, 0.65, "grin" if t >= t51 else "smile", "lift" if t >= tl_ + 0.5 else "down", (0.6, -0.6))
        prot = t >= lstart(7) - 0.1
        usa(ctx, t, 300, 800, 0.65, "angry" if prot else ("shock" if t >= t51 else "nervous"), "down", (0.6, -0.3))
        if prot:
            sign(ctx, 470, 590, "PROTEST!", C["yellow"], popin(t, lstart(7), 0.3), 0.1 * math.sin(t * 6))
        if tl_ <= t < tlay:
            p = prog(t, tl_, tlay - tl_)
            basketball(ctx, lerp(80, 740, p), lerp(900, 710, p) - 420 * math.sin(PI * p), 34, t * 10)
        elif tlay <= t < tlay + 0.5:
            p = prog(t, tlay, 0.5)
            basketball(ctx, lerp(740, 900, p), lerp(700, 600, p) - 120 * math.sin(PI * p), 34, t * 10)
        elif tl_ + 0.5 <= t < tlay:
            pass
        if t >= t51:
            burst(ctx, W / 2, 290, prog(t, t51, 0.5), 12, 100, 320, C["red"])
    else:
        paint_bg(ctx, "hall", hall_bg)
        trj = w(7, "rejected")
        t3, t2 = wn(7, "three", 0), w(7, "two")
        k = popin(t, tap, 0.35)
        with at(ctx, W / 2, 560, k):
            panel(ctx, 0, 0, 920, 420, C["white"], r=36)
            text(ctx, "THE APPEAL", 0, -150, 50, fill=OUT, stroke=None, lw=0)
            for i in range(5):
                yes = i >= 3
                kk = popin(t, (t3 if not yes else t2) + (i % 3) * 0.12, 0.25) if t >= t3 - 0.01 else 0
                with at(ctx, -340 + i * 170, 40, 1.0):
                    rrect(ctx, -70, -90, 140, 180, 18); fs(ctx, hexc("F4F1FB"), lw=5)
                    if kk > 0.01:
                        with at(ctx, 0, 0, kk):
                            rrect(ctx, -60, -40, 120, 80, 14); fs(ctx, C["green"] if yes else C["red"], lw=5)
                            text(ctx, "YES" if yes else "NO", 0, 0, 40, fill=C["white"], stroke=OUT, lw=6)
        stamp_box(ctx, W / 2, 290, "REJECTED", e_back(prog(t, trj, 0.3)) * 1.0 if t >= trj else 0, -0.12, C["red"], 84)
        usa(ctx, t, 260, 900, 0.5, "angry", "shrug", (0.4, -0.4))
        usa(ctx, t, 820, 900, 0.5, "sad", "down", (-0.4, -0.4), hair="hair", skin="skin2")
        if t >= t2:
            text(ctx, "3 - 2", W / 2, 840, 80, fill=C["yellow"], stroke=OUT, lw=12)

def scene5(ctx, t):
    tv = w(9, "vault") - 0.2
    tc = w(9, "captain") - 0.15
    if t < tv:
        paint_bg(ctx, "court", court_bg)
        tr, tall = w(8, "refuse"), w(8, "all")
        usa(ctx, t, 300, 800, 0.7, "angry", "wave" if t >= tr else "down", (0.6, 0))
        km = popin(t, lstart(8), 0.35) * (1 - e_in(prog(t, tall - 0.1, 0.3)))
        medal(ctx, 760, 760 + 10 * math.sin(t * 3), km * 1.2, "silver", "2")
        if t >= tr:
            speech(ctx, 360, 430, 400, 130, "NO THANKS!", 46, tail=(-1, 1), fill=C["white"])
        for i in range(12):
            kk = popin(t, tall + i * 0.07, 0.25)
            if kk <= 0.01: continue
            x = 640 + (i % 4) * 110; y = 640 + (i // 4) * 150
            medal(ctx, x, y + 6 * math.sin(t * 3 + i), kk * 0.42, "silver")
            ctx.move_to(x - 30, y - 30); ctx.line_to(x + 30, y + 30); ctx.move_to(x + 30, y - 30); ctx.line_to(x - 30, y + 30)
            fs(ctx, None, stroke=C["red"], lw=10 * kk)
        if t >= tall:
            pill(ctx, 750, 520, "ALL 12", C["red"], 50, popin(t, tall, 0.3))
    elif t < tc:
        paint_bg(ctx, "hall", hall_bg)
        k = popin(t, tv, 0.4)
        with at(ctx, W / 2, 680, k):
            ellipse(ctx, 12, 14, 330, 330); fs(ctx, OUT, None)
            ellipse(ctx, 0, 0, 330, 330); fs(ctx, C["silver"], lw=10)
            ellipse(ctx, 0, 0, 250, 250); fs(ctx, C["silversh"], lw=6)
            for i in range(8):
                a = i * PI / 4
                ellipse(ctx, 290 * math.cos(a), 290 * math.sin(a), 16, 16); fs(ctx, C["grey"], lw=4)
            with at(ctx, 0, 0, 1.0, t * 1.5):
                for i in range(3):
                    a = i * 2 * PI / 3
                    thick_line(ctx, [(0, 0), (150 * math.cos(a), 150 * math.sin(a))], C["grey"], 26, 6)
                ellipse(ctx, 0, 0, 56, 56); fs(ctx, C["grey"], lw=7)
            text(ctx, "12 MEDALS", 0, 210, 44, fill=OUT, stroke=None, lw=0)
        flag(ctx, "swiss", 860, 300, popin(t, w(9, "switzerland"), 0.3) * 0.55, 0.08)
        pill(ctx, 300, 300, "LAUSANNE", C["red"], 40, popin(t, w(9, "switzerland") + 0.15, 0.3))
    else:
        paint_bg(ctx, "hall", hall_bg)
        usa(ctx, t, 290, 760, 0.72, "angry" if t >= w(9, "never") else "smile", "hold", (0.6, 0.3), hair="greyhair", armb=True)
        name_tag(ctx, 290, 1110, "THE CAPTAIN", None, popin(t, tc + 0.1, 0.3) * 0.8, size=38)
        k = popin(t, w(9, "will") - 0.2, 0.35)
        if k > 0.01:
            with at(ctx, 750, 680, k, 0.05):
                panel(ctx, 0, 0, 440, 560, C["cream"], r=20)
                for sy in (-280, 280):
                    ellipse(ctx, 0, sy, 230, 26); fs(ctx, hexc("F0D9A8"), lw=6)
                text(ctx, "MY WILL", 0, -200, 52, fill=OUT, stroke=None, lw=0)
                lines = [("MY FAMILY", "family"), ("CAN NEVER", "never"), ("ACCEPT", "accept"), ("THE MEDAL", "HIS2")]
                for i, (ln, wd) in enumerate(lines):
                    pp = prog(t, (wn(9, "his", 1) if wd == "HIS2" else w(9, wd)) - 0.1, 0.4)
                    if pp <= 0: continue
                    ctx.save(); rrect(ctx, -200, -100 + i * 80, 400 * pp, 70, 0); ctx.clip()
                    text(ctx, ln, 0, -66 + i * 80, 40, fill=C["red"] if wd == "never" else OUT, stroke=None, lw=0)
                    ctx.restore()
                with at(ctx, 170 + 10 * math.sin(t * 9), 160, 1.0, 0.6):
                    ctx.move_to(0, -120); ctx.curve_to(40, -80, 30, 0, 0, 40); ctx.curve_to(-20, 0, -30, -80, 0, -120); ctx.close_path(); fs(ctx, C["white"], lw=6)

def scene6(ctx, t):
    rays(ctx, W / 2, 700, 16, hexc("FFC94D"), hexc("FFD66E"), rot=t * 0.1)
    rrect(ctx, -20, 1000, W + 40, 900, 0); fs(ctx, hexc("E7A867"), lw=8)
    for i in range(5):
        x = 140 + i * 200
        k = popin(t, lstart(10) + i * 0.1, 0.3)
        usa(ctx, t, x, 760 + (i % 2) * 20, 0.46 * k, "smug", "flex", (0, 0), hair=["hair", "dkhair", "dkhair", "hair", "dkhair"][i],
            skin=["skin", "skin2", "skin", "skin3", "skin2"][i])
    pill(ctx, W / 2, 330, "THE ONLY TEAM EVER", C["red"], 54, popin(t, w(10, "only"), 0.35))
    km = popin(t, w(10, "medals") - 0.1, 0.35)
    if km > 0.01:
        medal(ctx, W / 2, 560, km * 0.9, "silver")
        ctx.move_to(W / 2 - 70, 490); ctx.line_to(W / 2 + 70, 630); ctx.move_to(W / 2 + 70, 490); ctx.line_to(W / 2 - 70, 630)
        fs(ctx, None, stroke=C["red"], lw=18 * km)
    end_card(ctx, t, w(11, "which") - 0.15)

def scene7(ctx, t):
    thanks_page(ctx, t, len(TL_LINES) - 1, BOUND[7])

SCENES = {1: scene1, 2: scene2, 3: scene3, 4: scene4, 5: scene5, 6: scene6, 7: scene7}
draw_frame = make_draw_frame(SCENES)
