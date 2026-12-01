"""#70 Proof of Delivery strip 2: six panels in three rows of two. Panel 1 has a caption and Sharik's bilingual bark; panel 2 has Cliff's balloon drowned by the dryer's sound effect."""
import os, sys
sys.path.insert(0, os.path.expanduser("~/g/git.debedb/pandeomonium/tools/pandeomonium"))
from PIL import Image, ImageDraw, ImageFont
from balloon212 import balloon
os.chdir(os.path.expanduser("~/g/git.debedb/pandeomonium-renders/delivery/d2"))
G, W = 6, 1536
W2 = (W - 3 * G) // 2; H = round(W2 * 1024 / 1536)
INK = (20, 20, 20)
# (cx, cy, lines, tail, size) per panel, in panel coordinates; set after looking at the renders
TEXT = {"c1.png": [(190, 190, ["ГАВ!", "WOOF!"], (250, 275), 17)],
        "c2.png": [(300, 42, ["So he's reaching for the glove box, right?", "And I'm thinking..."], (342, 140), 15)],
        "c3.png": [(160, 40, ["Ток я вам её не отдам, потому что", "у вас доку́ментов нету."], (255, 112), 15)]}
CAPTION = {"c1.png": (10, "Keep walking. Just keep walking.")}
SFX = {"c2.png": (60, -12, "WHRRRRRRRRRR", 42, -4)}
Y = {}


def fit(src, w, h, ty=0.5):
    im = Image.open(src).convert("RGB"); s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    l, t = (im.width - w) // 2, round((im.height - h) * ty)
    return im.crop((l, t, l + w, t + h))


def caption(im, x0, text, size=18):
    d = ImageDraw.Draw(im); f = ImageFont.truetype("/System/Library/Fonts/Supplemental/Georgia Italic.ttf", size)
    w = d.textlength(text, font=f) + 2 * size; h = size * 2
    d.rectangle((x0, 10, x0 + w, 10 + h), fill=(250, 238, 190), outline=INK, width=2)
    d.text((x0 + size, 10 + size / 2 - 1), text, font=f, fill=INK)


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
    for cx, cy, lines, tail, size in TEXT.get(src, []):
        balloon(im, cx, cy, lines, tail, size=size)
    if src in SFX:
        sfx(im, *SFX[src])
    if src in CAPTION:
        caption(im, *CAPTION[src])
    page.paste(im, (x, y)); d.rectangle((x, y, x + W2 - 1, y + H - 1), outline=INK, width=2)
page.save("s70-d2.png"); print(page.size)
