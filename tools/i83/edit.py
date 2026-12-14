"""#83: repaint only the groundhog in panel 4 of Как молоды мы были (556) as the canon animal from Six More Weeks... (58).
Masked gpt-image-2 edit of the original render; every pixel outside the mask is kept. Usage: edit.py SRC REF OUT"""
import base64, io, json, os, sys, urllib.request
from PIL import Image, ImageDraw, ImageFilter
src, ref, out = sys.argv[1:4]
BOX = (720, 330, 1290, 860)  # the groundhog on the quilt, in render pixels; set by looking at c4.png
PROMPT = ("Inside the masked area only, replace the animal sitting upright on the quilt next to the man with exactly the groundhog "
          "in the second image, drawn photorealistically to match the photo: plump and round, ginger-brown fur with a darker grizzled "
          "brown back, a lighter cream muzzle and chin, small round ears, shiny black eyes, long white whiskers. Same pose: sitting "
          "upright on the quilt, facing left toward the man, looking back at him calmly. Same lighting as the room. Keep the quilt, bed "
          "and nightstand around it unchanged.")
im = Image.open(src).convert("RGB")
mask = Image.new("RGBA", im.size, (0, 0, 0, 255)); ImageDraw.Draw(mask).rectangle(BOX, fill=(0, 0, 0, 0))
def png(i): b = io.BytesIO(); i.save(b, "PNG"); return b.getvalue()
B = "----p83"
def part(n, v): return f'--{B}\r\nContent-Disposition: form-data; name="{n}"\r\n\r\n{v}\r\n'.encode()
def filepart(n, fn, d): return f'--{B}\r\nContent-Disposition: form-data; name="{n}"; filename="{fn}"\r\nContent-Type: image/png\r\n\r\n'.encode() + d + b"\r\n"
body = (part("model", "gpt-image-2") + part("prompt", PROMPT) + part("size", f"{im.width}x{im.height}") + part("quality", "high")
        + filepart("image[]", "panel.png", png(im)) + filepart("image[]", "groundhog.png", png(Image.open(ref).convert("RGB")))
        + filepart("mask", "mask.png", png(mask)) + f"--{B}--\r\n".encode())
req = urllib.request.Request("https://api.openai.com/v1/images/edits", data=body, method="POST",
                             headers={"Authorization": "Bearer " + os.environ["OPENAI_API_KEY"], "Content-Type": f"multipart/form-data; boundary={B}"})
with urllib.request.urlopen(req, timeout=400) as r:
    gen = Image.open(io.BytesIO(base64.b64decode(json.load(r)["data"][0]["b64_json"]))).convert("RGB").resize(im.size, Image.LANCZOS)
gen.save(out.replace(".png", "-raw.png"))
keep = Image.new("L", im.size, 255); ImageDraw.Draw(keep).rectangle(BOX, fill=0); keep = keep.filter(ImageFilter.GaussianBlur(6))
res = gen.copy(); res.paste(im, mask=keep); res.save(out); print(out)
