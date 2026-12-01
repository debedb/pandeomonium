"""#70 strip 1 (The Crying of Lot 48): panels 1-4 in two rows of two, panel 5 a short full-width band."""
import os, sys
sys.path.insert(0, os.path.expanduser("~/g/git.debedb/pandeomonium/tools/pandeomonium"))
from PIL import Image, ImageDraw, ImageFont
from balloon212 import balloon
os.chdir(os.path.expanduser("~/g/git.debedb/pandeomonium-renders/lot48/s1"))
G, W = 6, 1536
W2 = (W - 3 * G) // 2; H = round(W2 * 1024 / 1536)
W3 = W - 2 * G; H5 = 680
INK = (20, 20, 20)
Y = {"c5.png": 0.42}  # vertical crop position for the band
# (cx, cy, lines, tail, size) per panel, in panel coordinates; set after looking at the renders
TEXT = {"c3.png": [(165, 24, ["Lot forty-eight..."], (100, 62), 17)]}


def fit(src, w, h, ty=0.5):
    im = Image.open(src).convert("RGB"); s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    l, t = (im.width - w) // 2, round((im.height - h) * ty)
    return im.crop((l, t, l + w, t + h))



page = Image.new("RGB", (W, 2 * H + H5 + 4 * G), "white"); d = ImageDraw.Draw(page)
y5 = 3 * G + 2 * H
LAY = {"c1.png": (G, G, W2, H), "c2.png": (2 * G + W2, G, W2, H),
       "c3.png": (G, 2 * G + H, W2, H), "c4.png": (2 * G + W2, 2 * G + H, W2, H),
       "c5.png": (G, y5, W3, H5)}
for src, (x, y, w, h) in LAY.items():
    im = fit(src, w, h, Y.get(src, 0.5))
    for cx, cy, lines, tail, size in TEXT.get(src, []):
        balloon(im, cx, cy, lines, tail, size=size)
    page.paste(im, (x, y)); d.rectangle((x, y, x + w - 1, y + h - 1), outline=INK, width=2)
page.save("s70-1.png"); print(page.size)
