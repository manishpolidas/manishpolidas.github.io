"""Kashmiri (ks, tag ks-Arab, Perso-Arabic script, right to left): nineteen calculator pages at ks/<slug>/, and the
table static/i18n.js applies in the browser (assets/i18n/ks.js). Built on the layout of tools/i18n/hi/.

Layout: words.py (W, fragments), ui.py (E, whole texts shared by the pages), runtime.py (P, patterns shared by the
pages), calc/<slug>.py (each page's PAGE and its own E, W, P), CHROME (the words around a calculator page, which
tools/i18n/site.py builds), REVIEW.md (the checklist for a Kashmiri-speaking reviewer).

The English keys and regexes are the same as Hindi's (the English the calculators write is the same for every
language); only the values and templates are Kashmiri. Figures stay in Latin digits with Indian grouping.

The table is merged by tools/i18n/engine.py: E = ui.E then each page's E in SLUGS order; W = words.W then each page's
W in SLUGS order; P = each page's P in P_ORDER, then runtime.P (a page's patterns before the shared catch-alls)."""
from tools import i18n
from tools.i18n import engine
from tools.i18n.ks import runtime, ui, words
from tools.i18n.ks.calc import load
from tools.i18n.ks.words import MONTHS_KS
from tools.i18n.rx import MONTHS

ENABLED = True
STATUS = "draft"  # "draft": machine-assisted, not yet read by a Kashmiri-speaking reviewer (REVIEW.md); then "reviewed"
SCOPE = "calculators"  # the Kashmiri pages are these calculators only; guides and the rest of the site stay in English

LANG = i18n.get("ks")
LANG_NAME = LANG["native"]

# The Kashmiri calculators, in the order of their pages' "more calculators" list (the English slug each page mirrors;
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
    more="کٲشرِس منٛز باقی کیلکولیٹر",
    tail="یہِ کٲشُر صفحہٕ چھُ سادٕ صورت۔ حساب چھُ سُے یُس انگریزی صفحس پؠٹھ چھُ، تہٕ اگر دۄشوٕنی منٛز فرق آسہِ تیٚلہِ مانِو انگریزی صفحُک کتھ۔",
    noscript="یتھ کیلکولیٹرس چھُ JavaScript ضروری۔",
    sources="ذٔریعہٕ تہٕ جانٛچ",
    sources_p="یتھ صفحُک شرحہٕ تہٕ حد آیہٕ <b>{date}</b> یِمن ذٔریعن سٟتۍ مِلاونہٕ (ذٔریعن ہٕنٛد ناو چھِ انگریزی منٛز):",
    no_ca="کُنہِ تہِ چارٹرڈ اکاؤنٹنٹن چھُنہٕ یہِ جانٛچمُت۔",
)

TABLE = engine.Table(e_parts=[ui.E] + [CALC[s].E for s in SLUGS],
                     w_parts=[words.W] + [CALC[s].W for s in SLUGS],
                     p_parts=[CALC[s].P for s in P_ORDER] + [runtime.P])
E, W, P = TABLE.E, TABLE.W, TABLE.P
tr, tr_html, table_json = TABLE.tr, TABLE.tr_html, TABLE.table_json


def ks_date(d):
    """"31 July 2027" -> "31 جوٗلایی 2027"."""
    for en, ks in zip(MONTHS, MONTHS_KS):
        d = d.replace(en, ks)
    return d


def add_season(en, nobiz, biz):
    """The filing-season strip (build.py season_strip()): its English text, with the two due dates, gets a Kashmiri entry."""
    TABLE.add(en, f"ٹیکس ؤری 2026-27 گوٚو ختم۔ یِم کیلکولیٹر چلان 2026-27 کِس قانونس پؠٹھ — یِمن سٟتۍ بَرِو پنُن 2026-27 ہُنٛد رِٹَرن (آخری تٲریخ {ks_date(nobiz)}؛ اگر کاروبار یا پیشہٕ چہِ آمدنی آسہِ تہٕ آڈٹ (audit) ضروری آسہِ نہٕ تیٚلہِ {ks_date(biz)})۔ 2027-28 ہٕنٛد شرحہٕ چھِ نہٕ وُنہِ ژٕھنہٕ آمٕژ۔")
