"""SWP tax calculator: tax on a systematic withdrawal plan from a mutual fund, month by month and year by year.

Each withdrawal redeems units first-in, first-out at an assumed NAV path; the part that is a gain is classified short or
long term by the site's mutual fund rules (static/t/eq-common.js, TB.eq.fund) and taxed through TB.tax, with the
₹1.25 lakh exemption from TB.tax.L. Optional: the same money in a fixed deposit, for comparison.

Script: static/t/swp-tax.js (uses static/t/eq-common.js). Tests: tests/swp_tax.json.
"""

from tools.equity import person

VERIFIED = "2026-12-22"

ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): sections 2(101) (holding periods, page 20), 67(7)(c) "
       "(first-in-first-out, page 105), 76 (specified mutual fund, pages 123-124), 196, 197 and 198 (rates and the "
       "₹1,25,000 exemption, pages 220-223)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026 (Gazette of India, 30 March 2026): no change to the rates in sections 196 to 198 for 2026-27",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
EFILE = ("Income Tax e-filing portal: help on capital gains and Schedule CG",
         "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services")

FUNDS = [("eq", "Equity-oriented fund: 65% or more in Indian shares (equity, index, aggressive hybrid)"),
         ("debt", "Debt fund: more than 65% in debt and money market (a specified mutual fund)"),
         ("other", "Other hybrid: less than 65% in Indian shares and not more than 65% in debt")]


def tools(ui):
    fld, seg, sel, date = ui.fld, ui.seg, ui.sel, ui.date
    form = (
        ui.fs("Your investment",
              fld("cp", "Amount you invested", "The total you put in, in rupees", "20,00,000")
              + seg("pm", "How you put it in", [("lump", "All at once"), ("sip", "Monthly SIP")],
                    "A SIP splits the amount into equal monthly instalments")
              + date("bd", "Invested on", "For a SIP, the date of the first instalment")
              + fld("sm", "SIP instalments", "Only for a SIP: how many months it ran (1 to 120)", "36")
              + sel("ty", "Type of fund", FUNDS, "Check the fund’s factsheet: the law goes by what it holds, not its name",
                    pick="eq"))
        + ui.fs("The withdrawals",
                date("sd", "First withdrawal on", "Withdrawals then come on the same day every month. Blank: the 1st of next month.")
                + fld("wd", "Monthly withdrawal", "₹ taken out each month", "25,000")
                + fld("yrs", "For how many years", "Up to 40", "10", dec=True)
                + fld("ret", "Assumed return a year, %",
                      "An assumption, not a forecast: fund values rise and fall. 0 is allowed; above 50 is capped.", "10", dec=True))
        + person(ui)
        + ui.opt("Compare with a fixed deposit",
                 fld("fdr", "FD interest rate, % a year",
                     "The fund’s value on the first withdrawal date put in an FD, with the same monthly withdrawal", "7", dec=True),
                 "Optional")
    )
    return [dict(
        slug="swp-tax-calculator",
        group="invest",
        also=["family"],
        order=13,
        name="SWP tax calculator",
        blurb="Tax on a systematic withdrawal plan: the gain in each monthly withdrawal, short or long term, the tax and "
              "what you keep each year, with an FD to compare.",
        desc="SWP tax calculator for a systematic withdrawal plan: each withdrawal’s gain, short or long term, the "
             "tax and what you keep each year, with an FD to compare.",
        keywords=["swp", "systematic withdrawal plan", "monthly income from mutual fund", "withdrawal", "retirement income",
                  "fifo", "ltcg", "stcg", "debt fund", "hybrid fund", "pension from mutual fund", "fd vs swp"],
        h1="SWP tax calculator",
        lede="In a systematic withdrawal plan (SWP) only the gain inside each withdrawal is taxed, not the whole amount. "
             "Enter what you invested, the monthly withdrawal and a return you assume, and see the gain, the tax and the "
             "money in your hand year by year, until the plan ends or the money runs out.",
        form=form,
        script="t/swp-tax.js",
        scripts=("t/eq-common.js",),
        layout="stack",
        rbar=True,
        example={"cp": "2000000", "pm": "lump", "bd": "2024-04-01", "ty": "eq", "sd": "2026-04-01", "wd": "25000",
                 "yrs": "10", "ret": "10", "inc": "600000", "regime": "new", "fdr": "7"},
        empty="Enter the amount, the dates and the monthly withdrawal to see the tax.",
        out_title="Your SWP, year by year",
        next=[("mutual-fund-tax-calculator", "Tax on a one-off redemption"),
              ("fd-vs-debt-fund-calculator", "FD, debt fund or arbitrage fund after tax"),
              ("advance-tax-calculator", "Advance tax on the gains"),
              ("cagr-xirr-calculator", "Your return so far: CAGR and XIRR")],
        related=["ltcg-exemption-on-shares", "long-term-holding-periods", "indexation-on-debt-funds", "advance-tax"],
        assume="Assumes the fund grows at the return you enter, every day the same, the units are sold first-in, first-out, "
               "your other income stays the same each year, and years after 2026-27 are taxed with the 2026-27 slabs and "
               "rates. Exit loads, STT and surcharge changes are left out.",
        small="The return is your assumption. A real fund’s NAV moves every day, so the gain in each withdrawal, and the "
              "tax, will differ. Information, not advice.",
        sections=[
            ("How an SWP is taxed", ui.steps([
                ("Each withdrawal is a redemption", "The fund sells enough units at that day’s NAV to pay you. "
                 "Units × NAV is the money you get."),
                ("Oldest units go first", "Units are treated as sold in the order bought, first-in, first-out "
                 "(section 67(7)(c) of the Income-tax Act, 2025). With a SIP, every instalment is a separate lot."),
                ("Only the gain is taxed", "From each withdrawal the cost of the units sold is your own money back. "
                 "Only what is left over is a capital gain."),
                ("Short or long term", "Equity-oriented funds: units held more than 12 months are long-term. Other "
                 "hybrids: more than 24 months. Debt fund units bought from 1 April 2023: short-term however long you "
                 "hold them (section 76)."),
                ("Tax each year", "The year’s gains are added up and taxed on top of your other income: equity gains at "
                 "20% short-term and 12.5% long-term above ₹1.25 lakh a year; other hybrids at your slab rate or 12.5%; "
                 "debt funds at your slab rate."),
            ])),
            ("A worked example", "<p>You put ₹1,00,000 in an equity fund on 1 April 2024. Assume it earns 50% a year, so "
             "on 1 April 2026, two years on, the units are worth ₹2,25,000. You take it all out that day. Your other "
             "income is ₹20 lakh in the new regime.</p>" + ui.table(
                 ["Step", "Sum", "Amount"],
                 [["Withdrawal", "All the units", "₹2,25,000"], ["Your money back", "Cost of the units", "₹1,00,000"],
                  ["Gain", "Held 24 months: long-term", "₹1,25,000"], ["Tax-free", "First ₹1,25,000", "₹1,25,000"],
                  ["Tax", "", "₹0"]])
             + "<p>With ₹1,00,800 invested the gain is ₹1,26,000: ₹1,000 over the limit, taxed at 12.5%, ₹125, plus 4% "
               "cess, ₹130. Had it been a debt fund bought after 1 April 2023, the whole ₹1,25,000 would be taxed at "
               "your slab rate, 25% plus cess on top of ₹20 lakh of income: ₹32,500.</p>"),
            ("Why an SWP can cost little tax", ui.bullets([
                "<b>Early withdrawals are mostly your own money.</b> When the units have grown little, most of each "
                "withdrawal is the cost of the units sold, which is not taxed.",
                "<b>The ₹1.25 lakh limit is a year’s.</b> Long-term gains on equity funds and listed shares up to "
                "₹1.25 lakh a year are tax-free, together. Spread across 12 withdrawals, a modest SWP can stay inside it.",
                "<b>A fixed deposit is taxed on all its interest</b>, every year, at your slab rate, whether you take "
                "it out or not. An SWP is taxed only on the gain in what you take out.",
                "<b>The first 12 months</b> of an equity fund are the costly ones: gains on units held 12 months or "
                "less are taxed at 20%. Starting the SWP more than 12 months after investing avoids that.",
            ])),
            ("What this leaves out", ui.bullets([
                "Real NAVs move every day; the return here is your assumption and the same every year.",
                "Tax rules after 2026-27 are not known; later years use the 2026-27 slabs and rates.",
                "Exit loads, STT and stamp duty, and losses brought forward from earlier years.",
                "Units bought before 1 February 2018 (the 31 January 2018 value rule) and debt units bought before "
                "1 April 2023 held long-term are handled by the "
                f"{ui.tool('mutual-fund-tax-calculator', 'mutual fund tax calculator')} for a single redemption.",
                "TDS: a fund house does not deduct tax from a resident’s redemptions; a non-resident’s are taxed at source.",
            ])),
            ("Questions", ui.faq([
                ("Is the whole SWP amount taxable?",
                 "No. Only the gain in each withdrawal is a capital gain. The cost of the units sold is your own money "
                 "coming back and is not taxed."),
                ("Do I pay advance tax on SWP gains?",
                 "If your total tax for the year, after TDS, is ₹10,000 or more, advance tax is due in instalments. "
                 "Capital gains count from the quarter they arise in."),
                ("Which ITR form do I file with SWP gains?",
                 "Usually ITR-2 if you have no business income. ITR-1 has no room for short-term gains, and takes "
                 "long-term gains on listed shares and equity funds only up to ₹1.25 lakh."),
                ("Is an SWP better than an FD for monthly income?",
                 "For tax, often: an FD’s interest is taxed in full at your slab rate each year. But an FD’s interest is "
                 "fixed and a fund’s value is not. Turn on the FD comparison above to see both with your figures."),
                ("What if the fund falls?",
                 "Then the withdrawals sell more units, the money runs out sooner and some withdrawals may show a "
                 "loss. This calculator takes one steady return; try a lower one to see the effect."),
            ])),
        ],
        sources=[ACT, FA, EFILE],
        verified=VERIFIED,
    )]
