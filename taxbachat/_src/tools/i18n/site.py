"""Builds the pages of every built language (i18n.built()) at /<code>/<English rel>/, for build.py.

A language's pages come from its package (tools/i18n/<code>/):
  calc/<slug>.py    a calculator page, from PAGE (name, title, desc, blurb, h1, lede, small, secs) and the English
                    page's form and scripts (the slugs in SLUGS; "old-vs-new" is build.py's calculator page);
  home.py           the home page, at /<code>/ (the language guide of tools/languages.py then moves to /<code>/guide/);
  hubs.py, guide.py RELS, a list of English rels (hubs such as "calculators/", guides such as "guides/<slug>/");
  breaks/<slug>.py  a break page (REL, if given, else "<slug>/" with "_" as "-").
Each of these may add its own E, W and P; they go into the language's table (table()). The page is the English page
with the table applied to it (tr_html), and its links to pages this language also has pointed at those.

build.py calls versions() from page() for each English page, so a page and all its language versions are built
together and each one's hreflang cluster lists exactly the versions that were published. A version is published only
when its coverage (engine.audit over the whole page, header and footer included, plus the title and description) is
at least min_coverage(code); the rest of its untranslated text is wrapped in <span lang="en-IN" data-i18n-miss>."""
import functools
import html
import importlib
import json
import pkgutil
import re
from pathlib import Path

import config as C
from tools import i18n
from tools.i18n import engine

MIN_COVERAGE = 0.97  # a package may set MIN_COVERAGE (or MIN_COVERAGE_BY_STATUS by its STATUS) to change it
MIN_COVERAGE_BY_STATUS = {"draft": MIN_COVERAGE, "reviewed": MIN_COVERAGE}
STATIC = Path(__file__).resolve().parents[2] / "static"
REPORT = {}  # code -> [(English rel, rel, coverage, published)], in build order
_tables = {}


def codes():
    return [x["code"] for x in i18n.built()]


def pkg(code):
    return i18n.package(code)


def _optional(code, name):
    full = f'{i18n.BY[code].get("module", f"tools.i18n.{code}")}.{name}'
    try:
        return importlib.import_module(full)
    except ModuleNotFoundError as e:
        if not (e.name == full or full.startswith(f"{e.name}.")):  # the module, or a package it would be in, is missing
            raise
        return None


@functools.lru_cache(maxsize=None)
def mirrors(code):
    """[(module, [English rels])] for the language's home.py, hubs.py, guide.py and breaks/<slug>.py, those it has."""
    out = []
    for name in ("home", "hubs", "guide"):
        m = _optional(code, name)
        if m:
            out.append((m, [""] if name == "home" else list(getattr(m, "RELS", []))))
    b = _optional(code, "breaks")
    if b:
        for info in sorted(pkgutil.iter_modules(b.__path__), key=lambda x: x.name):
            m = importlib.import_module(f"{b.__name__}.{info.name}")
            out.append((m, [getattr(m, "REL", info.name.replace("_", "-") + "/")]))
    return tuple(out)


def table(code):
    """The language's table: its package's TABLE, with the E, W and P of its mirror modules when it has any."""
    if code not in _tables:
        p, ms = pkg(code), [m for m, _ in mirrors(code)]
        _tables[code] = p.TABLE if not ms else engine.Table(
            e_parts=[p.TABLE.E] + [getattr(m, "E", {}) for m in ms],
            w_parts=[p.TABLE.W] + [getattr(m, "W", {}) for m in ms],
            p_parts=[getattr(m, "P", []) for m in ms] + [p.TABLE.P])
    return _tables[code]


def add_season(en, nobiz, biz):
    """The filing-season strip (build.py season_strip()) in each language whose package has add_season()."""
    for c in codes():
        if hasattr(pkg(c), "add_season"):
            pkg(c).add_season(en, nobiz, biz)
        _tables.pop(c, None)
    runtime_tables.cache_clear()


def min_coverage(code):
    p = pkg(code)
    return getattr(p, "MIN_COVERAGE", MIN_COVERAGE_BY_STATUS.get(getattr(p, "STATUS", "draft"), MIN_COVERAGE))


def keep(code):
    return frozenset(getattr(pkg(code), "KEEP", ()))


def calc_rels(code):
    return [f"{s}/" for s in pkg(code).SLUGS]


def scope(code):
    """Every English rel the language has a page for, in order: calculators, then home, hubs, guides, breaks."""
    out = calc_rels(code)
    for _, rels in mirrors(code):
        out += [r for r in rels if r not in out]
    return out


def guide_rel(code):
    """Where tools/languages.py puts the language guide: /<code>/, or /<code>/guide/ once home.py takes /<code>/."""
    return f"{code}/guide/" if code in codes() and any("" in rels for _, rels in mirrors(code)) else f"{code}/"


def script(code, key=None):
    """The language's browser scripts, in load order: its common runtime table (assets/i18n/<code>.js), the page's own
    chunk when it has one (assets/i18n/<code>/<key>.js; key from chunk_key()), then the runtime that applies them,
    static/i18n.js. All are written by build.py copy_assets() from runtime_tables(code). (static/hi.js, the Hindi-only
    runtime with the whole table, is still built as assets/hi.js for tests/i18n_runtime.js; no page loads it.)"""
    k = key if key in runtime_tables(code)[1] else None
    return (f"i18n/{code}.js",) + ((f"i18n/{code}/{k}.js",) if k else ()) + ("i18n.js",)


# ---- the browser's tables: a small common table plus one chunk per page module
# The whole table is applied to every page's HTML at build time, so the browser needs only what scripts write once the
# page is open. assets/i18n/<code>.js holds the entries that are not any one page's (the package's ui.E, words.W,
# runtime.P and the like); each page module (calc/<slug>.py, home.py, hubs.py, guide.py, breaks/<slug>.py) gets its
# own chunk, assets/i18n/<code>/<key>.js, loaded only on its pages. So the common table does not grow as pages are
# translated. Values are the merged table's (a page module that overrides a shared entry keeps the override), and a
# page's patterns stay in the merged table's order, before the common ones, so a page sees exactly the merged table
# restricted to its own module and the common part (each pattern carries its place in the merged list). A text one calculator writes and only another page's module
# translates stays English there at runtime: put it in that page's module too, or in ui.py when many pages write it
# (tests/i18n_parity.js and tests/hindi.js show it as English left in the result).

def page_modules(code):
    """[(key, module, [English rels])] for every page module of the language that has E, W or P: calc/<slug>.py
    (key: the slug) and home.py, hubs.py, guide.py, breaks/<slug>.py (key: "home", "hubs", "guide", "b-<slug>")."""
    out = []
    for s in pkg(code).SLUGS:
        m = _optional(code, "calc." + s.replace("-", "_"))
        if m is not None:
            out.append((s, m, [f"{s}/"]))
    for m, rels in mirrors(code):
        name = m.__name__.rsplit(".", 1)[-1]
        out.append(("b-" + name.replace("_", "-") if ".breaks." in m.__name__ else name, m, rels))
    return out


def chunk_key(code, en_rel):
    """The key of the chunk a page in this language loads (for the page at the English rel en_rel), or None."""
    for key, _, rels in page_modules(code):
        if en_rel in rels:
            return key
    return None


def _p(x):
    return (x[0], x[1])


# The texts the shared scripts write on every page in every language (site.js, tools.js, rbar.js: TB.t / TB.tf, or
# English that assets/i18n.js translates on its first walk). Every language's table needs them (ui.py; {day} and
# {year} are slots the script fills after translating); tests/i18n_coverage.py checks it.
RUNTIME_KEYS = ("Language", "Yes", "No", "(file now)", "Skip to calculator", "Result", "See result", "Your inputs",
                "Printed on {day}", "Information, not advice. Not an official computation or form.",
                "Made with TaxBachat on {day}.", "Made with TaxBachat on {day}; figures for tax year {year}.")


UI = None  # build.py's UI (its TOOLS give each calculator's scripts), set by build.py before copy_assets()
SHARED_SCRIPTS = ("site.js", "tools.js", "tax.js", "rbar.js", "calc.js")  # scripts on every (or many) calculator pages
_MIN_FRAG = 16


@functools.lru_cache(maxsize=None)
def _src(names):
    """(source text, its string literals' plain-text pieces of at least _MIN_FRAG characters) of these static scripts."""
    src = "\n".join((STATIC / n).read_text("utf-8") for n in names if (STATIC / n).is_file())
    lits, exact = set(), set()
    for m in re.finditer(r'"((?:[^"\\\n]|\\.)*)"|\'((?:[^\'\\\n]|\\.)*)\'', src):
        for f in re.split(r"<[^>]*>|\\.", m.group(1) if m.group(1) is not None else m.group(2)):
            f = f.strip()
            if re.search(r"[A-Za-z]{2}", f):
                exact.add(f)
                if len(f) >= _MIN_FRAG:
                    lits.add(f)
    return src, tuple(lits), frozenset(exact)


def _page_scripts(key):
    """The calculator's own scripts (its tools.json entry's script and scripts), for the slug key; () otherwise."""
    t = next((x for x in getattr(UI, "TOOLS", None) or () if x["slug"] == key), None)
    return tuple(t.get("scripts", ())) + (t["script"],) if t else ()


def _written_by(src, k):
    """True when scripts (a _src() triple) write the table key k: k itself as a string literal or a piece of one
    between tags, or one of their long literal pieces inside k (the script builds the text around it)."""
    text, lits, exact = src
    if not text:
        return False
    if k in exact or f'"{k}"' in text or f"'{k}'" in text:
        return True
    return any(f in k for f in lits)


def _p_written_by(src, rx):
    pre = engine.literal_prefix(rx)
    return len(pre) >= 6 and re.search(r"[A-Za-z]{3}", pre) is not None and pre in src[0]


@functools.lru_cache(maxsize=None)
def runtime_tables(code):
    """(common, chunks) for the browser: common is {"e", "w", "p"}; chunks maps a page module's key (page_modules())
    to its {"e", "w", "p"}, for the keys that have any entry. Together they hold the whole of table(code).
    Fragments (W) and patterns with no literal words at their start are common. An entry of a page module goes into
    the common table instead when a shared script (SHARED_SCRIPTS) writes it, and
    also into another calculator's chunk when that calculator's own scripts write it (_written_by: the key as a string
    literal, or a long stretch of its text), so a text one page's module translates is there wherever it is written."""
    T, p = table(code), pkg(code)
    mods = page_modules(code)
    shared = _src(SHARED_SCRIPTS)
    base_e = set(getattr(getattr(p, "ui", None), "E", {}))
    base_w = set(getattr(getattr(p, "words", None), "W", {}))
    own_e = {key: set(getattr(m, "E", {})) - base_e for key, m, _ in mods}
    own_w = {key: set(getattr(m, "W", {})) - base_w for key, m, _ in mods}
    own_p = {key: [_p(x) for x in getattr(m, "P", [])] for key, m, _ in mods}
    page_e = set().union(*own_e.values()) if own_e else set()
    page_w = set().union(*own_w.values()) if own_w else set()
    page_p = set().union(*[set(v) for v in own_p.values()]) if own_p else set()
    page_e = {k for k in page_e if not _written_by(shared, k)}
    # Patterns that do not start with a word ("^(\d+) months?$", "^1 month$", a date) are fragments any page may write:
    # common, like the W fragments (all of W is common: it is small).
    page_p = {x for x in page_p if not _p_written_by(shared, x[0]) and re.match(r"(?:<\w+>)?[A-Za-z]{3}", engine.literal_prefix(x[0]))}
    page_w = set()
    allp = [_p(x) for x in T.P]
    chunks = {}
    for key, m, _ in mods:
        src = _src(_page_scripts(key))
        e = (own_e[key] & page_e) | {k for k in page_e - own_e[key] if _written_by(src, k)}
        w = own_w[key] & page_w
        mine = set(own_p[key]) & page_p
        mine |= {x for x in page_p - mine if _p_written_by(src, x[0])}
        seen, pp = set(), []
        for i, x in enumerate(allp):  # with its place in the merged table, so the runtime can merge in that order
            if x in mine and x not in seen:
                seen.add(x)
                pp.append(x + (i,))
        c = dict(e={k: T.E[k] for k in T.E if k in e}, w={k: T.W[k] for k in T.W if k in w}, p=pp)
        if c["e"] or c["w"] or c["p"]:
            chunks[key] = c
    common_p, gone = [], set()
    for i, x in enumerate(allp):
        if x in page_p and x not in gone:
            gone.add(x)   # its first copy (pages come first in the merged list) goes to the chunks
            continue
        common_p.append(x + (i,))
    common = dict(e={k: v for k, v in T.E.items() if k not in page_e}, w={k: v for k, v in T.W.items() if k not in page_w},
                  p=common_p)
    return common, chunks


def runtime_json(d):
    """A table part as the JSON static/i18n.js reads ({"e", "w", "p"}); each pattern is [regex, template, place], the
    place being its index in the merged table: a chunk's patterns are merged into the common ones by it."""
    return json.dumps({"e": d["e"], "w": d["w"], "p": [list(x) for x in d["p"]]}, ensure_ascii=False, separators=(",", ":"))


@functools.lru_cache(maxsize=None)
def _link_rx(code):
    rels = sorted(scope(code), key=len, reverse=True)
    return re.compile(r'href="' + re.escape(C.BASE) + "(" + "|".join(re.escape(r) for r in rels) + r')(?=["#?])')


def links(code, h):
    """Links to the pages this language also has go to its pages (build.py points them back if one is not published)."""
    return _link_rx(code).sub(lambda m: f'href="{C.BASE}{code}/{m.group(1)}', h)


# ---- calculator pages (PAGE in calc/<slug>.py)

def _switch(code, slug):
    """The way to the English page is the language picker in the header (tools/i18n/picker.py, from cluster())."""
    return ""


def _more(code, slug):
    p = pkg(code)
    items = "".join(f'<a href="{C.BASE}{code}/{s}/"><b>{p.PAGES[s]["name"]}</b><span>{p.PAGES[s]["blurb"]}</span></a>'
                    for s in p.SLUGS if s != slug)
    return f'<section class="sp tnear"><h2>{p.CHROME["more"]}</h2><div class="tcards">{items}</div></section>'


# ---- BEGIN seo-multilingual L9
# The link from a translated calculator to its English page: "<English page>: <the English page's name>", the first
# part in the language (each package's CHROME["tail"] uses the same words for "the English page"; a package may set
# EN_PAGE instead), the name marked as English. A language with neither keeps "English page", marked as English.
EN_PAGE = {
    "hi": "अंग्रेज़ी पन्ना", "bn": "ইংরেজি পাতা", "mr": "इंग्रजी पान", "te": "ఇంగ్లీష్ పేజీ", "ta": "ஆங்கிலப் பக்கம்",
    "gu": "અંગ્રેજી પેજ", "kn": "ಇಂಗ್ಲಿಷ್ ಪುಟ", "ml": "ഇംഗ്ലീഷ് പേജ്", "or": "ଇଂରାଜୀ ପୃଷ୍ଠା", "pa": "ਅੰਗਰੇਜ਼ੀ ਪੰਨਾ",
    "as": "ইংৰাজী পৃষ্ঠা", "ur": "انگریزی صفحہ", "mai": "अंग्रेजी पन्ना", "kok": "इंग्लीश पान", "ne": "अङ्ग्रेजी पेज",
    "doi": "अंग्रेजी सफा", "brx": "इंराजि बिलाइ", "sa": "आङ्ग्लपृष्ठम्", "sd": "انگريزي صفحو", "ks": "انگریزی صفحہٕ",
    "mni": "ꯏꯡꯂꯤꯁ ꯂꯃꯥꯏ", "sat": "ᱤᱝᱨᱮᱡᱤ ᱥᱟᱦᱴᱟ",
}


EN_NAME = "<!--tb-en-name-->"  # where the English name goes once the page is through the table (fill_en_name)


def en_page_link(code, slug, name):
    """The anchor to the English page at /<slug>/. The name (plain English text) goes in after the table has been
    applied (fill_en_name), so the table cannot translate it: until then the anchor holds EN_NAME."""
    word = getattr(pkg(code), "EN_PAGE", None) or EN_PAGE.get(code)
    lead = html.escape(word) if word else '<span lang="en-IN">English page</span>'
    return f'<a hreflang="en-IN" href="{C.BASE}{slug}/">{lead}: <span lang="en-IN">{EN_NAME}</span></a>'


def fill_en_name(h, name):
    return h.replace(EN_NAME, html.escape(name), 1)
# ---- END seo-multilingual L9


def _tail(code, slug, extra="", name=None):
    en = f"{C.BASE}{slug}/"
    if name:  # seo-multilingual L9
        return f'<p class="small">{pkg(code).CHROME["tail"]} {en_page_link(code, slug, name)}.</p>{extra}{_more(code, slug)}'
    return (f'<p class="small">{pkg(code).CHROME["tail"]} <a lang="en-IN" hreflang="en-IN" href="{en}">English page: full '
            f'explanation</a>.</p>{extra}{_more(code, slug)}')


def _crumb(code, ui, name):
    # the language's own page at level 2: its guide (tools/_lang_<code>.py), its mirrored home (home.py), or the home
    # tools/languages.py builds for every other built language (seo-multilingual L3)
    import importlib.util
    rel = guide_rel(code) if importlib.util.find_spec(f"tools._lang_{code}") else f"{code}/"
    return ui.crumb((ui.BASE + rel, i18n.get(code)["native"]), (None, name))


def _tool_page(code, ui, t):
    slug, p, ch, tag = t["slug"], pkg(code).PAGES[t["slug"]], pkg(code).CHROME, i18n.get(code)["tag"]
    form = (f'<form class="plate" id="tf" data-tool="{slug}" autocomplete="off" onsubmit="return false">{links(code, t["form"])}'
            f'<p class="small tfoot"><button class="lnk" id="treset" type="button">Start again</button>'
            f'<button class="lnk" id="tkeep" type="button" hidden>Save to my profile</button></p></form>'
            f'<noscript><p class="plate small">{ch["noscript"]}</p></noscript>')
    out = ui.tool_out(dict(t, empty=p.get("empty") or pkg(code).EMPTY, small=p["small"], assume=""))
    secs = "".join(f'<section><h2>{h}</h2>{ui.bullets(b)}</section>' for h, b in p["secs"])
    src = "".join(f'<li><a lang="en-IN" href="{ui.E(u)}" rel="noopener">{ui.E(n)}</a></li>' for n, u in t["sources"])
    srcs = (f'<section class="sp tsrc"><h2>{ch["sources"]}</h2><p>{ch["sources_p"].format(date=ui.date_words(t["verified"]))}</p>'
            f'<ul class="bullets">{src}</ul><p class="small">{ch["no_ca"]}</p></section>')
    lay = " stack" if t.get("layout") == "stack" else ""
    css = f'<style>{t["css"]}</style>' if t.get("css") else ""
    return (f'{css}<article class="bp {code}-page tool" lang="{tag}">{_crumb(code, ui, p["name"])}<h1>{p["h1"]}</h1>'
            f'{_switch(code, slug)}<p class="lede">{p["lede"]}</p>'
            f'<p class="tfav"><button class="lnk" id="tfav" type="button" aria-pressed="false"><span>Add to favourites</span></button></p>'
            f'<div class="calc{lay}"{ui.rbar_attr(t.get("rbar"))}>{form}{links(code, out)}</div><div class="prose tprose">{secs}</div>'
            f'{_tail(code, slug, name=t["name"])}{srcs}</article>')


OLD_VS_NEW_NAME = "Old vs new regime calculator"  # build.py's calculator page (the name its tools.json entry has)


def _calc_page(code, ui):
    p, tag = pkg(code).PAGES["old-vs-new"], i18n.get(code)["tag"]
    b = ui.calc_body()
    b = links(code, re.sub(r'^<main class="w">|</main>$', "", b))
    b = re.sub(r'<nav class="crumb".*?</nav>', _crumb(code, ui, p["name"]), b, 1, re.S)
    b = b.replace('<article class="bp">', f'<article class="bp {code}-page" lang="{tag}">', 1)
    b = b.replace("<h1>Old regime or new?</h1>", "<h1>Old regime or new?</h1>" + _switch(code, "old-vs-new"), 1)
    b = b.replace("</article>", _tail(code, "old-vs-new", name=OLD_VS_NEW_NAME) + "</article>", 1)
    return b


_LABEL = re.compile(r'<label\b(?![^>]*\bdata-en=)([^>]*\bfor="[^"]+"[^>]*)>(.*?)</label>', re.S)


def label_en(h):
    """Each <label for> of the English form keeps its English text (without <small>) in data-en, which site.js reads
    to decide whether a field is a rupee amount (the amount-in-words readout), as on the English page."""
    def one(m):
        t = re.sub(r"<small\b.*?</small>", "", m.group(2), flags=re.S)
        t = " ".join(html.unescape(re.sub(r"<[^>]*>", "", t)).split())
        return f'<label{m.group(1)} data-en="{html.escape(t)}">{m.group(2)}</label>' if t else m.group(0)
    return _LABEL.sub(one, h)


def calc_page(code, ui, slug):
    """The page dict for a calculator in this language (body without <main>: build.py wraps it as for tools/*.py)."""
    p = pkg(code).PAGES[slug]
    if slug == "old-vs-new":
        body, scripts, data, verified = _calc_page(code, ui), ui.rbar_scripts(True) + ("tax.js", "calc.js"), None, C.UPDATED
    else:
        t = next(x for x in ui.TOOLS if x["slug"] == slug)
        body = _tool_page(code, ui, t)
        scripts = ui.rbar_scripts(t.get("rbar")) + ("tax.js", "tools.js") + tuple(t.get("scripts", ())) + (t["script"],)
        data, verified = t.get("data"), t["verified"]
    en_name = OLD_VS_NEW_NAME if slug == "old-vs-new" else t["name"]  # seo-multilingual L9
    return dict(rel=f"{code}/{slug}/", title=p["title"], desc=p["desc"], body=fill_en_name(table(code).tr_html(label_en(body)), en_name),
                scripts=scripts + script(code, slug), data=data, lang=i18n.get(code)["tag"], modified=verified, kind="tool",
                code=code, wrap=True)


# ---- pages mirrored from the English page (home.py, hubs.py, guide.py, breaks/)

# ---- BEGIN seo-multilingual L5
_CRUMB = re.compile(r'(<nav class="crumb"[^>]*>)(.*?)</nav>', re.S)


def own_crumb(code, body):
    """A mirrored page's breadcrumb: TaxBachat / <the language's page at /<code>/> / <this page>, in place of the
    English hubs between (a topic hub in English is not this language's level 2)."""
    m = _CRUMB.search(body)
    if not m or "<span>/</span>" not in m.group(2):
        return body
    first, last = m.group(2).split("<span>/</span>", 1)[0], m.group(2).rsplit("<span>/</span>", 1)[1]
    import importlib.util
    rel = guide_rel(code) if importlib.util.find_spec(f"tools._lang_{code}") else f"{code}/"
    mid = f'<span>/</span><a href="{C.BASE}{rel}">{html.escape(i18n.get(code)["native"])}</a><span>/</span>'
    return body[:m.start()] + m.group(1) + first + mid + last + "</nav>" + body[m.end():]
# ---- END seo-multilingual L5


def mirror_page(code, en_rel, en):
    T = table(code)
    if en_rel:  # seo-multilingual L5 (the mirrored home, at /<code>/, keeps its own)
        en = dict(en, body=own_crumb(code, en["body"]))
    return dict(rel=f"{code}/{en_rel}", title=T.tr(en["title"]), desc=T.tr(en["desc"]), body=T.tr_html(label_en(links(code, en["body"]))),
                scripts=tuple(en["scripts"]) + script(code, chunk_key(code, en_rel)), lang=i18n.get(code)["tag"], head=en["head"], kind=en["kind"],
                modified=en["modified"], code=code)


def versions(en_rel, ui, en):
    """The language versions of the English page at en_rel, as page dicts (not yet checked for coverage)."""
    out = []
    for c in codes():
        if en_rel in calc_rels(c):
            out.append(calc_page(c, ui, en_rel[:-1]))
        elif en_rel in scope(c):
            out.append(mirror_page(c, en_rel, en))
    return out


def check(code, rel, en_rel, body, title, desc):
    """(body with its misses marked, coverage, published) for a language page; the result goes into REPORT."""
    h, ok, n, _ = engine.audit(body, keep(code))
    for s in (title, desc):  # the title and description count as two texts
        if s and any(c.isalpha() for c in s) and not engine.neutral(s, keep(code)):
            ok, n = ok + engine.native(s), n + 1
    cov = 1.0 if not n else ok / n
    pub = cov >= min_coverage(code)
    REPORT.setdefault(code, []).append((en_rel, rel, cov, pub))
    return h, cov, pub


def mark(code, body):
    """Untranslated text in a page that is in a language but is not one of its versions (offline/<code>/)."""
    return engine.audit(body, keep(code))[0]


# ---- hreflang and the picker

def cluster(members):
    """members: [(code, rel)] of one page's published versions, English first. Returns (hreflang links, data-langs)."""
    en = next(r for c, r in members if c == "en")
    order = {x["code"]: i for i, x in enumerate(i18n.LANGS)}
    members = sorted(members, key=lambda m: order[m[0]])
    links_ = "".join(f'<link rel="alternate" hreflang="{i18n.get(c)["tag"]}" href="{C.SITE}/{r}">' for c, r in members)
    links_ += f'<link rel="alternate" hreflang="x-default" href="{C.SITE}/{en}">'
    data = [dict(code=c, tag=i18n.get(c)["tag"], native=i18n.get(c)["native"], dir=i18n.get(c)["dir"], url=C.BASE + r)
            for c, r in members]
    return links_, html.escape(json.dumps(data, ensure_ascii=False, separators=(",", ":")), quote=True)


def langs_json(members):
    """members as for cluster(): the picker's list as JSON for <script type="application/json" id="tb-langs"> (the
    same rows cluster() gives; seo-multilingual L8: in <head> after the charset, not on <html>)."""
    order = {x["code"]: i for i, x in enumerate(i18n.LANGS)}
    data = [dict(code=c, tag=i18n.get(c)["tag"], native=i18n.get(c)["native"], dir=i18n.get(c)["dir"], url=C.BASE + r)
            for c, r in sorted(members, key=lambda m: order[m[0]])]
    return json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def picker_versions(members):
    """members as for cluster(): the picker's list (tools/i18n/picker.py html()), the same entries as data-langs."""
    return [dict(code=c, native=i18n.get(c)["native"], url=C.BASE + r) for c, r in members]


def report_lines():
    out = []
    for c in codes():
        rows = REPORT.get(c, [])
        pub = [r for r in rows if r[3]]
        low = min(rows, key=lambda r: r[2]) if rows else None
        out.append(f"i18n {c} ({i18n.get(c)['name']}): {len(pub)} of {len(rows)} pages published (coverage at least "
                   f"{min_coverage(c):.2f}" + (f"; lowest {low[2]:.3f} {low[1]}" if low else "") + ")")
        out += [f"  not published: {r[1]} coverage {r[2]:.3f}" for r in rows if not r[3]]
    return out
