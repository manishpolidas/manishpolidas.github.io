"""Month-by-month salary tax plan (part 2 of Professional tax planning): the 12 months of gross pay, TDS and in-hand pay, an investment
calendar for 80C, NPS and 80D, the monthly-SIP-or-lump-sum effect on TDS, advance tax for other income, and the year's key dates as a
calendar file. Scripts: static/t/pro-monthly.js (engine, TB.pro.monthly) and static/t/pro-monthly-page.js."""

VERIFIED = "2026-12-12"

S392 = ("Income-tax Act, 2025, section 392: tax deducted from salary", "https://www.incometaxindia.gov.in/w/section-392-6")
RULES = ("Income-tax Rules, 2026: Notification No. 22/2026, G.S.R. 198(E), 20 March 2026",
         "https://www.incometaxindia.gov.in/w/notification-no.-22/2026-f.-no.-370142/41/2025-tpl-/-g.s.r.-198-e-")
EFILE = ("e-Filing portal: income tax returns, dates and e-Pay Tax",
         "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/income-tax-returns")

CSS = (".pro-strip{display:block;margin:0 0 .5em;font-size:.92em}.pro-strip a,.pro-strip b{white-space:nowrap}.pro-strip b{border-bottom:2px solid currentColor}"
       ".pd-dl{margin:.4em 0;padding-left:1.2em}.pd-dl li{margin:.35em 0}"
       "@media print{.pro-steps,.pro-strip{display:none}}")

import config as C
from tools._pro_steps import strip, CSS as STEPS_CSS

MONTHS = [("1", "April"), ("2", "May"), ("3", "June"), ("4", "July"), ("5", "August"), ("6", "September"), ("7", "October"),
          ("8", "November"), ("9", "December"), ("10", "January"), ("11", "February"), ("12", "March")]


def tools(ui):
    fld, seg, sel, chk = ui.fld, ui.seg, ui.sel, ui.chk
    form = (
        strip("pro-monthly-tax-plan")
        + ui.fs("Your pay",
              fld("gross", "Pay a year, before tax", "Fixed pay including your PF and employer NPS, without the bonus", "18,00,000", p="salary")
              + fld("bonus", "Bonus or variable pay in the year", "Blank means none", "0")
              + sel("bmonth", "Month the bonus is paid", MONTHS, "", pick="12")
              + chk("bknown", "Payroll counts the bonus from April", "Tick if your employer includes it in the estimate from the start")
              + fld("monthsPaid", "Months of the year you are paid by this employer", "Blank means all 12. If you joined mid-year, count from your joining month to March", "", dec=True))
        + ui.fs("Regime and declaration",
                seg("regime", "Regime payroll uses", [("best", "Cheaper one"), ("new", "New"), ("old", "Old")], p="regime")
                + sel("declMonth", "Month your declaration starts counting", MONTHS, "April if you declare at the start; January if you only send proofs", pick="1")
                + fld("age", "Your age on 31 March", "", "30", p="age"))
        + ui.fs("Rent and HRA (old regime)",
                fld("basic", "Basic pay and DA a year", "Blank: half of your CTC from step 1, else 40% of pay", "7,20,000", p="basic")
                + fld("hra", "HRA in your pay a year", "", "3,00,000", p="hra")
                + fld("rent", "Rent you pay in the year", "", "3,60,000", p="rent")
                + seg("city", "City", [("metro", "One of the eight big cities"), ("other", "Elsewhere")], "Big 8: Mumbai, Delhi, Kolkata, Chennai, Bengaluru, Hyderabad, Pune, Ahmedabad", p="city"))
        + ui.fs("Deductions you have declared or made",
                fld("epf", "Your PF (EPF and VPF) a year", "", "86,400", p="epf")
                + fld("enps", "Employer’s NPS a year", "Paid through payroll; both regimes", "0")
                + fld("c80", "Other 80C: PPF, ELSS, life insurance, tuition fees", "Blank means none", "0")
                + fld("homePrin", "Home-loan principal repaid in the year", "Counts within 80C", "0", p="prin")
                + fld("nps1b", "Your own NPS, 80CCD(1B)", "Over ₹50,000 counts under 80CCD(1), within the 80C limit (now sections 124 and 123)", "0")
                + fld("d80self", "Health insurance for you, spouse, children", "80D", "0")
                + fld("d80par", "Health insurance for your parents", "80D", "0")
                + chk("parSenior", "A parent is 60 or older", "Raises their 80D limit")
                + fld("homeInt", "Home-loan interest you will pay", "A home you live in; old regime only", "0", p="home")
                + fld("lta", "Leave travel allowance you will claim", "Old regime only", "0"))
        + ui.fs("Other income and an earlier employer",
                fld("other", "Other income a year", "Interest, rent, freelance: taxed at slab rates. Payroll does not see it", "0")
                + fld("otherTds", "TDS already cut on that other income", "Bank interest TDS, for example", "0")
                + fld("prevSalary", "Pay from an earlier employer this year", "From its Form 16 or a payslip, if you joined mid-year", "0")
                + fld("prevTds", "TDS that employer deducted", "", "0"))
    )
    plan = dict(
        slug="pro-monthly-tax-plan", group="salary", order=28,
        name="Month-by-month salary tax plan",
        title="Month-by-month salary tax plan, TDS and in-hand",
        desc="Month-by-month salary tax plan: your tax deducted from salary, April to March, with the bonus spike, "
             "in-hand pay, an investment calendar and advance tax dates.",
        blurb="April to March: your monthly TDS and in-hand pay, when to invest for 80C, NPS and 80D, and the dates to remember.",
        keywords=["monthly tds", "salary tax month by month", "tds on salary", "bonus tds", "investment calendar", "80c by march", "sip or lump sum",
                  "advance tax salaried", "tax planning calendar", "form 16 date", "in hand salary"],
        h1="Month-by-month salary tax plan",
        lede="See how your employer will spread the year’s tax over April to March, what lands in your bank each month, when a bonus or a late "
             "declaration moves the TDS, and when to put money into 80C, NPS and 80D (now sections 123, 124 and 126) so it counts by 31 March. Your numbers stay in this browser.",
        form=form, script="t/pro-monthly-page.js", scripts=["t/struct-common.js", "t/pro-common.js", "t/pro-monthly.js"], css=CSS + STEPS_CSS, layout="stack",
        example={"gross": "1800000", "bonus": "200000", "bmonth": "12", "basic": "720000", "hra": "300000", "rent": "360000", "city": "metro", "age": "30",
                 "regime": "old", "epf": "86400", "c80": "0", "nps1b": "0", "d80self": "10000", "declMonth": "1", "other": "60000"},
        related=["section-80c", "health-insurance-80d", "nps-extra-50000", "choose-the-cheaper-regime", "employer-nps-contribution", "advance-tax"],
        who=["salaried"],
        out_title="Your 12 months",
        empty="Enter your yearly salary to see the 12 months.",
        assume="Tax year from the year switch, a resident, salary plus the other income you enter. Each month payroll estimates the whole year’s tax, takes off the "
               "TDS already deducted and divides the rest by the months left (section 392). The tax on a bonus is taken in the month it is paid unless payroll counts it "
               "from April. Your employer’s own working may differ by rounding or by how it treats HRA and a bonus.",
        sections=[
            ("How the monthly TDS is worked out", ui.steps([
                ("Estimate the year", "Payroll adds your pay for the whole year, takes off the deductions it knows about (the standard deduction, your PF, employer NPS, and what you declared) and works the tax, with cess."),
                ("Take off what is paid", "It subtracts the TDS already deducted this year."),
                ("Divide by the months left", "What is left is spread over the remaining months, so a late declaration or a bonus changes the later months, not the earlier ones."),
                ("Repeat every month", "Each month the estimate is redone, so the last month’s TDS is whatever is needed to reach the year’s tax.")])),
            ("Dates to remember", ui.bullets([
                "April: give your employer your regime and investment declaration (Form 124, earlier Form 12BB; your employer may use its own form).",
                "January to February: proofs. Your employer sets the date; unproven items are taxed in the last months.",
                "By 31 March: 80C, NPS and 80D payments must be made to count for the year.",
                "Advance tax, if other income makes it due: 15 June, 15 September, 15 December and 15 March.",
                "Mid-June: Form 16 from your employer (the certificate is called Form 130 from tax year 2026-27; check the form your employer gives).",
                "31 July: income tax return, if you have no business income. File by then to keep the choice of the old regime."])),
            ("Questions", ui.faq([
                ("Why is my TDS higher in the bonus month?", "Payroll adds the bonus to the year’s income when it is paid, and many employers take the extra tax at once. Some count it from April and spread it."),
                ("Is a lump sum in March as good as a monthly SIP?", "For the tax for the year, yes if you can show the proof. For cash flow no: payroll cannot count what you have not declared, so TDS runs higher until the proofs are in."),
                ("Do I need advance tax if I am salaried?", "Only if the tax on your other income, after TDS on it, is ₹10,000 or more. Residents aged 60 or over with no business income do not pay it."),
            ])),
        ],
        sources=[S392, RULES, EFILE, C.NPS_80CCE],
        verified=VERIFIED,
    )
    return [plan]
