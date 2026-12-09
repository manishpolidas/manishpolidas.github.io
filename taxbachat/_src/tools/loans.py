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
             + fld("oded", "Other old-regime deductions", "80D, NPS and the like", "25,000"))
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
            ("Income Tax Department: deductions in each regime (24(b), 80C)",
             "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-1"),
        ],
        verified=VERIFIED,
    )


def tools(ui):
    return [_emi(ui), _prepay(ui), _rentbuy(ui)]
