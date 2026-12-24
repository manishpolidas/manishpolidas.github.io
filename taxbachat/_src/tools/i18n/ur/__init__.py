"""Urdu (ur): nineteen calculator pages at ur/<slug>/, and the table static/i18n.js applies in the browser
(assets/i18n/ur.js). Written right to left in Perso-Arabic (Nastaliq) script; figures stay in Latin digits.

Layout: words.py (W, fragments), ui.py (E, whole texts shared by the pages), runtime.py (P, patterns shared by the
pages), calc/<slug>.py (each page's PAGE and its own E, W, P), CHROME (the words around a calculator page, which tools/i18n/site.py builds), REVIEW.md (the checklist
for an Urdu-speaking reviewer). Modelled line for line on tools/i18n/hi/.

The table is merged by tools/i18n/engine.py: E = ui.E then each page's E in SLUGS order; W = words.W then each page's
W in SLUGS order; P = each page's P in P_ORDER, then runtime.P (a page's patterns before the shared catch-alls)."""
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
