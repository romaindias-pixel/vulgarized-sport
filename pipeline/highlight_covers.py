import cairocffi as cairo, math, random
from lib import *
from sportbanner import SPORTS, icon
from PIL import Image, ImageDraw
NAMES = {"cycling": "Cycling", "football": "Football", "basketball": "Basketball", "tennis": "Tennis", "f1": "F1",
         "athletics": "Athletics", "boxing": "Boxing", "weightlifting": "Weightlifting", "swimming": "Swimming", "rugby": "Rugby",
         "archery": "Archery", "powerlifting": "Powerlifting", "petanque": "Petanque", "equestrian": "Equestrian", "rowing": "Rowing"}
out = []
for key, (name, col, shade) in SPORTS.items():
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(sf)
    lite = tuple(min(1, c * 0.55 + 0.45) for c in col)
    vgrad(ctx, lite, col, 0, H)
    r = random.Random(len(key))
    for i in range(22):
        sparkle(ctx, r.uniform(60, W - 60), r.choice([r.uniform(150, 450), r.uniform(1470, 1800)]), r.uniform(10, 22), 0.55)
    cx, cy = W / 2, H / 2
    ellipse(ctx, cx + 14, cy + 18, 430, 430); setc(ctx, OUT, 0.9); ctx.fill()
    ellipse(ctx, cx, cy, 430, 430); fs(ctx, C["white"], lw=16)
    ellipse(ctx, cx, cy, 370, 370); fs(ctx, col, None)
    ctx.save(); ellipse(ctx, cx, cy, 370, 370); ctx.clip()
    ellipse(ctx, cx + 60, cy + 70, 370, 370); setc(ctx, shade, 0.45); ctx.fill(); ctx.restore()
    with at(ctx, cx, cy, 7.2): icon(ctx, key)
    fn = f"Couverture {NAMES[key]}.png"
    sf.write_to_png(f"/home/claude/covers/{fn}"); out.append((fn, NAMES[key]))
# preview: how the bubbles look on the profile
cols = 5; d = 180; pad = 40
rows = (len(out) + cols - 1) // cols
prev = Image.new("RGB", (cols * (d + pad) + pad, rows * (d + 80) + pad), (255, 255, 255))
dr = ImageDraw.Draw(prev)
for i, (fn, nm) in enumerate(out):
    im = Image.open(f"/home/claude/covers/{fn}").convert("RGB").crop((0, 420, 1080, 1500)).resize((d, d))
    mask = Image.new("L", (d, d), 0); ImageDraw.Draw(mask).ellipse((0, 0, d - 1, d - 1), fill=255)
    x = pad + (i % cols) * (d + pad); y = pad + (i // cols) * (d + 80)
    dr.ellipse((x - 5, y - 5, x + d + 4, y + d + 4), outline=(200, 200, 210), width=3)
    prev.paste(im, (x, y), mask); dr.text((x + d / 2 - len(nm) * 3, y + d + 12), nm, fill=(20, 20, 30))
prev.save("/home/claude/covers/apercu.png")
print(len(out))
