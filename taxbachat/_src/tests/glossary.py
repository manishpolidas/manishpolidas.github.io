"""The tax glossary (tools/glossary.py) as built.   python3 taxbachat/_src/tests/glossary.py   (build first)

- every term (a <div class="gl-t" id=...> in a <dl>) has a definition and at least one link to a page of this site, or a
  quote from the Act with its section; every link on the page resolves to a built file, every #anchor to an id;
- anchors are unique on the page and look like search terms (lower-case words joined by hyphens);
- the A to Z bar links each letter that has terms and only those; terms sit under their own letter, in order;
- the DefinedTermSet JSON-LD lists every term once, with the page's anchor as its url and a description;
- each quote from the Act appears in the Gazette text, when a copy is given with --act path/to/act.txt."""
import html
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[3]
SITE = ROOT / "taxbachat"
sys.path.insert(0, str(SITE / "_src"))
import config as C  # noqa: E402

errs = []
page = SITE / "glossary" / "index.html"
if not page.exists():
    sys.exit("glossary/index.html is not built: run build.py first")
s = page.read_text(encoding="utf-8")
main = s[s.find("<main"):s.find("</main>")]
url = C.SITE + "/glossary/"

ids = re.findall(r'\sid="([^"]+)"', s)
dup = sorted({i for i in ids if ids.count(i) > 1})
if dup:
    errs.append(f"ids used twice: {dup}")
ids = set(ids)


def resolves(u):
    u = html.unescape(u)
    if u.startswith("#"):
        return u[1:] in ids
    if u.startswith(("http://", "https://")):
        return True
    path = unquote(urlsplit(u).path)
    if not path.startswith(C.BASE):
        return False
    f = SITE / path[len(C.BASE):]
    return (f / "index.html").exists() if path.endswith("/") else f.exists()


for m in re.finditer(r'\shref="([^"]+)"', s):
    if not resolves(m.group(1)):
        errs.append(f"link does not resolve: {m.group(1)}")

terms = re.findall(r'<div class="gl-t" id="([^"]+)"><dt>(.*?)</dt><dd>(.*?)</dd></div>', main, re.S)
if len(terms) < 40:
    errs.append(f"only {len(terms)} terms found")
names = []
for aid, dt, dd in terms:
    name = html.unescape(re.sub(r"<[^>]+>", "", dt.split('<a class="gl-perm"')[0])).strip()
    names.append((aid, name))
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", aid):
        errs.append(f"{name}: anchor {aid!r} is not lower-case words joined by hyphens")
    first = re.match(r"<p>(.*?)</p>", dd, re.S)
    words = len(re.sub(r"<[^>]+>", " ", first.group(1)).split()) if first else 0
    if words < 8:
        errs.append(f"{name}: no definition")
    sentences = len(re.findall(r"[.?!](?:\s|$)", re.sub(r"<[^>]+>", "", first.group(1)) if first else ""))
    if sentences > 3:
        errs.append(f"{name}: {sentences} sentences, more than 3")
    go = re.search(r'<p class="gl-go">(.*?)</p>', dd, re.S)
    internal = [h for h in re.findall(r'href="([^"]+)"', go.group(1) if go else "") if h.startswith(C.BASE)]
    act = re.search(r'<p class="gl-law"><b>The Act, section [0-9A-Za-z()]+:</b> <q>.+?</q>', dd)
    if not internal and not act:
        errs.append(f"{name}: no link to a page and no source")
    if f'href="#{aid}"' not in dt:
        errs.append(f"{name}: no permalink")
    pos = main.find(f'id="{aid}"')
    secs = re.findall(r'<section class="gl-sec" id="letter-([a-z])"', main[:pos])
    if not secs or secs[-1] != name[0].lower():
        errs.append(f"{name}: not under {name[0].upper()}")

order = [n.lower() for _, n in names]
if order != sorted(order):
    errs.append("terms are not in A to Z order")

letters = {n[0].upper() for _, n in names}
az = re.search(r'<ul class="gl-az">(.*?)</ul>', main, re.S)
linked = set(re.findall(r'href="#letter-([a-z])"', az.group(1) if az else ""))
if {c.lower() for c in letters} != linked:
    errs.append(f"A to Z bar links {sorted(linked)}, letters with terms are {sorted(c.lower() for c in letters)}")
if az and len(re.findall(r"<li>", az.group(1))) != 26:
    errs.append("A to Z bar does not show all 26 letters")

nodes = []
for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
    g = json.loads(b.replace("<\\/", "</"))
    nodes += g.get("@graph", [g])
sets = [n for n in nodes if n.get("@type") == "DefinedTermSet"]
if len(sets) != 1:
    errs.append(f"{len(sets)} DefinedTermSet nodes")
else:
    dts = sets[0].get("hasDefinedTerm", [])
    got = [d.get("url") for d in dts]
    want = [f"{url}#{aid}" for aid, _ in names]
    if got != want:
        errs.append(f"DefinedTermSet urls differ from the page's terms: {set(got) ^ set(want)}")
    for d in dts:
        if d.get("@type") != "DefinedTerm" or not d.get("name") or len(d.get("description", "")) < 30:
            errs.append(f"DefinedTerm {d.get('name')}: incomplete")
        if d.get("inDefinedTermSet") != sets[0].get("@id"):
            errs.append(f"DefinedTerm {d.get('name')}: inDefinedTermSet is not the set")

if "--act" in sys.argv:
    # The Gazette text has margin notes in the middle of lines: allow up to five stray words between the quote's words.
    text = Path(sys.argv[sys.argv.index("--act") + 1]).read_text(encoding="utf-8").replace("’", "'")
    for sec, q in re.findall(r"<b>The Act, section ([0-9A-Za-z()]+):</b> <q>(.*?)</q>", main):
        q = html.unescape(q).replace("’", "'")
        for part in (p.strip(" ;") for p in q.split("…")):
            pat = r"(?:\s+\S+){0,5}?\s+".join(re.escape(w) for w in part.split())
            if part and not re.search(pat, text):
                errs.append(f"section {sec}: quote not found in the Act: {part!r}")

for e in errs:
    print("FAIL", e)
print(f"glossary: {len(terms)} terms, {len(letters)} letters, {len(errs)} problems")
sys.exit(1 if errs else 0)
