"""REIT and InvIT unit cost tracker (round 78, English only): the whole history of repayments on one purchase of units, year by year:
what is taxed above the issue price, what comes off the cost, and the gain when the units are sold. One year's payout split into taxed and
exempt is reit-invit-distribution-calculator. Script: static/t/trust-unit-cost.js. Tests: tests/trust_unit_cost.json.

Read on 27 December 2026 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - 72(4) (page 117): an amount from a business trust that is not in the nature of income under Schedule V (Table: Sl. No. 3 or 4) and "is not
    chargeable to tax under section 92(2)(k) or 223(2)" "shall be reduced from the cost of acquisition of such unit"; (b) where the units
    came in a way that is not a transfer and the cost is fixed by section 73, amounts "before as well as after such transaction".
  - 92(2)(k) (pages 138 to 139): specified sum = A - B - C; A counts sums to "any other unit holder who held such unit"; B is the "amount at
    which such unit was issued"; C the amount taxed under the clause in earlier tax years.
  - 2(101) (page 20): twelve months for a listed security; 196 (pages 220 to 221) and 198 (page 222): units of a business trust with STT paid.
  Rates and the exemption come from static/tax.js through static/t/eq-common.js.
Not settled, hedged on the page: (a) repayments above your own cost (the Act is silent; shown as nil cost); (b) repayments before
1 April 2023, when the old Act's matching rule is understood to have begun (old Act not re-read); (c) the 31 January 2018 value."""
from tools.equity import person

SLUG = "business-trust-unit-cost-tracker"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025: section 72(4), repayments come off the cost (Gazette page 117); section 92(2)(k), the part above the issue price "
       "(pages 138 to 139); section 2(101), holding period (page 20); sections 196 to 198, rates (pages 220 to 222)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA26 = ("Finance Act, 2026, read for amendments: sections 72 and 92(2)(k) are not changed for business trusts",
        "https://egazette.gov.in/WriteReadData/2026/271439.pdf")


def tools(ui):
    fs, seg, fld, date = ui.fs, ui.seg, ui.fld, ui.date
    row = (date("pd_{i}", "Date received", "For a yearly total, any date in that year")
           + fld("pr_{i}", "Repayment of debt or capital, per unit", "₹. Also called return of capital", "3", dec=True)
           + fld("pi_{i}", "Interest, rent and taxable dividend, per unit", "₹. Taxed when you get it, so no effect on cost", "4", dec=True)
           + fld("px_{i}", "Exempt part, per unit", "₹. Exempt dividend and income the trust paid tax on", "0", dec=True))
    form = (fs("Your units",
               fld("iss", "Issue price per unit", "₹. What the trust first issued the unit at, not what you paid", "100", dec=True)
               + fld("qty", "Units you bought", "One purchase at a time", "1,000", dec=True)
               + fld("cpu", "What you paid per unit", "₹, with brokerage but without STT", "110", dec=True)
               + date("bd", "Date you bought them")
               + fld("prev", "Repaid per unit before you bought", "₹. All repayments since issue, to earlier holders. 0 if you bought in the issue", "0", dec=True))
            + ui.rep("pay", "Payouts you received", row, label="Payout", add="Add another payout", most=40, least=1,
                     note="Take the split from the trust’s yearly statement or its payout notice. Any order.")
            + fs("The sale",
                 fld("sp", "Sale price per unit", "₹. Leave blank if you have not sold", "120", dec=True)
                 + date("sd", "Sale date", "Leave blank for today")
                 + fld("sq", "Units sold", "Leave blank for all of them", dec=True)
                 + fld("sc", "Charges on the sale", "Brokerage and GST in all. Leave out STT", "0", dec=True)
                 + seg("stt", "Sold on a stock exchange with STT paid?", [("yes", "Yes"), ("no", "No")]))
            + person(ui)
            + ui.opt("Other gains this year", fld("og", "Other long-term gains on listed shares and equity funds", "They share the same yearly tax-free amount", "0")))
    return [dict(
        slug=SLUG,
        group="invest", order=63, who=["inv"],
        name="REIT and InvIT unit cost tracker",
        title=f"REIT and InvIT unit cost after capital repayments, FY {ui.TAX_YEAR}",
        blurb="Your REIT or InvIT repaid capital? Track your cost per unit payout by payout, the part taxed above the issue price, and the gain when you sell.",
        keywords=["reit cost of acquisition", "invit return of capital", "repayment of capital reit", "reit adjusted cost", "invit capital gains",
                  "sell reit units tax", "section 72(4)", "specified sum", "56(2)(xii)", "business trust unit cost"],
        h1="REIT and InvIT unit cost tracker",
        desc=f"REIT or InvIT repaid capital? See your adjusted cost per unit after each payout, any part taxed above the issue price, and "
             f"the sale gain, FY {ui.TAX_YEAR}.",
        lede="When a REIT or InvIT repays debt or capital, most people pay no tax that day. Instead the repayment lowers the cost of the units, "
             "so the gain is bigger when they sell. Enter your units and each payout to see your cost today and the gain on a sale. "
             "Nothing leaves your browser.",
        form=form, script="t/trust-unit-cost.js", scripts=["t/eq-common.js"], layout="stack",
        example={"iss": "100", "qty": "1000", "cpu": "110", "bd": "2024-06-10", "prev": "90", "pd_1": "2025-02-10", "pr_1": "6", "pi_1": "5",
                 "pd_2": "2026-02-10", "pr_2": "3", "pi_2": "5", "px_2": "1", "pd_3": "2026-08-10", "pr_3": "4", "pi_3": "2",
                 "sp": "120", "sd": "2026-12-15", "stt": "yes", "inc": "1500000", "regime": "new"},
        empty="Enter the issue price, your units, what you paid and at least one repayment.",
        out_title="Your cost, payout by payout",
        next=[("reit-invit-distribution-calculator", "One year’s payout: the taxed and exempt parts, and TDS"),
              ("demat-fifo-lot-picker", "Bought at different times? See which units are sold first", "en"),
              ("capital-gain-advance-tax-catchup", "The advance tax to pay on the gain", "en")],
        assume=f"Tax uses {ui.TAX_YEAR} rates with cess. Units are held as an investment and are listed in India.",
        sections=[
            ("How each repayment is treated", ui.steps([
                ("Add up repayments since issue", "Count everything repaid on the unit since the trust issued it, even to people who held it before you."),
                ("Compare with the issue price", "Until the total passes the issue price, nothing is taxed. After that, the part above it is income from "
                 "other sources, taxed at your slab rate (section 92(2)(k), old 56(2)(xii))."),
                ("Take the rest off your cost", "Whatever was not taxed comes off your cost per unit (section 72(4))."),
                ("Work out the gain", "Sale price less charges less the reduced cost. Listed units are long-term after more than 12 months."),
            ])),
            ("Two prices people mix up", "<p>The <b>issue price</b> decides when a repayment starts being taxed. <b>What you paid</b> decides your gain. If you bought on "
             "the exchange they are different, and you need both. The issue price is in the trust’s offer document.</p>"),
            ("Special cases", ui.bullets([
                "Units you were gifted or inherited: use the earlier owner’s purchase date and cost, and enter the payouts they received too. Tax "
                "on any part above the issue price in their time was theirs, not yours.",
                "Several purchases: run each one on its own. In a demat account the oldest units are sold first.",
                "Repayments larger than your own cost: the Act does not say what happens to the extra. This page stops at a cost of nil and tells you "
                "how much is left over.",
                "Payouts before April 2023: we understand the tax on the part above the issue price began with 2023-24, so this page does not tax "
                "earlier ones and takes them off your cost. We have not re-read the old Act on this.",
                "Units bought before February 2018: their value on 31 January 2018 may matter for a long-term gain. This page does not use it.",
            ])),
            ("Questions", ui.faq([
                ("Does interest from the trust change my cost?", "No. Interest, rent and taxable dividend are taxed in the year you get them. Exempt income does "
                 "not change the cost either."),
                ("My broker’s report shows a smaller gain. Why?", "It may use the price you paid without taking off the repayments. Compare its cost with the one here."),
                ("Where do I find past repayments?", "Trusts list each payout and its parts in their stock exchange notices and on their websites."),
                ("Is anything I type saved?", "Only in this browser, so the page remembers your figures; Start again clears them."),
            ])),
        ],
        sources=[ACT, FA26], verified=VERIFIED,
    )]
