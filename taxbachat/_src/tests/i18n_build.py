"""The build integration of tools/i18n (tools/i18n/site.py and build.py) on two made-up languages, without enabling a
real one.   python3 taxbachat/_src/tests/i18n_build.py   (builds the site into a temporary folder, about 15 s)

TB_I18N_TEST=1 adds the test languages of tests/i18n_fake/ to LANGS; a normal build never has them:
- xx (tag qaa, left to right): Hindi's table plus a catch-all that writes any other English as Greek letters, so all
  its pages pass: calculators old-vs-new and hra-calculator, a home page (home.py, at xx/) and one break page
  (breaks/leave_encashment.py).
- xr (tag qab-Arab, right to left): Hindi's shared words and the HRA calculator's only. hra-calculator is published
  with a few strings left in English; gratuity-calculator (its words left out, its PAGE in English) and the
  calculators hub (hubs.py) are below 0.97 and must not be published.
The words are not a language. Checked on the built copy: paths, <html lang> and dir, hreflang clusters (reciprocal,
x-default English, codes from LANGS), data-langs (the picker's list), the sitemap index and one sitemap per language,
the coverage gate and its build-log lines, the English fallback spans, links to unpublished pages pointed back to
English, and llms.txt's Languages section. Also engine.audit on small HTML, and that without TB_I18N_TEST the
languages are not there."""
import importlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SRC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SRC))
os.environ.pop("TB_I18N_TEST", None)
import config as C  # noqa: E402
from tools import i18n  # noqa: E402
from tools.i18n import engine  # noqa: E402

errs = []


def check(ok, msg):
    if not ok:
        errs.append(msg)


# ---- without the variable the test languages do not exist
check(len(i18n.LANGS) == 23 and "xx" not in i18n.BY and "xr" not in i18n.BY, "test languages present without TB_I18N_TEST")
os.environ["TB_I18N_TEST"] = "1"
importlib.reload(i18n)  # now with xx and xr, as the build below sees LANGS
check([x["code"] for x in i18n.LANGS[-2:]] == ["xx", "xr"], "TB_I18N_TEST=1 does not add xx and xr")

# ---- engine.audit on small HTML
h = ('<p>नमस्ते <b>Hello there</b></p><p lang="en-IN">Kept in English</p><select><option>Pick one</option></select>'
     '<script>var a = "Some words";</script><p>HRA ITR-2 llms.txt</p><p> Leading and trailing </p>')
out, ok, n, miss = engine.audit(h)
check((ok, n) == (1, 4), f"audit counts {ok} of {n}, want 1 of 4")
check(miss == ["Hello there", "Pick one", "Leading and trailing"], f"audit misses {miss}")
check('<b><span lang="en-IN" data-i18n-miss>Hello there</span></b>' in out, "audit: miss not wrapped")
check("<option>Pick one</option>" in out, "audit: a span went inside <option>")
check('var a = "Some words";' in out and "<p lang=\"en-IN\">Kept in English</p>" in out, "audit changed a script or English text")
check('<p> <span lang="en-IN" data-i18n-miss>Leading and trailing</span> </p>' in out, "audit: spaces not kept outside the span")
check(re.sub(r'<span lang="en-IN" data-i18n-miss>(.*?)</span>', r"\1", out) == h, "audit changed something besides the spans")
check(engine.coverage("<p>ΞΞ</p><p>Word</p>") == 0.5 and engine.coverage("<p>₹1,000</p>") == 1.0, "engine.coverage")

# ---- the build
tmp = Path(tempfile.mkdtemp(prefix="tb-i18n-"))
OUT = tmp / "taxbachat"
OUT.mkdir()
env = dict(os.environ, TB_I18N_TEST="1", TB_OUT=str(OUT))
p = subprocess.run([sys.executable, "build.py"], cwd=SRC, env=env, capture_output=True, text=True)
log = p.stdout + p.stderr
if p.returncode:
    print(log[-3000:])
    print("FAIL build.py with TB_I18N_TEST=1")
    shutil.rmtree(tmp, ignore_errors=True)
    sys.exit(1)

try:
    B, S = C.BASE, C.SITE
    REAL = [x["code"] for x in i18n.LANGS if x.get("enabled") and x["code"] not in ("en", "xx", "xr")]   # real languages switched on
    TAGS = {"en": "en-IN", "xx": "qaa", "xr": "qab-Arab", **{c: i18n.BY[c]["tag"] for c in REAL}}
    RT = {c: i18n.BY[c]["tag"] for c in REAL}

    def read(rel):
        f = OUT / rel / "index.html"
        return f.read_text(encoding="utf-8") if f.exists() else None

    # paths, and the coverage gate
    published = {"xx": ["old-vs-new/", "hra-calculator/", "", "leave-encashment/"], "xr": ["hra-calculator/"]}
    held = {"xr": ["gratuity-calculator/", "calculators/"]}
    for c, rels in published.items():
        for r in rels:
            check(read(f"{c}/{r}") is not None, f"{c}/{r} not built")
    for c, rels in held.items():
        for r in rels:
            check(read(f"{c}/{r}") is None, f"{c}/{r} is below 0.97 but was built")
    check(re.search(r"^i18n xx \(.*\): 4 of 4 pages published", log, re.M), "build log: no xx line with 4 of 4")
    check(re.search(r"^i18n xr \(.*\): 1 of 3 pages published", log, re.M), "build log: no xr line with 1 of 3")
    for r in held["xr"]:
        check(re.search(rf"^  not published: xr/{re.escape(r)} coverage 0\.\d+", log, re.M), f"build log: xr/{r} not reported")
    nh = len(importlib.import_module("tools.i18n.hi").SLUGS)   # every Hindi calculator page is published
    m = re.search(r"^i18n hi \(Hindi\): (\d+) of (\d+) pages published", log, re.M)   # calculators plus any break/hub pages
    check(m and m.group(1) == m.group(2) and int(m.group(1)) >= nh, f"build log: Hindi not all published, or fewer than {nh} calculators")

    # --- i18n A4 (add-only): browser tables split into a common table and page chunks; offline page per language ---
    for c in ("xx", "xr", "hi"):
        check((OUT / "assets" / "i18n" / f"{c}.js").is_file(), f"assets/i18n/{c}.js not built")
        check(read(f"offline/{c}/") is not None and f'<html lang="{TAGS[c]}"' in (read(f"offline/{c}/") or ""), f"offline/{c}/ not built in its language")
    sw = (OUT / "sw.js").read_text(encoding="utf-8")
    check('"xx"' in sw and f"{B}offline/xr/" in sw, "sw.js: built languages or their offline pages missing")
    check(not re.search(r"assets/i18n/\w+/", sw), "sw.js precaches a page chunk (only common tables belong in the shell)")
    hs = read("hi/swp-tax-calculator/") or ""
    check(re.search(r'assets/i18n/hi\.js\?v=\w+" defer></script><script src="[^"]*assets/i18n/hi/swp-tax-calculator\.js\?v=\w+" defer>'
                    r'</script><script src="[^"]*assets/i18n\.js', hs), "hi/swp-tax-calculator/: common table, chunk, runtime not loaded in order")
    from tools.i18n import site as SITE_  # noqa: E402
    for c in ("hi",):
        common, chunks = SITE_.runtime_tables(c)
        full = SITE_.table(c)
        check(set(common["e"]) | set().union(*[set(x["e"]) for x in chunks.values()]) == set(full.E), f"{c}: split tables lose E entries")
        check({(x[0], x[1]) for x in common["p"]} | {(x[0], x[1]) for v in chunks.values() for x in v["p"]} == {(x[0], x[1]) for x in full.P},
              f"{c}: split tables lose P entries")
        for k in SITE_.RUNTIME_KEYS:
            check(full.tr(k) != k, f"{c}: no entry for runtime key {k!r}")
    tbl = engine.Table(e_parts=[{"Copy the prompt": "ΚΟΠΙ", "Rule": "ΡΟΥΛ"}])
    check(tbl.tr_html('<button data-wa="Rule: see https://x.y/z">x</button><textarea id="t" hidden>Copy the prompt\nRule: Rule</textarea>') ==
          '<button data-wa="ΡΟΥΛ: see https://x.y/z">x</button><textarea id="t" hidden>ΚΟΠΙ\nΡΟΥΛ: ΡΟΥΛ</textarea>', "tr_html: data-wa or textarea not translated as blocks")

    # <html lang> and dir
    for c, rels in published.items():
        for r in rels:
            s = read(f"{c}/{r}") or ""
            want = f'<html lang="{TAGS[c]}"' + (' dir="rtl"' if c == "xr" else "") + " "
            check(s.startswith("<!DOCTYPE html>" + want), f"{c}/{r}: root tag is not {want.strip()}")
    check(read("hi/hra-calculator/").startswith('<!DOCTYPE html><html lang="hi" data-base'), "hi page root tag changed")
    check(read("hra-calculator/").startswith('<!DOCTYPE html><html lang="en-IN" data-base'), "English page root tag")

    # hreflang clusters and data-langs, on every built page that has either
    pages = {}
    for f in OUT.rglob("index.html"):
        rel = f.relative_to(OUT).parent.as_posix()
        pages["" if rel == "." else rel + "/"] = f.read_text(encoding="utf-8")
    alts = {}
    for rel, s in pages.items():
        head = s.split("</head>", 1)[0]
        a = re.findall(r'<link rel="alternate" hreflang="(.*?)" href="(.*?)">', head)
        m = re.search(r'<script type="application/json" id="tb-langs">(.*?)</script>', head)   # seo-multilingual L8: was data-langs on <html>
        if rel.startswith(tuple(c + "/" for c in REAL) + ("xx/", "xr/", "languages/")) and not a and rel.count("/") == 1:
            continue  # the language guides and their index have their own cluster (tools/languages.py)
        if not a:
            check(m is None, f"{rel}: data-langs without hreflang links")
            continue
        alts[rel] = a
        if m is None:
            if "lang-g" not in s:  # language guides: hreflang only
                errs.append(f"{rel}: hreflang links but no data-langs")
            continue
        langs = json.loads(m.group(1))
        codes = [x["code"] for x in langs]
        check(codes == [x["code"] for x in i18n.LANGS if x["code"] in codes] and codes[0] == "en", f"{rel}: data-langs order {codes}")
        for x in langs:
            row = i18n.BY.get(x["code"])
            check(row and x["tag"] == row["tag"] and x["native"] == row["native"] and x["dir"] == row["dir"],
                  f"{rel}: data-langs row {x}")
            check(x["url"].startswith(B) and x["url"][len(B):] in pages, f"{rel}: data-langs url {x['url']} not built")
        want = [(x["tag"], S + "/" + x["url"][len(B):]) for x in langs] + [("x-default", S + "/" + langs[0]["url"][len(B):])]
        check(a == want, f"{rel}: hreflang {a} differs from data-langs")
        check(S + "/" + rel in [u for _, u in a], f"{rel}: hreflang does not list the page itself")
    for rel, a in alts.items():
        d = dict(a)
        check(set(d) - {"x-default"} <= set(i18n.BY_TAG), f"{rel}: hreflang code not in LANGS: {set(d)}")
        for code, u in a:
            other = u[len(S) + 1:]
            check(other in pages, f"{rel}: hreflang {code} -> {other}, not built")
            if other in alts:
                check(dict(alts[other]) == d, f"{rel} and {other}: different hreflang clusters")
    cl = dict(alts.get("hra-calculator/", []))
    check(set(cl) == {"en-IN", "qaa", "qab-Arab", "x-default", *RT.values()} and cl["x-default"] == S + "/hra-calculator/",
          f"hra-calculator cluster {sorted(cl)}")
    check(set(dict(alts.get("gratuity-calculator/", []))) == {"en-IN", "x-default", *(RT[c] for c in REAL if read(f"{c}/gratuity-calculator/"))}, "gratuity cluster lists an unpublished version")
    check(set(dict(alts.get("leave-encashment/", []))) == {"en-IN", "qaa", "x-default"}, "break page cluster")
    check(set(dict(alts.get("", []))) == {"en-IN", "qaa", "x-default"}, "home page cluster")
    check("calculators/" not in alts, "calculators/ has a cluster though xr's version was not published")

    # the English fallback, and links to unpublished pages
    s = read("xr/hra-calculator/")
    spans = re.findall(r'<span lang="en-IN" data-i18n-miss>([^<]*)</span>', s)
    check(spans and all(re.search(r"[A-Za-z]{2}", x) for x in spans), f"xr fallback spans {spans[:5]}")
    check(f'href="{B}xr/gratuity-calculator/' not in s and f'href="{B}gratuity-calculator/' in s,
          "xr/hra-calculator links to the unpublished xr/gratuity-calculator/")
    check(not re.search(r"data-i18n-miss", pages["hra-calculator/"]), "English page has fallback spans")
    for rel in ("hi/hra-calculator/", "offline/hi/"):
        check(re.findall(r'<span lang="en-IN" data-i18n-miss>([^<]*)</span>', pages[rel]) ==
              [], f"{rel}: Hindi page has English fallback spans")

    # sitemaps: an index, then one per language, each page in its own language's
    idx = (OUT / "sitemap.xml").read_text(encoding="utf-8")
    names = re.findall(r"<sitemap><loc>" + re.escape(S) + r"/(sitemap-[a-z]+\.xml)</loc>", idx)
    check(idx.count("<sitemapindex") == 1 and names == ["sitemap-en.xml"] + [f"sitemap-{c}.xml" for c in REAL] + ["sitemap-xx.xml", "sitemap-xr.xml"],
          f"sitemap index lists {names}")
    seen = {}
    for nm in names:
        code = nm[8:-4]
        t = (OUT / nm).read_text(encoding="utf-8") if (OUT / nm).exists() else ""
        check("<urlset" in t, f"{nm} missing or not a urlset")
        for u in re.findall(r"<loc>(.*?)</loc>", t):
            rel = u[len(S) + 1:]
            check(u not in seen, f"{u} in {nm} and {seen.get(u)}")
            seen[u] = nm
            first = rel.split("/")[0]
            want = first if first in (*REAL, "xx", "xr") else "en"
            check(code == want, f"{rel} is in {nm}")
            check(rel in pages, f"{nm}: {rel} not built")
    for c, rels in published.items():
        for r in rels:
            check(seen.get(f"{S}/{c}/{r}") == f"sitemap-{c}.xml", f"{c}/{r} not in sitemap-{c}.xml")
    for r in held["xr"]:
        check(f"{S}/xr/{r}" not in seen, f"unpublished xr/{r} in a sitemap")

    # llms.txt: a Languages section with each language and its pages
    llms = (OUT / "llms-full.txt").read_text(encoding="utf-8")  # the full map (seo-links T3)
    sec = llms.split("\n## Languages\n", 1)[1].split("\n## ", 1)[0] if "\n## Languages\n" in llms else ""
    check("### हिन्दी (Hindi, hi)" in sec and "### Ξέστ (Test (left to right), qaa)" in sec
          and "### تست (Test (right to left), qab-Arab, right to left)" in sec, "llms.txt: Languages headings")
    for c, rels in published.items():
        for r in rels:
            check(f"]({S}/{c}/{r})" in sec, f"llms.txt: {c}/{r} not in Languages")
    check(f"]({S}/hi/)" in sec, "llms.txt: Hindi hub hi/ not in Languages")
    for r in held["xr"]:
        check(f"/xr/{r})" not in llms, f"llms.txt links the unpublished xr/{r}")
finally:
    shutil.rmtree(tmp, ignore_errors=True)

for e in errs:
    print("ERR", e)
print(f"i18n build: {len(errs)} problems")
sys.exit(1 if errs else 0)
