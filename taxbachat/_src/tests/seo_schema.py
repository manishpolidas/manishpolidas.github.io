"""Structured data and head meta on the built site.   python3 taxbachat/_src/tests/seo_schema.py   (build first)

Every built page:
- inLanguage of every JSON-LD node equals <html lang>, or the language of the page's <article lang> (the language
  guides of tools/languages.py keep en-IN on <html>); a FAQPage says its inLanguage too.
- one Organization node, @id SITE/#org, with name, url, logo (assets/icon-512.png, built), description,
  publishingPrinciples (the about page) and correctionsPolicy (its #corrections section) and sameAs only the site's GitHub repository; every
  author, publisher (and the WebSite's publisher) is a reference to that @id.
- a node with dateModified (Article, WebApplication, or a WebPage / CollectionPage on pages with neither); every
  datePublished is data/published.json's date for the page and not after dateModified.
- the visible "checked on" date equals dateModified where both exist (several dates shown: dateModified is one of them).
- FAQPage markup leaves out seo.GENERIC_ANSWERS.
- og:image (absolute, built, 1200 x 630 PNG under 300 KB) with width, height and alt; twitter:card summary_large_image;
  every Article has that image.
- two theme-color metas (light and dark media) and a 180 x 180 apple-touch-icon that is built.
"""
import html
import json
import re
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SITE = ROOT / "taxbachat"
SRC = SITE / "_src"
sys.path.insert(0, str(SRC))
import config as C  # noqa: E402
import seo  # noqa: E402

PUBLISHED = json.loads((SRC / "data" / "published.json").read_text(encoding="utf-8"))
DATED = ("Article", "WebApplication", "WebPage", "CollectionPage")


def walk(n):
    if isinstance(n, dict):
        yield n
        for v in n.values():
            yield from walk(v)
    elif isinstance(n, list):
        for v in n:
            yield from walk(v)


def png_size(p):
    b = p.read_bytes()
    assert b[:8] == b"\x89PNG\r\n\x1a\n", p
    return struct.unpack(">II", b[16:24])


def built(url):
    return SITE / url[len(C.SITE) + 1:].split("?")[0] if url.startswith(C.SITE + "/") else None


def check():
    errs = []
    img = built(seo.OG_IMAGE)
    if not img or not img.exists():
        errs.append(f"{seo.OG_IMAGE} is not built")
    else:
        if png_size(img) != (seo.OG_W, seo.OG_H):
            errs.append(f"{img.name} is {png_size(img)}, not {seo.OG_W} x {seo.OG_H}")
        if img.stat().st_size > 300 * 1024:
            errs.append(f"{img.name} is {img.stat().st_size} bytes, over 300 KB")
    touch = SITE / "assets" / "apple-touch-icon.png"
    if not touch.exists() or png_size(touch) != (180, 180):
        errs.append("assets/apple-touch-icon.png is not a built 180 x 180 PNG")
    if not built(seo.LOGO_URL).exists():
        errs.append(f"logo {seo.LOGO_URL} is not built")
    pages = [f for f in sorted(SITE.rglob("index.html")) if "_src" not in f.parts]
    for f in pages:
        rel = f.relative_to(SITE).parent.as_posix()
        rel = "" if rel == "." else rel + "/"
        w = rel or "home"
        s = f.read_text(encoding="utf-8")
        head = s.split("</head>", 1)[0]
        hl = re.search(r'<html lang="([^"]+)"', s).group(1)
        art = re.search(r'<article[^>]*\blang="([^"]+)"', s)
        langs = {hl} | ({art.group(1)} if art else set())

        def meta(attr, name):
            return [html.unescape(m) for m in re.findall(rf'<meta {attr}="{re.escape(name)}" content="(.*?)"', head)]
        if meta("property", "og:image") != [seo.OG_IMAGE]:
            errs.append(f"{w}: og:image {meta('property', 'og:image')}")
        if meta("property", "og:image:width") != [str(seo.OG_W)] or meta("property", "og:image:height") != [str(seo.OG_H)]:
            errs.append(f"{w}: og:image width/height")
        if len(meta("property", "og:image:alt")) != 1 or not meta("property", "og:image:alt")[0]:
            errs.append(f"{w}: og:image:alt")
        if meta("name", "twitter:card") != ["summary_large_image"]:
            errs.append(f"{w}: twitter:card {meta('name', 'twitter:card')}")
        tc = re.findall(r'<meta name="theme-color" content="#[0-9A-Fa-f]{6}" media="\(prefers-color-scheme: (light|dark)\)">', head)
        if sorted(tc) != ["dark", "light"]:
            errs.append(f"{w}: theme-color metas for light and dark ({tc})")
        if f'<link rel="apple-touch-icon" sizes="180x180" href="{C.BASE}assets/apple-touch-icon.png">' not in head:
            errs.append(f"{w}: apple-touch-icon 180x180")

        nodes = []
        for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
            nodes += list(walk(json.loads(b.replace("<\\/", "</"))))
        typed = [n for n in nodes if "@type" in n]
        for n in nodes:
            if "inLanguage" in n and n["inLanguage"] not in langs:
                errs.append(f"{w}: {n.get('@type')} inLanguage {n['inLanguage']}, page is {sorted(langs)}")
        orgs = [n for n in typed if n["@type"] == "Organization"]
        if len(orgs) != 1:
            errs.append(f"{w}: {len(orgs)} Organization nodes")
        else:
            o = orgs[0]
            for k in ("@id", "name", "url", "logo", "description", "publishingPrinciples", "correctionsPolicy", "sameAs"):
                if not o.get(k):
                    errs.append(f"{w}: Organization without {k}")
            if o.get("@id") != seo.ORG_ID or o.get("sameAs") != [seo.REPO_URL] or o.get("logo") != seo.LOGO_URL:
                errs.append(f"{w}: Organization @id, logo or sameAs")
            if o.get("publishingPrinciples") != seo.ABOUT_URL or o.get("correctionsPolicy") != seo.CORRECTIONS_URL:
                errs.append(f"{w}: Organization policies are not the about page and its #corrections section")
        for n in typed:
            for k in ("author", "publisher"):
                if k in n and n[k] != {"@id": seo.ORG_ID}:
                    errs.append(f"{w}: {n['@type']} {k} is not a reference to {seo.ORG_ID}")
            if n["@type"] == "WebSite" and n.get("publisher") != {"@id": seo.ORG_ID}:
                errs.append(f"{w}: WebSite without publisher reference")
            if n["@type"] == "Article" and n.get("image") != seo.OG_IMAGE:
                errs.append(f"{w}: Article without image")
            if n["@type"] == "FAQPage":
                if n.get("inLanguage") not in langs:
                    errs.append(f"{w}: FAQPage inLanguage {n.get('inLanguage')}")
                for q in n["mainEntity"]:
                    if q["acceptedAnswer"]["text"] in seo.GENERIC_ANSWERS:
                        errs.append(f"{w}: FAQPage carries the template answer {q['acceptedAnswer']['text']!r}")
        dated = [n for n in typed if n["@type"] in DATED and n.get("dateModified")]
        if not dated:
            errs.append(f"{w}: no node with dateModified")
        for n in dated:
            dm, dp = n["dateModified"], n.get("datePublished")
            if dp != PUBLISHED.get(rel) and not (dp == dm and PUBLISHED.get(rel, dm) > dm):
                errs.append(f"{w}: datePublished {dp} is not data/published.json's {PUBLISHED.get(rel)}")
            if not dp or dp > dm:
                errs.append(f"{w}: datePublished {dp} after dateModified {dm}")
        seen = seo.checked_dates(s)
        mods = {n["dateModified"] for n in dated}
        if seen and mods:
            if len(seen) == 1 and mods != set(seen):
                errs.append(f"{w}: shows checked on {seen[0]}, dateModified {sorted(mods)}")
            elif len(seen) > 1 and not mods <= set(seen):
                errs.append(f"{w}: shows checked on {seen}, dateModified {sorted(mods)}")
    return errs, len(pages)


if __name__ == "__main__":
    errs, n = check()
    for e in errs[:60]:
        print("ERR", e)
    if len(errs) > 60:
        print(f"... and {len(errs) - 60} more")
    print(f"{n} pages checked (JSON-LD language, Organization, dates, share image, theme colour), {len(errs)} problems")
    sys.exit(1 if errs else 0)
