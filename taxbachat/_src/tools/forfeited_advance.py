"""Tax on earnest money (an advance) a property seller kept after the deal fell through: income from other sources in
the tax year it is forfeited, the extra tax at your slab rates (TB.tax), and the advance tax step it brings.
Script: static/t/forfeited-advance.js. See _src/TOOLS.md.

Read in the Act text (Gazette of India, 21 August 2025), none of it amended by the Finance Act, 2026:
- section 92(2)(h), Gazette page 138: chargeable under "Income from other sources" is "any sum of money received as an
  advance or otherwise during negotiations for the transfer of a capital asset, if (i) such sum is forfeited; and
  (ii) the negotiations do not result in transfer of such capital asset";
- section 2(49)(t), page 14: "income" includes "any sum of money referred to in section 92(2)(h)";
- section 81, page 126: an advance received and retained "(a) shall be deducted from the cost ... (b) shall not be
  deducted from the said cost, where such advance or other money has been included in the total income of the
  assessee for any tax year as per the provisions of section 92(2)(h) of this Act or section 56(2)(ix) of the
  Income-tax Act, 1961";
- section 404, page 432: advance tax where the tax for the year "is ₹10000 or more";
- section 425(4), page 448: the no-interest rule for income that comes late covers capital gains, 2(49)(n) winnings,
  new business income and dividends; a forfeited advance (2(49)(t)) is not in the list.
The buyer's side (whether the buyer who lost the advance has a capital loss) has no express rule in the Act: hedged.
"""

from tools.income_tax import EFILE_FAQ

VERIFIED = "2026-12-25"

ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 92(2)(h), a forfeited advance is income from "
       "other sources (Gazette page 138); section 81(b), such a sum is not taken off the cost later (Gazette page 126); "
       "section 404, advance tax at ₹10,000 or more (Gazette page 432); section 425(4), the late-income relief from "
       "instalment interest (Gazette page 448)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA26 = ("Finance Act, 2026 (Gazette of India, 30 March 2026), read for amendments to the Income-tax Act, 2025: it does "
        "not change the rules on forfeited advances or on the cost of the asset", "https://egazette.gov.in/WriteReadData/2026/271439.pdf")


def tools(ui):
    fld, seg, fs, chk, date = ui.fld, ui.seg, ui.fs, ui.chk, ui.date
    adv = ui.tool("advance-tax-calculator", "advance tax calculator")
    form = (
        fs("The advance you kept",
           fld("amt", "Amount forfeited", "₹ of the buyer’s advance or earnest money you kept when the deal fell through", "5,00,000")
           + date("dt", "Date it was forfeited", "The day the deal was called off and the money became yours to keep. It sets the tax year."))
        + fs("Your other income for that year",
             seg("regime", "Tax regime", [("new", "New regime"), ("old", "Old regime")], p="regime")
             + fld("salary", "Gross salary or pension", "For the whole tax year. The standard deduction comes off by itself.", "12,00,000", p="salary")
             + fld("other", "Other income taxed at slab rates", "Interest, rent after the 30% deduction, business or professional profit", "0")
             + fld("ded", "Deductions in the old regime", "80C, 80D and the rest (now sections 123 to 154). Used only for the old regime.", "0")
             + fld("tds", "TDS and TCS for the whole year", "On your salary and other income, from Form 130 (old Form 16) or your AIS. Used for the advance tax test.", "0"))
        + fs("About you",
             fld("age", "Your age on 31 March", "60 and 80 change the old regime, and decide who pays advance tax", "40", p="age")
             + seg("res", "Where you live for tax", [("res", "Resident"), ("nr", "Non-resident")], p="res")
             + chk("biz", "You have business or professional income", "Seniors with none pay no advance tax"))
    )
    return [dict(
        slug="forfeited-property-advance-tax",
        group="invest", also=["tax", "money"], order=31,
        name="Tax on a forfeited property advance",
        blurb="Kept a buyer’s earnest money when a property deal fell through? See the extra tax on it and the advance tax step it brings.",
        keywords=["forfeited advance", "earnest money", "token money", "bayana", "advance forfeited", "56(2)(ix)", "92(2)(h)",
                  "deal cancelled", "property sale cancelled", "income from other sources", "section 51", "section 81"],
        h1="Tax on a forfeited property advance",
        lede="When a buyer backs out and you keep the advance or earnest money, the money you keep is income from other "
             "sources in the tax year it is forfeited. Enter it with your other income to see the extra tax and what to pay as advance tax.",
        form=form,
        scripts=["t/itax-lib.js"],
        script="t/forfeited-advance.js",
        example={"amt": "500000", "dt": "2026-11-10", "regime": "new", "salary": "1800000"},
        empty="Enter the amount you kept and the date to see the tax.",
        out_title="Tax on the forfeited advance",
        related=["advance-tax"],
        next=[("advance-tax-calculator", "Plan your advance tax"), ("property-capital-gains-calculator", "Capital gains when you do sell"),
              ("old-advance-kept-cost-adjuster", "Kept an advance years ago, selling now? Adjust the cost", "en")],  # round-78 old-advance-kept-cost-adjuster
        assume="The forfeited sum is added to your other income at slab rates (section 92(2)(h)), and the extra tax is the "
               "difference with and without it, surcharge, rebate and cess included. Advance tax is a guide for this sum alone; "
               "your full year decides the instalments.",
        sections=[
            ("How this is worked out", ui.steps([
                ("Which year", "The sum is income of the tax year in which it is forfeited: 1 April to 31 March. A sum "
                 "forfeited on 10 November 2026 is income of tax year 2026-27."),
                ("Which head", "Section 92(2)(h) of the Income-tax Act, 2025 (56(2)(ix) of the 1961 Act) taxes, under "
                 "“Income from other sources”, an advance received during negotiations to transfer a capital asset "
                 "if “such sum is forfeited” and the negotiations do not end in the transfer. It is not a capital gain, "
                 "and the tax is at your slab rates, not a special rate."),
                ("The extra tax", "Your tax for the year is worked out twice, with and without the forfeited sum, in "
                 "the regime you pick. The difference is the tax this sum costs you, including any rebate you lose."),
                ("Advance tax", "If the tax for the year, less TDS and TCS, is ₹10,000 or more (section 404), advance "
                 f"tax is due. The share of the extra tax goes into the next instalment after the date. See the {adv}."),
            ])),
            ("Later, when you do sell the property", ui.bullets([
                "Because the forfeited sum has been taxed as income, it is <b>not</b> taken off the property’s cost when you "
                "sell it later: section 81(b) of the 2025 Act (section 51 of the 1961 Act). You are not taxed on it twice.",
                "An advance kept in an earlier year that was never taxed as income (under the older rule) is taken off the "
                "cost instead, under section 81(a). That raises the capital gain when you sell.",
                f"Work out the gain on the sale with the {ui.tool('property-capital-gains-calculator', 'property capital gains calculator')}.",
            ])),
            ("What to check", ui.bullets([
                "This applies only if the deal did not go through. If the same buyer later completes the purchase, the "
                "advance is part of the sale price and goes into the capital gain instead.",
                "Section 425(4) lets tax on capital gains, dividends, winnings and new business income go into the "
                "instalments after it arises without interest for the dates already gone. A forfeited advance is not in "
                "that list, so interest for the earlier instalments may be charged on its tax. The figure shown here is an "
                f"estimate for this sum alone; check your whole year with the {ui.tool('interest-234-calculator', 'interest calculator')}.",
                "Show the sum in your return under income from other sources, and keep the agreement and the cancellation "
                "letter or messages that show the money was forfeited.",
                "<b>The buyer’s side.</b> The Act has no rule that lets the buyer who lost the advance deduct it, and "
                "whether it is a capital loss is not settled. This page does not work that out: a buyer should ask a "
                "chartered accountant.",
                "Part of the advance returned to the buyer is not forfeited: enter only what you kept.",
            ])),
            ("Questions", ui.faq([
                ("Is a forfeited advance a capital gain?", "No. Under section 92(2)(h) it is income from other sources in "
                 "the year it is forfeited, taxed at your slab rates."),
                ("Does it reduce my property’s cost when I sell later?", "No, not when it has been taxed as income: section "
                 "81(b) says it is not deducted from the cost."),
                ("Do I pay advance tax on it?", "If your tax for the year, less TDS and TCS, is ₹10,000 or more, yes: put "
                 "the extra tax into the next instalment after the date. A resident aged 60 or more with no business "
                 "or professional income pays no advance tax, only tax before filing."),
                ("Can the buyer claim the lost advance as a loss?", "The Act has no express rule for it and the question "
                 "is not settled. A buyer should take advice."),
                ("Is my data sent anywhere?", "No. The sums run in your browser; nothing is uploaded."),
            ])),
        ],
        sources=[ACT, FA26, EFILE_FAQ],
        verified=VERIFIED,
    )]
