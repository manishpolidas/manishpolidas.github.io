"""Tamil (ta): twenty calculator pages at ta/<slug>/, and the table static/i18n.js applies in the browser
(assets/i18n/ta.js). Built the same way as Hindi (tools/i18n/hi/), from the same English keys and regexes.

Layout: words.py (W, fragments), ui.py (E, whole texts shared by the pages), runtime.py (P, patterns shared by the
pages), calc/<slug>.py (each page's PAGE and its own E, W, P), CHROME (the words around a calculator page, which
tools/i18n/site.py builds), REVIEW.md (the checklist for a Tamil-speaking reviewer).

The table is merged by tools/i18n/engine.py: E = ui.E then each page's E in SLUGS order; W = words.W then each page's
W in SLUGS order; P = each page's P in P_ORDER, then runtime.P (a page's patterns before the shared catch-alls)."""
import re

from tools import i18n
from tools.i18n import engine
from tools.i18n.ta import runtime, ui, words
from tools.i18n.ta.calc import load
from tools.i18n.ta.words import MONTHS_TA
from tools.i18n.rx import MONTHS

ENABLED = True
STATUS = "draft"  # "draft": machine-assisted, not yet read by a Tamil-speaking reviewer (REVIEW.md); then "reviewed"
SCOPE = "calculators"  # the Tamil pages are these calculators only; guides and the rest of the site stay in English

LANG = i18n.get("ta")
LANG_NAME = LANG["native"]

# The same calculators, order and pattern order as Hindi (tools/i18n/hi/__init__.py).
SLUGS = ["old-vs-new", "income-tax-calculator", "hra-calculator", "in-hand-salary-calculator", "march-tax-saver",
         "advance-tax-calculator",
         "tds-rest-of-year-calculator", "tax-year-converter",
         "gratuity-calculator", "ppf-ssy-keep-alive-checker",
         "presumptive-tax-calculator", "senior-citizen-tax-calculator", "home-loan-tax-calculator",
         "share-capital-gains-calculator", "crypto-tax-calculator", "rental-income-tax-calculator",
         "swp-tax-calculator", "tds-late-interest-fee-calculator", "business-structure-tax-comparison",
         "property-purchase-tds-calculator"]
P_ORDER = ["property-purchase-tds-calculator", "swp-tax-calculator", "tds-late-interest-fee-calculator", "business-structure-tax-comparison",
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
    more="தமிழில் மேலும் கால்குலேட்டர்கள்",
    tail="இந்தத் தமிழ்ப் பக்கம் எளிய வடிவம். கணக்கீடு ஆங்கிலப் பக்கத்தில் உள்ளதே; இரண்டுக்கும் வேறுபாடு இருந்தால் ஆங்கிலப் பக்கமே சரியானது.",
    noscript="இந்தக் கால்குலேட்டருக்கு JavaScript தேவை.",
    sources="ஆதாரங்களும் சரிபார்ப்பும்",
    sources_p="இந்தப் பக்கத்தின் விகிதங்களும் வரம்புகளும் <b>{date}</b> அன்று இந்த ஆதாரங்களுடன் ஒப்பிடப்பட்டன (ஆதாரங்களின் பெயர்கள் ஆங்கிலத்தில்):",
    no_ca="எந்தப் பட்டயக் கணக்காளரும் இதை மதிப்பாய்வு செய்யவில்லை.",
)

_E_PARTS = [ui.E] + [CALC[s].E for s in SLUGS] + [runtime.E_SHARE]
_P_PARTS = [CALC[s].P for s in P_ORDER] + [runtime.P]


def _plain(parts_e, parts_p):
    """"Copy result" and the WhatsApp message carry a result's text with its tags stripped (tools.js T.strip): for each
    text and pattern written with <em> or <b> in it, the same without the tags (a pattern's stripped form goes right
    after it). Optional tag groups such as (<em>|) already match both."""
    tag = re.compile(r"</?(?:em|b)>")
    seen = set().union(*parts_e)
    extra = {}
    for d in parts_e:
        for k, v in d.items():
            k2 = tag.sub("", k)
            if k2 != k and k2 not in seen and k2 not in extra:
                extra[k2] = tag.sub("", v)
    out = []
    for p in parts_p:
        q = []
        for rx, tpl in p:
            q.append((rx, tpl))
            bare = rx.replace("(<em>|)", "").replace("(</em>|)", "")
            if tag.search(bare) and _words(tag.sub("", bare)) >= 12:
                q.append((tag.sub("", rx.replace("(<em>|)", "\0").replace("(</em>|)", "\1")).replace("\0", "(<em>|)").replace("\1", "(</em>|)"),
                          tag.sub("", tpl)))
        out.append(q)
    return parts_e + [extra], out


def _words(rx):
    """Letters a regex matches literally (outside groups and classes): a stripped pattern with few of them would be a
    catch-all, such as "^([^<]+) ([^<]+)$" from "^<b>([^<]+)</b> ([^<]+)$", and is not added."""
    while True:
        r = re.sub(r"\[[^\]]*\]|\([^()]*\)", "", rx)
        if r == rx:
            return len(re.findall(r"[A-Za-z]", re.sub(r"\\.", "", rx)))
        rx = r


_E_PARTS, _P_PARTS = _plain(_E_PARTS, _P_PARTS)
TABLE = engine.Table(e_parts=_E_PARTS, w_parts=[words.W] + [CALC[s].W for s in SLUGS], p_parts=_P_PARTS)
E, W, P = TABLE.E, TABLE.W, TABLE.P
tr, tr_html, table_json = TABLE.tr, TABLE.tr_html, TABLE.table_json


def ta_date(d):
    """"31 July 2027" -> "31 ஜூலை 2027"."""
    for en, ta in zip(MONTHS, MONTHS_TA):
        d = d.replace(en, ta)
    return d


def add_season(en, nobiz, biz):
    """The filing-season strip (build.py season_strip()): its English text, with the two due dates, gets a Tamil entry."""
    TABLE.add(en, f"வரி ஆண்டு 2026-27 முடிந்துவிட்டது. இந்தக் கால்குலேட்டர்கள் 2026-27 விதிகளில் இயங்குகின்றன — இவற்றைக் கொண்டு "
                  f"உங்கள் 2026-27 ரிட்டர்னைத் தாக்கல் செய்யுங்கள் (கடைசி தேதி {ta_date(nobiz)}; வணிகம் அல்லது தொழில் வருமானம் "
                  f"இருந்து தணிக்கை (audit) தேவையில்லை என்றால் {ta_date(biz)}). 2027-28 விகிதங்கள் இன்னும் சேர்க்கப்படவில்லை.")
