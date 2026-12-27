"""Monthly interest rate converter: "2 rupees a month on every 100", a daily rate or a flat rate as a yearly rate, and what
is owed with simple or compound interest.

Script: static/t/rate-convert.js; the flat-rate sum is TB.vehb.solveRate in static/t/veh-b-lib.js, shared with
flat-vs-reducing-rate-calculator. Tests: tests/rate_convert.json. State money-lending caps are left out on purpose.
English only (round 84, D7).
"""
from tools.vehicle_basic import VERIFIED  # the day the RBI page below was read (rbi.org.in was not reachable on 27 Dec 2026)

SLUG = "monthly-interest-rate-converter"


def tools(ui):
    fld, fs, seg = ui.fld, ui.fs, ui.seg
    form = (
        fs("The rate you were told",
           ui.sel("how", "How it was said", [
               ("pm", "₹ on every ₹100 a month (or % a month)"), ("pd", "₹ on every ₹100 a day (or % a day)"),
               ("fy", "Flat rate: % a year, paid in EMIs"), ("fm", "Flat rate: % a month, paid in EMIs")])
           + fld("rate", "The number", "“2 rupees interest” is 2", "2", dec=True))
        + fs("The loan",
             fld("amt", "Amount borrowed", "Optional: to see the total you would owe", "50,000")
             + fld("per", "For how long", "Needed for a flat rate", "12", dec=True)
             + seg("unit", "That is in", [("m", "Months"), ("y", "Years"), ("d", "Days")])
             + seg("kind", "If interest is not paid on time", [("simp", "It is only added up"), ("comp", "It earns interest too")],
                   "Simple or compound interest. Ask the lender which. Not used for a flat rate"))
    )
    quick = ui.table(
        ["What you hear", "A year, simple", "A year, if unpaid interest is added to the loan"],
        [["₹1 on ₹100 a month", "12%", "12.68%"], ["₹2 on ₹100 a month", "24%", "26.82%"],
         ["₹3 on ₹100 a month", "36%", "42.58%"], ["₹5 on ₹100 a month", "60%", "79.59%"],
         ["10 paise on ₹100 a day", "36.5%", "44.03%"]])
    return [dict(
        slug=SLUG, group="money", order=16,
        name="Monthly interest rate converter",
        title="2 rupees interest per month: how much is that a year?",
        blurb="Turn “2 rupees a month on every 100”, a daily rate or a flat rate into a yearly rate, and see the total you would owe.",
        desc="What does 2 rupees per month interest mean in a year? Turn a monthly, daily or flat rate into a yearly rate, and "
             "see the total you would owe.",
        keywords=["2 rupees interest per month", "2 rupee interest means", "monthly interest to yearly", "interest per hundred per month",
                  "daily interest rate", "flat rate", "simple interest", "compound interest", "do rupaye sainkda byaj", "byaj calculator"],
        h1="Monthly interest rate converter",
        lede="Someone offers a loan at “2 rupees a month” or “10 paise a day”. Enter the number to see what it is for a year, "
             "and how much you would owe in all.",
        form=form, script="t/rate-convert.js", scripts=("t/loan-lib.js", "t/veh-b-lib.js"),
        example={"how": "pm", "rate": "2", "amt": "50000", "per": "12", "unit": "m", "kind": "simp"},
        empty="Enter the rate you were told, such as 2 for “2 rupees a month on every ₹100”.",
        out_title="The rate for a year",
        who=["salaried", "home", "biz"],
        next=[("debt-payoff-planner", "More than one loan? See which to close first", "en"),
              ("flat-vs-reducing-rate-calculator", "A flat-rate vehicle loan, with fees"),
              ("emi-calculator", "The EMI on a bank loan"),
              ("family-loan-note-generator", "Write a note for a family loan", "en")],
        assume="A month is one-twelfth of a year and a year is 365 days. With a monthly or daily rate, nothing is paid back until the "
               "end. With a flat rate, you repay in equal monthly instalments. Fees are left out.",
        small="Information, not advice. The rate is the one you typed, not a rate we suggest or say is fair. States have their own "
              "rules on money lending; they are not covered here.",
        sections=[
            ("How it works", ui.steps([
                ("By the month", "“2 rupees interest” usually means ₹2 a month on every ₹100. That is 2% a month, and 2 × 12 = 24% a year."),
                ("By the day", "“10 paise a day” on every ₹100 is 0.1% a day, and 0.1 × 365 = 36.5% a year."),
                ("If unpaid interest is added to the loan", "You then pay interest on interest. At 2% a month, 24% becomes 26.82% over a year."),
                ("A flat rate", "The interest is charged on the full loan the whole time, though you pay part of it back every month. The "
                 "page finds the rate that would cost the same if it were charged only on what you still owe."),
            ])),
            ("Quick table", quick),
            ("A worked example", "<p>You borrow ₹50,000 at “2 rupees a month” and pay it all back after 12 months. These are made-up "
             "figures.</p>" + ui.table(
                 ["Step", "Sum", "Amount"],
                 [["Interest for one month", "₹50,000 × 2 ÷ 100", "₹1,000"], ["Interest for 12 months", "₹1,000 × 12", "₹12,000"],
                  ["You owe", "₹50,000 + ₹12,000", "₹62,000"], ["If unpaid interest is added each month", "₹50,000 × 1.02<sup>12</sup>", "₹63,412"]])
             + "<p>A flat rate looks smaller than it is. ₹1,00,000 at a flat 12% a year, repaid in 12 instalments of ₹9,333, really "
               "costs about 21.46% a year.</p>"),
            ("Before you say yes", ui.bullets([
                "Ask three things: is the rate for a day, a month or a year? Is it on the full loan or on what is left? What are the fees?",
                "Get the amount, the rate and the repayment dates in writing, and ask for a receipt each time you pay.",
                "Compare loans by their yearly rate and by the total you repay, not by the monthly number.",
            ])),
            ("Questions", ui.faq([
                ("What does 2 rupees per month interest mean?", "Usually ₹2 a month on every ₹100 you borrow: 2% a month, or 24% a year. "
                 "Ask the lender to confirm it is on ₹100 and for a month."),
                ("What about “2 paise interest”?", "In some places people say 2 paise on every rupee a month. That is the same as ₹2 on "
                 "every ₹100: type 2."),
                ("Is interest on a loan from a friend counted in tax?", "The person who gets the interest usually has to count it as "
                 "income. The " + ui.tool("family-loan-note-generator", "family loan note page") + " has more."),
                ("I already have several loans. What now?", "Use the " + ui.tool("debt-payoff-planner", "debt payoff planner")
                 + " to see which to close first."),
            ])),
        ],
        sources=[
            ("RBI: reset of floating interest rate on EMI-based personal loans, 18 August 2023",
             "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12529"),
        ],
        verified=VERIFIED,
    )]
