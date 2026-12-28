"""The phone's bottom bar (Ledger P5): Home, Search, Calculators, Saved. Plain links, one bar on every page, shown by
site.css under 760px. build.py _render() puts html(rel, code, version_of, tools) after the footer.

Search goes to the search box on the English home page (id="search"; site.js puts the cursor in it). On a page in a
language, Home and Calculators go to that language's home (/<code>/ and its #calculators), which are in the language;
Search and Saved exist in English only, as in the header.

Labels: "Calculators" is the language's own table entry. "Saved" is not (the tables have it as money saved): Hindi has
its own words here and the others take the table's "Mine", the header's name for the same page."""
import html as _html
import config as C
from tools import i18n
from tools.i18n import site as I18N

HOME = {
    "hi": "होम", "bn": "হোম", "mr": "मुख्य पान", "te": "హోమ్", "ta": "முகப்பு", "gu": "હોમ", "kn": "ಹೋಮ್", "ml": "ഹോം",
    "or": "ହୋମ", "pa": "ਹੋਮ", "as": "মূল পৃষ্ঠা", "ur": "ہوم", "mai": "होम", "kok": "मुखेल पान", "ne": "मुख्य पेज", "doi": "होम",
    "brx": "गाहाय बिलाइ", "sa": "मुख्यपृष्ठम्", "sd": "مکيه صفحو", "ks": "ہوم", "mni": "ꯃꯌꯥꯏ ꯂꯃꯥꯏ", "sat": "ᱚᱲᱟᱜ",
}
SEARCH = {
    "hi": "खोजें", "bn": "খুঁজুন", "mr": "शोधा", "te": "వెతకండి", "ta": "தேடு", "gu": "શોધો", "kn": "ಹುಡುಕಿ", "ml": "തിരയുക",
    "or": "ଖୋଜନ୍ତୁ", "pa": "ਖੋਜੋ", "as": "সন্ধান", "ur": "تلاش", "mai": "खोजू", "kok": "सोद", "ne": "खोज्नुहोस्", "doi": "खोजो",
    "brx": "नागिर", "sa": "अन्वेषणम्", "sd": "ڳوليو", "ks": "ژھانٛڈ", "mni": "ꯊꯤꯕ", "sat": "ᱥᱮᱸᱫᱽᱨᱟ",
}
SAVED = {"hi": "सहेजे गए"}

ICONS = {
    "home": '<path d="M4 11l8-7 8 7v9h-5v-6H9v6H4z"/>',
    "search": '<circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/>',
    "calc": '<rect x="5" y="3" width="14" height="18" rx="1.5"/><path d="M8.5 7h7M8.5 12h.01M12 12h.01M15.5 12h.01M8.5 16.5h.01M12 16.5h.01M15.5 16.5h.01"/>',
    "saved": '<path d="M6 3.5h12v17l-6-4.5-6 4.5z"/>',
}
CALC_PAGES = ("calculators/", "old-vs-new/", "salary-simulator/", "professional-tax-planning/", "income-tax-on-salary/", "credit-card/")


def current(rel, code, version_of, tools):
    """Which of the four the page belongs to, and whether it is that very page."""
    en = version_of if version_of is not None else rel
    if en == "" or (code and rel == f"{code}/"):
        return "home", "page"
    if en.startswith(CALC_PAGES) or en.rstrip("/") in tools:
        return "calc", "page" if en == "calculators/" else "true"
    if en in ("my/", "my-list/"):
        return "saved", "page" if en == "my/" else "true"
    return None, None


def html(rel, code, version_of, tools):
    if rel.startswith("embed/"):
        return ""
    B, own = C.BASE, B_own(code)
    tr = I18N.table(code).tr if code else (lambda s: s)

    def word(en, by=None):
        w = (by or {}).get(code) if code else en
        w = w or (tr("Mine") if en == "Saved" else tr(en))
        return _html.escape(w), code and w in ("Mine", en)

    cur, how = current(rel, code, version_of, tools)
    out = []
    for key, href, (w, eng) in (
            ("home", own, word("Home", HOME)), ("search", f"{B}#search", word("Search", SEARCH)),
            ("calc", f"{own}#calculators" if code else f"{B}calculators/", word("Calculators")),
            ("saved", f"{B}my/", word("Saved", SAVED))):
        here = f' aria-current="{how}"' if key == cur else ""
        out.append(f'<a href="{href}"{here}><svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[key]}</svg>'
                   f'<span{" lang=" + chr(34) + "en-IN" + chr(34) if eng else ""}>{w}</span></a>')
    return f'<nav class="botbar" id="botbar" aria-label="{_html.escape(tr("Menu"))}">{"".join(out)}</nav>'


def B_own(code):
    return f"{C.BASE}{code}/" if code else C.BASE
