"""#84 (И мой сурок со мною): four panels in two rows of two, balloons in Georgia."""
import os, sys
sys.path.insert(0, os.path.expanduser("~/g/git.debedb/pandeomonium/tools/pandeomonium"))
from PIL import Image, ImageDraw
from balloon212 import balloon
os.chdir(os.path.expanduser("~/g/git.debedb/pandeomonium-renders/surok"))
G, W = 6, 1536
W2 = (W - 3 * G) // 2; H = round(W2 * 1024 / 1536)
INK = (20, 20, 20)
ORDER = ["c1.png", "c2.png", "c3.png", "c4.png"]
# (cx, cy, lines, tail, size) per panel, in panel coordinates; set after looking at the renders
TEXT = {
    "c2.png": [(250, 40, ["Ты календарь перевернул!"], (228, 125), 17)],
    "c3.png": [(500, 34, ["Я тебя никогда не забуду!"], (538, 62), 17),
               (330, 150, ["Я её никогда не увижу"], (385, 306), 17)],
    "c4.png": [(330, 32, ["Видишь сурка?"], (505, 140), 17),
               (110, 80, ["Нет."], (180, 140), 17),
               (610, 85, ["И я не вижу.", "А он есть!"], (540, 135), 17)],
}


def fit(src, w, h, ty=0.5):
    im = Image.open(src).convert("RGB"); s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    l, t = (im.width - w) // 2, round((im.height - h) * ty)
    return im.crop((l, t, l + w, t + h))


page = Image.new("RGB", (W, 2 * H + 3 * G), "white"); d = ImageDraw.Draw(page)
for i, src in enumerate(ORDER):
    x = G + (i % 2) * (W2 + G); y = G + (i // 2) * (H + G)
    im = fit(src, W2, H)
    for cx, cy, lines, tail, size in TEXT.get(src, []):
        balloon(im, cx, cy, lines, tail, size=size)
    page.paste(im, (x, y)); d.rectangle((x, y, x + W2 - 1, y + H - 1), outline=INK, width=2)
page.save("s84.png"); print(page.size)
