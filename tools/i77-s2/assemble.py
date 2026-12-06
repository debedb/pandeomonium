"""#77 strip 2 (the observation lounge): the wide shot at full width with Picard's line, three square close-ups, then the two-shot and Judge Judy with the gavel. The four panels between are silent. caption() is unused now that the caption became the title."""
import os, re
from PIL import Image, ImageDraw, ImageFont
os.chdir(os.path.expanduser("~/g/git.debedb/pandeomonium-renders/bridge/s2"))
F = "/System/Library/Fonts/Supplemental/Georgia{}.ttf"
G, W = 6, 1536
W1 = W - 2 * G; H1 = round(W1 * 1024 / 1536)
W3 = (W - 4 * G) // 3
H = (W - 3 * G) * 2 // 5; WA, WB = W - 3 * G - H, H          # last row height; wide (3:2) and square widths
INK, CREAM = (20, 20, 20), (250, 246, 236)
# (cx, cy, lines, tail, size) in panel coordinates; set after looking at the renders
TEXT = {"c1.png": [(835, 492, ["Gentlemen—and entities—", "we will conduct this inquiry", "with Starfleet decorum."], (716, 566), 21)],
        "c6.png": [(212, 132, ["Everything is denied,", "this is too ridiculous.", "Bailiff, get everyone the hell", "out of our jurisdiction."], (392, 222), 21)]}
CAPTION = {}


def caption(img, x, y, text, size):
    d = ImageDraw.Draw(img); f = ImageFont.truetype(F.format(""), size); w = d.textlength(text, font=f)
    d.rectangle((x, y, x + w + size, y + size * 1.9), fill=CREAM, outline=INK, width=2)
    d.text((x + size / 2, y + size * .35), text, font=f, fill=INK)


def balloon(img, cx, cy, lines, tail, size):
    d = ImageDraw.Draw(img); fonts = [ImageFont.truetype(F.format(s), size) for s in ("", " Bold")]
    rows = [[(t, fonts[i % 2]) for i, t in enumerate(re.split(r"\*\*", ln)) if t] for ln in lines]
    ws = [sum(d.textlength(t, font=f) for t, f in r) for r in rows]
    lh = size + 5; w, h = max(ws) + 2 * size, lh * len(lines) + size
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    r = min(h / 2, 1.6 * size)
    qx, qy = min(max(tail[0], x0 + r), x1 - r), min(max(tail[1], y0 + r), y1 - r)   # nearest point of the box core
    if abs(tail[0] - qx) > abs(tail[1] - qy):                                          # tail leaves through a side
        ex = x1 if tail[0] > qx else x0; base = [(ex, qy - 10), (ex, qy + 10)]
    else:
        ey = y1 if tail[1] > qy else y0; base = [(qx - 10, ey), (qx + 10, ey)]
    d.rounded_rectangle((x0, y0, x1, y1), radius=r, fill=CREAM, outline=INK, width=2)
    d.polygon(base + [tail], fill=CREAM); d.line([base[0], tail, base[1]], fill=INK, width=2)
    y = cy - lh * len(lines) / 2
    for row, rw in zip(rows, ws):
        x = cx - rw / 2
        for t, f in row:
            d.text((x, y), t, font=f, fill=INK); x += d.textlength(t, font=f)
        y += lh


def fit(src, w, h):
    im = Image.open(src).convert("RGB"); s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    l, t = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((l, t, l + w, t + h))


page = Image.new("RGB", (W, H1 + W3 + H + 4 * G), "white"); d = ImageDraw.Draw(page)
cells = [("c1.png", G, G, W1, H1)] + [(f"c{i + 2}.png", G + i * (W3 + G), 2 * G + H1, W3, W3) for i in range(3)] + \
        [("c5.png", G, 3 * G + H1 + W3, WB, H), ("c6.png", 2 * G + WB, 3 * G + H1 + W3, WA, H)]
for src, x, y, w, h in cells:
    im = fit(src, w, h)
    for a in TEXT.get(src, []):
        balloon(im, *a)
    if src in CAPTION:
        caption(im, *CAPTION[src])
    page.paste(im, (x, y)); d.rectangle((x, y, x + w - 1, y + h - 1), outline=INK, width=2)
page.save("s77-2.png"); print(page.size)
