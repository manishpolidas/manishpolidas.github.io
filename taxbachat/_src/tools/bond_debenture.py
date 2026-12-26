"""Bond and debenture tax calculator: a listed or unlisted bond or debenture, a market-linked debenture or a zero-coupon
bond sold, redeemed early or held to maturity; whether the gain is short-term or long-term, the tax on the gain and on
the year's interest in each regime, and the TDS on the interest. Script: static/t/bond-tax.js. See _src/TOOLS.md.

Read on 2026-12-26 in the Gazette text of the Income-tax Act, 2025 (Gazette of India, 21 August 2025):
- section 2(101)(a) and (b), Gazette page twenty: a capital asset is short-term if "held by an assessee for not more than
  twenty-four months immediately preceding the date of its transfer"; for a "(i) security listed in a recognised stock
  exchange in India; ... (iv) zero-coupon bond", "twelve months" is substituted;
- section 2(109)(e), Gazette page 23: "transfer" includes "the maturity or redemption of a zero coupon bond";
- section 2(112), Gazette page 23: a "zero coupon bond" is one issued by an infrastructure capital company or fund,
  infrastructure debt fund, public sector company or scheduled bank on or after 1 June 2005, with no payment or
  benefit before maturity, and "which the Central Government may, by notification, specify";
- section 76(1) and (2), Gazette pages 123 to 124: "Irrespective of anything contained in section 2(101) or section
  72, the gains on the transfer or redemption or maturity" of "(a) a unit of a Specified Mutual Fund acquired on or
  after the 1st April, 2023 or a Market Linked Debenture; or (b) an unlisted bond or an unlisted debenture which is
  transferred or redeemed or matures on or after the 23rd July, 2024" "shall be treated as short-term capital gains";
  76(3): gain = full value of consideration less cost of acquisition less expenditure on the transfer; 76(5)(a)
  defines a Market Linked Debenture;
- section 72(1) and (2), Gazette page 117: gain = consideration less transfer expenses and cost; indexed cost is
  substituted only "for the purposes of item B of the formula in section 197(3)" (land or building bought before
  23 July 2024, resident individual or HUF, page 221), so a bond or debenture gets no indexation;
- section 197(1), Gazette page 221: long-term capital gains are taxed "at the rate of 12.5%"; 197(2): for a resident
  individual or HUF the unused basic exemption comes off them first;
- sections 108(2) and 111, Gazette pages 147 to 148: a short-term capital loss is set off against any capital gain, a
  long-term loss only against long-term gains; what is left is carried forward "for not more than eight tax years";
- section 393(1), Table, Sl. No. 5(i), Gazette page 400: "Any income by way of Interest on securities", payer "Any
  person", "Rate: Rates in force", "Threshold limit: ₹ 10,000";
- section 397(2)(b)(i), Gazette page 420: without a valid PAN, tax is deducted at the higher of the rate in force and
  20%.
The Finance Act, 2026 (Gazette of India, 30 March 2026) was read for amendments: its section 35 amends section 2 only
in clauses (32) and (40); sections 72, 76, 108, 111 and 197 are not amended; its sections 84 and 85 amend section 393
in Note 3 to Sl. No. 3, sub-sections (4), (6) and (7) and in section 394, not Sl. No. 5(i). Its section 3(7), Table
Sl. No. 1, and the First Schedule, Part II, item 1(a)(vi) and (vii) set the rate in force for a resident other than a
company: 10% on interest on listed debentures and on Government securities, and 10% on any other income.
The holding period (12 months), the 23 July 2024 date and the carry-forward years are rules of the Act; they reach
the script as page data (RULES). The TDS rate, limit and no-PAN rate are the TDS rate finder's row for interest on
securities (tools/tds_tcs.py). The 12.5% long-term rate comes from static/tax.js (TB.tax.SPECIAL, ltcg112).
"""

from taxjs import F, rupees
from tools.rental import EFILE, SETOFF
from tools.tds_tcs import _rows

VERIFIED = "2026-12-26"

_INT = next(r for r in _rows() if r["id"] == "int-sec")
# Months after which a listed security or zero-coupon bond is long-term (section 2(101)(b)); the day from which an
# unlisted bond or debenture is always short-term (section 76(2)(b)); years a capital loss is carried forward
# (section 111(2)); TDS on interest on securities (section 393(1) Sl. No. 5(i), the TDS rate finder's row).
RULES = dict(listed=12, cut="2024-07-23", carry=8, tds=_INT["rate"], thr=_INT["thr"], np=_INT["np"])
LTR = f"{F.special['ltcg112'] * 100:g}%"
TDSR, NPR, THR = f"{_INT['rate'] * 100:g}%", f"{_INT['np'] * 100:g}%", rupees(_INT["thr"])

KINDS = [("listed", "Listed bond or debenture"),
         ("unlisted", "Unlisted bond or debenture"),
         ("mld", "Market-linked debenture"),
         ("zcb", "Zero-coupon bond, listed"),
         ("zcbu", "Zero-coupon bond, not listed")]

ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 2(101) and (112) (Gazette pages 20 and 23), "
       "section 76 (pages 123 to 124), section 72 (page 117), section 197 (page 221), sections 108 and 111 (pages 147 "
       "to 148), section 393(1), Sl. No. 5(i) (page 400) and section 397(2) (page 420)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA26 = ("Finance Act, 2026 (Gazette of India, 30 March 2026): section 3(7) and the First Schedule, Part II (TDS rates in "
        "force); it does not amend sections 72, 76 or 197", "https://egazette.gov.in/WriteReadData/2026/271439.pdf")


def tools(ui):
    fld, sel, fs, datef = ui.fld, ui.sel, ui.fs, ui.date
    form = (
        fs("The bond or debenture",
           sel("kind", "What you held", KINDS, pick="listed")
           + datef("bdate", "Date you bought it", "The day it was allotted to you, or the day you bought it")
           + fld("cost", "What you paid", "The price, plus brokerage when you bought", "1,00,000")
           + datef("sdate", "Date you sold it, or it was redeemed or matured", "")
           + fld("proceeds", "What you got", "The sale price or the redemption amount, without the interest", "1,10,000")
           + fld("scost", "Costs of selling", "Brokerage and charges", "0")
           + fld("intr", "Interest you got in that tax year", "Coupons paid on this bond or debenture in the year; blank if none", "0"))
        + fs("Your other income that year",
             fld("salary", "Gross salary for the year", "", "12,00,000", p="salary")
             + fld("other", "Other income taxed at slab rates", "Interest, rent after its 30% deduction, business profit", "0")
             + fld("oded", "Deductions in the old regime", "80C, 80D and the rest (now sections 123 to 154); ignored in the new regime", "0")
             + fld("age", "Your age on 31 March", "60 and 80 change the old regime", "40", p="age"))
    )
    return [dict(
        slug="bond-debenture-tax-calculator",
        group="invest", also=["money"], order=37,
        who=["inv", "senior"],
        name="Bond and debenture tax calculator",
        title="Bond and debenture tax calculator: listed, unlisted, market-linked",
        desc="Sold or redeemed a bond, debenture, market-linked debenture or zero-coupon bond? See if the gain is short "
             "or long-term, the tax on it and on the interest.",
        blurb="Listed, unlisted, market-linked or zero-coupon: short or long-term, the tax on the gain and on the interest, and the TDS.",
        keywords=["bond tax", "debenture tax", "listed bond capital gains", "unlisted bond tax", "market linked debenture tax",
                  "mld tax", "zero coupon bond tax", "section 50aa", "section 76", "bond interest tds", "193 tds", "ncd tax"],
        h1="Bond and debenture tax calculator",
        lede="Pick what you held, enter what you paid and got and the dates, and the year’s interest. You see whether the gain "
             "is short-term or long-term, the tax on it and on the interest in each regime, and the TDS on the interest.",
        form=form,
        script="t/bond-tax.js", data=dict(r=RULES),
        example={"kind": "listed", "bdate": "2025-01-10", "cost": "500000", "sdate": "2026-09-15", "proceeds": "560000",
                 "intr": "40000", "salary": "1500000"},
        empty="Pick what you held and enter the dates and the amounts.",
        out_title="Tax on your bond",
        related=["tax-free-bonds", "long-term-holding-periods"],
        next=[("tds-rate-finder", "TDS rates on interest and more"), ("capital-gain-type-finder", "Short or long-term, any asset"),
              ("advance-tax-calculator", "Advance tax on the gain")],
        assume="For a resident individual holding the bond as an investment, not as stock in a business, and sales from "
               "23 July 2024 to the end of tax year 2026-27. The tax is your tax for the year with and without the gain, "
               "then with the interest too, rebate, surcharge and cess included.",
        sections=[
            ("Short or long-term, by type", ui.table(["What you hold", "Long-term after", "Long-term rate", "Short-term"], [
                ["Listed bond or debenture (on a stock exchange in India)", "12 months", LTR + ", no indexation", "Your slab rate"],
                ["Zero-coupon bond, listed", "12 months", LTR + ", no indexation", "Your slab rate"],
                ["Unlisted bond or debenture, sold or redeemed from 23 July 2024", "Never: always short-term", "", "Your slab rate"],
                ["Market-linked debenture", "Never: always short-term", "", "Your slab rate"],
            ])),
            ("How it is worked out", ui.steps([
                ("The gain", "What you got, less what you paid and the costs of selling (section 72 of the Income-tax Act, "
                 "2025). No indexation: section 72(2) allows it only for land or buildings bought before 23 July 2024."),
                ("Short or long-term", "A listed security or a zero-coupon bond held more than 12 months is long-term "
                 "(section 2(101)(b)). Section 76 makes the gain on a market-linked debenture, and on an unlisted bond or "
                 "debenture sold, redeemed or matured from 23 July 2024, short-term however long you held it."),
                ("The tax", f"A long-term gain is taxed at {LTR} (section 197); a short-term gain and the interest are added "
                 "to your income at your slab rates. The tax shown is your tax for the year with and without them, in each "
                 "regime."),
                ("TDS on the interest", f"The payer deducts {TDSR} of the interest once it is above {THR} in the year "
                 f"(section 393(1), Sl. No. 5(i)), or {NPR} if you have not given your PAN (section 397(2)). It is part of "
                 "your tax, not extra: claim it in your return."),
            ])),
            ("What to check", ui.bullets([
                "A zero-coupon bond here is one the Central Government has notified (section 2(112)). A bond simply sold at "
                "a discount is an ordinary bond: pick listed or unlisted.",
                "Section 76 covers unlisted bonds and debentures. This page reads it as covering an unlisted zero-coupon "
                "bond too, since such a bond is an unlisted bond; check with a tax professional if yours is one.",
                "On a listed bond sold between coupon dates, the price often includes interest earned since the last "
                "coupon. How that part is taxed is not worked out here: enter the price as on your contract note.",
                "Interest on tax-free bonds is exempt: leave the interest blank for those. A gain on selling them is "
                "taxed like any listed bond.",
                "Sovereign Gold Bonds have their own rules: use the " + ui.tool("gold-tax-calculator", "gold tax calculator") + ".",
                "For a sale before 1 April 2026, the same rules were in the Income-tax Act, 1961 (sections 2(42A), 50AA, 48 and 112).",
            ])),
            ("Questions", ui.faq([
                ("My unlisted NCD was bought in 2021 and redeemed in 2026. Is it long-term?", "No. Section 76 treats the "
                 "gain on an unlisted bond or debenture redeemed from 23 July 2024 as short-term, whenever you bought it, "
                 "so it is taxed at your slab rate."),
                ("I made a loss. What happens to it?", "A short-term loss can be set off against any capital gain, a "
                 "long-term loss only against long-term gains; what is left is carried forward for up to eight tax years "
                 "if you file your return on time (sections 108 and 111)."),
                ("Is my data sent anywhere?", "No. The sums run in your browser; nothing is uploaded."),
            ])),
        ],
        sources=[ACT, FA26, SETOFF, EFILE],
        verified=VERIFIED,
    )]
