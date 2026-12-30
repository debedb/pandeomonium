"""#90 panel 8: the left and centre from c8b (the man in the top hat, the drive), the right side from c8c (DiNozzo, the two shadows), with a feathered seam down Lore. Writes c8d.png."""
import os
from PIL import Image
os.chdir(os.path.expanduser("~/g/git.debedb/pandeomonium-renders/basepairs"))
a, b = Image.open("c8b.png").convert("RGB"), Image.open("c8c.png").convert("RGB")
x0, x1 = 1070, 1100
m = Image.new("L", a.size)
m.paste(255, (x1, 0, a.width, a.height))
for x in range(x0, x1):
    m.paste(round(255 * (x - x0) / (x1 - x0)), (x, 0, x + 1, a.height))
Image.composite(b, a, m).save("c8d.png")
