"""Sindhi (sd, written in Perso-Arabic script, tag sd-Arab, right to left): nineteen calculator pages at sd/<slug>/, and the
table static/i18n.js applies in the browser (assets/i18n/sd.js). Mirrors tools/i18n/hi/ (the reference package).

Layout: words.py (W, fragments), ui.py (E, whole texts shared by the pages), runtime.py (P, patterns shared by the
pages), calc/<slug>.py (each page's PAGE and its own E, W, P), CHROME (the words around a calculator page, which tools/i18n/site.py builds), REVIEW.md (the checklist
for a Sindhi-speaking reviewer).

The table is merged by tools/i18n/engine.py: E = ui.E then each page's E in SLUGS order; W = words.W then each page's
W in SLUGS order; P = each page's P in P_ORDER, then runtime.P (a page's patterns before the shared catch-alls)."""
import config as C
from tools import i18n
from tools.i18n import engine
from tools.i18n.sd import runtime, ui, words
from tools.i18n.sd.calc import load
from tools.i18n.sd.words import MONTHS_SD
from tools.i18n.rx import MONTHS

ENABLED = True
STATUS = "draft"  # "draft": machine-assisted, not yet read by a Sindhi-speaking reviewer (REVIEW.md); then "reviewed"
SCOPE = "calculators"  # the Sindhi pages are these calculators only; guides and the rest of the site stay in English

LANG = i18n.get("sd")
LANG_NAME = LANG["native"]

# The Sindhi calculators, in the order of their pages' "more calculators" list (the English slug each page mirrors;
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
    more="سنڌي ۾ ٻيا ڪيلڪيوليٽر",
    tail="هي سنڌي صفحو سادو روپ آهي. حساب اهو ئي آهي جيڪو انگريزي صفحي تي ٿئي ٿو، ۽ جيڪڏهن ٻنهي ۾ فرق هجي ته انگريزي صفحي جي ڳالهه مڃيو.",
    noscript="هن ڪيلڪيوليٽر لاءِ JavaScript گهرجي.",
    sources="ذريعا ۽ جانچ",
    sources_p="هن صفحي جون شرحون ۽ حدون <b>{date}</b> تي انهن ذريعن سان ملايون ويون هيون (ذريعن جا نالا انگريزي ۾ آهن):",
    no_ca="ڪنهن چارٽرڊ اڪائونٽنٽ ان جو جائزو نه ورتو آهي.",
)

TABLE = engine.Table(e_parts=[ui.E] + [CALC[s].E for s in SLUGS],
                     w_parts=[words.W] + [CALC[s].W for s in SLUGS],
                     p_parts=[CALC[s].P for s in P_ORDER] + [runtime.P])
E, W, P = TABLE.E, TABLE.W, TABLE.P
tr, tr_html, table_json = TABLE.tr, TABLE.tr_html, TABLE.table_json


def alts(slug):
    """hreflang links between the English page and its Sindhi page (build.py now uses tools/i18n/site.py cluster())."""
    en, sd = f"{C.SITE}/{slug}/", f"{C.SITE}/sd/{slug}/"
    return (f'<link rel="alternate" hreflang="en-IN" href="{en}"><link rel="alternate" hreflang="sd-Arab" href="{sd}">'
            f'<link rel="alternate" hreflang="x-default" href="{en}">')


def switch_en(slug):
    """Was the link on an English page to its Sindhi twin; the language picker in the header (tools/i18n/picker.py)
    has it now, so this gives "" (build.py still calls it)."""
    return ""


def sd_date(d):
    """"31 July 2027" -> "31 جولاءِ 2027"."""
    for en, sd in zip(MONTHS, MONTHS_SD):
        d = d.replace(en, sd)
    return d


def add_season(en, nobiz, biz):
    """The filing-season strip (build.py season_strip()): its English text, with the two due dates, gets a Sindhi entry."""
    TABLE.add(en, f"ٽيڪس سال 2026-27 ختم ٿي چڪو آهي. هي ڪيلڪيوليٽر 2026-27 جي ضابطن تي هلن ٿا — انهن سان پنهنجو 2026-27 جو ريٽرن "
                  f"ڀريو (آخري تاريخ {sd_date(nobiz)}؛ ڪاروبار يا پيشي جي آمدني هجي ۽ آڊٽ (audit) ضروري نه هجي ته {sd_date(biz)}). "
                  f"2027-28 جون شرحون اڃا شامل نه ڪيون ويون آهن.")
