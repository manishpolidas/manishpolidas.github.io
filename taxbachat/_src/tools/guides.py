"""Guides for situations: a hub at guides/ and one page per situation. See _src/TOOLS.md.

Text in a guide is plain text with links written as placeholders, so the figures stay tied to the breaks:
    [[slug]] or [[slug|text]]    a break in data/*.py (the build fails if the slug doesn't exist)
    {{slug|text}}                a calculator or page from the list in TOOLS.md (checked against PLANNED)
    ((slug|text))                another guide
"""
import re

CHECKED = "2026-12-10"
CHECKED_WORDS = "10 December 2026"

# Every calculator and page slug in TOOLS.md's list (and the pages already built) that a guide may link to.
CALCS = {
    "income-tax-slab-calculator", "old-vs-new", "income-tax-calculator", "advance-tax-calculator",
    "interest-234-calculator", "marginal-relief-calculator", "tax-by-year-comparison", "missing-tax-benefits",
    "deduction-checker", "tax-saving-plan",
    "salary-simulator", "in-hand-salary-calculator", "bonus-tax-calculator", "salary-hike-calculator",
    "compare-job-offers", "first-job-tax-calculator", "salary-structure-optimiser", "two-employers-tax-calculator",
    "payslip-checker", "hra-calculator", "rent-to-parents-calculator", "employer-nps-calculator",
    "company-car-perquisite-calculator", "gratuity-calculator", "leave-encashment-calculator",
    "full-and-final-settlement-calculator", "salary-arrears-relief-calculator", "epf-withdrawal-tax-calculator",
    "share-capital-gains-calculator", "mutual-fund-tax-calculator", "sip-capital-gains-calculator",
    "tax-loss-harvesting-calculator", "dividend-tax-calculator", "capital-gains-statement-analyser",
    "property-capital-gains-calculator", "capital-gains-exemption-calculator", "gold-tax-calculator",
    "crypto-tax-calculator", "esop-tax-calculator", "rsu-tax-calculator", "foreign-shares-tax-calculator",
    "intraday-tax-calculator", "fo-tax-calculator",
    "ppf-calculator", "epf-calculator", "nps-calculator", "nps-vatsalya-calculator", "sukanya-samriddhi-calculator",
    "scss-calculator", "nsc-calculator", "kvp-calculator", "tax-saver-fd-calculator", "elss-calculator",
    "rbi-floating-rate-bonds-calculator", "atal-pension-yojana-calculator",
    "sections", "old-to-new-form-finder", "which-itr-form", "income-heads-finder", "pre-filing-checklist", "refund-estimator",
    "late-filing-fee-calculator", "updated-return-calculator", "revised-return-checker", "notice-explainer",
    "intimation-143-1-checker", "form-16-reader", "ais-matcher", "tds-reconciliation", "documents-checklist",
    "gst-calculator", "gst-registration-checker", "gst-composition-calculator", "gst-itc-calculator",
    "gst-due-dates", "e-invoice-e-way-bill-checker", "gst-export-checker", "presumptive-tax-calculator",
    "tax-audit-checker", "freelancer-tax-calculator", "msme-payment-tracker",
    "residential-status-calculator", "india-days-tracker", "rnor-calculator", "nre-nro-calculator",
    "foreign-tax-credit-calculator", "schedule-fa-helper", "nri-property-tds-calculator", "repatriation-calculator",
    "couple-tax-planner", "child-income-clubbing-calculator", "gift-tax-calculator", "huf-tax-calculator",
    "health-insurance-80d-calculator", "education-loan-80e-calculator", "senior-citizen-tax-calculator",
    "family-pension-tax-calculator", "parents-tax-planner",
    "home-loan-tax-calculator", "rent-vs-buy-calculator", "home-loan-prepayment-calculator",
    "car-loan-tax-calculator", "ev-tax-benefit-calculator", "emi-calculator", "retirement-corpus-calculator",
    "goal-savings-calculator", "emergency-fund-calculator", "life-insurance-cover-calculator",
    "inflation-calculator", "fd-vs-debt-fund-calculator", "tds-rate-finder", "tcs-calculator",
    "form-15g-15h-checker", "pan-aadhaar-link-guide", "rental-income-tax-calculator",
    "multiple-properties-tax-calculator",
}
PAGES = {"my", "ask", "quiz", "myths", "tips", "calendar", "changes", "guides"}
PLANNED = CALCS | PAGES

# Official pages read for what the breaks data doesn't cover. Each guide lists the ones it relies on.
SRC = {
    "itr-faq": ("Income-tax e-filing portal: return filing under the Income-tax Act, 2025 (FAQs)",
                "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/%20income%20tax%20returns-faq"),
    "itr4": ("Income-tax e-filing portal: ITR-4 (Sugam) FAQs, who can use it and its due date",
             "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/itr%204-faqs"),
    "itr1": ("Income-tax e-filing portal: ITR-1 (Sahaj) FAQs",
             "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/ITR1-FAQ"),
    "salaried": ("Income-tax e-filing portal: salaried individuals, ITR-1 and the forms you give your employer",
                 "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-1"),
    "nri": ("Income-tax e-filing portal: non-resident individuals and residential status",
            "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-0"),
    "forms": ("Income-tax e-filing portal: form mapping guide, Income-tax Act, 1961 to 2025",
              "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-06/Navigator%201.pdf"),
    "rule205": ("Income Tax Department: Rule 205 and Form No. 124, an employee’s claims to the employer",
                "https://www.incometaxindia.gov.in/w/rule-205-1"),
    "form122": ("Income Tax Department: Form No. 122, salary from other employers and other income",
                "https://www.incometaxindia.gov.in/w/form-no.-122"),
}

GROUPS = [
    ("Work and pay", ["it-employees", "first-job", "changing-jobs"]),
    ("Working for yourself", ["freelancers", "side-income", "small-business"]),
    ("Income, investments and property", ["multiple-incomes", "investors-and-traders", "landlords"]),
    ("India and abroad", ["nris-coming-home", "working-abroad"]),
    ("Family and later life", ["families", "senior-citizens", "parents-retirement"]),
]

# A row of a plan: (label, months it covers as "YYYY-MM" separated by spaces or "" for a relative step, [items]).
Y = [("April 2026", "2026-04"), ("May 2026", "2026-05"), ("June 2026", "2026-06"), ("July 2026", "2026-07"),
     ("August 2026", "2026-08"), ("September 2026", "2026-09"), ("October 2026", "2026-10"),
     ("November 2026", "2026-11"), ("December 2026", "2026-12"), ("January 2027", "2027-01"),
     ("February 2027", "2027-02"), ("March 2027", "2027-03")]
AFTER = ("April to June 2027", "2027-04 2027-05 2027-06")


def year(*items, after=(), file=()):
    """Twelve months of the tax year, then the months when the return is filed."""
    rows = [(label, m, list(it)) for (label, m), it in zip(Y, items)]
    if after:
        rows.append((AFTER[0], AFTER[1], list(after)))
    if file:
        rows.append(file)
    return rows


GUIDES = [
    # ------------------------------------------------------------------ IT employees
    dict(
        slug="it-employees",
        name="IT employees",
        line="Salary structure, RSUs and ESPP, employer NPS, HRA or a home loan, bonuses and a stint abroad.",
        title="Tax guide for IT employees, 2026-27",
        desc="An IT employee’s tax year: salary structure, RSUs and ESPP, Schedule FA, employer NPS, HRA or a home "
             "loan, bonuses and foreign assignments, month by month.",
        h1="Tax in an IT job: your 2026-27 plan",
        lede="A tech salary has more moving parts than most: a flexible pay structure, shares from a foreign parent, "
             "a bonus, sometimes a stint abroad. Here is what matters most this year and what to do each month.",
        short="Pick your regime on your real numbers, move part of your pay into employer NPS, keep a record of every "
              "RSU and ESPP share and report them in Schedule FA, and file by 31 July 2027.",
        who=[
            "You work for an IT services firm, a product company or a global capability centre in India.",
            "Your pay has a flexible benefit plan, a variable bonus, or both.",
            "You get RSUs or ESPP shares of a listed company, often a foreign parent.",
            "You may go abroad on assignment, or you are weighing a home loan against renting near the office.",
        ],
        notyou="((first-job|Your first job)), ((changing-jobs|changing jobs)) and ((side-income|side income)) have "
               "their own guides.",
        keys=[
            ("Pick the regime on your real numbers", "₹12.75 lakh of salary, no tax",
             "The new regime is the default. It takes no tax on taxable income up to ₹12 lakh, which is ₹12.75 lakh "
             "of salary after the ₹75,000 standard deduction. The old regime only wins when HRA, 80C, 80D (now sections 123 and 126), home-loan "
             "interest and NPS add up to a lot. With no business income you can switch each year in a return filed "
             "on time. See [[choose-the-cheaper-regime]] and [[rebate-87a-new-regime|the ₹12 lakh rebate]]."),
            ("Put part of your pay into employer NPS", "Up to 14% of basic pay and DA",
             "Your employer’s NPS contribution comes off your income up to 14% of basic pay and DA in the new "
             "regime, 10% in the old, on top of 80C. Employer EPF, NPS and superannuation together above ₹7.5 lakh a "
             "year are taxed as a perk. See [[employer-nps-contribution]] and [[employer-pf-contribution]]."),
            ("Reshape the flexible pay at the start of the year", "₹200 a meal",
             "In the new regime, meal cards up to ₹200 a meal (about ₹52,800 a year), phone and internet bills, a "
             "company car lease and work travel still cut tax. HRA, LTA and children’s allowances help only in the "
             "old regime. See [[restructure-your-ctc]], [[meal-vouchers]] and [[car-from-your-employer]]."),
            ("RSUs and ESPP: salary first, shares after", "24 months to long-term",
             "Shares you get from your employer are taxed as salary when you get them: RSUs when they vest, ESPP "
             "shares when you buy them below market value. Your employer cuts TDS on that value, and it becomes your "
             "cost. When you sell, only the rise after that is a capital gain: foreign shares turn long-term after "
             "24 months and then pay 12.5%; sold sooner, the gain is taxed at your slab rate, and the rupee’s move "
             "counts too. See [[hold-esop-shares-for-long-term-rates]] and [[long-term-holding-periods]]."),
            ("Report foreign shares every year", "Schedule FA, even if you sold nothing",
             "While you are resident and ordinarily resident, shares of a foreign parent and the broker account that "
             "holds them go in Schedule FA, the foreign assets part of your return, every year, even when you sold "
             "nothing. That rules out ITR-1, which can’t be used with assets outside India. Leaving them out can bring "
             "a penalty under the Black Money Act. See [[foreign-tax-credit-on-rsus]]."),
            ("Get credit for US tax on dividends", "25% withheld in the US",
             "Dividends on US shares usually have 25% withheld there. India taxes the dividend too, and credits the "
             "US tax only if you file the foreign tax credit form (Form 67 for 2025-26 and earlier; Form 44 from 2026-27, rule 76) before or with your "
             "return. See [[foreign-tax-credit-on-rsus|credit for foreign tax on RSU and ESPP shares]] and "
             "[[dtaa-relief-and-foreign-tax-credit]]."),
            ("HRA, a home loan, or both", "50% of salary in Bengaluru, Hyderabad and Pune",
             "From April 2026 Bengaluru, Hyderabad, Pune and Ahmedabad join the cities where up to 50% of salary can "
             "be HRA-free. You can claim HRA for the flat you rent and interest on a home you own elsewhere, both "
             "in the old regime. In the new regime neither helps for a home you live in. See [[hra-exemption]], "
             "[[hra-and-home-loan-together]] and [[home-loan-interest-24b]]."),
            ("Bonus and arrears", "Taxed at your top slab",
             "A bonus is part of your salary, taxed at your highest slab rate, and your employer cuts TDS on it. "
             "Salary for earlier years paid late in one lump can get [[relief-for-salary-arrears|section 89 relief]] "
             "if you file Form 39 (which replaced Form 10E) before your return."),
        ],
        plan=year(
            ["Tell HR which regime to use for this year’s TDS.",
             "Choose the flexible pay split: employer NPS, meal card, phone and internet bills. See "
             "[[restructure-your-ctc]]."],
            ["Start a vesting record: for each vest or ESPP purchase, the date, the number of shares, the value "
             "payroll used and the tax withheld."],
            ["15 June: first advance tax instalment, 15% of the year’s tax, if sales of shares or dividends will "
             "leave you owing ₹10,000 or more after TDS. See [[advance-tax]]."],
            ["Check your payslip shows the tax on any vest this quarter.",
             "Last year’s return, with Schedule FA, if you haven’t filed it yet."],
            ["Check AIS for dividends and share sales it already knows about. See [[check-ais-and-form-26as]]."],
            ["15 September: second instalment, 45% of the year’s tax by now."],
            ["Going abroad on assignment? Count your days in India for the year: see ((working-abroad|working "
             "abroad))."],
            ["Before you sell shares that vested in a past year, check the vest date: foreign shares need more "
             "than 24 months for long-term rates."],
            ["15 December: third instalment, 75% by now.",
             "31 December: last day for a late return for 2025-26. See [[belated-return-2025-26]]."],
            ["Old regime: hand in proofs with Form 124 (the old Form 12BB): rent receipts, 80C, 80D and the "
             "home-loan certificate."],
            ["Check that the year’s vests and bonus are in your TDS, so March holds no surprise."],
            ["15 March: last instalment. See [[advance-tax-by-15-march]].",
             "31 March: old-regime payments for 80C, 80D and NPS. Book up to ₹1.25 lakh of long-term gains on "
             "Indian shares. See [[harvest-long-term-gains]]."],
            after=["Form 130 (the old Form 16) by mid-June. Collect the broker’s statements of vests, sales and "
                   "dividends, and file the foreign tax credit form before your return."],
            file=("July 2027", "2027-07",
                  ["File by 31 July 2027 with Schedule FA, and e-verify within 30 days. See "
                   "[[file-on-time-to-keep-old-regime]]."]),
        ),
        calcs=[
            ("old-vs-new", "Old vs new regime calculator", "Which regime costs you less this year."),
            ("salary-structure-optimiser", "Salary structure optimiser", "How to split your CTC for less tax."),
            ("employer-nps-calculator", "Employer NPS calculator", "What moving pay into employer NPS saves."),
            ("rsu-tax-calculator", "RSU tax calculator", "Tax at vesting, and on the sale later."),
            ("foreign-shares-tax-calculator", "Foreign shares tax calculator", "Gains on US shares, in rupees."),
            ("schedule-fa-helper", "Schedule FA helper", "What to report for foreign shares and accounts."),
            ("foreign-tax-credit-calculator", "Foreign tax credit calculator", "Credit for US tax on dividends."),
            ("hra-calculator", "HRA calculator", "How much of your HRA is tax-free."),
            ("bonus-tax-calculator", "Bonus tax calculator", "What a bonus leaves you after tax."),
        ],
        mistakes=[
            "Treating the tax withheld at vesting as the end of it: the sale is taxed again on any rise after "
            "vesting, and dividends are taxed in India too.",
            "Leaving foreign shares out of Schedule FA because nothing was sold, or filing ITR-1 while holding them.",
            "Counting a year from the vest date: foreign shares need more than 24 months to be long-term.",
            "Losing the US tax on dividends by not filing the foreign tax credit form.",
            "Claiming HRA in the new regime, or forgetting the landlord’s PAN when rent is over ₹1 lakh a year.",
            "Pushing employer NPS so high that EPF, NPS and superannuation together pass ₹7.5 lakh a year.",
        ],
        ca=[
            "You sold foreign shares bought or vested over several years: working out each lot’s cost in rupees "
            "is easy to get wrong.",
            "You were abroad for part of the year and your residence isn’t clear.",
            "You hold ESOPs in an Indian startup and the tax was deferred.",
            "You got a notice about foreign assets or foreign income.",
        ],
        sources=["salaried", "rule205", "itr-faq"],
        related=["changing-jobs", "working-abroad", "investors-and-traders", "multiple-incomes"],
    ),

    # ------------------------------------------------------------------ First job
    dict(
        slug="first-job",
        name="Your first job",
        line="PAN and UAN, choosing a regime, Form 124 (the old 12BB), whether to file, and your first investments.",
        title="Tax guide for your first job, 2026-27",
        desc="Your first salary and tax in 2026-27: PAN and UAN, choosing the regime, Form 124 (the old 12BB), "
             "whether to file a return, and your first investments.",
        h1="Your first salary: the tax basics for 2026-27",
        lede="Most first salaries pay no income tax at all in 2026-27. There are still a few things to set up in "
             "your first month, and a return worth filing.",
        short="Salary up to ₹12.75 lakh pays no tax in the new regime. Give HR your PAN, keep one UAN for life, "
              "tell HR your regime, and file a return if your income is over ₹4 lakh or any tax was deducted.",
        who=[
            "You started your first full-time job this year, or will soon.",
            "You may have had a stipend or an internship before, but not a full year’s salary.",
            "You don’t yet have a home loan, children or many investments to claim.",
        ],
        notyou="Moving on already? See ((changing-jobs|changing jobs)). In tech? See ((it-employees|IT employees)).",
        keys=[
            ("No tax up to ₹12.75 lakh of salary", "₹12.75 lakh",
             "The new regime takes ₹75,000 off salary as the [[standard-deduction]], and a rebate wipes out the tax "
             "on taxable income up to ₹12 lakh, for residents. So salary up to ₹12.75 lakh pays nothing, and a little "
             "above it [[marginal-relief-12-lakh|marginal relief]] stops the tax jumping. See "
             "[[rebate-87a-new-regime]]."),
            ("Give HR your PAN, and keep one UAN", "One UAN for life",
             "Your employer deducts tax against your PAN, and it shows in Form 26AS, so a wrong PAN means missing "
             "credit. If your pay includes PF, your account has a Universal Account Number (UAN): link it to "
             "Aadhaar and give the same UAN to every later employer. See [[transfer-epf-when-changing-jobs]] and "
             "[[check-ais-and-form-26as]]."),
            ("Choose a regime, then tell HR", "New regime is the default",
             "Your employer deducts tax each month in the regime you choose, and with no business income you can "
             "change your mind when you file. With salary of ₹12.75 lakh or less and no other income, the new regime "
             "charges nothing, so the old one can’t beat it. See [[choose-the-cheaper-regime]]."),
            ("Form 124 only if you claim something", "Form 124, the old 12BB",
             "In the old regime you tell your employer about rent, 80C (now section 123) savings and other claims on Form 124 (Form "
             "12BB until March 2026), with proofs, usually between January and March. Without it, tax is deducted "
             "with no deductions; missed claims can still go in your return. See [[hra-exemption]] and "
             "[[claim-what-your-employer-missed]]."),
            ("File a return, even with nil tax", "Refund interest 0.5% a month",
             "If your income after the standard deduction is over ₹4 lakh, you have to file even when the rebate "
             "makes your tax nil. If tax was deducted but you owe nothing, filing is how you get it back, with "
             "interest of 0.5% a month; pre-validate your bank account on the e-filing portal first. See "
             "[[claim-a-tds-refund]]."),
            ("First investments: let the goal lead", "EPF interest tax-free",
             "Your EPF contribution already saves for you, and its interest is tax-free in both regimes. In the new "
             "regime 80C gives nothing, so pick by goal: [[ppf]] is tax-free in both regimes, and long-term gains on "
             "equity funds are tax-free up to ₹1.25 lakh a year. In the old regime [[elss]] and PPF also count for "
             "80C. See [[epf-and-vpf]]."),
            ("Health cover from work, and your own", "₹25,000 under 80D (now section 126), old regime",
             "Group health insurance your employer pays for isn’t taxed, but it ends with the job. A policy you buy "
             "yourself counts under 80D up to ₹25,000 a year in the old regime. See "
             "[[employer-group-health-insurance]] and [[health-insurance-80d]]."),
        ],
        plan=year(
            ["Joining: give HR your PAN, your bank details and any UAN you already have, and say which regime to "
             "use."],
            ["Read your first payslip: basic pay, HRA, PF and TDS. Check your UAN is linked to Aadhaar. See "
             "[[epf-and-vpf]]."],
            ["Register on the e-filing portal with your PAN and pre-validate your bank account. Check your PAN is "
             "linked to Aadhaar: {{pan-aadhaar-link-guide|PAN-Aadhaar link guide}}."],
            ["Had a stipend or a job last year with tax cut? File last year’s return by 31 July to get it back."],
            ["Check the PF passbook: your 12% and your employer’s share should show each month."],
            ["Pick a first investment, if any: PPF, an equity fund SIP, or both. See [[ppf]]."],
            ["Group cover thin? Compare a personal health policy. See [[employer-group-health-insurance]]."],
            ["Festival gifts and vouchers from your employer are tax-free if the year’s total is under ₹15,000. "
             "See [[gifts-from-your-employer]]."],
            ["Nothing due for most first jobs. Interest from savings and deposits is taxable: note it."],
            ["Old regime only: Form 124 with rent receipts and 80C proofs, by your employer’s deadline."],
            ["Check the TDS so far against what you expect for the year."],
            ["31 March: last day for this year’s 80C and 80D payments in the old regime. See [[section-80c]]."],
            after=["Form 130 (the old Form 16) by mid-June. Download AIS and check the salary, interest and TDS. "
                   "See [[check-ais-and-form-26as]]."],
            file=("July 2027", "2027-07",
                  ["File by 31 July 2027, and e-verify within 30 days. See [[file-on-time-to-keep-old-regime]]."]),
        ),
        calcs=[
            ("first-job-tax-calculator", "First job tax calculator", "Your tax and take-home on a first salary."),
            ("in-hand-salary-calculator", "In-hand salary calculator", "What reaches your bank each month."),
            ("old-vs-new", "Old vs new regime calculator", "Which regime costs you less."),
            ("payslip-checker", "Payslip checker", "Whether your payslip adds up."),
            ("hra-calculator", "HRA calculator", "How much HRA is tax-free if you rent."),
            ("epf-calculator", "EPF calculator", "What your PF grows to."),
            ("ppf-calculator", "PPF calculator", "What steady PPF deposits grow to."),
            ("which-itr-form", "Which ITR form", "The return form that fits your income."),
        ],
        mistakes=[
            "Not filing because the tax is nil, and leaving a TDS refund behind.",
            "Starting a second UAN at a new job instead of giving the old one.",
            "Buying insurance or a tax-saver product in March while in the new regime, where 80C gives nothing.",
            "Asking for the old regime at work without the deductions to back it: more tax is cut each month, "
            "though you can switch when you file.",
            "Paying rent in cash with no receipts, then trying to claim HRA.",
            "Forgetting savings and deposit interest: it is taxable and appears in your AIS.",
        ],
        ca=[
            "One salary rarely needs a chartered accountant.",
            "Get help if you also freelance, trade shares or F&O, have income abroad, or receive a tax notice.",
        ],
        sources=["salaried", "rule205", "itr-faq"],
        related=["changing-jobs", "it-employees", "families"],
    ),

    # ------------------------------------------------------------------ Changing jobs
    dict(
        slug="changing-jobs",
        name="Changing jobs",
        line="Two employers in one year, your old salary, notice pay, full and final settlement, PF, gratuity and "
             "joining bonuses.",
        title="Tax guide for changing jobs, 2026-27",
        desc="Switching jobs in 2026-27: two employers in one year, the old salary on Form 122, notice pay, "
             "full and final settlement, PF transfer and gratuity.",
        h1="Changing jobs: keep the tax straight",
        lede="A job change splits your year across two employers who don’t talk to each other. That is where most "
             "surprises come from: too little tax cut, the standard deduction counted twice, and PF withdrawn by "
             "mistake.",
        short="Give your new employer your old salary and TDS on Form 122, move your PF instead of withdrawing it, "
              "check the full and final settlement for its tax-free parts, and expect to pay any balance before you "
              "file.",
        who=[
            "You moved jobs between April 2026 and March 2027, or plan to.",
            "You are serving notice, negotiating a buy-out or a joining bonus.",
            "You were laid off and received a settlement.",
        ],
        notyou="Still in your first job? See ((first-job|your first job)). In tech with RSUs? See "
               "((it-employees|IT employees)).",
        keys=[
            ("Tell the new employer about the old salary", "Form 122, the old 12B",
             "Each employer works out tax as if its salary were all you earn, so both may use the lower slabs and the "
             "rebate. Give your new employer your earlier salary and TDS for the year on Form 122 (Form 12B until "
             "March 2026) and it can deduct the right amount. The [[standard-deduction]] is one deduction a year, "
             "however many employers you had."),
            ("Expect a balance, and pay it early", "1% a month interest",
             "If the old salary wasn’t declared, the year’s TDS falls short. A shortfall over ₹10,000 was due as "
             "advance tax, and interest of 1% a month runs on it, so pay the balance as soon as you know it. See "
             "[[pay-self-assessment-tax-before-filing]] and [[advance-tax]]."),
            ("Move your PF, don’t withdraw it", "Tax-free after 5 years",
             "Keep the same UAN and transfer the old balance online with Form 13. Withdraw before five years of "
             "service in all and the employer’s share and the interest are taxed, with TDS of 10% on ₹50,000 or "
             "more. See [[transfer-epf-when-changing-jobs]] and [[epf-withdrawal-after-five-years]]."),
            ("Know the tax-free parts of the settlement", "Gratuity ₹20 lakh, leave ₹25 lakh",
             "Gratuity, usually after five years of service, is tax-free up to a formula amount, at most ₹20 lakh over your career. Leave "
             "encashed when you resign is tax-free up to ₹25 lakh over your career, within four limits. Pay for the "
             "last days, notice pay you receive and any bonus are taxed as salary. See [[gratuity]] and "
             "[[leave-encashment]]."),
            ("Buy-outs and joining bonuses are pay", "Taxed in the year you get it",
             "A joining or retention bonus is salary, taxed when it is paid. If your new employer buys out your "
             "notice, ask HR how it will show on Form 130 (the old Form 16). If you later repay a joining bonus, the "
             "tax already deducted isn’t reversed by itself: ask a CA how to treat the repayment. See "
             "[[retrenchment-compensation]] for how other settlement payments are taxed."),
            ("Laid off? Part of the compensation is tax-free", "Up to ₹5 lakh",
             "Retrenchment compensation is tax-free up to the lower of ₹5 lakh and 15 days’ average pay for each "
             "year of service. Group health cover ends on your last day, so line up your own. See "
             "[[retrenchment-compensation]] and [[employer-group-health-insurance]]."),
            ("Two Form 130s, one return", "Both salaries, one standard deduction",
             "Each employer issues its own Form 130. In your return, add both salaries, take the standard deduction "
             "once, and claim the TDS from both. With no business income you choose the regime in the return, "
             "whatever each employer used. See [[check-ais-and-form-26as]] and [[choose-the-cheaper-regime]]."),
        ],
        plan_note="A job change can fall in any month, so this plan runs from the move rather than the calendar.",
        plan=[
            ("Before you resign", "", [
                "Compare the offers on in-hand pay in your regime.",
                "Check when you reach five years of service: leave a few weeks short and you can lose gratuity. "
                "See [[gratuity]].",
                "Read the joining bonus clawback and any share vesting dates."]),
            ("During your notice", "", [
                "Ask HR for the full and final date, your leave balance and how any notice recovery or buy-out will "
                "be shown.",
                "Don’t apply to withdraw your PF. See [[epf-withdrawal-after-five-years]]."]),
            ("Your last day", "", [
                "Get the relieving letter, the last payslip and a statement of salary and TDS for the year so far.",
                "Health cover ends: start your own policy if you need one."]),
            ("First month in the new job", "", [
                "Give your existing UAN, and the old salary and TDS on Form 122.",
                "Choose a regime for TDS; in the old regime, declare rent and investments on Form 124."]),
            ("Within two months", "", [
                "Request the PF transfer online with Form 13 and check the passbook shows the old balance. See "
                "[[transfer-epf-when-changing-jobs]]."]),
            ("15 December and 15 March", "2026-12 2027-03", [
                "If TDS from both jobs will fall ₹10,000 or more short, pay advance tax to cut the interest. See "
                "[[advance-tax-by-15-march]]."]),
            ("January to March 2027", "2027-01 2027-02 2027-03", [
                "Proofs to the new employer by its deadline; old-regime savings by 31 March. See [[section-80c]]."]),
            ("By mid-June 2027", "2027-04 2027-05 2027-06", [
                "Form 130 from each employer. Compare both with AIS."]),
            ("By 31 July 2027", "2027-07", [
                "File with both salaries and one standard deduction, after paying any balance. See "
                "[[pay-self-assessment-tax-before-filing]]."]),
        ],
        calcs=[
            ("two-employers-tax-calculator", "Two employers tax calculator", "The tax still due after both TDS."),
            ("full-and-final-settlement-calculator", "Full and final settlement calculator",
             "What is taxed in your settlement."),
            ("gratuity-calculator", "Gratuity calculator", "Your gratuity and its tax-free part."),
            ("leave-encashment-calculator", "Leave encashment calculator", "Tax on leave paid out when you leave."),
            ("compare-job-offers", "Compare job offers", "Two offers side by side, after tax."),
            ("epf-calculator", "EPF calculator", "What your PF grows to if you keep it."),
            ("advance-tax-calculator", "Advance tax calculator", "What to pay by 15 December and 15 March."),
        ],
        mistakes=[
            "Not telling the new employer about the old salary, then facing a bill with interest.",
            "Withdrawing PF on a job change before five years of service in all.",
            "Starting a second UAN instead of giving the old one.",
            "Taking the standard deduction twice in the return because there are two Form 130s.",
            "Resigning a few weeks short of five years and losing gratuity.",
            "Assuming a joining bonus repaid later gives the tax back on its own.",
        ],
        ca=[
            "Your settlement includes retrenchment or voluntary retirement compensation, a large notice recovery or "
            "a bonus you repaid.",
            "You are leaving a startup with ESOPs whose tax was deferred: leaving starts a 14-day clock. See "
            "[[esop-tax-deferral-at-startups]].",
            "Arrears for earlier years need section 89 relief and Form 39 (earlier Form 10E).",
        ],
        sources=["form122", "rule205", "salaried"],
        related=["first-job", "it-employees", "multiple-incomes"],
    ),

    # ------------------------------------------------------------------ Freelancers
    dict(
        slug="freelancers",
        name="Freelancers",
        line="Freelancing full time: presumptive tax under 44ADA, TDS from clients, advance tax, GST and foreign "
             "clients.",
        title="Tax guide for freelancers, 2026-27",
        desc="Freelancing full time in 2026-27: presumptive tax under 44ADA, TDS from clients, advance tax, "
             "GST registration, exports under a LUT and your return.",
        h1="Freelancing full time: your 2026-27 plan",
        lede="Freelance income is taxed as income from a profession. For most freelancers presumptive tax keeps it "
             "simple: declare half your receipts as profit, keep no books, and pay the year’s tax in one go by 15 "
             "March.",
        short="If your work is a listed profession and receipts stay under ₹75 lakh, 44ADA (now section 58) taxes half of them. Pay "
              "advance tax by 15 March, register for GST once you cross ₹20 lakh, file a LUT for foreign clients, "
              "and file by 31 August 2027.",
        who=[
            "You work for yourself in a profession: software, engineering, consulting, medicine, law, accountancy, "
            "architecture or similar.",
            "Clients pay you in India, from abroad, or both.",
            "Freelancing is your main income.",
        ],
        notyou="Freelancing next to a job? See ((side-income|side income)). Selling goods or running a shop? See "
               "((small-business|small business)).",
        keys=[
            ("44ADA: tax on half your receipts", "50% of receipts",
             "If your work is a listed profession (medical, legal, engineering, architecture, accountancy, technical "
             "consultancy, interior decoration, information technology, film artists, company secretaries and a few "
             "others) and receipts are up to ₹75 lakh with no more than 5% in cash (₹50 lakh otherwise), you can "
             "declare 50% as profit and keep no books. Not on the list? Ask a CA whether 44AD or books fit. See "
             "[[presumptive-tax-for-professionals]]."),
            ("Up to ₹24 lakh of receipts can mean no tax", "₹12 lakh of income, nil tax",
             "Under 44ADA, ₹24 lakh of receipts is ₹12 lakh of income, which pays no tax in the new regime for a "
             "resident with no other income. With business or professional income you can leave the new regime and "
             "come back only once in your life, so choose with care. See [[rebate-87a-new-regime]] and "
             "[[choose-the-cheaper-regime]]."),
            ("TDS from clients is an advance, not extra tax", "10% TDS",
             "Indian clients usually deduct 10% TDS from professional fees. It shows in Form 26AS against your PAN "
             "and comes off your tax. If it will be more than your tax, apply for a lower or nil deduction "
             "certificate in Form 128 (the old Form 13). See [[lower-tds-certificate]]."),
            ("Advance tax in one go by 15 March", "15 March",
             "On 44ADA you can pay the whole year’s advance tax in one instalment by 15 March. Without it, it is 15% "
             "by 15 June, 45% by 15 September, 75% by 15 December and all by 15 March. If your tax after TDS is under "
             "₹10,000, none is needed. See [[one-advance-tax-payment-for-presumptive-tax]] and [[advance-tax]]."),
            ("GST: ₹20 lakh, and exports under a LUT", "₹20 lakh threshold",
             "You need GST registration once turnover crosses ₹20 lakh for services (lower in some states), counting "
             "exports, and must apply within 30 days of crossing. Once registered, file a Letter of Undertaking "
             "each year and invoice foreign clients without IGST. See [[gst-registration-threshold]] and "
             "[[export-services-under-lut]]."),
            ("Keep books if your costs are high", "Laptop at 40% a year",
             "If your real expenses are more than half your receipts, books can beat 44ADA: the work share of rent, "
             "internet and phone, and depreciation on your laptop, come off your income. You can’t claim them and "
             "use 44ADA in the same year. See [[home-office-costs-for-freelancers]] and [[business-expenses]]."),
            ("Your own retirement and health cover", "₹50,000 for NPS, old regime",
             "No employer means no EPF or group health cover. In the old regime your own NPS gets up to ₹50,000 "
             "over the ₹1.5 lakh 80C limit (now section 123), and health insurance counts under 80D (section 126). PPF stays tax-free in both "
             "regimes. See [[nps-extra-50000]], [[health-insurance-80d]] and [[ppf]]."),
        ],
        plan=year(
            ["Apply for a lower TDS certificate if clients’ 10% will be more than your tax: it covers payments "
             "after it is issued. See [[lower-tds-certificate]]."],
            ["Use one bank account for work, and keep a register of invoices, receipts, TDS and cash."],
            ["15 June: first instalment, 15% of the year’s tax, if you are not on 44ADA."],
            ["Check each client’s TDS appears in Form 26AS. See [[check-ais-and-form-26as]]."],
            ["31 August: last year’s return was due if you have business or professional income and no audit."],
            ["15 September: second instalment, 45%, if not on 44ADA."],
            ["Halfway check: are receipts heading past ₹20 lakh (GST) or ₹75 lakh (44ADA)?"],
            ["Registered for GST? Last year’s missed input tax credit can be claimed until 30 November. See "
             "[[gst-input-tax-credit]]."],
            ["15 December: third instalment, 75%, if not on 44ADA.",
             "31 December: last day for a late return for 2025-26. See [[belated-return-2025-26]]."],
            ["Estimate the year’s receipts, expenses and tax."],
            ["Need equipment? Put it to use by 31 March and, with books, it is depreciated this year. See "
             "[[depreciation-and-the-180-day-rule]]."],
            ["15 March: the year’s advance tax in one go on 44ADA. See "
             "[[one-advance-tax-payment-for-presumptive-tax]].",
             "Before 1 April: file next year’s LUT if you export. 31 March: old-regime NPS and 80C."],
            after=["Download AIS and Form 26AS and match every client’s TDS."],
            file=("July and August 2027", "2027-07 2027-08",
                  ["File by 31 August 2027 if you need no audit. On last year’s forms, 44ADA income went in "
                   "ITR-4 when total income was up to ₹50 lakh; books need ITR-3."]),
        ),
        calcs=[
            ("freelancer-tax-calculator", "Freelancer tax calculator", "Tax on your receipts, 44ADA or books."),
            ("presumptive-tax-calculator", "Presumptive tax calculator", "44ADA and 44AD, worked out."),
            ("advance-tax-calculator", "Advance tax calculator", "What to pay and by when."),
            ("interest-234-calculator", "Interest calculator (234A, B and C)", "The cost of paying late."),
            ("gst-registration-checker", "GST registration checker", "Whether you need to register."),
            ("gst-export-checker", "GST export checker", "Whether a foreign client’s invoice is an export."),
            ("which-itr-form", "Which ITR form", "The return form for your income."),
            ("nps-calculator", "NPS calculator", "Your own pension savings."),
        ],
        mistakes=[
            "Declaring under 50% of receipts on 44ADA without keeping books.",
            "Skipping advance tax and paying 1% a month in interest.",
            "Crossing ₹20 lakh, exports included, and not registering for GST.",
            "Invoicing foreign clients without a LUT on file once registered.",
            "Not checking Form 26AS: a client who didn’t deposit the TDS means no credit.",
            "Leaving the new regime for a year without knowing the way back is once in a lifetime.",
        ],
        ca=[
            "Your work isn’t on the 44ADA list, or receipts are near ₹75 lakh.",
            "You keep books and receipts pass ₹50 lakh: a tax audit is needed.",
            "You need GST registration, a LUT and refunds sorted out.",
            "You are applying for a lower TDS certificate.",
        ],
        sources=["itr4", "itr-faq"],
        related=["side-income", "small-business", "multiple-incomes"],
    ),

    # ------------------------------------------------------------------ Side income
    dict(
        slug="side-income",
        name="Side income",
        line="Freelance or side income on top of a salary: which return, 44ADA, advance tax and GST for foreign "
             "clients.",
        title="Tax guide for side income with a salary, 2026-27",
        desc="Freelance or side income on top of a salary in 2026-27: how it is taxed, 44ADA, advance tax, the "
             "right return form and GST for foreign clients.",
        h1="A salary and side income: how it’s taxed",
        lede="Freelance work, consulting or a small business on the side is added to your salary and taxed at your "
             "top slab rate. Your employer’s TDS doesn’t cover it, so the planning is yours.",
        short="Side income adds to your salary, and the tax on it is yours to pay as advance tax. 44ADA (now section 58) can tax half "
              "of professional receipts. A return with business income is due by 31 August 2027, and the regime "
              "choice becomes harder to undo.",
        who=[
            "You have a salary and earn on the side: freelancing, consulting, tutoring, content, a small online shop.",
            "Clients pay you in India or from abroad.",
        ],
        notyou="Freelancing full time? See ((freelancers|freelancers)). Rent, interest and gains too? See "
               "((multiple-incomes|several kinds of income)).",
        keys=[
            ("It is taxed at your top rate", "Up to 31.2%",
             "Side income is added to your salary, so it is taxed at your highest slab, up to 30% plus 4% cess. "
             "The new regime’s no-tax line of ₹12 lakh counts your side income too. See "
             "[[rebate-87a-new-regime]]."),
            ("44ADA can halve professional receipts", "50% of receipts",
             "If the side work is a listed profession, such as information technology, engineering or technical "
             "consultancy, 44ADA lets you declare half the receipts as profit with no books, next to your salary. "
             "See [[presumptive-tax-for-professionals]]."),
            ("Pay advance tax on it", "Over ₹10,000 a year",
             "If the tax on side income, after any TDS by clients, is ₹10,000 or more for the year, pay advance "
             "tax: in one go by 15 March on 44ADA, or in four instalments otherwise. See "
             "[[one-advance-tax-payment-for-presumptive-tax]] and [[advance-tax]]."),
            ("The regime choice gets stickier", "Once in a lifetime",
             "With business or professional income, you can leave the new regime and come back to it only once in "
             "your life. With salary alone you can switch every year. See [[choose-the-cheaper-regime]]."),
            ("The right return, and a later date", "31 August 2027",
             "A return with business income and no audit is due by 31 August 2027. On last year’s forms, salary plus "
             "44ADA income went in ITR-4 if total income was up to ₹50 lakh and there were no short-term gains or "
             "foreign assets; with books, ITR-3. See [[presumptive-tax-for-professionals]] and "
             "[[home-office-costs-for-freelancers]]."),
            ("GST if the side business grows", "₹20 lakh threshold",
             "Services need GST registration once turnover crosses ₹20 lakh (lower in some states), exports "
             "included. Once registered, foreign clients can be billed without IGST under a Letter of Undertaking. "
             "See [[gst-registration-threshold]] and [[export-services-under-lut]]."),
            ("Expenses, without claiming twice", "The work share only",
             "With books instead of 44ADA, the work share of internet, phone and a laptop comes off side income. If "
             "your employer already pays your phone bill, or you get HRA for the rent, don’t claim it again. See "
             "[[home-office-costs-for-freelancers]] and [[phone-and-internet-bills]]."),
        ],
        plan=year(
            ["Tell HR your regime, knowing that business income makes switching back harder.",
             "Use a separate bank account for side income."],
            ["Decide between 44ADA and keeping books for the side work."],
            ["15 June: 15% of the year’s advance tax, unless you are on 44ADA."],
            ["Last year’s return: 31 July with salary alone, 31 August with business income."],
            ["Check AIS for TDS from clients. See [[check-ais-and-form-26as]]."],
            ["15 September: 45%, unless on 44ADA."],
            ["Is side turnover heading towards ₹20 lakh? Plan for GST."],
            ["Nothing due. Keep the invoice register up to date."],
            ["15 December: 75%, unless on 44ADA. 31 December: last day for a late 2025-26 return."],
            ["Old regime: Form 124 proofs to your employer."],
            ["Estimate the year’s side profit and the tax on it."],
            ["15 March: all the year’s advance tax, in one go on 44ADA. See [[advance-tax-by-15-march]].",
             "Exporting and registered for GST? File next year’s LUT before 1 April."],
            after=["Form 130 from your employer, AIS and Form 26AS for clients’ TDS."],
            file=("July and August 2027", "2027-07 2027-08",
                  ["File by 31 August 2027: ITR-4 or ITR-3 on last year’s forms. Pay any balance first. See "
                   "[[pay-self-assessment-tax-before-filing]]."]),
        ),
        calcs=[
            ("freelancer-tax-calculator", "Freelancer tax calculator", "Tax on side receipts, 44ADA or books."),
            ("presumptive-tax-calculator", "Presumptive tax calculator", "How 44ADA works on your numbers."),
            ("advance-tax-calculator", "Advance tax calculator", "What to pay and by when."),
            ("income-tax-calculator", "Income tax calculator", "Salary and side income together."),
            ("old-vs-new", "Old vs new regime calculator", "Which regime costs less with both incomes."),
            ("which-itr-form", "Which ITR form", "ITR-4 or ITR-3."),
            ("gst-registration-checker", "GST registration checker", "Whether the side business needs GST."),
        ],
        mistakes=[
            "Assuming salary TDS covers everything and skipping advance tax.",
            "Filing a return without the side income that clients’ TDS already put in your AIS.",
            "Switching regimes every year once you have business income.",
            "Claiming expenses and using 44ADA in the same year.",
            "Expecting a loss in the side business to cut the tax on your salary: a business loss can’t be set off "
            "against salary. See [[carry-forward-losses]].",
        ],
        ca=[
            "The side business is near the GST threshold or the tax audit limits.",
            "Foreign clients, a LUT and foreign currency receipts.",
            "A loss in the side business to carry forward.",
        ],
        sources=["itr4", "itr-faq"],
        related=["freelancers", "multiple-incomes", "it-employees"],
    ),

    # ------------------------------------------------------------------ Multiple incomes
    dict(
        slug="multiple-incomes",
        name="Several kinds of income",
        line="Salary plus rent, interest, capital gains and side income: what goes where and the order to work it "
             "out.",
        title="Tax guide for salary plus rent, interest and gains, 2026-27",
        desc="Salary plus rent, interest, capital gains and side income in 2026-27: the five heads of income, which "
             "losses offset what, and the order to work out your tax.",
        h1="Salary, rent, interest and gains: putting it together",
        lede="Indian tax sorts income into five heads, works each out on its own, then adds them up. Doing it in that "
             "order tells you which losses can offset what, which income the ₹12 lakh rebate covers, and which pays "
             "its own rate.",
        short="Work out each head on its own, set off losses within the rules, add them up, take the deductions, "
              "then tax slab income and special-rate gains separately. The ₹12 lakh rebate doesn’t cover gains taxed "
              "at special rates.",
        who=[
            "You have a salary and at least one of: a rented flat, interest from deposits, dividends, shares or "
            "funds you sell, or freelance income.",
            "You want to know which part of the return each income goes in, and how they add up.",
        ],
        notyou="Mostly investing or trading? See ((investors-and-traders|investors and traders)). Several properties? "
               "See ((landlords|landlords)).",
        keys=[
            ("Five heads, each worked out on its own", "5 heads",
             "Salary, after the [[standard-deduction]]; house property, rent after [[30-percent-deduction-on-rent|the "
             "30% deduction]] and interest; business or profession, such as freelance income or F&O; capital gains "
             "on shares, funds and property; and other sources, such as interest and dividends."),
            ("Losses: what can offset what", "₹2 lakh house property loss, old regime",
             "A house property loss offsets other income up to ₹2 lakh in the old regime, not at all in the new. A "
             "business loss, F&O included, can’t offset salary. A short-term capital loss offsets any capital gain; "
             "a long-term one only long-term gains. File on time to carry the rest forward for 8 years. See "
             "[[house-property-loss-against-salary]] and [[carry-forward-losses]]."),
            ("Interest and dividends at your slab rate", "₹10,000 off savings interest, old regime",
             "Savings, deposit and bond interest and dividends are taxed at your slab rate. The old regime takes up "
             "to ₹10,000 of savings interest off, or ₹50,000 of deposit interest at 60 or over. See "
             "[[savings-interest-80tta]] and [[deposit-interest-for-seniors-80ttb]]."),
            ("Gains pay their own rates", "12.5% and 20%",
             "Long-term gains on listed shares and equity funds pay 12.5% above ₹1.25 lakh a year; short-term ones "
             "20%. Other long-term gains pay 12.5%; most other short-term gains are taxed at your slab rate. See "
             "[[ltcg-exemption-on-shares]] and [[long-term-holding-periods]]."),
            ("The rebate covers slab income only", "₹12 lakh line",
             "In the new regime the rebate wipes out tax on taxable income up to ₹12 lakh, but it doesn’t cover tax "
             "on gains at special rates, so those can be taxed even when your other income is under ₹12 lakh. See "
             "[[rebate-87a-new-regime]]."),
            ("TDS covers part; advance tax covers the rest", "Over ₹10,000",
             "Your employer deducts tax on salary only. Banks deduct some on interest; gains and rent are usually "
             "untaxed until you pay. If the year’s balance after TDS tops ₹10,000, pay advance tax; residents of 60 "
             "or over with no business income are exempt. See [[advance-tax]] and [[no-advance-tax-for-seniors]]."),
            ("Check AIS: it already knows", "Salary, interest, dividends, sales",
             "Your Annual Information Statement lists salary, interest, dividends, share sales and TDS. Match your "
             "return to it, or be ready to explain the difference. See [[check-ais-and-form-26as]]."),
        ],
        extra=[("order", "The order to work it out", "steps", [
            ("Salary", "Gross pay, less old-regime exemptions such as HRA, less the standard deduction."),
            ("House property", "For each property: rent less municipal tax, then 30%, then loan interest. A home you "
             "live in is nil, less interest in the old regime."),
            ("Business or profession", "Profit from freelance work or F&O trading, or 50% of receipts under 44ADA (now section 58)."),
            ("Capital gains", "Each sale, short-term or long-term; set capital losses off within the rules."),
            ("Other sources", "Interest, dividends, a family pension, gifts above ₹50,000 from people who aren’t "
             "relatives."),
            ("Set off and carry forward", "Use the losses each head allows; carry the rest forward by filing on "
             "time."),
            ("Deductions", "Old regime: 80C, 80D and the rest (now sections 123 to 154). New regime: few, such as your employer’s NPS."),
            ("Tax", "Slab rates on ordinary income and special rates on gains, then the rebate, surcharge and 4% "
             "cess, less TDS, TCS and advance tax."),
        ]), ("where", "What goes where", "table", [
            ["Salary, bonus, perks", "Salaries", "Slab rates, after the standard deduction"],
            ["Rent from a flat, shop or office", "House property", "Slab rates, after 30% and interest"],
            ["Freelance fees, F&amp;O trading", "Business or profession", "Slab rates; 44ADA can tax half"],
            ["Shares, funds, gold, property sold", "Capital gains", "12.5% or 20%, or slab rates"],
            ["Interest, dividends, family pension", "Other sources", "Slab rates"],
        ])],
        plan=year(
            ["List each income for the year and who deducts TDS on it.",
             "Tax will be nil? Give the bank Form 121, which replaced 15G and 15H. See [[form-15g-15h]]."],
            ["Collect last year’s broker statements and interest certificates for last year’s return."],
            ["15 June: 15% of the tax not covered by TDS, on rent, gains, interest or side income. See "
             "[[advance-tax]]."],
            ["Last year’s return: 31 July, or 31 August with business income and no audit."],
            ["Look at gains booked so far and when each holding turns long-term."],
            ["15 September: 45% of the year’s tax by now."],
            ["Plan sales: a short-term loss can offset any gain, a long-term loss only long-term gains."],
            ["Check AIS for the year so far."],
            ["15 December: 75%. 31 December: last day for a late 2025-26 return."],
            ["Old regime: home loan, 80C and 80D proofs to your employer on Form 124."],
            ["Estimate the year under every head."],
            ["15 March: all of it. Before 31 March: book up to ₹1.25 lakh of long-term gains and any losses you "
             "want. See [[harvest-long-term-gains]] and [[tax-loss-harvesting]]."],
            after=["Form 130, AIS, Form 26AS, broker statements, interest certificates and rent records."],
            file=("July and August 2027", "2027-07 2027-08",
                  ["File by 31 July 2027, or 31 August with business income and no audit, after paying the balance. "
                   "See [[pay-self-assessment-tax-before-filing]]."]),
        ),
        calcs=[
            ("income-tax-calculator", "Income tax calculator", "All your income in one place."),
            ("income-heads-finder", "Income heads finder", "Which head each income goes under."),
            ("advance-tax-calculator", "Advance tax calculator", "Instalments on income TDS doesn’t cover."),
            ("capital-gains-statement-analyser", "Capital gains statement analyser", "Your broker’s statement, "
             "sorted."),
            ("rental-income-tax-calculator", "Rental income tax calculator", "Tax on rent after 30% and interest."),
            ("dividend-tax-calculator", "Dividend tax calculator", "Tax on dividends at your slab."),
            ("tds-reconciliation", "TDS reconciliation", "Your TDS against Form 26AS."),
            ("which-itr-form", "Which ITR form", "The return that fits all of it."),
        ],
        mistakes=[
            "Leaving out savings or deposit interest because the bank cut no TDS.",
            "Netting a long-term loss against short-term gains.",
            "Expecting a rental loss to cut tax on salary in the new regime.",
            "Assuming the ₹12 lakh rebate covers tax on capital gains.",
            "Missing advance tax on large gains or rent.",
            "Filing ITR-1 with short-term gains or foreign assets: it can’t take them.",
        ],
        ca=[
            "Losses to carry forward across years, or set off across heads.",
            "Several properties, F&O trading, or income from abroad.",
            "A large property sale and an exemption to claim.",
        ],
        sources=["salaried", "itr4", "itr1", "itr-faq"],
        related=["investors-and-traders", "landlords", "side-income"],
    ),

    # ------------------------------------------------------------------ NRIs coming home
    dict(
        slug="nris-coming-home",
        name="NRIs coming home",
        line="Your residence after the move, RNOR years, NRE and FCNR accounts, foreign retirement accounts and "
             "foreign tax credit.",
        title="Tax guide for NRIs moving back to India, 2026-27",
        desc="Moving back to India: residence, RNOR years, NRE and FCNR accounts, foreign retirement accounts, "
             "foreign tax credit and Schedule FA.",
        h1="Moving back to India: the tax plan for your first years",
        lede="The year you move back, your residence for tax decides what India can tax. For most returning NRIs "
             "the first years are RNOR years, when foreign income stays outside Indian tax: a window worth "
             "planning.",
        short="Count your days, work out whether you are RNOR, use the RNOR years to sell foreign assets you mean to "
              "sell, tell your bank to convert NRE accounts, and once you are ordinarily resident report every "
              "foreign asset in Schedule FA.",
        who=[
            "You lived and worked abroad as an NRI and are moving back, or moved back in 2026-27.",
            "You have foreign bank accounts, shares, a retirement account or property abroad.",
        ],
        notyou="Still abroad? See ((working-abroad|working abroad)).",
        keys=[
            ("Count your days in India", "182 days",
             "You are resident for a tax year if you are in India for 182 days or more, or 60 days or more with 365 "
             "days over the four years before (with exceptions for Indian citizens visiting India). Otherwise you "
             "are non-resident for it. See [[nre-and-fcnr-interest]] for the day tests."),
            ("RNOR: a shelter for foreign income", "Usually 2 years",
             "You are resident but not ordinarily resident if you were non-resident in 9 of the 10 previous years, or "
             "spent 729 days or less in India in the 7 previous years. While you are RNOR, foreign interest, "
             "dividends, rent and gains aren’t taxed in India. See [[rnor-status-on-return]]."),
            ("NRE accounts convert; FCNR can run on", "Tax-free to maturity while RNOR",
             "Tell your bank when you move back: NRE accounts must become resident accounts, and their interest is "
             "taxable from then. FCNR deposits can run to maturity, with interest tax-free while you are RNOR. See "
             "[[nre-and-fcnr-interest]]."),
            ("Foreign retirement accounts: tax on withdrawal", "US, UK and Canada",
             "A retirement account from the US, UK or Canada, such as a 401(k) or IRA, can be taxed in India only "
             "when you withdraw, if you file the election (the old Form 10-EE) by the due date for the first year "
             "you need it. Once chosen it can’t be undone. See [[foreign-retirement-accounts-89a]]."),
            ("Credit for tax paid abroad", "File the credit form with your return",
             "Tax paid abroad on income India also taxes is credited if you file the foreign tax credit form (Form "
             "67 under the old rules) before or with your return, with proof of the foreign tax. See "
             "[[dtaa-relief-and-foreign-tax-credit]]."),
            ("Schedule FA once you are ordinarily resident", "Every foreign asset",
             "RNOR years don’t need Schedule FA. From the first year you are resident and ordinarily resident, "
             "every foreign account, share, retirement account and property goes in it, even if it earned nothing, "
             "and ITR-1 and ITR-4 can’t be used. See [[dtaa-relief-and-foreign-tax-credit]]."),
            ("Indian property: sell as a resident or an NRI?", "Indexation choice for residents",
             "Residents selling land or a building bought before 23 July 2024 pay the lower of 12.5% without "
             "indexation and 20% with it; NRIs pay 12.5% without. If you sell while still an NRI, the buyer deducts "
             "TDS on the whole price unless you get a lower deduction certificate. See "
             "[[indexation-choice-on-property]] and [[lower-tds-when-an-nri-sells-property]]."),
        ],
        plan_note="Your move can fall in any month, so this plan runs from the move rather than the calendar.",
        plan=[
            ("A year before you move", "", [
                "Count your days in India for each of the last ten years. See [[rnor-status-on-return]].",
                "List foreign assets with their cost, and decide which to sell during your RNOR years."]),
            ("Before you leave the country you live in", "", [
                "Get statements for retirement accounts and decide on the election. See "
                "[[foreign-retirement-accounts-89a]]."]),
            ("The month you land", "", [
                "Tell your Indian banks: NRE accounts become resident accounts. Leave FCNR deposits to mature. "
                "See [[nre-and-fcnr-interest]]."]),
            ("First three months", "", [
                "Pre-validate an Indian bank account on the e-filing portal for refunds. See "
                "[[claim-a-tds-refund]]."]),
            ("15 June, 15 September, 15 December, 15 March", "2026-06 2026-09 2026-12 2027-03", [
                "Advance tax on Indian income if the tax after TDS tops ₹10,000. See [[advance-tax]]."]),
            ("During your RNOR years", "", [
                "Sell the foreign assets you planned to sell, while the gains stay outside Indian tax.",
                "Recheck your status each year: it is worked out afresh."]),
            ("By the due date each year", "2027-07", [
                "File as RNOR (ITR-2 or ITR-3), with the 89A (now section 158) election and the foreign tax credit form if you need "
                "them. See [[dtaa-relief-and-foreign-tax-credit]]."]),
            ("Your first year as ordinarily resident", "", [
                "Foreign income is taxed in India, with credit for foreign tax, and every foreign asset goes in "
                "Schedule FA."]),
        ],
        calcs=[
            ("residential-status-calculator", "Residential status calculator", "Resident, RNOR or non-resident."),
            ("rnor-calculator", "RNOR calculator", "How many RNOR years you get."),
            ("india-days-tracker", "India days tracker", "Your days in India, year by year."),
            ("nre-nro-calculator", "NRE and NRO calculator", "Tax on interest in each account."),
            ("foreign-tax-credit-calculator", "Foreign tax credit calculator", "Credit for tax paid abroad."),
            ("schedule-fa-helper", "Schedule FA helper", "What to report, and how."),
            ("foreign-shares-tax-calculator", "Foreign shares tax calculator", "Gains on foreign shares in rupees."),
        ],
        mistakes=[
            "Keeping NRE accounts after becoming resident.",
            "Assuming you are RNOR without counting ten years of days.",
            "Selling foreign assets after the RNOR years end, when the gain is taxed in India.",
            "Missing the due date for the foreign retirement account election.",
            "Leaving foreign assets out of Schedule FA once ordinarily resident.",
        ],
        ca=[
            "Almost always, in the year you return: residence, RNOR, foreign assets and treaty relief interact.",
            "You hold a foreign retirement account, foreign property or shares with large gains.",
        ],
        sources=["nri", "itr-faq"],
        related=["working-abroad", "investors-and-traders", "senior-citizens"],
    ),

    # ------------------------------------------------------------------ Working abroad
    dict(
        slug="working-abroad",
        name="Working abroad",
        line="A job or assignment outside India: your residence, foreign salary, foreign tax credit, NRE and NRO "
             "accounts.",
        title="Tax guide for working abroad, 2026-27",
        desc="Working abroad in 2026-27: when you become non-resident, foreign salary, NRE and NRO "
             "accounts, treaty rates, foreign tax credit and Indian property.",
        h1="Working abroad: what India taxes and what it doesn’t",
        lede="Leave India for a job abroad and you can become non-resident for tax in the same year. India then "
             "taxes your Indian income, such as rent and NRO interest, and the rest is for the country you work in.",
        short="As an Indian citizen leaving for a job abroad, you are non-resident for a year in which you spend "
              "under 182 days in India. Keep foreign earnings in NRE or FCNR accounts and Indian income in NRO, and "
              "use treaty rates or foreign tax credit so nothing is taxed twice.",
        who=[
            "You are leaving India for a job abroad, or a long foreign assignment.",
            "You already work abroad and keep income or property in India.",
        ],
        notyou="Coming back? See ((nris-coming-home|NRIs coming home)). On a short trip for an Indian employer? "
               "See ((it-employees|IT employees)).",
        keys=[
            ("Residence decides almost everything", "182 days",
             "An Indian citizen who leaves India for a job abroad is non-resident for a year in which they spend "
             "fewer than 182 days in India; the usual 60-day test doesn’t apply that year. On visits home, Indian "
             "citizens also get 182 days, cut to 120 when Indian income is over ₹15 lakh. See "
             "[[nre-and-fcnr-interest]]."),
            ("Pay no tax anywhere? You may count as resident", "₹15 lakh of Indian income",
             "An Indian citizen whose Indian income is over ₹15 lakh and who isn’t liable to tax in any other "
             "country, say in a country with no income tax, is treated as resident in India. See "
             "[[rnor-status-on-return]] for what resident but not ordinarily resident means."),
            ("Foreign salary and Indian income", "Indian income only, while non-resident",
             "While you are non-resident, India taxes your Indian income: rent from your flat, NRO interest, Indian "
             "capital gains. Salary for work done abroad and paid abroad is generally outside Indian tax; how and "
             "where it is paid matters, so check yours with a CA. Non-residents get no ₹12 lakh rebate. See "
             "[[rebate-87a-new-regime]]."),
            ("NRE and FCNR: tax-free interest", "Tax-free while you are an NRI",
             "Keep foreign earnings in NRE deposits in rupees or FCNR deposits in foreign currency: the interest is "
             "tax-free and no TDS is cut while you are an NRI. NRO interest is taxed, with TDS of 30% plus cess. "
             "See [[nre-and-fcnr-interest]]."),
            ("Treaty rates and foreign tax credit", "Often 10% to 15%",
             "With a tax residency certificate from your new country and the declaration long known as Form 10F, "
             "now Form 41, Indian payers can deduct TDS at the treaty rate, often 10% to 15% on interest and "
             "dividends. If you stay resident in India, claim credit for foreign tax with the foreign tax credit form. "
             "See [[dtaa-relief-and-foreign-tax-credit]]."),
            ("Short assignment? You may stay resident", "Out for under about six months",
             "If you spend 182 days or more of the tax year in India, you stay resident, and your whole salary, "
             "wherever it is paid, is taxed here, with credit for tax the other country takes. See "
             "[[foreign-tax-credit-on-rsus]] for how the credit form works."),
            ("Selling Indian property from abroad", "TDS on the whole price",
             "The buyer deducts TDS, usually on the whole price, unless you get a lower deduction certificate first. "
             "NRIs pay 12.5% on long-term gains without indexation. Sending the money abroad needs a CA’s "
             "certificate. See [[lower-tds-when-an-nri-sells-property]] and [[indexation-choice-on-property]]."),
        ],
        plan_note="A move abroad can fall in any month, so this plan runs from the move rather than the calendar.",
        plan=[
            ("Before you go", "", [
                "Count the days you will spend in India this tax year: under 182 and you are non-resident.",
                "Tell your bank you are becoming an NRI, and keep foreign earnings in NRE or FCNR accounts. See "
                "[[nre-and-fcnr-interest]]."]),
            ("First months abroad", "", [
                "Get a tax residency certificate from your new country, and give Indian payers Form 41 (the old "
                "10F) for treaty rates. See [[dtaa-relief-and-foreign-tax-credit]]."]),
            ("Each visit home", "", [
                "Track your days: visits add up towards 182, or 120 with over ₹15 lakh of Indian income."]),
            ("15 June, 15 September, 15 December, 15 March", "2026-06 2026-09 2026-12 2027-03", [
                "Advance tax on Indian income if the tax after TDS tops ₹10,000. See [[advance-tax]]."]),
            ("Before you sell Indian property", "", [
                "Apply for a lower TDS certificate as soon as the sale is agreed. See "
                "[[lower-tds-when-an-nri-sells-property]]."]),
            ("31 March 2027", "2027-03", [
                "The year’s days are final: work out your status for 2026-27."]),
            ("By 31 July 2027", "2027-07", [
                "File in India if your Indian income is taxable or to get back extra TDS. See "
                "[[claim-a-tds-refund]]."]),
        ],
        calcs=[
            ("residential-status-calculator", "Residential status calculator", "Resident or non-resident this year."),
            ("india-days-tracker", "India days tracker", "Your days in India as you travel."),
            ("nre-nro-calculator", "NRE and NRO calculator", "Tax on interest in each account."),
            ("foreign-tax-credit-calculator", "Foreign tax credit calculator", "Credit for tax paid abroad."),
            ("nri-property-tds-calculator", "NRI property TDS calculator", "TDS when you sell property in India."),
            ("repatriation-calculator", "Repatriation calculator", "Moving money out of India."),
            ("tds-rate-finder", "TDS rate finder", "The TDS rate on each Indian income."),
        ],
        mistakes=[
            "Counting days loosely: visits home add up.",
            "Keeping resident accounts after becoming an NRI.",
            "Assuming non-residents get the ₹12 lakh rebate.",
            "Paying full TDS on NRO interest when a treaty rate was open to you.",
            "Leaving late in the tax year and staying resident without realising it.",
        ],
        ca=[
            "You may be resident in two countries, or your salary is paid in India.",
            "You are selling Indian property, or have shares vesting across countries.",
        ],
        sources=["nri", "forms"],
        related=["nris-coming-home", "it-employees", "landlords"],
    ),

    # ------------------------------------------------------------------ Senior citizens
    dict(
        slug="senior-citizens",
        name="Senior citizens",
        line="Pension and interest, the higher old-regime limits, 80TTB, 80D, TDS and Form 121, and when you can "
             "skip the return.",
        title="Tax guide for senior citizens, 2026-27",
        desc="Tax at 60 and over in 2026-27: pension, interest, the higher old-regime limits, 80TTB and 80D, TDS "
             "and Form 121, no advance tax, and no return at 75.",
        h1="Tax at 60 and over: your 2026-27 plan",
        lede="From 60 the old regime gives you more: a higher tax-free limit, ₹50,000 of deposit interest off and "
             "₹50,000 for health insurance. The new regime’s ₹12 lakh line still wins for many, so check both.",
        short="Compare both regimes, give Form 121 to each bank if your tax is nil, skip advance tax if you have no "
              "business income, and at 75 with only pension and interest from the same bank you may not need to "
              "file at all.",
        who=[
            "You are a resident aged 60 or over in 2026-27, or will turn 60 during it.",
            "You live on a pension, interest, rent or a mix.",
        ],
        notyou="Planning for your parents? See ((parents-retirement|your parents’ retirement)).",
        keys=[
            ("Higher limits in the old regime", "₹3 lakh at 60, ₹5 lakh at 80",
             "In the old regime a resident’s first ₹3 lakh is tax-free from 60 and the first ₹5 lakh from 80. The "
             "new regime’s nil band is ₹4 lakh at any age, and with its rebate income up to ₹12 lakh pays nothing. "
             "See [[higher-basic-exemption-for-seniors]] and [[choose-the-cheaper-regime]]."),
            ("₹50,000 of deposit interest off", "₹50,000",
             "In the old regime, up to ₹50,000 a year of interest from bank, co-operative bank and post office "
             "deposits comes off your income. See [[deposit-interest-for-seniors-80ttb]]."),
            ("Health insurance, or bills if uninsured", "₹50,000",
             "From 60, health insurance premiums count up to ₹50,000 under 80D (now section 126) in the old regime; with no policy, "
             "medical bills up to ₹50,000 count instead. Treatment of listed serious diseases counts up to ₹1 lakh. "
             "See [[health-insurance-80d]], [[medical-bills-of-an-uninsured-senior]] and "
             "[[specified-diseases-80ddb]]."),
            ("TDS on interest, and Form 121", "No TDS up to ₹1 lakh a bank",
             "Banks and post offices cut no TDS on a senior’s interest until it passes ₹1 lakh a year with that "
             "bank. If your tax for the year will be nil, Form 121 (which replaced 15H) stops it altogether. See "
             "[[tds-on-interest-for-seniors-above-1-lakh]] and [[form-15g-15h]]."),
            ("No advance tax without business income", "No instalments",
             "A resident of 60 or over with no business or professional income pays no advance tax: pay any balance "
             "before you file, with no interest for the missed instalments. See [[no-advance-tax-for-seniors]]."),
            ("At 75, maybe no return", "75 and over",
             "If you are 75 or older and your only income is pension and interest from the bank that pays your "
             "pension, give the bank a declaration and it works out and deducts your tax; you then needn’t file. "
             "See [[no-return-at-75-with-pension-and-interest]]."),
            ("Pension and the standard deduction", "₹75,000",
             "Your own pension is salary and gets the [[standard-deduction]]. A family pension gets a third off, up "
             "to ₹25,000 in the new regime. Commuted pension is fully tax-free for government staff and partly for "
             "others. See [[family-pension-deduction]] and [[commuted-pension]]."),
            ("Deposits for income: SCSS", "Up to ₹30 lakh",
             "The Senior Citizens’ Savings Scheme takes up to ₹30 lakh for five years and pays interest every "
             "quarter. Deposits count for 80C (now section 123) in the old regime; the interest is taxed. See "
             "[[senior-citizens-savings-scheme]]."),
        ],
        plan=year(
            ["Give each bank Form 121 before the first interest credit, if your tax will be nil. See "
             "[[form-15g-15h]].",
             "75 or over with only pension and interest? Give the pension bank its declaration."],
            ["Collect last year’s interest certificates and the pension’s TDS certificate."],
            ["Check AIS for last year. No advance tax for you if you have no business income."],
            ["File last year’s return by 31 July, unless the 75-plus rule covered you."],
            ["Health policy renewal: pay by bank, card or UPI, never cash. See [[health-insurance-80d]]."],
            ["Deposits maturing? Compare SCSS. See [[senior-citizens-savings-scheme]]."],
            ["Interest at one bank heading past ₹1 lakh? Check your Form 121 is still true."],
            ["Nothing due."],
            ["31 December: last day for a late 2025-26 return. See [[belated-return-2025-26]]."],
            ["If your pension payer deducts tax, give it your 80C and 80D details."],
            ["Add up interest from every bank for the year."],
            ["31 March: old-regime payments for 80C, 80D and SCSS."],
            after=["Interest certificates from each bank, the pension’s Form 130 and AIS."],
            file=("July 2027", "2027-07",
                  ["File by 31 July 2027, paying any balance first, unless the 75-plus rule covers you."]),
        ),
        calcs=[
            ("senior-citizen-tax-calculator", "Senior citizen tax calculator", "Your tax at 60 or 80, both regimes."),
            ("old-vs-new", "Old vs new regime calculator", "Which regime costs you less."),
            ("scss-calculator", "SCSS calculator", "Interest from the Senior Citizens’ Savings Scheme."),
            ("form-15g-15h-checker", "Form 121 (15G and 15H) checker", "Whether you can stop TDS on interest."),
            ("health-insurance-80d-calculator", "Health insurance 80D calculator", "What your premiums save."),
            ("family-pension-tax-calculator", "Family pension tax calculator", "Tax on a family pension."),
            ("fd-vs-debt-fund-calculator", "FD vs debt fund calculator", "Fixed deposits against debt funds."),
        ],
        mistakes=[
            "Giving Form 121 when your tax for the year isn’t nil.",
            "Leaving out interest because no TDS was cut.",
            "Paying health premiums in cash, which gets nothing under 80D.",
            "Relying on the 75-plus rule with rent or interest from another bank.",
            "Staying in the old regime by habit: the new one often costs less.",
        ],
        ca=[
            "You are selling property or have large capital gains.",
            "You have more than one pension, a pension from abroad, or a dispute with the department.",
        ],
        sources=["itr-faq"],
        related=["parents-retirement", "families", "multiple-incomes"],
    ),

    # ------------------------------------------------------------------ Parents' retirement
    dict(
        slug="parents-retirement",
        name="Your parents’ retirement",
        line="Planning your parents’ retirement and their taxes: gifts, deposits in their names, health cover, rent "
             "and Form 121.",
        title="Tax guide for your parents’ retirement, 2026-27",
        desc="Your parents’ retirement and their taxes: gifting money, deposits in their names, 80D health "
             "insurance, paying them rent, Form 121 and their returns.",
        h1="Your parents’ retirement: income, savings and tax",
        lede="Money you give your parents becomes theirs, and so does the tax on what it earns, usually at a much "
             "lower rate than yours. With the old regime’s limits for seniors and health cover deductions, a little "
             "planning helps the whole family.",
        short="Gift money to your parents rather than investing it in your name for them, insure them and claim up "
              "to ₹50,000 under 80D (now section 126), pay them rent if you live in their home, and make sure they file their own "
              "returns.",
        who=[
            "You support your parents, or help plan their retirement income.",
            "Your parents are 60 or over, or close to it.",
        ],
        notyou="Looking at your own retirement years? See ((senior-citizens|senior citizens)).",
        keys=[
            ("Gift, and the income is theirs", "No clubbing",
             "Gifts to parents are tax-free and aren’t added back to your income. The interest is taxed in their "
             "hands: with ₹4 lakh untaxed and the rebate up to ₹12 lakh in the new regime, many owe nothing. See "
             "[[invest-in-your-parents-names]] and [[gifts-from-relatives]]."),
            ("Deposits made for seniors", "Up to ₹30 lakh in SCSS",
             "The Senior Citizens’ Savings Scheme takes up to ₹30 lakh, and in the old regime a parent of 60 or "
             "over can deduct up to ₹50,000 of deposit interest. See [[senior-citizens-savings-scheme]] and "
             "[[deposit-interest-for-seniors-80ttb]]."),
            ("Insure them; the deduction is yours", "₹50,000",
             "You get a second 80D limit for your parents’ health insurance: ₹25,000, or ₹50,000 if either is 60 or "
             "over, on top of your own, in the old regime. Pay from your own account. See "
             "[[parents-health-insurance-80d]]."),
            ("Uninsured? Their medical bills count", "₹50,000",
             "If your senior parents have no health insurance, what you pay for their treatment counts under 80D up "
             "to ₹50,000, and treatment of listed serious diseases up to ₹1 lakh. See "
             "[[medical-bills-of-an-uninsured-senior]] and [[specified-diseases-80ddb]]."),
            ("Rent to your parents", "HRA, old regime",
             "Living in a home your parent owns? Pay a fair rent by bank and claim HRA, as long as they report it as "
             "their income, after a 30% deduction. See [[pay-rent-to-your-parents]]."),
            ("Stop needless TDS", "Form 121",
             "If their tax for the year will be nil, Form 121 (which replaced 15G and 15H) stops TDS on interest. "
             "Banks cut none on a senior’s interest until it passes ₹1 lakh a year anyway. See [[form-15g-15h]] and "
             "[[tds-on-interest-for-seniors-above-1-lakh]]."),
            ("Their own return", "No advance tax, maybe no return at 75",
             "Parents with no business income pay no advance tax. At 75 or over with only pension and interest from "
             "the same bank, they can skip the return. See [[no-advance-tax-for-seniors]] and "
             "[[no-return-at-75-with-pension-and-interest]]."),
        ],
        plan=year(
            ["Parents give Form 121 to each bank if their tax will be nil.",
             "Decide what to gift this year, and transfer it by bank with a gift letter. See "
             "[[gifts-from-relatives]]."],
            ["Invest the gift in their names: SCSS or deposits."],
            ["Check their AIS for last year."],
            ["Help them file last year’s return by 31 July."],
            ["Renew their health policy, paid from your account. See [[parents-health-insurance-80d]]."],
            ["Health check-ups: up to ₹5,000 counts inside 80D, cash allowed. See [[preventive-health-check-up]]."],
            ["Review their deposits and when each matures."],
            ["Nothing due."],
            ["31 December: last day for a late 2025-26 return, if they missed one."],
            ["Your Form 124 to your employer: their premium and the rent receipts, old regime."],
            ["Uninsured parents: keep the medical bills and bank records."],
            ["31 March: premiums and deposits for this year."],
            after=["Their interest certificates and AIS; your Form 130."],
            file=("July 2027", "2027-07", ["File their returns and yours by 31 July 2027."]),
        ),
        calcs=[
            ("parents-tax-planner", "Parents tax planner", "How much tax your parents’ income pays."),
            ("retirement-corpus-calculator", "Retirement corpus calculator", "How much their retirement needs."),
            ("scss-calculator", "SCSS calculator", "Interest from the Senior Citizens’ Savings Scheme."),
            ("senior-citizen-tax-calculator", "Senior citizen tax calculator", "Their tax, both regimes."),
            ("health-insurance-80d-calculator", "Health insurance 80D calculator", "Your deduction for their "
             "premium."),
            ("rent-to-parents-calculator", "Rent to parents calculator", "HRA for rent paid to a parent."),
            ("gift-tax-calculator", "Gift tax calculator", "Which gifts are taxed."),
        ],
        mistakes=[
            "Investing in your own name for your parents: the income stays yours.",
            "Paying their premium from their account, then claiming it yourself.",
            "Claiming parents-in-law under your 80D: your spouse can claim them instead.",
            "Rent on paper with no money moving, or a parent who doesn’t report it.",
            "Giving Form 121 when their tax isn’t nil.",
        ],
        ca=[
            "Selling your parents’ property, or an inheritance.",
            "Setting up an HUF or a trust for a dependant with a disability. See [[disabled-dependant-80dd]].",
        ],
        sources=["itr-faq"],
        related=["senior-citizens", "families"],
    ),

    # ------------------------------------------------------------------ Families
    dict(
        slug="families",
        name="Families",
        line="Couples and children: two incomes, joint home loans, children’s fees and allowances, savings in a "
             "child’s name and gifts.",
        title="Tax guide for families, 2026-27",
        desc="Tax for couples and parents in 2026-27: two sets of limits, joint home loans, tuition fees, children’s "
             "allowances, Sukanya Samriddhi and gifts.",
        h1="Tax for families: couples, children and the household",
        lede="Each adult in a family is taxed separately, with their own ₹12 lakh line, their own 80C (now section 123) limit and "
             "their own exemptions. Most family tax planning is about using both sets well, within the clubbing "
             "rules.",
        short="Each spouse gets their own limits, so split claims by who really pays. Tuition fees, Sukanya "
              "Samriddhi and children’s allowances help in the old regime, and a minor child’s income is added to a "
              "parent’s.",
        who=[
            "You are married, have children, or both.",
            "You and your spouse both earn, or one of you does.",
            "You are paying school fees, a home loan or saving for a child.",
        ],
        notyou="Supporting your parents? See ((parents-retirement|your parents’ retirement)).",
        keys=[
            ("Two incomes, two sets of limits", "₹12 lakh each",
             "Each spouse is taxed alone, with their own new-regime line of ₹12 lakh and, in the old regime, their "
             "own 80C and 80D (sections 123 and 126) limits. Money one spouse gifts the other to invest is clubbed back with the giver. See "
             "[[avoid-clubbing-with-your-spouse]] and [[section-80c]]."),
            ("A joint home loan doubles the claims", "₹2 lakh interest each",
             "When both co-owners are co-borrowers and pay the EMIs, each can claim up to ₹2 lakh of interest and "
             "₹1.5 lakh of principal in the old regime. See [[joint-home-loan]]."),
            ("Children’s fees and allowances", "Two children per parent",
             "Tuition fees count for 80C in the old regime, for two children per parent. A children’s education "
             "allowance of ₹3,000 a month a child and a hostel allowance of ₹9,000 are tax-free in the old regime. "
             "See [[childrens-tuition-fees]], [[childrens-education-allowance]] and [[hostel-allowance]]."),
            ("Saving for a child", "₹1.5 lakh a year in Sukanya Samriddhi",
             "Sukanya Samriddhi for a daughter under 10 takes up to ₹1.5 lakh a year; its interest and maturity are "
             "tax-free in both regimes. NPS Vatsalya for any child counts within the ₹50,000 NPS deduction in the "
             "old regime. See [[sukanya-samriddhi]] and [[nps-vatsalya]]."),
            ("A minor child’s income is a parent’s", "₹1,500 off per child",
             "Income from investments in a minor child’s name is added to the parent who earns more, with ₹1,500 a "
             "child exempt in the old regime. A child with a disability is the exception. See "
             "[[minor-child-income-1500]] and [[minor-child-with-disability]]."),
            ("Grown-up children: gifts move the income", "18 and over",
             "Money given to a son or daughter of 18 or more is theirs, and so is the tax on what it earns, usually "
             "little or nothing. See [[gifts-to-adult-children]]."),
            ("Education loans and health cover", "Interest for 8 years, no cap",
             "Interest on an education loan for you, your spouse or your children comes off for up to eight years in "
             "the old regime. Health insurance counts under 80D: ₹25,000 for the family, more for parents. See "
             "[[education-loan-interest-80e]] and [[health-insurance-80d]]."),
        ],
        plan=year(
            ["Each spouse tells HR their regime. Agree who claims the home loan, fees and premiums: whoever pays.",
             "LTA: the current block runs from 2026 to 2029. See [[leave-travel-allowance]]."],
            ["New school year: ask for receipts that show tuition separately. See [[childrens-tuition-fees]]."],
            ["Top up Sukanya Samriddhi or PPF. See [[sukanya-samriddhi]]."],
            ["Both spouses file last year’s returns by 31 July."],
            ["Health policies: pay from the account of the person who will claim."],
            ["Halfway check of 80C for each spouse, in the old regime."],
            ["Festival gifts from relatives are tax-free, whatever the amount. See [[gifts-from-relatives]]."],
            ["Nothing due."],
            ["31 December: last day for a late 2025-26 return."],
            ["Form 124 at both employers: fees, rent, 80C and 80D proofs."],
            ["Interest certificates for accounts in a minor child’s name."],
            ["31 March: 80C, Sukanya Samriddhi, NPS Vatsalya and 80D payments for this year, old regime. See "
             "[[nps-vatsalya]]."],
            after=["Form 130 and AIS for both spouses."],
            file=("July 2027", "2027-07",
                  ["Both file by 31 July 2027; a minor child’s income goes in the higher earner’s return."]),
        ),
        calcs=[
            ("couple-tax-planner", "Couple tax planner", "Who should claim what."),
            ("child-income-clubbing-calculator", "Child income clubbing calculator", "Tax on a child’s income."),
            ("sukanya-samriddhi-calculator", "Sukanya Samriddhi calculator", "What it grows to."),
            ("nps-vatsalya-calculator", "NPS Vatsalya calculator", "A child’s NPS account."),
            ("education-loan-80e-calculator", "Education loan 80E calculator", "Tax saved on loan interest."),
            ("home-loan-tax-calculator", "Home loan tax calculator", "Interest and principal, for one or two "
             "borrowers."),
            ("gift-tax-calculator", "Gift tax calculator", "Which gifts are taxed."),
            ("huf-tax-calculator", "HUF tax calculator", "A Hindu Undivided Family’s tax."),
        ],
        mistakes=[
            "Gifting a spouse money to invest, expecting the income to be theirs.",
            "Both spouses claiming the same fees or premium.",
            "A co-borrower who isn’t a co-owner claiming home-loan interest.",
            "Counting development fees, transport or hostel charges as tuition.",
            "Forgetting a minor child’s deposit interest.",
        ],
        ca=[
            "Forming an HUF, putting property in a child’s name, or a divorce settlement.",
            "Planning for a dependant with a disability. See [[disabled-dependant-80dd]].",
        ],
        sources=["itr-faq"],
        related=["parents-retirement", "first-job", "landlords"],
    ),

    # ------------------------------------------------------------------ Small business
    dict(
        slug="small-business",
        name="Small business owners",
        line="Presumptive tax under 44AD, books and expenses, depreciation, GST, paying MSME suppliers and advance "
             "tax.",
        title="Tax guide for small business owners, 2026-27",
        desc="Running a small business in 2026-27: presumptive tax under 44AD, books, depreciation, "
             "GST registration and composition, MSME payments and advance tax.",
        h1="Running a small business: your 2026-27 plan",
        lede="A shop, trading or manufacturing business can choose between presumptive tax, which taxes a fixed "
             "share of turnover, and keeping books, which taxes real profit. The choice drives the rest: your "
             "return, your advance tax and whether you need an audit.",
        short="With turnover up to ₹3 crore and little cash, 44AD (now section 58) taxes 6% of digital receipts with no books; with "
              "thin margins or more turnover, keep books. Register for GST at the threshold, pay MSME suppliers "
              "within 45 days and pay advance tax.",
        who=[
            "You own a small business as a proprietor or partner: a shop, trading, manufacturing or services.",
            "Your turnover is in lakhs or a few crores.",
        ],
        notyou="A doctor, lawyer, designer or other professional? See ((freelancers|freelancers)).",
        keys=[
            ("44AD: tax on 6% or 8% of turnover", "Up to ₹3 crore",
             "With turnover up to ₹3 crore (if cash is 5% or less of receipts; ₹2 crore otherwise), declare 6% of "
             "digital receipts and 8% of cash receipts as profit, with no books or audit. See "
             "[[presumptive-tax-for-small-business]]."),
            ("Leaving 44AD locks you out", "5 years",
             "Leave the scheme in a later year and you can’t use it again for the next five. Declaring less than 6% "
             "or 8% with income above the basic exemption needs books and a tax audit. See "
             "[[presumptive-tax-for-small-business]]."),
            ("Books: real expenses come off", "Cash over ₹10,000 disallowed",
             "With books, every expense laid out wholly for the business comes off. Cash paid to one person in a "
             "day over ₹10,000 isn’t deductible, and a payment where TDS should have been cut loses 30% until it "
             "is. See [[business-expenses]]."),
            ("Know your tax audit line", "₹1 crore, or ₹10 crore",
             "Business turnover above ₹1 crore needs a tax audit, or above ₹10 crore if cash receipts and payments "
             "are each 5% or less. See [[business-expenses]]."),
            ("Depreciation and the 180-day rule", "Half the rate under 180 days",
             "An asset in use for fewer than 180 days in the year gets half the rate, so one in use by early "
             "October gets a full year. See [[depreciation-and-the-180-day-rule]]."),
            ("GST: register, compose or claim credit", "₹40 lakh goods, ₹20 lakh services",
             "Registration is needed above ₹40 lakh of turnover for goods in most states and ₹20 lakh for services. "
             "The composition scheme lets small traders pay 1% of turnover; registered businesses claim back GST on "
             "purchases. See [[gst-registration-threshold]], [[gst-composition-scheme]] and "
             "[[gst-input-tax-credit]]."),
            ("Pay small suppliers within 45 days", "45 days",
             "A bill from a registered micro or small supplier left unpaid past the agreed time, at most 45 days, "
             "isn’t deductible until the year you pay it. See [[pay-msme-suppliers-within-45-days]]."),
            ("Advance tax: one instalment on 44AD", "15 March",
             "On 44AD the whole year’s advance tax can be paid by 15 March; with books, it is four instalments. See "
             "[[one-advance-tax-payment-for-presumptive-tax]] and [[advance-tax]]."),
        ],
        plan=year(
            ["Composition scheme starts now if you opted in by 31 March. Decide on 44AD or books for the year."],
            ["Ask suppliers for their Udyam registration, to know who is a micro or small enterprise."],
            ["15 June: 15% advance tax, if you keep books."],
            ["Pay MSME suppliers within the agreed time, at most 45 days."],
            ["31 August: last year’s return was due if you need no audit."],
            ["15 September: 45% advance tax, with books."],
            ["Assets put to use by early October get a full year’s depreciation. See "
             "[[depreciation-and-the-180-day-rule]]."],
            ["Last year’s missed GST input tax credit can be claimed until 30 November. See "
             "[[gst-input-tax-credit]]."],
            ["15 December: 75% advance tax, with books."],
            ["Review turnover: nearing ₹3 crore, or the audit line?"],
            ["Clear MSME bills that would be overdue at 31 March. See [[pay-msme-suppliers-within-45-days]]."],
            ["15 March: all advance tax; in one go on 44AD.",
             "31 March: pay MSME suppliers; opt into GST composition for next year. See "
             "[[gst-composition-scheme]]."],
            after=["Close the books; check AIS and Form 26AS."],
            file=("July and August 2027", "2027-07 2027-08",
                  ["File by 31 August 2027 if you need no audit; audited businesses have until 31 October."]),
        ),
        calcs=[
            ("presumptive-tax-calculator", "Presumptive tax calculator", "44AD on your turnover."),
            ("tax-audit-checker", "Tax audit checker", "Whether you need an audit."),
            ("gst-registration-checker", "GST registration checker", "Whether you must register."),
            ("gst-composition-calculator", "GST composition calculator", "Composition or regular GST."),
            ("gst-itc-calculator", "GST input tax credit calculator", "What you can claim back."),
            ("gst-due-dates", "GST due dates", "Your GST returns and payments."),
            ("msme-payment-tracker", "MSME payment tracker", "Bills to clear within 45 days."),
            ("advance-tax-calculator", "Advance tax calculator", "What to pay and by when."),
        ],
        mistakes=[
            "Paying suppliers or expenses over ₹10,000 in cash.",
            "Declaring under 6% or 8% on 44AD without books.",
            "Dropping out of 44AD for one year and losing it for five.",
            "Crossing the GST threshold and not registering within 30 days.",
            "Missing TDS on payments, and losing 30% of the expense.",
            "Mixing personal and business spending in one account.",
        ],
        ca=[
            "You need a tax audit, or are close to the line.",
            "GST returns, payroll and TDS, a partnership, or turning the business into a company.",
        ],
        sources=["itr4", "itr-faq"],
        related=["freelancers", "side-income", "multiple-incomes"],
    ),

    # ------------------------------------------------------------------ Investors and traders
    dict(
        slug="investors-and-traders",
        name="Investors and traders",
        line="Shares, mutual funds, gold and bonds, F&O and intraday: the rates, the ₹1.25 lakh exemption, losses "
             "and the return.",
        title="Tax guide for investors and traders, 2026-27",
        desc="Investing and trading in 2026-27: capital gains rates, the ₹1.25 lakh exemption, holding periods, "
             "harvesting, F&O and intraday, and carrying losses forward.",
        h1="Investing and trading: the tax rules for 2026-27",
        lede="How long you held something decides most of the tax: long-term gains on listed shares pay 12.5% above "
             "₹1.25 lakh a year, short-term ones 20%. Trading in F&O or intraday is a business, with its own "
             "return, expenses and loss rules.",
        short="Hold listed shares and equity funds over 12 months where you can, book ₹1.25 lakh of long-term "
              "gains each year, harvest losses before 31 March, and file on time so losses carry forward. F&O "
              "traders file ITR-3 by 31 August 2027.",
        who=[
            "You invest in shares, mutual funds, ETFs, gold or bonds.",
            "You trade futures and options, or intraday.",
        ],
        notyou="Salary, rent and gains together? See ((multiple-incomes|several kinds of income)).",
        keys=[
            ("₹1.25 lakh of long-term gains, tax-free", "₹1.25 lakh",
             "The first ₹1.25 lakh a year of long-term gains on listed shares and equity funds isn’t taxed; above it "
             "the rate is 12.5%, in both regimes. The limit doesn’t carry forward. See "
             "[[ltcg-exemption-on-shares]]."),
            ("Holding periods set the rate", "12 or 24 months",
             "Listed shares and equity funds are long-term after 12 months; land, buildings, physical gold and "
             "unlisted or foreign shares after 24. Short-term gains on listed shares pay 20%. See "
             "[[long-term-holding-periods]]."),
            ("Harvest gains and losses before 31 March", "31 March",
             "Sell and buy back to book up to ₹1.25 lakh of long-term gains each year, and sell losers to offset "
             "gains: short-term losses against any gain, long-term losses only against long-term gains. See "
             "[[harvest-long-term-gains]] and [[tax-loss-harvesting]]."),
            ("F&O and intraday are a business", "ITR-3",
             "F&O losses are business losses: they offset other income except salary, and carry forward 8 years. "
             "Intraday share trading is speculative, and its losses offset only speculative gains. Trading costs "
             "come off trading income. See [[set-off-fo-losses]] and [[traders-business-expenses]]."),
            ("File on time to keep your losses", "8 years",
             "Capital and business losses carry forward for eight years, but only if the return is filed by the due "
             "date. See [[carry-forward-losses]]."),
            ("Debt funds at slab rates; gold funds long-term again", "Slab rate",
             "Debt funds with more than 65% in debt bought from April 2023 are taxed at your slab rate however long "
             "you hold them. Gold ETFs are long-term after 12 months and gold funds after 24. See "
             "[[indexation-on-debt-funds]] and [[long-term-holding-periods]]."),
            ("New for 2026-27: gold bonds and buybacks", "Changed this year",
             "The tax-free gain on Sovereign Gold Bonds at maturity is now only for buyers at the original issue "
             "who held throughout, and money from a share buyback is a capital gain, not a dividend. See "
             "[[sovereign-gold-bonds-at-maturity]] and [[buyback-taxed-as-capital-gains]]."),
            ("Advance tax on gains", "Next instalment after the gain",
             "Tax on a capital gain can be paid in the next advance tax instalment after it arises, with no interest "
             "for the earlier dates. See [[advance-tax]]."),
        ],
        plan=year(
            ["Start a log of every sale: buy date, cost and sale price.",
             "Tax will be nil? Give Form 121 to each company or its registrar; from 1 April 2027 one to your depository can cover listed holdings. See "
             "[[form-15g-15h]]."],
            ["Download last year’s capital gains statements from every broker and fund house."],
            ["15 June: 15% of the year’s expected tax, or pay after a gain in the next instalment."],
            ["Last year’s return: 31 July for investors, 31 August for traders with no audit."],
            ["Check AIS for the sales it already shows. See [[check-ais-and-form-26as]]."],
            ["15 September: advance tax on gains booked so far."],
            ["Check when each lot you plan to sell turns long-term."],
            ["Nothing due. Review gains and losses so far."],
            ["15 December: advance tax. 31 December: last day for a late 2025-26 return, though a late return "
             "loses the carry-forward of losses."],
            ["Decide how much long-term gain to harvest this year."],
            ["Look for losses to book against gains."],
            ["15 March: last instalment. A few trading days before 31 March: harvest gains and book losses. See "
             "[[harvest-long-term-gains]]."],
            after=["Capital gains statements, the tax P&amp;L from your broker, and AIS."],
            file=("July and August 2027", "2027-07 2027-08",
                  ["Investors file by 31 July 2027. F&amp;O traders file ITR-3 by 31 August 2027, or 31 October "
                   "with an audit."]),
        ),
        calcs=[
            ("share-capital-gains-calculator", "Share capital gains calculator", "Tax on shares you sold."),
            ("mutual-fund-tax-calculator", "Mutual fund tax calculator", "Tax on fund redemptions."),
            ("tax-loss-harvesting-calculator", "Tax-loss harvesting calculator", "Losses that cut this year’s tax."),
            ("capital-gains-statement-analyser", "Capital gains statement analyser", "Your broker’s statement, "
             "sorted."),
            ("fo-tax-calculator", "F&amp;O tax calculator", "Tax on futures and options."),
            ("intraday-tax-calculator", "Intraday tax calculator", "Tax on intraday trading."),
            ("gold-tax-calculator", "Gold tax calculator", "Gold, gold funds and gold bonds."),
            ("crypto-tax-calculator", "Crypto tax calculator", "Crypto, at a flat 30%."),
        ],
        mistakes=[
            "Selling on the anniversary: you need more than 12 months, not exactly 12.",
            "Netting long-term losses against short-term gains.",
            "Setting F&O losses against salary.",
            "Filing late and losing the carry-forward of losses.",
            "Skipping the ₹1.25 lakh harvest: the unused part doesn’t carry forward.",
            "Assuming gold bonds bought on the exchange are tax-free at maturity.",
        ],
        ca=[
            "F&O or intraday with large turnover or a loss alongside other income: an audit may be needed.",
            "Foreign shares, unlisted shares or crypto.",
            "Large losses to carry forward and set off.",
        ],
        sources=["itr4", "itr-faq"],
        related=["multiple-incomes", "landlords", "it-employees"],
    ),

    # ------------------------------------------------------------------ Landlords
    dict(
        slug="landlords",
        name="Landlords",
        line="Rent from one or more properties: the 30% deduction, loan interest, losses, co-ownership, a third home "
             "and selling.",
        title="Tax guide for landlords, 2026-27",
        desc="Rental income in 2026-27: the 30% deduction, municipal tax, loan interest, house property losses, "
             "co-owning, a third home and selling property.",
        h1="Rental income: the landlord’s plan for 2026-27",
        lede="Rent is taxed under its own head, house property, with a flat 30% off for repairs and full loan "
             "interest on a let-out home. The regime you choose decides whether a rental loss can cut your other "
             "tax.",
        short="Take municipal tax and 30% off the rent, deduct the loan interest, and in the old regime set up to "
              "₹2 lakh of loss against other income. Own more than two homes and the third is taxed on what it "
              "could earn even if it stands empty.",
        who=[
            "You rent out a flat, house, shop or office.",
            "You own more than one property, or co-own one with family.",
        ],
        notyou="Rent is one of several incomes? See ((multiple-incomes|several kinds of income)).",
        keys=[
            ("30% off, whatever you spend", "30%",
             "From the rent, take off municipal tax you paid, then 30% for repairs and upkeep, with no bills "
             "needed, in both regimes. You can’t also deduct actual repairs. See [[30-percent-deduction-on-rent]] "
             "and [[municipal-taxes-on-a-rented-home]]."),
            ("Full interest on a let-out home", "No cap",
             "Interest on a loan for a home you rent out comes off its rent in full, in both regimes; interest from "
             "before possession comes in five parts. See [[interest-on-a-let-out-home]] and "
             "[[pre-construction-interest]]."),
            ("Losses: ₹2 lakh, old regime only", "₹2 lakh",
             "In the old regime up to ₹2 lakh of house property loss offsets salary and other income each year, and "
             "the rest carries forward 8 years. In the new regime it can’t reduce other income. See "
             "[[house-property-loss-against-salary]]."),
            ("Two homes at nil; a third is taxed anyway", "2 homes",
             "Up to two homes you own can be treated as self-occupied. A third is taxed on the rent it could fetch, "
             "even if empty. See [[two-self-occupied-homes]]."),
            ("Co-own to split the rent", "By ownership share",
             "Rent from a home owned jointly is split by ownership share, if each owner paid with their own money. "
             "Each gets their own 30% and, in the old regime, their own ₹2 lakh loss limit. See "
             "[[co-own-a-rental]]."),
            ("Arrears and unpaid rent", "Taxed when received, less 30%",
             "Unpaid rent you tried to recover isn’t counted that year; arrears are taxed when they come in, less a "
             "flat 30%. See [[arrears-and-unrealised-rent]]."),
            ("Selling: indexation choice and reinvesting", "12.5%, or 20% with indexation",
             "Residents selling land or a building bought before 23 July 2024 pay the lower of 12.5% and 20% with "
             "indexation. Putting the gain into another house, or up to ₹50 lakh into 54EC bonds (now section 85), saves the tax. "
             "See [[indexation-choice-on-property]], [[section-54-new-house]] and [[section-54ec-bonds]]."),
            ("Advance tax on rent", "Over ₹10,000",
             "Rent has no TDS from most tenants, so if the year’s tax after TDS tops ₹10,000, pay advance tax. See "
             "[[advance-tax]]."),
        ],
        plan=year(
            ["Renew rent agreements in writing. Three or more homes? Decide which two count as self-occupied. See "
             "[[two-self-occupied-homes]]."],
            ["Pay property tax: it counts in the year you pay it. See [[municipal-taxes-on-a-rented-home]]."],
            ["15 June: 15% of the year’s tax if rent leaves ₹10,000 or more to pay. See [[advance-tax]]."],
            ["File last year’s return by 31 July."],
            ["Ask your lender for a provisional interest certificate."],
            ["15 September: 45%."],
            ["Unpaid rent? Chase it in writing. See [[arrears-and-unrealised-rent]]."],
            ["Nothing due."],
            ["15 December: 75%. 31 December: last day for a late 2025-26 return."],
            ["Old regime and salaried? Declare a house property loss to your employer on Form 122 so less TDS is "
             "cut. See [[house-property-loss-against-salary]]."],
            ["Selling? Check the circle rate first. See [[sell-within-10-percent-of-circle-rate]]."],
            ["15 March: all of it. 31 March: pay any property tax you want to count this year."],
            after=["Rent received, interest certificates, property tax receipts and AIS."],
            file=("July 2027", "2027-07",
                  ["File by 31 July 2027. On last year’s forms, ITR-1 and ITR-4 took up to two house properties; "
                   "more needed ITR-2 or ITR-3."]),
        ),
        calcs=[
            ("rental-income-tax-calculator", "Rental income tax calculator", "Tax on rent after 30% and interest."),
            ("multiple-properties-tax-calculator", "Multiple properties tax calculator", "Two homes, three or "
             "more."),
            ("home-loan-tax-calculator", "Home loan tax calculator", "Interest on let-out and self-occupied homes."),
            ("property-capital-gains-calculator", "Property capital gains calculator", "Tax when you sell."),
            ("capital-gains-exemption-calculator", "Capital gains exemption calculator", "Sections 54, 54EC and "
             "54F."),
            ("advance-tax-calculator", "Advance tax calculator", "What to pay on rent, and by when."),
            ("rent-vs-buy-calculator", "Rent vs buy calculator", "Owning against renting."),
        ],
        mistakes=[
            "Claiming actual repairs on top of the 30%.",
            "Deducting property tax the tenant paid, or tax still unpaid.",
            "Expecting a rental loss to cut tax on salary in the new regime.",
            "Leaving an empty third home out of the return.",
            "Buying in a spouse’s name with your money: the rent is clubbed back to you.",
        ],
        ca=[
            "Commercial property, or rent large enough to raise GST questions.",
            "Selling property, especially with an exemption to claim.",
            "You are an NRI landlord, or the property is inherited or jointly owned.",
        ],
        sources=["itr4", "itr1", "form122"],
        related=["multiple-incomes", "families", "investors-and-traders"],
    ),
]

BYG = {g["slug"]: g for g in GUIDES}
TOKEN = re.compile(r"\[\[([a-z0-9-]+)(?:\|([^\]]+))?\]\]|\{\{([a-z0-9-]+)\|([^}]+)\}\}|\(\(([a-z0-9-]+)\|([^)]+)\)\)")

CSS = """
.guide-toc{display:flex;flex-wrap:wrap;gap:8px;margin:22px 0 0}
.guide-toc a{display:inline-flex;align-items:center;min-height:40px;padding:0 12px;border:1px solid var(--rule);
  border-radius:var(--r);background:var(--face);text-decoration:none;font-size:14.5px}
.guide-toc a:hover{border-color:var(--ink)}
.guide-short{background:var(--face);border:1px solid var(--rule);border-radius:var(--r);padding:12px 16px;margin-top:18px}
.guide-keys{list-style:none;padding:0;margin:0;counter-reset:k}
.guide-keys>li{counter-increment:k;display:grid;grid-template-columns:44px minmax(0,1fr);padding:16px 0;
  border-bottom:1px solid var(--hair)}
.guide-keys>li:before{content:counter(k);font-family:var(--c);font-weight:600;font-size:28px;line-height:1}
.guide-keys h3{font-size:17px;font-weight:600;margin:0;line-height:1.35}
.guide-fig{display:inline-block;margin:6px 0 0;font-family:var(--c);font-weight:600;font-size:19px;line-height:1.2;
  color:var(--accText)}
.guide-keys p{margin:6px 0 0;font-size:15.5px;max-width:64ch}
.guide-months{list-style:none;padding:0;margin:12px 0 0}
.guide-months>li{display:grid;grid-template-columns:150px minmax(0,1fr);gap:4px 18px;padding:14px 0;
  border-bottom:1px solid var(--hair)}
.guide-months>li>b{font-weight:600;font-size:16px}
.guide-months ul{margin:0;padding-left:18px;font-size:15.5px}
.guide-months ul li+li{margin-top:4px}
.guide-months>li.guide-now{box-shadow:inset 3px 0 0 var(--acc);padding-left:12px}
.guide-pill{margin-left:8px;font-weight:400;color:var(--accText);border-color:var(--acc)}
.guide-note{color:var(--muted);font-size:15px;margin:8px 0 0}
.guide-src li{word-break:break-word}
.guide-dates{list-style:none;padding:0;margin:0}
.guide-dates a{display:block;padding:10px 0;border-bottom:1px solid var(--hair);text-decoration:none}
.guide-dates b{display:block;font-weight:600;font-size:15.5px}
.guide-dates span{display:block;font-size:14px;color:var(--muted)}
.guide-dates a:hover b{text-decoration:underline;text-underline-offset:3px}
.guide-dates li.guide-past b{color:var(--muted);text-decoration:line-through}
.guide-other a{display:block;padding:10px 0;border-bottom:1px solid var(--hair);text-decoration:none;font-size:15.5px}
.guide-other a:hover{text-decoration:underline;text-underline-offset:3px}
.guide-hub .tgrp+.tgrp{margin-top:8px}
@media(max-width:640px){.guide-months>li{grid-template-columns:minmax(0,1fr)}}
"""


def curl(s):
    return re.sub(r"(?<=\w)'|'(?=\w)", "’", s)


def esc(s):
    """Escape a run of text; apostrophes are left for the build to curl."""
    return re.sub(r"&(?![a-z]+;|#\d+;)", "&amp;", s).replace("<", "&lt;").replace(">", "&gt;")


def fmt(ui, s, used=None):
    """Plain text with [[break]], {{calculator|text}} and ((guide|text)) links, as HTML."""
    out, i = [], 0
    for m in TOKEN.finditer(s):
        out.append(esc(s[i:m.start()]))
        if m.group(1):
            slug = m.group(1)
            assert slug in ui.BYSLUG, f"guides.py: no break called {slug}"
            if used is not None:
                used.add(slug)
            out.append(ui.brk(slug, curl(m.group(2)) if m.group(2) else None))
        elif m.group(3):
            assert m.group(3) in PLANNED, f"guides.py: {m.group(3)} isn't a calculator or page in TOOLS.md"
            out.append(ui.tool(m.group(3), curl(m.group(4))))
        else:
            assert m.group(5) in BYG, f"guides.py: no guide called {m.group(5)}"
            out.append(f'<a href="{ui.BASE}guides/{m.group(5)}/">{esc(m.group(6))}</a>')
        i = m.end()
    out.append(esc(s[i:]))
    return "".join(out)


def bullets(ui, items, used=None):
    return '<ul class="bullets">' + "".join(f"<li>{fmt(ui, x, used)}</li>" for x in items) + "</ul>"


def sources_html(ui, g, used):
    links = "".join(f'<li><a href="{u}" rel="noopener">{ui.E(n)}</a></li>' for n, u in (SRC[k] for k in g["sources"]))
    return (f"<p>Every figure on this page comes from the {len(used)} breaks it links to, each checked against its "
            f"own official sources. For the rest, these official pages were read:</p>"
            f'<ul class="bullets guide-src">{links}</ul>'
            f'<p class="guide-note">Checked on {CHECKED_WORDS}. Returns for tax year 2026-27 are filed on forms the '
            f"department notifies under the Income-tax Rules, 2026; where this page names an ITR form, it is the "
            f"one used for last year’s returns. Information, not advice: check with a chartered accountant before "
            f"you act.</p>")


def plan_html(ui, g, used):
    rows = []
    for label, months, items in g["plan"]:
        dm = f' data-m="{months}"' if months else ""
        li = "".join(f"<li>{fmt(ui, x, used)}</li>" for x in items)
        rows.append(f"<li{dm}><b>{ui.E(label)}</b><ul>{li}</ul></li>")
    note = g.get("plan_note") or ("The tax year runs from 1 April 2026 to 31 March 2027; your return for it is "
                                  "filed in 2027. This month is marked.")
    cal = ui.tool("calendar", "tax calendar")
    return (f'<p class="guide-note">{esc(note)} Every deadline is also on the {cal}.</p>'
            f'<ol class="guide-months">{"".join(rows)}</ol>')


def calcs_html(ui, g):
    cards = []
    for slug, name, why in g["calcs"]:
        assert slug in CALCS, f"guides.py: {slug} isn't a calculator in TOOLS.md"
        cards.append(f'<a href="{ui.BASE}{slug}/"><b>{esc(curl(name))}</b><span>{esc(curl(why))}</span></a>')
    return ('<p class="guide-note">Each works it out on your own numbers, in this browser.</p>'
            f'<div class="tcards">{"".join(cards)}</div>')


def keys_html(ui, g, used):
    n = len(g["keys"])
    assert 5 <= n <= 8, f'guides.py: {g["slug"]} has {n} things that matter; keep it to 5 to 8'
    out = []
    for title, fig, text in g["keys"]:
        before = len(used)
        body = fmt(ui, text, used)
        assert "[[" in text and len(used) >= before, f'guides.py: {g["slug"]}: "{title}" needs a link to a break'
        out.append(f'<li><div><h3>{esc(title)}</h3><p class="guide-fig">{esc(fig)}</p><p>{body}</p></div></li>')
    return f'<ol class="guide-keys">{"".join(out)}</ol>'


def extra_html(ui, kind, body, used):
    if kind == "steps":
        return ui.steps([(esc(t), fmt(ui, d, used)) for t, d in body])
    return ui.table(["Income", "Head", "How it is taxed"], body)


def side_html(ui, g):
    dates = []
    for d in ui.DEADLINES.values():
        if d["iso"]:
            dates.append(f'<li data-d="{d["iso"]}"><a href="{ui.BASE}deadlines/{d["slug"]}/"><b>{ui.E(d["long"])}</b>'
                         f'<span>{ui.E(d["rail"])}</span></a></li>')
    other = "".join(f'<a href="{ui.BASE}guides/{s}/">{esc(BYG[s]["name"])}</a>' for s in g["related"])
    return (f'<aside class="side"><div><h2>Dates for tax year 2026-27</h2><ul class="guide-dates">{"".join(dates)}</ul>'
            f'</div><div><h2>Other guides</h2><div class="guide-other">{other}'
            f'<a href="{ui.BASE}guides/">All guides</a></div></div></aside>')


def guide_page(ui, g):
    used = set()
    sections = [("who", "Who it’s for", bullets(ui, g["who"], used) + f'<p class="guide-note">{fmt(ui, g["notyou"])}</p>'),
                ("matters", "What matters most in 2026-27", keys_html(ui, g, used))]
    for sid, head, kind, body in g.get("extra", []):
        sections.append((sid, head, extra_html(ui, kind, body, used)))
    sections += [("plan", "Month by month", plan_html(ui, g, used)),
                 ("calculators", "Calculators to use", calcs_html(ui, g)),
                 ("mistakes", "Common mistakes", bullets(ui, g["mistakes"], used)),
                 ("ca", "When to get a CA", bullets(ui, g["ca"], used))]
    assert len(used) >= 5, f'guides.py: {g["slug"]} links to only {len(used)} breaks'
    sections.append(("sources", "Sources", sources_html(ui, g, used)))
    toc = "".join(f'<a href="#{sid}">{head}</a>' for sid, head, _ in sections)
    secs = "".join(f'<section id="{sid}"><h2>{head}</h2>{html}</section>' for sid, head, html in sections)
    body = (f'<article class="bp guide">{ui.crumb((ui.BASE + "guides/", "Guides"), (None, g["name"]))}'
            f'<h1>{ui.nw(g["h1"])}</h1><p class="lede">{esc(g["lede"])}</p>'
            f'<p class="answer guide-short"><b>The short version:</b> {esc(g["short"])}</p>'
            f'<nav class="guide-toc" aria-label="On this page">{toc}</nav>'
            f'<div class="cols"><div>{secs}</div>{side_html(ui, g)}</div></article>')
    return dict(rel=f'guides/{g["slug"]}/', title=f'{g["title"]} | {ui.C.SITE_NAME}', desc=g["desc"], body=body,
                scripts=("t/guide-now.js",), css=CSS)


def hub_page(ui):
    listed = [s for _, slugs in GROUPS for s in slugs]
    assert sorted(listed) == sorted(BYG), "guides.py: every guide must be in exactly one hub group"
    groups = []
    for title, slugs in GROUPS:
        cards = "".join(f'<a href="{ui.BASE}guides/{s}/"><b>{esc(BYG[s]["name"])}</b><span>{esc(BYG[s]["line"])}'
                        f'</span></a>' for s in slugs)
        groups.append(f'<section class="tgrp"><div class="sec"><h2>{esc(title)}</h2><span>{len(slugs)} guides</span>'
                      f'</div><div class="tcards">{cards}</div></section>')
    how = ("<p>Each guide says who it is for, the five to eight things that matter most this year with their "
           "figures, what to do month by month, which calculators to use, the mistakes people make and when a "
           "chartered accountant is worth paying for.</p>"
           "<p>The figures come from the breaks on this site, each checked against its own official sources; "
           f"anything else was read on official pages, listed at the end of each guide and checked on {CHECKED_WORDS}. "
           "Information, not advice.</p>")
    body = (f'<article class="bp guide-hub">{ui.crumb((None, "Guides"))}<h1>Tax guides for your situation</h1>'
            f'<p class="lede">Plain plans for tax year {ui.TAX_YEAR} for {len(GUIDES)} situations, from a first job to '
            f'retirement, with the breaks and calculators that fit each one.</p>{"".join(groups)}'
            f'<section class="sp prose"><h2>How the guides work</h2>{how}</section></article>')
    return dict(rel="guides/", title=f"Tax guides for your situation, {ui.TAX_YEAR} | {ui.C.SITE_NAME}",
                desc=f"Plain tax plans for tax year {ui.TAX_YEAR}: IT employees, first jobs, job changes, freelancers, "
                     "NRIs, seniors, families, landlords, investors and more.",
                body=body, css=CSS)


def tools(ui):
    return []


def pages(ui):
    return [hub_page(ui)] + [guide_page(ui, g) for g in GUIDES]
