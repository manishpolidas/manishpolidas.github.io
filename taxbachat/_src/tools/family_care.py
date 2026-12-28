"""Family tax planning, part two: health insurance (80D), education loan (80E), senior citizens, family pension and
the parents' tax planner. Scripts: static/t/care-*.js. Checked 2026-12-09 against the Income-tax Act, 2025 (section 126
for 80D, 129 for 80E, 93 for family pension), the Income-tax Rules, 2026 (Form 121 and Form 125) and the e-filing portal."""

from tools import _next_year as NY  # round-107 H24: next year on the senior citizen page

VERIFIED = "2026-12-09"

ACT = ("Income-tax Act, 2025, Gazette of India, 21 August 2025 (copy of the gazette)",
       "https://taxguru.in/wp-content/uploads/2025/08/Income-Tax-Act-2025.pdf")
S126 = ("Income-tax Act, 2025, section 126: deduction for health insurance premia (Income Tax Department)",
        "https://www.incometaxindia.gov.in/w/section-126-92")
S93 = ("Income-tax Act, 2025, section 93: deductions from income from other sources, including family pension",
       "https://www.incometaxindia.gov.in/w/section-93-113")
F125 = ("Form 125 FAQs: declaration by a specified senior citizen (aged 75 or more), which replaced Form 12BBA",
        "https://www.incometaxindia.gov.in/documents/d/guest/form-125-faqs")
F121 = ("Form 121 FAQs: declaration for no deduction of tax, which replaced Forms 15G and 15H",
        "https://www.incometaxindia.gov.in/documents/d/guest/form-121-faqs")
SENIOR = ("e-Filing portal: senior and super senior citizens", "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-2")
EFILE = ("e-Filing portal: deductions for individuals", "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-1")
RULES = ("Income-tax Rules, 2026: Notification No. 22/2026, G.S.R. 198(E), 20 March 2026",
         "https://www.incometaxindia.gov.in/w/notification-no.-22/2026-f.-no.-370142/41/2025-tpl-/-g.s.r.-198-e-")

CSS = (".care-sum{display:grid;gap:8px}"
       ".care-w .fld.sg{grid-template-columns:minmax(0,1fr)}"
       ".care-w .seg button{white-space:normal;height:auto;min-height:40px;padding:6px 8px;line-height:1.25}")


def _wide(inner):
    return f'<div class="care-w">{inner}</div>'


def tools(ui):
    return [_health(ui), _edu(ui), _senior(ui), _fpen(ui), _parents(ui)]


# ------------------------------------------------------------------------------------------ Health insurance 80D
def _health(ui):
    fld, chk, sel = ui.fld, ui.chk, ui.sel
    yrs = [("1", "One year"), ("2", "Two years"), ("3", "Three years"), ("5", "Five years")]
    # round-108 H32: two premiums and two age ticks first, the rest folded. Every box keeps its name and default; a fold with a figure
    # in it opens by itself (openFilled in static/tools.js).
    form = (
        ui.fs("You, your spouse and your children",
              fld("pself", "Health insurance premium paid", "Paid by card, UPI, net banking or cheque, not cash", "20,000")
              + chk("selfsr", "You or your spouse is 60 or older", "Raises the limit from ₹25,000 to ₹50,000"))
        + ui.fs("Your parents",
                fld("ppar", "Health insurance premium you paid for them", "From your own account", "30,000")
                + chk("parsr", "A parent is 60 or older", "Raises the limit from ₹25,000 to ₹50,000"))
        + ui.opt("A premium for more than one year",
                 sel("yself", "Years your family’s premium pays for", yrs, "A multi-year premium is spread equally over the years", pick="1")
                 + sel("ypar", "Years your parents’ premium pays for", yrs, pick="1"), "If paid in one go")
        + ui.opt("Check-ups and medical bills",
                 fld("cself", "Preventive health check-up for you and your family", "Cash is allowed; ₹5,000 in all, for the whole family and parents together")
                 + fld("cpar", "Preventive health check-up for your parents")
                 + fld("bself", "Medical bills of a senior with no health insurance", "You or your spouse, 60 or older, paid by bank, card or UPI")
                 + fld("bpar", "Medical bills of a senior parent with no health insurance"), "Senior with no insurance")
        + ui.opt("Your tax saved (old regime)",
                 fld("inc", "Your income taxed at slab rates, old regime", "After the standard deduction and other deductions, before 80D", "10,00,000")
                 + fld("age", "Your age on 31 March 2027", "", "35", p="age"), small="To see the tax saved")
    )
    return dict(
        slug="health-insurance-80d-calculator",
        next=[("parents-tax-planner", "Plan tax for your parents"), ("old-vs-new", "Old regime or new?"),
              ("health-deduction-proof-checker", "Paid for several years at once? Split the premium by tax year", "en")],  # round-74
        group="family",
        also=["tax"],
        order=30,
        name="Health insurance 80D calculator",
        blurb="Your 80D deduction for premiums on yourself, family and parents, check-ups and a senior's bills, and the tax it saves.",
        keywords=["80d", "health insurance", "mediclaim", "section 126", "preventive check-up", "parents insurance", "senior citizen"],
        h1="Health insurance 80D calculator",
        lede="Add what you pay for health insurance for your family and your parents. See how much counts, what the limits "
             "cut off and how much tax it saves in the old regime.",
        form=form, script="t/care-health.js", scripts=["t/care-common.js"], css=CSS,
        example={"pself": "20000", "ppar": "30000", "parsr": "1", "inc": "1000000", "age": "35"},
        assume="Assumes you are a resident and use the old regime; the new regime has no health insurance deduction. Premiums are "
               "paid by a mode other than cash. Bills count only for a senior with no health insurance.",
        related=["health-insurance-80d", "parents-health-insurance-80d", "preventive-health-check-up",
                 "medical-bills-of-an-uninsured-senior", "employer-group-health-insurance", "choose-the-cheaper-regime"],
        sections=[
            ("How it works", ui.steps([
                ("Two separate limits", "One limit covers you, your spouse and your dependent children: ₹25,000, or ₹50,000 if you or your "
                 "spouse is 60 or older. A second limit covers your parents: ₹25,000, or ₹50,000 if either parent is 60 or older. "
                 "The two add up to ₹1 lakh at most."),
                ("Premiums count if not paid in cash", "Pay by card, UPI, net banking or cheque from your own account. Cash premiums get nothing."),
                ("The ₹5,000 check-up sits inside the limits", "Preventive check-ups can be paid in cash, but ₹5,000 is the limit for "
                 "everyone together, and it counts inside the ₹25,000 or ₹50,000, so it adds nothing once premiums fill the limit."),
                ("Bills for an uninsured senior", "If a senior (60 or older) has no health insurance at all, their medical bills "
                 "count instead of a premium, up to the same limit, paid by any mode but cash."),
                ("Multi-year premiums", "If you pay premiums for several years in one go, the deduction is spread equally over the "
                 "tax years in which the cover is in force, not claimed at once (section 126(8) and (10)). A three-year policy that starts "
                 "in the middle of a tax year runs into a fourth. This page divides by the years you pick; to split by tax year, use the "
                 + ui.tool("health-deduction-proof-checker", "health deduction proof checker") + "."),
            ])),
            ("A worked example", "<p>Meera, 35, pays ₹20,000 for her own cover and ₹30,000 for her mother, 66. Her income is "
             "₹10 lakh in the old regime.</p>" + ui.bullets([
                 "For herself and her family the limit is ₹25,000 and she paid ₹20,000: ₹20,000 counts.",
                 "For her mother the limit is ₹50,000 and she paid ₹30,000: ₹30,000 counts.",
                 "Total deduction ₹50,000. Her tax on ₹10 lakh is ₹1,17,000; on ₹9.5 lakh it is ₹1,06,600. She saves ₹10,400.",
             ])),
            ("The rules", ui.bullets([
                "Old regime only. In the new regime there is no deduction for health insurance.",
                "Parents-in-law don’t count for you; your spouse claims for their own parents.",
                "Group cover your employer pays for is not your premium and gets no 80D.",
                "If you and a sibling share a parent’s premium, each can claim only what each paid.",
                "A senior citizen is someone 60 or older at any time in the year, resident in India.",
            ])),
            ("Common mistakes", ui.bullets([
                "Paying the premium in cash, or from your parent’s account, and then claiming it.",
                "Claiming a ₹5,000 check-up as extra on top of a full ₹25,000 premium: it is inside the limit.",
                "Claiming the whole of a three-year premium in one year.",
                "Claiming bills for a parent who has a health policy: bills are for uninsured seniors only.",
            ])),
            ("Questions", ui.faq([
                ("Is the limit per person?", "No. It is one limit for you, your spouse and your dependent children together, and one for your "
                 "parents together."),
                ("Can I claim 80D in the new regime?", "No. The new regime allows almost no deductions. Compare the two with the "
                 + ui.tool("old-vs-new", "old vs new regime calculator") + " before you choose."),
                ("What about 80DDB or 80DD?", "They are separate deductions (now sections 128 and 127) for treatment of specified diseases and for a dependant "
                 "with a disability. See the " + ui.tool("parents-tax-planner", "parents tax planner") + "."),
            ])),
        ],
        sources=[S126, ACT, EFILE, SENIOR], verified=VERIFIED,
    )


# ------------------------------------------------------------------------------------------ Education loan 80E
def _edu(ui):
    fld, sel = ui.fld, ui.sel
    fy = [(str(y), f"{y}-{str(y + 1)[2:]}") for y in range(2026, 2034)]
    mons = [(str(i), m) for i, m in enumerate(["April", "May", "June", "July", "August", "September", "October",
                                                "November", "December", "January", "February", "March"])]
    form = (
        ui.fs("The loan",
              fld("loan", "Loan to repay", "What you owe when repayment starts, with any interest added during the course", "10,00,000")
              + fld("rate", "Interest rate a year, %", "", "9.5", dec=True)
              + fld("years", "Years to repay", "Repayment period, such as 7 or 10", "10", dec=True)
              + sel("sfy", "Tax year of the first EMI", fy, "Tax year runs April to March", pick="2026")
              + sel("smon", "Month of the first EMI", mons, pick="0"))
        + ui.fs("Your tax",
                fld("inc", "Your income taxed at slab rates, old regime", "After the standard deduction and other deductions, before this interest", "12,00,000")
                + fld("age", "Your age on 31 March", "", "30", p="age"))
    )
    return dict(
        slug="education-loan-80e-calculator",
        next=[("old-vs-new", "Old regime or new?"), ("deduction-checker", "Check which deductions you can claim"),
              ("education-loan-emi-calculator", "Still studying? See what you will owe and the EMI after the course", "en")],  # round-92
        group="family",
        also=["money"],
        order=40,
        name="Education loan interest 80E calculator",
        blurb="EMI schedule for a higher-studies loan, each tax year's deductible interest under 80E, and the tax you save.",
        keywords=["80e", "education loan", "student loan", "interest deduction", "section 129", "emi schedule"],
        h1="Education loan interest (80E) calculator",
        lede="Enter the loan, the rate and the years. See the EMI, the interest you pay each tax year and the tax you save "
             "on it in the old regime, for the eight years the deduction lasts.",
        form=form, script="t/care-edu.js", layout="stack",
        example={"loan": "1000000", "rate": "9.5", "years": "10", "sfy": "2026", "smon": "0", "inc": "1200000", "age": "30"},
        assume="Assumes a fixed rate, equal monthly EMIs from the month you choose and the same income every year, in the old regime "
               "on the 2026-27 slabs. A floating rate or a part-payment changes the schedule.",
        related=["education-loan-interest-80e", "choose-the-cheaper-regime"],
        sections=[
            ("How it works", ui.steps([
                ("Only interest counts", "The deduction is for the interest part of your repayments, with no upper limit. Principal gets nothing."),
                ("For eight years", "It starts in the tax year you begin repaying and runs for that year and the next seven, or until the "
                 "loan is repaid if sooner. Interest after that gets no deduction."),
                ("Who and what", "The loan must be for higher studies of you, your spouse, your children, or a student you are the legal "
                 "guardian of, from a bank, financial institution or approved charitable institution. You must be the one repaying it."),
                ("Old regime only", "The new regime has no deduction for education loan interest."),
            ])),
            ("A worked example", "<p>A loan of ₹1,00,000 at 12% over 12 months, repaid from April, has an EMI of ₹8,885. All "
             "twelve EMIs fall in one tax year and ₹6,619 of interest is deductible. At an income of ₹10 lakh in the old regime "
             "the tax falls from ₹1,17,000 to about ₹1,15,623: a saving of ₹1,377.</p>"),
            ("The rules", ui.bullets([
                "Loans from relatives or friends, or from your employer, don’t qualify.",
                "Higher education means any course after Class 12 and covers study in India or abroad.",
                "Keep the lender’s interest certificate each year, which splits the year’s EMIs into interest and principal.",
                "If you refinance with another bank or institution, the Act does not say if interest on the new loan still counts. Keep both sanction letters, and ask a tax adviser before you claim it.",
                "The person who took the loan claims it: a parent who borrowed for a child claims, not the child.",
            ])),
            ("Common mistakes", ui.bullets([
                "Claiming principal repaid along with interest.",
                "Claiming for more than eight years because the loan lasts longer.",
                "Starting the count from the year you took the loan instead of the year repayment began.",
                "Forgetting that the new regime allows none of this: check with the "
                + ui.tool("old-vs-new", "old vs new regime calculator") + ".",
            ])),
            ("Questions", ui.faq([
                ("What if I repay during a moratorium?", "Interest you actually pay counts from the year you pay it. Interest that is "
                 "only added to the loan counts when you repay it through the EMIs."),
                ("Can I claim 80E and 80C together?", "Yes. 80C (now section 123) covers the tuition fees you pay for your children in India; "
                 "80E covers the interest on the loan. They are separate."),
                ("Is there a limit on the loan?", "No limit on the amount or on the interest, but the eight-year window applies."),
                ("Can I see the plain EMI?", "Yes, with the " + ui.tool("emi-calculator", "EMI calculator") + "."),
            ])),
        ],
        sources=[ACT, EFILE, ("Income-tax Act, 2025, section 129: deduction for interest on loan for higher education",
                              "https://egazette.gov.in/WriteReadData/2025/265620.pdf")],
        verified=VERIFIED,
    )


# ------------------------------------------------------------------------------------------ Senior citizens
def _senior_next():
    """round-107 H24: the 2027-28 section while the BUDGET block of static/tax.js is empty; tools/_next_year.py section() once it is filled."""
    return ("Your tax for 2027-28", "<p>Pick 2027-28 in the form for pension and interest you will get from April 2027. "
            '<span data-until="2027-01-31" hidden>The rates for that year are not settled until the Budget of 1 February 2027, so the answer is an estimate.</span>'
            '<span data-from="2027-02-01" hidden>This page does not have the rates from the February 2027 Budget yet, so the answer is an estimate.</span>'
            " It is worked at 2026-27 rates and says so.</p>")


def _senior(ui):
    fld, seg, chk = ui.fld, ui.seg, ui.chk
    # round-107 H24: pension and interest first, then age and the year; SCSS, annuity and rent in a fold that opens by itself when
    # a box in it holds a figure (tools.js openFilled). Every older box keeps its name, default and words.
    form = (
        ui.fs("Your income for the year",
              fld("pen", "Pension from a former employer", "Taxed as salary; the standard deduction comes off", "4,00,000")
              + fld("bint", "Interest on bank, co-operative bank and post office deposits", "Savings, fixed and recurring deposits", "1,20,000"))
        + ui.fs("About you",
                fld("age", "Your age on 31 March 2027", "60 to 79, or 80 and over", "68", p="age")
                + seg("res", "Where you live for tax", [("res", "Resident"), ("nr", "Non-resident")], "Only residents get the higher old-regime limit and 80TTB", p="res")
                + '<div lang="en-IN">'
                + seg("nyr", "Which year’s income?", [("now", "2026-27, up to March 2027"), ("next", "2027-28, from April 2027")])
                + '<p class="small" id="nyrt" hidden>Enter what you expect from April 2027 to March 2028, and your age on 31 March 2028.</p></div>')
        + ui.opt('<span lang="en-IN">SCSS, annuity or rent</span>',
                 fld("scss", "Senior Citizens Savings Scheme interest", "Taxable; counts for 80TTB with your deposit interest")
                 + fld("ann", "Annuity and other income", "Annuity from an insurer, dividends and the like")
                 + fld("rent", "Rent received a year", "30% comes off automatically"),
                 '<span lang="en-IN">Open if you have any other income</span>')
        + ui.opt("Deductions and other facts",
                 fld("ded", "Other old-regime deductions", "80C, 80D, 80DDB and the like (now sections 123 to 154)")
                 + chk("biz", "I have business or professional income", "No advance tax exemption then")
                 + chk("same", "My pension and interest are all with the one bank that pays my pension", "For the 75-and-over no-return rule"))
    )
    return dict(
        slug="senior-citizen-tax-calculator", rbar=True,
        group="family",
        order=10,
        name="Senior citizen tax calculator",
        blurb="Tax for people aged 60 and over: pension, interest, SCSS and rent in both regimes, with 80TTB, TDS and the no-return rule at 75.",
        keywords=["senior citizen", "80ttb", "pension", "scss", "194p", "form 15h", "form 121", "form 125", "super senior", "75 years"],
        h1="Senior citizen tax calculator",
        lede="Put in your pension and your bank interest. See the tax on the two together in both regimes, what 80TTB (now section 153) does in "
             "the old one, when TDS starts, and whether you can skip filing a return at 75. SCSS, annuity and rent can be added.",
        form=form, script="t/care-senior.js", scripts=["t/care-common.js", "t/next-year.js"], css=CSS,
        example={"age": "68", "pen": "400000", "bint": "120000", "res": "res"},
        assume="Assumes you are 60 or older at any time in 2026-27. Rent is shown after the 30% deduction with no municipal tax. "
               "SCSS interest is taxable and counts for 80TTB with your other deposit interest, within the one ₹50,000 cap.",
        next=[("form-15g-15h-checker", "Can you file Form 15H?"), ("scss-calculator", "Senior Citizens Savings Scheme"), ("health-insurance-80d-calculator", "Health insurance deduction (80D)"),
              ("senior-75-no-return-check", "75 or older? Check if you can skip the return", "en"),  # round-64 senior-75-no-return-check
              ("reverse-mortgage-calculator", "Income from your home without selling it", "en")],  # round-65 reverse-mortgage-calculator
        related=["higher-basic-exemption-for-seniors", "deposit-interest-for-seniors-80ttb", "no-return-at-75-with-pension-and-interest",
                 "no-advance-tax-for-seniors", "tds-on-interest-for-seniors-above-1-lakh", "form-15g-15h", "family-pension-deduction",
                 "health-insurance-80d", "medical-bills-of-an-uninsured-senior", "standard-deduction"],
        sections=[
            ("How it works", ui.steps([
                ("Pension is salary", "A pension from a former employer is taxed as salary, so the standard deduction of ₹75,000 in the new "
                 "regime or ₹50,000 in the old regime comes off it, up to the pension. Annuities and family pensions are not salary."),
                ("Interest and rent are added", "Deposit interest, SCSS interest and rent (after 30%) are added at slab rates."),
                ("Two regimes", "New regime: nil up to ₹4 lakh at any age, and the rebate makes income up to ₹12 lakh tax-free. Old regime: "
                 "₹3 lakh nil from 60 and ₹5 lakh from 80 for residents, 80TTB up to ₹50,000 of deposit interest, and your other deductions."),
                ("Pick the cheaper", "Without business income you choose a regime each year when you file."),
            ])),
            ("TDS, advance tax and returns", ui.bullets([
                "<b>TDS on interest.</b> A bank, co-operative bank or post office deducts TDS from a senior’s interest only once it passes "
                "₹1 lakh a year at that bank; below 60 the limit is ₹50,000. If your tax for the year will be nil, give each bank Form 121 "
                "(it replaced Forms 15G and 15H).",
                "<b>No advance tax.</b> A resident aged 60 or more without business or professional income pays no advance tax. "
                "Pay any balance as self-assessment tax before filing.",
                "<b>No return at 75 or more.</b> If you are a resident aged 75 or more and your only income is pension and interest from the "
                "same bank that pays your pension, you give that bank Form 125 (the old Form 12BBA) and it deducts your tax. You then "
                "do not have to file a return. File anyway to claim a refund or if you have other income.",
                "<b>Pension TDS.</b> The bank or pension office deducts tax on pension as salary at your slab rates.",
            ])),
            ("A worked example", "<p>Mr Rao, 68, has a pension of ₹4 lakh and bank interest of ₹1.2 lakh. New regime: ₹4,00,000 − ₹75,000 + "
             "₹1,20,000 = ₹4,45,000; tax of ₹2,250 is wiped out by the rebate, so he pays nothing. Old regime: ₹3,50,000 + ₹1,20,000 − "
             "80TTB ₹50,000 = ₹4,20,000; ₹1,20,000 above ₹3 lakh at 5% is ₹6,000, less the ₹12,500 rebate, nil. If the interest is all from one bank, that "
             "bank cuts 10% TDS on the whole ₹1.2 lakh, not only the part above ₹1 lakh, unless he gives Form 121.</p>"),
            *(NY.section(ui) or [_senior_next()]),  # round-107 H24
            ("Common mistakes", ui.bullets([
                "Counting annuity or rent under 80TTB: it covers deposits with banks, co-operative banks and the post office (SCSS included), up to ₹50,000 in all.",
                "Forgetting the interest on savings accounts, which is taxable even without TDS.",
                "Giving Form 121 when your tax will not be nil.",
                "Thinking Form 125 works with interest from a second bank or with rent.",
            ])),
            ("Questions", ui.faq([
                ("Is 80TTB available in the new regime?", "No. 80TTB is an old-regime deduction. The new regime has no extra deduction for senior interest."),
                ("Are seniors exempt from advance tax?", "Residents aged 60 or more with no business income are. Business income removes the exemption."),
                ("What is the limit at 80?", "In the old regime a resident’s first ₹5 lakh is tax-free from age 80; between 60 and 79 it is ₹3 lakh."),
                ("What about SCSS?", "See the " + ui.tool("scss-calculator", "SCSS calculator") + " for the interest it pays."),
                ("Will Form 121 do for everything?", "See the " + ui.tool("form-15g-15h-checker", "Form 121 checker") + "."),
            ])),
        ],
        sources=[SENIOR, F125, F121, ACT, RULES], verified=VERIFIED,
    )


# ------------------------------------------------------------------------------------------ Family pension
def _fpen(ui):
    fld, sel = ui.fld, ui.sel
    form = (
        ui.fs("The pension",
              sel("kind", "What kind of pension", [("fam", "Family pension after an employee’s death"),
                                                   ("gal", "Gallantry award pension or family pension"),
                                                   ("dis", "Disability pension of an armed forces member invalided out")],
                  "Gallantry and service-related disability pensions are exempt", pick="fam")
              + fld("fp", "Pension received in the year", "All twelve months", "3,60,000"))
        + ui.fs("Your other tax facts",
                fld("oth", "Your other income taxed at slab rates", "Interest, rent after 30% and the like", "2,00,000")
                + fld("ded", "Old-regime deductions", "80C, 80D and the like (now sections 123 to 154)")
                + fld("age", "Your age on 31 March 2027", "", "62", p="age"))
        + ui.opt("A commuted pension lump sum",
                 sel("ctype", "Who you are", [("govt", "Government employee"), ("grat", "Other employee who also got gratuity"),
                                              ("nogr", "Other employee with no gratuity")], pick="govt")
                 + fld("comm", "Lump sum received")
                 + fld("cpct", "Share of pension commuted, %", "For example 33 or 50. Blank: 100%, the smallest tax-free part", dec=True, ph="100"), small="Optional")
    )
    return dict(
        slug="family-pension-tax-calculator",
        next=[("senior-citizen-tax-calculator", "Senior citizen tax"), ("old-vs-new", "Old regime or new?")],
        group="family",
        also=["salary"],
        order=50,
        name="Family pension tax calculator",
        blurb="Tax on a family pension: the deduction of a third or ₹15,000 and ₹25,000, both regimes, commuted pension and exempt pensions.",
        keywords=["family pension", "57(iia)", "pension after death", "commuted pension", "gallantry", "disability pension", "section 93"],
        h1="Family pension tax calculator",
        lede="A family pension is paid to the family after an employee’s death and is taxed as other income, with its own "
             "deduction. See your tax in both regimes, how it compares with a pension you receive yourself, and what is exempt.",
        form=form, script="t/care-fpen.js", scripts=["t/care-common.js"], css=CSS,
        example={"kind": "fam", "fp": "360000", "oth": "200000", "age": "62"},
        assume="Assumes you are a resident. Your own pension, commuted from an employer, is salary; family pension is not.",
        related=["family-pension-deduction", "commuted-pension", "gallantry-and-disability-pensions", "standard-deduction",
                 "relief-for-salary-arrears", "higher-basic-exemption-for-seniors", "family-pension-for-armed-forces-killed-on-duty"],
        sections=[
            ("How it works", ui.steps([
                ("Other sources, not salary", "A family pension goes under income from other sources. The standard deduction does not apply to it."),
                ("The deduction", "A third of the pension or a fixed cap, whichever is less. The cap is ₹25,000 in the new regime and ₹15,000 in the old."),
                ("Compared with your own pension", "A pension you receive for your own service is salary and gets the standard deduction of "
                 "₹75,000 (new regime) or ₹50,000 (old), at most the pension. The tool shows what the same amount would cost that way."),
                ("Commuted pension", "A government employee’s commuted pension is fully exempt. Others get a third of the full value if they also "
                 "got gratuity, half if not. The full value is the lump sum divided by the share commuted."),
                ("Exempt pensions", "Gallantry award pensions such as the Param Vir Chakra and Maha Vir Chakra, and a disability pension for "
                 "service-related disability, are exempt."),
            ])),
            ("A worked example", "<p>Sunita gets a family pension of ₹90,000 a year. A third is ₹30,000. In the old regime the cap is ₹15,000, "
             "so ₹75,000 is taxable; in the new regime the cap is ₹25,000, so ₹65,000 is taxable.</p>"),
            ("Common mistakes", ui.bullets([
                "Claiming the salary standard deduction on a family pension.",
                "Using the new-regime cap of ₹25,000 in the old regime.",
                "Missing that arrears paid in one go can use the relief for arrears.",
                "Not asking the pension office to stop TDS when your tax is nil.",
            ])),
            ("Questions", ui.faq([
                ("Who gets the family pension?", "A spouse, children or other dependants under the employer’s pension scheme."),
                ("Is it taxed in the hands of the recipient?", "Yes, each recipient reports their own share."),
                ("Do I get 80TTB?", "Only on deposit interest, as a senior, in the old regime. See the "
                 + ui.tool("senior-citizen-tax-calculator", "senior citizen tax calculator") + "."),
            ])),
        ],
        sources=[S93, ACT, SENIOR], verified=VERIFIED,
    )


# ------------------------------------------------------------------------------------------ Parents
def _parents(ui):
    fld, seg, sel = ui.fld, ui.seg, ui.sel
    form = (
        ui.fs("You",
              fld("salary", "Your gross salary a year", "", "30,00,000", p="salary")
              + fld("other", "Your other income a year")
              + fld("ded", "Your other old-regime deductions", "80C, NPS, home-loan interest (now sections 123, 124 and 22)", "9,00,000")
              + fld("age", "Your age on 31 March 2027", "", "40", p="age"))
        + ui.fs("Your parent",
                _wide(seg("page", "Age", [("0", "Under 60"), ("60", "60 to 79"), ("80", "80+")], "Use the parent who is older", pick=1))
                + fld("ppen", "Pension or salary a year", "Taxed as salary", "3,00,000")
                + fld("pint", "Bank interest and other income a year", "", "1,00,000"))
        + ui.fs("Ways to support them",
                fld("pprem", "Health insurance premium you pay for them", "80D; not cash", "50,000")
                + fld("pbills", "Medical bills if they have no insurance", "For a senior only; bank, card or UPI")
                + fld("ddb", "Treatment of a specified disease", "80DDB: the full amount you paid", "60,000")
                + fld("ddbr", "Paid back by an insurer or employer for that treatment", "Comes off the 80DDB deduction, after the limit")
                + _wide(sel("dis", "A parent who depends on you has a disability", [("", "No"), ("40", "40% to 79%"), ("80", "80% or more")], "80DD", pick=""))
                + fld("gift", "Money to invest in your parent’s name", "A gift to a parent is not clubbed with your income", "10,00,000")
                + fld("rate", "Interest rate, %", "", "7", dec=True))
    )
    return dict(
        slug="parents-tax-planner",
        next=[("health-insurance-80d-calculator", "Health insurance deduction"), ("senior-citizen-tax-calculator", "Senior citizen tax"),
              ("parents-tax-concierge", "Each parent’s tax, Form 121 and reminders: parents’ tax concierge", "en")],  # round-66 parents-tax-concierge
        group="family",
        order=60,
        name="Parents tax planner",
        blurb="Ways to cut tax by supporting your parents: 80D, 80DDB, 80DD and investing in their names, with your family's total saving.",
        keywords=["parents", "senior parents", "80d parents", "80ddb", "80dd", "gift to parents", "invest in parents name", "rent to parents"],
        h1="Parents tax planner",
        lede="Compare the ways your support for your parents can lower your family’s tax. See what each saves on its own and "
             "what they save together.",
        form=form, script="t/care-parents.js", scripts=["t/care-common.js"], css=CSS,
        example={"salary": "3000000", "ded": "900000", "age": "40", "page": "60", "ppen": "300000", "pint": "100000",
                 "pprem": "50000", "ddb": "60000", "dis": "80", "gift": "1000000", "rate": "7"},
        assume="Assumes you and your parent are residents, one parent is modelled, and each of you picks the cheaper regime. The deductions "
               "help only in the old regime. Rent to a parent is in its own calculator.",
        related=["parents-health-insurance-80d", "medical-bills-of-an-uninsured-senior", "specified-diseases-80ddb", "disabled-dependant-80dd",
                 "pay-rent-to-your-parents", "invest-in-your-parents-names", "deposit-interest-for-seniors-80ttb", "gifts-from-relatives"],
        sections=[
            ("How it works", ui.steps([
                ("80D", "Premiums you pay for your parents, ₹25,000 or ₹50,000 if one is 60 or older, plus bills for an uninsured senior parent."),
                ("80DDB", "Treatment of specified diseases for a dependent parent, up to ₹40,000, or ₹1 lakh for a senior. "
                 "Anything an insurer or employer paid back then comes off that amount (section 128(3))."),
                ("80DD", "Up to ₹75,000, or ₹1.25 lakh for severe disability, for a parent who depends on you and has a disability."),
                ("Investing in their name", "A gift to a parent is tax-free and not clubbed. Interest is taxed in their hands, at their slab, "
                 "with 80TTB (now section 153) of ₹50,000 for deposit interest in the old regime when they are 60 or more."),
                ("Rent", "Rent paid to a parent for HRA is in the " + ui.tool("rent-to-parents-calculator", "rent to parents calculator") + "."),
            ])),
            ("Common mistakes", ui.bullets([
                "Claiming deductions in the new regime, where they do not exist.",
                "Giving money to a parent and still reporting the interest yourself: it is their income once it is really theirs.",
                "Claiming 80DD (now section 127) for a parent who is not dependent on you.",
                "Forgetting insurance payouts, which reduce the 80DDB deduction itself, not just the bill.",
            ])),
            ("Questions", ui.faq([
                ("Is a gift to my parents clubbed?", "No. Clubbing applies to a spouse and minor children, not to parents."),
                ("Do I need to pay from my account?", "Yes for 80D and 80DDB: the person who pays claims it."),
                ("Can parents-in-law be included?", "Not for your 80D. Your spouse claims for their own parents."),
            ])),
        ],
        sources=[S126, ACT, EFILE, SENIOR], verified=VERIFIED,
    )
