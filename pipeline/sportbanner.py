import math, cairocffi as cairo
from lib import *

SPORTS = {
    "cycling":    ("CYCLING",    hexc("FFD23F"), hexc("E8A91B")),
    "football":   ("FOOTBALL",   hexc("2FB36B"), hexc("1F8A50")),
    "basketball": ("BASKETBALL", hexc("FF8A3D"), hexc("E0661C")),
    "tennis":     ("TENNIS",     hexc("2EC4B6"), hexc("1E9C90")),
    "f1":         ("FORMULA 1",  hexc("FF4D5A"), hexc("D33A48")),
    "athletics":  ("ATHLETICS",  hexc("4A6CF7"), hexc("3249C4")),
    "boxing":     ("BOXING",     hexc("8E6CF0"), hexc("6B4FD0")),
    "weightlifting": ("WEIGHTLIFTING", hexc("FF8FB1"), hexc("E86C93")),
    "swimming": ("SWIMMING", hexc("36B5E8"), hexc("1F8FC0")),
    "rugby": ("RUGBY", hexc("B23A5A"), hexc("8A2944")),
    "archery": ("ARCHERY", hexc("7A9E2E"), hexc("5E7A20")),
    "powerlifting": ("POWERLIFTING", hexc("454567"), hexc("2E2E48")),
    "petanque": ("PETANQUE", hexc("D9A066"), hexc("B98048")),
    "equestrian": ("EQUESTRIAN", hexc("8B5E3C"), hexc("6B4529")),
    "rowing": ("ROWING", hexc("2B6CB0"), hexc("1F4F85")),
    "bobsleigh": ("BOBSLEIGH", hexc("74B9FF"), hexc("4A90E2")),
    "golf": ("GOLF", hexc("3FAE5A"), hexc("2E8A45")),
    "hockey": ("ICE HOCKEY", hexc("3A86D9"), hexc("2867AE")),
    "speedskating": ("SPEED SKATING", hexc("23B5C9"), hexc("17899A")),
    "triathlon": ("TRIATHLON", hexc("36B5E8"), hexc("1F8FC0")),
    "mma": ("MMA", hexc("D64545"), hexc("A83232")),
    "muaythai": ("MUAY THAI", hexc("E07B22"), hexc("B8611A")),
    "combat": ("COMBAT SPORTS", hexc("C0392B"), hexc("962D22")),
    "climbing": ("CLIMBING", hexc("C2703D"), hexc("9A5530")),
}

def icon(ctx, key):
    """icon drawn inside a 100px circle centered at 0,0"""
    if key == "cycling":
        for x in (-24, 24):
            ellipse(ctx, x, 10, 19, 19); fs(ctx, None, lw=7)
        ctx.move_to(-24, 10); ctx.line_to(-4, -14); ctx.line_to(18, -14); ctx.line_to(24, 10)
        ctx.move_to(-4, -14); ctx.line_to(2, 10); ctx.line_to(18, -14)
        ctx.move_to(-10, -22); ctx.line_to(2, -22); ctx.move_to(18, -14); ctx.line_to(16, -26); ctx.line_to(26, -26)
        fs(ctx, None, lw=6)
    elif key == "football":
        ellipse(ctx, 0, 0, 34, 34); fs(ctx, C["white"], lw=6)
        pts = [(13 * math.cos(-PI / 2 + i * 2 * PI / 5), 13 * math.sin(-PI / 2 + i * 2 * PI / 5)) for i in range(5)]
        poly(ctx, pts); fs(ctx, OUT, None)
        for i in range(5):
            a = -PI / 2 + i * 2 * PI / 5
            ctx.move_to(13 * math.cos(a), 13 * math.sin(a)); ctx.line_to(26 * math.cos(a), 26 * math.sin(a))
            with at(ctx, 31 * math.cos(a), 31 * math.sin(a), 1, a):
                ellipse(ctx, 0, 0, 6, 9); fs(ctx, OUT, None)
        fs(ctx, None, lw=4)
    elif key == "basketball":
        ellipse(ctx, 0, 0, 34, 34); fs(ctx, hexc("FF8A3D"), lw=6)
        ctx.move_to(0, -34); ctx.line_to(0, 34); ctx.move_to(-34, 0); ctx.line_to(34, 0)
        ctx.move_to(-24, -24); ctx.curve_to(-10, -10, -10, 10, -24, 24)
        ctx.move_to(24, -24); ctx.curve_to(10, -10, 10, 10, 24, 24); fs(ctx, None, lw=4)
    elif key == "tennis":
        ellipse(ctx, 0, 0, 34, 34); fs(ctx, hexc("D7F05A"), lw=6)
        ctx.move_to(-26, -22); ctx.curve_to(-6, -8, -6, 8, -26, 22)
        ctx.move_to(26, -22); ctx.curve_to(6, -8, 6, 8, 26, 22); fs(ctx, None, stroke=C["white"], lw=6)
    elif key == "f1":
        ctx.move_to(-28, -30); ctx.line_to(-28, 34); fs(ctx, None, lw=6)
        for r in range(4):
            for c in range(4):
                rrect(ctx, -24 + c * 13, -30 + r * 12, 13, 12, 0)
                setc(ctx, OUT if (r + c) % 2 == 0 else C["white"]); ctx.fill()
        rrect(ctx, -24, -30, 52, 48, 3); fs(ctx, None, lw=5)
    elif key == "rugby":
        with at(ctx, 0, 0, 1.0, -0.5):
            ellipse(ctx, 0, 0, 34, 22); fs(ctx, C["white"], lw=5)
            ctx.move_to(-10, -4); ctx.line_to(10, -4); fs(ctx, None, lw=4)
            for xx in (-6, 0, 6):
                ctx.move_to(xx, -9); ctx.line_to(xx, 1)
            fs(ctx, None, lw=3)
    elif key == "swimming":
        ellipse(ctx, 6, -14, 13, 13); fs(ctx, C["green"], lw=5)
        for yy in (8, 24):
            ctx.move_to(-34, yy)
            for xx in range(-34, 36, 4): ctx.line_to(xx, yy + 5 * math.sin(xx / 6))
            fs(ctx, None, stroke=C["white"], lw=6)
    elif key == "weightlifting":
        ctx.move_to(-36, 0); ctx.line_to(36, 0); fs(ctx, None, stroke=OUT, lw=8)
        for sx in (-1, 1):
            rrect(ctx, sx * 24 - 6, -22, 12, 44, 4); fs(ctx, C["red"], lw=4)
            rrect(ctx, sx * 34 - 5, -15, 10, 30, 4); fs(ctx, C["blue"], lw=4)
    elif key in ("boxing", "combat"):
        with at(ctx, 2, 0, 1.0, -0.35):
            rrect(ctx, -20, 18, 40, 22, 6); fs(ctx, C["white"], lw=5)
            ellipse(ctx, 0, -6, 28, 30); fs(ctx, C["red"], lw=6)
            ellipse(ctx, -22, 2, 12, 14); fs(ctx, C["red"], lw=5)
            ctx.move_to(-8, -20); ctx.curve_to(6, -26, 18, -16, 20, -4); fs(ctx, None, stroke=C["white"], lw=4, a=0.7)
    elif key == "athletics":
        ellipse(ctx, 0, 6, 30, 30); fs(ctx, C["white"], lw=6)
        rrect(ctx, -8, -36, 16, 10, 3); fs(ctx, OUT, None)
        ctx.move_to(0, 6); ctx.line_to(0, -14); ctx.move_to(0, 6); ctx.line_to(13, 12); fs(ctx, None, lw=5)
        ellipse(ctx, 0, 6, 4, 4); fs(ctx, OUT, None)

    elif key == "archery":
        for r_, col in ((32, C["white"]), (22, C["red"]), (12, C["yellow"])):
            ellipse(ctx, 0, 0, r_, r_); fs(ctx, col, lw=5)
        ctx.move_to(-2, -2); ctx.line_to(30, -30); fs(ctx, None, stroke=OUT, lw=6)
        poly(ctx, [(30, -30), (40, -28), (34, -34), (32, -40)]); fs(ctx, C["teal"], lw=3)
        poly(ctx, [(-2, -2), (8, -6), (6, -8), (2, -12)]); fs(ctx, OUT, None)
    elif key == "powerlifting":
        ctx.move_to(-40, 6); ctx.curve_to(-14, -4, 14, -4, 40, 6); fs(ctx, None, stroke=OUT, lw=8)
        for sx in (-1, 1):
            rrect(ctx, sx * 22 - 7, -30, 14, 60, 4); fs(ctx, C["red"], lw=4)
            rrect(ctx, sx * 32 - 6, -24, 12, 50, 4); fs(ctx, C["black"], lw=4)
    elif key == "petanque":
        for bx, by in ((-14, 6), (14, 8)):
            ellipse(ctx, bx, by, 17, 17); fs(ctx, C["silver"], lw=5)
            ctx.move_to(bx - 15, by - 4); ctx.curve_to(bx - 5, by + 2, bx + 5, by + 2, bx + 15, by - 4); fs(ctx, None, stroke=C["silversh"], lw=3)
        ellipse(ctx, 6, -24, 7, 7); fs(ctx, C["red"], lw=4)
    elif key == "equestrian":
        ctx.move_to(-22, 26); ctx.curve_to(-34, -6, -22, -32, 0, -32); ctx.curve_to(22, -32, 34, -6, 22, 26)
        fs(ctx, None, stroke=OUT, lw=20)
        ctx.move_to(-22, 26); ctx.curve_to(-34, -6, -22, -32, 0, -32); ctx.curve_to(22, -32, 34, -6, 22, 26)
        fs(ctx, None, stroke=C["silver"], lw=12)
        for (hx, hy) in ((-25, 10), (-24, -12), (-10, -27), (10, -27), (24, -12), (25, 10)):
            ellipse(ctx, hx, hy, 2.5, 2.5); fs(ctx, OUT, None)
    elif key == "rowing":
        for a in (-0.75, 0.75):
            with at(ctx, 0, 0, 1.0, a):
                rrect(ctx, -3, -36, 6, 50, 3); fs(ctx, C["brown"], lw=3)
                ellipse(ctx, 0, 24, 9, 16); fs(ctx, C["yellow"], lw=4)

    elif key == "bobsleigh":
        ctx.move_to(-36, 20); ctx.line_to(30, 20); ctx.curve_to(40, 20, 44, 12, 38, 8); fs(ctx, None, stroke=OUT, lw=6)
        for hx in (-16, 4):
            ellipse(ctx, hx, -16, 9, 9); fs(ctx, C["yellow"], lw=4)
        ctx.move_to(-36, 10); ctx.line_to(-36, -6); ctx.curve_to(-10, -10, 20, -12, 36, -2); ctx.curve_to(40, 4, 36, 10, 28, 10); ctx.close_path()
        fs(ctx, C["red"], lw=5)
        ctx.move_to(-30, 4); ctx.line_to(26, 4); fs(ctx, None, stroke=C["white"], lw=3)

    elif key == "golf":
        ctx.move_to(-6, 30); ctx.line_to(-6, -34); fs(ctx, None, stroke=OUT, lw=6)
        poly(ctx, [(-6, -34), (30, -24), (-6, -12)]); fs(ctx, C["red"], lw=5)
        ellipse(ctx, 18, 22, 13, 13); fs(ctx, C["white"], lw=5)
        ctx.move_to(-34, 34); ctx.line_to(30, 34); fs(ctx, None, stroke=OUT, lw=6)

    elif key == "hockey":
        with at(ctx, 2, -2, 1.0, 0.45):
            ctx.move_to(0, -38); ctx.line_to(0, 22); ctx.curve_to(0, 30, 4, 32, 12, 32); ctx.line_to(30, 32)
            fs(ctx, None, stroke=OUT, lw=15)
            ctx.move_to(0, -38); ctx.line_to(0, 22); ctx.curve_to(0, 30, 4, 32, 12, 32); ctx.line_to(30, 32)
            fs(ctx, None, stroke=C["tan"] if "tan" in C else hexc("D9A066"), lw=7)
            rrect(ctx, -5, 0, 10, 14, 2); setc(ctx, C["white"]); ctx.fill()
        ellipse(ctx, -18, 24, 15, 7); fs(ctx, OUT, None)
        ellipse(ctx, -18, 20, 15, 7); fs(ctx, C["black"], stroke=OUT, lw=3)
    elif key == "speedskating":
        ctx.move_to(-26, -30); ctx.line_to(-4, -30); ctx.line_to(-2, -6); ctx.curve_to(16, -4, 30, 2, 30, 12)
        ctx.line_to(-28, 12); ctx.close_path(); fs(ctx, C["red"], lw=5)
        ctx.move_to(-24, -18); ctx.line_to(-6, -18); fs(ctx, None, stroke=C["white"], lw=4)
        for xx in (-18, 18):
            ctx.move_to(xx, 12); ctx.line_to(xx, 22); fs(ctx, None, lw=5)
        ctx.move_to(-38, 24); ctx.line_to(30, 24); ctx.curve_to(40, 24, 42, 18, 38, 14); fs(ctx, None, stroke=OUT, lw=6)

    elif key == "triathlon":
        ctx.move_to(-34, 22); ctx.curve_to(-24, 12, -14, 12, -4, 22); ctx.curve_to(6, 32, 16, 32, 26, 22); fs(ctx, None, stroke=C["white"], lw=6)
        ellipse(ctx, -14, -12, 16, 16); fs(ctx, None, stroke=OUT, lw=6)
        ellipse(ctx, 18, -12, 16, 16); fs(ctx, None, stroke=OUT, lw=6)
        ctx.move_to(-14, -12); ctx.line_to(0, -30); ctx.line_to(18, -12); fs(ctx, None, stroke=OUT, lw=5)

    elif key == "climbing":
        _climbing_icon(ctx)

    elif key in ("mma", "muaythai"):
        rrect(ctx, -26, -30, 52, 50, 16); fs(ctx, C["red"] if key == "mma" else C["white"], lw=6)
        rrect(ctx, -22, 16, 44, 22, 6); fs(ctx, C["white"] if key == "mma" else C["red"], lw=5)
        ctx.move_to(-26, -4); ctx.line_to(26, -4); fs(ctx, None, stroke=OUT, lw=4)

def _climbing_icon(ctx):
    # mountain + carabiner
    poly(ctx, [(-36, 26), (-8, -24), (4, -6), (14, -20), (38, 26)]); fs(ctx, C["white"], lw=5)
    poly(ctx, [(-8, -24), (-16, -10), (-4, -12)]); fs(ctx, OUT, None)
    with at(ctx, 10, 8, 1.0, 0.35):
        rrect(ctx, -10, -18, 20, 36, 10); fs(ctx, None, stroke=OUT, lw=9)
        rrect(ctx, -10, -18, 20, 36, 10); fs(ctx, None, stroke=C["yellow"], lw=4)

def sport_banner(ctx, x, y, key, s=1.0, rot=-0.03):
    name, col, shade = SPORTS[key]
    with at(ctx, x, y, s, rot):
        tw = text_w(ctx, name, 64)
        w = tw + 190; h = 112; x0 = -w / 2 + 30
        # shadow + pill
        rrect(ctx, x0 + 8, -h / 2 + 10, w, h, h / 2); fs(ctx, OUT, None)
        cel(ctx, lambda: rrect(ctx, x0, -h / 2, w, h, h / 2), col, shade, 0, -12, lw=8)
        # icon badge overlapping the left end
        cx = x0 + 10
        ellipse(ctx, cx + 6, 8, 70, 70); fs(ctx, OUT, None)
        ellipse(ctx, cx, 0, 70, 70); fs(ctx, C["white"], lw=8)
        ellipse(ctx, cx, 0, 56, 56); fs(ctx, col, None)
        with at(ctx, cx, 0, 1.05): icon(ctx, key)
        text(ctx, name, x0 + 92 + tw / 2, 2, 64, fill=C["white"], stroke=OUT, lw=13)

if __name__ == "__main__":
    import os
    os.makedirs("banners", exist_ok=True)
    for key in SPORTS:
        sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 900, 200); c = cairo.Context(sf)
        name = SPORTS[key][0]
        tw = text_w(c, name, 64); w = tw + 190 + 140
        sport_banner(c, 450 + 0, 100, key, min(1.0, 860 / w), 0)
        sf.write_to_png(f"banners/Banniere {name.title().replace(' ', ' ')}.png")
    print("ok")
