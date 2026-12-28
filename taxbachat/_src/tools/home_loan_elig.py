"""Home loan eligibility: how big a home loan your income supports under a lender's EMI-to-income limit (FOIR), how
big a loan your own contribution supports under a loan-to-value (LTV) limit, and the home price the smaller allows.

Script: static/t/home-loan-elig.js. The FOIR sums (TB.loan.foir, TB.loan.pv) and the EMI (TB.loan.emi) are in
static/t/loan-lib.js, shared with vehicle-loan-eligibility-calculator and emi-calculator. Tests:
tests/home_loan_elig.json. CSS: none of its own.
"""

VERIFIED = "2026-12-23"

SRC = [
    ("RBI: Reserve Bank of India (Commercial Banks – Credit Facilities) Directions, 2025, paragraphs 111 and 113 (loan-to-value "
     "for housing loans; stamp duty and registration left out of the cost)",
     "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13156"),
    ("RBI: Reserve Bank of India (Housing Finance Companies) Directions, 2025, paragraph 58 (loan-to-value for housing loans)",
     "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12939"),
]


def tools(ui):
    fld, seg, fs, opt = ui.fld, ui.seg, ui.fs, ui.opt
    form = (
        # round-108 H37: income, EMIs, rate, years and own money first; the co-applicant and the lender's two limits folded, with what
        # a blank means shown on the fold. Every box keeps its name and default; a fold with a figure in it opens by itself.
        fs("Your income and the loan",
           fld("inc", "Your net monthly income", "Take-home pay or business income after tax", "1,00,000")
           + fld("emis", "EMIs you already pay each month", "Car, personal or other loans; add the co-applicant’s too", "10,000")
           + fld("rate", "Interest rate, % a year", "As in your offer", "8.5", dec=True)
           + fld("ten", "Tenure", "How long you would repay", "20", dec=True)
           + seg("unit", "Tenure is in", [("y", "Years"), ("m", "Months")])
           + fld("dp", "Own contribution (down payment)", "Cash for the price itself, after keeping aside stamp duty and "
                 "registration", "15,00,000"))
        + opt("Someone applying with you",
              fld("co", "Co-applicant’s net monthly income", "Optional: a spouse or parent who applies with you", "0"),
              "Their income counts too")
        + opt("Your lender’s own limits",
              fld("foir", "EMI-to-income limit, %", "Often called FOIR. A typical lender assumption, not a rule: lenders differ. "
                  "Blank uses 50", "50", dec=True)
              + fld("ltv", "Share of the price your lender funds, %", "Optional: loan-to-value from your lender. Blank uses the "
                    "RBI upper limits by loan size", "80", dec=True),
              "We use 50% of income for EMIs, and the RBI’s upper limits on the loan")
    )
    worked = ui.table(
        ["Step", "Sum", "Result"],
        [["Room for EMIs", "50% of ₹1,00,000", "₹50,000"],
         ["Left after existing EMIs", "₹50,000 − ₹10,000", "₹40,000"],
         ["Loan the income allows", "₹40,000 × (1 − 1.0070833<sup>−240</sup>) ÷ 0.0070833 at 8.5% for 20 years", "₹46,09,234"],
         ["Loan ₹15 lakh of your own allows", "₹15,00,000 × 80 ÷ 20 at an 80% loan-to-value", "₹60,00,000"],
         ["Largest loan", "The smaller: the income sets it", "₹46,09,234"],
         ["Largest home price", "₹46,09,234 + ₹15,00,000", "₹61,09,234"]])
    return [dict(
        slug="home-loan-eligibility-calculator", group="money", order=13,
        name="Home loan eligibility calculator",
        title="Home loan eligibility calculator: how much can I borrow | TaxBachat",
        blurb="How big a home loan your income and your own money support, the EMI, and the most you could pay for a home.",
        keywords=["home loan eligibility", "housing loan eligibility", "how much home loan can i get", "foir", "emi to income",
                  "loan to value", "ltv", "down payment", "co applicant", "property price", "home loan kitna milega"],
        h1="Home loan eligibility calculator",
        lede="Enter your income, the EMIs you already pay, the rate, the years and the money you can put in yourself. See about how "
             "much you could borrow, the EMI, and the most you could pay for a home. Know your lender’s limits? Add them below.",
        form=form, script="t/home-loan-elig.js", scripts=("t/loan-lib.js",),
        example={"inc": "100000", "emis": "10000", "rate": "8.5", "ten": "20", "dp": "1500000"},
        who=["home", "salaried"],
        next=[("home-purchase-path", "Buying a home: the cash you need and the steps in order", "en"),  # round-90
              ("home-loan-tax-calculator", "Tax benefit on the home loan"), ("emi-calculator", "The EMI and the schedule"),
              ("rent-vs-buy-calculator", "Rent or buy?"),
              ("income-proof-pack", "Income proof pack for the lender", "en"),  # round-67 income-proof-pack
              ("debt-payoff-planner", "Other loans too? See which to close first", "en"),  # round-84 debt-payoff-planner
              ("flat-area-price-comparer", "Compare flats by their real price", "en"),  # round-84 flat-area-price-comparer
              ("income-proof-pack", "Income proof pack for the lender", "en")],  # round-67 income-proof-pack
        assume="Interest is worked monthly on the reducing balance. This is an estimate, not a sanction: lenders also look at "
               "credit history, job, age and the property, and set their own EMI-to-income limit.",
        sections=[
            ("How this is worked out", ui.steps([
                ("Room for EMIs", "Income (yours plus a co-applicant’s) × the EMI-to-income limit, less the EMIs you already "
                 "pay. That is the largest new EMI. The limit (FOIR, fixed obligations to income ratio) is your lender’s policy; "
                 "50% is only a typical assumption, and lenders may allow less or more."),
                ("The loan your income allows", "The loan whose EMI is that amount over your tenure: "
                 "EMI × (1 − (1 + r)<sup>−n</sup>) ÷ r, where r is the monthly rate and n the number of EMIs."),
                ("The loan your own money allows", "A lender funds only a share of the price (loan-to-value, LTV) and you pay "
                 "the rest. With your own contribution D and a share of L%, the loan can be up to D × L ÷ (100 − L). Leave the "
                 "share blank to use the Reserve Bank of India’s upper limits, which fall as the loan grows."),
                ("The answer", "The largest loan is the smaller of the two; the largest home price is that loan plus your own "
                 "contribution. The EMI on that loan is worked with the same formula as the "
                 + ui.tool("emi-calculator", "EMI calculator") + "."),
            ])),
            ("A worked example", f"<p>₹1 lakh net monthly income, ₹10,000 of existing EMIs, a 50% limit, 8.5% for 20 years, "
             f"₹15 lakh of your own and an 80% loan-to-value:</p>{worked}"
             "<p>Round, made-up numbers to show the steps. Your lender’s figures will differ.</p>"),
            ("Loan-to-value: the RBI limits", ui.bullets([
                "Banks and housing finance companies may not lend more than these shares of a home’s value to an individual: "
                "90% for a loan up to ₹30 lakh, 80% above ₹30 lakh up to ₹75 lakh, and 75% above ₹75 lakh (paragraph 111 "
                "of the RBI’s Commercial Banks – Credit Facilities Directions, 2025; paragraph 58 of its Housing Finance "
                "Companies Directions, 2025). These are ceilings: a lender can fund less, and for banks a loan up to ₹30 lakh "
                "above 80% carries a higher risk weight (more capital set aside), which may lead a bank to fund less. Use your lender’s figure if you have it.",
                "A bank does not count stamp duty, registration and other documentation charges in the cost it lends against, "
                "except where the home costs ₹10 lakh or less (paragraph 113). Pay them from your own money.",
            ])),
            ("A co-applicant", ui.bullets([
                "Adding a co-applicant’s income raises the largest EMI, but they are equally responsible for the loan. Add "
                "their existing EMIs to yours.",
                "For the tax benefit on a joint loan, each co-borrower who is also a co-owner claims their own share: see the "
                + ui.tool("home-loan-tax-calculator", "home loan tax calculator") + ".",
            ])),
            ("Questions", ui.faq([
                ("What is FOIR?", "Fixed obligations to income ratio: the share of monthly income that goes to EMIs. Each "
                 "lender sets the limit it allows, often depending on income; 50% here is a typical assumption to change."),
                ("Which limit matters, income or down payment?", "Whichever gives the smaller loan. The result says which one "
                 "binds: if it is your own money, saving more raises the price you can afford; if it is income, a longer tenure "
                 "or a co-applicant does."),
                ("Should I borrow the most I am eligible for?", "Not necessarily. The eligible amount is the lender’s ceiling. "
                 "Leave room for an emergency fund, a rate rise and the costs of owning a home. Compare with renting in the "
                 + ui.tool("rent-vs-buy-calculator", "rent vs buy calculator") + "."),
            ])),
        ],
        sources=SRC, verified=VERIFIED,
    )]
