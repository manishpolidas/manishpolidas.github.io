"""Gujarati (gu): twenty calculator pages at gu/<slug>/, and the table static/i18n.js applies in the browser
(assets/i18n/gu.js). Built the same way as Hindi (tools/i18n/hi/): words.py (W, fragments), ui.py (E, whole texts
shared by the pages), runtime.py (P, patterns shared by the pages), calc/<slug>.py (each page's PAGE and its own E, W,
P), CHROME (the words around a calculator page, which tools/i18n/site.py builds), REVIEW.md (the checklist for a
Gujarati-speaking reviewer). The English keys and regexes are the same as Hindi's; only the values differ.

The table is merged by tools/i18n/engine.py: E = ui.E then each page's E in SLUGS order; W = words.W then each page's
W in SLUGS order; P = each page's P in P_ORDER, then runtime.P (a page's patterns before the shared catch-alls)."""
from tools import i18n
from tools.i18n import engine
from tools.i18n.gu import runtime, ui, words
from tools.i18n.gu.calc import load
from tools.i18n.gu.words import MONTHS_GU
from tools.i18n.rx import MONTHS

ENABLED = True
STATUS = "draft"  # "draft": machine-assisted, not yet read by a Gujarati-speaking reviewer (REVIEW.md); then "reviewed"
SCOPE = "calculators"  # the Gujarati pages are these calculators only; guides and the rest of the site stay in English

LANG = i18n.get("gu")
LANG_NAME = LANG["native"]

# The same calculators, in the same order, as Hindi (tools/i18n/hi/__init__.py).
SLUGS = ["old-vs-new", "income-tax-calculator", "hra-calculator", "in-hand-salary-calculator", "march-tax-saver",
         "advance-tax-calculator",
         "tds-rest-of-year-calculator", "tax-year-converter",
         "gratuity-calculator", "ppf-ssy-keep-alive-checker",
         "presumptive-tax-calculator", "senior-citizen-tax-calculator", "home-loan-tax-calculator",
         "share-capital-gains-calculator", "crypto-tax-calculator", "rental-income-tax-calculator",
         "swp-tax-calculator", "tds-late-interest-fee-calculator", "business-structure-tax-comparison"]
# The order the pages' own P lists go in (as Hindi): the pages added later first.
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
SLUGS.append("property-purchase-tds-calculator")   # as Hindi (hi-expansion calc21)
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
    more="ગુજરાતીમાં બીજા કેલ્ક્યુલેટર",
    tail="આ ગુજરાતી પેજ સરળ રૂપ છે. ગણતરી એ જ છે જે અંગ્રેજી પેજ પર થાય છે, અને બંનેમાં ફરક હોય તો અંગ્રેજી પેજની વાત માનો.",
    noscript="આ કેલ્ક્યુલેટર માટે JavaScript જોઈએ.",
    sources="સ્રોત અને ચકાસણી",
    sources_p="આ પેજના દર અને મર્યાદાઓ <b>{date}</b>ના રોજ આ સ્રોતો સાથે મેળવ્યાં હતાં (સ્રોતોનાં નામ અંગ્રેજીમાં છે):",
    no_ca="કોઈ ચાર્ટર્ડ એકાઉન્ટન્ટે આની સમીક્ષા કરી નથી.",
)

TABLE = engine.Table(e_parts=[ui.E] + [CALC[s].E for s in SLUGS],
                     w_parts=[words.W] + [CALC[s].W for s in SLUGS],
                     p_parts=[CALC[s].P for s in P_ORDER] + [runtime.P])
# "Copy result" and the WhatsApp message carry the verdict with its tags stripped (static/tools.js T.strip), so each
# entry with <em> also gets a version without it, next to the original (before the catch-alls).
def _untag(s):
    return s.replace("<em>", "").replace("</em>", "")


for _k, _v in list(TABLE.E.items()):
    if "<em>" in _k and _untag(_k) not in TABLE.E:
        TABLE.E[_untag(_k)] = _untag(_v)
_P = []
for _rx, _t in TABLE.P:
    _P.append((_rx, _t))
    if "<em>" in _rx and "</em>" in _rx and "(<em>|)" not in _rx:
        _P.append((_untag(_rx), _untag(_t)))
TABLE.P[:] = _P
TABLE.clear()
E, W, P = TABLE.E, TABLE.W, TABLE.P
tr, tr_html, table_json = TABLE.tr, TABLE.tr_html, TABLE.table_json


def gu_date(d):
    """"31 July 2027" -> "31 જુલાઈ 2027"."""
    for en, gu in zip(MONTHS, MONTHS_GU):
        d = d.replace(en, gu)
    return d


def add_season(en, nobiz, biz):
    """The filing-season strip (build.py season_strip()): its English text, with the two due dates, gets a Gujarati entry."""
    TABLE.add(en, f"ટેક્સ વર્ષ 2026-27 પૂરું થઈ ગયું છે. આ કેલ્ક્યુલેટર 2026-27ના નિયમો પર ચાલે છે — તેનાથી તમારું 2026-27નું રિટર્ન "
                  f"ભરો (છેલ્લી તારીખ {gu_date(nobiz)}; ધંધા કે વ્યવસાયની આવક હોય અને ઑડિટ (audit) જરૂરી ન હોય તો {gu_date(biz)}). "
                  f"2027-28ના દર હજી ઉમેર્યા નથી.")
