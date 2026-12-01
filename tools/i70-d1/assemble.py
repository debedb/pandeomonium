"""#70 Proof of Delivery strip 1: row 1 = panel 1 (portrait) + panel 2 (wide); row 2 = panels 3 and 4; row 3 = panel 5, a full-width band with Orange's caption."""
import os, sys
sys.path.insert(0, os.path.expanduser("~/g/git.debedb/pandeomonium/tools/pandeomonium"))
from PIL import Image, ImageDraw, ImageFont
from balloon212 import balloon
os.chdir(os.path.expanduser("~/g/git.debedb/pandeomonium-renders/delivery/d1"))
G, W = 6, 1536
H1 = 700; W1 = round(H1 * 1024 / 1536); WP2 = W - 3 * G - W1
W2 = (W - 3 * G) // 2; H = round(W2 * 1024 / 1536)
W3 = W - 2 * G; H5 = 900
INK = (20, 20, 20)
# (cx, cy, lines, tail, size) per panel, in panel coordinates; set after looking at the renders
TEXT = {"c2.png": [(330, 52, ["Do you know what you're about to see?"], (440, 190), 17),
                  (945, 268, ["Worlds are colliding!"], (900, 330), 17)],
        "c3.png": [(300, 40, ["WHERE THE HELL IS MALONE?"], (232, 104), 18)]}
CAPTION = {"c5.png": (560, "Four mailmen. One dog. One door.")}
Y = {"c5.png": 0.04}


def fit(src, w, h, ty=0.5):
    im = Image.open(src).convert("RGB"); s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    l, t = (im.width - w) // 2, round((im.height - h) * ty)
    return im.crop((l, t, l + w, t + h))


def caption(im, x0, text, size=20):
    d = ImageDraw.Draw(im); f = ImageFont.truetype("/System/Library/Fonts/Supplemental/Georgia Italic.ttf", size)
    w = d.textlength(text, font=f) + 2 * size; h = size * 2
    d.rectangle((x0, 10, x0 + w, 10 + h), fill=(250, 238, 190), outline=INK, width=2)
    d.text((x0 + size, 10 + size / 2 - 1), text, font=f, fill=INK)


page = Image.new("RGB", (W, H1 + H + H5 + 4 * G), "white"); d = ImageDraw.Draw(page)
y2 = 2 * G + H1; y3 = y2 + H + G
LAY = {"c1.png": (G, G, W1, H1), "c2.png": (2 * G + W1, G, WP2, H1),
       "c3.png": (G, y2, W2, H), "c4.png": (2 * G + W2, y2, W2, H),
       "c5.png": (G, y3, W3, H5)}
for src, (x, y, w, h) in LAY.items():
    im = fit(src, w, h, Y.get(src, 0.5))
    for cx, cy, lines, tail, size in TEXT.get(src, []):
        balloon(im, cx, cy, lines, tail, size=size)
    if src in CAPTION:
        caption(im, *CAPTION[src])
    page.paste(im, (x, y)); d.rectangle((x, y, x + w - 1, y + h - 1), outline=INK, width=2)
page.save("s70-d1.png"); print(page.size)
