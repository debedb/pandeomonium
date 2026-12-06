"""#77 strip 2: tile the Wrong Bridge wide shot and this strip's close-ups into one cast sheet (refs/cast-s2.png) and shrink the lounge reference, for panel 1. Run after panels 2 to 6."""
import os
from PIL import Image
os.chdir(os.path.expanduser("~/g/git.debedb/pandeomonium-renders/bridge"))


def tile(f, w, h):
    im = Image.open(f).convert("RGB"); s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s))); l, t = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((l, t, l + w, t + h))


p = Image.new("RGB", (1536, 1024))
p.paste(tile("s1/c5.png", 1024, 512), (0, 0)); p.paste(tile("s2/c2.png", 512, 512), (1024, 0))
for k, f in enumerate(["s2/c3.png", "s2/c4.png", "s2/c5.png", "refs/judy.png"]):   # Judy from the photo, so she is not yet rolling her eyes
    p.paste(tile(f, 384, 512), (k * 384, 512))
p.save("refs/cast-s2.png")
Image.open("refs/lounge.png").resize((1024, 768)).save("refs/lounge-s.png")
