"""#63 strip 1: panels 1 and 2 side by side, panel 3 full width below."""
import os, sys
sys.path.insert(0, os.path.expanduser("~/g/git.debedb/pandeomonium/tools/pandeomonium"))
from PIL import Image, ImageDraw
from balloon212 import balloon
os.chdir(os.path.expanduser("~/g/git.debedb/pandeomonium-renders/show/s1"))
G, W = 6, 1536
W2 = (W - 3 * G) // 2; H = round(W2 * 1024 / 1536)
W3 = W - 2 * G; H3 = round(W3 * 1024 / 1536)
INK = (20, 20, 20)
TEXT = {"c1.png": [(205, 175, ["Empty spaces."], (105, 235), 14),
                   (560, 165, ["What are we living for?"], (675, 245), 14)],
        "c2.png": [(330, 62, ["Anyway..."], (425, 122), 15)],
        "c3.png": [(1010, 110, ["The show must go on!"], (765, 205), 22)]}


def fit(src, w, h, ty=0.5):
    im = Image.open(src).convert("RGB"); s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    l, t = (im.width - w) // 2, round((im.height - h) * ty)
    return im.crop((l, t, l + w, t + h))


page = Image.new("RGB", (W, H + H3 + 3 * G), "white"); d = ImageDraw.Draw(page)
for src, (x, y, w, h) in {"c1.png": (G, G, W2, H), "c2.png": (2 * G + W2, G, W2, H), "c3.png": (G, 2 * G + H, W3, H3)}.items():
    im = fit(src, w, h)
    for cx, cy, lines, tail, size in TEXT.get(src, []):
        balloon(im, cx, cy, lines, tail, size=size)
    page.paste(im, (x, y)); d.rectangle((x, y, x + w - 1, y + h - 1), outline=INK, width=2)
page.save("s63-1.png"); print(page.size)
