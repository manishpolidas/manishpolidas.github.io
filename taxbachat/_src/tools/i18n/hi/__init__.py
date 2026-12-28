"""Hindi (hi): nineteen calculator pages at hi/<slug>/, and the table static/i18n.js applies in the browser
(assets/i18n/hi.js).

Layout: words.py (W, fragments), ui.py (E, whole texts shared by the pages), runtime.py (P, patterns shared by the
pages), calc/<slug>.py (each page's PAGE and its own E, W, P), CHROME (the words around a calculator page, which tools/i18n/site.py builds), REVIEW.md (the checklist
for a Hindi-speaking reviewer). tools/_hi_ui.py and tools/calc_hi.py re-export this package for older callers.

The table is merged by tools/i18n/engine.py: E = ui.E then each page's E in SLUGS order; W = words.W then each page's
W in SLUGS order; P = each page's P in P_ORDER, then runtime.P (a page's patterns before the shared catch-alls)."""
import config as C
from tools import i18n
from tools.i18n import engine
from tools.i18n.hi import runtime, ui, words
from tools.i18n.hi.calc import load
from tools.i18n.hi.words import MONTHS_HI
from tools.i18n.rx import MONTHS

ENABLED = True
STATUS = "draft"  # "draft": machine-assisted, not yet read by a Hindi-speaking reviewer (REVIEW.md); then "reviewed"
SCOPE = "calculators"  # the Hindi pages are these calculators only; guides and the rest of the site stay in English

LANG = i18n.get("hi")
LANG_NAME = LANG["native"]

# The Hindi calculators, in the order of their pages' "more calculators" list (the English slug each page mirrors;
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
# ---- BEGIN hi-expansion calc01
_C01 = ["salary-structure-optimiser", "pro-salary-restructuring", "regime-breakeven-finder", "professional-tax-planning",
        "bonus-tax-calculator", "salary-slip-decoder", "special-allowances-calculator",
        "salary-allowances-tax-free-calculator"]
SLUGS.extend(_C01)
P_ORDER[0:0] = _C01
# ---- END

# ---- BEGIN hi-expansion calc05
_CALC05 = ["which-itr-form", "itr-filing-guide", "form-16-reader", "tds-reconciliation", "ais-matcher",
           "documents-checklist", "must-i-file-itr-checker", "income-heads-finder"]
SLUGS.extend(_CALC05)
for _s in reversed(_CALC05):
    P_ORDER.insert(0, _s)
from tools.i18n.hi.breaks.sections import CODES as _C05_CODES  # section-number cells of sections/ (codes, not counted)
KEEP = tuple(globals().get("KEEP", ())) + _C05_CODES
# ---- END

# ---- BEGIN hi-expansion calc07
# Vehicle loans (EMI, eligibility, flat vs reducing, down payment, prepayment, balance transfer), the 2025-26 return
# routes, the revised return checker and the family return tracker. Their patterns go first in P_ORDER (later pages first).
_CALC07 = ["vehicle-loan-emi-calculator", "vehicle-loan-eligibility-calculator", "flat-vs-reducing-rate-calculator",
           "vehicle-down-payment-planner", "vehicle-loan-prepayment-calculator", "vehicle-loan-balance-transfer-calculator",
           "return-routes-2025-26", "revised-return-checker", "family-return-tracker"]
SLUGS.extend(_CALC07)
for _s in reversed(_CALC07):
    P_ORDER.insert(0, _s)
# ---- END

# ---- BEGIN hi-expansion calc03
SLUGS.extend(['two-employers-tax-calculator', 'employee-tax-briefing-pack', 'leave-encashment-calculator', 'full-and-final-settlement-calculator', 'salary-arrears-relief-calculator', 'rent-receipt-generator', 'pro-family-multi-year-plan', 'pro-other-income-plan', 'pro-investment-plan'])
P_ORDER[0:0] = ['two-employers-tax-calculator', 'employee-tax-briefing-pack', 'leave-encashment-calculator', 'full-and-final-settlement-calculator', 'salary-arrears-relief-calculator', 'rent-receipt-generator', 'pro-family-multi-year-plan', 'pro-other-income-plan', 'pro-investment-plan']
# ---- END hi-expansion calc03
# ---- BEGIN hi-expansion calc02
_CALC02 = ["salary-hike-calculator", "compare-job-offers", "first-job-tax-calculator", "relocation-allowance-calculator",
           "it-employee-tax-planner", "payroll-investment-declaration", "pro-monthly-tax-plan", "employer-perks-tax-checker",
           "bulk-tax-calculator"]
SLUGS.extend(_CALC02)
for _s in reversed(_CALC02):
    P_ORDER.insert(0, _s)
# ---- END

# ---- BEGIN hi-expansion calc21
SLUGS.extend(["property-purchase-tds-calculator"])
P_ORDER.insert(0, "property-purchase-tds-calculator")
# ---- END

# ---- BEGIN hi-expansion calc04
_C04 = ["pro-life-events-plan", "pro-retirement-plan", "pro-scenario-compare", "pro-plan-tracker",
        "company-car-perquisite-calculator", "employer-nps-calculator", "payslip-checker", "rent-to-parents-calculator",
        "epf-withdrawal-tax-calculator"]
SLUGS.extend(_C04)
P_ORDER[0:0] = _C04
# ---- END

# ---- BEGIN hi-expansion calc06
_CALC06 = ["pre-filing-checklist", "notice-explainer", "refund-estimator", "intimation-143-1-checker",
           "tax-notice-risk-checker", "late-filing-fee-calculator", "ca-handoff-pack", "old-to-new-form-finder",
           "updated-return-calculator"]
SLUGS.extend(_CALC06)
P_ORDER[0:0] = _CALC06
# ---- END hi-expansion calc06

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
    more="हिन्दी में और कैलकुलेटर",
    tail="यह हिन्दी पन्ना सरल रूप है। गणना वही है जो अंग्रेज़ी पन्ने पर होती है, और दोनों में फ़र्क़ हो तो अंग्रेज़ी पन्ने की बात मानें।",
    noscript="इस कैलकुलेटर के लिए JavaScript चाहिए।",
    sources="स्रोत और जाँच",
    sources_p="इस पन्ने की दरें और सीमाएँ <b>{date}</b> को इन स्रोतों से मिलाई गई थीं (स्रोतों के नाम अंग्रेज़ी में हैं):",
    no_ca="किसी चार्टर्ड अकाउंटेंट ने इसकी समीक्षा नहीं की है।",
)

TABLE = engine.Table(e_parts=[ui.E] + [CALC[s].E for s in SLUGS],
                     w_parts=[words.W] + [CALC[s].W for s in SLUGS],
                     p_parts=[CALC[s].P for s in P_ORDER] + [runtime.P])
E, W, P = TABLE.E, TABLE.W, TABLE.P
tr, tr_html, table_json = TABLE.tr, TABLE.tr_html, TABLE.table_json


def alts(slug):
    """hreflang links between the English page and its Hindi page (build.py now uses tools/i18n/site.py cluster())."""
    en, hi = f"{C.SITE}/{slug}/", f"{C.SITE}/hi/{slug}/"
    return (f'<link rel="alternate" hreflang="en-IN" href="{en}"><link rel="alternate" hreflang="hi" href="{hi}">'
            f'<link rel="alternate" hreflang="x-default" href="{en}">')


def switch_en(slug):
    """Was the link on an English page to its Hindi twin; the language picker in the header (tools/i18n/picker.py)
    has it now, so this gives "" (build.py still calls it)."""
    return ""


def hi_date(d):
    """"31 July 2027" -> "31 जुलाई 2027"."""
    for en, hi in zip(MONTHS, MONTHS_HI):
        d = d.replace(en, hi)
    return d


def add_season(en, nobiz, biz):
    """The filing-season strip (build.py season_strip()): its English text, with the two due dates, gets a Hindi entry."""
    TABLE.add(en, f"कर वर्ष 2026-27 ख़त्म हो चुका है। ये कैलकुलेटर 2026-27 के नियमों पर चलते हैं — इनसे अपना 2026-27 का रिटर्न "
                  f"भरें (अंतिम तारीख़ {hi_date(nobiz)}; कारोबार या पेशे की आय हो और ऑडिट (audit) ज़रूरी न हो तो {hi_date(biz)})। "
                  f"2027-28 की दरें अभी नहीं जोड़ी गई हैं।")
