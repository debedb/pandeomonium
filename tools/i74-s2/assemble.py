"""#74 strip 2 (the wakers): six panels in three rows of two. The calendars and clocks are drawn by the model; only panels 5 and 6 carry balloons."""
import os, sys
sys.path.insert(0, os.path.expanduser("~/g/git.debedb/pandeomonium/tools/pandeomonium"))
from PIL import Image, ImageDraw, ImageFont
from balloon212 import balloon
os.chdir(os.path.expanduser("~/g/git.debedb/pandeomonium-renders/calendars/s2"))
G, W = 6, 1536
W2 = (W - 3 * G) // 2; H = round(W2 * 1024 / 1536)
INK = (20, 20, 20)
# (cx, cy, lines, tail, size) per panel, in panel coordinates; set after looking at the renders
TEXT = {"c5.png": [(250, 50, ["Let's see, what did I miss?"], (372, 138), 17)],
        "c6.png": [(150, 40, ["What year is this?"], (128, 118), 17)]}
Y = {}


def fit(src, w, h, ty=0.5):
    im = Image.open(src).convert("RGB"); s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    l, t = (im.width - w) // 2, round((im.height - h) * ty)
    return im.crop((l, t, l + w, t + h))


page = Image.new("RGB", (W, 3 * H + 4 * G), "white"); d = ImageDraw.Draw(page)
for i in range(6):
    src = f"c{i + 1}.png"; x = G + (i % 2) * (W2 + G); y = G + (i // 2) * (H + G)
    im = fit(src, W2, H, Y.get(src, 0.5))
    for cx, cy, lines, tail, size in TEXT.get(src, []):
        balloon(im, cx, cy, lines, tail, size=size)
    page.paste(im, (x, y)); d.rectangle((x, y, x + W2 - 1, y + H - 1), outline=INK, width=2)
page.save("s74-2.png"); print(page.size)
