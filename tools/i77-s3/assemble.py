"""#77 strip 3 (It works on my machine): three square panels in a row, then the screen and the pan-out at full width. Lettering is drawn at render resolution, before scaling."""
import os
from PIL import Image, ImageDraw, ImageFont
os.chdir(os.path.expanduser("~/g/git.debedb/pandeomonium-renders/bridge/s3"))
F = "/System/Library/Fonts/Supplemental/Georgia{}.ttf"
G, W = 6, 1536
W3 = (W - 4 * G) // 3
W1 = W - 2 * G; H1 = round(W1 * 1024 / 1536)
INK, CREAM = (20, 20, 20), (250, 246, 236)
# render coordinates, set after looking at the renders
SPEECH = {"c1.png": [(420, 120, ["We hacked most of it", "together with Perl."], (600, 225), 44)],
          "c2.png": [(330, 80, ["Something is wrong here."], (520, 210), 40),
                     (235, 230, ["Do you want any", "help debugging?"], (175, 330), 38)],
          "c5.png": [(1240, 90, ["YAGNI"], (1290, 235), 52)]}
# (cx, cy, rx, ry, text, size, trails: list of (start, end))
THOUGHT = {"c3.png": (560, 130, 140, 75, "WTF?", 56, [((450, 185), (205, 355)), ((600, 200), (640, 305)), ((680, 185), (770, 740))])}


def balloon(img, cx, cy, lines, tail, size):
    d = ImageDraw.Draw(img); f = ImageFont.truetype(F.format(""), size)
    ws = [d.textlength(t, font=f) for t in lines]
    lh = size + 8; w, h = max(ws) + 2 * size, lh * len(lines) + size
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    r = min(h / 2, 1.6 * size)
    qx = min(max(tail[0], x0 + r), x1 - r); ey = y1 if tail[1] > cy else y0
    base = [(qx - 14, ey), (qx + 14, ey)]
    d.rounded_rectangle((x0, y0, x1, y1), radius=r, fill=CREAM, outline=INK, width=3)
    d.polygon(base + [tail], fill=CREAM); d.line([base[0], tail, base[1]], fill=INK, width=3)
    y = cy - lh * len(lines) / 2 + 4
    for t, tw in zip(lines, ws):
        d.text((cx - tw / 2, y), t, font=f, fill=INK); y += lh


def thought(img, cx, cy, rx, ry, text, size, trails):
    d = ImageDraw.Draw(img)
    for (sx, sy), (ex, ey) in trails:
        for k, rr in enumerate((16, 12, 9, 6)):
            t = (k + 1) / 5; x, y = sx + (ex - sx) * t, sy + (ey - sy) * t
            d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=CREAM, outline=INK, width=3)
    import math
    bumps = 14
    for i in range(bumps):   # scalloped edge: outlined circles round the ellipse, then the body over their inner halves
        a = 2 * math.pi * i / bumps; x, y = cx + rx * math.cos(a), cy + ry * math.sin(a); b = 0.42 * ry
        d.ellipse((x - b, y - b, x + b, y + b), fill=CREAM, outline=INK, width=3)
    d.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), fill=CREAM)
    f = ImageFont.truetype(F.format(" Bold"), size); tw = d.textlength(text, font=f)
    d.text((cx - tw / 2, cy - size * 0.62), text, font=f, fill=INK)


def panel(src, w, h):
    im = Image.open(src).convert("RGB")
    for a in SPEECH.get(src, []):
        balloon(im, *a)
    if src in THOUGHT:
        thought(im, *THOUGHT[src])
    s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    l, t = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((l, t, l + w, t + h))


page = Image.new("RGB", (W, W3 + 2 * H1 + 4 * G), "white"); d = ImageDraw.Draw(page)
spots = [("c1.png", G, G, W3, W3), ("c2.png", 2 * G + W3, G, W3, W3), ("c3.png", 3 * G + 2 * W3, G, W3, W3),
         ("c4.png", G, 2 * G + W3, W1, H1), ("c5.png", G, 3 * G + W3 + H1, W1, H1)]
for src, x, y, w, h in spots:
    page.paste(panel(src, w, h), (x, y)); d.rectangle((x, y, x + w - 1, y + h - 1), outline=INK, width=2)
page.save("s77-3.png"); print(page.size)
