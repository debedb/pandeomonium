"""#90 (Base Pairs & Brass Lamps): panel 1 wide, 2-7 in three rows of two, panel 8 wide. Balloons in Georgia; role tags are not lettered."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pandeomonium"))
from PIL import Image, ImageDraw, ImageFont
from balloon212 import balloon, F
os.chdir(os.path.expanduser("~/g/git.debedb/pandeomonium-renders/basepairs"))
G, W = 6, 1536
INK, CREAM = (20, 20, 20), (250, 246, 236)
WW, W2 = W - 2 * G, (W - 3 * G) // 2
ROWS = [(1016, ["c1c.png"]), (W2, ["c2p.png", "c3b.png"]), (W2, ["c4p.png", "c5p.png"]), (W2, ["c6p.png", "c7p.png"]), (1016, ["c8d.png"])]
CAPTION = "Meanwhile, in the basement lab (which has always had a gaslight)."
# (cx, cy, lines, tail, size) per panel, in panel coordinates, in speaking order
TEXT = {
    "c1c.png": [(1230, 48, ["Swab me again, brother. Let's prove", "which one of us is the recessive prototype."], (1110, 212), 17),
                (470, 130, ["Your hostility suggests a surplus", "of malice, Lore. Or an improperly", "buffered reagent."], (440, 235), 17),
                (965, 140, ["Both of you hold still.", "And just for the record, I am not", "letting Sherlock Crick take", "first author on this memo."], (893, 262), 17)],
    "c2p.png": [(170, 42, ["Fascinating. The base-pair", "sequences are an exact match."], (212, 96), 17),
                (575, 50, ["Wait a minute. You're telling me", "I'm legally related to this", "walking toaster?"], (485, 118), 17),
                (655, 143, ["Forget the match.", "Wait a second…"], (632, 192), 17)],
    "c3b.png": [(170, 42, ["You two are Soong-type androids.", "You don't have DNA."], (338, 182), 17),
                (55, 135, ["…Oh."], (120, 188), 17), (665, 80, ["…Oh."], (610, 128), 17)],
    "c4p.png": [(250, 40, ["Cousin."], (190, 92), 17), (640, 115, ["Cousin."], (592, 178), 17)],
    "c5p.png": [(112, 80, ["Oh, come on."], (125, 140), 17)],
    "c6p.png": [(258, 43, ["Gibbs! Nobody logged the holodeck emitter, nobody logged", "the 1891 apothecary glass, and the two identical golden guys", "just swabbed each other for a Nature paper!"], (140, 114), 16),
                (636, 62, ["Perhaps we are", "unwelcome."], (600, 98), 17),
                (405, 190, ["Ya think, Sherlock?"], (285, 140), 17)],
    "c7p.png": [(480, 40, ["You do not talk about Fight Club."], (385, 120), 17),
                (635, 108, ["What number rule is that?"], (618, 154), 17),
                (500, 205, ["I never said it."], (408, 192), 17)],
}


def fit(src, w, h, ty=0.5):
    im = Image.open(src).convert("RGB"); s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    l, t = (im.width - w) // 2, round((im.height - h) * ty)
    return im.crop((l, t, l + w, t + h))


page = Image.new("RGB", (W, sum(h for h, _ in ROWS) + (len(ROWS) + 1) * G), "white"); d = ImageDraw.Draw(page)
y = G
for h, cells in ROWS:
    w = WW if len(cells) == 1 else W2
    for i, src in enumerate(cells):
        x = G + i * (w + G); im = fit(src, w, h); di = ImageDraw.Draw(im)
        if src == "c1c.png":
            f = ImageFont.truetype(F.format(" Italic"), 18); tw = di.textlength(CAPTION, font=f)
            di.rectangle((0, 0, tw + 24, 34), fill=CREAM, outline=INK, width=2); di.text((12, 6), CAPTION, font=f, fill=INK)
        if src == "c8d.png":
            di.text((860, 118), "hssssss", font=ImageFont.truetype(F.format(" Italic"), 30), fill=(244, 222, 170), stroke_width=2, stroke_fill=INK)
        for cx, cy, lines, tail, size in TEXT.get(src, []):
            balloon(im, cx, cy, lines, tail, size=size)
        page.paste(im, (x, y)); d.rectangle((x, y, x + w - 1, y + h - 1), outline=INK, width=2)
    y += h + G
page.save("s90.png"); print(page.size)
page.crop((0, 0, W, 1800)).save("v1.png"); page.crop((0, 1780, W, 3320)).save("v2.png"); page.crop((0, 3300, W, page.height)).save("v3.png")
