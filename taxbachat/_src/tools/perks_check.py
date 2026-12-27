"""Employer perks tax checker: gifts, loans, meals, children's education and hostel allowances and phone bills against the limits from April 2026.
Script: static/t/perks-check.js. See _src/TOOLS.md."""

VERIFIED = "2026-12-15"

R15 = ("Income-tax Rules, 2026, rule 15: valuation of perquisites", "https://wm.incometaxindia.gov.in/w/rule-15-23")
R280 = ("Income-tax Rules, 2026, rule 280: allowances that are exempt", "https://www.incometaxindia.gov.in/w/rule-280-1")
RULES = ("Income-tax Rules, 2026, as notified on 20 March 2026 (PDF)",
         "https://www.incometaxindia.gov.in/documents/d/guest/en-notified-it-rules-2026-20-03-2026-pdf")


def tools(ui):
    fld, seg, sel, chk, fs = ui.fld, ui.seg, ui.sel, ui.chk, ui.fs
    loan = (sel("pu_{i}", "What the loan is for", [("o", "Ordinary: house, vehicle, personal, festival advance"),
                                                  ("d", "Treatment of a disease listed in the rules")], pick="o")
            + fld("bal_{i}", "Loan outstanding, on average through the year", "₹", "3,00,000")
            + fld("rt_{i}", "Interest your employer charges you, % a year", "0 if none", "0", dec=True)
            + fld("mo_{i}", "Months you had it in the year", "Up to 12", "12"))
    form = (
        fs("Your tax",
           seg("regime", "Your regime", [("new", "New"), ("old", "Old")], p="regime")
           + fld("salary", "Gross salary a year, without these perks", "To work out the extra tax", "15,00,000", p="salary")
           + fld("mrate", "Or your tax rate at the top of your income, %", "Used only if you leave salary blank. Include 4% cess.", "", dec=True))
        + fs("Gifts and vouchers",
             fld("gifts", "Gifts in kind, gift vouchers and tokens in the year", "Festival hampers, vouchers, tokens, all together", "12,000")
             + fld("cash", "Cash gifts in the year", "Separately, because cash is treated differently"))
        + ui.rep("ln", "Loans from your employer", loan, label="Loan", add="Add another loan", most=10, least=1)
        + fs("Loan benchmark",
             fld("bench", "Benchmark interest rate, % a year", "SBI's rate for the same kind of loan on 1 April, the first day of the tax year. "
                 "Find it on SBI's website or ask payroll; this page does not carry it.", "", dec=True))
        + fs("Meals",
             fld("meals", "Meals or meal vouchers a month", "Meals at work, and vouchers usable only where food is sold", "22")
             + fld("mealv", "Value of one meal, ₹", "", "250"))
        + fs("Children's allowances",
             fld("edu", "Children's education allowance received in the year", "", "")
             + fld("kids", "Children it is paid for", "", "2")
             + fld("host", "Hostel allowance received in the year", "", "")
             + fld("hkids", "Children living in a hostel", "", "1"))
        + fs("Phone",
             fld("phone", "Phone bills your employer repaid in the year", "", "")
             + chk("nobill", "It is a flat allowance paid without bills", "Repaid against the bills for official use is the other case"))
    )
    table = ui.table(["Item", "Limit from April 2026", "Regime"], [
        ["Gifts, vouchers and tokens", "Under ₹15,000 in the year", "Both"],
        ["Loans from your employer", "₹2 lakh or less in total; listed diseases at any size", "Both"],
        ["Meals and food-only vouchers", "₹200 a meal", "Both"],
        ["Children's education allowance", "₹3,000 a month for each of up to two children", "Old only"],
        ["Hostel allowance", "₹9,000 a month for each of up to two children", "Old only"],
        ["Phone bills repaid against bills for official use", "Not a taxable perk", "Both"],
    ])
    return [dict(
        slug="employer-perks-tax-checker",
        group="salary", order=30,
        name="Employer perks tax checker",
        blurb="Check gifts, loans, meals, children's education and hostel allowances and phone bills against the April 2026 limits, and the tax on the rest.",
        keywords=["perks", "perquisite", "gift voucher", "employer loan", "meal voucher", "education allowance", "hostel allowance",
                  "phone bill", "reimbursement", "rule 15", "rule 280", "salary", "check my package"],
        h1="Employer perks tax checker",
        lede="Several perks in your package have new tax-free limits from April 2026. Enter what you get and see, item by item, "
             "what is tax-free, what is taxable and the extra tax it brings, so you know what to ask payroll.",
        form=form,
        script="t/perks-check.js",
        example={"regime": "old", "salary": "1500000", "gifts": "18000", "cash": "2000", "pu_1": "o", "bal_1": "300000", "rt_1": "4", "mo_1": "12",
                 "bench": "10", "meals": "22", "mealv": "250", "edu": "72000", "kids": "3", "host": "216000", "hkids": "2", "phone": "24000"},
        empty="Enter the perks you receive to see what is taxable.",
        out_title="Your perks",
        next=[("employer-asset-perquisite-calculator", "Bought a laptop, car or furniture from your employer? The perquisite", "en"),
              ("household-perks-perquisite-calculator", "Staff, utilities, club or credit card your employer pays: the perquisite", "en")],
        related=["gifts-from-your-employer",
                 "interest-free-loans-from-your-employer", "meal-vouchers", "laptop-from-your-employer",
                 "employer-paid-hospital-treatment", "free-education-for-employees-children"],
        assume="Resident salaried employee. Amounts are for one tax year. Your employer's payroll decides how each perk is valued and reported; "
               "this page works from the limits on this site and is a check, not a payslip.",
        sections=[
            ("The limits", table),
            ("How this is worked out", ui.steps([
                ("Gifts and vouchers", "Gifts in kind, vouchers and tokens are tax-free if they add up to less than ₹15,000 in the tax year. "
                 "At ₹15,000 or more, this page treats the whole amount as taxable, not just the part above it. Cash gifts are always taxed."),
                ("Loans", "Loans from your employer are not a perk if they total ₹2 lakh or less. Above that, the interest you save is "
                 "taxed as salary, measured against the benchmark rate you enter. A loan for a listed disease is exempt at any size. "
                 "Payroll may value the loan month by month, so treat the loan figure as an estimate."),
                ("Meals", "Meals and food-only vouchers are tax-free up to ₹200 a meal. The part above ₹200 is shown as taxable here; "
                 "check with your payroll team whether they tax only the excess."),
                ("Education and hostel allowances", "Old regime only: ₹3,000 a month for each of up to two children for education, and ₹9,000 a month "
                 "for each of up to two children in a hostel. In the new regime the whole allowance is taxable. Anything above the limit is taxable."),
                ("Phone bills", "Bills repaid against the bills, for official use, are not a taxable perk. A flat allowance without bills is salary."),
                ("The extra tax", "The page works out your tax for the year with and without the taxable perks, for the tax year in the header, "
                 "with the rebate and 4% cess. The difference is the extra tax."),
            ])),
            ("What to ask payroll", ui.bullets([
                "Do gifts and vouchers add up to the year's limit, and are they counted from April to March?",
                "How are loans counted: the amount lent, or the balance? Which benchmark rate and date do you use?",
                "Is a meal above ₹200 taxed on the excess or in full?",
                "Is a cash gift or a flat phone or education allowance shown as salary on the payslip?",
                "Is an internet bill covered like a phone bill? The rule names telephones, not broadband.",
                f"To compare pay structures, use the {ui.tool('salary-structure-optimiser', 'salary structure optimiser')}. "
                f"Check a payslip with the {ui.tool('payslip-checker', 'payslip checker')}. A car is valued by the "
                f"{ui.tool('company-car-perquisite-calculator', 'company car perquisite calculator')}.",
            ])),
            ("Questions", ui.faq([
                ("Are these limits the same in both regimes?", "Gifts, loans, meals and phone bills are, as the entries on this site state. "
                 "The children's education and hostel allowances are old regime only."),
                ("What if my gifts are exactly ₹15,000?", "The limit is under ₹15,000, so ₹15,000 is over it. Ask payroll how they count it."),
                ("Is my data sent anywhere?", "No. The sums run in your browser; nothing is uploaded."),
            ])),
        ],
        sources=[R15, R280, RULES],
        verified=VERIFIED,
        css=".pk-t td:nth-child(n+2){text-align:right}",
    )]
