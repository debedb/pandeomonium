"""#74 strip 3 (the dice): two panels on top, the pan-out as one full-width panel below."""
import os, sys
sys.path.insert(0, os.path.expanduser("~/g/git.debedb/pandeomonium/tools/pandeomonium"))
from PIL import Image, ImageDraw
from balloon212 import balloon
os.chdir(os.path.expanduser("~/g/git.debedb/pandeomonium-renders/calendars/s3"))
G, W = 6, 1536
W2 = (W - 3 * G) // 2; H = round(W2 * 1024 / 1536)
W1 = W - 2 * G; H1 = round(W1 * 1024 / 1536)
INK = (20, 20, 20)
# (cx, cy, lines, tail, size) per panel, in panel coordinates; set after looking at the renders
TEXT = {"c1.png": [(400, 60, ["I think you don't..."], (300, 170), 18)],
        "c2.png": [(680, 60, ["Gee,", "ya think..."], (560, 205), 18)]}


def fit(src, w, h):
    im = Image.open(src).convert("RGB"); s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    l, t = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((l, t, l + w, t + h))


page = Image.new("RGB", (W, H + H1 + 3 * G), "white"); d = ImageDraw.Draw(page)
for src, x, y, w, h in [("c1.png", G, G, W2, H), ("c2.png", 2 * G + W2, G, W2, H), ("c3.png", G, 2 * G + H, W1, H1)]:
    im = fit(src, w, h)
    for cx, cy, lines, tail, size in TEXT.get(src, []):
        balloon(im, cx, cy, lines, tail, size=size)
    page.paste(im, (x, y)); d.rectangle((x, y, x + w - 1, y + h - 1), outline=INK, width=2)
page.save("s74-3.png"); print(page.size)
