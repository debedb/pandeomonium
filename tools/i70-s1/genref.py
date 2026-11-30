"""#70: draw a reference image from text only (no input refs) with gpt-image-2. Usage: genref.py PROMPT_FILE OUT"""
import base64, io, json, os, sys, urllib.request
from PIL import Image
prompt, out = open(sys.argv[1]).read(), sys.argv[2]
req = urllib.request.Request("https://api.openai.com/v1/images/generations", method="POST",
                             data=json.dumps({"model": "gpt-image-2", "prompt": prompt, "size": os.environ.get("SIZE", "1024x1536"),
                                              "quality": "high"}).encode(),
                             headers={"Authorization": "Bearer " + os.environ["OPENAI_API_KEY"], "Content-Type": "application/json"})
try:
    with urllib.request.urlopen(req, timeout=580) as r:
        data = json.load(r)["data"][0]["b64_json"]
except urllib.error.HTTPError as e:
    sys.exit(f"{out}: HTTP {e.code} {e.read().decode()[:500]}")
Image.open(io.BytesIO(base64.b64decode(data))).convert("RGB").save(out); print(out)
