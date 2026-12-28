"""Vehicle loans, the basics: the EMI on a vehicle, what you can borrow, flat against reducing rates, and planning a
down payment. Car, two-wheeler, commercial and used vehicle loans all work.

The sums live in static/t/loan-lib.js (EMI and schedule) and static/t/veh-b-lib.js; one script per page.
"""

VERIFIED = "2026-12-14"
from tools import _veh_nav
HUB = "/taxbachat/calculators/vehicle-loans/"

CSS = (
    ".vb-ch{margin:14px 0 4px}"
    ".vb-lg{display:flex;gap:18px;margin:0 0 4px;font-size:13.5px;color:var(--muted)}"
    ".vb-lg span{display:inline-flex;align-items:center;gap:7px}"
    ".vb-lg i{display:inline-block;width:14px;height:14px;border-radius:2px}"
    ".vb-lg i.p,.vb-svg .p{background:var(--ink);fill:var(--ink)}"
    ".vb-lg i.i,.vb-svg .i{background:var(--accText);fill:var(--accText)}"
    ".vb-svg{display:block;width:100%;max-width:560px;height:auto;overflow:visible}"
    ".vb-svg .g{stroke:var(--hair);stroke-width:1}"
    ".vb-svg .t{fill:var(--muted);font-size:12px}"
    ".vb-chips{margin:16px 0 4px}"
    ".vb-ct{margin:0 0 6px;font-weight:600}"
    ".vb-chips>div{display:flex;flex-wrap:wrap;gap:8px}"
    ".vb-chip{display:flex;flex-direction:column;align-items:flex-start;gap:2px;padding:8px 12px;border:1px solid var(--hair);"
    "border-radius:var(--r);background:transparent;color:var(--ink);font:inherit;font-weight:600;cursor:pointer;text-align:left}"
    ".vb-chip small{font-weight:400;color:var(--muted);font-size:12.5px}"
    ".vb-chip:hover,.vb-chip:focus-visible{border-color:var(--accText)}"
)

KINDS = [("car", "Car"), ("two", "Two-wheeler"), ("com", "Commercial"), ("used", "Used")]

KIND_NOTE = ("Rates, tenures and loan-to-value shown when you leave a box blank are only examples for the kind of vehicle you pick. "
             "They are not what any lender offers now. Type your own offer to replace them.")


def _hub(ui):
    return f'<a href="{HUB}">vehicle loans hub</a>'


def _kind(ui):
    return ui.seg("vt", "Kind of vehicle", KINDS, "Sets the example rate, tenure and loan share when you leave those blank")


def _more(ui, skip):
    names = {
        "vehicle-loan-emi-calculator": "vehicle loan EMI calculator",
        "vehicle-loan-eligibility-calculator": "vehicle loan eligibility calculator",
        "flat-vs-reducing-rate-calculator": "flat vs reducing rate calculator",
        "vehicle-down-payment-planner": "vehicle down payment planner",
    }
    items = [ui.tool(s, t) for s, t in names.items() if s != skip]
    return ("More on vehicle loans", ui.bullets(
        [_veh_nav.line(ui, skip)[3:-4]]
        + ["Tax on a vehicle loan: business use is in the " + ui.tool("car-loan-tax-calculator", "car loan tax calculator")
           + " and electric vehicles in the " + ui.tool("ev-tax-benefit-calculator", "EV tax benefit calculator")
           + ". Prepaying or a rate change on any loan: the " + ui.tool("emi-calculator", "EMI calculator") + "."]))


SRC = [
    ("RBI: Pre-payment Charges on Loans Directions, 2025", "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12878"),
    ("RBI: reset of floating interest rate on EMI-based personal loans, 18 August 2023",
     "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12529"),
]


def _emi(ui):
    fld, seg, fs, opt = ui.fld, ui.seg, ui.fs, ui.opt
    form = (
        fs("The vehicle", _kind(ui)
           + fld("ex", "Ex-showroom price", "Or the full price if that is all you know", "10,00,000")
           + fld("rto", "Registration and road tax", "Varies by state and vehicle: use your dealer’s quote", "1,00,000")
           + fld("ins", "Insurance", "First-year premium", "40,000")
           + fld("acc", "Accessories", "", "20,000")
           + fld("war", "Extended warranty", "", "0")
           + fld("oth", "Other charges", "Handling, fastag, anything else on the quote", "0"))
        + fs("Paying for it",
             fld("dp", "Down payment", "What you pay yourself", "2,00,000")
             + seg("dpu", "Down payment is", [("amt", "Rupees"), ("pct", "% of on-road price")])
             + fld("ltv", "Share of the price your lender funds, %", "Loan-to-value: check your loan agreement", "85", dec=True)
             + seg("ltvon", "That share is of the", [("on", "On-road price"), ("ex", "Ex-showroom price")]))
        + fs("The loan",
             fld("rate", "Interest rate, % a year", "As in your offer; blank uses an example", "9.5", dec=True)
             + fld("ten", "Tenure", "Blank uses an example for the kind of vehicle", "5", dec=True)
             + seg("unit", "Tenure is in", [("y", "Years"), ("m", "Months")])
             + fld("pf", "Processing fee", "Include any GST: check your loan agreement", "1", dec=True)
             + seg("pfu", "Fee is", [("pct", "% of the loan"), ("amt", "Rupees")])
             + seg("pfm", "The fee is", [("ded", "Deducted from the loan"), ("add", "Added to the loan"), ("sep", "Paid separately")]))
    )
    worked = ui.table(
        ["Step", "Sum", "Result"],
        [["On-road price", "₹10,00,000 + ₹1,00,000 + ₹40,000 + ₹20,000", "₹11,60,000"],
         ["Loan", "₹11,60,000 − ₹2,00,000 down payment", "₹9,60,000"],
         ["Monthly rate", "9.5% ÷ 12", "0.7917%"],
         ["Growth factor", "1.0079167 multiplied by itself 60 times", "1.6050"],
         ["EMI", "₹9,60,000 × 0.0079167 × 1.6050 ÷ 0.6050", "₹20,162"],
         ["Interest", "₹20,162 × 60 − ₹9,60,000", "₹2,49,707"]])
    return dict(
        slug="vehicle-loan-emi-calculator", group="vehicle", order=1,
        name="Vehicle loan EMI calculator",
        title="Vehicle loan EMI calculator, car and bike | TaxBachat",
        blurb="Build the on-road price, pick the down payment and see the EMI, the true cost of borrowing and every month's schedule.",
        keywords=["vehicle loan emi", "car loan emi", "bike loan emi", "two wheeler loan", "on road price", "down payment",
                  "loan to value", "processing fee", "used car loan", "commercial vehicle loan", "amortisation"],
        h1="Vehicle loan EMI calculator",
        lede="Add up the on-road price, choose a down payment and see your EMI, the interest, the real yearly rate once the "
             "processing fee is counted, and the whole repayment schedule month by month. Works for cars, two-wheelers, "
             "commercial and used vehicles.",
        form=form, script="t/veh-b-emi.js", scripts=("t/loan-lib.js", "t/veh-b-lib.js"),
        example={"ex": "1000000", "rto": "100000", "ins": "40000", "acc": "20000", "dp": "200000", "rate": "9.5", "ten": "5", "pf": "1"},
        css=CSS, who=["salaried", "biz"],
        assume="Interest is worked monthly on the reducing balance; your lender's rounding can differ by a few rupees. " + KIND_NOTE,
        sections=[
            ("How this is worked out", ui.steps([
                ("On-road price", "Ex-showroom price + registration and road tax + insurance + accessories + warranty + other charges. "
                 "Registration, road tax and GST differ by state and vehicle, so use your dealer's quote."),
                ("The loan", "The on-road price less your down payment, but no more than the share your lender funds "
                 "(loan-to-value). If the cap bites, you pay the difference too. Loan-to-value is your lender's policy: "
                 "check your loan agreement."),
                ("The processing fee", "A fee deducted from the loan means you receive less than you repay on; one added "
                 "to the loan earns interest too. Either way it raises the real rate, shown here as the effective rate."),
                ("The EMI", "EMI = loan × r × (1 + r)<sup>n</sup> ÷ ((1 + r)<sup>n</sup> − 1), where r is the monthly rate and "
                 "n the number of EMIs. Each month interest is r on what you still owe; the rest of the EMI repays the loan."),
                ("The effective rate", "The yearly rate at which the cash you actually receive (loan less any deducted fee) "
                 "is repaid by the same EMIs, found by trial and error."),
            ])),
            ("A worked example", f"<p>A car with a ₹10 lakh ex-showroom price, ₹1 lakh registration and road tax, ₹40,000 "
             f"insurance and ₹20,000 accessories, ₹2 lakh down, 9.5% for 5 years:</p>{worked}"
             "<p>These are made-up round numbers to show the steps, not a quote.</p>"),
            ("Kinds of vehicle", ui.bullets([
                "<b>Car, two-wheeler, commercial, used:</b> each starts with an example rate, tenure and loan share, which "
                "you should replace with your own offer. Typical differences: shorter tenures and a smaller loan share for "
                "used vehicles, and the loan being for a business for a commercial vehicle.",
                "<b>Prices on the vehicle itself</b> (GST, road tax, registration) vary by state, fuel and vehicle: take them "
                "from the dealer's quote rather than a rule.",
            ])),
            _more(ui, "vehicle-loan-emi-calculator"),
            ("Questions", ui.faq([
                ("Does the lender fund the on-road price?", "Often not all of it. Many lenders fund a share of the ex-showroom or "
                 "on-road price and want the rest as a down payment. That share is the lender's policy and differs by vehicle "
                 "and borrower: check your loan agreement."),
                ("Why is the effective rate higher than my quoted rate?", "Because fees reduce the cash you receive while the "
                 "EMI stays the same. The effective rate is the rate that matches what you really got to what you repay."),
                ("Can I get a tax deduction on a vehicle loan?", "Not on the interest of a personal car loan. If the vehicle is "
                 "used for your business or profession, interest and depreciation can be claimed: see the "
                 + ui.tool("car-loan-tax-calculator", "car loan tax calculator") + "."),
            ])),
        ],
        sources=SRC, verified=VERIFIED,
    )


def _elig(ui):
    fld, seg, fs, opt = ui.fld, ui.seg, ui.fs, ui.opt
    form = (
        fs("Income", _kind(ui)
           + fld("inc", "Your net monthly income", "Take-home pay or business income after tax", "80,000")
           + fld("co", "Co-applicant's net monthly income", "Optional: a spouse or parent who applies with you", "0")
           + fld("emis", "EMIs you already pay each month", "Add the co-applicant's too", "8,000"))
        + fs("Lender's terms",
             fld("foir", "EMI-to-income limit, %", "Often called FOIR. Lenders differ: blank uses an example of 50", "50", dec=True)
             + fld("rate", "Interest rate, % a year", "Blank uses an example for the kind of vehicle", "9.5", dec=True)
             + fld("ten", "Tenure", "Blank uses an example for the kind of vehicle", "5", dec=True)
             + seg("unit", "Tenure is in", [("y", "Years"), ("m", "Months")])
             + fld("ltv", "Share of the price your lender funds, %", "Loan-to-value: check your loan agreement", "85", dec=True))
        + fs("Your plan",
             fld("dp", "Down payment you have", "In rupees", "2,00,000")
             + fld("price", "A price you have in mind", "Optional: on-road price, to check it against the limit and the rule of thumb", "12,00,000"))
        + opt("Rule of thumb, editable",
              fld("rdp", "Down payment at least, %", "Blank uses 20", "20", dec=True)
              + fld("rten", "Tenure at most, years", "Blank uses 4", "4", dec=True)
              + fld("rcap", "Vehicle costs at most, % of income", "Blank uses 10", "10", dec=True))
    )
    worked = ui.table(
        ["Step", "Sum", "Result"],
        [["Room for EMIs", "50% of ₹80,000", "₹40,000"],
         ["Left after existing EMIs", "₹40,000 − ₹8,000", "₹32,000"],
         ["Largest loan", "₹32,000 × (1 − 1.0079167<sup>−60</sup>) ÷ 0.0079167 at 9.5% for 60 months", "₹15,23,674"],
         ["Largest price", "Loan ÷ 85% lender share, or loan + down payment if larger", "₹17,92,558"]])
    return dict(
        slug="vehicle-loan-eligibility-calculator", group="vehicle", order=2,
        name="Vehicle loan eligibility calculator",
        title="Vehicle loan eligibility calculator | TaxBachat",
        blurb="How big a vehicle loan your income supports, the most you could pay for a vehicle, and a rule-of-thumb check on buying it.",
        keywords=["vehicle loan eligibility", "car loan eligibility", "how much car loan", "foir", "emi to income",
                  "co applicant", "20/4/10 rule", "two wheeler loan eligibility"],
        h1="Vehicle loan eligibility calculator",
        lede="Enter your income, your current EMIs and the EMI-to-income limit your lender uses to see the largest EMI, the "
             "largest loan and the most you could pay for a vehicle. Then check a price against a simple rule of thumb.",
        form=form, script="t/veh-b-elig.js", scripts=("t/loan-lib.js", "t/veh-b-lib.js"),
        example={"inc": "80000", "emis": "8000", "foir": "50", "rate": "9.5", "ten": "5", "ltv": "85", "dp": "200000", "price": "1200000"},
        css=CSS, who=["salaried", "biz"],
        assume="This is an estimate, not a sanction: lenders also look at credit history, job and age. " + KIND_NOTE,
        sections=[
            ("How this is worked out", ui.steps([
                ("Room for EMIs", "Income (yours plus a co-applicant's) × the lender's EMI-to-income limit, less the EMIs you "
                 "already pay. That is the largest new EMI. The limit is your lender's policy; many use a share of "
                 "income somewhere around half, and it can be lower or higher."),
                ("The largest loan", "The loan whose EMI equals that amount over your tenure: EMI × (1 − (1 + r)<sup>−n</sup>) ÷ r."),
                ("The largest vehicle price", "Your down payment plus the loan, or the loan divided by the share the lender "
                 "funds, whichever is larger: the lender's share cap sets a minimum down payment."),
                ("The rule of thumb", "One common guideline is “20/4/10”: at least 20% down, a loan of no more than 4 years, and "
                 "vehicle costs under 10% of income. It is a guideline, not a law or a lender's test, and every number is "
                 "editable. Here it is applied to the EMI alone, which is the generous version since fuel, insurance and "
                 "upkeep also count."),
            ])),
            ("A worked example", f"<p>₹80,000 net monthly income, ₹8,000 of existing EMIs, a 50% limit, 9.5% for 5 years, 85% funded:</p>{worked}"
             "<p>Round, made-up numbers to show the steps. Your lender's figures will differ.</p>"),
            ("A co-applicant", ui.bullets([
                "Adding a co-applicant's income raises the largest EMI, but the co-applicant is equally responsible for the loan. "
                "Add their existing EMIs to yours.",
                "Lenders may count only part of some incomes, such as rent or bonuses. Use the amount you are sure of.",
            ])),
            _more(ui, "vehicle-loan-eligibility-calculator"),
            ("Questions", ui.faq([
                ("What is FOIR?", "Fixed obligations to income ratio: the share of monthly income that goes to EMIs. Your lender "
                 "sets the limit it allows: check with it."),
                ("Is the rule of thumb right for me?", "It is a prudent guideline, not a requirement. A larger down payment or a "
                 "shorter tenure keeps interest down; a steady, high income may justify more. Treat it as one view."),
                ("Does my credit score matter?", "Yes, and it often changes the rate you are offered. This calculator does not "
                 "see it; try different rates to see the effect."),
            ])),
        ],
        sources=SRC, verified=VERIFIED,
    )


def _flat(ui):
    fld, seg, fs = ui.fld, ui.seg, ui.fs
    form = (
        fs("What you were quoted",
           seg("mode", "The rate you have is", [("flat", "A flat rate"), ("red", "A reducing rate")],
               "Dealers often quote flat; banks quote reducing")
           + fld("amt", "Loan amount", "What you borrow", "8,00,000")
           + fld("rate", "Rate, % a year", "The one number you were quoted", "7", dec=True)
           + fld("ten", "Tenure", "How long you have to repay", "5", dec=True)
           + seg("unit", "Tenure is in", [("y", "Years"), ("m", "Months")]))
        + fs("Fees and upfront charges",
             fld("pf", "Processing fee", "Include any GST: check your loan agreement", "1", dec=True)
             + seg("pfu", "Fee is", [("pct", "% of the loan"), ("amt", "Rupees")])
             + fld("oth", "Other upfront charges", "Documentation, stamp duty, anything taken at the start", "3,000"))
    )
    worked = ui.table(
        ["Step", "Sum", "Result"],
        [["Interest at a flat rate", "₹8,00,000 × 7% × 5 years", "₹2,80,000"],
         ["EMI", "(₹8,00,000 + ₹2,80,000) ÷ 60", "₹18,000"],
         ["Reducing rate", "The rate at which 60 EMIs of ₹18,000 repay ₹8,00,000", "12.50%"]])
    return dict(
        slug="flat-vs-reducing-rate-calculator", group="vehicle", order=3,
        name="Flat vs reducing rate calculator",
        title="Flat vs reducing interest rate calculator | TaxBachat",
        blurb="Turn a dealer's flat rate into the reducing rate it really is, or the other way round, with the EMI and the true rate after fees.",
        desc="Flat vs reducing rate calculator: turn a dealer’s flat rate into the reducing rate it really is, or "
             "back, with the EMI and the true rate after fees.",
        keywords=["flat rate to reducing rate", "flat vs reducing", "flat interest rate", "reducing balance", "apr",
                  "effective interest rate", "two wheeler loan flat rate", "processing fee", "irr"],
        h1="Flat vs reducing rate calculator",
        lede="A flat rate looks low but charges interest on the full loan for the whole tenure. Enter the rate you were "
             "quoted and see what it is on a reducing balance, the EMI and interest each way, and the true yearly rate once the "
             "processing fee and other charges are counted.",
        form=form, script="t/veh-b-flat.js", scripts=("t/loan-lib.js", "t/veh-b-lib.js"),
        example={"amt": "800000", "rate": "7", "ten": "5", "pf": "1", "oth": "3000"},
        css=CSS, who=["salaried", "biz"],
        assume="Interest on a reducing loan is worked monthly on the balance; your lender's rounding can differ by a few rupees.",
        sections=[
            ("How this is worked out", ui.steps([
                ("Flat rate to EMI", "Interest = loan × flat rate × years. The EMI is the loan plus that interest, divided "
                 "by the number of months. The interest is never reduced as you repay."),
                ("Flat rate to reducing rate", "The reducing rate is the yearly rate r at which that same EMI repays the loan "
                 "month by month on the falling balance. It has no formula, so it is found by trial (bisection): keep "
                 "narrowing the rate until the EMI matches."),
                ("Reducing rate to flat", "Work out the usual EMI, the total interest, and divide by loan × years."),
                ("With fees", "The processing fee and upfront charges reduce the cash you receive. The yearly rate (APR) is the "
                 "rate at which the cash you really receive is repaid by the same EMIs. The fee is your lender's term: "
                 "check your loan agreement."),
            ])),
            ("A worked example", f"<p>₹8 lakh at a 7% flat rate for 5 years:</p>{worked}"
             "<p>So “7%” flat is not far from 12½% on a reducing balance. Made-up round numbers to show the steps.</p>"),
            _more(ui, "flat-vs-reducing-rate-calculator"),
            ("Questions", ui.faq([
                ("Is a flat rate cheaper than a reducing rate?", "Only if the numbers are much lower. A flat rate is worth "
                 "roughly 1.7 to 1.9 times as much as the same number on a reducing balance for a loan of 2 to 7 years, so compare "
                 "after converting."),
                ("Which should I compare?", "The yearly rate with fees (APR), on the same tenure. It puts every offer on one scale."),
                ("Why does the APR differ from the reducing rate?", "Because fees shrink the cash you receive while the EMI stays "
                 "the same."),
            ])),
        ],
        sources=SRC, verified=VERIFIED,
    )


def _down(ui):
    fld, seg, fs, opt = ui.fld, ui.seg, ui.fs, ui.opt
    form = (
        fs("The vehicle", _kind(ui)
           + fld("price", "On-road price you are saving for", "At today's prices", "12,00,000")
           + fld("infl", "Price rise a year, %", "Optional: vehicle prices often go up; enter your guess", "3", dec=True)
           + fld("mo", "Months until you buy", "Or pick a date below", "18")
           + ui.date("when", "Or buy on", "A date overrides the months"))
        + fs("Your savings",
             fld("sav", "Savings you have now", "Set aside for the down payment", "1,00,000")
             + fld("ms", "You add each month", "", "20,000")
             + fld("ret", "Expected return, % a year", "Not guaranteed; before tax", "6", dec=True)
             + fld("dpt", "Down payment you would like, % of price", "Blank uses 20", "20", dec=True))
        + fs("The loan you would need",
             fld("rate", "Interest rate, % a year", "Blank uses an example for the kind of vehicle", "9.5", dec=True)
             + fld("ten", "Tenure", "Blank uses an example", "5", dec=True)
             + seg("unit", "Tenure is in", [("y", "Years"), ("m", "Months")])
             + fld("ltv", "Share of the price your lender funds, %", "Loan-to-value: check your loan agreement", "85", dec=True))
    )
    return dict(
        slug="vehicle-down-payment-planner", group="vehicle", order=4,
        name="Vehicle down payment planner",
        title="Vehicle down payment planner | TaxBachat",
        blurb="Save for a vehicle: the down payment you will have by your date, the EMI it leaves, and buying now against waiting.",
        keywords=["down payment planner", "car down payment", "saving for a car", "buy now or wait", "sip for car",
                  "bike down payment", "loan needed", "vehicle savings plan"],
        h1="Vehicle down payment planner",
        lede="Enter the price, the date you want to buy and what you save. See how much down payment you will have, the loan "
             "and EMI you would then need, and a table of buying now with a bigger loan against waiting and borrowing less.",
        form=form, script="t/veh-b-down.js", scripts=("t/loan-lib.js", "t/veh-b-lib.js"),
        example={"price": "1200000", "infl": "3", "mo": "18", "sav": "100000", "ms": "20000", "ret": "6", "rate": "9.5", "ten": "5"},
        css=CSS, who=["salaried", "biz"],
        assume="Returns are not guaranteed and tax on them is not counted. " + KIND_NOTE,
        sections=[
            ("How this is worked out", ui.steps([
                ("Your savings grow", "Savings now grow at the expected return, compounded monthly, and each month's saving is "
                 "added at the month's end: savings × (1 + i)<sup>t</sup> + monthly × ((1 + i)<sup>t</sup> − 1) ÷ i, where i is "
                 "the monthly return and t the months."),
                ("The price then", "Today's price raised by your price-rise guess for the years until you buy."),
                ("The loan then", "Price less your down payment, within the share your lender funds. The EMI uses the standard "
                 "EMI formula."),
                ("Buy now or wait", "The table shows buying after different waits. A longer wait means a bigger down payment "
                 "and less interest, but a higher price if prices rise, and no vehicle in the meantime. “Price plus interest” "
                 "is the fair figure to compare."),
            ])),
            ("What this leaves out", ui.bullets([
                "Tax on the return on your savings, and any fall in your savings' value.",
                "Changes in loan rates, road tax or insurance before you buy; and what not having the vehicle costs you.",
            ])),
            _more(ui, "vehicle-down-payment-planner"),
            ("Questions", ui.faq([
                ("How much down payment is sensible?", "Many guides suggest 20% or more of the price, because the vehicle loses "
                 "value quickly and a bigger down payment cuts interest. It is a guideline: your lender may also require a minimum."),
                ("Is it better to wait or buy now?", "It depends on the loan rate, the return on your savings and how fast the "
                 "price rises. The table gives the total paid each way so you can compare."),
            ])),
        ],
        sources=SRC, verified=VERIFIED,
    )


def tools(ui):
    return [_emi(ui), _elig(ui), _flat(ui), _down(ui)]
