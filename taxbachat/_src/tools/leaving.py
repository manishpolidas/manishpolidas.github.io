"""Calculators for leaving a job: gratuity, leave encashment, full and final settlement, salary arrears relief."""

VERIFIED = "2026-12-09"
LIB = ("t/leave-lib.js",)

SRC_ACT = ("Income-tax Act, 2025, section 19: deductions from salaries (gratuity, leave encashment, retrenchment, VRS)",
           "https://www.incometaxindia.gov.in/w/section-19-206")
SRC_CSS = ("Code on Social Security, 2020, chapter V: gratuity (sections 53 to 58), on India Code",
           "https://indiacode.gov.in/handle/123456789/496700")  # round-88: section 53 alone is handle 123456789/539659
SRC_PIB = ("PIB: the four labour codes in force from 21 November 2025, including gratuity for fixed-term staff after one year",
           "https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc20251122702601.pdf")
SRC_WAGES = ("Code on Wages, 2019, section 17: time limit for payment of wages, on India Code",
             "https://www.indiacode.nic.in/")


def kv(ui, rows):
    return ui.bullets([f"<b>{a}.</b> {b}" for a, b in rows])


# ---- BEGIN round-104 H4, H11, H16: a few easy boxes first, the rest folded. Every box keeps its name, default and words. A fold
# with a figure in it opens by itself (openFilled in static/tools.js); LV.ease in static/t/leave-lib.js opens one an answer needs.
def en(text):
    """New words, in English on every language page."""
    return f'<span lang="en-IN">{text}</span>'


def taxbox(ui, what, first=""):
    """The fields every calculator here uses to put a lump sum on top of your salary for the year, folded.
    first: more boxes for the top of the fold. The line under it shows while the salary box is blank and that matters."""
    return (ui.opt("Your tax this year",
                   ui.fld("sal", "Your other salary this year",
                          f"Gross salary from all employers this tax year, before the standard deduction, not counting {what}. "
                          "Include pay for the months you already worked.", "15,00,000")
                   + first
                   + ui.seg("regime", "Regime", [("new", "New"), ("old", "Old")], p="regime")
                   + ui.fld("age", "Your age on 31 March 2027", "Over 60 or 80 changes the old regime only", "35", p="age")
                   + ui.opt("Other income and deductions",
                            ui.fld("oth", "Other income taxed at slab rates", "Interest, rent after 30%, and so on", "0")
                            + ui.fld("ded", "Deductions in the old regime", "80C, 80D and the rest (now sections 123 to 154); ignored in the new regime", "0")),
                   en("Salary, regime and age" if not first else "Salary and TDS so far, regime"))
            + '<p class="small" id="lv-sal" lang="en-IN" hidden></p>')
# ---- END round-104


def tools(ui):
    E, fld, seg, sel, chk, date = ui.E, ui.fld, ui.seg, ui.sel, ui.chk, ui.date
    tool = ui.tool

    # ------------------------------------------------------------------ gratuity
    # round-104 H11: dates and basic pay first
    g_form = (
        ui.fs("Your job",
              date("joined", "Date you joined")
              + date("left", "Your last working day", "The gratuity runs to the end of this day")
              + fld("basic", "Basic pay", "Per month, in the last month you were paid", "60,000"))
        + ui.opt("How your service ends",
              sel("how", "How your service ends", [
                  ("norm", "Resignation, retirement or termination"),
                  ("fixed", "A fixed-term contract ends"),
                  ("death", "Death or disablement"),
                  ("working", "Still working (paid during the job)")],
                  "If you are still working, only the gratuity paid is needed, under What you actually received.", pick="norm")
              + sel("sector", "Who is your employer", [
                  ("cov", "A private employer covered by the gratuity law"),
                  ("not", "A private employer not covered by it"),
                  ("govt", "Government (central, state or local body)")],
                  "Shops, factories, mines, plantations, ports, railways and most establishments with 10 or more staff are covered. "
                  "If unsure, choose the first.", pick="cov"),
              en("Contract ended, death, still working, government job"))
        + ui.opt("Your pay each month",
                fld("da", "Dearness allowance", "Per month, if your pay has it", "0")
                + fld("total", "Total monthly pay, all allowances included",
                      "Basic, DA, HRA, special allowance, employer PF and the rest, before any deductions. Used for the 50% rule below.", "1,00,000")
                + chk("rule50", "Apply the 50% rule of the labour codes",
                      "Under the codes, basic and DA must make up at least half of your total pay when working out gratuity. "
                      "Untick to use basic and DA alone.", on=True)
                + fld("avg10", "Average monthly basic and DA of the last 10 months",
                      "Only for employers not covered by the law. Leave blank to use this month’s basic and DA.", "0"),
                en("DA and total pay. Can raise your gratuity"))
        + ui.opt("What you actually received, and earlier gratuity",
                 fld("recv", "Gratuity your employer paid or offered",
                     "Leave blank to use the amount worked out here. Government staff must enter it.", "0")
                 + fld("prior", "Gratuity already treated as tax-free earlier in your career",
                       "From earlier employers. The ₹20 lakh limit is for your whole career.", "0"), "Optional")
        + taxbox(ui, "the gratuity")
    )
    g_example = {"sector": "cov", "how": "norm", "joined": "2016-01-01", "left": "2026-12-31", "basic": "60000",
                 "total": "100000", "rule50": "1", "sal": "2000000", "regime": "new", "age": "35"}

    gratuity = dict(
        slug="gratuity-calculator",
        next=[("full-and-final-settlement-calculator", "Work out your full and final settlement"), ("leave-encashment-calculator", "Leave encashment calculator"), ("old-vs-new", "Old regime or new?"),
              ("retirement-lumpsum-relief-calculator", "Relief on taxable gratuity (section 157)", "en")],  # round-65 retirement-lumpsum-relief-calculator
        group="salary",
        order=40,
        name="Gratuity calculator",
        blurb="The gratuity you are owed when you leave, how much of it is tax-free, and the tax on the rest.",
        keywords=["gratuity", "15 days", "5 years", "payment of gratuity", "labour code", "fixed term", "10(10)", "tax free"],
        h1="Gratuity calculator",
        lede="Enter two dates and your basic pay to see your gratuity, whether you qualify yet and how much is tax-free.",
        form=g_form,
        script="t/leave-gratuity.js",
        scripts=LIB,
        example=g_example,
        related=["gratuity", "retrenchment-compensation", "leave-encashment", "relief-for-salary-arrears"],
        who=["salaried", "govt", "senior"],
        assume="Tax is for 2026-27, with the gratuity taxed as salary on top of the pay you enter. The tax-free limit uses basic pay and "
               "dearness allowance. The legal amount uses the labour codes’ wages, which can be higher.",
        empty="Enter your joining date and last day to see your gratuity.",
        sections=[
            ("How gratuity is worked out", ui.steps([
                ("Count your service", "From your joining date to your last day. A part year of more than six months counts as a full year; six months or less is dropped."),
                ("Take your last monthly wages", "Basic pay plus dearness allowance. Under the labour codes, if everything else you are paid (HRA, special allowance and so on) is more than half of your total pay, the extra is added back, so wages are never less than 50% of your pay."),
                ("Apply the formula", "15 days’ wages for each year: monthly wages × 15 ÷ 26 × years of service. The 26 is the working days in a month."),
                ("Check the ceiling", "The legal ceiling is ₹20 lakh. Your employer may pay more by choice, but tax-free treatment stops at ₹20 lakh over your whole career."),
            ])),
            ("Who qualifies", ui.bullets([
                "<b>Five years of continuous service</b> for most people, when you resign, retire or are terminated.",
                "<b>One year for fixed-term employees.</b> The Code on Social Security, 2020, in force from 21 November 2025, "
                "gives fixed-term staff gratuity after one year, in proportion to the service they have done.",
                "<b>No minimum for death or disablement.</b> The gratuity is paid to you or your nominee whatever your service.",
                "Gratuity can be cut or withheld if you are dismissed for serious misconduct, or for damage you caused your employer. "
                "That is a legal question; see a lawyer.",
            ])
             # ---- BEGIN round-88 gratuity-calculator (English on every language page)
             + '<div lang="en-IN"><h3>Fixed-term contracts: what the law itself says</h3>' + ui.bullets([
                 "<b>No five-year wait.</b> Section 53(1) of the Code on Social Security, 2020 says five years “shall not be necessary” when the job "
                 "ends by “expiration of fixed term employment”.",
                 "<b>Is one year needed?</b> Section 53 does not name a one-year minimum. Government press notes do: they say gratuity comes after one "
                 "year of continuous service. So a contract shorter than a year is not settled.",
                 "<b>Part years count.</b> Section 53(2) says fixed-term staff, and the family of an employee who died, are paid “on pro rata basis”.",
                 "<b>Example.</b> Wages of ₹26,000 a month and a contract of 1 year 6 months: 26,000 × 15 ÷ 26 × 1.5 = <b>₹22,500</b>. Choose “A fixed-term "
                 "contract ends” above to see yours."]) + "</div>"
             # ---- END round-88 gratuity-calculator
             ),
            ("How it is taxed", kv(ui,
                
                [["Government employee", "All of it"],
                 ["Private, covered by the gratuity law", "The least of ₹20 lakh (over your career), 15 ÷ 26 × last monthly basic and DA × years, and what you received"],
                 ["Private, not covered by the law", "The least of ₹20 lakh, half a month’s average basic and DA of the last 10 months × completed years, and what you received"]])
             + "<p>The tax-free part comes off your salary under section 10(10), now section 19 of the Income-tax Act, 2025, in both regimes. "
               "The rest is taxed as salary at your slab rates. Gratuity paid while you are still working is fully taxed.</p>"),
            ("A worked example", "<p>Joined 1 January 2016, left 31 December 2026: exactly 11 years. Basic pay ₹60,000 and total pay "
             "₹1,00,000. Basic is more than half of total pay, so wages are ₹60,000. Gratuity = 60,000 × 15 ÷ 26 × 11 = <b>₹3,80,769</b>, "
             "all under ₹20 lakh and so all tax-free.</p>"
             "<p>Now say basic is ₹30,000 on the same total pay. The 50% rule lifts wages to ₹50,000, so the legal gratuity for 10 years is "
             "50,000 × 15 ÷ 26 × 10 = ₹2,88,462. The tax-free part uses basic only: 30,000 × 15 ÷ 26 × 10 = ₹1,73,077. The other ₹1,15,385 is taxed as salary.</p>"),
            ("Common mistakes", ui.bullets([
                "Using the total pay instead of basic and DA, or the other way round. The law and the tax rules use different wages.",
                "Counting 4 years 8 months as five. Whether your employer counts it varies; ask HR for it in writing.",
                "Forgetting gratuity from an earlier job. The ₹20 lakh tax-free limit is for your whole career.",
                "Waiting for a form. Gratuity is due without you asking; if it is late, you can claim it from your employer, and then the controlling authority named under the law.",
            ])),
            ("Questions", ui.faq([
                ("Is gratuity paid when I resign?", "Yes, if you have completed the qualifying service: five years for most people, one year for fixed-term staff."),
                ("What changed under the labour codes?", "Fixed-term employees qualify after one year instead of five. Wages are defined with a 50% floor for basic and DA. The formula and the ₹20 lakh ceiling stay as they were at the last check. Rules under the codes are still being finalised in some states, so check with your employer."),
                ("Is gratuity taxed twice?", "No. Whatever is tax-free is shown as a deduction under section 19; only the rest is added to your salary."),
                ("Can I reduce the tax on the taxable part?", "You can claim relief under section 157 (old section 89) by filing Form 39 before your return. Try the "
                 + tool("salary-arrears-relief-calculator", "salary arrears relief calculator") + "; the relief also covers some gratuity paid in a lump."),
                ("What about leave and the final settlement?", "See the " + tool("leave-encashment-calculator", "leave encashment calculator") + " and the "
                 + tool("full-and-final-settlement-calculator", "full and final settlement calculator") + "."),
            ])),
        ],
        sources=[SRC_ACT, SRC_CSS, SRC_PIB,
                 ("Income Tax Department: rules for salary", "https://www.incometaxindia.gov.in/")],
        verified=VERIFIED,
    )

    # ------------------------------------------------------------------ leave encashment
    # round-104 H16: amount, average salary and years first
    l_form = (
        ui.fs("Your leave",
              fld("recv", "Amount you received or will receive", "Leave blank to use days at credit × average salary ÷ 30", "0")
              + fld("avg", "Average monthly salary, last 10 months", "Basic pay plus DA, and commission paid as a fixed percentage of turnover. "
                    "The average of the 10 months before you leave.", "80,000")
              + fld("years", "Years of service with this employer", "Decimals are fine: 12.5", "20", dec=True)
              + seg("when", "When is the leave encashed", [("leave", "At retirement or resignation"), ("work", "While still working")],
                  "Leave cashed while you carry on working is fully taxed.")
              + seg("sector", "Employer", [("pvt", "Private"), ("govt", "Government")],
                    en("Government means the Central or a State Government only. For a local body or public sector company, choose Private.")))
        + ui.opt(en("Days of leave, and earlier tax-free cash"),
                fld("credit", "Leave at credit when you leave, in days", "Or the days you are encashing while working", "300", dec=True)
                + fld("perYear", "Leave your employer gives you each year, in days", "The law counts at most 30 days a year", "30", dec=True)
                + fld("availed", "Leave already taken or encashed in earlier years, in days", "Counted against the 30 days a year", "0", dec=True)
                + fld("prior", "Leave encashment already treated as tax-free earlier", "From earlier employers; ₹25 lakh is for your whole career", "0"),
                en("Can lower the tax-free part"))
        + taxbox(ui, "the leave encashment")
    )

    leave = dict(
        slug="leave-encashment-calculator",
        next=[("full-and-final-settlement-calculator", "Work out your full and final settlement"), ("gratuity-calculator", "Gratuity calculator")],
        group="salary",
        order=41,
        name="Leave encashment calculator",
        blurb="How much of your leave encashment is tax-free when you retire or resign, and the tax on the rest.",
        keywords=["leave encashment", "earned leave", "10(10aa)", "25 lakh", "privilege leave", "retirement", "resign"],
        h1="Leave encashment calculator",
        lede="Got cash for unused leave? See how much is tax-free, and the tax on the rest.",
        form=l_form,
        script="t/leave-encash.js",
        scripts=LIB,
        example={"when": "leave", "sector": "pvt", "avg": "80000", "years": "20", "credit": "450", "perYear": "30",
                 "sal": "2000000", "regime": "new", "age": "50"},
        related=["leave-encashment", "gratuity", "relief-for-salary-arrears", "retrenchment-compensation"],
        who=["salaried", "govt", "senior"],
        assume="Tax is for 2026-27, taxed as salary on top of the pay you enter. Only earned or privilege leave is covered; "
               "encashing other kinds of leave may not qualify.",
        empty="Enter your average salary and your leave to see the result.",
        sections=[
            ("How it works", ui.steps([
                ("While you work", "Cash for leave you encash during your job is salary and fully taxed."),
                ("When you retire or resign", "Central and State Government employees pay no tax on it. Everyone else, including staff of local bodies and public sector companies, pays tax only on the part above the limit below."),
                ("The four limits", "For others, the tax-free amount is the least of: the cash you receive; ₹25 lakh over your career; 10 months’ average salary; and the cash value of the leave at credit, counted at no more than 30 days for each year of service, less leave already taken or encashed."),
                ("Tax on the rest", "The part above the limit is added to your salary for the year and taxed at your slab rates."),
            ])),
            ("Rules at a glance", kv(ui,
                
                [["Career limit for non-government staff", "₹25 lakh (raised from ₹3 lakh for leave encashed on or after 1 April 2023)"],
                 ["Average salary period", "The 10 months before you retire or resign"],
                 ["Leave earned, at most", "30 days for each year of service with that employer, less leave already taken or encashed"],
                 ["Central and State Government employees", "Fully tax-free"],
                 ["In both regimes", "Yes, under section 10(10AA), now section 19 of the Act of 2025"]])),
            ("A worked example", "<p>You retire from a private job with 20 years of service, an average salary of ₹80,000 and 450 days of leave at credit "
             "(the most you could have is 30 × 20 = 600 days). The company pays 450 ÷ 30 × ₹80,000 = ₹12,00,000.</p>"
             "<ul><li>Cash received: ₹12,00,000</li><li>Career limit: ₹25,00,000</li><li>10 months’ average salary: ₹8,00,000</li>"
             "<li>Leave at credit, 15 months: ₹12,00,000</li></ul>"
             "<p>The least is ₹8,00,000, so <b>₹8,00,000 is tax-free</b> and ₹4,00,000 is taxed as salary.</p>"),
            ("Common mistakes", ui.bullets([
                "Encashing leave every year while working and expecting it to be exempt. It is taxed.",
                "Forgetting the ₹25 lakh career limit when you have used some at an earlier job.",
                "Using your gross salary. The limit uses basic and DA (and commission on turnover), not allowances.",
                "Assuming resignation in a few months is different. Resignation is covered, as long as the leave is encashed when you leave.",
            ])),
            ("Questions", ui.faq([
                ("Is leave encashment taxable when I resign?", "Only the part above the limits. Many people with a modest balance pay no tax at all."),
                ("Does the same apply in the new regime?", "Yes. The deduction under section 19 is allowed in both regimes."),
                ("Where is it shown?", "In Form 130, the salary TDS certificate, which should show the tax-free part separately."),
                ("What if my employer pays more than I am entitled to?", "The extra is taxable. The limits above use the leave you are entitled to, not what the policy pays."),
                ("What else do I get when I leave?", "See the " + tool("gratuity-calculator", "gratuity calculator") + " and the "
                 + tool("full-and-final-settlement-calculator", "full and final settlement calculator") + "."),
            ])),
        ],
        sources=[SRC_ACT,
                 ("PIB, 25 May 2023: leave encashment limit raised to ₹25 lakh from 1 April 2023 (notification 31/2023 of 24 May 2023)",
                  "https://www.pib.gov.in/PressReleasePage.aspx?PRID=1927265")],
        verified=VERIFIED,
    )

    # ------------------------------------------------------------------ full and final
    # round-104 H4: dates, pay and leave first
    f_form = (
        ui.fs("Your last month",
              date("joined", "Date you joined", "Needed for the tax-free parts of leave, gratuity and retrenchment compensation")
              + date("lastday", "Your last working day", "Shows the date your payment is due, and ends your service")
              + fld("gross", "Monthly gross pay", "All pay for a full month, before deductions", "1,00,000")
              + fld("basic", "Monthly basic pay and DA", "", "40,000")
              + fld("dpaid", "Days you are paid for in the last month", "", "15", dec=True)
              + fld("dmonth", "Days in that month", "Your payslip may use 30 or 26", "30", dec=True)
              + fld("leaveD", "Leave days to be encashed", "Tax-free for at most 30 days for each year of service", "0", dec=True))
        + ui.opt("What you are owed",
                fld("grat", "Gratuity", "Use the gratuity calculator; blank if none", "0")
                + fld("bonus", "Bonus, incentive or other dues", "Taxed as salary", "0")
                + fld("npay", "Notice pay the employer pays you", "Only if the employer ends your job and pays in place of notice", "0")
                + fld("leaveRate", "Pay for one day of leave", "Leave blank to use basic pay ÷ 30", "0")
                + sel("sep", "Compensation for losing your job", [("none", "None"), ("retr", "Retrenchment compensation"), ("vrs", "Voluntary retirement scheme")], pick="none")
                + fld("sepAmt", "Amount of that compensation", "", "0"),
                en("Gratuity, bonus, notice pay, compensation"))
        + ui.opt("What may be taken off",
                fld("nreq", "Notice period in your contract, in days", "", "60", dec=True)
                + fld("nserved", "Notice days you serve", "Count days you work, not days the employer waives", "60", dec=True)
                + seg("nbasis", "Shortfall is recovered on", [("basic", "Basic pay"), ("gross", "Gross pay")], "Your offer letter says which")
                + fld("pf", "PF taken from this month’s pay", "Your share, usually 12% of basic", "0")
                + fld("pt", "Professional tax", "", "0")
                + fld("claw", "Joining or retention bonus to repay", "Repaid out of the settlement", "0"),
                en("Short notice, PF, bonus to repay"))
        + taxbox(ui, "this settlement", fld("tds", "Tax (TDS) already deducted this year", "Add up your payslips; this month’s TDS is worked out below", "0")
                 + seg("emp", "Employer", [("pvt", "Private"), ("govt", "Government")],
                       en("Government means the Central or a State Government. For a local body, choose Private: its leave cash has a tax-free limit."))).replace("Your other salary this year", "Salary paid earlier this year")
    )

    fnf = dict(
        slug="full-and-final-settlement-calculator",
        group="salary",
        order=42,
        name="Full and final settlement calculator",
        blurb="What you get on your last pay: salary, leave, gratuity and bonus, less notice shortfall, PF and tax, and the date it is due.",
        desc="Full and final settlement calculator: salary, leave, gratuity and bonus on your last pay, less notice "
             "shortfall, PF and tax, and the date it is due.",
        keywords=["f&f", "full and final", "settlement", "notice period", "resignation", "last month salary", "clawback", "retention bonus", "vrs", "retrenchment"],
        h1="Full and final settlement calculator",
        lede="Leaving a job? See what should reach your bank, the tax on it and the date it is due.",
        form=f_form,
        script="t/leave-fnf.js",
        scripts=LIB,
        example={"emp": "pvt", "joined": "2016-12-12", "lastday": "2026-12-11", "gross": "100000", "basic": "40000", "dpaid": "11", "dmonth": "31",
                 "leaveD": "20", "grat": "230769", "nreq": "90", "nserved": "60", "nbasis": "basic", "pf": "4800", "pt": "200",
                 "sal": "2000000", "tds": "190000", "regime": "new", "age": "35"},
        next=[("gratuity-calculator", "Gratuity calculator"), ("leave-encashment-calculator", "Leave encashment calculator"), ("epf-withdrawal-tax-calculator", "Tax on an EPF withdrawal"),
              ("retirement-lumpsum-relief-calculator", "Relief on a taxed gratuity, compensation or commuted pension", "en")],  # round-65 retirement-lumpsum-relief-calculator
        related=["gratuity", "leave-encashment", "retrenchment-compensation", "voluntary-retirement-compensation",
                 "relief-for-salary-arrears", "professional-tax-deduction"],
        who=["salaried"],
        assume="Tax is for 2026-27, worked out on the whole year’s salary and the settlement together. A notice shortfall recovered by the employer is treated "
               "as reducing your taxable pay. Leave is treated as all encashed at the rate you enter.",
        empty="Enter your pay and last month’s days to see your settlement.",
        sections=[
            ("What goes into a full and final settlement", ui.steps([
                ("Salary for the days you worked", "Monthly gross × days paid ÷ days in the month, for the last month."),
                ("Leave encashment", "Unused leave days × a day’s pay, as your leave policy sets it, usually basic ÷ 30."),
                ("Gratuity", "Due on five years of service for most people. Use the gratuity calculator. For the tax-free part, a part year of more than six months counts as a full year; six months or less is dropped."),
                ("Bonus and other dues", "Performance bonus, variable pay, reimbursements and anything the offer letter promises."),
                ("Compensation", "Retrenchment compensation or a voluntary retirement payout, each partly tax-free."),
                ("Less what the employer may recover", "A notice period shortfall, a joining or retention bonus clawback, your PF, professional tax and TDS."),
            ])),
            ("When you must be paid", "<p>Under section 17(2) of the Code on Wages, 2019, in force from 21 November 2025, wages due to a person who is "
             "removed, dismissed, retrenched, or who resigns must be paid within <b>two working days</b>. The calculator adds two working days "
             "(weekends skipped; it does not know your holidays) to your last day. Commentators differ on whether the clock runs from the "
             "date you resign or the date you leave; employers generally take it from your last day. Gratuity has its own time limit under the Code on Social Security; the "
             "old Act allowed 30 days, so check the rules that now apply. If a payment is late, write to HR first, then to the labour authority of your state.</p>"),
            ("The notice period risk", ui.bullets([
                "If you leave before serving your full notice, the employer can recover pay for the days short, if your contract says so. "
                "The calculator uses one day = monthly pay ÷ 30, on basic or gross as you choose. Contracts differ: read yours.",
                "Recovery on gross pay can be more than twice that on basic. Check which one your letter names before you resign.",
                "If the recovery is bigger than what you are owed, you may end up owing money. The Code on Wages limits deductions from wages (section 18); "
                "the remainder is a civil matter between you and your employer.",
                "Ask HR in writing to waive or shorten notice, to be adjusted against leave, or to be bought out. Keep the reply.",
                "A relieving letter and Form 130 are your right whatever the dispute; keep asking if a settlement is held back.",
            ])),
            ("What to check on the statement", ui.bullets([
                "Days paid match your last working day, and any unpaid leave is correct.",
                "Leave balance matches the leave record, and the day rate matches the policy.",
                "Gratuity is shown if you have five years of service (one year for fixed-term staff).",
                "Notice recovery is on the basis your contract states, for the right number of days.",
                "Tax deducted: your total TDS for the year matches the tax on your salary; claim any refund when you file your return.",
                "Employer PF for the month is paid; your UAN shows the exit date. File your PF claim and transfer separately. Withdrawing instead? See the " + ui.tool("epf-withdrawal-tax-calculator", "EPF withdrawal tax calculator") + ".",
            ])),
            ("How the tax is worked out", kv(ui,
                
                [["Salary for last month, bonus, notice pay", "Taxed as salary"],
                 ["Leave encashment", "Taxed, except the exempt part on retirement or resignation: the least of the amount, ₹25 lakh, 10 months’ pay and 30 days’ pay for each year of service (see the leave encashment calculator)"],
                 ["Gratuity", "Tax-free up to the limits in the gratuity calculator"],
                 ["Retrenchment compensation", "Tax-free up to the least of the amount, ₹5 lakh, and 15 days’ average pay for each year of service"],
                 ["VRS compensation", "Tax-free up to ₹5 lakh, once in a lifetime, if the scheme meets the rules"],
                 ["Clawback repaid", "Not deducted for tax in this tool; if you repay in a later year ask a CA about your return"]])),
            ("Questions", ui.faq([
                ("What if I am not paid on time?", "Ask HR in writing and quote the two-working-day rule. If nothing happens, complain to the labour authority of your state; a lawyer can help."),
                ("Can my employer hold my settlement until I return my laptop?", "Many contracts say so. The Code on Wages does not make payment depend on clearance, but the dispute may be slow; return company property and get a receipt."),
                ("Is a notice period buy-out taxable?", "If you pay your employer for the shortfall, it is a recovery; if your employer pays you notice pay, it is taxable salary."),
                ("Can I reduce tax on the lump sum?", "If the settlement bunches pay from earlier years, "
                 "see the " + tool("salary-arrears-relief-calculator", "salary arrears relief calculator") + ". Also see the "
                 + tool("gratuity-calculator", "gratuity calculator") + " and the " + tool("leave-encashment-calculator", "leave encashment calculator") + "."),
            ])),
        ],
        sources=[SRC_WAGES, SRC_ACT, SRC_CSS, SRC_PIB],
        verified=VERIFIED,
    )

    # ------------------------------------------------------------------ arrears
    yrs = [(y, y) for y in ["2026-27", "2025-26", "2024-25", "2023-24", "2022-23", "2021-22", "2020-21", "2019-20", "2018-19"]]
    a_rows = ui.rep("yr", "Arrears for each earlier year",
                    sel("yr_{i}", "The year the arrears are for", yrs, pick="2025-26")
                    + fld("arr_{i}", "Arrears for that year", "The part of the payment that belongs to that year", "2,00,000")
                    + fld("inc_{i}", "Your taxable income that year, without the arrears",
                          "Total income after the standard deduction and deductions, as in that year’s return", "10,00,000")
                    + sel("rg_{i}", "Regime you used that year", [("new", "New regime"), ("old", "Old regime")], pick="new"),
                    label="Year", add="Add another year", most=8,
                    note="Add a row for each year the arrears cover. Tax years before 2020-21 had only the old regime.")
    a_form = (
        # round-107 H20: the date picks the tax year (t/leave-arrears.js). English on every language's page; blank is the usual answer.
        '<div lang="en-IN">' + ui.fs("When you got the arrears",
              ui.date("recv", "Date the arrears were paid to you", "Optional. Blank: received in 2026-27")
              + '<p class="small" id="recvt" hidden>From April 2027 the arrears count in tax year 2027-28. For “this year” below, use your salary from '
                "April 2027 to March 2028 and your age on 31 March 2028. The arrears can then be for 2026-27 too.</p>") + "</div>"
        + ui.fs("This year, 2026-27",
              fld("sal", "Your salary this year, without the arrears", "Gross salary for 2026-27 before the standard deduction", "20,00,000")
              + fld("ded", "Deductions in the old regime", "80C and the rest (now sections 123 to 154); ignored in the new regime", "0")
              + seg("regime", "Regime this year", [("new", "New"), ("old", "Old")], p="regime")
              + fld("age", "Your age on 31 March 2027", "", "35", p="age"))
        + a_rows
    )

    arrears = dict(
        slug="salary-arrears-relief-calculator",
        next=[("retirement-lumpsum-relief-calculator", "Relief on gratuity, compensation or commuted pension", "en")],  # round-65 retirement-lumpsum-relief-calculator
        group="salary",
        order=43,
        name="Salary arrears relief calculator",
        blurb="Relief under section 157 (old section 89) when salary for earlier years is paid late: the tax saved and the Form 39 numbers.",
        keywords=["section 89", "arrears", "10e", "form 39", "section 157", "back pay", "pay revision", "dearness allowance arrears"],
        h1="Salary arrears relief calculator",
        lede="If you were paid salary in 2026-27 that belongs to earlier years, the tax can spread back to those years. "
             "Enter the arrears and your incomes to see the relief you can claim.",
        form=a_form,
        scripts=["t/next-year.js"], script="t/leave-arrears.js",  # leave-arrears.js needs nothing from leave-lib.js (TB.leave)
        example={"sal": "2000000", "regime": "new", "age": "35", "yr_1": "2025-26", "arr_1": "200000", "inc_1": "1000000", "rg_1": "new"},
        related=["relief-for-salary-arrears", "gratuity", "retrenchment-compensation", "family-pension-deduction"],
        who=["salaried", "govt", "senior"],
        assume="Tax before cess is compared, as Form 39 does, and the relief then reduces your tax before the 4% cess. "
               "Your age today is used for every year. Old-regime slabs have been the same since 2017-18; the new regime for 2020-21 to 2022-23 is built into this page.",
        empty="Enter your salary and the arrears for each earlier year.",
        layout="stack",
        sections=[
            ("How the relief works", ui.steps([
                ("Tax this year with and without the arrears", "The difference is the extra tax the arrears cost you in 2026-27, taxed at today’s higher slab."),
                ("Tax in each earlier year with and without its share", "Add each year’s share of arrears to that year’s income and see how much extra tax it would have caused then."),
                ("Relief = tax this year on the arrears − the extra tax in the earlier years", "If the result is zero or negative, there is no relief."),
                ("Claim it", "File Form 39 on the e-filing portal before you file your return, then claim the relief in the return. Form 39 replaced Form 10E for 2026-27; for earlier years’ claims the old Form 10E applies. Rule 73(3) says to file it on or before the due date of your return, so do not leave it for a late return."),
            ])),
            ("What counts", ui.bullets([
                "Salary paid in arrears or in advance, and family pension paid in arrears, plus some lump sums: gratuity, retrenchment compensation, commuted pension.",
                "Arrears for the same year you received them do not qualify.",
                "It only helps if your slab rate this year is higher than the rate in the years the pay belongs to.",
            ])),
            ("A worked example", "<p>In 2026-27 your salary is ₹20,00,000 and you receive ₹2,00,000 of arrears for 2025-26, when your taxable income was ₹10,00,000 (new regime). "
             "This year, tax rises from ₹1,85,000 to ₹2,31,250: ₹46,250. In 2025-26, ₹12,00,000 of income was still tax-free after the rebate, so the extra tax then is nil. "
             "Relief = ₹46,250 − 0 = <b>₹46,250</b>, and with the 4% cess it saves ₹48,100.</p>"),
            ("Common mistakes", ui.bullets([
                "Filing the return before Form 39. Relief without Form 39 is refused.",
                "Using the wrong income for the earlier year. Use the total income after deductions as you filed or would have filed it.",
                "Expecting relief when the earlier years had a higher tax rate. It is zero then.",
                "Claiming it for a lump sum that is already tax-free, such as VRS compensation under section 10(10C) (now section 19).",
            ])),
            ("Questions", ui.faq([
                ("Is section 89 still the section?", "In the Income-tax Act, 2025 the same relief is section 157(1) (relief when salary is paid in arrears or in advance); the form is Form 39 under Rule 73 of the Income-tax Rules, 2026."),
                ("Which year’s form applies?", "Form 39 is for the tax year 2026-27 onwards. For arrears received before 1 April 2026 the old Form 10E still applies."),
                # round-107 H20
                ("What if the arrears come in April 2027 or later?", "Put the date in the first box. Arrears are taxed in the year you are paid, so these count in tax year 2027-28. "
                 "Rates for that year come with the Budget of 1 February 2027. Until this page has them, it works the figure at 2026-27 rates and says so beside the answer."),
                ("Can I use the new regime for the earlier years?", "Use the regime you filed in. In the new regime the 2023-24 to 2025-26 slabs differ, and this page uses the right one for each year."),
                ("What if the relief shows nil?", "Then the arrears are not costing extra tax by being bunched into this year, and Form 39 will not help."),
                ("Related pages", "See the " + tool("gratuity-calculator", "gratuity calculator") + " and the "
                 + tool("full-and-final-settlement-calculator", "full and final settlement calculator") + "."),
            ])),
        ],
        sources=[("Income-tax Act, 2025, section 157: relief when salary is paid in arrears or in advance", "https://www.incometaxindia.gov.in/w/section-157-89"),
                 ("Income Tax Department: Form 39 FAQs", "https://www.incometaxindia.gov.in/documents/d/guest/form-39-faqs"),
                 ("Income Tax Department: FAQs and guidance notes on the forms under the Income-tax Rules, 2026",
                  "https://www.incometaxindia.gov.in/faqs-and-guidance-notes-on-forms-as-per-income-tax-rules-2026")],
        verified=VERIFIED,
    )
    return [gratuity, leave, fnf, arrears]
