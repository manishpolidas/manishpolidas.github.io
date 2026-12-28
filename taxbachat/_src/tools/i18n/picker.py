"""The language picker in the site header: <details id="tb-lang">, a link to the same page in each language it is
built in. build.py page() puts html(versions, current) before the dark-mode button in the header bar (marked has-lng) of every page of a
cluster (tools/i18n/site.py cluster(): the same versions as the page's data-langs); site.js adds the rest
(remembers the choice in localStorage "tb-lang", keeps the ?query of a calculator when switching, offers a saved
language's version on an English page). With JS off it is plain links. Nothing is shown when the page exists
in one language only. The shape of `versions` ("Picker data") is in README.md."""
import html as _html
from tools import i18n

GLOBE = ('<svg class="lgi" width="16" height="16" viewBox="0 0 16 16" aria-hidden="true" focusable="false">'
         '<circle cx="8" cy="8" r="6.4" fill="none" stroke="currentColor" stroke-width="1.3"/>'
         '<path d="M1.6 8h12.8M8 1.6C6 3.6 5.4 5.7 5.4 8s.6 4.4 2.6 6.4M8 1.6c2 2 2.6 4.1 2.6 6.4s-.6 4.4-2.6 6.4" '
         'fill="none" stroke="currentColor" stroke-width="1.3"/></svg>')


def label(code):
    """"Language" in the language code (its table's entry), and whether it fell back to English."""
    if code == "en":
        return "Language", False
    from tools.i18n import site
    t = site.table(code).tr("Language") if code in site.codes() else "Language"
    return t, t == "Language"


def _clean(vs):
    """The versions in LANGS order, one per code, only codes in LANGS, each with its row from LANGS."""
    by = {}
    for v in vs or ():
        c = v.get("code")
        if c in i18n.BY and c not in by and v.get("url"):
            by[c] = dict(v, row=i18n.BY[c])
    return [by[x["code"]] for x in i18n.LANGS if x["code"] in by]


def html(versions, current):
    """The picker for a page in language `current` (a code from LANGS) with these versions, or "" when there is only
    one. Native names carry their own lang (and dir for rtl scripts); the English name follows in small type."""
    vs = _clean(versions)
    if len(vs) < 2 or current not in [v["code"] for v in vs]:
        return ""
    E = _html.escape
    cur = i18n.BY[current]
    lab, lab_en = label(current)

    def name(row, native, cls=""):
        d = ' dir="rtl"' if row["dir"] == "rtl" else ""
        return f'<span{cls} lang="{row["tag"]}"{d}>{E(native or row["native"])}</span>'

    items = []
    for v in vs:
        row = v["row"]
        en = "" if row["code"] == "en" else f' <span class="lge" lang="en-IN">{E(row["name"])}</span>'
        here = ' aria-current="page"' if row["code"] == current else ""
        items.append(f'<li><a href="{E(v["url"])}" hreflang="{row["tag"]}" data-lang="{row["code"]}"{here}>'
                     f'{name(row, v.get("native"))}{en}</a></li>')
    vh = f'<span class="vh"{" lang=" + chr(34) + "en-IN" + chr(34) if lab_en else ""}>{E(lab)}: </span>'
    return (f'<details class="lng" id="tb-lang"><summary>{GLOBE}{vh}{name(cur, None, " class=" + chr(34) + "lgc" + chr(34))}'
            f'</summary><div class="lgp"><ul class="lgl" lang="en-IN">{"".join(items)}</ul></div></details>')
