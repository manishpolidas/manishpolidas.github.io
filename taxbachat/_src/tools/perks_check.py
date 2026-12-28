"""Employer perks tax checker: gifts, loans, meals, children's education and hostel allowances and phone bills against the limits from April 2026.
Script: static/t/perks-check.js. See _src/TOOLS.md."""

VERIFIED = "2026-12-15"

R15 = ("Income-tax Rules, 2026, rule 15: valuation of perquisites", "https://wm.incometaxindia.gov.in/w/rule-15-23")
R280 = ("Income-tax Rules, 2026, rule 280: allowances that are exempt", "https://www.incometaxindia.gov.in/w/rule-280-1")
RULES = ("Income-tax Rules, 2026, as notified on 20 March 2026 (PDF)",
         "https://www.incometaxindia.gov.in/documents/d/guest/en-notified-it-rules-2026-20-03-2026-pdf")


# round-96 F31: tap the perks you get, see only their boxes. The chips are not saved or shared: perks-check.js ticks them
# from the figures, so older links and saved visits open the right boxes. "lap" is a real answer (saved, shared).
CHIPS = [("gift", "Gift or voucher"), ("loan", "Loan"), ("meal", "Meals"), ("kid", "Children’s allowance"), ("phone", "Phone bill")]
# Perks with a page of their own: the visitor works out the taxable value there and types it here.
OTHER = [("car", "Company car", "company-car-perquisite-calculator"),
         ("house", "House or flat", "rent-free-accommodation-perquisite-calculator"),
         ("buy", "Bought or borrowed company goods", "employer-asset-perquisite-calculator"),
         ("bills", "Home help, club or card", "household-perks-perquisite-calculator"),
         ("trip", "Holiday or tour", "holiday-and-tour-perk-calculator"),
         ("school", "Free school", "employer-school-perk-calculator"),
         ("med", "Medical bill", "medical-bill-from-employer-checker"),
         ("ride", "Free travel", "transport-employer-free-travel-perk")]
CSS = (".pk-t td:nth-child(n+2){text-align:right}"
       ".pk-chips{display:flex;flex-wrap:wrap;gap:8px;padding:10px 0 4px}"
       ".pk-chips .fld.ck{display:block;position:relative;padding:0;border:0}"
       ".pk-chips label{display:flex;align-items:center;gap:6px;min-height:44px;padding:0 12px;border:1px solid var(--rule);border-radius:var(--r);background:var(--paper);cursor:pointer}"
       ".pk-chips input[type=checkbox]{position:absolute;inset:0;width:100%;height:100%;opacity:0}"
       ".pk-chips .fld:has(input:checked) label{border-color:var(--ink);box-shadow:inset 0 0 0 1px var(--ink);font-weight:600}"
       ".pk-chips .fld:has(input:checked) label:before{content:\"\\2713\"/\"\";color:var(--accText);font-weight:700}"
       ".pk-chips .fld:focus-within label{outline:2px solid var(--acc);outline-offset:2px}")


def tools(ui):
    chip = lambda k, t: ui.chk("pk_" + k, t).replace("<input ", "<input data-nosave data-noshare ", 1)
    grp = lambda k, inner, a="": f'<div class="pk-g" data-pk="{k}"{a} hidden>{inner}</div>'
    fld, seg, sel, chk, fs = ui.fld, ui.seg, ui.sel, ui.chk, ui.fs
    loan = (sel("pu_{i}", "What the loan is for", [("o", "Ordinary: house, vehicle, personal, festival advance"),
                                                  ("d", "Treatment of a disease listed in the rules")], pick="o")
            + fld("bal_{i}", "Loan outstanding, on average through the year", "₹", "3,00,000")
            + fld("rt_{i}", "Interest your employer charges you, % a year", "0 if none", "0", dec=True)
            + fld("mo_{i}", "Months you had it in the year", "Up to 12", "12"))
    form = (
        '<div lang="en-IN">' + fs("Tap each perk you get", '<div class="pk-chips">' + "".join(chip(k, t) for k, t in CHIPS)
                                  + ui.chk("lap", "Company laptop or phone to use")
                                  + "".join(chip(k, t) for k, t, _ in OTHER) + "</div>") + "</div>"
        + grp("gift", fs("Gifts and vouchers",
             fld("gifts", "Gifts in kind, gift vouchers and tokens in the year", "Festival hampers, vouchers, tokens, all together", "12,000")
             + fld("cash", "Cash gifts in the year", "Separately, because cash is treated differently")))
        + grp("loan", ui.rep("ln", "Loans from your employer", loan, label="Loan", add="Add another loan", most=10, least=1)
        + fs("Loan benchmark",
             fld("bench", "Benchmark interest rate, % a year", "SBI's rate for the same kind of loan on 1 April, the first day of the tax year. "
                 "Find it on SBI's website or ask payroll; this page does not carry it.", "", dec=True)))
        + grp("meal", fs("Meals",
             fld("meals", "Meals or meal vouchers a month", "Meals at work, and vouchers usable only where food is sold", "22")
             + fld("mealv", "Value of one meal, ₹", "", "250")))
        + grp("kid", fs("Children's allowances",
             fld("edu", "Children's education allowance received in the year", "", "")
             + fld("kids", "Children it is paid for", "", "2")
             + fld("host", "Hostel allowance received in the year", "", "")
             + fld("hkids", "Children living in a hostel", "", "1")))
        + grp("phone", fs("Phone",
             fld("phone", "Phone bills your employer repaid in the year", "", "")
             + chk("nobill", "It is a flat allowance paid without bills", "Repaid against the bills for official use is the other case")))
        + "".join(grp(k, fld("o_" + k, f"{t}: taxable value a year", "Work it out with the " + ui.tool(s, "calculator for this perk")
                                 + ", then type the answer here", "0"), ' lang="en-IN"') for k, t, s in OTHER)
        + fs("Your tax",
             seg("regime", "Your regime", [("new", "New"), ("old", "Old")], p="regime")
             + fld("salary", "Gross salary a year, without these perks", "To work out the extra tax", "15,00,000", p="salary")
             + ui.opt('<span lang="en-IN">Rather not give your salary?</span>',
                      fld("mrate", "Or your tax rate at the top of your income, %", "Used only if you leave salary blank. Include 4% cess.", "", dec=True)))
    )
    table = ui.table(["Item", "Limit from April 2026", "Regime"], [
        ["Gifts, vouchers and tokens", "Under ₹15,000 in the year", "Both"],
        ["Loans from your employer", "₹2 lakh or less in total; listed diseases at any size", "Both"],
        ["Meals and food-only vouchers", "₹200 a meal", "Both"],
        ["Children's education allowance", "₹3,000 a month for each of up to two children", "Old only"],
        ["Hostel allowance", "₹9,000 a month for each of up to two children", "Old only"],
        ["Phone bills repaid against bills for official use", "Not a taxable perk", "Both"],
        ["Using a laptop, computer, tablet or mobile phone the company still owns", "No taxable value", "Both"],
    ])
    return [dict(
        slug="employer-perks-tax-checker",
        group="salary", order=30,
        name="Employer perks tax checker",
        blurb="Check gifts, loans, meals, children's education and hostel allowances and phone bills against the April 2026 limits, and the tax on the rest.",
        keywords=["perks", "perquisite", "gift voucher", "employer loan", "meal voucher", "education allowance", "hostel allowance",
                  "phone bill", "reimbursement", "rule 15", "rule 280", "salary", "check my package"],
        h1="Employer perks tax checker",
        lede="Tap the perks you get and fill in only their boxes. You see what is tax-free, what is taxable and the extra tax, "
             "on the limits from April 2026.",
        form=form,
        script="t/perks-check.js",
        example={"regime": "old", "salary": "1500000", "gifts": "18000", "cash": "2000", "pu_1": "o", "bal_1": "300000", "rt_1": "4", "mo_1": "12",
                 "bench": "10", "meals": "22", "mealv": "250", "edu": "72000", "kids": "3", "host": "216000", "hkids": "2", "phone": "24000"},
        empty="Enter the perks you receive to see what is taxable.",
        out_title="Your perks",
        next=[("employer-asset-perquisite-calculator", "Bought a laptop, car or furniture from your employer? The perquisite", "en"),
              ("household-perks-perquisite-calculator", "Staff, utilities, club or credit card your employer pays: the perquisite", "en"),
              ("employer-paid-perk-tax-checker", "Employer pays the tax on your perk? What is exempt", "en")],  # round-96 F31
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
                 "taxed as salary, measured against the benchmark rate you enter. A loan for a listed disease is exempt at any size, except any part your medical insurance has paid back to you. "
                 "Payroll may value the loan month by month, so treat the loan figure as an estimate."),
                ("Meals", "Meals and food-only vouchers are tax-free up to ₹200 a meal. The part above ₹200 is shown as taxable here; "
                 "check with your payroll team whether they tax only the excess."),
                ("Education and hostel allowances", "Old regime only: ₹3,000 a month for each of up to two children for education, and ₹9,000 a month "
                 "for each of up to two children in a hostel. In the new regime the whole allowance is taxable. Anything above the limit is taxable."),
                ("Phone bills", "Bills repaid against the bills, for official use, are not a taxable perk. A flat allowance without bills is salary."),
                ("Laptop or phone to use", "Using a laptop, computer, tablet or mobile phone that your employer owns or hires has no taxable value: rule 15 "
                 "leaves these out. If the company sells or gives it to you, that is a perk of its own."),
                ("Car, house, holiday and other perks", "Each has its own calculator. Work out the taxable value there and type it here to get one total."),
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
        css=CSS,
    )]
