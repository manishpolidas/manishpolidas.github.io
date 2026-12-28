"""Simple tax guides in eight Indian languages (hi, ta, te, bn, mr, gu, kn, ml), a home for each other built language
(its calculators, at /<code>/), and an index of all of them at languages/.
Each guide is built from the same five sections by one template; the words live in _lang_<code>.py.
Every figure comes from data/*.py or TOOLS.md. See _src/TOOLS.md."""
import importlib
import re

import config as C
from tools import i18n
from tools.i18n import site as I18N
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
.lang-sw a,.lang-sw span{display:inline-flex;align-items:center;min-height:44px;padding:4px 14px;border:1px solid var(--rule);border-radius:var(--r);text-decoration:none;color:var(--ink);font-size:17px;line-height:1.4}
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
    for c in _all(mods):  # seo-multilingual L3: every language's page at /<code>/, not only the eight guides
        nat, d = i18n.get(c)["native"], ' dir="rtl"' if i18n.get(c)["dir"] == "rtl" else ""
        if c == cur:
            bits.append(f'<span lang="{_tag(c)}"{d} aria-current="page">{nat}</span>')
        else:
            bits.append(f'<a lang="{_tag(c)}"{d} hreflang="{_tag(c)}" href="{ui.BASE}{guide_rel(c)}">{nat}</a>')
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
    """Alternate links for the language pages at /<code>/ (the eight guides and the homes), the English index and x-default."""
    out = "".join(f'<link rel="alternate" hreflang="{_tag(c)}" href="{C.SITE}/{guide_rel(c)}">' for c in _all(mods))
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
    crumb = _crumb(ui, c)  # seo-multilingual L4: the language's own page is level 2, in its words
    body = (
        f'<article class="bp lang-g" lang="{c}">'
        f'{crumb}'
        f'{_band(ui, c, L["h1"]) + _icon_cards(ui, c) if c in I18N.codes() else "<h1 class=lang-h1>" + E(L["h1"]) + "</h1>"}<p>{E(L["lede"])}</p>'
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
        f'{_calcs(ui, c)}'
        f'<p class="small">{E(L["foot"])}</p>'
        f'<p class="small" lang="en-IN">Last checked: {ui.date_words(CHECKED)}.</p>'
        f'{sw_end}</article>'
    )
    body = _own(c, body)
    return dict(rel=guide_rel(c), title=L["title"], desc=L["desc"], body=body, css=CSS, scripts=("langhome.js",), lang=_tag(c), head=_hreflang(mods), modified=CHECKED)


# ---- BEGIN seo-multilingual L2 L3 L4
# Every built language has a page at /<code>/: its guide (the eight in ORDER, from tools/_lang_<code>.py) or, for the
# others, a home built here from the language's own calculator pages (tools/i18n/<code>/: PAGES, CHROME and the table's
# words). A language whose package mirrors the English home (home.py) has that at /<code>/ instead, and none here.
# These pages are in their language throughout (build.py renders them with its code: <html lang>, dir, the header and
# footer through the table), form one hreflang cluster with languages/ (en-IN and x-default), list the language's
# calculators, and are level 2 of the breadcrumb of every page in the language (tools/i18n/site.py _crumb).

# "Calculators in <language>", in the language: each package's CHROME["more"] ("more calculators in <language>")
# without its word for "more". A language not listed here uses CHROME["more"].
CALCS_IN = {
    "hi": "हिन्दी में कैलकुलेटर", "bn": "বাংলায় ক্যালকুলেটর", "mr": "मराठीत कॅल्क्युलेटर",
    "te": "తెలుగులో కాలిక్యులేటర్లు", "ta": "தமிழில் கால்குலேட்டர்கள்", "gu": "ગુજરાતીમાં કેલ્ક્યુલેટર",
    "kn": "ಕನ್ನಡದಲ್ಲಿ ಕ್ಯಾಲ್ಕುಲೇಟರ್‌ಗಳು", "ml": "മലയാളത്തിൽ കാൽക്കുലേറ്ററുകൾ", "or": "ଓଡ଼ିଆରେ କାଲକୁଲେଟର",
    "pa": "ਪੰਜਾਬੀ ਵਿੱਚ ਕੈਲਕੁਲੇਟਰ", "as": "অসমীয়াত কেলকুলেটৰ", "ur": "اردو میں کیلکولیٹر",
    "mai": "मैथिलीमे कैलकुलेटर", "kok": "कोंकणींत कॅल्क्युलेटर", "ne": "नेपालीमा क्याल्कुलेटर",
    "doi": "डोगरी च कैलकुलेटर", "brx": "बड़ो रावआव कैलकुलेटरफोर", "sa": "संस्कृते गणकानि",
    "sd": "سنڌي ۾ ڪيلڪيوليٽر", "ks": "کٲشرِس منٛز کیلکولیٹر", "mni": "ꯃꯤꯇꯩꯂꯣꯟꯗ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ",
    "sat": "ᱥᱟᱱᱛᱟᱲᱤ ᱨᱮ ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ",
}
# The home's intro: these UI texts, in the language's table (tools/i18n/<code>/ui.py); one it lacks stays English.
HOME_INTRO = ("Runs in your browser. Nothing you type leaves this device.", "Information, not advice.")


def _homes(mods):
    """The built languages that get a home here: no guide, and no mirrored home (home.py) at /<code>/."""
    return [c for c in I18N.codes() if c not in mods and not any("" in rels for _, rels in I18N.mirrors(c))]


def _all(mods):
    """Every language with a page here at /<code>/: the guides in ORDER, then the homes in LANGS order."""
    return [c for c in ORDER if c in mods] + _homes(mods)


def _calcs_in(c):
    return CALCS_IN.get(c) or I18N.pkg(c).CHROME["more"]


def _crumb(ui, c):
    """TaxBachat / <the language's own name>, with the breadcrumb's label in the language."""
    return I18N.table(c).tr_html(ui.crumb((None, i18n.get(c)["native"])))


def _own(c, body):
    """Links to pages the language also has go to its versions (build.py fix_lang_links() points a link back to
    English when that version was not published)."""
    return I18N.links(c, body) if c in I18N.codes() else body


def _cards(ui, c):
    """The language's calculators under their subjects (ledger P2)."""
    p, T = I18N.pkg(c), I18N.table(c)
    one = lambda s: f'<a href="{C.BASE}{c}/{s}/"><b>{p.PAGES[s]["name"]}</b><span>{p.PAGES[s]["blurb"]}</span></a>'
    return "".join(f'<h3 id="c-{k}">{T.tr(ui.GROUPS[k][0])}</h3><div class="tcards">{"".join(one(s) for s in v)}</div>'
                   for k, v in _by_group(ui, c).items())


# ---- BEGIN ledger P2: the top of a language's page: search on a dark band, icon cards, calculators by subject
# Subjects in this order; a card and a heading are left out when the language has no calculator in that subject. The
# words are the calculators groups' names (build.py GROUPS) and the menu's, already in every language's table.
CARD_NAMES = {"salary": "Salary", "filing": "Filing and notices", "invest": "Investments and capital gains", "money": "Home loan",
              "business": "Business", "family": "Family, seniors and retirement"}


def _band(ui, c, h1):
    lab = ui.E(_calcs_in(c))
    return (f'<div class="hband dark" id="find"><h1 class="lang-h1">{ui.E(h1)}</h1>'
            f'<form class="hf" action="#calculators" method="get" role="search">'
            + (f'<label for="hq">{lab}</label>' if h1 != _calcs_in(c) else f'<label for="hq" class="vh">{lab}</label>')
            + f'<div class="hfb">{ui.FIND_ICON}<input id="hq" name="q" type="search" placeholder="HRA, 80C, GST" autocomplete="off" '
            f'enterkeyhint="search"></div></form><div id="hres" class="hres" hidden></div><p id="hsay" class="vh" role="status"></p></div>')


def _by_group(ui, c):
    """{group: [slug]} of the language's calculators, in the calculators hub's order."""
    g = {t["slug"]: t["group"] for t in ui.TOOLS}
    g.update({"old-vs-new": "tax", "salary-simulator": "salary", "sections": "filing"})
    out = {k: [] for k in ui.GROUPS}
    for s in I18N.pkg(c).SLUGS:
        out[g.get(s, "tax")].append(s)
    return {k: v for k, v in out.items() if v}


def _icon_cards(ui, c):
    T, have = I18N.table(c), _by_group(ui, c)
    return ('<div class="hcards">' + "".join(ui.icon_card(k, f"#c-{k}", T.tr(n)) for k, n in CARD_NAMES.items() if k in have) + '</div>')
# ---- END ledger P2


def _calcs(ui, c):
    """The guide's section listing the language's calculators, with their names and blurbs in the language."""
    if c not in I18N.codes():
        return ""
    return f'<section id="calculators"><h2>{ui.E(_calcs_in(c))}</h2>{_cards(ui, c)}</section>'


def _home(ui, mods, c):
    """The home of a language without a guide: its calculators, in its words."""
    p, T, Lr = I18N.pkg(c), I18N.table(c), i18n.get(c)
    h1 = _calcs_in(c)
    intro = " ".join(T.E[s] if s in T.E else f'<span lang="en-IN">{ui.E(s)}</span>' for s in HOME_INTRO)
    sw = _switch(ui, mods, c)
    sw_end = sw.replace('aria-label="Language"', 'aria-label="Language, end of page"', 1)
    body = (f'<article class="bp lang-g lang-home" lang="{_tag(c)}">{_crumb(ui, c)}'
            f'{_band(ui, c, h1)}{_icon_cards(ui, c)}<p>{intro}</p>'
            f'<div class="lang-note"><p>{p.CHROME["tail"]}</p></div>{sw}'
            f'<section id="calculators"><h2>{T.tr("All calculators")}</h2>{_cards(ui, c)}</section>'
            f'{sw_end}</article>')
    sep = "، " if Lr["dir"] == "rtl" else ", "
    runs = re.sub(r"<[^>]*>", "", T.E.get(HOME_INTRO[0], ""))
    first = re.match(r".*?[.!?।۔꯫᱾](?=\s|$)", runs)  # its first sentence ("Runs in your browser.")
    runs = first.group(0) if first else runs
    for k in (4, 3, 2, 1):  # as many calculator names as fit in a description (build.py trims at 160 characters)
        names = sep.join(re.sub(r"<[^>]*>", "", p.PAGES[s]["name"]) for s in p.SLUGS[:k])
        desc = f"{h1}: {names} — {runs}".strip(" —")
        if len(desc) <= 160:
            break
    return dict(rel=guide_rel(c), title=f"{h1} | {C.SITE_NAME}", desc=desc,
                body=_own(c, body), css=CSS, scripts=("langhome.js",), lang=_tag(c), head=_hreflang(mods))
# ---- END seo-multilingual L2 L3 L4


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
    # seo-multilingual L3: every language with a page at /<code>/, the eight guides first
    every = _all(mods)
    items = ""
    for c in every:
        Lr, d = i18n.get(c), ' dir="rtl"' if i18n.get(c)["dir"] == "rtl" else ""
        n = len(I18N.pkg(c).SLUGS) if c in I18N.codes() else 0
        calcs = f"{n} calculators" if n else ""
        if c in mods:
            L = mods[c]
            what, line = f'{L["card_en"]}{" and " + calcs if calcs else ""}', f'<span lang="{_tag(c)}"{d}>{ui.E(L["lede"])}</span>'
        else:
            what, line = calcs, f'<span lang="{_tag(c)}"{d}>{ui.E(_calcs_in(c))}</span>'
        items += (f'<li><a hreflang="{_tag(c)}" href="{ui.BASE}{guide_rel(c)}"><b lang="{_tag(c)}"{d}>{Lr["native"]}</b>'
                  f'<span>{Lr["name"]}: {ui.E(what)}</span>{line}</a></li>')
    guides = [c for c in ORDER if c in mods]
    body = (
        f'<article class="bp lang-g">{ui.crumb((None, "In your language"))}'
        f'<h1 class="lang-h1">Income tax calculators and guides in {len(every)} Indian languages</h1>'
        f'<p>The site\u2019s most used calculators in {len(every)} languages of the Eighth Schedule, with the labels, hints and '
        f'results in the language, for tax year {C.TAX_YEAR}. {len(guides)} of them also have a simple guide for salaried '
        f'people: the old and new regimes, ten useful tax breaks, the key dates, how to file your return, and how to '
        f'avoid scams.</p>'
        f'<div class="lang-note"><p>{NOTE_EN}</p>'
        f'<p>Each page is written for everyday readers, with the English tax term in brackets where it helps. It is information, not advice.</p></div>'
        f'<ul class="lang-idx">{items}</ul>'
        f'{_hi_calcs(ui)}'
        f'<p>The full site is in English: {ui.tool("income-tax-slab-calculator", "income tax slab calculator")}, '
        f'{ui.tool("old-vs-new", "old vs new regime calculator")} and a page for every tax break.</p>'
        f'</article>'
    )
    return dict(rel="languages/", title=f"Income tax calculators and guides in {len(every)} Indian languages | {C.SITE_NAME}",
                desc=(f"Income tax calculators in {len(every)} Indian languages and simple tax guides in {len(guides)}, for tax "
                      f"year {C.TAX_YEAR}: Hindi, Bengali, Tamil, Telugu, Urdu and more."),
                body=body, css=CSS, lang="en-IN", head=_hreflang(mods), modified=CHECKED)


def pages(ui):
    mods = _mods()
    return ([_guide(ui, mods, c) for c in ORDER if c in mods] + [_home(ui, mods, c) for c in _homes(mods)]
            + [_index(ui, mods)])


def tools(ui):
    return []
