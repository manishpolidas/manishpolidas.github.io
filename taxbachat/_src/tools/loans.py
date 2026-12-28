"""Loans and homes: EMI, prepaying a home loan, renting or buying, car loans and electric vehicles.

The sums live in static/t/loan-lib.js (EMI and amortisation, monthly reducing balance) and one script per page.
"""

VERIFIED = "2026-12-08"

# Shared by every page here: the chart and the fields that show only for one choice.
CSS = (
    ".loan-ch{margin-top:18px}"
    ".loan-lg{display:flex;flex-wrap:wrap;gap:4px 18px;margin:0 0 6px;font-size:13.5px;color:var(--muted)}"
    ".loan-lg span{display:inline-flex;align-items:center;gap:7px}"
    ".loan-lg i{display:inline-block;width:26px;border-top:3px solid var(--ink)}"
    ".loan-lg i.r{border-top-style:dashed;border-color:var(--accText)}"
    ".loan-svg{display:block;max-width:100%;height:auto;overflow:visible}"
    ".loan-svg .g{stroke:var(--hair);stroke-width:1}"
    ".loan-svg .t{fill:var(--muted);font-size:12px}"
    ".loan-svg .v{fill:var(--ink);font-size:12.5px;font-weight:600}"
    ".loan-svg .mt{fill:var(--ink);font-size:12px;font-weight:600}"
    ".loan-svg .mk{stroke:var(--muted);stroke-width:1;stroke-dasharray:3 3}"
    ".loan-svg polyline{fill:none;stroke-width:2.5;stroke-linejoin:round}"
    ".loan-svg .b{stroke:var(--ink);fill:var(--ink)}"
    ".loan-svg polyline.b{fill:none}"
    ".loan-svg .r{stroke:var(--accText);fill:var(--accText)}"
    ".loan-svg polyline.r{fill:none;stroke-dasharray:7 5}"
    "[data-loan-show][hidden]{display:none}"
)


from tools import _veh_nav

# round-87: ₹30 lakh at 8.5%, 18 years left, EMI kept; each row is a case in tests/loans.json.
PREPAY_WORKED = [
    ["One extra EMI every year", "2 years 9 months", "₹4,96,498"],
    ["₹2,000 extra every month", "2 years 7 months", "₹4,78,133"],
    ["₹2,000 extra every month, raised 10% each year", "4 years", "₹6,57,291"],
]


def _link(ui, slug, text):
    return ui.tool(slug, text)


def _emi(ui):
    fld, seg, fs, opt = ui.fld, ui.seg, ui.fs, ui.opt
    form = (
        fs("Your loan",
           # round-96 F20: kind of loan and three boxes; unit and start keep their names and defaults in a fold, which
           # tools.js opens when a link or saved figures use them. The kind changes the notes and links, never the EMI.
           seg("loan", "Kind of loan", [("any", "Any"), ("home", "Home"), ("car", "Vehicle"), ("pers", "Personal"), ("edu", "Study")])
           + fld("amt", "Loan amount", "What you borrow, not the price", "25,00,000")
           + fld("rate", "Interest rate, % a year", "As in your sanction letter", "8.5", dec=True)
           + fld("ten", "Tenure", "In years, unless you pick months below", "20", dec=True))
        + opt("Months, or a start date",
              seg("unit", "Tenure is in", [("y", "Years"), ("m", "Months")])
              + ui.date("start", "First EMI on", "Shows the table by tax year, April to March, as your lender's "
                        "certificate does"))
        + opt("If the rate changes",
              fld("nrate", "New rate, % a year", "A floating rate moves with the lender's benchmark", "9.25", dec=True)
              + fld("nfrom", "From year", "1 is the loan's first year; leave blank for the second", "2")
              + seg("keep", "You keep", [("emi", "The same EMI"), ("ten", "The same tenure")],
                    "Lenders must let you choose a higher EMI, a longer tenure or a mix"))
        + opt("If you prepay",
              fld("pre", "One-time prepayment", "", "2,00,000")
              + fld("prey", "Paid after year", "3 means just after your 36th EMI; leave blank for year 1", "3")
              + fld("pyr", "Extra every year", "Paid after each year's 12th EMI", "50,000")
              + seg("pmode", "Use it to", [("ten", "Cut the tenure"), ("emi", "Cut the EMI")]))
        # ---- BEGIN round-87 emi-calculator (a loan already running)
        + opt("Already have a loan?",
              fld("rbal", "What you still owe", "The outstanding principal on your latest statement. Leave the boxes at the top blank", "20,00,000")
              + fld("remi", "Your EMI now", "", "20,000")
              + fld("rleft", "EMIs left", "The number of months still to pay, on the same statement", "150")
              + fld("rnew", "New rate, % a year", "Only if the bank is changing your rate: see both ways to take it", "9.5", dec=True),
              "See your real rate")
        # ---- END round-87 emi-calculator
    )
    worked = ui.table(
        ["Step", "Sum", "Result"],
        [["Monthly rate", "8.5% ÷ 12", "0.7083%"],
         ["Number of EMIs", "20 years × 12", "240"],
         ["Growth factor", "1.0070833 multiplied by itself 240 times", "5.4412"],
         ["EMI", "₹25,00,000 × 0.0070833 × 5.4412 ÷ 4.4412", "₹21,696"],
         ["All the EMIs", "₹21,695.58 × 240", "₹52,06,939"],
         ["Interest", "₹52,06,939 − ₹25,00,000", "₹27,06,939"]])
    return dict(
        slug="emi-calculator",
        next=[("home-loan-eligibility-calculator", "How big a home loan you can get"), ("home-loan-tax-calculator", "Tax benefit on the home loan"),
              ("personal-loan-true-cost-calculator", "The true cost of a loan app or no-cost EMI", "en")],  # round-84 personal-loan-true-cost-calculator
        group="money",
        also=["vehicle"],
        order=12,
        name="EMI calculator",
        blurb="The EMI on any loan, the interest you pay year by year, and what a rate rise or a prepayment changes.",
        keywords=["emi", "loan", "home loan emi", "car loan emi", "personal loan", "amortisation", "amortization",
                  "schedule", "interest", "tenure", "floating rate", "prepayment", "what rate am i paying", "bank raised rate"],
        h1="EMI calculator",
        lede="Type the loan, the rate and the tenure to see your EMI and the interest you pay. "
             "Open the extra sections for a new rate or a prepayment.",
        form=form,
        script="t/loan-emi.js",
        scripts=("t/loan-lib.js",),
        example={"amt": "2500000", "rate": "8.5", "ten": "20"},
        css=CSS,
        who=["home", "salaried"],
        related=["home-loan-interest-24b", "home-loan-principal-and-stamp-duty", "education-loan-interest-80e",
                 "electric-vehicle-loan-interest-80eeb"],
        assume="Interest is worked monthly on the reducing balance, as banks do; your lender's rounding can differ by a few "
               "rupees.",
        sections=[
            ("How the EMI is worked out", ui.steps([
                ("Monthly rate", "Divide the yearly rate by 12: 8.5% a year is 0.7083% a month."),
                ("The EMI", "EMI = loan × r × (1 + r)<sup>n</sup> ÷ ((1 + r)<sup>n</sup> − 1), where r is the monthly rate "
                 "and n the number of EMIs. It is the fixed payment that clears the loan exactly in n months."),
                ("Each month", "Interest is the monthly rate on what you still owe. The rest of the EMI repays the loan, "
                 "so the interest share shrinks and the principal share grows."),
                ("The last EMI", "It clears whatever is left, so it can be a little smaller than the rest."),
            ])),
            ("A worked example", f"<p>A ₹25 lakh home loan at 8.5% for 20 years:</p>{worked}"
             "<p>In the first EMI, ₹17,708 is interest (0.7083% of ₹25 lakh) and only ₹3,987 repays the loan. By the last "
             "year almost all of each EMI is principal.</p>"),
            ("When the rate changes", ui.bullets([
                "<b>Floating rates move.</b> Most home loans are linked to a benchmark such as the repo rate, so the rate "
                "changes when the benchmark does.",
                "<b>You choose how to absorb it.</b> Under the Reserve Bank's rules on floating-rate EMI loans (made in 2023; we read the current "
                "version for commercial banks only), your bank must let you choose a higher EMI, a longer tenure or a mix of both, and must not stretch the tenure "
                "so far that the EMI stops covering the interest.",
                "<b>A longer tenure costs more.</b> Keeping the EMI after a rise adds months at the end, and each extra "
                "month is mostly interest. Use the section above to compare.",
            ])),
            # ---- BEGIN round-87 emi-calculator
            ("What rate am I really paying?",
             "<p>Your statement shows three things: what you owe, your EMI and how many EMIs are left. Together they fix the rate. "
             "Open <b>Already have a loan?</b> in the form and type them in.</p>"
             "<p><b>Example.</b> You owe ₹20 lakh, pay ₹20,000 a month and have 150 EMIs left. That is about 6.96% a year. "
             "Now the bank moves you to 8.5%:</p>"
             + ui.table(["", "EMI", "EMIs left", "Interest still to pay"],
                        [["Same EMI", "₹20,000", "175", "₹14,91,318"],
                         ["Same end date", "₹21,691", "150", "₹12,53,651"]])
             + "<p>Paying ₹1,691 more a month saves about ₹2.38 lakh and ends the loan 25 months sooner.</p>"
             + ui.bullets([
                 "<b>You have a choice.</b> When a floating rate is reset on an EMI loan to an individual, the Reserve Bank's rules for "
                 "banks say you must be given the choice of a higher EMI, more EMIs or a mix, and the choice to prepay.",
                 "<b>You should get a statement every quarter.</b> Under the same rules it must show at least the principal and interest "
                 "paid so far, the EMI, the number of EMIs left and the yearly rate.",
                 "<b>Not a bank?</b> We read the rules for commercial banks. For a loan from a finance company, ask it which options "
                 "it gives you.",
             ])),
            # ---- END round-87 emi-calculator
            ("Prepaying", ui.bullets([
                "<b>No charge on most loans to individuals.</b> Lenders can't charge a prepayment penalty on a floating-rate "
                "loan to an individual for a purpose other than business. Fixed-rate loans can carry a charge: check your "
                "loan agreement.",
                "<b>Cut the tenure or the EMI.</b> Cutting the tenure saves more interest; cutting the EMI frees up cash each "
                "month. Banks usually cut the tenure unless you ask.",
                "<b>Is it worth it?</b> On a home loan in the old regime, prepaying also shrinks a tax deduction. The "
                + _link(ui, "home-loan-prepayment-calculator", "home loan prepayment calculator")
                + " weighs that, and compares prepaying with investing the money.",
            ])),
            ("Tax on your loan", ui.bullets([
                "<b>Home loan:</b> interest up to ₹2 lakh a year on the home you live in (section 24(b), now 22) and principal "
                "within ₹1.5 lakh under section 80C (now 123), both in the old regime. See the "
                + _link(ui, "home-loan-tax-calculator", "home loan tax calculator") + ".",
                "<b>Education loan:</b> all the interest, for up to 8 years, under section 80E (now 129), in the old regime. "
                "See the " + _link(ui, "education-loan-80e-calculator", "education loan calculator") + ".",
                "<b>Electric vehicle:</b> up to ₹1.5 lakh of interest a year under section 80EEB, only for loans sanctioned "
                "from 1 April 2019 to 31 March 2023. See the "
                + _link(ui, "ev-tax-benefit-calculator", "EV tax benefit calculator") + ".",
                "<b>Car or personal loan:</b> nothing, unless the money is used for your business or profession. See the "
                + _link(ui, "car-loan-tax-calculator", "car loan tax calculator") + ".",
            ])),
            ("Questions", ui.faq([
                ("Why is so much of my EMI interest at the start?", "Interest is charged on what you still owe, which is "
                 "highest at the start. On a 20-year loan at 8.5%, about 80% of the first EMI is interest; the share falls "
                 "every month."),
                ("Is a longer tenure better?", "It lowers the EMI but raises the total interest. A ₹25 lakh loan at 8.5% costs "
                 "about ₹27 lakh of interest over 20 years and about ₹44 lakh over 30. Take the shortest tenure whose EMI you "
                 "can pay comfortably; you can always prepay later."),
                ("Why is my bank's EMI a few rupees different?", "Lenders round the EMI and some charge interest by the day "
                 "(365 days a year) rather than by the month. The difference is a few rupees a month."),
                ("What is pre-EMI interest?", "On a home still being built, the bank releases the loan in parts and charges "
                 "interest only on what it has released, until full EMIs start. That interest counts for tax in five equal "
                 "parts from the year you get possession."),
            ])),
        ],
        sources=[
            ("RBI: reset of floating interest rate on EMI-based personal loans, 18 August 2023",
             "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12529"),
            # round-87: read 27 December 2026 (VERIFY.md)
            ("RBI: Commercial Banks – Responsible Business Conduct Directions, 2025, paragraph 349 (updated 1 October 2026)",
             "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13140"),
            ("RBI: Pre-payment Charges on Loans Directions, 2025",
             "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12878"),
            ("Income Tax Department: deductions in each regime (24(b), 80C and 80EEB; in the Income-tax Act, 2025, sections 22(1)(b), 123 and 132)",
             "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-1"),
        ],
        verified=VERIFIED,
    )


def _prepay(ui):
    fld, seg, fs = ui.fld, ui.seg, ui.fs
    form = (
        fs("Your loan now",
           fld("out", "What you still owe", "The outstanding principal on your latest loan statement", "30,00,000")
           + fld("rate", "Interest rate, % a year", "", "8.5", dec=True)
           + fld("left", "Years left", "From your statement: 14.5 for 14 years 6 months", "18", dec=True))
        # round-107 H22: the four loan boxes first, the rest folded. Every box keeps its name, default and words; a fold with a
        # figure in it opens by itself (openFilled in static/tools.js).
        + fs("Your prepayment",
             fld("once", "Prepay now", "A one-time amount, paid before your next EMI", "5,00,000"))
        # ---- BEGIN round-87 home-loan-prepayment-calculator (regular extras)
        + ui.opt("Pay a little extra regularly",
                 fld("yearly", "Extra every year", "Paid after every 12th EMI from now", "1,00,000")
                 + ui.chk("xemi", "One extra EMI every year", "Paid with every 12th EMI, at today’s EMI")
                 + fld("xmon", "Extra every month", "On top of each EMI", "2,000")
                 + fld("xup", "Raise the extras each year by, %", "10 turns ₹2,000 a month into ₹2,200 in the second year. It also raises "
                       "“Extra every year” and the extra EMI, not “Prepay now”", "10", dec=True),
                 "Every month or year")
        # ---- END round-87 home-loan-prepayment-calculator
        + ui.opt("Cut the EMI instead, or a charge to prepay",
                 seg("mode", "Use it to", [("ten", "Cut the tenure"), ("emi", "Cut the EMI")],
                     "Lenders cut the tenure unless you ask")
                 + fld("fee", "Prepayment charge, %", "Nil on a floating-rate home loan to an individual; a fixed-rate loan can "
                       "carry one", "0", dec=True))
        + ui.opt("Tax, and prepay or invest",
                 fld("ret", "What investing would earn, % a year after tax", "An assumption, not a forecast; blank means 8",
                     "8", dec=True, val="8")
                 + seg("regime", "Your tax regime", [("new", "New"), ("old", "Old")], p="regime")
                 + fld("salary", "Your salary a year", "Needed for the old regime: gross, before the standard deduction",
                       "18,00,000", p="salary")
                 + fld("oded", "Your other old-regime deductions", "80C, 80D, NPS and the rest (now sections 123 to 154), without the home loan",
                       "1,50,000"),
                 "Old regime, or your own return")
    )
    return dict(
        slug="home-loan-prepayment-calculator",
        group="money",
        order=16,
        name="Home loan prepayment calculator",
        blurb="What prepaying your home loan saves in interest and EMIs, the tax deduction it costs, and whether investing "
              "would do better.",
        keywords=["prepay", "prepayment", "part payment", "foreclose", "foreclosure", "home loan", "reduce emi",
                  "reduce tenure", "invest or prepay", "24b", "one extra emi every year", "step up"],
        h1="Home loan prepayment calculator",
        lede="Type what you owe, the rate, the years left and what you could prepay to see the interest and months you save. Open the "
             "other sections for the tax deduction you give up in the old regime, or to change the return used to compare with investing.",
        form=form,
        script="t/loan-prepay.js",
        scripts=("t/loan-lib.js",),
        example={"out": "3000000", "rate": "8.5", "left": "18", "once": "500000"},
        css=CSS,
        who=["home", "salaried"],
        next=[("loan-closure-document-delay", "Loan fully paid? When your papers must come back", "en")],  # round-89
        related=["home-loan-interest-24b", "home-loan-principal-and-stamp-duty", "joint-home-loan",
                 "house-property-loss-against-salary", "choose-the-cheaper-regime"],
        assume="It assumes the rate stays as it is, treats each 12 EMIs from now as a tax year, and keeps your salary "
               "and deductions as they are today.",
        sections=[
            ("How it works", ui.steps([
                ("Your loan as it stands", "From what you owe, the rate and the years left, we work out your EMI and the "
                 "interest still to come, month by month on the reducing balance."),
                ("With the prepayment", "The prepayment comes straight off what you owe. Keep the EMI and the loan ends "
                 "sooner; or keep the end date and the EMI falls."),
                ("The tax you give up", "In the old regime, interest up to ₹2 lakh a year on the home you live in comes off "
                 "your income. Less interest means a smaller deduction, so some of the saving goes back in tax. While your "
                 "interest is above ₹2 lakh, prepaying costs no deduction at all."),
                ("Prepay or invest", "We follow the same money both ways until the loan would have ended: prepay and invest "
                 "the EMIs you no longer pay, or invest it straight away at the return you expect."),
            ])),
            # ---- BEGIN round-87 home-loan-prepayment-calculator
            ("One extra EMI every year",
             "<p>You don't need a big sum to finish early. Small extras, paid again and again, do a lot. Open <b>Pay a little extra "
             "regularly</b> in the form.</p><p><b>Example.</b> You owe ₹30 lakh at 8.5% with 18 years left. Your EMI is ₹27,164. "
             "You keep the EMI and add:</p>"
             + ui.table(["What you add", "Loan ends sooner by", "Interest saved"], PREPAY_WORKED)
             + "<p>This is before tax: in the old regime a smaller interest deduction can take back part of the saving.</p>"),
            # ---- END round-87 home-loan-prepayment-calculator
            ("Which wins", ui.bullets([
                "<b>Prepaying earns the loan's rate, for sure.</b> Every rupee prepaid stops interest at your loan's rate, "
                "after tax. On an 8.5% loan that is like a fixed deposit at about 8.8% a year (monthly interest compounds), "
                "tax-free in the new regime.",
                "<b>Investing has to beat that, after tax.</b> Equity funds have often done so over long periods, but not "
                "every year and not with certainty. Debt funds and deposits, after tax, usually don't.",
                "<b>The old regime narrows the gap.</b> If your interest is under ₹2 lakh, the deduction cuts the loan's real "
                "cost by your tax rate, to about 5.8% on an 8.5% loan at the 31.2% rate.",
                "<b>Keep an emergency fund first.</b> Money prepaid can't be taken back out without a new loan.",
            ])),
            ("The rules", ui.bullets([
                "<b>No penalty on floating rates.</b> Under the Reserve Bank's rules, banks and housing finance companies "
                "can't charge for prepaying a floating-rate loan taken by an individual for anything other than business, "
                "in part or in full. A fixed-rate loan can carry a charge, set out in your loan agreement.",
                "<b>Interest deduction.</b> Up to ₹2 lakh a year of interest on a loan for the home you live in, in the old "
                "regime only (section 24(b), now 22). On a let-out home all the interest comes off its rent in both regimes.",
                "<b>Principal.</b> Repayments, prepayments included, count under section 80C (now 123) within its ₹1.5 lakh "
                "limit, again in the old regime only.",
                "<b>Cut the tenure or the EMI.</b> Ask your lender in writing which you want. Cutting the tenure saves more "
                "interest.",
            ])),
            ("Mistakes to avoid", ui.bullets([
                "Comparing the loan's rate with an investment's return before tax. Compare after tax on both sides.",
                "Prepaying while your interest is above ₹2 lakh and thinking you lose a deduction: you don't, until it "
                "drops below.",
                "Emptying your emergency fund to prepay.",
                "Prepaying a cheap loan while you carry a costly one: clear credit cards and personal loans first.",
            ])),
            ("Questions", ui.faq([
                ("Should I cut the tenure or the EMI?", "Cutting the tenure saves more interest because the loan is gone "
                 "sooner. Cut the EMI if you need the monthly room, for example before a pay cut or a new expense."),
                ("Is it better to prepay early in the loan?", "Yes. Early on most of each EMI is interest, so a rupee prepaid "
                 "then stops interest for longer."),
                ("Does prepaying change my tax in the new regime?", "No. The new regime gives no deduction for interest or "
                 "principal on the home you live in, so the whole interest saving is yours."),
                ("Can I claim the prepayment under 80C?", "Yes, in the old regime, as repayment of the loan's principal, but "
                 "only within the ₹1.5 lakh limit it shares with EPF, PPF, insurance and the rest."),
            ])),
        ],
        sources=[
            ("RBI: Pre-payment Charges on Loans Directions, 2025",
             "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12878"),
            ("RBI: reset of floating interest rate on EMI-based personal loans, 18 August 2023",
             "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12529"),
            ("Income Tax Department: deductions in each regime (24(b) and 80C; in the Income-tax Act, 2025, sections 22(1)(b) and 123)",
             "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-1"),
        ],
        verified=VERIFIED,
    )


def _rentbuy(ui):
    fld, seg, fs = ui.fld, ui.seg, ui.fs
    form = (
        fs("The home",
           fld("price", "Price of the home", "The agreement value", "80,00,000")
           + fld("down", "Down payment", "What you pay from savings; the rest is the loan", "16,00,000")
           + fld("stamp", "Stamp duty and registration, % of the price", "Set by your state, often 5% to 8% in all; "
                 "blank means 7", "7", dec=True, val="7")
           + fld("maint", "Maintenance and property tax, a year", "Society charges plus the municipal tax", "48,000"))
        + fs("The loan",
             fld("rate", "Interest rate, % a year", "", "8.5", dec=True)
             + fld("ten", "Tenure in years", "", "20", dec=True))
        + fs("Renting instead",
             fld("rent", "Rent for a similar home, a month", "", "25,000")
             + fld("rise", "Rent and maintenance rise, % a year", "Blank means 5", "5", dec=True, val="5"))
        + fs("What you expect",
             fld("app", "The home's price rises, % a year", "An assumption, not a forecast; blank means 5", "5", dec=True,
                 val="5")
             + fld("ret", "Investments earn, % a year after tax", "What the down payment and monthly savings would earn; "
                   "blank means 8", "8", dec=True, val="8")
             + fld("sell", "Costs of selling, % of the price", "Brokerage and the like; blank means 2", "2", dec=True,
                   val="2")
             + fld("yrs", "Years to compare", "How long you'd stay, up to 40", "20", val="20"))
        + fs("Your income, for the tax effects",
             fld("salary", "Your salary a year", "Gross, with any HRA; blank compares before tax", "24,00,000", p="salary")
             + fld("basic", "Basic pay and DA a year", "For the HRA exemption", "12,00,000", p="basic")
             + fld("hra", "HRA in your salary, a year", "Blank if you get none", "6,00,000", p="hra")
             + seg("city", "You live in", [("metro", "One of 8 big cities"), ("other", "Elsewhere")],
                   "Mumbai, Delhi, Kolkata, Chennai, Bengaluru, Hyderabad, Pune or Ahmedabad", p="city")
             + fld("c80", "80C you already use", "EPF, PPF, insurance, school fees; the home's principal can fill the rest",
                   "1,00,000")
             + fld("oded", "Other old-regime deductions", "80D, NPS and the like (now sections 124 to 154)", "25,000"))
    )
    taxes = ui.bullets([
        "<b>Interest.</b> Up to ₹2 lakh a year of interest on the loan for the home you live in comes off your income, in the "
        "old regime only (section 24(b), now 22). The new regime gives nothing for it.",
        "<b>Principal, stamp duty and registration.</b> They count under section 80C (now 123), within its ₹1.5 lakh limit "
        "shared with EPF, PPF and the rest, in the old regime only. Stamp duty counts in the year you pay it.",
        "<b>HRA.</b> While you rent, part of the HRA in your salary is tax-free in the old regime: the least of the HRA, rent "
        "minus 10% of basic pay and DA, and 50% of basic and DA in the eight big cities (40% elsewhere). Move into a home you "
        "own and that exemption goes.",
        "<b>Selling.</b> Held for more than 2 years, the gain is taxed at 12.5% without indexation (section 112, now 197); "
        "sooner, at your slab rate. Stamp duty and registration are part of the cost. Reinvest the gain in another home and "
        "section 54 (now 82) can exempt it.",
        "<b>Selling within five years.</b> Sell before five years from the end of the tax year you got possession and the "
        "principal and stamp duty claimed under 80C are added back to your income that year.",
    ])
    worked = ui.table(
        ["", "Buy", "Rent and invest"],
        [["Up front", "₹16 lakh down + ₹5.6 lakh stamp duty", "₹21.6 lakh invested"],
         ["Year 1 spending", "EMIs ₹6,66,488 + maintenance ₹48,000", "Rent ₹3,00,000; ₹4,14,488 more invested"],
         ["After 20 years", "Home ₹2.12 crore − 2% to sell = ₹2.08 crore", "Investments ₹2.42 crore"],
         ["Ahead by", "", "₹33.9 lakh"]])
    return dict(
        slug="rent-vs-buy-calculator",
        next=[("home-loan-tax-calculator", "Tax benefit on the home loan"), ("emi-calculator", "Work out the EMI"),
              ("home-loan-eligibility-calculator", "How big a home loan you can get")],
        group="money",
        order=14,
        name="Rent vs buy calculator",
        blurb="Year by year, whether buying a home with a loan or renting and investing leaves you richer, with the tax "
              "effects of each.",
        keywords=["rent or buy", "buy or rent", "house", "flat", "home loan", "hra", "stamp duty", "property",
                  "net worth", "break-even", "appreciation"],
        h1="Rent vs buy calculator",
        lede="Compare buying a home with a loan against renting a similar one and investing what you don't spend. It shows "
             "what each leaves you with every year, the year buying pulls ahead, and the tax on both sides: home-loan "
             "deductions, the HRA you give up and capital gains when you sell.",
        form=form,
        script="t/loan-rentbuy.js",
        scripts=("t/loan-lib.js",),
        layout="stack",
        example={"price": "8000000", "down": "1600000", "maint": "48000", "rate": "8.5", "ten": "20", "rent": "25000",
                 "salary": "2400000", "basic": "1200000", "hra": "600000", "c80": "100000"},
        css=CSS,
        who=["home", "tenant", "salaried"],
        related=["home-loan-interest-24b", "home-loan-principal-and-stamp-duty", "hra-exemption",
                 "hra-and-home-loan-together", "section-54-new-house", "long-term-holding-periods",
                 "choose-the-cheaper-regime"],
        assume="Price rises, rent rises and returns are assumptions, not forecasts. Tax uses today's slabs and your salary "
               "as it is now.",
        sections=[
            ("How it works", ui.steps([
                ("The same money both ways", "If you buy, you pay the down payment, stamp duty and registration, then EMIs, "
                 "maintenance and property tax. If you rent, the cash you'd have put down is invested instead, and you pay "
                 "rent."),
                ("Whoever spends less invests the rest", "Each month we compare what the two cost, tax included. The cheaper "
                 "side invests the difference at the return you expect. Once the loan is paid off, the buyer usually spends "
                 "less and starts investing."),
                ("Net worth if you stopped that year", "For buying: the home's value, less selling costs, the loan left and "
                 "the tax on selling, plus any investments. For renting: the investments."),
                ("Break-even", "The first year from which buying stays ahead. If it never does within the years you chose, "
                 "renting wins on these assumptions."),
            ])),
            ("A worked example", "<p>An ₹80 lakh flat with ₹16 lakh down, 7% stamp duty and registration, ₹48,000 a year of "
             "maintenance and a loan at 8.5% for 20 years (EMI ₹55,541), against ₹25,000 a month of rent rising 5% a year. "
             "The home gains 5% a year and investments earn 8% after tax; before income tax:</p>" + worked +
             "<p>Renting comes out ahead here because the rent is 3.75% of the price a year while the loan costs 8.5%. If "
             "the flat gains 6% a year instead of 5%, buying pulls ahead in year 16. Add your salary to see how the tax "
             "breaks change it.</p>"),
            ("The tax on each side", taxes),
            ("Mistakes to avoid", ui.bullets([
                "Comparing the EMI with the rent. Part of the EMI repays the loan and builds what you own; the interest, "
                "maintenance and stamp duty are the real costs to set against rent.",
                "Forgetting what the down payment would have earned. ₹20 lakh invested at 8% a year doubles in about 9 years.",
                "Assuming prices only rise. In many cities they have stayed flat for years at a time. Try 2% or 3% and see.",
                "Leaving out stamp duty and selling costs. Together they are often 7% to 10% of the price, which is why "
                "buying for a few years rarely pays.",
                "Counting the home-loan deductions in the new regime. They work only in the old regime, and many salaried "
                "people pay less tax in the new one anyway.",
            ])),
            ("Questions", ui.faq([
                ("Can I claim HRA and home-loan interest together?", "Yes, if you rent where you live and own a home "
                 "elsewhere, or one still being built, in the old regime. This calculator assumes you move into the home you "
                 "buy, so the HRA exemption stops."),
                ("Why does renting often win at first?", "Buying starts with stamp duty, registration and, if you sold, "
                 "selling costs: money that's gone. The home has to gain enough to cover those, and the interest, before "
                 "buying catches up."),
                ("What return should I expect on investments?", "No one knows. Use what you'd really earn after tax on the "
                 "mix you'd hold: deposits and debt funds give less, equity funds have given more over long periods but with "
                 "big swings. Try a few values."),
                ("Does this count the rent I'd save on a home I own?", "Yes, in effect: the buyer pays no rent, and that is "
                 "what lets the buyer's spending fall below the renter's once the loan is paid off."),
                ("What about a home that is still being built?", "This assumes you move in now. With a home under "
                 "construction you pay rent and EMIs together, and interest before possession is deducted in five parts "
                 "from the year you get possession."),
            ])),
        ],
        sources=[
            ("Income Tax Department: deductions in each regime (24(b) and 80C; in the Income-tax Act, 2025, sections 22(1)(b) and 123)",
             "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-1"),
        ],
        verified=VERIFIED,
    )


RULES_SRC = ("Income-tax Rules, 2026 (Gazette notification of 20 March 2026): rule 15 (perquisites), rule 25 and Appendix I "
             "(depreciation)",
             "https://www.incometaxindia.gov.in/documents/d/guest/en-notified-it-rules-2026-20-03-2026-pdf")
ACT_SRC = ("Income-tax Act, 2025 (Gazette of India): sections 32, 33, 132 and 202",
           "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
GST_SRC = [("CBIC: GST rates, including Notification 9/2025-Central Tax (Rate), in force from 22 September 2025",
            "https://cbic-gst.gov.in/gst-goods-services-rates.html"),
           ("GST Council: FAQs on the 56th Council meeting (rates on cars and electric vehicles)",
            "https://gstcouncil.gov.in/sites/default/files/2025-09/faq.pdf")]


def _car(ui):
    fld, seg, fs, opt, chk = ui.fld, ui.seg, ui.fs, ui.opt, ui.chk
    form = (
        fs("The car and the loan",
           fld("price", "Price of the car", "What you pay in all, GST and registration included", "15,00,000")
           + fld("down", "Down payment", "The rest is the loan", "3,00,000")
           + fld("rate", "Interest rate, % a year", "", "9.5", dec=True)
           + fld("ten", "Tenure in years", "", "5", dec=True)
           + fld("run", "Fuel, insurance and upkeep, a year", "Optional; counted for business use and for the lease "
                 "comparison", "60,000"))
        + fs("How you use the car",
             seg("use", "The car is for", [("own", "Own use"), ("work", "Business use")],
                 "Business use includes a profession; a salaried person's car is own use")
             + fld("share", "Share used for work, %", "Only for business or professional use: from your logbook", "60",
                   dec=True)
             + chk("ev", "It is a battery electric car", "Depreciation is 40% instead of 15%")
             + chk("late", "Used for under 180 days before 31 March", "A car you start using late in the year gets half "
                   "the depreciation in year 1")
             + chk("pres", "I pay tax under section 58 (old 44AD or 44ADA)", "Presumptive tax: there is no separate deduction"))
        + fs("Your tax",
             seg("regime", "Your tax regime", [("new", "New"), ("old", "Old")], p="regime")
             + fld("inc", "Your taxable income before the car", "For business use: profit plus any other income after "
                   "your other deductions, a year. It sets the tax the car saves", "20,00,000"))
        + opt("If your employer offers a car lease instead",
              fld("lease", "What the lease takes from your pay, a month", "Rental, insurance and upkeep, and fuel if the "
                  "employer pays it", "30,000")
              + seg("lpay", "Running costs for private trips are paid by", [("emp", "Your employer"), ("you", "You")])
              + seg("cc", "The car", [("small", "Up to 1.6 litres, or electric"), ("big", "Over 1.6 litres")])
              + chk("drv", "The employer also provides a chauffeur")
              + fld("salary", "Your salary a year", "Gross, before the standard deduction", "24,00,000", p="salary")
              + fld("oded", "Your other old-regime deductions", "Used only in the old regime", "1,50,000")
              + fld("yrs", "Compare over, years", "Blank: the loan's tenure", "5", dec=True)
              + fld("resale", "Resale value at the end, % of the price", "An assumption; blank means the car loses 15% "
                    "of its value each year", "", dec=True)))
    worked = ui.table(
        ["Year 1", "Sum", "Amount"],
        [["Loan", "₹15,00,000 − ₹3,00,000", "₹12,00,000"],
         ["EMI", "9.5% a year for 60 months", "₹25,202"],
         ["Interest in year 1", "First 12 EMIs", "₹1,05,575"],
         ["Depreciation", "15% of ₹15,00,000", "₹2,25,000"],
         ["Running costs", "Fuel, insurance and upkeep", "₹60,000"],
         ["Total on the work share", "(₹1,05,575 + ₹2,25,000 + ₹60,000) × 60%", "₹2,34,345"],
         ["Tax saved at 20.8%", "₹2,34,345 × 20% × 1.04 cess", "₹48,744"]])
    return dict(
        slug="car-loan-tax-calculator",
        group="money",
        also=["vehicle"],
        order=18,
        name="Car loan tax calculator",
        blurb="The EMI and interest on a car loan, what business use lets you deduct, and buying against a car leased "
              "through your employer.",
        keywords=["car loan", "auto loan", "vehicle loan", "car emi", "company car", "car lease", "depreciation",
                  "business use of car", "car for professional use", "gst on car", "input tax credit car"],
        h1="Car loan tax calculator",
        lede="See the EMI and interest on a car loan, and whether any of it saves tax. A car for your own use gets nothing. "
             "Used for business or a profession, the work share of interest, depreciation and running costs can be "
             "claimed. It also compares buying with a lease through your employer.",
        form=form,
        script="t/loan-car.js",
        scripts=("t/loan-lib.js",),
        layout="stack",
        example={"price": "1500000", "down": "300000", "rate": "9.5", "ten": "5", "use": "work", "share": "60",
                 "run": "60000", "inc": "2000000"},
        css=CSS,
        who=["biz", "salaried"],
        related=["business-expenses", "depreciation-and-the-180-day-rule", "gst-input-tax-credit",
                 "car-from-your-employer", "electric-vehicle-loan-interest-80eeb"],
        assume="Interest is worked monthly on the reducing balance. For business use, each loan year is a tax year and "
               "the car is the only asset in its depreciation block; tax is at slab rates on the income you enter.",
        sections=[
            ("How it works", ui.steps([
                ("The loan", "From the price, your down payment, the rate and the tenure we work out the EMI and the interest "
                 "month by month on the reducing balance."),
                ("Your own use", "No deduction. The interest on a loan for a car you use for yourself, and the car's cost, "
                 "are personal expenses in both regimes."),
                ("Business or professional use", "The work share of the interest, of the depreciation and of the running costs "
                 "is a business expense. We take them year by year and work out the tax each year's deduction saves."),
                ("A lease through your employer", "Add the lease to compare. The employer's car is taxed as a flat monthly "
                 "perquisite instead of its cost, and the lease comes out of your pay before tax."),
            ])),
            ("A worked example", "<p>A ₹15 lakh car, ₹3 lakh down, a loan at 9.5% for 5 years, used 60% for work by a consultant "
             "with ₹20 lakh of taxable income in the new regime:</p>" + worked +
             "<p>Over the five years the same sums come to ₹3,12,134 of interest and ₹10.4 lakh of depreciation, of which "
             "60% is claimed. The car costs the same whatever you do: the deduction only returns part of it as tax saved.</p>"),
            ("The rules", ui.bullets([
                "<b>Personal use.</b> Nothing is deductible. There is no section for the interest on a car or personal loan.",
                "<b>Interest.</b> Interest on a loan for a business or professional asset is a business expense (section "
                "36(1)(iii), now 32 of the Income-tax Act, 2025), but not for the period before the asset is put to use.",
                "<b>Depreciation.</b> Motor cars are written down at 15% a year on their written-down value; electrically "
                "operated vehicles at 40%; cars used in a business of running them on hire, at 30% (Appendix I to the "
                "Income-tax Rules, 2026, under section 32, now 33). A car put to use for under 180 days in the year it is "
                "bought gets half the rate that year.",
                "<b>Part private use.</b> Only the fair share used for the business is allowed; the assessing officer fixes it "
                "from how the car is used. Keep a logbook.",
                "<b>No GST credit.</b> GST on a car for carrying people (up to 13 seats) is blocked credit under section "
                "17(5)(a) of the CGST Act, except when the car is resold, or used to carry passengers for hire or to teach "
                "driving. So GST is part of the cost you depreciate.",
                "<b>Presumptive tax.</b> Under section 58 (old 44AD or 44ADA) there is no separate depreciation or interest deduction.",
            ])),
            ("Mistakes to avoid", ui.bullets([
                "Claiming the whole car when you also use it privately. Claim the work share and keep a logbook.",
                "Claiming depreciation and the interest on a personal car as a salaried employee. A salary is not business "
                "income.",
                "Counting the GST as recoverable. For most businesses it is not.",
                "Forgetting the 180-day rule. A car bought in December still gets half a year's depreciation in year 1.",
                "Treating a company lease as free. You pay for it out of your pay; only the tax is lower.",
            ])),
            ("Questions", ui.faq([
                ("Can a salaried person claim the interest on a car loan?", "No. A salary has no deduction for a car. If you "
                 "also run a business or practise a profession and use the car for it, you can claim the work share against "
                 "that income."),
                ("What about an electric car?", "An electric vehicle loan sanctioned between 1 April 2019 and 31 March 2023 "
                 "has its own interest deduction, and an electric car is depreciated at 40% for business. See the "
                 + ui.tool("ev-tax-benefit-calculator", "EV tax benefit calculator") + "."),
                ("Is a company car lease really cheaper?", "Often, because the lease comes out of your pay before tax and you "
                 "are taxed on a small flat value instead. But you give the car back, so compare with what you could sell "
                 "your own car for. The comparison above works it out."),
                ("What happens when I sell the car?", "The sale price comes off the block's written-down value. A gain or "
                 "loss arises only when the block is sold out. Ask your accountant."),
                ("Is a loan taken before the car is delivered deductible?", "Not for the period before the car is put to use. "
                 "Interest in that period is added to the car's cost instead."),
            ])),
        ],
        sources=[RULES_SRC, ACT_SRC] + GST_SRC,
        verified=VERIFIED,
    )


def _ev(ui):
    fld, seg, fs, chk = ui.fld, ui.seg, ui.fs, ui.chk
    show = lambda m, inner: f'<div data-loan-show="{m}">{inner}</div>'
    form = (
        fs("What do you want to work out?",
           ui.sel("mode", "Choose one", [("loan", "EV loan interest"), ("emp", "EV from my employer"),
                                         ("biz", "EV for my business"), ("gst", "Price and GST")]))
        + show("loan", fs("Your electric vehicle loan",
                          ui.date("sdate", "Loan sanctioned on", "From your sanction letter; only loans sanctioned from "
                                  "1 April 2019 to 31 March 2023 qualify", val="2022-08-15")
                          + fld("out", "What you owe on 1 April 2026", "The outstanding principal", "6,00,000")
                          + fld("rate", "Interest rate, % a year", "", "9", dec=True)
                          + fld("left", "Years left", "3.5 for 3 years 6 months", "4", dec=True)))
        + show("emp", fs("The car from your employer",
                         seg("euse", "You use it", [("part", "For work and privately"), ("official", "Only for work")],
                             "Only for work needs a log and your employer's certificate")
                         + seg("epay", "Fuel, charging and upkeep for private trips are paid by",
                               [("emp", "Your employer"), ("you", "You")])
                         + chk("drv", "The employer also provides a chauffeur")
                         + fld("elease", "If it is leased out of your pay: the lease, a month", "Optional; shows the "
                               "tax the lease saves", "")))
        + show("biz", fs("Your electric vehicle",
                         fld("cost", "Price you paid", "GST included: a business can't claim credit for it on a car",
                             "15,00,000")
                         + fld("share", "Share used for work, %", "From your logbook", "60", dec=True)
                         + fld("inc", "Your taxable income before the vehicle", "A year; optional. It lets us work out "
                               "the tax saved", "20,00,000")
                         + fld("yrs", "Years to show", "Blank means 5", "5")
                         + chk("late", "Used for under 180 days before 31 March", "Half the depreciation in year 1")
                         + chk("pres", "I pay tax under section 58 (old 44AD or 44ADA)")))
        + show("gst", fs("The price",
                         fld("gprice", "The electric vehicle's price", "", "12,00,000")
                         + seg("gbasis", "The price you typed", [("incl", "Includes 5% GST"), ("ex", "Is before GST")])))
        + show("loan emp biz", fs("Your tax",
                                   show("emp biz", seg("regime", "Your tax regime", [("new", "New"), ("old", "Old")], p="regime"))
                                   + show("loan emp", fld("salary", "Your salary a year", "Gross, before the standard "
                                                           "deduction", "24,00,000", p="salary")
                                                      + fld("oded", "Your other old-regime deductions", "80C, 80D, NPS and "
                                                            "the rest (now sections 123 to 154)", "1,50,000"))))
    )
    return dict(
        slug="ev-tax-benefit-calculator",
        group="money",
        also=["vehicle"],
        order=20,
        name="EV tax benefit calculator",
        blurb="What an electric vehicle saves in tax: loan interest, an employer's EV, depreciation for business use, and "
              "the GST rate against petrol and diesel cars.",
        desc="EV tax benefit calculator: what an electric vehicle saves through loan interest, an employer’s EV, "
             "business depreciation and GST against petrol and diesel cars.",
        keywords=["electric vehicle", "ev", "electric car", "80eeb", "ev loan", "ev tax", "ev depreciation", "gst on ev",
                  "company ev", "electric scooter", "132"],
        h1="EV tax benefit calculator",
        lede="Pick what you want to check: the interest deduction on an EV loan, how an EV from your employer is taxed, "
             "the depreciation on an EV used for business, or the GST on its price against a petrol or diesel car.",
        form=form,
        script="t/loan-ev.js",
        scripts=("t/loan-lib.js",),
        example={"mode": "loan", "sdate": "2022-08-15", "out": "600000", "rate": "9", "left": "4", "salary": "2400000",
                 "oded": "150000"},
        css=CSS,
        who=["salaried", "biz"],
        related=["electric-vehicle-loan-interest-80eeb", "car-from-your-employer", "depreciation-and-the-180-day-rule",
                 "gst-input-tax-credit", "choose-the-cheaper-regime"],
        assume="Each calculation takes tax year 2026-27 as it stands and treats each 12 months as a tax year; tax is at "
               "today's slabs on the income you enter.",
        sections=[
            ("What an electric vehicle can save", ui.bullets([
                "<b>Interest on the loan.</b> An individual, on a loan from a bank or finance company: up to ₹1.5 lakh a year, "
                "only on loans sanctioned from 1 April 2019 to 31 March 2023, in the old regime only (section 80EEB, now 132).",
                "<b>A car from your employer.</b> A salaried employee: a flat ₹5,000 a month for private use when the employer "
                "pays the running costs, whatever the size of the electric car; ₹2,000 if you pay (rule 15(3)).",
                "<b>Depreciation.</b> A business or professional person: 40% a year of the written-down value, against 15% for "
                "a petrol or diesel car (Appendix I to the Income-tax Rules, 2026).",
                "<b>GST.</b> Everyone who buys one: 5%, against 18% or 40% on petrol and diesel cars.",
            ])),
            ("How it works", ui.steps([
                ("Choose the question", "Use the list at the top: each of the four has its own few figures."),
                ("The loan", "For an EV loan we work out the interest in 2026-27 from what you owe on 1 April 2026, and "
                 "check the sanction date. We then compare your tax in the old regime, with and without the deduction, with "
                 "the new regime."),
                ("The employer's EV", "We take the flat value in rule 15(3) of the Income-tax Rules, 2026 and the tax it adds."),
                ("Business use", "We depreciate the work share at 40% against 15% and show each year's tax saved."),
                ("The price", "We work the GST at 5% and show what 18% and 40% would be on the same price before GST."),
            ])),
            ("The interest deduction", ui.bullets([
                "<b>Which loans.</b> A loan from a bank or non-bank finance company, to an individual, to buy an electric "
                "vehicle, sanctioned between 1 April 2019 and 31 March 2023.",
                "<b>How much.</b> The interest paid in the year, up to ₹1,50,000, every year until the loan is repaid.",
                "<b>Which vehicles.</b> One that runs only on an electric motor with a traction battery, including electric "
                "cars, scooters and three-wheelers. A hybrid doesn't count.",
                "<b>Old regime only.</b> Section 202 of the 2025 Act shuts out this deduction in the new regime.",
                "<b>Once only.</b> If the interest is claimed as a business expense, it can't be claimed here too.",
                "<b>New loans.</b> A loan sanctioned after 31 March 2023 gets no deduction.",
            ])),
            ("An EV from your employer", ui.bullets([
                "<b>The rule.</b> For a car the employer owns or hires and you use partly privately, rule 15(3) of the "
                "Income-tax Rules, 2026 sets the value at ₹5,000 a month when the employer pays running costs and the car has "
                "an engine up to 1.6 litres <i>or is electric</i>: the electric column applies however large the car.",
                "<b>You pay for private running.</b> ₹2,000 a month for the same cars.",
                "<b>A chauffeur.</b> ₹3,000 a month more, if the employer provides one.",
                "<b>Only for work.</b> No value at all, if the employer keeps a log of the journeys and certifies the car was "
                "used wholly and exclusively for official duties.",
            ])),
            ("Business use and GST", ui.bullets([
                "<b>Depreciation.</b> Electrically operated vehicles, battery or fuel-cell powered, are written down at 40% a "
                "year. Petrol and diesel cars get 15%. Only the work share counts, and half the rate applies in the first "
                "year if the vehicle was used for under 180 days.",
                "<b>GST on the price.</b> Electric vehicles carry 5%. Since 22 September 2025, petrol, LPG or CNG cars up to "
                "1,200 cc and diesel cars up to 1,500 cc, both no more than 4,000 mm long, carry 18%; other cars, SUVs "
                "included, carry 40%. The compensation cess ended.",
                "<b>No credit.</b> A business can't claim input tax credit on the GST paid on a car for carrying people, "
                "electric or not (section 17(5)(a) of the CGST Act), except when it is resold or used for passenger hire or "
                "driving lessons.",
                "<b>Road tax</b> and registration are state matters. Many states waive or cut them for EVs, for a limited "
                "time: check your state's transport department.",
            ])),
            _veh_nav.ev_tips(ui),
            ("Questions", ui.faq([
                ("I took an EV loan in 2025. Is there a deduction?", "No. Only loans sanctioned between 1 April 2019 and "
                 "31 March 2023 qualify. You still gain through the 5% GST and any state road-tax waiver."),
                ("Can I claim the deduction for a two-wheeler?", "Yes, if it is an electric vehicle as the law defines it, "
                 "and the loan was sanctioned in the window."),
                ("Should I switch to the old regime for this?", "Only if the old regime, with this deduction and your others, "
                 "costs less than the new one. The loan mode of this calculator compares them."),
                ("Is an EV from my employer cheaper than buying?", "Usually, for the tax: the flat value is small. But you "
                 "give the car back. Compare with the " + ui.tool("car-loan-tax-calculator", "car loan tax calculator") + "."),
                ("Why isn't there an EV subsidy here?", "Central and state subsidies change often and have their own "
                 "conditions. Check the scheme on the maker's or the government's site."),
            ])),
        ],
        sources=[ACT_SRC, RULES_SRC] + GST_SRC + [
            ("Income Tax Department: the electric vehicle interest deduction, section 132 of the Income-tax Act, 2025",
             "https://www.incometaxindia.gov.in/w/section-132-94")],
        verified=VERIFIED,
    )


def tools(ui):
    return [_emi(ui), _prepay(ui), _rentbuy(ui), _car(ui), _ev(ui)]
