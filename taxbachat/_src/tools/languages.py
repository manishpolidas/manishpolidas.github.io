"""Simple tax guides in eight Indian languages (hi, ta, te, bn, mr, gu, kn, ml) and an index at languages/.
Each guide is built from the same five sections by one template; the words live in _lang_<code>.py.
Every figure comes from data/*.py or TOOLS.md. See _src/TOOLS.md."""
import importlib
import re

import config as C
from tools import i18n
from tools.i18n.site import guide_rel

ORDER = ["hi", "ta", "te", "bn", "mr", "gu", "kn", "ml"]
NOTE_EN = "This is a simple guide. The English pages are the full reference; if they differ, follow the English page."
CHECKED = "2026-12-09"
PORTAL = "https://www.incometax.gov.in/"

CSS = """
.lang-g,.lang-g h1,.lang-g h2,.lang-g h3,.lang-sw a,.lang-sw span,.lang-idx b{font-family:Barlow,"Noto Sans Devanagari","Noto Sans Tamil","Noto Sans Telugu","Noto Sans Bengali","Noto Sans Gujarati","Noto Sans Kannada","Noto Sans Malayalam","Nirmala UI",Mangal,Latha,Gautami,Vrinda,Shruti,Tunga,Kartika,system-ui,sans-serif}
.lang-g{max-width:760px;font-size:18px;line-height:1.85}
.lang-g h1.lang-h1{font-size:clamp(28px,5vw,44px);line-height:1.4;letter-spacing:0;max-width:none}
.lang-g h2{font-size:clamp(21px,3.4vw,26px);line-height:1.5;letter-spacing:0;margin:0 0 10px;padding-bottom:8px;border-bottom:2px solid var(--ink)}
.lang-g h3{font-size:19px;line-height:1.6;letter-spacing:0;margin:22px 0 6px}
.lang-g p,.lang-g li{line-height:1.85;letter-spacing:0}
.lang-g ul,.lang-g ol{padding-left:1.4em;margin:8px 0}
.lang-g li{margin:8px 0}
.lang-g section{margin-top:34px}
.lang-sw{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0}
.lang-sw a,.lang-sw span{display:inline-flex;align-items:center;min-height:44px;padding:4px 14px;border:1px solid var(--rule);border-radius:22px;text-decoration:none;color:var(--ink);font-size:17px;line-height:1.4}
.lang-sw span{background:var(--ink);color:var(--onInk);border-color:var(--ink)}
.lang-note{border-left:4px solid var(--acc);background:var(--face);padding:12px 16px;margin:16px 0}
.lang-note p{margin:6px 0}
.lang-two{display:grid;grid-template-columns:1fr;gap:14px;margin:12px 0}
@media(min-width:760px){.lang-two{grid-template-columns:1fr 1fr}}
.lang-card{border:1px solid var(--rule);background:var(--face);padding:6px 16px 10px}
.lang-card h3{margin-top:12px}
.lang-dates{list-style:none;padding:0}
.lang-dates li{display:grid;grid-template-columns:minmax(120px,28%) 1fr;gap:12px;border-top:1px solid var(--hair);padding:10px 0;margin:0}
.lang-dates b{font-weight:700}
@media(max-width:480px){.lang-dates li{grid-template-columns:1fr;gap:2px}}
.lang-brk{border-top:1px solid var(--hair);padding:4px 0 10px}
.lang-brk h3{margin:14px 0 4px}
.lang-warn{border:2px solid var(--red);padding:6px 16px 10px;margin:14px 0}
.lang-idx{list-style:none;padding:0;display:grid;gap:12px}
.lang-idx a{display:block;border:1px solid var(--rule);background:var(--face);padding:14px 18px;text-decoration:none;color:var(--ink);min-height:44px}
.lang-idx b{display:block;font-size:24px;line-height:1.5}
.lang-idx span{display:block;color:var(--muted);line-height:1.7}
"""


def _mods():
    out = {}
    for c in ORDER:
        try:
            out[c] = importlib.import_module(f"tools._lang_{c}").L
        except ImportError:
            pass
    return out


def _switch(ui, mods, cur):
    bits = []
    for c in ORDER:
        if c not in mods:
            continue
        L = mods[c]
        if c == cur:
            bits.append(f'<span lang="{c}" aria-current="page">{L["native"]}</span>')
        else:
            bits.append(f'<a lang="{c}" hreflang="{_tag(c)}" href="{ui.BASE}{guide_rel(c)}">{L["native"]}</a>')
    bits.append(f'<a lang="en-IN" hreflang="en-IN" href="{ui.BASE}languages/">English / All</a>')
    return f'<nav class="lang-sw" aria-label="Language">{"".join(bits)}</nav>'


def _links(ui, L, text):
    k = L["links"]
    m = {
        "{oldnew}": ui.tool("old-vs-new", k["oldnew"]),
        "{itrform}": ui.tool("which-itr-form", k["itrform"]),
        "{checklist}": ui.tool("pre-filing-checklist", k["checklist"]),
        "{notice}": ui.tool("notice-explainer", k["notice"]),
        "{calendar}": ui.tool("calendar", k["calendar"]),
        "{ais}": ui.brk("check-ais-and-form-26as", k["ais"]),
        "{portal}": f'<a href="{PORTAL}" rel="noopener">incometax.gov.in</a>',
    }
    text = ui.E(text)
    for t, h in m.items():
        text = text.replace(t, h)
    return _en(text)


def _en(html):
    """Mark an English term in brackets, such as (taxable income), as English inside a translated page."""
    return re.sub(r"\(([A-Za-z][A-Za-z0-9 .,/&'-]*)\)", r'(<span lang="en-IN">\1</span>)', html)


def _tag(c):
    """The hreflang code for a language: its BCP 47 tag in tools/i18n LANGS."""
    return i18n.get(c)["tag"]


def _hreflang(mods):
    """Alternate links for the eight guides, the English index and x-default."""
    out = "".join(f'<link rel="alternate" hreflang="{_tag(c)}" href="{C.SITE}/{guide_rel(c)}">' for c in ORDER if c in mods)
    return (out + f'<link rel="alternate" hreflang="en-IN" href="{C.SITE}/languages/">'
            f'<link rel="alternate" hreflang="x-default" href="{C.SITE}/languages/">')


def _ul(ui, L, items, tag="ul"):
    return f"<{tag}>" + "".join(f"<li>{_links(ui, L, x)}</li>" for x in items) + f"</{tag}>"


def _guide(ui, mods, c):
    L = mods[c]
    E = ui.E
    s1, s2, s3, s4, s5 = L["s1"], L["s2"], L["s3"], L["s4"], L["s5"]
    sw = _switch(ui, mods, c)
    # the same switch again at the end of the page: two navigation landmarks need different names
    sw_end = sw.replace('aria-label="Language"', 'aria-label="Language, end of page"', 1)
    brks = ""
    for slug, nat, text in s2["items"]:
        eng = ui.BYSLUG[slug]["name"]
        brks += (f'<div class="lang-brk"><h3><a href="{ui.BYSLUG[slug]["url"]}">{ui.E(nat)} '
                 f'(<span lang="en-IN">{ui.E(eng)}</span>)</a></h3>'
                 f'<p>{_links(ui, L, text)}</p></div>')
    dates = "".join(f"<li><b>{E(d)}</b><span>{_links(ui, L, t)}</span></li>" for d, t in s3["rows"])
    crumb = ui.crumb((ui.BASE + "languages/", "Languages"), (None, L["native"]))
    crumb = crumb.replace("<nav ", '<nav lang="en-IN" ', 1)
    body = (
        f'<article class="bp lang-g" lang="{c}">'
        f'{crumb}'
        f'<h1 class="lang-h1">{E(L["h1"])}</h1><p>{E(L["lede"])}</p>'
        f'{sw}'
        f'<div class="lang-note"><p>{E(L["note"])}</p><p lang="en-IN">{E(NOTE_EN)}</p></div>'
        f'<section id="regime"><h2>{E(s1["h"])}</h2><p>{_links(ui, L, s1["intro"])}</p>'
        f'<div class="lang-two"><div class="lang-card"><h3>{E(s1["new_h"])}</h3>{_ul(ui, L, s1["new"])}</div>'
        f'<div class="lang-card"><h3>{E(s1["old_h"])}</h3>{_ul(ui, L, s1["old"])}</div></div>'
        f'<h3>{E(s1["pick_h"])}</h3>{_ul(ui, L, s1["pick"])}</section>'
        f'<section id="breaks"><h2>{E(s2["h"])}</h2><p>{E(s2["intro"])}</p>{brks}</section>'
        f'<section id="dates"><h2>{E(s3["h"])}</h2><p>{E(s3["intro"])}</p><p>{E(s3["adv"])}</p>'
        f'<ul class="lang-dates">{dates}</ul><p>{_links(ui, L, s3["late"])}</p></section>'
        f'<section id="file"><h2>{E(s4["h"])}</h2><h3>{E(s4["ready_h"])}</h3>{_ul(ui, L, s4["ready"])}'
        f'<h3>{E(s4["steps_h"])}</h3>{_ul(ui, L, s4["steps"], "ol")}<p>{_links(ui, L, s4["more"])}</p></section>'
        f'<section id="help"><h2>{E(s5["h"])}</h2>{_ul(ui, L, s5["help"])}'
        f'<div class="lang-warn"><h3>{E(s5["scam_h"])}</h3>{_ul(ui, L, s5["scam"])}</div></section>'
        f'<p class="small">{E(L["foot"])}</p>'
        f'<p class="small" lang="en-IN">Last checked: {ui.date_words(CHECKED)}.</p>'
        f'{sw_end}</article>'
    )
    return dict(rel=guide_rel(c), title=L["title"], desc=L["desc"], body=body, css=CSS, lang=c, head=_hreflang(mods), modified=CHECKED)


def _hi_calcs(ui):
    from tools import calc_hi
    from tools import _hi_ui as H
    li = "".join(f'<li><a lang="hi" hreflang="hi" href="{ui.BASE}hi/{s}/">{calc_hi.PAGES[s]["name"]}</a> '
                 f'<span lang="en-IN">({ui.E(ui.BYSLUG[s]["name"]) if s in ui.BYSLUG else ui.E(next((t["name"] for t in ui.TOOLS if t["slug"] == s), "Old vs new regime calculator"))})</span></li>'
                 for s in H.SLUGS)
    return (f'<section id="hindi-calculators"><h2>Calculators in Hindi</h2>'
            f'<p>{len(H.SLUGS)} of the most used calculators, with the labels, hints and results in Hindi. The sums are the same as on the '
            f'English pages, and the numbers keep their Latin digits and Indian grouping, such as ₹12,00,000.</p>'
            f'<ul>{li}</ul></section>')


def _index(ui, mods):
    items = ""
    for c in ORDER:
        if c not in mods:
            continue
        L = mods[c]
        items += (f'<li><a lang="{c}" hreflang="{_tag(c)}" href="{ui.BASE}{guide_rel(c)}"><b>{L["native"]}</b>'
                  f'<span lang="en-IN">{L["eng"]}: {ui.E(L["card_en"])}</span>'
                  f'<span>{ui.E(L["lede"])}</span></a></li>')
    body = (
        f'<article class="bp lang-g">{ui.crumb((None, "In your language"))}'
        f'<h1 class="lang-h1">Tax guides in your language</h1>'
        f'<p>A simple guide for salaried people, tax year 2026-27, in eight Indian languages. Each one covers the old and '
        f'new regimes, ten useful tax breaks, the key dates, how to file your return, and how to avoid scams.</p>'
        f'<div class="lang-note"><p>{NOTE_EN}</p>'
        f'<p>Each guide is written for everyday readers, with the English tax term in brackets. It is information, not advice.</p></div>'
        f'<ul class="lang-idx">{items}</ul>'
        f'{_hi_calcs(ui)}'
        f'<p>The full site is in English: {ui.tool("income-tax-slab-calculator", "income tax slab calculator")}, '
        f'{ui.tool("old-vs-new", "old vs new regime calculator")} and a page for every tax break.</p>'
        f'</article>'
    )
    return dict(rel="languages/", title="Income tax guides in 8 Indian languages | TaxBachat",
                desc="Simple income tax guides for salaried people in eight Indian languages, for tax year 2026-27.",
                body=body, css=CSS, lang="en-IN", head=_hreflang(mods), modified=CHECKED)


def pages(ui):
    mods = _mods()
    return [_guide(ui, mods, c) for c in ORDER if c in mods] + [_index(ui, mods)]


def tools(ui):
    return []
