"""#90: paint out the "THE SEQUENCER" lettering the model added to the machine's casing, by blending each column between the clean casing just above and below it. Writes c<n>p.png."""
import os, random
from PIL import Image
os.chdir(os.path.expanduser("~/g/git.debedb/pandeomonium-renders/basepairs"))
random.seed(90)
for name, (x0, y0, x1, y1) in {"c4": (602, 760, 712, 777),
                               "c6": (346, 675, 458, 692), "c7": (404, 741, 497, 762)}.items():
    im = Image.open(name + ".png").convert("RGB"); p = im.load()
    for x in range(x0, x1):
        a = [sum(p[x + k, y0 - 1][c] for k in (-2, -1, 0, 1, 2)) / 5 for c in range(3)]
        b = [sum(p[x + k, y1][c] for k in (-2, -1, 0, 1, 2)) / 5 for c in range(3)]
        for y in range(y0, y1):
            t, n = (y - y0 + 1) / (y1 - y0 + 1), random.gauss(0, 2.5)
            p[x, y] = tuple(max(0, min(255, round(a[c] * (1 - t) + b[c] * t + n))) for c in range(3))
    im.save(name + "p.png")
