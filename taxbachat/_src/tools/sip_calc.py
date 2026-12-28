"""SIP calculator: what a monthly SIP (with an optional yearly step-up) could grow to at a return you assume, year by
year, and what is left after tax if every unit is redeemed at the end.

Growth: each instalment goes in at the start of a month and grows at the monthly rate that compounds to the yearly
return (TB.grow.mrate, static/t/grow-lib.js); with no step-up the value is the annuity-due formula. Tax: every
instalment is a lot; on the final redemption each is short or long term by the site's mutual fund rules
(static/t/eq-common.js, TB.eq.fund) and the gains are taxed through TB.eq.delta / TB.tax, with the long-term exemption
from TB.tax.L. Not a duplicate of sip-capital-gains-calculator (tax on a real SIP's redemption, from your own
instalments and NAVs) or swp-tax-calculator (tax on withdrawals): both are linked.

Script: static/t/sip-calc.js. Tests: tests/sip_calc.json.
"""

from tools.equity import person
from tools.swp_tax import ACT, FA, EFILE, FUNDS

VERIFIED = "2026-12-23"


def tools(ui):
    fld, sel, date = ui.fld, ui.sel, ui.date

    def count(*a):   # a count, so no "₹36" readout under it
        return ui.fld(*a).replace('<input type="text"', '<input type="text" data-nowords', 1)

    # round-111 I32: the amount, the years, the visitor's own return and the price rise; the rest is folded, each fold saying what
    # a blank means. Every older box keeps its name and default, and a fold that holds a figure opens by itself (openFilled in tools.js).
    form = (
        ui.fs("Your SIP",
              fld("amt", "Monthly SIP", "What you put in each month, in rupees", "10,000")
              + fld("yrs", "For how many years", "Whole years, 1 to 40", "10")
              + fld("ret", "Return a year you want to try, %",
                    "Your own guess: nobody knows the return, and a fund can lose money. 0 is allowed; above 50 is capped.", "12", dec=True)
              + fld("infl", "Price rise (inflation) a year, %",
                    "Also your guess. Shows what the money at the end would buy in today’s prices. Blank: not shown", "6", dec=True))
        + ui.opt("Compare two other returns",
                 fld("ret2", "Second return to try, %", "Blank: 4 points below yours", dec=True)
                 + fld("ret3", "Third return to try, %", "Blank: 4 points above yours", dec=True),
                 "We show 4 points below and above yours")
        + ui.opt("Raise the SIP each year, or set the start date",
                 fld("su", "Yearly step-up, %", "How much the monthly amount rises each year. 0 for a flat SIP.", "0", dec=True)
                 + date("sd", "First instalment on", "Blank: the 1st of next month. Sets the redemption date and its tax year."),
                 "Same amount each month, from the 1st of next month")
        + ui.opt("Type of fund, and your income for the tax",
                 sel("ty", "Type of fund", FUNDS, "Check the fund’s factsheet: the law goes by what it holds, not its name",
                     pick="eq")
                 + person(ui, "Used only for the tax if you redeem everything at the end."),
                 "We count an equity fund, the new regime and no other income")
        # round 88: skip or stop the SIP (blank = no change to the result)
        + ui.opt("What if I skip or stop the SIP?",
                 count("pz_n", "Months you would skip", "12 for a year. Blank: no pause", "12")
                 + count("pz_at", "Instalments paid before that", "36 for three years. Blank or 0: you start that much later", "36")
                 + ui.chk("pz_stop", "I would stop for good", "No more instalments; what you have already put in stays invested"),
                 "Optional")
    )
    return [dict(
        slug="sip-calculator",
        group="invest",
        also=["money"],
        order=12,
        name="SIP calculator with step-up and tax",
        blurb="What a monthly SIP could grow to at a return you assume, with a yearly step-up, year by year, and what "
              "is left after tax if you redeem it all.",
        desc="SIP calculator with step-up and tax: what a monthly SIP could grow to at a return you assume, year by "
             "year, and what is left after tax if you redeem it all.",
        keywords=["sip", "sip calculator", "step up sip", "step-up sip", "systematic investment plan", "mutual fund sip",
                  "sip returns", "sip maturity", "sip after tax", "inflation", "monthly investment", "corpus",
                  "pause sip", "stop sip", "skip sip"],
        h1="SIP calculator with step-up and tax",
        lede="Enter a monthly SIP, the years and a return you want to try. See what you put in and what it could become at three "
             "returns, in today’s money too, and what you would keep after tax.",
        form=form,
        script="t/sip-calc.js",
        scripts=("t/eq-common.js", "t/grow-lib.js"),
        layout="stack",
        rbar=True,
        example={"amt": "10000", "su": "0", "ret": "12", "yrs": "10", "ty": "eq", "inc": "2000000", "regime": "new",
                 "infl": "6", "sd": "2027-01-01"},
        empty="Enter the monthly amount, the return you assume and the years to see the result.",
        out_title="Your SIP, year by year",
        next=[("goal-savings-calculator", "The SIP a goal needs"),
              ("swp-tax-calculator", "Take it out monthly: SWP tax"),
              ("sip-capital-gains-calculator", "Tax on a SIP you have already redeemed"),
              ("tax-loss-harvesting-calculator", "Use the ₹1.25 lakh limit every year"),
              ("cagr-xirr-calculator", "The return your SIP really made: XIRR")],
        related=["ltcg-exemption-on-shares", "long-term-holding-periods", "indexation-on-debt-funds", "elss"],
        assume="Assumes the same return every month, each instalment at the start of a month, the value read at the end "
               "of the last month, every unit redeemed on that day, your other income as entered and no other gains "
               "that year, and the 2026-27 slabs and rates for later years. Exit loads and stamp duty are left out.",
        small="The return is your assumption. A real fund’s value rises and falls, so the result will differ. "
              "Information, not advice.",
        sections=[
            ("How it works", ui.steps([
                ("Each instalment at the start of the month", "Your first instalment goes in on the start date and one "
                 "more each month. The value is read at the end of the last month, so every instalment earns at least "
                 "one month. With no step-up this is the annuity-due formula: SIP × ((1 + i)<sup>n</sup> − 1) ÷ i × "
                 "(1 + i), where n is the number of months and i the monthly rate."),
                ("The monthly rate", "The yearly return you enter is turned into the monthly rate that compounds to it: "
                 "12% a year is about 0.949% a month, not 1%."),
                ("The step-up", "The monthly amount rises by the step-up once a year: ₹10,000 with a 10% step-up is "
                 "₹11,000 a month in the second year and ₹12,100 in the third."),
                ("Tax on redeeming it all", "Each instalment is a separate lot with its own holding period (units go "
                 "out first-in, first-out, section 67(7)(c) of the Income-tax Act, 2025). In an equity-oriented fund, "
                 "the last 12 instalments are held 12 months or less and taxed at 20%; the rest are long-term, taxed at "
                 "12.5% above ₹1.25 lakh a year (sections 196 to 198). Hybrid funds: long-term after 24 months, at "
                 "12.5% with no tax-free limit, slab rate before. Debt funds bought from 1 April 2023: slab rate "
                 "however long you hold them (section 76)."),
                ("Today’s money", "With a price rise entered, the value at the end is divided by (1 + price rise) for "
                 "each year, to show what it would buy at today’s prices."),
            ])),
            ("A worked example", "<p>₹10,000 a month in an equity-oriented fund for 10 years, no step-up, at an assumed "
             "12% a year. Your other income is ₹20 lakh in the new regime.</p>" + ui.table(
                 ["Step", "Sum", "Amount"],
                 [["Put in", "120 instalments of ₹10,000", "₹12,00,000"],
                  ["Value at the end", "₹10,000 × (1.12<sup>10</sup> − 1) ÷ 0.949% × 1.00949", "₹22,40,359"],
                  ["Gain", "", "₹10,40,359"],
                  ["Short-term part", "The last 12 instalments", "₹7,665"],
                  ["Long-term part", "The other 108", "₹10,32,694"],
                  ["Tax", "20% of ₹7,665, plus 12.5% of ₹9,07,694 (above ₹1.25 lakh), plus 4% cess", "₹1,19,595"],
                  ["After tax", "", "₹21,20,764"]])
             + "<p>At 6% a year price rise, ₹22,40,359 in ten years buys what about ₹12,51,005 buys today.</p>"),
            ("Why three returns", "<p>No one can tell you what a fund will earn. So the result shows the return you typed and two "
             "others: 4 points below and 4 points above, unless you choose your own. None of the three is a forecast, and a fund can "
             "do worse than the lowest.</p>" + ui.table(
                 ["₹10,000 a month for 10 years", "Put in", "Value at the end", "In today’s money, prices rising 6% a year"],
                 [["At 8% a year", "₹12,00,000", "₹18,12,832", "₹10,12,276"], ["At 12% a year", "₹12,00,000", "₹22,40,359", "₹12,51,005"],
                  ["At 16% a year", "₹12,00,000", "₹27,75,293", "₹15,49,709"]])),
            ("If you skip a year, or stop", "<p>Take the same SIP. You pay for three years, skip 12 months, then carry on to the end "
             "of year 10.</p>" + ui.table(
                 ["What changes", "Amount"],
                 [["Instalments you did not pay", "₹1,20,000"],
                  ["What they would have become by the end", "₹2,51,988"],
                  ["Growth missed", "₹1,31,988"],
                  ["Value at the end, with the pause", "₹19,88,371"]])
             + "<p>The units you already hold stay invested and keep rising or falling. If you use a step-up, the SIP restarts at the "
             "amount your plan would have reached. Before you pause, check with your fund house or platform how many months it allows "
             "and how to restart.</p>"),
            ("Ways to pay less tax on a SIP", ui.bullets([
                "<b>Redeem over several tax years.</b> The ₹1.25 lakh tax-free limit on long-term gains from equity "
                "funds and listed shares is a year’s. Taking money out over a few years, or through an "
                f"{ui.tool('swp-tax-calculator', 'SWP')}, uses it more than once.",
                "<b>Book gains each year.</b> Selling and buying back to use the limit every year is explained in the "
                f"{ui.tool('tax-loss-harvesting-calculator', 'tax-loss harvesting calculator')}.",
                "<b>Wait out the last 12 months.</b> In an equity fund the newest instalments are short-term. Leaving "
                "them a little longer moves their gain from 20% to 12.5%.",
                f"<b>Already redeemed?</b> The {ui.tool('sip-capital-gains-calculator', 'SIP capital gains calculator')} "
                "works out the tax from your real instalment dates and NAVs.",
            ])),
            ("What this leaves out", ui.bullets([
                "Real returns move every day; the return here is your assumption and the same every month.",
                "Tax rules after 2026-27 are not known; a redemption in a later year uses the 2026-27 slabs and rates.",
                "Exit loads, stamp duty, and gains or losses from anything else you sell that year.",
                "ELSS lock-in and the old-regime 80C deduction: see the "
                f"{ui.tool('elss-calculator', 'ELSS calculator')}.",
            ])),
            ("Questions", ui.faq([
                ("Is the SIP amount taxed each year?",
                 "No. A mutual fund’s gain is taxed only when you redeem units. Dividends, if the fund pays them, are "
                 "taxed in the year you get them."),
                ("Start or end of the month: does it matter?",
                 "A little. Here each instalment goes in at the start of the month, so it earns one month more than if "
                 "it went in at the end. At 12% a year that adds about 0.95% to the value."),
                ("Is 12% a year a safe assumption?",
                 "No return is safe in an equity fund. Try a lower figure as well; the gap between the two shows how "
                 "much the result rests on the assumption."),
                ("What is a step-up SIP?",
                 "A SIP whose monthly amount rises by a set percentage each year, often in step with a pay rise. Many "
                 "fund houses and platforms offer it as a top-up option."),
                ("Which ITR form will I need when I redeem?",
                 "Usually ITR-2 if you have no business income. ITR-1 has no room for short-term gains, and takes "
                 "long-term gains on listed shares and equity funds only up to ₹1.25 lakh."),
            ])),
        ],
        sources=[ACT, FA, EFILE],
        verified=VERIFIED,
    )]
