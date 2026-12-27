"""Job exit tax desk: before you leave a job, what to collect while you still have access, what in the full and final
settlement may be taxed, what to tell the new employer (Form No. 122), and what to do with your PF.
Script: static/t/job-exit.js. Tests: tests/job_exit_desk.json. CSS prefix: je-. English only (round 67).

Read in the local Gazette text of the Income-tax Act, 2025:
  - section 392(4)(a)(i) (Gazette page 397): the employer "shall take into account the following particulars furnished
    by the assessee, at his option, in such form ... (i) any income under the head “Salaries” due or received by the
    assessee, from any other employer or employers during the tax year". The Finance Act, 2026 (section 56) omits only
    section 202(2)(a)(iii); it does not change 392(4).
  - section 3(1) (page 24): “tax year” means the twelve months period of the financial year commencing on the 1st April.
Income-tax Rules, 2026 (local text):
  - rule 204(1): the particulars of 392(4) go "in Form No. 122" (salary from any other employer, house property loss,
    other income, TDS and TCS).
  - rule 215(1) Table Sl. No. 1: Form No. 130 for TDS under section 392, "By the 15th of June of the financial year
    immediately following the tax year in which the income was paid and tax deducted"; rule 215(2): with more than one
    employer "each of the employers shall issue Part A and B of the certificate in Form No. 130".
  - rule 15 Table Sl. No. 8: an employer's movable asset transferred to the employee is valued at "the actual cost ...
    as reduced by the cost of normal wear and tear and as further reduced by the amount, if any, paid or recovered";
    wear and tear "50% in case of computers and electronic items, by reducing balance method; 20% in the case of motor
    cars, by reducing balance method; and 10% in case of other assets", "for each completed year".
Not sourced here (hedged on the page): whether a loan waived on exit is taxed as a perquisite or as profit in lieu of
salary; how a notice buy-out the employee pays is shown on Form 130; EPFO transfer steps (EPFO's own rules).
"""
from tools import perks_check

VERIFIED = "2026-12-26"
ACT = ("Income-tax Act, 2025, Gazette of India (Extraordinary, Part II, Section 1): section 392(4) (Gazette page 397) "
       "and section 3(1) (page 24) (e-Gazette)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
R204 = ("Income-tax Rules, 2026: rule 204 (Form No. 122) and rule 215 (Form No. 130, by 15 June; Part A and B from "
        "each employer)", perks_check.RULES[1])
EPFO = ("EPFO: frequently asked questions on claims, withdrawals and transfers", "https://www.epfindia.gov.in/site_en/FAQ.php")

# Rule 15 Table Sl. No. 8: wear and tear on an employer's asset you buy: (key, label, rate, reducing balance?)
ASSETS = [("none", "Nothing", 0, True), ("comp", "Laptop, computer, phone or other electronics", 0.5, True),
          ("car", "Company car", 0.2, True), ("oth", "Furniture or any other asset", 0.1, False)]

CSS = (".je-l{margin:8px 0 0;padding-inline-start:20px}.je-l li{margin:4px 0}.je-k[hidden]{display:none!important}"
       ".je-t th,.je-t td{white-space:normal;text-align:start}")


def tools(ui):
    fld, fs, seg, sel, date, tool = ui.fld, ui.fs, ui.seg, ui.sel, ui.date, ui.tool
    form = (
        fs("Your exit",
           date("joined", "Date you joined this employer", "For gratuity and service")
           + date("exit", "Your last working day")
           + date("next", "Date you join the next job", "Leave blank if not fixed yet")
           + seg("notice", "Notice period", [("full", "Serving it in full"), ("short", "Leaving early: I pay or they recover the shortfall"),
                                             ("paid", "Employer pays me notice pay instead")]))
        + fs("PF",
             seg("pf", "What you plan to do with your PF", [("move", "Transfer it to the new job"), ("draw", "Withdraw it"),
                                                            ("wait", "Not decided")])
             + fld("pfyrs", "Years of PF service, counting earlier jobs you transferred from", "Continuous service in whole years", "6", dec=True))
        + fs("Perks and loans",
             fld("loan", "Loan or advance from the employer still unpaid", "Salary advance, car or house loan from the employer", "0")
             + sel("asset", "Buying a company asset when you leave", [(a[0], a[1]) for a in ASSETS], pick="none")
             + '<div class="je-k">'
             + fld("cost", "What the asset cost the employer", "Ask the admin or finance team", "80,000")
             + fld("used", "Completed years the employer used it", "Whole years only", "2")
             + fld("paid", "What you pay for it", "", "10,000")
             + "</div>")
    )
    rows = [["Last payslips, the leave balance and the exit letter", "Before your last day: the HR portal may close"],
            ["Form No. 130, Part A and B, from this employer", "By 15 June after the tax year ends (rule 215)"],
            ["Full and final statement", "With the settlement"],
            ["PF: UAN, passbook, exit date on the EPFO portal", "After the employer marks your exit"],
            ["Form No. 122 to the new employer", "Soon after you join, if it is the same tax year"]]
    t = dict(
        slug="job-exit-tax-desk", group="salary", also=["filing"], order=43,
        name="Job exit tax desk",
        blurb="Leaving a job? What to collect before access goes, what the full and final settlement may tax, PF, and "
              "what to tell the next employer.",
        keywords=["leaving job", "resignation tax", "job change", "switching jobs", "form 122", "form 12b", "last working day",
                  "full and final tax", "notice pay tax", "laptop buyback perquisite", "employer loan exit", "pf transfer",
                  "relieving letter", "two employers"],
        h1="Job exit tax desk: what to collect, what is taxed and what to tell the new employer",
        lede="Enter your last day, your next job and what you are settling with the employer. See the papers to save "
             "while you still have access, the parts of the full and final settlement that may be taxed, what to do "
             "with your PF, and what to give the new employer so it deducts the right tax.",
        desc="Leaving a job? A checklist of papers to collect, what the full and final settlement may tax, PF, and "
             "Form 122 for the new employer.",
        form=form, script="t/job-exit.js", css=CSS,
        data=dict(assets=[dict(k=a[0], label=a[1], rate=a[2], rb=a[3]) for a in ASSETS]),
        example={"joined": "2019-07-01", "exit": "2026-11-30", "next": "2027-01-04", "notice": "full", "pf": "move",
                 "pfyrs": "6", "loan": "0", "asset": "comp", "cost": "80000", "used": "2", "paid": "10000"},
        empty="Enter your last working day.",
        out_title="Your job exit plan",
        assume="Tax year from 1 April to 31 March (section 3(1)). The asset value follows rule 15 Table Sl. No. 8 of "
               "the Income-tax Rules, 2026, on whole years of use. Gratuity, leave encashment and the tax on the "
               "settlement are worked out on their own calculators, linked from the result.",
        small="Information, not advice. Your employer’s policy and your contract decide notice, loans and asset sales.",
        sections=[
            ("The papers and when you get them", ui.table(["What", "When"], rows, "je-t")),
            ("Form No. 122 for the new employer", "<p>When you join a second employer in the same tax year, the new "
             "employer may take into account, at your option, the salary you got from “any other employer or "
             "employers during the tax year” and the tax already deducted (section 392(4)(a) of the Income-tax Act, "
             "2025). Rule 204 of the Income-tax Rules, 2026 says these go in <b>Form No. 122</b>, which replaced Form "
             "12B. Without it, each employer works out TDS as if it were your only one, and you may owe tax when you "
             f"file. See the {tool('two-employers-tax-calculator', 'two employers tax calculator')} and "
             f"{tool('salary-tds-other-credits-form-122', 'Form 122 page')}.</p>"),
            ("Questions", ui.faq([
                ("Is notice pay taxed?", "Notice pay your employer pays you is salary and taxed. If you pay the "
                 "employer for a shortfall, it is recovered from your dues; how it shows on Form No. 130 depends on "
                 "the employer, so check the statement."),
                ("I am buying my company laptop. Is that taxed?", "The value of an employer’s asset transferred to "
                 "you is a perquisite under rule 15: the cost less wear and tear for each completed year of use, less "
                 "what you pay. For electronics the wear and tear is 50% a year on the reducing balance."),
                ("My employer waived a loan when I left. Is it taxed?", "This page does not work it out. A waived "
                 "loan is commonly treated as a benefit from the employment; ask payroll how it is shown on Form "
                 "No. 130 and confirm with a tax professional."),
            ])),
        ],
        next=[("job-loss-path", "Lost your job? How long your money will last", "en"),  # round-90
              ("full-and-final-settlement-calculator", "Work out your full and final settlement"),
              ("gratuity-calculator", "Gratuity and its tax-free part"),
              ("leave-encashment-calculator", "Leave encashment and its tax-free part"),
              ("two-employers-tax-calculator", "Tax with two employers this year"),
              ("epf-withdrawal-tax-calculator", "Tax if you withdraw your PF")],
        sources=[ACT, R204, perks_check.R15, EPFO], verified=VERIFIED,
    )
    return [t]
