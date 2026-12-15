"""Shared props, flags, backgrounds and end card for the batch of videos."""
import math, random
import cairocffi as cairo
from lib import *
from tl import w, lstart, lend, BOUND, TOTAL, LINES as TL_LINES, norm

C.update(
    dkred=hexc("C8102E"), cblue=hexc("74ACDF"), cblsh=hexc("4F8CC4"), suit=hexc("3A3F5C"), suitsh=hexc("2A2E45"),
    green2=hexc("2FB36B"), green2sh=hexc("1F8A50"), nurse=hexc("F4F7FF"), lab=hexc("BFE9FF"),
    rbyellow=hexc("FFD200"), maroon=hexc("8A2944"), tan=hexc("D9A066"), tansh=hexc("B98048"),
    grass1=hexc("6CC16A"), grass2=hexc("5EB35C"), track=hexc("D9654B"), tracksh=hexc("BF5038"),
)
SHADE.update(gold=C["goldsh"], white=hexc("D8D4E6"), dkred=hexc("9E0C24"), cblue=C["cblsh"], suit=C["suitsh"],
             green2=C["green2sh"], navy=hexc("1F2866"), orange=C["oshade"], black=hexc("0E0B16"), nurse=hexc("CFD6EA"),
             tan=C["tansh"], purple=hexc("6B4FD0"), grey=C["greysh"], maroon=hexc("6A1F34"), rbyellow=hexc("E0B400"))

_bg = {}
def paint_bg(ctx, name, fn):
    if name not in _bg:
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); fn(c); _bg[name] = s
    ctx.set_source_surface(_bg[name], 0, 0); ctx.paint()

def ws(li, word):
    return [x["s"] for x in TL_LINES[li]["words"] if norm(x["w"]).startswith(norm(word))]

def wn(li, word, n):
    """start time of the n-th word in line li starting with `word`"""
    return ws(li, word)[n]

def pill(ctx, x, y, txt, col, size=40, s=1.0, tcol=None, rot=0.0):
    if s <= 0.01: return
    with at(ctx, x, y, s, rot):
        wd = text_w(ctx, txt, size) + 56; h = size * 1.7
        rrect(ctx, -wd / 2 + 6, -h / 2 + 8, wd, h, h / 2); fs(ctx, OUT, None)
        rrect(ctx, -wd / 2, -h / 2, wd, h, h / 2); fs(ctx, col, lw=6)
        text(ctx, txt, 0, 0, size, fill=tcol or C["white"], stroke=OUT if tcol is None else None, lw=8 if tcol is None else 0)

def heart(ctx, x, y, r, col=None, a=1.0, lw=5):
    col = col or C["red"]
    ctx.move_to(x, y + r * 0.9)
    ctx.curve_to(x - r * 1.4, y, x - r * 0.9, y - r * 1.1, x, y - r * 0.4)
    ctx.curve_to(x + r * 0.9, y - r * 1.1, x + r * 1.4, y, x, y + r * 0.9); ctx.close_path()
    fs(ctx, col, lw=lw, a=a)

def panel(ctx, x, y, wd, h, col, r=30, lw=8, sh=10):
    rrect(ctx, x - wd / 2 + sh, y - h / 2 + sh + 2, wd, h, r); fs(ctx, OUT, None)
    rrect(ctx, x - wd / 2, y - h / 2, wd, h, r); fs(ctx, col, lw=lw)

# ---------------- flags ----------------
def _cross(ctx, col, cx=-40, th=40, W_=300, H_=200, ox=-150, oy=-100):
    rrect(ctx, ox, -th / 2, W_, th, 0); setc(ctx, col); ctx.fill()
    rrect(ctx, cx - th / 2, oy, th, H_, 0); ctx.fill()

def flag(ctx, kind, x, y, s=1.0, rot=0.0):
    if s <= 0.01: return
    with at(ctx, x, y, s, rot):
        rrect(ctx, -150 + 8, -100 + 10, 300, 200, 8); fs(ctx, OUT, None)
        ctx.save(); rrect(ctx, -150, -100, 300, 200, 8); ctx.clip()
        def hz(cols):
            n = len(cols)
            for i, col in enumerate(cols):
                rrect(ctx, -150, -100 + i * 200 / n, 300, 200 / n + 1, 0); setc(ctx, col); ctx.fill()
        def vt(cols):
            n = len(cols)
            for i, col in enumerate(cols):
                rrect(ctx, -150 + i * 300 / n, -100, 300 / n + 1, 200, 0); setc(ctx, col); ctx.fill()
        red, white, blue = hexc("D62B3A"), C["white"], hexc("1F3A93")
        if kind == "denmark":
            setc(ctx, hexc("C8102E")); ctx.paint(); _cross(ctx, white, -45, 34)
        elif kind == "sweden":
            setc(ctx, hexc("1E5AA8")); ctx.paint(); _cross(ctx, hexc("FECC02"), -45, 36)
        elif kind == "germany":
            hz([hexc("1E1A2B"), hexc("DD0000"), hexc("FFCE00")])
        elif kind == "england":
            setc(ctx, white); ctx.paint(); _cross(ctx, red, 0, 44)
        elif kind == "france":
            vt([blue, white, red])
        elif kind == "netherlands":
            hz([hexc("AE1C28"), white, hexc("21468B")])
        elif kind == "yugoslavia":
            hz([hexc("1F3A93"), white, red])
            star(ctx, 0, 0, 48, 20, 5, -PI / 2); fs(ctx, red, lw=5)
        elif kind == "usa":
            for i in range(13):
                rrect(ctx, -150, -100 + i * 200 / 13, 300, 200 / 13 + 1, 0); setc(ctx, red if i % 2 == 0 else white); ctx.fill()
            rrect(ctx, -150, -100, 130, 108, 0); setc(ctx, hexc("2B3990")); ctx.fill()
            for r_ in range(4):
                for c_ in range(5):
                    star(ctx, -136 + c_ * 26 + (r_ % 2) * 6, -84 + r_ * 26, 7, 3, 5, -PI / 2); setc(ctx, white); ctx.fill()
        elif kind == "ussr":
            setc(ctx, hexc("CC2229")); ctx.paint()
            star(ctx, -95, -60, 26, 11, 5, -PI / 2); fs(ctx, hexc("FFD23F"), None)
        elif kind == "swiss":
            setc(ctx, hexc("DA291C")); ctx.paint()
            rrect(ctx, -18, -62, 36, 124, 0); setc(ctx, white); ctx.fill(); rrect(ctx, -62, -18, 124, 36, 0); ctx.fill()
        elif kind == "uk":
            setc(ctx, hexc("1F3A93")); ctx.paint()
            for sgn in (1, -1):
                ctx.move_to(-150, -100 * sgn); ctx.line_to(150, 100 * sgn); setc(ctx, white); ctx.set_line_width(40); ctx.stroke()
                ctx.move_to(-150, -100 * sgn); ctx.line_to(150, 100 * sgn); setc(ctx, red); ctx.set_line_width(14); ctx.stroke()
            _cross(ctx, white, 0, 64); _cross(ctx, red, 0, 36)
        elif kind == "scotland":
            setc(ctx, hexc("005EB8")); ctx.paint()
            for sgn in (1, -1):
                ctx.move_to(-150, -100 * sgn); ctx.line_to(150, 100 * sgn); setc(ctx, white); ctx.set_line_width(36); ctx.stroke()
        elif kind == "australia":
            setc(ctx, hexc("012169")); ctx.paint()
            with at(ctx, -75, -50, 0.5):
                for sgn in (1, -1):
                    ctx.move_to(-150, -100 * sgn); ctx.line_to(150, 100 * sgn); setc(ctx, white); ctx.set_line_width(40); ctx.stroke()
                    ctx.move_to(-150, -100 * sgn); ctx.line_to(150, 100 * sgn); setc(ctx, red); ctx.set_line_width(14); ctx.stroke()
                _cross(ctx, white, 0, 64); _cross(ctx, red, 0, 36)
            star(ctx, -75, 50, 30, 14, 7, -PI / 2); setc(ctx, white); ctx.fill()
            for (sx_, sy_, r_) in ((75, 68, 16), (75, -62, 16), (30, -12, 15), (118, -24, 15), (95, 14, 8)):
                star(ctx, sx_, sy_, r_, r_ * 0.45, 7 if r_ > 10 else 5, -PI / 2); setc(ctx, white); ctx.fill()
        elif kind == "canada":
            vt([hexc("D52B1E"), white, white, hexc("D52B1E")])
            pts = [(0, -62), (10, -40), (26, -46), (20, -12), (44, -30), (40, -14), (58, -10), (46, 4), (52, 14), (14, 8), (6, 18), (6, 48), (-6, 48),
                   (-6, 18), (-14, 8), (-52, 14), (-46, 4), (-58, -10), (-40, -14), (-44, -30), (-20, -12), (-26, -46), (-10, -40)]
            poly(ctx, pts); setc(ctx, hexc("D52B1E")); ctx.fill()
        elif kind == "argentina":
            hz([C["cblue"], white, C["cblue"]])
            ctx.new_sub_path(); ctx.arc(0, 0, 22, 0, 2 * PI); fs(ctx, hexc("F6B40E"), stroke=hexc("85340A"), lw=4)
        elif kind == "greece":
            for i in range(9):
                rrect(ctx, -150, -100 + i * 200 / 9, 300, 200 / 9 + 1, 0); setc(ctx, hexc("0D5EAF") if i % 2 == 0 else white); ctx.fill()
            rrect(ctx, -150, -100, 112, 112, 0); setc(ctx, hexc("0D5EAF")); ctx.fill()
            rrect(ctx, -150, -100 + 44, 112, 24, 0); setc(ctx, white); ctx.fill(); rrect(ctx, -150 + 44, -100, 24, 112, 0); ctx.fill()
        elif kind == "nigeria":
            vt([hexc("008751"), white, hexc("008751")])
        elif kind == "romania":
            vt([hexc("002B7F"), hexc("FCD116"), hexc("CE1126")])
        elif kind == "spain":
            hz([hexc("AA151B"), hexc("F1BF00"), hexc("F1BF00"), hexc("AA151B")])
        elif kind == "singapore":
            hz([hexc("EF3340"), white])
            ctx.new_sub_path(); ctx.arc(-95, -50, 34, 0, 2 * PI); setc(ctx, white); ctx.fill()
            ctx.new_sub_path(); ctx.arc(-82, -50, 32, 0, 2 * PI); setc(ctx, hexc("EF3340")); ctx.fill()
            for i in range(5):
                a = -PI / 2 + i * 2 * PI / 5
                star(ctx, -58 + 20 * math.cos(a), -50 + 20 * math.sin(a), 8, 3.4, 5, -PI / 2); setc(ctx, white); ctx.fill()
        ctx.restore()
        rrect(ctx, -150, -100, 300, 200, 8); fs(ctx, None, lw=8)

# ---------------- characters ----------------
def player(ctx, t, x, y, s, jersey="red", stripe="white", skin="skin", hair="dkhair", expr="smile", pose="down", look=(0, 0),
           number=None, beard=False, shorts="black", sx=None, rot=0.0, sweat=0.0, tears=0.0, blink=False, legs=True, hairless=False):
    if s <= 0.01: return
    with at(ctx, x, y, s, rot, sx=sx):
        person(ctx, t, expr=expr, look=look, pose=pose, jersey=jersey, stripe=stripe, helmet=False, skin=skin, hair=not hairless,
               hair_col=hair, beard=beard, shorts=shorts, sweat=sweat, number=number, tears=tears, blink=blink, legs=legs)

def shades(ctx, col=None):
    """sunglasses in head coordinates"""
    col = col or C["black"]
    for sx in (-1, 1):
        rrect(ctx, sx * 23 - 28, -30, 56, 40, 14); fs(ctx, col, lw=6)
        ctx.move_to(sx * 23 - 14, -20); ctx.line_to(sx * 23 - 2, -22); fs(ctx, None, stroke=C["white"], lw=5, a=0.6)
    ctx.move_to(-6, -14); ctx.line_to(6, -14); fs(ctx, None, lw=6)
    for sx in (-1, 1):
        ctx.move_to(sx * 51, -16); ctx.line_to(sx * 64, -12); fs(ctx, None, lw=6)

def curls(ctx, col="dkhair"):
    """big curly hair (head coordinates) drawn on top of the head"""
    c_, s_ = C[col], C.get(col + "sh", C["hairsh"])
    pts = [(-66, -18), (-70, -52), (-50, -84), (-18, -100), (18, -100), (50, -84), (70, -52), (66, -18)]
    for (px, py) in pts:
        ctx.new_sub_path(); ctx.arc(px, py, 30, 0, 2 * PI)
    setc(ctx, OUT); ctx.set_line_width(14); ctx.stroke_preserve(); setc(ctx, c_); ctx.fill()
    ctx.move_to(-60, -30); ctx.curve_to(-40, -70, 40, -70, 60, -30); ctx.line_to(60, -60); ctx.line_to(-60, -60); ctx.close_path(); setc(ctx, c_); ctx.fill()
    for (px, py) in pts[1:-1]:
        ctx.new_sub_path(); ctx.arc(px + 6, py + 6, 10, 0, 2 * PI)
    setc(ctx, s_); ctx.fill()

def cap_hat(ctx, col="red", brim=1):
    """baseball cap in head coordinates"""
    ctx.move_to(-64, -30); ctx.curve_to(-64, -110, 64, -110, 64, -30); ctx.close_path(); fs(ctx, C[col], lw=7)
    ctx.move_to(-10 * brim, -34); ctx.curve_to(40 * brim, -44, 100 * brim, -36, 110 * brim, -22); ctx.line_to(-10 * brim, -22); ctx.close_path(); fs(ctx, C[col], lw=7)

def glasses(ctx):
    for sx in (-1, 1):
        ctx.new_sub_path(); ctx.arc(sx * 23, -8, 30, 0, 2 * PI); fs(ctx, None, lw=6)
    ctx.move_to(-7, -10); ctx.line_to(7, -10); fs(ctx, None, lw=6)

def armband(ctx, x=-104, y=150, txt="C"):
    with at(ctx, x, y, 1.0, 0.2):
        rrect(ctx, -26, -20, 52, 40, 8); fs(ctx, C["yellow"], lw=5)
        text(ctx, txt, 0, 0, 30, fill=OUT, stroke=None, lw=0)

# ---------------- balls & props ----------------
def football(ctx, x, y, r=40, rot=0.0):
    with at(ctx, x, y, r / 40, rot):
        ellipse(ctx, 0, 0, 40, 40); fs(ctx, C["white"], lw=6)
        def pent(cx, cy, rr, a0):
            poly(ctx, [(cx + rr * math.cos(a0 + i * 2 * PI / 5), cy + rr * math.sin(a0 + i * 2 * PI / 5)) for i in range(5)])
        ctx.save(); ellipse(ctx, 0, 0, 40, 40); ctx.clip()
        pent(0, 0, 13, -PI / 2); setc(ctx, OUT); ctx.fill()
        for i in range(5):
            a = -PI / 2 + PI / 5 + i * 2 * PI / 5
            pent(38 * math.cos(a), 38 * math.sin(a), 13, a + PI); setc(ctx, OUT); ctx.fill()
        ctx.restore()
        ellipse(ctx, 0, 0, 40, 40); fs(ctx, None, lw=6)

def basketball(ctx, x, y, r=40, rot=0.0):
    with at(ctx, x, y, r / 40, rot):
        ellipse(ctx, 0, 0, 40, 40); fs(ctx, C["orange"], lw=6)
        ctx.move_to(-40, 0); ctx.line_to(40, 0); ctx.move_to(0, -40); ctx.line_to(0, 40); fs(ctx, None, lw=4)
        ctx.move_to(-28, -28); ctx.curve_to(-10, -10, -10, 10, -28, 28); ctx.move_to(28, -28); ctx.curve_to(10, -10, 10, 10, 28, 28); fs(ctx, None, lw=4)

def tball(ctx, x, y, r=30, rot=0.0):
    with at(ctx, x, y, r / 30, rot):
        ellipse(ctx, 0, 0, 30, 30); fs(ctx, hexc("D7F25A"), lw=5)
        ctx.move_to(-28, -10); ctx.curve_to(-8, -4, -8, 4, -28, 10); ctx.move_to(28, -10); ctx.curve_to(8, -4, 8, 4, 28, 10)
        fs(ctx, None, stroke=C["white"], lw=5)

def medal(ctx, x, y, s=1.0, col="silver", txt=None, rot=0.0):
    if s <= 0.01: return
    with at(ctx, x, y, s, rot):
        poly(ctx, [(-34, -150), (-6, -150), (14, -50), (-14, -50)]); fs(ctx, C["blue"], lw=5)
        poly(ctx, [(34, -150), (6, -150), (-14, -50), (14, -50)]); fs(ctx, C["red"], lw=5)
        cc, cs = (C["silver"], C["silversh"]) if col == "silver" else (C["gold"], C["goldsh"])
        ellipse(ctx, 0, 0, 58, 58); fs(ctx, cc, lw=7)
        ellipse(ctx, 0, 0, 40, 40); fs(ctx, None, stroke=cs, lw=6)
        if txt: text(ctx, txt, 0, 2, 34, fill=OUT, stroke=None, lw=0)

def digital(ctx, x, y, txt, s=1.0, col=None, bg=None, size=110, wd=None):
    if s <= 0.01: return
    with at(ctx, x, y, s):
        wd = wd or text_w(ctx, txt, size) + 80
        panel(ctx, 0, 0, wd, size * 1.5, bg or C["black"], r=24)
        text(ctx, txt, 0, 4, size, fill=col or hexc("FF6B5E"), stroke=None, lw=0)

def scoreboard(ctx, x, y, l, r, ls, rs, s=1.0, top=None, lflag=None, rflag=None, wd=820, top_col=None):
    if s <= 0.01: return
    with at(ctx, x, y, s):
        panel(ctx, 0, 0, wd, 200, C["black"], r=30)
        for sx, nm, sc, fl in ((-1, l, ls, lflag), (1, r, rs, rflag)):
            if fl: flag(ctx, fl, sx * (wd / 2 - 90), -30, 0.36)
            text(ctx, nm, sx * (wd / 2 - 90), 52, 40, fill=C["white"], stroke=None, lw=0)
            text(ctx, str(sc), sx * 110, 8, 110, fill=C["yellow"], stroke=None, lw=0)
        text(ctx, "-", 0, 4, 90, fill=C["white"], stroke=None, lw=0)
        if top:
            pill(ctx, 0, -118, top, top_col or C["red"], 38)

def calendar(ctx, x, y, top, big, s=1.0, rot=0.0, col=None):
    if s <= 0.01: return
    with at(ctx, x, y, s, rot):
        panel(ctx, 0, 0, 240, 250, C["white"], r=22)
        ctx.save(); rrect(ctx, -120, -125, 240, 250, 22); ctx.clip()
        rrect(ctx, -120, -125, 240, 80, 0); setc(ctx, col or C["red"]); ctx.fill(); ctx.restore()
        rrect(ctx, -120, -125, 240, 250, 22); fs(ctx, None, lw=8)
        for sx in (-1, 1):
            rrect(ctx, sx * 60 - 8, -145, 16, 46, 8); fs(ctx, C["grey"], lw=5)
        text(ctx, top, 0, -84, 36, fill=C["white"], stroke=None, lw=0)
        text(ctx, big, 0, 30, 96 if len(big) <= 3 else 64, fill=OUT, stroke=None, lw=0)

def suitcase(ctx, x, y, s=1.0, col="orange", rot=0.0):
    if s <= 0.01: return
    with at(ctx, x, y, s, rot):
        rrect(ctx, -36, -120, 72, 50, 14); fs(ctx, None, lw=10)
        rrect(ctx, -110, -90, 220, 160, 20); fs(ctx, C[col], lw=7)
        for sx in (-1, 1):
            rrect(ctx, sx * 60 - 8, -90, 16, 160, 0); fs(ctx, SHADE.get(col, C["brown"]), lw=4)
        sparkle(ctx, 70, -50, 14, 0.7)

def phone(ctx, x, y, s=1.0, ring=0.0):
    if s <= 0.01: return
    jig = 10 * math.sin(ring * 60) if ring > 0 else 0
    with at(ctx, x + jig, y, s, 0.05 * math.sin(ring * 50) if ring > 0 else 0):
        rrect(ctx, -70, -130, 140, 260, 26); fs(ctx, C["black"], lw=7)
        rrect(ctx, -54, -104, 108, 190, 10); fs(ctx, C["teal"], lw=4)
        ellipse(ctx, 0, 0, 30, 30); fs(ctx, C["green"], lw=5)
        text(ctx, "☎", 0, 2, 30, fill=C["white"], stroke=None, lw=0, font="DejaVu Sans")
        if ring > 0:
            for i in range(3):
                rr = 110 + i * 34 + 12 * math.sin(ring * 20)
                for sgn in (-1, 1):
                    ac = -PI / 2 + sgn * 0.95
                    ctx.new_sub_path(); ctx.arc(0, -20, rr, ac - 0.3, ac + 0.3); fs(ctx, None, lw=7)

def spot(ctx, x, y, wd, a=0.35):
    g = cairo.RadialGradient(x, y, 10, x, y, wd)
    g.add_color_stop_rgba(0, 1, 1, 0.85, a); g.add_color_stop_rgba(1, 1, 1, 0.85, 0)
    ctx.set_source(g); ctx.paint()

def qmark(ctx, x, y, s=1.0, col=None, rot=0.0):
    if s <= 0.01: return
    text(ctx, "?", x, y, int(120 * s), fill=col or C["yellow"], stroke=OUT, lw=10)

def stars_ring(ctx, x, y, t, r=80, n=5):
    for i in range(n):
        a = t * 4 + i * 2 * PI / n
        star(ctx, x + r * math.cos(a), y + 0.4 * r * math.sin(a), 18, 8, 5, -PI / 2); fs(ctx, C["yellow"], lw=4)

# ---------------- backgrounds ----------------
def crowd_stands(c, y0=420, rows=4, base=hexc("3B4BA8"), seed=3, alpha=0.5, night=False):
    r = random.Random(seed)
    rrect(c, -20, y0, W + 40, rows * 72 + 50, 0); setc(c, base); c.fill()
    for row in range(rows):
        for i in range(19):
            x = i * 58 + (row % 2) * 29 + r.uniform(-5, 5)
            ellipse(c, x, y0 + 40 + row * 72, 17, 19)
            setc(c, r.choice([C["yellow"], C["pink"], C["white"], C["teal"], C["orange"]]), alpha); c.fill()

def stadium_bg(c, sky=("7FD3EE", "CDEFFA"), ground=("5CB85C", "52AC52"), stands=True, night=False, lines=True):
    vgrad(c, hexc(sky[0]), hexc(sky[1]), 0, 700)
    if night:
        rr = random.Random(9)
        for i in range(40):
            sparkle(c, rr.uniform(0, W), rr.uniform(40, 380), rr.uniform(4, 9), 0.8)
    if stands:
        crowd_stands(c, 420, 4, hexc("2E3A84") if night else hexc("3B4BA8"))
        rrect(c, -20, 740, W + 40, 30, 0); fs(c, C["white"], lw=6)
    rrect(c, -20, 760, W + 40, 1200, 0); setc(c, hexc(ground[0])); c.fill()
    for i in range(0, 14):
        if i % 2 == 0:
            rrect(c, -20, 760 + i * 90, W + 40, 90, 0); setc(c, hexc(ground[1])); c.fill()
    if lines:
        c.move_to(-20, 900); c.line_to(W + 20, 900); setc(c, C["white"], 0.8); c.set_line_width(8); c.stroke()

def floodlights(c, xs=(120, 960), y=250):
    for x in xs:
        rrect(c, x - 8, y, 16, 200, 4); fs(c, C["grey"], lw=5)
        rrect(c, x - 70, y - 60, 140, 70, 10); fs(c, C["grey"], lw=6)
        for i in range(3):
            ellipse(c, x - 42 + i * 42, y - 25, 16, 16); fs(c, hexc("FFF6C2"), lw=4)
        g = cairo.RadialGradient(x, y - 25, 10, x, y - 25, 260)
        g.add_color_stop_rgba(0, 1, 1, 0.8, 0.45); g.add_color_stop_rgba(1, 1, 1, 0.8, 0)
        c.set_source(g); c.paint()

def end_card(ctx, t, te, title1="WHICH STORY", title2="NEXT?", foot="TELL US IN THE COMMENTS"):
    if t < te: return
    kk = e_out(prog(t, te, 0.35))
    setc(ctx, OUT, 0.72 * kk); ctx.paint()
    with at(ctx, W / 2, lerp(1400, 560, e_back(prog(t, te, 0.5), 1.5)), 1.0):
        rrect(ctx, -430 + 10, -300 + 12, 860, 600, 50); fs(ctx, OUT, None)
        rrect(ctx, -430, -300, 860, 600, 50); fs(ctx, C["offwhite"], lw=9)
        text(ctx, title1, 0, -190, 84, fill=OUT, stroke=None, lw=0)
        text(ctx, title2, 0, -95, 110, fill=C["red"], stroke=None, lw=0)
        speech(ctx, -60, 70, 300, 150, "", 40, tail=(-1, 1), fill=C["yellow"])
        for i in range(3):
            yy = 70 - 14 * max(0, math.sin(t * 8 - i * 0.8))
            ellipse(ctx, -140 + i * 80, yy, 20, 20); fs(ctx, OUT, None)
        ay = 200 + 20 * abs(math.sin(t * 6))
        with at(ctx, 270, ay - 130, 0.85):
            poly(ctx, [(-30, -60), (30, -60), (30, 20), (64, 20), (0, 90), (-64, 20), (-30, 20)]); fs(ctx, C["teal"], lw=7)
        text(ctx, foot, 0, 232, 34, fill=OUT, stroke=None, lw=0)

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

def follow_page(ctx, t, li, t0):
    vgrad(ctx, hexc("1E1A2B"), hexc("2E2552"), 0, H)
    rr = random.Random(7)
    for i in range(36):
        sparkle(ctx, rr.uniform(0, W), rr.uniform(60, 1200), rr.uniform(5, 11) * (0.6 + 0.4 * abs(math.sin(t * 2 + i))), 0.7)
    k = e_back(prog(t, t0 + 0.05, 0.4))
    text(ctx, "FOLLOW", W / 2, 250, int(96 * k) + 1, fill=C["yellow"], stroke=OUT, lw=12, shadow=8)
    k2 = e_back(prog(t, w(li, "vulgarized") - 0.05, 0.4))
    sz = 116
    while text_w(ctx, "VULGARIZED SPORT", sz) > 980: sz -= 4
    text(ctx, "VULGARIZED SPORT", W / 2, 380, int(sz * k2) + 1, fill=C["white"], stroke=OUT, lw=14, shadow=10)
    for i, (name, handle, col, ico, wd) in enumerate(FOLLOW):
        kk = popin(t, w(li, wd) - 0.1, 0.35)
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


def follow_cta(ctx, t, cta, y=360):
    """Small 'follow us' card shown while the call-to-action after the hook is spoken (added automatically)."""
    s, e = cta["s"], cta["e"]
    if t < s - 0.15 or t > e + 0.6: return
    k = popin(t, s - 0.15, 0.4) * (1 - e_in(prog(t, e + 0.3, 0.3)))
    if k <= 0.01: return
    with at(ctx, W / 2, y, k):
        panel(ctx, 0, 0, 880, 210, C["offwhite"], r=46)
        bp = 1 + 0.08 * math.sin(t * 9)
        with at(ctx, -320, 0, bp):
            ellipse(ctx, 0, 0, 72, 72); fs(ctx, C["red"], lw=7)
            rrect(ctx, -11, -40, 22, 80, 10); fs(ctx, C["white"], None)
            rrect(ctx, -40, -11, 80, 22, 10); fs(ctx, C["white"], None)
        text(ctx, "FOLLOW US", 70, -32, 72, fill=OUT, stroke=None, lw=0)
        text(ctx, "for more crazy sports stories!", 70, 42, 34, fill=C["pshade"], stroke=None, lw=0, font=FONT_P, bold=True, italic=True)
    for i in range(3):
        hp_ = prog(t, s + 0.15 + i * 0.35, 1.1)
        if 0 < hp_ < 1:
            heart(ctx, W / 2 + 330 + 40 * math.sin(hp_ * 6 + i), y - 60 - 220 * hp_, 22 + 6 * i, C["red"], a=1 - hp_)


FOLLOWER_PLAT = [("tiktok", "TIKTOK", C["teal"], ico_note), ("instagram", "INSTAGRAM", C["pink"], ico_camera)]

def thanks_page(ctx, t, li, t0):
    """End page: thanks the newest followers listed in followers.json (voice line from follow.thanks_line)."""
    from follow import load
    F = load()
    vgrad(ctx, hexc("1E1A2B"), hexc("2E2552"), 0, H)
    rr = random.Random(7)
    for i in range(36):
        sparkle(ctx, rr.uniform(0, W), rr.uniform(60, 1200), rr.uniform(5, 11) * (0.6 + 0.4 * abs(math.sin(t * 2 + i))), 0.7)
    k = e_back(prog(t, t0 + 0.05, 0.4))
    text(ctx, "THANK YOU", W / 2, 240, int(124 * k) + 1, fill=C["yellow"], stroke=OUT, lw=14, shadow=10)
    k2 = e_back(prog(t, t0 + 0.3, 0.4))
    text(ctx, "NEW FOLLOWERS!", W / 2, 370, int(92 * k2) + 1, fill=C["white"], stroke=OUT, lw=12, shadow=8)
    groups = [(lab, col, ico, F[key]) for key, lab, col, ico in FOLLOWER_PLAT if F.get(key)]

    def when(handle, i):
        try: return w(li, handle) - 0.1
        except (KeyError, IndexError): return t0 + 0.6 + i * 0.35

    if groups:
        two = len(groups) == 2
        row, fsz, top = (70, 44, 470) if two else (100, 56, 520)
        y = top
        n = 0
        for gi, (lab, col, ico, items) in enumerate(groups):
            h = (110 if two else 140) + row * len(items)
            kk = popin(t, t0 + 0.45 + gi * 0.2, 0.35)
            if kk > 0.01:
                with at(ctx, W / 2, y + h / 2, kk):
                    panel(ctx, 0, 0, 900, h, C["offwhite"], r=40)
                    hy = -h / 2 + (55 if two else 70)
                    ellipse(ctx, -370, hy, 40, 40); fs(ctx, col, lw=5)
                    with at(ctx, -370, hy, 0.75): ico(ctx)
                    text(ctx, lab, -310, hy + 2, 44 if two else 50, fill=OUT, stroke=None, lw=0, align="l")
                    for i, x in enumerate(items):
                        ki = popin(t, when(x["handle"], n + i), 0.3)
                        if ki <= 0.01: continue
                        ry = hy + (row if two else row * 1.05) * (i + 1)
                        with at(ctx, 0, ry, ki):
                            text(ctx, "@" + x["handle"], -300, 0, fsz, fill=col if col != C["pink"] else C["pshade"], stroke=None, lw=0,
                                 align="l", font=FONT_P, bold=True)
                            heart(ctx, 360, 0, 22 + 3 * math.sin(t * 6 + i), C["red"])
            n += len(items)
            y += h + 34
        if not two:
            kf = popin(t, t0 + 1.0, 0.35)
            if kf > 0.01:
                with at(ctx, W / 2, 1120, kf):
                    rrect(ctx, -300, -40, 600, 80, 40); fs(ctx, C["red"], lw=6)
                    text(ctx, "+ FOLLOW @vulgarized.sport", 0, 2, 32, fill=C["white"], stroke=None, lw=0)
    else:
        kh = popin(t, t0 + 0.45, 0.45)
        if kh > 0.01:
            heart(ctx, W / 2, 700, 190 * kh * (1 + 0.05 * math.sin(t * 6)), C["red"], lw=10)
        for i, (key, lab, col, ico) in enumerate(FOLLOWER_PLAT):
            kk = popin(t, t0 + 0.8 + i * 0.25, 0.35)
            if kk <= 0.01: continue
            with at(ctx, W / 2 + (-230 if i == 0 else 230), 1050, kk):
                panel(ctx, 0, 0, 400, 120, C["offwhite"], r=36)
                ellipse(ctx, -130, 0, 40, 40); fs(ctx, col, lw=5)
                with at(ctx, -130, 0, 0.75): ico(ctx)
                text(ctx, lab, 40, 2, 40, fill=OUT, stroke=None, lw=0)


def make_draw_frame(SCENES):
    def draw_frame(ctx, t, pages, lines):
        k = max(kk for kk, b in BOUND.items() if b <= t and kk in SCENES)
        SCENES[k](ctx, t)
        if lines and lines[0].get("cta"): follow_cta(ctx, t, lines[0]["cta"])
        draw_captions(ctx, t, pages, lines)
        wipe(ctx, t, BOUND)
    return draw_frame

def hook_title(ctx, t, line1, line2, dur=1.8, y=330):
    """Big feed-readable title over the first frames, so the auto cover of the video shows a title.
    Call it at the END of scene1 (after everything else is drawn)."""
    if t >= dur + 0.3: return
    a = 1.0 if t < dur else 1 - (t - dur) / 0.3
    g = cairo.LinearGradient(0, 0, 0, 760)
    g.add_color_stop_rgba(0, 0.11, 0.09, 0.17, 0.78 * a); g.add_color_stop_rgba(1, 0.11, 0.09, 0.17, 0)
    ctx.set_source(g); ctx.rectangle(0, 0, W, 760); ctx.fill()
    sz = 150
    while text_w(ctx, line1, sz) > 980: sz -= 4
    text(ctx, line1, W / 2, y, sz, fill=C["yellow"], stroke=OUT, lw=18, shadow=10, a=a)
    sz2 = 110
    while text_w(ctx, line2, sz2) > 990: sz2 -= 4
    text(ctx, line2, W / 2, y + 150, sz2, fill=C["white"], stroke=OUT, lw=14, shadow=8, a=a)
