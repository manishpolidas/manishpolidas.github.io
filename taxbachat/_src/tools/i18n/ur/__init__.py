"""Urdu (ur): nineteen calculator pages at ur/<slug>/, and the table static/i18n.js applies in the browser
(assets/i18n/ur.js). Written right to left in Perso-Arabic (Nastaliq) script; figures stay in Latin digits.

Layout: words.py (W, fragments), ui.py (E, whole texts shared by the pages), runtime.py (P, patterns shared by the
pages), calc/<slug>.py (each page's PAGE and its own E, W, P), CHROME (the words around a calculator page, which tools/i18n/site.py builds), REVIEW.md (the checklist
for an Urdu-speaking reviewer). Modelled line for line on tools/i18n/hi/.

The table is merged by tools/i18n/engine.py: E = ui.E then each page's E in SLUGS order; W = words.W then each page's
W in SLUGS order; P = each page's P in P_ORDER, then runtime.P (a page's patterns before the shared catch-alls)."""
import re

import config as C
from tools import i18n
from tools.i18n import engine
from tools.i18n.ur import runtime, ui, words
from tools.i18n.ur.calc import load
from tools.i18n.ur.words import MONTHS_UR
from tools.i18n.rx import MONTHS

ENABLED = True
STATUS = "draft"  # "draft": machine-assisted, not yet read by an Urdu-speaking reviewer (REVIEW.md); then "reviewed"
SCOPE = "calculators"  # the Urdu pages are these calculators only; guides and the rest of the site stay in English

LANG = i18n.get("ur")
LANG_NAME = LANG["native"]

# The Urdu calculators, in the order of their pages' "more calculators" list (the English slug each page mirrors;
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

# The calculator Hindi added later (tools/i18n/hi/__init__.py "hi-expansion calc21").
SLUGS.append("property-purchase-tds-calculator")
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
    more="اردو میں مزید کیلکولیٹر",
    tail="یہ اردو صفحہ آسان صورت ہے۔ حساب وہی ہے جو انگریزی صفحے پر ہوتا ہے، اور دونوں میں فرق ہو تو انگریزی صفحے کی بات مانیں۔",
    noscript="اس کیلکولیٹر کے لیے JavaScript ضروری ہے۔",
    sources="ذرائع اور جانچ",
    sources_p="اس صفحے کی شرحیں اور حدیں <b>{date}</b> کو ان ذرائع سے ملائی گئی تھیں (ذرائع کے نام انگریزی میں ہیں):",
    no_ca="کسی چارٹرڈ اکاؤنٹنٹ نے اس کا جائزہ نہیں لیا ہے۔",
)

TABLE = engine.Table(e_parts=[ui.E] + [CALC[s].E for s in SLUGS],
                     w_parts=[words.W] + [CALC[s].W for s in SLUGS],
                     p_parts=[CALC[s].P for s in P_ORDER] + [runtime.P])
# "Copy result" and the WhatsApp message carry the verdict with its tags stripped (static/tools.js T.strip), so each
# entry with <em> also gets a version without it, next to the original (before the catch-alls), as tools/i18n/gu does.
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
# Right to left: in Arabic-script text the browser treats Latin digits as Arabic numbers (Unicode bidi rule W2), so
# "₹1,50,800" showed as "1,50,800₹" and "2026-27" as "27-2026". A left-to-right mark (U+200E, invisible) before each
# amount or number keeps it reading left to right; figures themselves are unchanged.
_LRM = "\u200e"
_NUM = re.compile(r"(?<![\w,.\u200e₹$/#:=&;-])(?=−?₹\d|\d)")


def _ltr(s):
    """s with an LRM before each amount or number outside HTML tags and {slots}."""
    return "".join(x if x.startswith("<") or x.startswith("{") else _NUM.sub(_LRM, x)
                   for x in re.split(r"(<[^>]*>|\{[^}]*\})", s))


def _groups(rx):
    """The text each capturing group of rx starts with, in order."""
    out, i = [], 0
    while i < len(rx):
        c = rx[i]
        if c == "\\":
            i += 2
            continue
        if c == "(" and rx[i + 1:i + 2] != "?":
            out.append(rx[i + 1:i + 6])
        i += 1
    return out


def _ltr_tpl(rx, t):
    """A P template with an LRM before each $n whose group captures an amount or number. A template with no Urdu
    letter ("$1 $2", "$1: $2") is left alone: it passes pieces through, and the runtime treats an unchanged result as
    "no entry" (so Copy result then translates the label of the line)."""
    if not re.search("[\u0600-\u06ff]", t):
        return t
    g = _groups(rx)
    t = re.sub("[\ue000-\ue009]", lambda m: "$" + str(ord(m.group(0)) - 0xE000),
               _ltr(re.sub(r"\$(\d)", lambda m: chr(0xE000 + int(m.group(1))), t)))
    return re.sub(r"(?<![\u200e₹\w.,-])\$(\d)", lambda m: (_LRM if int(m.group(1)) <= len(g) and re.match(r"(−\?)?₹|\\d|\[\\d|\\S|\d", g[int(m.group(1)) - 1]) and not g[int(m.group(1)) - 1].startswith("\\d{1,") else "") + m.group(0), t)


for _k in list(TABLE.E):
    TABLE.E[_k] = _ltr(TABLE.E[_k])
TABLE.P[:] = [(_rx, _ltr_tpl(_rx, _t)) for _rx, _t in TABLE.P]
TABLE.clear()


def _page(x):
    if isinstance(x, str):
        return _ltr(x)
    if isinstance(x, (list, tuple)):
        return type(x)(_page(y) for y in x)
    if isinstance(x, dict):
        return {k: (v if k in ("title",) else _page(v)) for k, v in x.items()}
    return x


PAGES = {s: _page(p) for s, p in PAGES.items()}
E, W, P = TABLE.E, TABLE.W, TABLE.P
tr, tr_html, table_json = TABLE.tr, TABLE.tr_html, TABLE.table_json


def alts(slug):
    """hreflang links between the English page and its Urdu page (build.py now uses tools/i18n/site.py cluster())."""
    en, ur = f"{C.SITE}/{slug}/", f"{C.SITE}/ur/{slug}/"
    return (f'<link rel="alternate" hreflang="en-IN" href="{en}"><link rel="alternate" hreflang="ur" href="{ur}">'
            f'<link rel="alternate" hreflang="x-default" href="{en}">')


def switch_en(slug):
    """Was the link on an English page to its Urdu twin; the language picker in the header (tools/i18n/picker.py)
    has it now, so this gives "" (build.py still calls it)."""
    return ""


def ur_date(d):
    """"31 July 2027" -> "31 جولائی 2027"."""
    for en, hi in zip(MONTHS, MONTHS_UR):
        d = d.replace(en, hi)
    return d


def add_season(en, nobiz, biz):
    """The filing-season strip (build.py season_strip()): its English text, with the two due dates, gets a Urdu entry."""
    TABLE.add(en, f"ٹیکس سال 2026-27 ختم ہو چکا ہے۔ یہ کیلکولیٹر 2026-27 کے قواعد پر چلتے ہیں — ان سے اپنا 2026-27 کا ریٹرن "
                  f"بھریں (آخری تاریخ {ur_date(nobiz)}؛ کاروبار یا پیشے کی آمدنی ہو اور آڈٹ (audit) ضروری نہ ہو تو {ur_date(biz)})۔ "
                  f"2027-28 کی شرحیں ابھی شامل نہیں کی گئیں۔")
