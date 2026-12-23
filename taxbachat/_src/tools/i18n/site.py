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
        if e.name != full:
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


def script(code):
    """The language's browser scripts: its table (assets/i18n/<code>.js, written by build.py copy_assets() from
    table(code)) and the runtime that applies it, static/i18n.js. (static/hi.js, the Hindi-only runtime, is still
    built as assets/hi.js for tests/i18n_runtime.js; no page loads it.)"""
    return (f"i18n/{code}.js", "i18n.js")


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


def _tail(code, slug, extra=""):
    en = f"{C.BASE}{slug}/"
    return (f'<p class="small">{pkg(code).CHROME["tail"]} <a lang="en-IN" hreflang="en-IN" href="{en}">English page: full '
            f'explanation</a>.</p>{extra}{_more(code, slug)}')


def _crumb(code, ui, name):
    return ui.crumb((ui.BASE + guide_rel(code), i18n.get(code)["native"]), (None, name))


def _tool_page(code, ui, t):
    slug, p, ch, tag = t["slug"], pkg(code).PAGES[t["slug"]], pkg(code).CHROME, i18n.get(code)["tag"]
    form = (f'<form class="plate" id="tf" data-tool="{slug}" autocomplete="off" onsubmit="return false">{links(code, t["form"])}'
            f'<p class="small tfoot"><button class="lnk" id="treset" type="button">Start again</button>'
            f'<button class="lnk" id="tkeep" type="button" hidden>Save to my profile</button></p></form>'
            f'<noscript><p class="plate small">{ch["noscript"]}</p></noscript>')
    out = ui.tool_out(dict(t, empty=pkg(code).EMPTY, small=p["small"], assume=""))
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
            f'{_tail(code, slug)}{srcs}</article>')


def _calc_page(code, ui):
    p, tag = pkg(code).PAGES["old-vs-new"], i18n.get(code)["tag"]
    b = ui.calc_body()
    b = links(code, re.sub(r'^<main class="w">|</main>$', "", b))
    b = re.sub(r'<nav class="crumb".*?</nav>', _crumb(code, ui, p["name"]), b, 1, re.S)
    b = b.replace('<article class="bp">', f'<article class="bp {code}-page" lang="{tag}">', 1)
    b = b.replace("<h1>Old regime or new?</h1>", "<h1>Old regime or new?</h1>" + _switch(code, "old-vs-new"), 1)
    b = b.replace("</article>", _tail(code, "old-vs-new") + "</article>", 1)
    return b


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
    return dict(rel=f"{code}/{slug}/", title=p["title"], desc=p["desc"], body=table(code).tr_html(body),
                scripts=scripts + script(code), data=data, lang=i18n.get(code)["tag"], modified=verified, kind="tool",
                code=code, wrap=True)


# ---- pages mirrored from the English page (home.py, hubs.py, guide.py, breaks/)

def mirror_page(code, en_rel, en):
    T = table(code)
    return dict(rel=f"{code}/{en_rel}", title=T.tr(en["title"]), desc=T.tr(en["desc"]), body=T.tr_html(links(code, en["body"])),
                scripts=tuple(en["scripts"]) + script(code), lang=i18n.get(code)["tag"], head=en["head"], kind=en["kind"],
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
