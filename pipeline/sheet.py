import sys, glob, os
from PIL import Image
files = sorted(glob.glob("prev/f_*.png"))
n = len(files); cols = min(n, 6); rows = (n + cols - 1) // cols
tw, th = 270, 480
sheet = Image.new("RGB", (cols * tw, rows * (th + 30)), "white")
from PIL import ImageDraw
d = ImageDraw.Draw(sheet)
for i, f in enumerate(files):
    im = Image.open(f).convert("RGB").resize((tw, th))
    x, y = (i % cols) * tw, (i // cols) * (th + 30)
    sheet.paste(im, (x, y)); d.text((x + 5, y + th + 5), os.path.basename(f)[2:-4], fill="black")
sheet.save(sys.argv[1] if len(sys.argv) > 1 else "prev/sheet.png")
