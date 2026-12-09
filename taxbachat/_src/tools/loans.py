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


def _link(ui, slug, text):
    return ui.tool(slug, text)


def _emi(ui):
    fld, seg, fs, opt = ui.fld, ui.seg, ui.fs, ui.opt
    form = (
        fs("Your loan",
           fld("amt", "Loan amount", "What you borrow, not the price", "25,00,000")
           + fld("rate", "Interest rate, % a year", "As in your sanction letter", "8.5", dec=True)
           + fld("ten", "Tenure", "How long you have to repay", "20", dec=True)
           + seg("unit", "Tenure is in", [("y", "Years"), ("m", "Months")])
           + ui.date("start", "First EMI on", "Optional: shows the table by tax year, April to March, as your lender's "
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
        group="money",
        order=12,
        name="EMI calculator",
        blurb="The EMI on any loan, the interest you pay year by year, and what a rate rise or a prepayment changes.",
        keywords=["emi", "loan", "home loan emi", "car loan emi", "personal loan", "amortisation", "amortization",
                  "schedule", "interest", "tenure", "floating rate", "prepayment"],
        h1="EMI calculator",
        lede="Type the loan, the rate and the tenure to see your EMI, the interest you pay over the loan and a year-by-year "
             "table you can download. Open the extra sections to see what a new rate or a prepayment does.",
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
                "<b>You choose how to absorb it.</b> Under the Reserve Bank's 2023 rules on floating-rate EMI loans, your "
                "lender must let you choose a higher EMI, a longer tenure or a mix of both, and must not stretch the tenure "
                "so far that the EMI stops covering the interest.",
                "<b>A longer tenure costs more.</b> Keeping the EMI after a rise adds months at the end, and each extra "
                "month is mostly interest. Use the section above to compare.",
            ])),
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
            ("RBI: Pre-payment Charges on Loans Directions, 2025",
             "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12878"),
            ("Income Tax Department: deductions in each regime (24(b), 80C, 80EEB)",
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
        + fs("Your prepayment",
             fld("once", "Prepay now", "A one-time amount, paid before your next EMI", "5,00,000")
             + fld("yearly", "Extra every year", "Paid after every 12th EMI from now", "1,00,000")
             + seg("mode", "Use it to", [("ten", "Cut the tenure"), ("emi", "Cut the EMI")],
                   "Lenders cut the tenure unless you ask")
             + fld("fee", "Prepayment charge, %", "Nil on a floating-rate home loan to an individual; a fixed-rate loan can "
                   "carry one", "0", dec=True))
        + fs("Tax and investing",
             seg("regime", "Your tax regime", [("new", "New"), ("old", "Old")], p="regime")
             + fld("salary", "Your salary a year", "Needed for the old regime: gross, before the standard deduction",
                   "18,00,000", p="salary")
             + fld("oded", "Your other old-regime deductions", "80C, 80D, NPS and the rest, without the home loan",
                   "1,50,000")
             + fld("ret", "What investing would earn, % a year after tax", "An assumption, not a forecast; blank means 8",
                   "8", dec=True, val="8"))
    )
    return dict(
        slug="home-loan-prepayment-calculator",
        group="money",
        order=16,
        name="Home loan prepayment calculator",
        blurb="What prepaying your home loan saves in interest and EMIs, the tax deduction it costs, and whether investing "
              "would do better.",
        keywords=["prepay", "prepayment", "part payment", "foreclose", "foreclosure", "home loan", "reduce emi",
                  "reduce tenure", "invest or prepay", "24b"],
        h1="Home loan prepayment calculator",
        lede="Type what you owe and what you could prepay to see the interest and months you save. In the old regime it "
             "also works out the tax deduction you give up, and it compares prepaying with investing the same money.",
        form=form,
        script="t/loan-prepay.js",
        scripts=("t/loan-lib.js",),
        example={"out": "3000000", "rate": "8.5", "left": "18", "once": "500000"},
        css=CSS,
        who=["home", "salaried"],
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
            ("Income Tax Department: deductions in each regime (24(b), 80C)",
             "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-1"),
        ],
        verified=VERIFIED,
    )


def tools(ui):
    return [_emi(ui), _prepay(ui)]
