"""#87 (How can the network intersect?): row 1 wide (the slope), row 2 the three grids, row 3 their makers under them, row 4 wide (Gilliam's card). No balloons."""
import os
from PIL import Image, ImageDraw
os.chdir(os.path.expanduser("~/g/git.debedb/pandeomonium-renders/network"))
G, W = 6, 1536
INK = (20, 20, 20)
WIDE_H, TALL_H = 700, 720
W3 = (W - 4 * G) // 3
ROWS = [(WIDE_H, [("c1.png", 0.45)]),
        (TALL_H, [("c2a.png", 0.5), ("c2b.png", 0.5), ("c2c.png", 0.5)]),
        (TALL_H, [("c3a.png", 0.4), ("c3b.png", 0.4), ("c3c.png", 0.4)]),
        (WIDE_H, [("c4o.png", 0.08)])]


def fit(src, w, h, ty=0.5):
    im = Image.open(src).convert("RGB"); s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    l, t = (im.width - w) // 2, round((im.height - h) * ty)
    return im.crop((l, t, l + w, t + h))


page = Image.new("RGB", (W, sum(h for h, _ in ROWS) + (len(ROWS) + 1) * G), "white"); d = ImageDraw.Draw(page)
y = G
for h, cells in ROWS:
    w = W - 2 * G if len(cells) == 1 else W3
    for i, (src, ty) in enumerate(cells):
        x = G + i * (w + G)
        page.paste(fit(src, w, h, ty), (x, y)); d.rectangle((x, y, x + w - 1, y + h - 1), outline=INK, width=2)
    y += h + G
page.save("s87.png"); print(page.size)
