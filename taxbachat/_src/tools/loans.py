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


def tools(ui):
    return [_emi(ui)]
