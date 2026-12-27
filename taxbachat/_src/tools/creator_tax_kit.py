"""Creator tax kit: a guided page for YouTubers, Instagram creators, bloggers and streamers. Ad revenue from abroad
(AdSense and platform payouts), brand deals, free products kept (barter), affiliate commission, equipment and running
costs, and GST on clients abroad, ending in "your position and what to file" with links to the existing calculators.
English only (owner, 26 Dec 2026). Script: static/t/creator-kit.js. Tests: tests/creator_tax_kit.json.

Engines reused: TB.tax.compute (both regimes), TB.auditRule (audit-rule.js) for the section 58(2) Sl. No. 1 profit,
TB.biz.advance (biz-common.js) for the instalments, TB.gstb.regLimit (gstb-lib.js) for the GST registration limit.
Figures passed from the site's own data: the TDS rate and yearly limit on a business benefit (tools/tds_tcs.py row
"benefit"), and depreciation rates and the half-rate rule (tools/business_capex.py BLOCKS and RULE).

Read on 2026-12-26 in the local Gazette text of the Income-tax Act, 2025 (each confirmed there):
  - section 26(2)(f) (Gazette page 49): business income includes "the value of any benefit or perquisite arising from
    business or the exercise of a profession, whether— (i) convertible into money or not; or (ii) in cash or in kind".
  - section 393(1) Table Sl. No. 8(iv) (Gazette page 403; old 194R): "Any benefit or perquisite, whether convertible into
    money or not, arising from business or the exercise of a profession of any resident"; Note 2: "before providing such
    benefit or perquisite ... the person responsible for providing such benefit or perquisite shall ensure that tax has
    been deducted". The Finance Act, 2026 (sections 84 and 85) does not change Sl. No. 8(iv).
  - section 34(1) (Gazette page 58; old 37): expenditure "laid out or expended wholly and exclusively for the purposes
    of the business or profession shall be allowed", not capital or personal.
  - section 33(1) and (4) (Gazette pages 55 to 56; old 32): depreciation; "restricted to 50% of the prescribed rate" for
    an asset acquired in the year and "put to use ... for less than one hundred and eighty days".
  - section 58(2) Table Sl. No. 1 (Gazette page 89; old 44AD): "6% of total turnover or gross receipts which is received
    by specified banking or online mode ... (ii) 8%" of the rest; 58(11)(a) (page 91): an "eligible assessee" is a
    resident who "(iv) does not earn any income in the nature of commission or brokerage; (v) does not carry on any
    agency business". Finance Act, 2026 section 40 omits only 58(11)(a)(i).
  - section 62(4) (Gazette page 97): the specified professions list (content creation is not named; (b) "any other
    profession, as may be notified by the Board").
  - section 6(2) (Gazette page 25): residence (182 days, or 60 days with 365 in the four years before).
  - section 159 and 160 (Gazette pages 187 and 189; old 90 and 91): relief for tax paid abroad.
  - section 408 (Gazette page 434): advance tax instalments; 408(2) all by 15 March under section 58(2) Sl. No. 1 or 3.
  - Income-tax Rules, 2026, rule 76: foreign tax credit, with Form No. 44 (old Form 67).
Not confirmed, hedged on the page: whether affiliate income is "commission" under 58(11)(a)(iv) (if it is, the 6%
scheme is closed for the whole business); whether products returned after use are a benefit at all (old-law guidance
only); whether content creation is a notified profession (so the 50% scheme is not computed); whether AdSense and
foreign brand work meet the IGST Act export conditions; the value of barter (taken at the figure the user types; counted
as a non-bank receipt at 8%); the foreign tax credit (an estimate capped at the Indian tax on that share of income).
"""

from tools.business_capex import BLOCKS, RULE
from tools.gst_basics import GROUPS, S_22, S_GUIDE
from tools.tds_tcs import _rows

VERIFIED = "2026-12-26"
SLUG = "creator-tax-kit"

_BEN = next(r for r in _rows() if r["id"] == "benefit")
_BLK = {b["k"]: b for b in BLOCKS}
EQUIP = [dict(k=k, rate=_BLK[k]["rate"], name=n) for k, n in
         (("comp40", "Computers, laptops, editing software"), ("pm15", "Cameras, lights, microphones and other gear"),
          ("furn10", "Furniture and studio fittings"))]

ACT = ("Income-tax Act, 2025: section 6(2), Gazette page 25; 26(2)(f), page 49; 33(1) and (4), pages 55 to 56; 34(1), "
       "page 58; 58(2) Table Sl. No. 1 and 58(11)(a), pages 89 to 91; 62(4), page 97; 159 and 160, pages 187 and 189; "
       "393(1) Table Sl. No. 8(iv) and Note 2, page 403; 408, page 434 (e-Gazette)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026: section 40 (section 58: omits 58(11)(a)(i) only); sections 84 and 85 (section 393: Sl. No. "
      "8(iv) not changed)", "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
RULES = ("Income-tax Rules, 2026: rule 25 and Appendix I (depreciation rates); rule 76 and Form No. 44 (foreign tax "
         "credit) (PDF, e-filing portal)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")

CSS = ".ctk-l{margin:6px 0;padding-inline-start:22px}.ctk-l li{margin:5px 0}"


def tools(ui):
    fs, seg, sel, fld, opt, chk = ui.fs, ui.seg, ui.sel, ui.fld, ui.opt, ui.chk
    states = [("", "Pick your state")] + sorted(ui.C.STATES.items(), key=lambda x: x[1])
    form = ('<div class="ctk">'
            + fs("1. You",
                 seg("res", "Residence for tax", [("res", "Resident"), ("nr", "Non-resident")],
                     "Resident: in India 182 days or more in the year, or 60 days with 365 in the four years before "
                     "(section 6(2))", p="res")
                 + fld("age", "Age on 31 March 2027", "Blank counts as under 60", "25", p="age")
                 + fld("sal", "Salary", "Gross, for the year, if you also have a job", p="salary")
                 + fld("oth", "Other income", "Interest and the like, outside your channel"))
            + fs("2. What came in, April 2026 to March 2027",
                 fld("ads", "Ad revenue and payouts from abroad", "AdSense, YouTube, Meta and other platforms paying "
                     "from abroad, in rupees as credited", "6,00,000")
                 + fld("fwt", "Foreign tax withheld on it", "For example US tax the platform held back; blank if none")
                 + fld("brand", "Paid brand deals from Indian brands", "Fees received, before TDS")
                 + fld("brandab", "Paid brand deals from brands abroad")
                 + fld("barter", "Free products, trips and services you kept", "Their value; leave out what you "
                       "returned after the shoot")
                 + fld("aff", "Affiliate income", "Amazon, Flipkart and other affiliate links, app referrals")
                 + fld("cash", "Of all that, received in cash", "Cash, and cheques that are not account payee")
                 + fld("tds", "TDS on all of it", "From your AIS or Form 26AS: brands' TDS on fees and on free products"))
            + fs("3. What you spent",
                 fld("eq", "Equipment bought this year", "Cost, before any GST credit you take")
                 + sel("eqk", "What kind", [(e["k"], e["name"]) for e in EQUIP], pick="comp40")
                 + seg("eqh", "Put to use", [("full", "180 days or more this year"), ("half", "Less than 180 days")],
                       "Bought after early October: less than 180 days, half the rate (section 33(4))")
                 + fld("eqold", "Equipment from earlier years", "Its written down value on 1 April 2026, same kind")
                 + fld("run", "Running costs", "Editors and freelancers you pay, software, internet, travel for "
                       "shoots, studio rent: the business share only"))
            + fs("4. GST",
                 chk("gstreg", "I am registered for GST")
                 + sel("state", "Your state or union territory", states, "For the registration limit", p="state"))
            + "</div>")
    return [dict(
        slug=SLUG,
        group="business", also=["filing"], order=45, who=["biz"],
        name="Creator tax kit",
        blurb="For YouTubers and influencers: ad revenue from abroad, brand deals, free products, affiliate income and "
              "gear, ending in your tax, the presumptive option, GST and what to file.",
        keywords=["youtuber tax", "influencer tax", "creator tax india", "adsense income tax", "brand barter tax",
                  "194r influencer", "free products tax", "affiliate income tax", "instagram income tax",
                  "content creator itr", "youtube gst export", "firc adsense"],
        h1="Creator tax kit: YouTube, Instagram and brand deals",
        title=f"Creator tax kit for YouTubers and influencers, FY {ui.TAX_YEAR}",
        desc=f"Creator tax kit for FY {ui.TAX_YEAR}: AdSense from abroad, brand deals, free products (old 194R), "
             "affiliate income and gear, with your tax, GST and what to file.",
        lede="For YouTubers, Instagram creators, bloggers and streamers. Walk through what came in and what you spent: "
             "the kit works out your profit two ways, the tax, TDS and foreign tax credit, advance tax, GST, and ends "
             "with your position and what to file, with links to the calculator for each step.",
        form=form,
        script="t/creator-kit.js",
        scripts=("t/biz-common.js", "t/audit-rule.js", "t/gstb-lib.js"),
        layout="stack",
        data=dict(groups=GROUPS, fy=ui.TAX_YEAR, equip=EQUIP, half=RULE["halfPct"],
                  ben=dict(rate=_BEN["rate"], thr=_BEN["thr"], sec=_BEN["n25"], old=_BEN["old"])),
        example={"res": "res", "ads": "600000", "brand": "400000", "tds": "40000", "barter": "60000", "aff": "50000",
                 "eq": "150000", "eqk": "comp40", "run": "120000"},
        empty="Enter what your channel earned to see your position.",
        out_title=f"Your creator tax position, tax year {ui.TAX_YEAR}",
        related=["business-expenses", "presumptive-tax-for-small-business", "export-services-under-lut",
                 "gst-registration-threshold", "advance-tax"],
        next=[("freelancer-tax-set-aside", "Keep a set-aside ledger for each payment", "en"),
              ("foreign-tax-credit-calculator", "Foreign tax credit calculator"),
              ("gst-registration-checker", "Do you need GST registration?"),
              ("which-itr-form", "Which ITR form?"),
              ("freelancer-invoice-maker", "Make an invoice with GST and TDS", "en"),  # round-68 freelancer-invoice-maker
              ("royalty-deduction-calculator", "Book or patent royalty? The deduction up to ₹3 lakh", "en"),  # round-70 royalty-deduction-calculator
              ("shop-price-margin-calculator", "Selling your own products? Set the price", "en")],  # round-84 shop-price-margin-calculator
        assume="Information, not advice. Ad revenue and brand fees are taken as business income, at the rupee amounts "
               "credited. Free products are counted at the value you type. Depreciation is on one kind of equipment at "
               "its Appendix I rate. The foreign tax credit is an estimate. The regime that costs less is shown.",
        css=CSS,
        sections=[
            ("What each part means", ui.table(["What", "How it is taxed", "Where"], [
                ["Ad revenue from abroad", "Business income of a resident, wherever paid. Keep the bank's inward "
                 "remittance advice (FIRC or FIRA) as proof of the foreign money", "Sections 26 and 6 of the "
                 "Income-tax Act, 2025"],
                ["Free products and trips", "The value of a benefit from your business is income, in kind or not; a "
                 "brand giving one worth more than the yearly limit must see TDS paid first",
                 "Section 26(2)(f); section 393(1) Table Sl. No. 8(iv) and Note 2 (old 194R)"],
                ["Affiliate income", "Business income. If it is commission, the 6% presumptive scheme is not open",
                 "Section 58(11)(a)(iv)"],
                ["Gear", "Depreciation, at half the rate if used under 180 days in the year of purchase",
                 "Section 33(1) and (4); rule 25, Appendix I"],
                ["Running costs", "Allowed if spent wholly and exclusively for the channel", "Section 34(1) (old 37)"],
                ["Tax withheld abroad", "Credit against Indian tax, claimed with Form No. 44 by the return's due date",
                 "Sections 159 and 160; rule 76"],
            ])),
            ("The presumptive option", "<p>Section 58(2) Table Sl. No. 1 (old 44AD) lets an eligible resident declare 6% "
             "of receipts by bank or online, and 8% of the rest, as profit, with no books. The kit shows it beside your "
             "actual profit. Two cautions: section 58(11)(a)(iv) shuts the scheme to anyone who earns income in the "
             "nature of commission, which affiliate income may be read as; and content creation is not on the section "
             "62(4) list of professions, so the 50% scheme (old 44ADA) is open only if the Board notifies it, which "
             "this page has not seen.</p>"),
            ("GST for creators", ui.bullets([
                "Brand deals, ad revenue and paid promotions count toward the GST registration limit, including money "
                "from abroad.",
                "Once registered, a service to a client abroad paid in foreign exchange can be an export, made under a "
                "letter of undertaking (LUT) with no GST, if it meets the conditions in the IGST Act. Whether ad revenue "
                "from a platform meets them has been argued both ways: check with a GST practitioner.",
                "Barter is a supply too: GST may be due on the value of the promotion you give in return.",
            ])),
            ("Questions", ui.faq([
                ("I returned the product after the shoot. Is it income?", "Guidance under the old law said a product "
                 "returned after use was not a benefit. This page has not seen the same said for the 2025 Act; keep the "
                 "return note from the brand."),
                ("The brand says it paid TDS on my free products. Do I get it?", "Yes, it shows in your AIS and Form "
                 "26AS against your PAN, and you claim it in your return. Include the value in your income."),
                ("I am a student with no other income. Do I still file?", "If your income is above the basic exemption, "
                 "or you want a refund of TDS, file. Business income needs ITR-3, or ITR-4 for the presumptive scheme "
                 "if you qualify: see " + ui.tool("which-itr-form", "which ITR form") + "."),
                ("Is my data sent anywhere?", "No. The sums run in your browser and nothing is uploaded."),
            ])),
        ],
        sources=[ACT, FA, RULES, S_22, S_GUIDE],
        verified=VERIFIED,
    )]
