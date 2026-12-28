"""Punjabi (pa, Gurmukhi script): twenty calculator pages at pa/<slug>/, and the table static/i18n.js applies in the
browser (assets/i18n/pa.js). Built from the Hindi package's layout (tools/i18n/hi/), with the same English keys and
regexes; the Punjabi values were translated from the Hindi ones (word order and postpositions follow closely).

Layout: words.py (W, fragments), ui.py (E, whole texts shared by the pages), runtime.py (P, patterns shared by the
pages), calc/<slug>.py (each page's PAGE and its own E, W, P), CHROME (the words around a calculator page, which
tools/i18n/site.py builds), REVIEW.md (the checklist for a Punjabi-speaking reviewer).

The table is merged by tools/i18n/engine.py: E = ui.E then each page's E in SLUGS order; W = words.W then each page's
W in SLUGS order; P = each page's P in P_ORDER, then runtime.P (a page's patterns before the shared catch-alls)."""
import config as C
from tools import i18n
from tools.i18n import engine
from tools.i18n.pa import runtime, ui, words
from tools.i18n.pa.calc import load
from tools.i18n.pa.words import MONTHS_PA
from tools.i18n.rx import MONTHS

ENABLED = True
STATUS = "draft"  # "draft": machine-assisted, not yet read by a Punjabi-speaking reviewer (REVIEW.md); then "reviewed"
SCOPE = "calculators"  # the Punjabi pages are these calculators only; guides and the rest of the site stay in English

LANG = i18n.get("pa")
LANG_NAME = LANG["native"]

# The Punjabi calculators, in the order of their pages' "more calculators" list (the English slug each page mirrors;
# the old-vs-new page is built from build.py's calculator page).
SLUGS = ["old-vs-new", "income-tax-calculator", "hra-calculator", "in-hand-salary-calculator", "march-tax-saver",
         "advance-tax-calculator",
         "tds-rest-of-year-calculator", "tax-year-converter",
         "gratuity-calculator", "ppf-ssy-keep-alive-checker",
         "presumptive-tax-calculator", "senior-citizen-tax-calculator", "home-loan-tax-calculator",
         "share-capital-gains-calculator", "crypto-tax-calculator", "rental-income-tax-calculator",
         "swp-tax-calculator", "tds-late-interest-fee-calculator", "business-structure-tax-comparison"]
# The order the pages' own P lists go in: the pages added later first, so an older catch-all (such as "<b>..</b> rest")
# in an earlier page's list doesn't take a newer page's sentences. The first six pages' patterns are in runtime.py.
P_ORDER = ["swp-tax-calculator", "tds-late-interest-fee-calculator", "business-structure-tax-comparison",
           "share-capital-gains-calculator", "crypto-tax-calculator", "rental-income-tax-calculator",
           "presumptive-tax-calculator", "senior-citizen-tax-calculator", "home-loan-tax-calculator",
           "gratuity-calculator", "ppf-ssy-keep-alive-checker",
           "tds-rest-of-year-calculator", "tax-year-converter"]
# ---- BEGIN round-64 nri-share-fund-tax-calculator
SLUGS.append("nri-share-fund-tax-calculator")
P_ORDER.insert(0, "nri-share-fund-tax-calculator")
# ---- END round-64 nri-share-fund-tax-calculator
# ---- BEGIN round-64 return-routes-2026-27
SLUGS.append("return-routes-2026-27")
P_ORDER.insert(0, "return-routes-2026-27")
# ---- END round-64 return-routes-2026-27
# ---- BEGIN round-64 business-limits-meter
SLUGS.append("business-limits-meter")
P_ORDER.insert(0, "business-limits-meter")
# ---- END round-64 business-limits-meter
# ---- BEGIN round-64 appeal-deadline-and-fee-calculator
SLUGS.append("appeal-deadline-and-fee-calculator")
P_ORDER.insert(0, "appeal-deadline-and-fee-calculator")
# ---- END round-64 appeal-deadline-and-fee-calculator
# ---- BEGIN round-64 tax-time-limits-checker
SLUGS.append("tax-time-limits-checker")
P_ORDER.insert(0, "tax-time-limits-checker")
# ---- END round-64 tax-time-limits-checker

# The 20th calculator (the Hindi package's "hi-expansion calc21" block).
SLUGS.extend(["property-purchase-tds-calculator"])
P_ORDER.insert(0, "property-purchase-tds-calculator")
# ---- BEGIN round-64 reinvestment-deadline-tracker
SLUGS.append("reinvestment-deadline-tracker")
P_ORDER.insert(0, "reinvestment-deadline-tracker")
# ---- END round-64 reinvestment-deadline-tracker
# ---- BEGIN round-64 penalty-and-waiver-calculator
SLUGS.append("penalty-and-waiver-calculator")
P_ORDER.insert(0, "penalty-and-waiver-calculator")
# ---- END round-64 penalty-and-waiver-calculator
# ---- BEGIN round-64 tax-demand-interest-calculator
SLUGS.append("tax-demand-interest-calculator")
P_ORDER.insert(0, "tax-demand-interest-calculator")
# ---- END round-64 tax-demand-interest-calculator
# ---- BEGIN round-64 rent-arrears-calculator
SLUGS.append("rent-arrears-calculator")
P_ORDER.insert(0, "rent-arrears-calculator")
# ---- END round-64 rent-arrears-calculator
# ---- BEGIN round-64 business-asset-sale-calculator
SLUGS.append("business-asset-sale-calculator")
P_ORDER.insert(0, "business-asset-sale-calculator")
# ---- END round-64 business-asset-sale-calculator
# ---- BEGIN round-64 property-buyer-checklist
SLUGS.append("property-buyer-checklist")
P_ORDER.insert(0, "property-buyer-checklist")
# ---- END round-64 property-buyer-checklist
# ---- BEGIN round-64 defective-return-checker
SLUGS.append("defective-return-checker")
P_ORDER.insert(0, "defective-return-checker")
# ---- END round-64 defective-return-checker
# ---- BEGIN round-64 reit-invit-distribution-calculator
SLUGS.append("reit-invit-distribution-calculator")
P_ORDER.insert(0, "reit-invit-distribution-calculator")
# ---- END round-64 reit-invit-distribution-calculator
# ---- BEGIN round-64 lock-in-break-tax-checker
SLUGS.append("lock-in-break-tax-checker")
P_ORDER.insert(0, "lock-in-break-tax-checker")
# ---- END round-64 lock-in-break-tax-checker
# ---- BEGIN round-64 amt-calculator
SLUGS.append("amt-calculator")
P_ORDER.insert(0, "amt-calculator")
# ---- END round-64 amt-calculator
# ---- BEGIN round-64 compliance-penalty-finder
SLUGS.append("compliance-penalty-finder")
P_ORDER.insert(0, "compliance-penalty-finder")
# ---- END round-64 compliance-penalty-finder
# ---- BEGIN round-64 corporate-action-cost-calculator
SLUGS.append("corporate-action-cost-calculator")
P_ORDER.insert(0, "corporate-action-cost-calculator")
# ---- END round-64 corporate-action-cost-calculator
# ---- BEGIN round-64 bonus-dividend-stripping-checker
SLUGS.append("bonus-dividend-stripping-checker")
P_ORDER.insert(0, "bonus-dividend-stripping-checker")
# ---- END round-64 bonus-dividend-stripping-checker
# ---- BEGIN round-64 bond-debenture-tax-calculator
SLUGS.append("bond-debenture-tax-calculator")
P_ORDER.insert(0, "bond-debenture-tax-calculator")
# ---- END round-64 bond-debenture-tax-calculator
# ---- the payment steps (itax-advance.js)
P_ORDER.insert(0, "advance-tax-calculator")
P_ORDER.insert(0, "income-tax-calculator")  # round 116
CALC = {s: load(s) for s in SLUGS}
assert set(P_ORDER) <= set(SLUGS) and not [s for s in SLUGS if s not in P_ORDER and CALC[s].P]
PAGES = {s: CALC[s].PAGE for s in SLUGS}
SHORT, EMPTY = ui.SHORT, ui.EMPTY
# The words tools/i18n/site.py puts around a calculator page (sources_p takes {date}, the date the page was checked).
CHROME = dict(
    more="ਪੰਜਾਬੀ ਵਿੱਚ ਹੋਰ ਕੈਲਕੁਲੇਟਰ",
    tail="ਇਹ ਪੰਜਾਬੀ ਪੰਨਾ ਸੌਖਾ ਰੂਪ ਹੈ। ਹਿਸਾਬ ਉਹੀ ਹੈ ਜੋ ਅੰਗਰੇਜ਼ੀ ਪੰਨੇ 'ਤੇ ਹੁੰਦਾ ਹੈ, ਅਤੇ ਦੋਹਾਂ ਵਿੱਚ ਫ਼ਰਕ ਹੋਵੇ ਤਾਂ ਅੰਗਰੇਜ਼ੀ ਪੰਨੇ ਦੀ ਗੱਲ ਮੰਨੋ।",
    noscript="ਇਸ ਕੈਲਕੁਲੇਟਰ ਲਈ JavaScript ਚਾਹੀਦੀ ਹੈ।",
    sources="ਸਰੋਤ ਅਤੇ ਜਾਂਚ",
    sources_p="ਇਸ ਪੰਨੇ ਦੀਆਂ ਦਰਾਂ ਅਤੇ ਹੱਦਾਂ <b>{date}</b> ਨੂੰ ਇਨ੍ਹਾਂ ਸਰੋਤਾਂ ਨਾਲ ਮਿਲਾਈਆਂ ਗਈਆਂ ਸਨ (ਸਰੋਤਾਂ ਦੇ ਨਾਂ ਅੰਗਰੇਜ਼ੀ ਵਿੱਚ ਹਨ):",
    no_ca="ਕਿਸੇ ਚਾਰਟਰਡ ਅਕਾਊਂਟੈਂਟ ਨੇ ਇਸ ਦੀ ਸਮੀਖਿਆ ਨਹੀਂ ਕੀਤੀ।",
)



def _plain_p(ps):
    """Each pattern with a literal <em> in it, followed by a twin without the tags: "Copy result" and WhatsApp send the
    result text with its tags stripped (EM/EM2 patterns already match both)."""
    out = []
    for rx, tpl in ps:
        out.append((rx, tpl))
        if "<em>" in rx and "(<em>|)" not in rx:
            out.append((rx.replace("<em>", "").replace("</em>", ""), tpl.replace("<em>", "").replace("</em>", "")))
    return out


def _plain_e(e):
    """The same for whole texts: an entry with <em> gets a twin key and value without the tags."""
    out = dict(e)
    for k, v in e.items():
        if "<em>" in k:
            out.setdefault(k.replace("<em>", "").replace("</em>", ""), v.replace("<em>", "").replace("</em>", ""))
    return out


TABLE = engine.Table(e_parts=[_plain_e(ui.E)] + [_plain_e(CALC[s].E) for s in SLUGS],
                     w_parts=[words.W] + [CALC[s].W for s in SLUGS],
                     p_parts=[_plain_p(CALC[s].P) for s in P_ORDER] + [_plain_p(runtime.P)])
E, W, P = TABLE.E, TABLE.W, TABLE.P
tr, tr_html, table_json = TABLE.tr, TABLE.tr_html, TABLE.table_json


def alts(slug):
    """hreflang links between the English page and its Punjabi page (build.py now uses tools/i18n/site.py cluster())."""
    en, pa = f"{C.SITE}/{slug}/", f"{C.SITE}/pa/{slug}/"
    return (f'<link rel="alternate" hreflang="en-IN" href="{en}"><link rel="alternate" hreflang="pa" href="{pa}">'
            f'<link rel="alternate" hreflang="x-default" href="{en}">')


def switch_en(slug):
    """Was the link on an English page to its Punjabi twin; the language picker in the header (tools/i18n/picker.py)
    has it now, so this gives "" (build.py still calls it)."""
    return ""


def pa_date(d):
    "\"31 July 2027\" -> \"31 ਜੁਲਾਈ 2027\"."
    for en, pa in zip(MONTHS, MONTHS_PA):
        d = d.replace(en, pa)
    return d


def add_season(en, nobiz, biz):
    """The filing-season strip (build.py season_strip()): its English text, with the two due dates, gets a Punjabi entry."""
    TABLE.add(en, f"ਟੈਕਸ ਸਾਲ 2026-27 ਖ਼ਤਮ ਹੋ ਚੁੱਕਾ ਹੈ। ਇਹ ਕੈਲਕੁਲੇਟਰ 2026-27 ਦੇ ਨਿਯਮਾਂ 'ਤੇ ਚੱਲਦੇ ਹਨ — ਇਨ੍ਹਾਂ ਨਾਲ ਆਪਣੀ 2026-27 ਦੀ ਰਿਟਰਨ "
                  f"ਭਰੋ (ਆਖ਼ਰੀ ਤਾਰੀਖ਼ {pa_date(nobiz)}; ਕਾਰੋਬਾਰ ਜਾਂ ਪੇਸ਼ੇ ਦੀ ਆਮਦਨ ਹੋਵੇ ਅਤੇ ਆਡਿਟ (audit) ਜ਼ਰੂਰੀ ਨਾ ਹੋਵੇ ਤਾਂ {pa_date(biz)})। "
                  f"2027-28 ਦੀਆਂ ਦਰਾਂ ਅਜੇ ਨਹੀਂ ਜੋੜੀਆਂ ਗਈਆਂ।")
