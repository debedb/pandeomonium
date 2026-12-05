"""#77 strip 0 (hey zeus): three square panels on top, two wide panels below; one shout, two thoughts, one line spoken by two (two tails)."""
import os, sys
sys.path.insert(0, os.path.expanduser("~/g/git.debedb/pandeomonium/tools/pandeomonium"))
from PIL import Image, ImageDraw, ImageFont
from balloon212 import balloon, F
os.chdir(os.path.expanduser("~/g/git.debedb/pandeomonium-renders/bridge/s0"))
G, W = 6, 1536
W3 = (W - 4 * G) // 3; H3 = W3
W2 = (W - 3 * G) // 2; H2 = round(W2 * 1024 / 1536)
INK, CREAM = (20, 20, 20), (250, 246, 236)
# (cx, cy, lines, tail, size) in panel coordinates; set after looking at the renders
SAY = {"c1.png": [(196, 26, ["Jesus!"], (250, 58), 20)],
       "c5.png": [(500, 40, ["¿Te parezco boricua?"], (436, 92), 19), (500, 40, ["¿Te parezco boricua?"], (556, 90), 19)]}
THINK = {"c2.png": [(115, 70, "Jesus?", (228, 150), 22)],
         "c3.png": [(120, 60, "Hey, Zeus?", (238, 132), 20)]}


def thought(img, cx, cy, text, toward, size):
    d = ImageDraw.Draw(img); font = ImageFont.truetype(F.format(" Italic"), size)
    w, h = d.textlength(text, font=font) + 2.4 * size, 2.6 * size
    d.ellipse((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), fill=CREAM, outline=INK, width=2)
    x0, y0 = cx + w * .28, cy + h * .5
    for t, r in ((.25, 8), (.55, 6), (.82, 4)):
        x, y = x0 + (toward[0] - x0) * t, y0 + (toward[1] - y0) * t
        d.ellipse((x - r, y - r, x + r, y + r), fill=CREAM, outline=INK, width=2)
    d.text((cx - d.textlength(text, font=font) / 2, cy - size * .62), text, font=font, fill=INK)


def fit(src, w, h):
    im = Image.open(src).convert("RGB"); s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    l, t = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((l, t, l + w, t + h))


page = Image.new("RGB", (W, H3 + H2 + 3 * G), "white"); d = ImageDraw.Draw(page)
cells = [(f"c{i + 1}.png", G + i * (W3 + G), G, W3, H3) for i in range(3)] + \
        [(f"c{i + 4}.png", G + i * (W2 + G), 2 * G + H3, W2, H2) for i in range(2)]
for src, x, y, w, h in cells:
    im = fit(src, w, h)
    for cx, cy, lines, tail, size in SAY.get(src, []):
        balloon(im, cx, cy, lines, tail, size=size)
    for a in THINK.get(src, []):
        thought(im, *a)
    page.paste(im, (x, y)); d.rectangle((x, y, x + w - 1, y + h - 1), outline=INK, width=2)
page.save("s77-0.png"); print(page.size)
