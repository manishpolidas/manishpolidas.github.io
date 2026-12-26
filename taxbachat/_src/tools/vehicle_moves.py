from tools import _veh_nav
"""Vehicle loans: the moves on a loan you have or are choosing: prepaying or foreclosing, moving it to another lender,
and comparing offers.

The sums live in static/t/loan-lib.js (EMI and amortisation) and static/t/veh-m-lib.js (rates from cash flows), with one
script per page. Charges, fees and lock-ins are inputs with examples: they come from the loan agreement, not from us.
"""

VERIFIED = "2026-12-14"

CSS = (
    "[data-loan-show][hidden]{display:none}"
    "#tx h3{margin:18px 0 8px;font-size:16px}"
    "#ttable tr.mu td{color:var(--muted)}"
)

RBI_PREPAY = ("RBI: Pre-payment Charges on Loans Directions, 2025", "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12878")

TYPE = [("car", "Car"), ("two", "Two-wheeler"), ("comm", "Commercial vehicle"), ("used", "Used vehicle")]
CHECK = "Check your loan agreement."


def _prepay(ui):
    fld, seg, fs, opt = ui.fld, ui.seg, ui.fs, ui.opt
    show = lambda m, inner: f'<div data-loan-show="{m}">{inner}</div>'
    form = (
        fs("Your loan",
           seg("type", "Vehicle", TYPE, "Only changes the notes, not the sums")
           + seg("src", "You know", [("out", "What you still owe"), ("orig", "The original loan")])
           + show("out", fld("out", "What you still owe", "The outstanding principal on your latest statement", "4,00,000")
                  + fld("left", "Months left", "EMIs still to pay", "36"))
           + show("orig", fld("orig", "Loan you took", "The amount borrowed", "6,00,000")
                  + fld("ten", "Tenure, months", "As in your loan agreement", "60")
                  + fld("paid", "EMIs paid so far", "We work out what you owe from this", "24"))
           + fld("rate", "Interest rate, % a year", "A reducing-balance rate; a flat rate is not the same, see the offer comparison", "10", dec=True))
        + fs("Your prepayment",
             fld("once", "One-time prepayment", "Paid after the EMI number below", "1,00,000")
             + fld("at", "Paid after EMI number", "0 means now, before your next EMI", "0")
             + fld("mon", "Extra every month", "Added to each EMI", "")
             + fld("yr", "Extra every year", "Paid after every 12th EMI from now", "")
             + fld("fore", "Or close the loan after EMI number", "Pays everything left in that month; blank means no foreclosure", "")
             + seg("mode", "Use part-payments to", [("ten", "Cut the tenure"), ("emi", "Cut the EMI")],
                   "Lenders usually cut the tenure unless you ask"))
        + fs("Charges",
             fld("fee", "Prepayment or foreclosure charge, %", "Of each amount prepaid. " + CHECK, "4", dec=True)
             + fld("gst", "GST on the charge, %", "Usually charged on such fees: 18 here, but edit it to match your statement", "", dec=True, val="18")
             + fld("lock", "Lock-in left, months", "No prepayment before this many months from now. " + CHECK, "0"))
        + opt("Compare with investing",
              fld("ret", "What investing would earn, % a year after tax", "An assumption, not a forecast; blank means 7", "7", dec=True, val="7"))
    )
    return dict(
        slug="vehicle-loan-prepayment-calculator",
        group="vehicle",
        order=10,
        name="Vehicle loan prepayment calculator",
        title="Vehicle loan prepay and foreclosure calculator",  # room for the year (seo-titles-data)
        desc="Vehicle loan prepayment calculator: prepay or foreclose a car, two-wheeler or commercial vehicle loan; "
             "saving after charges, new EMI or tenure, vs investing.",
        blurb="What a part-payment or foreclosure saves on a vehicle loan after the charges, the new EMI or tenure, and prepaying against investing.",
        keywords=["vehicle loan prepayment", "car loan foreclosure", "two wheeler loan part payment", "reduce emi", "reduce tenure",
                  "foreclosure charges", "prepayment charge", "lock-in", "prepay or invest", "car loan closure"],
        h1="Vehicle loan prepayment calculator",
        lede="Enter what you owe and a part-payment, or the month you would close the loan. It shows the interest saved, the "
             "charges and GST on them, your new EMI or tenure, the month you break even, and the two schedules side by side.",
        form=form,
        script="t/veh-m-prepay.js",
        scripts=("t/loan-lib.js", "t/veh-m-lib.js"),
        example={"out": "400000", "left": "36", "rate": "10", "once": "100000", "fee": "4"},
        css=CSS,
        who=["salaried", "biz"],
        related=["presumptive-tax-for-goods-vehicles"],
        assume="It assumes a fixed rate, takes the charge as a percentage of each amount prepaid, and counts months from today.",
        sections=[
            ("How this is worked out", ui.steps([
                ("What you owe", "Given the original loan, we find what is left after the EMIs paid, on the reducing balance. "
                 "Given what you owe, we use it as it is."),
                ("Your EMI as planned", "The standard EMI formula on what is left, the rate and the months left, with interest "
                 "each month on the balance still owed."),
                ("With the prepayment", "Each amount comes straight off the balance, after the lock-in. Keep the EMI and the loan "
                 "ends sooner, or keep the end date and the EMI falls. A foreclosure pays whatever is left in that month."),
                ("Charges and break-even", "The charge, and the GST on it, is taken on each amount prepaid. Break-even is the "
                 "first month by which the interest saved so far has paid for the charges so far."),
                ("Prepay or invest", "We follow the same money both ways to the loan's original end: prepay and invest the EMIs "
                 "you no longer pay, or keep the loan and invest the prepayments at the return you enter."),
            ])),
            ("Things to know", ui.bullets([
                "<b>Charges are set by your lender.</b> A prepayment or foreclosure charge, the GST on it and any lock-in are in "
                "your loan agreement. " + CHECK + " The figures here are examples you can edit, not rates we know.",
                "<b>Floating or fixed.</b> Under the Reserve Bank's directions a floating-rate loan to an individual for "
                "non-business use carries no prepayment charge. Many vehicle loans are fixed-rate, where a charge is allowed: "
                "see which yours is.",
                "<b>A charge can cancel the saving.</b> A 4% charge plus GST on a small prepayment late in the loan can cost "
                "more than the interest left to save. The break-even shows it.",
                "<b>Part-payment or foreclosure.</b> A part-payment cuts the EMI or the tenure; foreclosure closes the loan. "
                "Ask your lender in writing which you want, and for a no-dues letter and the release of the hypothecation on "
                "the registration after the last payment.",
                "<b>Used for work?</b> If the vehicle earns you income, the interest may be a business expense: see the "
                + ui.tool("car-loan-tax-calculator", "car loan tax calculator") + ".",
            ])),
            ("More on vehicle loans", _veh_nav.line(ui, "vehicle-loan-prepayment-calculator")),
            ("Questions", ui.faq([
                ("Should I cut the tenure or the EMI?", "Cutting the tenure saves more interest because the loan ends sooner. "
                 "Cut the EMI if you need the monthly room."),
                ("Is it better to prepay early?", "Yes. Early on more of each EMI is interest, so a rupee prepaid then stops "
                 "interest for longer. A lock-in delays that."),
                ("How is the investing comparison done?", "We invest the EMIs you stop paying, or the prepayments if you "
                 "keep the loan, at the return you enter, after tax. Returns are assumptions, not forecasts."),
                ("Is the investment return taxed?", "It depends on what you invest in. Deposit interest and most debt-fund "
                 "gains are taxed at your slab rate; equity funds on another footing. Rules and rates change: enter the "
                 "return after tax and check the current rules."),
            ])),
        ],
        sources=[RBI_PREPAY],
        verified=VERIFIED,
    )


def _bt(ui):
    fld, seg, fs, opt = ui.fld, ui.seg, ui.fs, ui.opt
    form = (
        fs("Your loan now",
           seg("type", "Vehicle", TYPE, "Only changes the notes, not the sums")
           + fld("out", "What you still owe", "The outstanding principal on your latest statement", "4,00,000")
           + fld("rate", "Interest rate now, % a year", "Reducing-balance rate", "12", dec=True)
           + fld("left", "Months left", "EMIs still to pay", "36"))
        + fs("The new offer",
             fld("nrate", "New interest rate, % a year", "Reducing-balance rate", "9.5", dec=True)
             + fld("nten", "New tenure, months", "Blank keeps the months you have left", "")
             + fld("pf", "Processing fee, % of the amount moved", "Check the offer letter", "1", dec=True))
        + fs("Costs of moving",
             fld("fc", "Foreclosure charge on the old loan, %", "Of what you owe. " + CHECK, "3", dec=True)
             + fld("gst", "GST on the fees, %", "Usually charged on such fees: 18 here, but edit it to match", "", dec=True, val="18")
             + fld("oth", "Other costs", "Valuation, stamping, papers and the like", "3,000")
             + seg("fin", "You pay the costs", [("cash", "Now, from your pocket"), ("added", "By adding them to the new loan")]))
    )
    return dict(
        slug="vehicle-loan-balance-transfer-calculator",
        group="vehicle",
        order=11,
        name="Vehicle loan balance transfer calculator",
        title="Vehicle loan balance transfer calculator",
        desc="Vehicle loan balance transfer calculator: if moving a car, two-wheeler or commercial vehicle loan pays "
             "after fees, the monthly saving, break-even and rate gap.",
        blurb="Whether moving a vehicle loan to a new lender pays after the fees and charges: monthly and total saving, break-even and the rate gap needed.",
        keywords=["vehicle loan balance transfer", "car loan balance transfer", "two wheeler loan transfer", "refinance car loan",
                  "switch lender", "lower interest rate", "foreclosure charge", "processing fee", "break-even"],
        h1="Vehicle loan balance transfer calculator",
        lede="Enter what you owe and the new offer. It shows the monthly and total saving after the foreclosure charge, "
             "fees and GST, the month the saving pays the costs back, and how much lower the new rate must be to be worth it.",
        form=form,
        script="t/veh-m-bt.js",
        scripts=("t/loan-lib.js", "t/veh-m-lib.js"),
        example={"out": "400000", "left": "36", "rate": "12", "nrate": "9.5", "pf": "1", "fc": "3", "oth": "3000"},
        css=CSS,
        who=["salaried", "biz"],
        related=["presumptive-tax-for-goods-vehicles"],
        assume="It assumes both rates stay fixed, the new loan starts at once, and it ignores the value of money over time.",
        sections=[
            ("How this is worked out", ui.steps([
                ("Staying", "Your EMI from the standard formula on what you owe, the rate and the months left, times the "
                 "months left: what you would still pay."),
                ("Moving", "The foreclosure charge on the old loan and the processing fee on the new one, each plus GST, and "
                 "any other costs, are paid now or added to the new loan. The new EMI comes from the new loan, rate and tenure."),
                ("Saving and break-even", "The total saving is what you would still pay, less what you would pay after "
                 "moving, costs included. Break-even is the month after which the saving so far stays above the costs."),
                ("The rate gap", "We try lower new rates until the total saving just turns positive: the table shows "
                 "several gaps and the gap needed."),
            ])),
            ("Things to know", ui.bullets([
                "<b>A lower EMI from a longer tenure is not a saving.</b> Stretching the loan lowers the EMI but adds months "
                "of interest. The calculator also shows the EMI at the same tenure, the like-for-like saving.",
                "<b>Fees come from the lenders.</b> Foreclosure charge, processing fee, GST on them, and other costs are your "
                "inputs: " + CHECK + " and read the new offer's letter.",
                "<b>Late in the loan, moving rarely pays.</b> Most of the interest is behind you, so a small balance leaves "
                "little to save against fixed costs.",
                "<b>The vehicle's papers move too.</b> The old lender's hypothecation is released and the new one recorded on "
                "the registration, which can take time and a fee: see your state's rules.",
                "<b>Compare other ways.</b> Part-paying from savings, in the "
                + ui.tool("vehicle-loan-prepayment-calculator", "prepayment calculator") + ", can cut interest without a move.",
            ])),
            ("More on vehicle loans", _veh_nav.line(ui, "vehicle-loan-balance-transfer-calculator")),
            ("Questions", ui.faq([
                ("When does a balance transfer make sense?", "When the new rate is enough lower, the balance and the months left "
                 "are large enough, and the total saving after every cost is clearly positive. The rate-gap table shows what "
                 "that takes."),
                ("Why check the total, not the EMI?", "The EMI falls whenever the tenure grows, even at the same rate. "
                 "Only the total of all payments, costs included, shows whether you gain."),
                ("Are the foreclosure charge and fees fixed?", "No. They vary by lender and loan and may change: take them "
                 "from your agreement and the new offer."),
            ])),
        ],
        sources=[RBI_PREPAY],
        verified=VERIFIED,
    )


def _offers(ui):
    fld, seg, fs, opt = ui.fld, ui.seg, ui.fs, ui.opt

    def one(p, i, name):
        return (fld(f"{p}_name", "Name (optional)", "Your own label, such as the dealer or lender", name, kind="text")
                + seg(f"{p}_rt", "Rate type", [("red", "Reducing"), ("flat", "Flat")], "Flat charges interest on the whole loan for the whole tenure")
                + fld(f"{p}_rate", "Interest rate, % a year", "0 for a zero-interest scheme", "9.5", dec=True)
                + fld(f"{p}_ten", "Tenure, months", "", "60")
                + fld(f"{p}_pf", "Processing fee", "In rupees, GST included", "5,000")
                + fld(f"{p}_df", "Documentation and other fees", "In rupees", "0")
                + fld(f"{p}_disc", "Discount with this offer", "Cash discount you get only on this offer; zero if you forgo it", "0")
                + fld(f"{p}_ins", "Insurance bundled with the offer", "Premium in rupees; see the note on insurance", "0")
                + seg(f"{p}_insm", "The premium is", [("fin", "Added to the loan"), ("paid", "Paid by you")])
                + fld(f"{p}_pc", "Prepayment charge, %", "Used only if you enter a closing month below. " + CHECK, "0", dec=True))

    form = (
        fs("The purchase",
           seg("type", "Vehicle", TYPE, "Only changes the notes, not the sums")
           + fld("price", "Price you pay, before any offer discount", "On-road: ex-showroom plus taxes you pay on the vehicle", "10,00,000")
           + fld("down", "Down payment", "What you pay upfront from your pocket", "2,00,000")
           + fld("hold", "Close the loan after month", "Optional: to include prepayment charges; blank keeps each loan to its end", "")
           + fld("gst", "GST on the prepayment charge, %", "18 here, but edit it to match your statement", "", dec=True, val="18"))
        + fs("Offer 1", one("a", 1, ""))
        + fs("Offer 2", one("b", 2, ""))
        + opt("Offer 3", one("c", 3, ""), "Optional")
        + opt("Offer 4", one("d", 4, ""), "Optional")
    )
    return dict(
        slug="vehicle-loan-offer-comparison",
        group="vehicle",
        order=12,
        name="Vehicle loan offer comparison",
        title="Vehicle loan offer comparison: effective cost",
        desc="Vehicle loan offer comparison of up to four car, two-wheeler or commercial vehicle loans: flat or "
             "reducing rate, fees, insurance, lost discounts, yearly cost.",
        blurb="Up to four vehicle loan offers side by side: effective yearly cost from the actual cash flows, total outgo, and why a 0% scheme can cost interest.",
        keywords=["vehicle loan comparison", "car loan offers", "effective interest rate", "flat vs reducing", "zero interest scheme",
                  "0% finance", "subvention", "processing fee", "bundled insurance", "dealer discount", "irr"],
        h1="Vehicle loan offer comparison",
        lede="Enter the price and up to four offers. It works out each one's effective yearly cost from the cash flows, "
             "counting flat rates, fees, bundled insurance and any discount you give up, then names the cheapest.",
        form=form,
        script="t/veh-m-offers.js",
        scripts=("t/loan-lib.js", "t/veh-m-lib.js"),
        example={"price": "1000000", "down": "200000",
                 "a_rate": "9.5", "a_ten": "60", "a_pf": "5000", "a_disc": "40000",
                 "b_rate": "0", "b_ten": "36", "b_pf": "0", "b_disc": "0",
                 "c_rt": "flat", "c_rate": "6", "c_ten": "60", "c_pf": "5000", "c_disc": "40000"},
        css=CSS,
        who=["salaried", "biz"],
        related=["presumptive-tax-for-goods-vehicles"],
        assume="It assumes each rate stays as quoted and that you borrow the same vehicle price on every offer, less the discount that comes with it.",
        sections=[
            ("How this is worked out", ui.steps([
                ("The loan", "The price, less the discount that comes with the offer and your down payment, plus any "
                 "insurance added to the loan."),
                ("The EMI", "Reducing: the standard EMI formula. Flat: the loan plus rate times years of the loan, divided "
                 "by the months."),
                ("The effective yearly cost", "The rate at which what the loan nets you today (the price after the best "
                 "discount any offer gives, less your down payment, less the fees) equals every payment, found by trial. "
                 "Because a discount you give up raises the loan, it shows up as cost."),
                ("Total outgo", "Down payment, fees, insurance you pay, and every EMI (to your closing month, with the "
                 "payoff and prepayment charge if you set one)."),
            ])),
            ("Why “0%” can still cost interest", ui.bullets([
                "A zero-interest scheme is often offered instead of a cash discount. Say the discount on a cash or "
                "regular-loan purchase is ₹40,000 and the 0% scheme has none: you borrow ₹40,000 more than you would have.",
                "That extra is paid back with no interest charged on paper, but it is interest in effect: against the cash "
                "price, the scheme costs a yearly rate shown in the table. Fees and bundled insurance push it higher.",
                "So enter the discount on each offer, including zero on the scheme, and compare the yearly cost, not the "
                "quoted rate.",
            ])),
            ("Things to know", ui.bullets([
                "<b>Flat rates look low.</b> Interest on the full loan for the whole tenure is about 1.8 times the reducing "
                "rate on a long loan: convert it with the " + ui.tool("flat-vs-reducing-rate-calculator", "flat vs reducing rate calculator") + ", and see the " + ui.tool("vehicle-loan-emi-calculator", "vehicle loan EMI calculator") + " for the reducing-rate sums.",
                "<b>Insurance.</b> If you would buy the cover anyway, put the same premium on every offer or none; only the "
                "extra over what you would pay elsewhere is a cost of the offer.",
                "<b>Fees and terms vary.</b> Processing and documentation fees, prepayment charges and discount terms "
                "come from each offer's sanction letter and the dealer. " + CHECK,
                "<b>Rupees or rate.</b> A shorter tenure can have a higher yearly cost and still the lowest total "
                "outgo. The result names both.",
                "<b>Already have a loan?</b> See the " + ui.tool("vehicle-loan-balance-transfer-calculator", "balance transfer calculator") + ".",
            ])),
            ("More on vehicle loans", _veh_nav.line(ui, "vehicle-loan-offer-comparison")),
            ("Questions", ui.faq([
                ("What is the effective yearly cost?", "The yearly rate that makes the money the loan puts in your hands "
                 "equal to all your payments. It counts fees, flat-rate interest and a forgone discount, which the quoted "
                 "rate does not."),
                ("Why does a flat rate cost so much more than it looks?", "Interest is charged on the original loan all the "
                 "way, though you repay it each month, so the true yearly rate is much higher than the quote."),
                ("How do I include a prepayment charge?", "Enter its percentage on the offer and a closing month at the "
                 "top. The payoff is worked out at the loan's own rate, and your lender may settle differently."),
            ])),
        ],
        sources=[RBI_PREPAY],
        verified=VERIFIED,
    )


def tools(ui):
    return [_prepay(ui), _bt(ui), _offers(ui)]
