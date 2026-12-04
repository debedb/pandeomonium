"""#74 strip 1 (the dream): six panels in three rows of two. Panel 2 has the sung line, panel 3 two wordless sparrow balloons, panel 4 the hijacked line, panel 5 the held note as lettering."""
import os, sys
sys.path.insert(0, os.path.expanduser("~/g/git.debedb/pandeomonium/tools/pandeomonium"))
from PIL import Image, ImageDraw, ImageFont
from balloon212 import balloon
os.chdir(os.path.expanduser("~/g/git.debedb/pandeomonium-renders/calendars/s1"))
G, W = 6, 1536
W2 = (W - 3 * G) // 2; H = round(W2 * 1024 / 1536)
INK = (20, 20, 20)
# (cx, cy, lines, tail, size) per panel, in panel coordinates; set after looking at the renders
SUNG = {"c2.png": [(270, 75, ["Я календарь переверну..."], (395, 122), 17)],
        "c4.png": [(330, 40, ["...и снова третье сентября-а-а-а..."], (330, 130), 17)]}
# wordless balloons: (cx, cy, tail)
NOTES = {"c3.png": [(150, 60, (212, 128)), (600, 70, (548, 142))]}
SFX = {"c5.png": (330, 6, "A-A-A-A-A-A-A-A-A!", 44, -3)}
Y = {}


def fit(src, w, h, ty=0.5):
    im = Image.open(src).convert("RGB"); s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    l, t = (im.width - w) // 2, round((im.height - h) * ty)
    return im.crop((l, t, l + w, t + h))


def notes(im, cx, cy, tail, size=26):
    balloon(im, cx, cy, [" " * 22], tail, size=17)
    f = ImageFont.truetype("/System/Library/Fonts/Apple Symbols.ttf", size); d = ImageDraw.Draw(im)
    t = "♪ ♫ ♪ ♬ ♪"; d.text((cx - d.textlength(t, font=f) / 2, cy - size / 2 - 2), t, font=f, fill=INK)


def sfx(im, x, y, text, size, angle):
    f = ImageFont.truetype("/System/Library/Fonts/Supplemental/Impact.ttf", size)
    tmp = Image.new("RGBA", (int(size * len(text) * 0.75) + 40, size + 40), (0, 0, 0, 0))
    d = ImageDraw.Draw(tmp)
    d.text((20, 10), text, font=f, fill=(250, 246, 236), stroke_width=5, stroke_fill=INK)
    tmp = tmp.rotate(angle, expand=True, resample=Image.BICUBIC)
    im.paste(tmp, (x, y), tmp)


page = Image.new("RGB", (W, 3 * H + 4 * G), "white"); d = ImageDraw.Draw(page)
for i in range(6):
    src = f"c{i + 1}.png"; x = G + (i % 2) * (W2 + G); y = G + (i // 2) * (H + G)
    im = fit(src, W2, H, Y.get(src, 0.5))
    for cx, cy, lines, tail, size in SUNG.get(src, []):
        balloon(im, cx, cy, lines, tail, note=True, size=size)
    for a in NOTES.get(src, []):
        notes(im, *a)
    if src in SFX:
        sfx(im, *SFX[src])
    page.paste(im, (x, y)); d.rectangle((x, y, x + W2 - 1, y + H - 1), outline=INK, width=2)
page.save("s74-1.png"); print(page.size)
