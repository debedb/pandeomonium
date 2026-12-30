"""#90 (Base Pairs & Brass Lamps): upload the strip and create (or, after a re-render, update) a DRAFT post after "How can the network intersect?" (598), with a "Previously on" link to "Layer 2 or Layer 3?" (426). Publishing and the next link happen on approval. Resumable via state.json."""
import html, json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pandeomonium"))
import urllib.parse, urllib.request, subprocess

SITE, HOME, PREV = 258340798, "https://pandeomonium.debedb.com", 598
TITLE = "Base Pairs & Brass Lamps"
FILE = os.path.expanduser("~/g/git.debedb/pandeomonium-renders/basepairs/s90.png")
ALT = "Eight panels in a basement forensic lab with a Victorian gas lamp over the bench. Caption: “Meanwhile, in the basement lab (which has always had a gaslight).” Data, in a deerstalker and tweed cape, and Lore, in a Victorian waistcoat, hold pipettes over tubes labelled HYDE and JEKYLL. Geordi La Forge, in tweed, holds a clipboard stamped The Double Helix. A man in a top hat, face hidden, plugs a brass drive into the DNA sequencer while Elizabeth Holmes smiles; in the far corner Plato and a groundhog watch their shadows. Lore: “Swab me again, brother. Let's prove which one of us is the recessive prototype.” Data: “Your hostility suggests a surplus of malice, Lore. Or an improperly buffered reagent.” Geordi: “Both of you hold still. And just for the record, I am not letting Sherlock Crick take first author on this memo.” The screen: DNA ANALYSIS: 100% MATCH, SAMPLE A (JEKYLL) == SAMPLE B (HYDE). Data: “Fascinating. The base-pair sequences are an exact match.” Lore: “Wait a minute. You're telling me I'm legally related to this walking toaster?” Geordi: “Forget the match. Wait a second…” Geordi: “You two are Soong-type androids. You don't have DNA.” Data and Lore: “…Oh.” A gloved hand turns the brass drive; the screen: 0.0% DNA FOUND, 100% SYNTHETIC. The screen: HOLMES, S., HOLMES, E., DISTANT COUSINS. Data: “Cousin.” Elizabeth Holmes: “Cousin.” Printouts pour out of the sequencer; Geordi holds one, WATSON, J. == WATSON, J., 100% MATCH: “Oh, come on.” Abby Sciuto, with a giant CAF-POW! cup, points into the lab from the doorway beside Gibbs: “Gibbs! Nobody logged the holodeck emitter, nobody logged the 1891 apothecary glass, and the two identical golden guys just swabbed each other for a Nature paper!” Data, adjusting his deerstalker: “Perhaps we are unwelcome.” Gibbs: “Ya think, Sherlock?” Gibbs, his hand on the valve of the gas lamp: “You do not talk about Fight Club.” DiNozzo, at the door: “What number rule is that?” Gibbs: “I never said it.” The dimmed lab, everyone silent, the lamp going hssssss; the man in the top hat pockets the drive, and Plato and the groundhog watch their shadows."
SP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pandeomonium", "state.json")
TOK = os.environ.get("WPCOM_TOKEN") or subprocess.run(["security", "find-generic-password", "-s", "wpcom_token", "-w"],
                                                      capture_output=True, text=True, check=True).stdout.strip()


def call(path, data=None, img=None):
    url = f"https://public-api.wordpress.com/rest/v1.1/sites/{SITE}{path}"
    h = {"Authorization": f"Bearer {TOK}"}
    if img:
        b = "----p90"; name, content, alt = img
        body = (f'--{b}\r\nContent-Disposition: form-data; name="media[]"; filename="{name}"\r\nContent-Type: image/png\r\n\r\n').encode() + content + b"\r\n"
        body += f'--{b}\r\nContent-Disposition: form-data; name="attrs[0][alt]"\r\n\r\n{alt}\r\n'.encode() + f"--{b}--\r\n".encode()
        h["Content-Type"] = f"multipart/form-data; boundary={b}"
        req = urllib.request.Request(url, data=body, headers=h, method="POST")
    elif data is not None:
        req = urllib.request.Request(url, data=urllib.parse.urlencode(data).encode(), headers=h, method="POST")
    else:
        req = urllib.request.Request(url, headers=h)
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r)


state = json.load(open(SP))
st = state["new"].setdefault("i90", {})
if "media" not in st or st.get("mtime") != os.path.getmtime(FILE):
    old = st.get("media")
    with open(FILE, "rb") as fh:
        m = call("/media/new", img=("s90.png", fh.read(), ALT))["media"][0]
    st.update(media={"id": m["ID"], "url": m["URL"]}, file=FILE, mtime=os.path.getmtime(FILE), old=old)
    json.dump(state, open(SP, "w"), indent=1)
m = st["media"]
content = (f'<!-- wp:image {{"id":{m["id"]},"sizeSlug":"full","linkDestination":"media","align":"wide"}} -->\n'
           f'<figure class="wp-block-image alignwide size-full"><a href="{m["url"]}"><img src="{m["url"]}" alt="{html.escape(ALT)}" class="wp-image-{m["id"]}" /></a></figure>\n'
           f'<!-- /wp:image -->\n\n<!-- wp:paragraph -->\n<p><em>Previously on</em> <a href="{HOME}/?p=426">Layer 2 or Layer 3?</a></p>\n<!-- /wp:paragraph -->\n\n<!-- wp:paragraph -->\n<p><a href="{HOME}/?p={PREV}">← How can the network intersect?</a></p>\n<!-- /wp:paragraph -->')
if not st.get("done"):
    r = call("/posts/new", {"title": TITLE, "status": "draft", "tags": "comics", "content": content, "featured_image": m["id"]})
    assert r["status"] == "draft", r["status"]
    st.update(id=r["ID"], done=True, url=r["URL"]); json.dump(state, open(SP, "w"), indent=1)
    print(st["id"], TITLE, f"{HOME}/?p={st['id']}&preview=true")

elif st.get("old"):
    # re-render: read the live draft, swap the image block in place, keep it a draft
    o, live = st["old"], call(f"/posts/{st['id']}?context=edit")
    assert live["status"] == "draft", live["status"]
    c = live["content"]
    i, j = c.index("<!-- wp:image"), c.index("<!-- /wp:image -->") + len("<!-- /wp:image -->")
    assert str(o["id"]) in c[i:j], "image block changed; splice by hand"
    blk = content[:content.index("<!-- /wp:image -->") + len("<!-- /wp:image -->")]
    r = call(f"/posts/{st['id']}", {"title": TITLE, "content": c[:i] + blk + c[j:], "featured_image": m["id"], "status": "draft"})
    assert r["status"] == "draft", r["status"]
    st.pop("old"); json.dump(state, open(SP, "w"), indent=1)
    print("updated draft", st["id"], f"{HOME}/?p={st['id']}&preview=true")
