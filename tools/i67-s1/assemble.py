"""#67 strip 1: panels 1-4 in two rows of two, panels 5 and 6 full width. Panel 5 gets one thought cloud fed by four trails."""
import math, os, sys
sys.path.insert(0, os.path.expanduser("~/g/git.debedb/pandeomonium/tools/pandeomonium"))
from PIL import Image, ImageDraw, ImageFont
from balloon212 import balloon, F
os.chdir(os.path.expanduser("~/g/git.debedb/pandeomonium-renders/malbork/s1"))
G, W = 6, 1536
W2 = (W - 3 * G) // 2; H = round(W2 * 1024 / 1536)
W3 = W - 2 * G; H5 = round(W3 * 1024 / 1536); H6 = 900
INK, CREAM = (20, 20, 20), (250, 246, 236)
TEXT = {"c3.png": [(330, 50, ["Next stop: Malbork."], (185, 100), 17)]}
# thought cloud: centre, text, and the head tops the trails lead to
CLOUD = (640, 105, ["What story down there", "awaits its end?"], 24,
         [(165, 160), (330, 185), (585, 220), (765, 300)])


def fit(src, w, h, ty=0.5):
    im = Image.open(src).convert("RGB"); s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    l, t = (im.width - w) // 2, round((im.height - h) * ty)
    return im.crop((l, t, l + w, t + h))


def thought(im, cx, cy, lines, size, heads):
    d = ImageDraw.Draw(im); font = ImageFont.truetype(F.format(""), size); lh = size + 6
    w = max(d.textlength(t, font=font) for t in lines) + 3 * size; h = lh * len(lines) + 2 * size
    a, b = w / 2, h / 2
    for hx, hy in heads:  # trails first, so the cloud sits on top of their ends
        ang = math.atan2(hy - cy, hx - cx)
        ex, ey = cx + a * math.cos(ang), cy + b * math.sin(ang)
        for k, r in enumerate((13, 10, 8, 6)):
            f = 0.18 + 0.19 * k
            px, py = ex + (hx - ex) * f, ey + (hy - ey) * f
            d.ellipse((px - r, py - r, px + r, py + r), fill=CREAM, outline=INK, width=2)
    n = 18
    for i in range(n):  # scalloped rim
        t = 2 * math.pi * i / n; px, py = cx + a * math.cos(t), cy + b * math.sin(t); r = size * 1.1
        d.ellipse((px - r, py - r, px + r, py + r), fill=CREAM, outline=INK, width=2)
    d.ellipse((cx - a, cy - b, cx + a, cy + b), fill=CREAM)
    y = cy - lh * len(lines) / 2
    for t in lines:
        d.text((cx - d.textlength(t, font=font) / 2, y), t, font=font, fill=INK); y += lh


page = Image.new("RGB", (W, 2 * H + H5 + H6 + 5 * G), "white"); d = ImageDraw.Draw(page)
y5 = 3 * G + 2 * H; y6 = y5 + H5 + G
LAY = {"c1.png": (G, G, W2, H), "c2.png": (2 * G + W2, G, W2, H),
       "c3.png": (G, 2 * G + H, W2, H), "c4.png": (2 * G + W2, 2 * G + H, W2, H),
       "c5.png": (G, y5, W3, H5), "c6.png": (G, y6, W3, H6)}
for src, (x, y, w, h) in LAY.items():
    im = fit(src, w, h, 0.85 if src == "c6.png" else 0.5)
    for cx, cy, lines, tail, size in TEXT.get(src, []):
        balloon(im, cx, cy, lines, tail, size=size)
    if src == "c5.png":
        thought(im, *CLOUD)
    page.paste(im, (x, y)); d.rectangle((x, y, x + w - 1, y + h - 1), outline=INK, width=2)
page.save("s67-1.png"); print(page.size)
