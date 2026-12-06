"""#77 strip 1 (Wrong Bridge): two rows of a wide panel and a square one, then the wide shot at full width. Balloons take **bold** words and grow their tail from the edge nearest the speaker."""
import os, re
from PIL import Image, ImageDraw, ImageFont
os.chdir(os.path.expanduser("~/g/git.debedb/pandeomonium-renders/bridge/s1"))
F = "/System/Library/Fonts/Supplemental/Georgia{}.ttf"
G, W = 6, 1536
H = (W - 3 * G) * 2 // 5; WA, WB = W - 3 * G - H, H          # row height; wide (3:2) and square widths
W5 = W - 2 * G; H5 = round(W5 * 1024 / 1536)
INK, CREAM = (20, 20, 20), (250, 246, 236)
# (cx, cy, lines, tail, size) in panel coordinates; set after looking at the renders
TEXT = {"c1.png": [(470, 50, ["Mr. Data, lay in a course... for whatever.", "Just let it be. It won't be long."], (488, 112), 19)],
        "c2.png": [(110, 72, ["We are prepared to", "explore new life and", "new civilizations—", "and to **boldly** split", "infinitives."], (226, 212), 17)],
        "c3.png": [(245, 56, ["Picard to O'Brien.", "This is **not** the right bridge.", "What are you doing, Chief?"], (446, 96), 19)],
        "c4.png": [(96, 70, ["Welcome to", "the party, pal.", "Take a number."], (186, 196), 19)],
        "c5.png": [(745, 124, ["Look, I don't care if you're the", "Father, the Son, the Holy Ghost,", "or the guy who threw the thunderbolt", "at the precinct—some lunatic",
                               "sent me to this bridge, and none", "of you have a permit."], (600, 248), 21)]}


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


page = Image.new("RGB", (W, 2 * H + H5 + 4 * G), "white"); d = ImageDraw.Draw(page)
cells = [("c1.png", G, G, WA, H), ("c2.png", 2 * G + WA, G, WB, H),
         ("c3.png", G, 2 * G + H, WA, H), ("c4.png", 2 * G + WA, 2 * G + H, WB, H),
         ("c5.png", G, 3 * G + 2 * H, W5, H5)]
for src, x, y, w, h in cells:
    im = fit(src, w, h)
    for a in TEXT.get(src, []):
        balloon(im, *a)
    page.paste(im, (x, y)); d.rectangle((x, y, x + w - 1, y + h - 1), outline=INK, width=2)
page.save("s77-1.png"); print(page.size, WA, WB, H)
