import math, random
from contextlib import contextmanager
import cairocffi as cairo

W, H = 1080, 1920
PI = math.pi

def hexc(h):
    h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))

OUT = hexc("2B2141")
C = dict(
    yellow=hexc("FFD23F"), yshade=hexc("E8A91B"), skin=hexc("F8C9A2"), skinsh=hexc("E8A27E"),
    blue=hexc("4A6CF7"), bshade=hexc("3249C4"), red=hexc("FF5A5F"), rshade=hexc("D33A48"),
    white=(1, 1, 1), offwhite=hexc("FFF8EC"), pink=hexc("FF8FB1"), pshade=hexc("E86C93"),
    purple=hexc("8E6CF0"), teal=hexc("2EC4B6"), orange=hexc("FF9F43"), oshade=hexc("E07B22"),
    green=hexc("6BCB77"), gshade=hexc("4AA35A"), dkgreen=hexc("2F8F4E"), black=hexc("1E1A2B"),
    grey=hexc("C9C4DA"), greysh=hexc("A39DB8"), cream=hexc("FFF1D6"), brown=hexc("A0622D"),
    navy=hexc("2D3A8C"), sky1=hexc("7FD6EC"), sky2=hexc("FFE2B8"), gold=hexc("FFC93C"), goldsh=hexc("E0A11B"),
    hair=hexc("E9C46A"), hairsh=hexc("C99E3F"), mint=hexc("BFF0E2"), lilac=hexc("D9CCFF"),
    skin2=hexc("A8693F"), skin2sh=hexc("8A5230"), skin3=hexc("F3C9A0"), skin3sh=hexc("DDA67C"),
    dkhair=hexc("2B2235"), dkhairsh=hexc("1B1524"), greyhair=hexc("BDB8C8"), greyhairsh=hexc("9993A8"),
    silver=hexc("D6D9E4"), silversh=hexc("A9AEC0"),
    skin4=hexc("C98A5C"), skin4sh=hexc("A96D43"), phblue=hexc("1F4FBF"), phred=hexc("E0323C"),
)

# ---------------- basics ----------------
def clamp(x, a=0.0, b=1.0): return a if x < a else b if x > b else x
def lerp(a, b, x): return a + (b - a) * x
def e_out(x): x = clamp(x); return 1 - (1 - x) ** 3
def e_in(x): x = clamp(x); return x ** 3
def e_io(x): x = clamp(x); return x * x * (3 - 2 * x)
def e_back(x, s=2.0):
    x = clamp(x) - 1; return x * x * ((s + 1) * x + s) + 1
def e_elastic(x):
    x = clamp(x)
    if x in (0, 1): return x
    return 2 ** (-10 * x) * math.sin((x * 10 - 0.75) * (2 * PI) / 3) + 1
def popin(t, t0, d=0.35):
    return 0.0 if t < t0 else e_back((t - t0) / d)
def prog(t, t0, d): return clamp((t - t0) / d)

def setc(ctx, c, a=1.0): ctx.set_source_rgba(c[0], c[1], c[2], a)

def fs(ctx, fill, stroke=OUT, lw=7, a=1.0):
    if fill is not None:
        setc(ctx, fill, a)
        if stroke is not None and lw > 0: ctx.fill_preserve()
        else: ctx.fill(); return
    if stroke is not None and lw > 0:
        setc(ctx, stroke, a); ctx.set_line_width(lw); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    else:
        ctx.new_path()

def ellipse(ctx, cx, cy, rx, ry):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(max(rx, 0.01), max(ry, 0.01)); ctx.new_sub_path(); ctx.arc(0, 0, 1, 0, 2 * PI); ctx.restore()

def rrect(ctx, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -PI / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, PI / 2)
    ctx.arc(x + r, y + h - r, r, PI / 2, PI); ctx.arc(x + r, y + r, r, PI, 1.5 * PI); ctx.close_path()

def poly(ctx, pts):
    ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    ctx.close_path()

def cel(ctx, path, base, shade, sdx=10, sdy=8, lw=7, stroke=OUT, a=1.0):
    ctx.save(); path(); setc(ctx, shade, a); ctx.fill_preserve(); ctx.clip()
    ctx.translate(-sdx, -sdy); path(); setc(ctx, base, a); ctx.fill(); ctx.restore()
    if lw > 0:
        path(); setc(ctx, stroke, a); ctx.set_line_width(lw); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()

def thick_line(ctx, pts, col, w, lw=7, cap=True):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND if cap else cairo.LINE_CAP_BUTT); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for c, ww in ((OUT, w + 2 * lw), (col, w)):
        ctx.move_to(*pts[0])
        for p in pts[1:]: ctx.line_to(*p)
        setc(ctx, c); ctx.set_line_width(ww); ctx.stroke()

def star(ctx, cx, cy, r1, r2, n=12, rot=0):
    pts = []
    for i in range(2 * n):
        r = r1 if i % 2 == 0 else r2; a = rot + i * PI / n
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    poly(ctx, pts)

@contextmanager
def at(ctx, x, y, s=1.0, rot=0.0, sx=None):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    s_ = s if abs(s) > 1e-3 else 1e-3; sx_ = s_ if sx is None else (sx if abs(sx) > 1e-3 else 1e-3)
    ctx.scale(sx_, s_)
    try: yield
    finally: ctx.restore()

FONT_B = "Archivo Black"
FONT_P = "Poppins"

def set_font(ctx, font=FONT_B, size=60, italic=False, bold=False):
    ctx.select_font_face(font, cairo.FONT_SLANT_ITALIC if italic else cairo.FONT_SLANT_NORMAL,
                         cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)

def text_w(ctx, s, size, font=FONT_B, italic=False, bold=False):
    set_font(ctx, font, size, italic, bold); return ctx.text_extents(s)[4]

def text(ctx, s, x, y, size, fill=C["white"], stroke=OUT, lw=10, font=FONT_B, align="c", italic=False, bold=False, a=1.0, shadow=0):
    """y = visual middle of capitals"""
    set_font(ctx, font, size, italic, bold)
    adv = ctx.text_extents(s)[4]
    x0 = x - adv / 2 if align == "c" else (x - adv if align == "r" else x)
    y0 = y + size * 0.36
    if shadow:
        ctx.move_to(x0, y0 + shadow); ctx.text_path(s)
        setc(ctx, OUT, a * 0.9); ctx.set_line_width(lw); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke_preserve(); ctx.fill()
    ctx.move_to(x0, y0); ctx.text_path(s)
    if stroke is not None and lw > 0:
        setc(ctx, stroke, a); ctx.set_line_width(lw); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke_preserve()
    setc(ctx, fill, a); ctx.fill()
    return adv

# ---------------- character: head ----------------
def head(ctx, t=0, expr="smile", look=(0, 0), helmet=True, helmet_col="blue", sweat=0.0, shades_up=True,
         blink=False, hair=True, skin="skin", gear="bike", hair_col="hair", beard=False, bun=False, tears=0.0, goggles=None):
    sk, sksh = C[skin], C[skin + "sh"] if skin + "sh" in C else C["skinsh"]
    hc_, hs_ = C[hair_col], C.get(hair_col + "sh", C["hairsh"])
    if bun:
        ellipse(ctx, 0, -92, 34, 30); fs(ctx, hc_, lw=6)
    # ears
    for sx in (-1, 1):
        ellipse(ctx, sx * 62, 10, 15, 21); fs(ctx, sk)
    # hair at the back (visible below helmet)
    if hair and helmet:
        if gear == "bike":
            ctx.move_to(-66, -5); ctx.curve_to(-70, 25, -55, 30, -50, 10); ctx.line_to(-50, -20); ctx.close_path(); fs(ctx, hc_)
            ctx.move_to(66, -5); ctx.curve_to(70, 25, 55, 30, 50, 10); ctx.line_to(50, -20); ctx.close_path(); fs(ctx, hc_)
    cel(ctx, lambda: ellipse(ctx, 0, 4, 63, 76), sk, sksh, 12, 6)
    if hair and not helmet:
        def hp_():
            ctx.move_to(-64, -10); ctx.curve_to(-70, -90, 60, -100, 66, -10); ctx.curve_to(40, -45, 0, -50, -20, -40)
            ctx.curve_to(-35, -30, -50, -20, -64, -10); ctx.close_path()
        cel(ctx, hp_, hc_, hs_, 8, 6)
    # eyes
    ex, ey, erx, ery = 23, -8, 23, 26
    for sx in (-1, 1):
        ellipse(ctx, sx * ex, ey, erx, ery); fs(ctx, C["white"], lw=6)
    if not blink:
        for sx in (-1, 1):
            ellipse(ctx, sx * ex + look[0] * 9, ey + 2 + look[1] * 10, 6, 7); fs(ctx, OUT, None)
    # lids
    def lid(sx, top_y_in, top_y_out):
        ctx.save(); ellipse(ctx, sx * ex, ey, erx, ery); ctx.clip()
        x_in, x_out = sx * (ex - erx) , sx * (ex + erx)
        ctx.move_to(x_in - sx * 5, ey - ery - 10); ctx.line_to(x_out + sx * 5, ey - ery - 10)
        ctx.line_to(x_out + sx * 5, top_y_out); ctx.line_to(x_in - sx * 5, top_y_in); ctx.close_path()
        setc(ctx, sk); ctx.fill_preserve(); ctx.restore()
        ctx.move_to(x_in - sx * 2, top_y_in); ctx.line_to(x_out + sx * 2, top_y_out); setc(ctx, OUT); ctx.set_line_width(6); ctx.stroke()
        ellipse(ctx, sx * ex, ey, erx, ery); fs(ctx, None, lw=6)
    if blink:
        for sx in (-1, 1): lid(sx, ey + ery, ey + ery)
    elif expr in ("nervous", "sad"):
        for sx in (-1, 1): lid(sx, ey - 6, ey - 16 if expr == "nervous" else ey + 2)
    elif expr == "angry":
        for sx in (-1, 1): lid(sx, ey - 4, ey - 22)
    elif expr == "smug":
        for sx in (-1, 1): lid(sx, ey - 8, ey - 8)
    # brows
    bro = dict(smile=(-46, -50), nervous=(-52, -44), sad=(-54, -42), shock=(-62, -62), angry=(-40, -56), smug=(-44, -52), grin=(-50, -54))
    bi, bo = bro.get(expr, (-48, -50))
    for sx in (-1, 1):
        ctx.move_to(sx * 8, bi + ey + 0); ctx.line_to(sx * 40, bo + ey + 0); setc(ctx, OUT); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    # nose
    ctx.move_to(-6, 22); ctx.curve_to(-10, 38, 14, 42, 12, 26); fs(ctx, None, lw=6)
    # mouth
    my = 50
    if expr in ("smile", "smug"):
        ctx.move_to(-26, my - 4); ctx.curve_to(-14, my + 14, 16, my + 14, 28, my - 6); fs(ctx, None, lw=6)
    elif expr == "grin":
        ctx.move_to(-30, my - 6); ctx.curve_to(-20, my + 26, 22, my + 26, 32, my - 6); ctx.close_path(); fs(ctx, C["white"], lw=6)
        ctx.move_to(-30, my - 6); ctx.line_to(32, my - 6); fs(ctx, None, lw=5)
    elif expr == "shock":
        ellipse(ctx, 2, my + 4, 15, 19); fs(ctx, hexc("7A2E3E"), lw=6)
        ellipse(ctx, 2, my + 14, 9, 6); fs(ctx, C["pink"], None)
    elif expr == "sad":
        ctx.move_to(-22, my + 8); ctx.curve_to(-10, my - 6, 12, my - 6, 24, my + 8); fs(ctx, None, lw=6)
    elif expr == "nervous":
        rrect(ctx, -26, my - 8, 54, 20, 6); fs(ctx, C["white"], lw=5)
        for xx in (-12, 2, 16):
            ctx.move_to(xx, my - 8); ctx.line_to(xx, my + 12); fs(ctx, None, lw=3)
        ctx.move_to(-26, my + 2); ctx.line_to(28, my + 2); fs(ctx, None, lw=3)
    elif expr == "angry":
        ctx.move_to(-22, my + 4); ctx.line_to(24, my); fs(ctx, None, lw=7)
    if beard:
        ctx.move_to(-56, 20); ctx.curve_to(-50, 80, -20, 86, 0, 86); ctx.curve_to(20, 86, 50, 80, 56, 20)
        ctx.curve_to(40, 60, 24, 70, 0, 70); ctx.curve_to(-24, 70, -40, 60, -56, 20); ctx.close_path(); fs(ctx, hc_, lw=5)
    if helmet and gear == "cap":
        hc, hs = C[helmet_col], C.get(helmet_col[0] + "shade", C["bshade"])
        def cpath():
            ctx.move_to(-70, -18); ctx.curve_to(-78, -122, 78, -122, 70, -18); ctx.curve_to(40, -38, -40, -38, -70, -18); ctx.close_path()
        cel(ctx, cpath, hc, hs, 10, 8)
        ctx.move_to(-36, -80); ctx.curve_to(-14, -92, 14, -92, 36, -80); fs(ctx, None, stroke=C["white"], lw=6, a=0.6)
    if goggles:
        gy = -8 if goggles == "eyes" else -62
        ctx.move_to(-66, gy); ctx.line_to(66, gy); fs(ctx, None, stroke=OUT, lw=8)
        for sx in (-1, 1):
            if goggles == "eyes":
                ellipse(ctx, sx * 23, gy, 29, 30); setc(ctx, hexc("8FE3FF"), 0.35); ctx.fill_preserve(); setc(ctx, OUT); ctx.set_line_width(14); ctx.stroke()
                ellipse(ctx, sx * 23, gy, 29, 30); fs(ctx, None, stroke=C["orange"], lw=7)
            else:
                rrect(ctx, sx * 23 - 24, gy - 14, 48, 28, 12); fs(ctx, hexc("8FE3FF"), lw=6)
    # boxing headgear
    if helmet and gear == "box":
        hc, hs = C[helmet_col], C.get(helmet_col[0] + "shade", C["bshade"])
        for sx in (-1, 1):
            rrect(ctx, sx * 62 - 22, -40, 44, 96, 20); fs(ctx, hc)
        def gpath():
            ctx.move_to(-76, -10); ctx.curve_to(-82, -120, 82, -120, 76, -10); ctx.curve_to(50, -40, -50, -40, -76, -10); ctx.close_path()
        cel(ctx, gpath, hc, hs, 10, 8)
        ctx.move_to(-40, -70); ctx.curve_to(-14, -80, 14, -80, 40, -70); fs(ctx, None, stroke=C["white"], lw=6, a=0.6)
        rrect(ctx, -30, 74, 60, 18, 8); fs(ctx, hc, lw=5)
    # helmet
    if helmet and gear == "bike":
        hc, hs = C[helmet_col], C.get(helmet_col[0] + "shade", C["bshade"])
        def hpath():
            ctx.move_to(-74, -14); ctx.curve_to(-80, -118, 80, -118, 74, -14); ctx.curve_to(40, -30, -40, -30, -74, -14); ctx.close_path()
        cel(ctx, hpath, hc, hs, 10, 8)
        for xx in (-30, 0, 30):
            ctx.move_to(xx * 0.9, -88); ctx.line_to(xx * 1.15, -40); setc(ctx, OUT); ctx.set_line_width(9); ctx.stroke()
        if shades_up:
            ctx.move_to(-58, -44); ctx.curve_to(-30, -58, 30, -58, 58, -44); ctx.line_to(54, -30); ctx.curve_to(20, -42, -20, -42, -54, -30); ctx.close_path()
            fs(ctx, OUT, lw=4)
            ctx.move_to(-38, -46); ctx.line_to(-24, -48); setc(ctx, C["white"], 0.7); ctx.set_line_width(4); ctx.stroke()
        # straps
        for sx in (-1, 1):
            ctx.move_to(sx * 66, -16); ctx.line_to(sx * 50, 50); setc(ctx, OUT); ctx.set_line_width(4); ctx.stroke()
    if tears > 0:
        for i, sx in enumerate((-1, 1)):
            yy = 20 + ((t * 70 + i * 17) % 50)
            ctx.move_to(sx * 26, yy - 14); ctx.curve_to(sx * 26 + 9, yy, sx * 26 + 6, yy + 8, sx * 26, yy + 8)
            ctx.curve_to(sx * 26 - 6, yy + 8, sx * 26 - 9, yy, sx * 26, yy - 14); ctx.close_path(); fs(ctx, hexc("8FD8FF"), lw=4, a=tears)
    # sweat
    if sweat > 0:
        for i, (sx, sy) in enumerate([(66, -40), (-70, -20), (56, 10)][: max(1, int(sweat * 3 + 0.99))]):
            yy = sy + ((t * 60 + i * 23) % 40)
            ctx.move_to(sx, yy - 18); ctx.curve_to(sx + 12, yy, sx + 8, yy + 10, sx, yy + 10)
            ctx.curve_to(sx - 8, yy + 10, sx - 12, yy, sx, yy - 18); ctx.close_path(); fs(ctx, hexc("9FE3FF"), lw=4)

# ---------------- character: standing body (front) ----------------
SHADE = dict(skin2=hexc("8A5230"), skin3=hexc("DDA67C"), skin4=hexc("A96D43"), skin=hexc("E8A27E"), phblue=hexc("163B91"), phred=hexc("B82630"), silver=hexc("A9AEC0"), white=hexc("D8D4E6"), yellow=C["yshade"], blue=C["bshade"], teal=hexc("1E9C90"), red=C["rshade"], pink=C["pshade"],
             purple=hexc("6B4FD0"), navy=hexc("1F2866"), orange=C["oshade"], green=C["gshade"])

def body_front(ctx, t=0, jersey="yellow", stripe="blue", pose="down", legs=True, cape=0.0, number=None, skin="skin", gloves=None, shorts="black"):
    jc = C[jersey]; js = SHADE.get(jersey, OUT)
    if cape > 0:
        sw = math.sin(t * 9) * 18
        ctx.move_to(-80, 100); ctx.curve_to(-150 - sw, 250, -160 + sw, 330 * cape + 100, -120, 300 * cape + 140)
        ctx.line_to(120, 300 * cape + 140); ctx.curve_to(160 - sw, 330 * cape + 100, 150 + sw, 250, 80, 100); ctx.close_path()
        fs(ctx, C["red"])
    if legs:
        for sx in (-1, 1):
            rrect(ctx, sx * 38 - 20, 300, 40, 110, 14); fs(ctx, C[skin])
            ctx.move_to(sx * 38 - sx * 24, 400); ctx.curve_to(sx * 38 - sx * 26, 440, sx * 38 + sx * 44, 446, sx * 38 + sx * 42, 418)
            ctx.line_to(sx * 38 + sx * 20, 396); ctx.close_path(); fs(ctx, OUT, lw=4)
        rrect(ctx, -72, 245, 144, 85, 18); fs(ctx, C[shorts])
        ctx.move_to(0, 268); ctx.line_to(0, 328); fs(ctx, None, stroke=hexc("4A4560"), lw=4)
    # neck
    rrect(ctx, -22, 50, 44, 50, 10); fs(ctx, C[skin + "sh"])
    def torso():
        ctx.move_to(-92, 110); ctx.curve_to(-96, 86, -60, 84, -30, 84); ctx.line_to(30, 84); ctx.curve_to(60, 84, 96, 86, 92, 110)
        ctx.line_to(76, 270); ctx.curve_to(40, 282, -40, 282, -76, 270); ctx.close_path()
    cel(ctx, torso, jc, js, 14, 6)
    # stripe + collar
    ctx.save(); torso(); ctx.clip()
    rrect(ctx, -120, 150, 240, 26, 0); setc(ctx, C[stripe]); ctx.fill()
    ctx.restore(); torso(); fs(ctx, None)
    ctx.move_to(-26, 86); ctx.line_to(0, 118); ctx.line_to(26, 86); fs(ctx, None, lw=6)
    if number:
        text(ctx, number, 0, 215, 54, fill=OUT, stroke=None, lw=0)
    # arms
    P = dict(
        down=[((-86, 110), (-104, 190), (-98, 262)), ((86, 110), (104, 190), (98, 262))],
        flex=[((-86, 110), (-160, 120), (-150, 30)), ((86, 110), (160, 120), (150, 30))],
        shrug=[((-86, 110), (-150, 170), (-180, 100)), ((86, 110), (150, 170), (180, 100))],
        hold=[((-86, 110), (-110, 190), (-50, 210)), ((86, 110), (110, 190), (50, 210))],
        lectern=[((-86, 110), (-120, 200), (-70, 250)), ((86, 110), (120, 200), (70, 250))],
        point=[((-86, 110), (-104, 190), (-98, 262)), ((86, 110), (160, 80), (220, 30))],
        wave=[((-86, 110), (-104, 190), (-98, 262)), ((86, 110), (170, 70), (170, -10))],
        cheer=[((-86, 110), (-150, 40), (-140, -40)), ((86, 110), (150, 40), (140, -40))],
        guard=[((-86, 110), (-140, 190), (-80, 95)), ((86, 110), (140, 190), (80, 95))],
        jab=[((-86, 110), (-140, 190), (-80, 95)), ((86, 110), (180, 80), (270, 60))],
        lift=[((-86, 110), (-120, 30), (-90, -60)), ((86, 110), (120, 30), (90, -60))],
        overhead=[((-86, 110), (-170, 10), (-150, -140)), ((86, 110), (170, 10), (150, -140))],
        rack=[((-86, 110), (-120, 190), (-90, 90)), ((86, 110), (120, 190), (90, 90))],
        salute=[((-86, 110), (-104, 190), (-98, 262)), ((86, 110), (150, 60), (60, -30))],
    )
    P = P[pose] if isinstance(pose, str) else pose
    for sh, el, hd in P:
        thick_line(ctx, [sh, el], jc, 40, 6)
        mid = (lerp(sh[0], el[0], 0.55), lerp(sh[1], el[1], 0.55))
        thick_line(ctx, [mid, el, hd], C[skin], 30, 6)
        thick_line(ctx, [sh, mid], jc, 40, 0)
        if gloves is None:
            ellipse(ctx, hd[0], hd[1], 20, 20); fs(ctx, C[skin], lw=6)
    return [p[2] for p in P]

def glove(ctx, x, y, col, r=36):
    shade = SHADE.get(col, OUT) if isinstance(col, str) else OUT
    c = C[col] if isinstance(col, str) else col
    rrect(ctx, x - r * 0.55, y + r * 0.55, r * 1.1, r * 0.7, 8); fs(ctx, C["white"], lw=5)
    cel(ctx, lambda: ellipse(ctx, x, y, r, r * 1.05), c, shade, 8, 6, lw=6)
    ctx.move_to(x - r * 0.6, y - r * 0.1); ctx.curve_to(x - r * 0.2, y + r * 0.25, x + r * 0.3, y + r * 0.2, x + r * 0.5, y - r * 0.2)
    fs(ctx, None, lw=4)

def person(ctx, t=0, expr="smile", look=(0, 0), pose="down", jersey="yellow", stripe="blue", helmet=True,
           helmet_col="blue", sweat=0.0, legs=True, cape=0.0, hair=True, number=None, blink=False, skin="skin",
           gear="bike", gloves=None, hair_col="hair", beard=False, shorts="black", bun=False, tears=0.0, goggles=None):
    """origin = center of head. body below."""
    hands = body_front(ctx, t, jersey, stripe, pose, legs, cape, number, skin, gloves, shorts)
    head(ctx, t, expr, look, helmet, helmet_col, sweat, True, blink, hair, skin, gear, hair_col, beard, bun, tears, goggles)
    if gloves:
        for hx, hy in hands: glove(ctx, hx, hy, gloves)
    if pose == "salute":
        thick_line(ctx, [(150, 60), (60, -30)], C[skin], 30, 6)
        ellipse(ctx, 60, -30, 20, 20); fs(ctx, C[skin], lw=6)

# ---------------- rider (side view, facing right) ----------------
def _ik(hip, foot, l1, l2, forward=1):
    dx, dy = foot[0] - hip[0], foot[1] - hip[1]
    d = min(math.hypot(dx, dy), l1 + l2 - 1e-3)
    a = math.atan2(dy, dx)
    b = math.acos(clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1))
    ang = a - forward * b
    return (hip[0] + l1 * math.cos(ang), hip[1] + l1 * math.sin(ang))

def wheel(ctx, x, y, r, rot):
    ellipse(ctx, x, y, r, r); fs(ctx, None, lw=16)
    ellipse(ctx, x, y, r, r); fs(ctx, None, stroke=hexc("55506A"), lw=6)
    for i in range(8):
        a = rot + i * PI / 4
        ctx.move_to(x, y); ctx.line_to(x + (r - 8) * math.cos(a), y + (r - 8) * math.sin(a))
    setc(ctx, hexc("8D88A3")); ctx.set_line_width(3); ctx.stroke()
    ellipse(ctx, x, y, 9, 9); fs(ctx, C["grey"], lw=4)

def rider(ctx, t, speed=1.0, jersey="yellow", expr="grin", cape=0.0, helmet_col="blue", sweat=0.0, look=(1, 0)):
    crank = t * 9 * speed
    wr = t * 12 * speed
    rear, front, bb = (-112, 12), (116, 12), (0, 0)
    seat, htop = (-34, -108), (86, -100)
    hip, sh = (-34, -132), (52, -210)
    def leg(a, col, shade):
        pedal = (bb[0] + 34 * math.cos(a), bb[1] + 34 * math.sin(a))
        knee = _ik(hip, pedal, 92, 96, forward=1)
        thick_line(ctx, [hip, knee], col, 36, 6)
        thick_line(ctx, [knee, pedal], shade, 30, 6)
        ellipse(ctx, pedal[0] + 10, pedal[1] + 4, 22, 11); fs(ctx, OUT, lw=3)
    # cape behind everything
    if cape > 0:
        sw = math.sin(t * 14) * 14
        ctx.move_to(sh[0] - 10, sh[1] - 10)
        ctx.curve_to(-80, -230 + sw, -180 * cape - 20, -200 - sw, -230 * cape - 30, -150 + sw)
        ctx.curve_to(-170 * cape - 20, -120 - sw, -80, -130, hip[0] + 10, hip[1] - 10); ctx.close_path(); fs(ctx, C["red"])
    leg(crank + PI, C["skinsh"], C["skinsh"])
    wheel(ctx, *rear, 70, wr); wheel(ctx, *front, 70, wr)
    fc = C["red"] if jersey == "yellow" else C["white"]
    for a_, b_ in ((rear, bb), (rear, seat), (bb, seat), (bb, htop), (seat, htop), (htop, front)):
        ctx.move_to(*a_); ctx.line_to(*b_)
    setc(ctx, OUT); ctx.set_line_width(20); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    for a_, b_ in ((rear, bb), (rear, seat), (bb, seat), (bb, htop), (seat, htop), (htop, front)):
        ctx.move_to(*a_); ctx.line_to(*b_)
    setc(ctx, fc); ctx.set_line_width(9); ctx.stroke()
    # handlebar
    ctx.move_to(*htop); ctx.line_to(96, -124); ctx.curve_to(130, -126, 134, -96, 116, -92)
    setc(ctx, OUT); ctx.set_line_width(12); ctx.stroke()
    ellipse(ctx, -38, -114, 26, 9); fs(ctx, OUT, lw=2)
    # shorts + torso
    ellipse(ctx, hip[0] + 4, hip[1] + 6, 34, 30); fs(ctx, C["black"])
    thick_line(ctx, [hip, sh], C[jersey], 68, 7)
    ctx.save(); ctx.move_to(*hip); ctx.line_to(*sh); setc(ctx, C["blue"] if jersey == "yellow" else C["yellow"]); ctx.set_line_width(14); ctx.stroke(); ctx.restore()
    leg(crank, C["skin"], C["skin"])
    # arm
    elbow, hand = (82, -158), (112, -114)
    thick_line(ctx, [sh, elbow], C[jersey], 34, 6)
    thick_line(ctx, [(lerp(sh[0], elbow[0], .6), lerp(sh[1], elbow[1], .6)), elbow, hand], C["skin"], 26, 6)
    ellipse(ctx, hand[0], hand[1], 16, 16); fs(ctx, C["skin"], lw=5)
    with at(ctx, 96, -262, 0.78, 0.12):
        head(ctx, t, expr, look, True, helmet_col, sweat)

# ---------------- props ----------------
def trophy(ctx, s=1.0):
    with at(ctx, 0, 0, s):
        rrect(ctx, -44, 70, 88, 26, 6); fs(ctx, hexc("6B4E9B"))
        rrect(ctx, -12, 30, 24, 44, 4); fs(ctx, C["gold"])
        for sx in (-1, 1):
            ctx.move_to(sx * 42, -50); ctx.curve_to(sx * 86, -50, sx * 80, 10, sx * 26, 14); fs(ctx, None, stroke=OUT, lw=18)
            ctx.move_to(sx * 42, -50); ctx.curve_to(sx * 86, -50, sx * 80, 10, sx * 26, 14); fs(ctx, None, stroke=C["gold"], lw=6)
        def cup():
            ctx.move_to(-50, -70); ctx.line_to(50, -70); ctx.curve_to(50, 10, 20, 34, 0, 34); ctx.curve_to(-20, 34, -50, 10, -50, -70); ctx.close_path()
        cel(ctx, cup, C["gold"], C["goldsh"], 12, 4)
        ctx.move_to(-30, -56); ctx.curve_to(-30, -20, -24, -4, -16, 6); fs(ctx, None, stroke=C["white"], lw=6, a=0.7)

def jersey_icon(ctx, col="yellow", s=1.0, label=None):
    with at(ctx, 0, 0, s):
        pts = [(-30, -56), (-70, -40), (-92, 0), (-66, 14), (-56, -6), (-56, 64), (56, 64), (56, -6), (66, 14), (92, 0), (70, -40), (30, -56), (0, -38)]
        cel(ctx, lambda: poly(ctx, pts), C[col], C["yshade"] if col == "yellow" else C["bshade"], 10, 4)
        ctx.move_to(-30, -56); ctx.curve_to(-20, -36, 20, -36, 30, -56); fs(ctx, None, lw=6)
        if label: text(ctx, label, 0, 16, 34, fill=OUT, stroke=None, lw=0)

def can(ctx, body, shade, label, label_col, s=1.0, lid=True, label_size=34, icon=None):
    with at(ctx, 0, 0, s):
        def cyl():
            ctx.move_to(-70, -90); ctx.line_to(-70, 90); ctx.curve_to(-70, 112, 70, 112, 70, 90); ctx.line_to(70, -90); ctx.close_path()
        cel(ctx, cyl, body, shade, 16, 0)
        rrect(ctx, -70, -50, 140, 100, 0); fs(ctx, label_col)
        if icon: icon()
        text(ctx, label, 0, 26 if icon else 0, label_size, fill=C["white"], stroke=OUT, lw=6)
        if lid:
            ellipse(ctx, 0, -90, 70, 20); fs(ctx, C["grey"])
            ellipse(ctx, 0, -90, 54, 13); fs(ctx, None, stroke=C["greysh"], lw=4)

def leaf(ctx, x, y, s=1.0, rot=0.0):
    with at(ctx, x, y, s, rot):
        ctx.move_to(0, 22); ctx.curve_to(-24, 6, -18, -20, 0, -26); ctx.curve_to(18, -20, 24, 6, 0, 22); ctx.close_path(); fs(ctx, C["green"], lw=4)
        ctx.move_to(0, 18); ctx.line_to(0, -18); fs(ctx, None, stroke=C["dkgreen"], lw=3)

def speech(ctx, x, y, w, h, txt, size=48, tail=(-1, 1), fill=C["white"], txtcol=OUT, a=1.0):
    rrect(ctx, x - w / 2, y - h / 2, w, h, h / 2.2)
    tx = x + tail[0] * w * 0.25
    ctx.move_to(tx - 18, y + h / 2 - 4); ctx.line_to(tx + tail[0] * 40, y + h / 2 + 46 * tail[1]); ctx.line_to(tx + 22, y + h / 2 - 4)
    setc(ctx, fill, a); ctx.fill_preserve(); setc(ctx, OUT, a); ctx.set_line_width(7); ctx.stroke()
    rrect(ctx, x - w / 2, y - h / 2, w, h, h / 2.2); fs(ctx, fill, lw=7, a=a)
    ctx.move_to(tx - 15, y + h / 2 - 6); ctx.line_to(tx + 19, y + h / 2 - 6); setc(ctx, fill, a); ctx.set_line_width(10); ctx.stroke()
    text(ctx, txt, x, y, size, fill=txtcol, stroke=None, lw=0, a=a)

def name_tag(ctx, x, y, name, sub=None, s=1.0, col="white", tcol=OUT, size=40):
    if s <= 0.01: return
    with at(ctx, x, y, s):
        wdt = text_w(ctx, name, size) + 60
        if sub: wdt = max(wdt, text_w(ctx, sub, 28, FONT_P, bold=True) + 60)
        hh = 78 if not sub else 116
        rrect(ctx, -wdt / 2 + 6, -hh / 2 + 8, wdt, hh, 24); fs(ctx, OUT, None)
        rrect(ctx, -wdt / 2, -hh / 2, wdt, hh, 24); fs(ctx, C[col], lw=6)
        text(ctx, name, 0, -18 if sub else 0, size, fill=tcol, stroke=None, lw=0)
        if sub: text(ctx, sub, 0, 28, 28, fill=C["red"], stroke=None, lw=0, font=FONT_P, bold=True)

def year_badge(ctx, x, y, year, s=1.0, rot=0.0, col="orange"):
    if s <= 0.01: return
    with at(ctx, x, y, s, rot):
        star(ctx, 6, 8, 118, 96, 14); fs(ctx, OUT, None)
        star(ctx, 0, 0, 118, 96, 14); fs(ctx, C[col], lw=6)
        text(ctx, year, 0, 2, 64, fill=C["white"], stroke=OUT, lw=9)

def stamp_box(ctx, x, y, txt, s=1.0, rot=-0.15, col=None, size=72, a=1.0):
    col = col or C["red"]
    if s <= 0.01: return
    with at(ctx, x, y, s, rot):
        wdt = text_w(ctx, txt, size) + 70; hh = size * 1.5
        rrect(ctx, -wdt / 2, -hh / 2, wdt, hh, 18); setc(ctx, C["white"], 0.85 * a); ctx.fill_preserve(); setc(ctx, col, a); ctx.set_line_width(12); ctx.stroke()
        rrect(ctx, -wdt / 2 + 14, -hh / 2 + 14, wdt - 28, hh - 28, 10); setc(ctx, col, a); ctx.set_line_width(4); ctx.stroke()
        text(ctx, txt, 0, 0, size, fill=col, stroke=None, lw=0, a=a)

def puff(ctx, x, y, p, r=60, col=C["white"]):
    """cloud puff animation p in [0,1]"""
    if p <= 0 or p >= 1: return
    a = 1 - p
    for i in range(6):
        ang = i * PI / 3 + 0.3
        rr = r * (0.4 + 0.6 * e_out(p))
        ellipse(ctx, x + math.cos(ang) * rr, y + math.sin(ang) * rr, r * 0.5 * (1 - p * 0.6), r * 0.5 * (1 - p * 0.6))
        fs(ctx, col, lw=5, a=a)

def burst(ctx, x, y, p, n=10, r0=40, r1=160, col=C["yellow"]):
    if p <= 0 or p >= 1: return
    for i in range(n):
        a = i * 2 * PI / n
        ra, rb = lerp(r0, r1, e_out(p)), lerp(r0, r1, e_out(min(1, p * 1.6)))
        ctx.move_to(x + ra * math.cos(a), y + ra * math.sin(a)); ctx.line_to(x + rb * math.cos(a), y + rb * math.sin(a))
    setc(ctx, col, 1 - p); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()

def sparkle(ctx, x, y, r, a=1.0, col=C["white"]):
    ctx.move_to(x, y - r); ctx.curve_to(x + r * .15, y - r * .15, x + r * .15, y - r * .15, x + r, y)
    ctx.curve_to(x + r * .15, y + r * .15, x + r * .15, y + r * .15, x, y + r)
    ctx.curve_to(x - r * .15, y + r * .15, x - r * .15, y + r * .15, x - r, y)
    ctx.curve_to(x - r * .15, y - r * .15, x - r * .15, y - r * .15, x, y - r); ctx.close_path(); fs(ctx, col, None, a=a)

# ---------------- backgrounds ----------------
def vgrad(ctx, c1, c2, y0=0, y1=H):
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *c1); g.add_color_stop_rgb(1, *c2)
    ctx.set_source(g); ctx.paint()

def rays(ctx, cx, cy, n, c1, c2, rot=0.0, R=2600):
    setc(ctx, c1); ctx.paint()
    for i in range(n):
        a0 = rot + i * 2 * PI / n
        ctx.move_to(cx, cy); ctx.arc(cx, cy, R, a0, a0 + PI / n); ctx.close_path()
    setc(ctx, c2); ctx.fill()

def confetti(ctx, t, seed=1, n=70, t0=0.0, alpha=1.0):
    r = random.Random(seed)
    cols = [C["yellow"], C["pink"], C["teal"], C["orange"], C["purple"], C["white"]]
    for i in range(n):
        x0 = r.uniform(0, W); sp = r.uniform(180, 380); ph = r.uniform(0, 3000)
        y = ((t - t0) * sp + ph) % (H + 200) - 100
        x = x0 + 30 * math.sin((t + ph) * r.uniform(1.5, 3))
        rot = t * r.uniform(2, 6) + ph
        with at(ctx, x, y, 1, rot, sx=abs(math.cos(t * 3 + ph)) + 0.15):
            rrect(ctx, -9, -5, 18, 10, 2); setc(ctx, r.choice(cols), alpha); ctx.fill()

# ---------------- captions (TikTok style) ----------------
CAP_Y = 1300
CAP_SIZE = 68
FR_SIZE = 34

def make_pages(lines, ctx):
    """split each line into caption pages of max ~3-4 words"""
    pages = []
    from script_data import MERGE
    for L in lines:
        words = []; i = 0; src = L["words"]
        while i < len(src):
            for grp in MERGE:
                if tuple(x["w"] for x in src[i:i + len(grp)]) == grp:
                    words.append({"w": " ".join(grp), "s": src[i]["s"], "e": src[i + len(grp) - 1]["e"]}); i += len(grp); break
            else:
                words.append(src[i]); i += 1
        cur = []
        def flush():
            if cur: pages.append({"line": L, "words": list(cur)}); cur.clear()
        STOP = {"a", "the", "in", "of", "on", "to", "his", "for", "we", "he", "and", "who", "has", "it", "all"}
        for wd in words:
            trial = " ".join(x["w"] for x in cur + [wd])
            glue = False
            if cur and not glue and (len(cur) >= 5 or text_w(ctx, trial, CAP_SIZE) > 900):
                carry = []
                while len(cur) > 1 and cur[-1]["w"].lower() in STOP:
                    carry.insert(0, cur.pop())
                flush(); cur.extend(carry)
            cur.append(wd)
            if wd["w"].endswith(("…", "?", ".", "!", ":")) and wd is not words[-1]:
                flush()
        flush()
    for p in pages:
        p["s"] = p["words"][0]["s"] - 0.08
    for i, p in enumerate(pages):
        end = p["words"][-1]["e"] + 0.45
        if i + 1 < len(pages): end = min(end, pages[i + 1]["s"])
        p["e"] = end
    return pages

def wrap(ctx, s, size, maxw, font=FONT_P, italic=True, bold=True):
    words, lines, cur = s.split(), [], ""
    for wd in words:
        trial = (cur + " " + wd).strip()
        if text_w(ctx, trial, size, font, italic, bold) > maxw and cur:
            lines.append(cur); cur = wd
        else: cur = trial
    if cur: lines.append(cur)
    return lines

def draw_captions(ctx, t, pages, lines):
    page = None
    for p in pages:
        if p["s"] <= t < p["e"]: page = p
    if page:
        k = e_back(prog(t, page["s"], 0.14), 1.4); sc = 0.85 + 0.15 * k
        set_font(ctx, FONT_B, CAP_SIZE)
        sp = ctx.text_extents(" ")[4] * 0.9
        widths = [text_w(ctx, x["w"], CAP_SIZE) for x in page["words"]]
        total = sum(widths) + sp * (len(widths) - 1)
        x = W / 2 - total / 2
        with at(ctx, W / 2, CAP_Y, sc):
            ctx.translate(-W / 2, -CAP_Y)
            for wd, ww in zip(page["words"], widths):
                active = wd["s"] - 0.03 <= t < wd["e"] + 0.05 or (wd is page["words"][-1] and t >= wd["s"])
                spoken = t >= wd["s"] - 0.03
                pk = prog(t, wd["s"] - 0.03, 0.16)
                ws = 1 + 0.14 * math.sin(PI * pk) if active else 1.0
                col = C["yellow"] if active else C["white"]
                a = 1.0 if spoken else 0.92
                with at(ctx, x + ww / 2, CAP_Y - (8 * math.sin(PI * pk) if active else 0), ws):
                    text(ctx, wd["w"], 0, 0, CAP_SIZE, fill=col, stroke=OUT, lw=14, a=a, shadow=7)
                x += ww + sp
    # french line for the current voice line
    cur = None
    for L in lines:
        if L["start"] - 0.06 <= t < L["end"] + 0.3: cur = L
    if cur:
        a = clamp((t - cur["start"] + 0.06) / 0.15)
        fr = cur["fr"]
        cta = cur.get("cta")
        if cta and t >= cta["s"] - 0.06:
            fr = cta["fr"]; a = clamp((t - cta["s"] + 0.06) / 0.15)
        fl = wrap(ctx, "(" + fr + ")", FR_SIZE, 900)
        for i, ln in enumerate(fl):
            text(ctx, ln, W / 2, CAP_Y + 92 + i * 46, FR_SIZE, fill=hexc("FFF4C2"), stroke=OUT, lw=7, font=FONT_P, italic=True, bold=True, a=a * 0.95)

# ---------------- wipe transition band ----------------
def wipe(ctx, t, bounds, dur=0.2):
    for k, b in bounds.items():
        if k == 1: continue
        if b - dur <= t < b + dur and b < 1e8:
            p = (t - (b - dur)) / (2 * dur)  # 0..1 across the boundary
            x = lerp(-1600, W + 1700, e_io(p))
            cols = [C["yellow"], C["pink"], C["teal"], C["orange"], C["purple"]]
            col = cols[k % len(cols)]
            ctx.save()
            poly(ctx, [(x - 1350, -10), (x + 1350, -10), (x + 1100, H + 10), (x - 1600, H + 10)])
            setc(ctx, col); ctx.fill()
            poly(ctx, [(x + 1350, -10), (x + 1420, -10), (x + 1170, H + 10), (x + 1100, H + 10)])
            setc(ctx, OUT); ctx.fill()
            ctx.restore()
