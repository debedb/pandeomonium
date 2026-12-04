"""#74 strip 2 (the wakers): eight panels in four rows of two. Panel 5 is two half-width renders side by side, panel 7 is the Black Square, panel 8 is God (rendered as c5). The calendars, clocks and caller-ID digits are drawn by the model; only panels 6 and 8 carry balloons."""
import os, sys
sys.path.insert(0, os.path.expanduser("~/g/git.debedb/pandeomonium/tools/pandeomonium"))
from PIL import Image, ImageDraw
from balloon212 import balloon
os.chdir(os.path.expanduser("~/g/git.debedb/pandeomonium-renders/calendars/s2"))
G, W = 6, 1536
W2 = (W - 3 * G) // 2; H = round(W2 * 1024 / 1536)
WH = (W2 - G) // 2
INK = (20, 20, 20)
ORDER = ["c1.png", "c2.png", "c3.png", "c4.png", ("c5a.png", "c5b.png"), "c6.png", "c7.png", "c5.png"]
# (cx, cy, lines, tail, size) per panel, in panel coordinates; set after looking at the renders
TEXT = {"c5.png": [(250, 50, ["Let's see, what did I miss?"], (372, 138), 17)],
        "c6.png": [(150, 40, ["What year is this?"], (128, 118), 17)]}
Y = {"c5a.png": 0.85, "c5b.png": 0.85}


def fit(src, w, h, ty=0.5):
    im = Image.open(src).convert("RGB"); s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    l, t = (im.width - w) // 2, round((im.height - h) * ty)
    return im.crop((l, t, l + w, t + h))


page = Image.new("RGB", (W, 4 * H + 5 * G), "white"); d = ImageDraw.Draw(page)
for i, src in enumerate(ORDER):
    x = G + (i % 2) * (W2 + G); y = G + (i // 2) * (H + G)
    if isinstance(src, tuple):
        for k, s in enumerate(src):
            xx = x + k * (WH + G); w = WH if k == 0 else W2 - WH - G
            page.paste(fit(s, w, H, Y.get(s, 0.5)), (xx, y)); d.rectangle((xx, y, xx + w - 1, y + H - 1), outline=INK, width=2)
        continue
    im = fit(src, W2, H, Y.get(src, 0.5))
    for cx, cy, lines, tail, size in TEXT.get(src, []):
        balloon(im, cx, cy, lines, tail, size=size)
    page.paste(im, (x, y)); d.rectangle((x, y, x + W2 - 1, y + H - 1), outline=INK, width=2)
page.save("s74-2.png"); print(page.size)
