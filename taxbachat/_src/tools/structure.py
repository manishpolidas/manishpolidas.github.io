"""Salary structure, switching jobs and marginal relief: four calculators. See _src/TOOLS.md."""

RULES_PDF = ("Income-tax Rules, 2026, as notified on 20 March 2026 (PDF)",
             "https://www.incometaxindia.gov.in/documents/d/guest/en-notified-it-rules-2026-20-03-2026-pdf")
ACT_PDF = ("Income-tax Act, 2025, as amended by the Finance Act, 2026 (PDF)",
           "https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf")
RULE15 = ("Income-tax Rules, 2026, rule 15: valuation of perquisites", "https://wm.incometaxindia.gov.in/w/rule-15-23")
RULE279 = ("Income-tax Rules, 2026, rule 279: house rent allowance", "https://wm.incometaxindia.gov.in/web/guest/w/rule-279-1")
SEC124 = ("Income-tax Act, 2025, section 124: contributions to the pension scheme", "https://www.incometaxindia.gov.in/w/section-124-98")
EPF_PIB = ("PIB: EPFO wage ceiling raised from ₹15,000 to ₹25,000 a month",
           "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2314111&reg=48&lang=2")
VERIFIED = "2026-12-09"


def optimiser(ui):
    fld, seg, chk = ui.fld, ui.seg, ui.chk
    form = (
        ui.fs("Your pay",
              fld("ctc", "Cost to company (CTC) a year", "The yearly total on your offer letter, employer PF included",
                  "18,00,000")
              + seg("regime", "Build the structure for", [("new", "New regime"), ("old", "Old regime")], p="regime",
                    small="Both are worked out; this one is shown in full")
              + seg("city", "Where you live", [("metro", "Big 8 city"), ("other", "Elsewhere")], p="city",
                    small="Mumbai, Delhi, Kolkata, Chennai, Bengaluru, Hyderabad, Pune, Ahmedabad")
              + fld("rent", "Rent you pay in a year", "Monthly rent times 12. Only the old regime uses it", p="rent"))
        + ui.fs("What you would really use",
                "<p>Each of these moves pay you would spend anyway into a tax-free form. Leave out what you won’t use.</p>"
                + fld("meals", "Meals a month on a meal card", "Working days you would eat from it, up to 31. ₹200 a meal is tax-free",
                      "22", val="22")
                + fld("phone", "Phone and internet bills a month", "Repaid by your employer against bills")
                + fld("books", "Books and periodicals a year", "Repaid against bills, if your employer allows it")
                + fld("lta", "Fares for a family trip in India", "Old regime only: one trip this year, with tickets")
                + fld("car", "Car lease rental a month", "If your employer leases cars out of CTC")
                + seg("carsz", "Car engine", [("s", "Up to 1.6 litres"), ("b", "Bigger")])
                + chk("driver", "Employer also pays a driver"))
        + ui.opt("Your PF, basic pay and deductions",
                 fld("basicpct", "Lowest basic your employer will accept", "As a percentage of CTC. Most use 40% to 50%; "
                     "the labour codes push towards half", "50", dec=True, val="50")
                 + seg("pf", "Employer PF is worked out on", [("ceil", "The wage ceiling"), ("full", "Full basic")],
                       small="Ceiling: 12% of ₹25,000 a month at most")
                 + fld("other", "Gratuity, insurance and other employer costs a year", "Inside your CTC but never paid to you")
                 + fld("basic0", "Your basic pay now, a year", "Blank: the same as the new basic. Used for the “usual” column",
                       p="basic")
                 + fld("hra0", "Your HRA now, a year", "Blank: 50% of basic in a big city, 40% elsewhere", p="hra")
                 + fld("pt", "Professional tax a year", "Comes off in the old regime only")
                 + fld("c80", "80C investments besides your own EPF", "PPF, ELSS, life insurance, home-loan principal. Old regime; 80C is now section 123")
                 + fld("ded", "Other old-regime deductions", "80D health insurance, home-loan interest, your own NPS (now sections 126, 22 and 124)")
                 + chk("npsmax", "Use the full employer NPS limit", "Even where more NPS saves no further tax"))
    )
    limits = ui.table(
        ["Part of pay", "Tax-free or deductible up to", "Regime"],
        [["Employer NPS", "14% of basic pay and DA (10% in the old regime)", "Both"],
         ["Employer PF, NPS and superannuation together", "₹7.5 lakh a year; the excess is taxed as a perk", "Both"],
         ["Meal vouchers or meals at work", "₹200 a meal", "Both"],
         ["Gifts, vouchers and tokens", "Under ₹15,000 in the year", "Both"],
         ["Phone bills repaid against bills", "Actual bills", "Both"],
         ["HRA", "Least of the HRA, rent less 10% of basic, and 50% of basic (big 8 cities) or 40%", "Old"],
         ["Leave travel allowance", "Fares for two trips in a four-year block", "Old"],
         ["Company car for private use", "Taxed at ₹5,000 a month (up to 1.6 litres) or ₹7,000, plus ₹3,000 for a driver", "Both"],
         ["Standard deduction", "₹75,000 (new regime), ₹50,000 (old)", "Both"]])
    return dict(
        slug="salary-structure-optimiser",
        group="salary",
        order=10,
        name="Salary structure optimiser",
        blurb="From your CTC, a pay structure to ask HR for: basic, HRA, employer NPS, meal cards and more, with tax before and after.",
        keywords=["ctc", "salary breakup", "pay structure", "negotiate", "employer nps", "meal card", "flexi", "take-home"],
        h1="Salary structure optimiser",
        lede="Enter your CTC and a few facts. You get a line-by-line pay structure to put in front of HR, your tax with "
             "and without it in both regimes, and what you take home each month.",
        form=form,
        script="t/struct-optimiser.js",
        scripts=["t/struct-common.js"],
        example={"ctc": "3000000", "regime": "new", "city": "metro"},
        next=[("in-hand-salary-calculator", "Your in-hand salary"), ("employer-nps-calculator", "Employer NPS contribution"), ("old-vs-new", "Old regime or new?")],
        related=["employer-nps-contribution", "meal-vouchers", "gifts-from-your-employer", "phone-and-internet-bills",
                 "hra-exemption", "leave-travel-allowance", "car-from-your-employer", "standard-deduction",
                 "remote-area-allowance", "running-allowance-for-transport-staff", "helper-allowance",
                 "academic-and-research-allowance"],
        sections=[
            ("How this differs from the salary simulator", f"<p>The {ui.tool('salary-simulator', 'salary simulator')} shows "
             "the most you could cut your tax, step by step, from the salary you have, and includes things you pay for yourself, "
             "such as 80C investments and health insurance. This page is narrower and more practical. It writes the "
             "pay structure itself in rupees, row by row, so you can ask HR for it when you negotiate an offer or at the start of "
             "the year. It only moves pay between forms; it never asks for money from your pocket, apart from the "
             "old-regime deductions you tell it you already claim.</p>"),
            ("How it builds the structure", ui.steps([
                ("Fixes what the employer fixes", "Basic pay at the share of CTC you set, and the employer’s PF at 12% of basic, "
                 "or of the ₹25,000 monthly wage ceiling if that is lower. Gratuity and insurance inside CTC are set aside."),
                ("Adds each tax-free form in turn", "Free ones first: HRA (old regime), meal cards, phone and internet bills, "
                 "gift vouchers, books, LTA and a car lease. Employer NPS goes last because it locks money until 60."),
                ("Keeps a row only if it cuts your tax", "Each row is tried against the tax left after the rows above it. "
                 "If your tax is already nil, or the row would add tax, it is left out and the reason is shown."),
                ("Sizes employer NPS to what helps", "The smallest contribution that gives the full tax saving, up to 14% of "
                 "basic in the new regime and 10% in the old, and within the ₹7.5 lakh yearly limit on employer PF, NPS and "
                 "superannuation together. Tick the box to use the whole limit anyway."),
                ("Puts the rest in special allowance", "Whatever CTC is left is fully taxable pay, as in any structure."),
            ])),
            ("The limits it uses", limits + "<p class=\"small\">Sources are listed at the foot of the page. Your employer’s policy "
             "decides which of these it offers.</p>"),
            ("A worked example", "<p>CTC ₹30 lakh, a big city, new regime, basic at half of CTC (₹15 lakh), employer PF on the "
             "wage ceiling (₹36,000). The usual structure leaves ₹29,64,000 of taxable salary, so after the ₹75,000 standard "
             "deduction the income is ₹28,89,000 and the tax is ₹4,64,568.</p>"
             "<p>Meal cards for 22 meals a month are ₹52,800 and gift vouchers ₹14,999. Employer NPS at 14% of basic is "
             "₹2,10,000, well inside the ₹7.5 lakh limit. Taxable income falls to ₹26,11,201 and the tax to ₹3,77,895: "
             "a saving of ₹86,673 a year. NPS is the biggest part, and that money is yours, but locked until 60.</p>"),
            ("Mistakes to avoid", ui.bullets([
                "<b>Counting NPS as spending money.</b> It saves tax, but your take-home falls by the amount that goes into it. "
                "The tool shows both figures.",
                "<b>Moving pay into vouchers you will not use.</b> Meal cards and reimbursements help only if you would "
                "spend that money anyway. Unclaimed bills are lost pay.",
                "<b>Asking for HRA in the new regime.</b> It is fully taxed there, so it earns nothing.",
                "<b>Forgetting the regime choice.</b> Salaried people choose each year; your employer deducts tax by your "
                "declaration, and you can switch again when you file.",
                "<b>Ignoring the cap.</b> Employer PF, NPS and superannuation above ₹7.5 lakh a year are taxed as a perk."])),
            ("Questions", ui.faq([
                ("Can my employer refuse?", "Yes. Meal cards, reimbursements and NPS are flexible-pay options some employers "
                 "do not run. Ask HR which ones exist, and whether you pick them at joining or once a year."),
                ("Why is the basic pay so high?", "Basic is the floor the labour codes set for “wages”, which drive PF and "
                 "gratuity. The tool uses the share you enter; a higher basic raises PF and gratuity and also the NPS you "
                 "can claim, but lowers allowances."),
                ("Why does the old regime structure have an LTA row?", "LTA is tax-free only in the old regime, for fares of "
                 "trips in India within the four-year block, with tickets. Enter fares only if you will travel."),
                ("Is the car lease worth it?", "Only if you want the car. You are taxed on a flat ₹5,000 or ₹7,000 a "
                 "month (plus ₹3,000 for a driver), not on the lease, so a big lease cuts taxable pay. A small one can add tax; "
                 "then the tool leaves it out."),
                ("Where do I check my own salary slab?", f"Try the {ui.tool('income-tax-slab-calculator', 'slab calculator')} or "
                 f"{ui.tool('old-vs-new', 'old vs new regime')}."),
            ])),
        ],
        sources=[RULES_PDF, RULE15, RULE279, SEC124, ACT_PDF, EPF_PIB],
        verified=VERIFIED,
        assume="Assumes a private-sector employee under 60, resident, with salary as the only income, and a usual structure "
               "with no vouchers, NPS or reimbursements. It models the full year at today’s rules.",
    )


FORM122 = ("Form 122, the declaration of your other employer’s pay and tax (formerly Forms 12B and 12BAA) (PDF)",
           "https://www.incometaxindia.gov.in/documents/d/guest/fn-122")
FORM122_FAQ = ("Form 122: questions and answers on the Income Tax Department site (PDF)",
               "https://www.incometaxindia.gov.in/documents/d/guest/form-122-faqs")
EPAY = ("e-Pay Tax on the e-filing portal", "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/e-pay-tax")


# round-107, interest: Income-tax Act, 2025, section 423(1) (Gazette p. 443): "Where the return of income for any tax year is furnished
# after the due date ... the assessee shall be liable to pay simple interest", with no link to advance tax; sections 424(1) and 425(1)
# (pp. 445, 447) reach only one "liable to pay advance tax under section 404" (p. 432: "₹10000 or more"; 403(3): not at 60 or older).
def two_employers(ui):
    fld, seg, chk = ui.fld, ui.seg, ui.chk
    form = (
        # round-107 H28: "yes" hides the box for months still to come (t/struct-two.js). English on every language's page.
        '<div lang="en-IN">' + ui.fs("The year", seg("over", "Is tax year 2026-27 over?", [("no", "Not yet"), ("yes", "Yes, it is over")],
                                                      "It ends on 31 March 2027. After that, use the figures on your two Form 130s")) + "</div>"
        + ui.fs("Employer 1, the one you left",
              fld("sal1", "Salary you were paid", "Gross, for the months you worked there this tax year", "8,00,000")
              + fld("tds1", "TDS it deducted", "From the last payslip or the Form 130 it gave you"))
        + ui.fs("Employer 2, the one you joined",
                fld("sal2", "Salary for the year", "Gross. Include the months still to come until 31 March 2027", "8,00,000")
                + fld("tds2", "TDS it deducts", "So far, or for the whole year if you expect it to stay as it is")
                + fld("left", "Salary months still to come", "Used to spread any shortfall over the rest of the year", dec=True))
        + ui.fs("Your tax",
                seg("regime", "Regime", [("new", "New"), ("old", "Old")], p="regime")
                + fld("other", "Other income taxed at slab rates", "Interest, rent after the 30% deduction. Leave blank if none")
                + fld("exempt", "HRA, LTA and other tax-free pay", "Old regime only, for the whole year")
                + fld("ded", "Deductions you will claim", "Old regime only: 80C, 80D, home-loan interest, your own NPS"))
        + ui.opt("When you would pay, and your age",
                 ui.date("pay", "Day you would pay the shortfall", "Blank: 31 July 2027, the due date of your return")
                 + chk("senior", "I am 60 or older, resident, with no business income", "Such people pay no advance tax"))
    )
    return dict(
        slug="two-employers-tax-calculator",
        group="salary",
        order=40,
        name="Two employers tax calculator",
        blurb="Changed jobs this year? See your real tax on both salaries, the TDS that fell short and how to close the gap.",
        keywords=["changed job", "two employers", "form 122", "form 12b", "tds shortfall", "double standard deduction", "job change"],
        h1="Two employers in one year: your tax and the TDS shortfall",
        lede="Each employer works out TDS as if its salary were your only income, so together they take too little. Enter "
             "both salaries and the TDS to see your real tax, the shortfall, what to give your new employer and the "
             "interest if you wait.",
        form=form,
        script="t/struct-two.js",
        scripts=["t/struct-common.js", "t/itax-lib.js"],
        example={"sal1": "800000", "tds1": "0", "sal2": "800000", "tds2": "0", "regime": "new"},
        related=["standard-deduction", "advance-tax", "pay-self-assessment-tax-before-filing", "claim-what-your-employer-missed",
                 "transfer-epf-when-changing-jobs", "check-ais-and-form-26as"],
        sections=[
            ("Why the TDS falls short", "<p>Under the Income-tax Act, 2025, an employer deducts TDS on salary by estimating your tax "
             "for the year. With two employers in one year, each sees only its own pay. Each gives you the full standard "
             "deduction (₹75,000 in the new regime, ₹50,000 in the old), each puts the first slabs at nil, and the rebate "
             "that makes income up to ₹12 lakh tax-free can wipe out the whole tax on each pay alone. You can claim the standard "
             "deduction once, and the slabs and rebate apply to your total income, so the true tax is higher than the two "
             "TDS amounts together.</p>"),
            ("What to do", ui.steps([
                ("Give the new employer your old salary details", "Fill in Form 122 and give it to the new employer, with the old "
                 "employer’s TDS and Form 130 (the old Form 16). Form 122 replaced Form 12B under the Income-tax Rules, 2026. The new "
                 "employer then works out TDS on both salaries and deducts the gap in the months left. Do it early: fewer months "
                 "left means a bigger monthly deduction."),
                ("Or pay advance tax yourself", "If the tax due after TDS is ₹10,000 or more, pay it on the e-filing portal "
                 "through e-Pay Tax by the instalment dates: 15% by 15 June, 45% by 15 September, 75% by 15 December and 100% by 15 March."),
                ("Or pay before you file", "Pay what is left as self-assessment tax before you file, by 31 July 2027, to avoid "
                 "interest for filing late. Advance tax interest for the months before it still applies."),
                ("Claim everything when you file", "Add both employers’ TDS from Form 130, AIS and Form 26AS, and the standard "
                 "deduction once. Claims like HRA go to the new employer in Form 124, which replaced Form 12BB."),
            ])),
            ("The interest if you wait", "<p>Interest is 1% a month, and a part of a month counts as a whole month. It comes in three parts. "
             "<b>Section 234C (now 425)</b>: for each advance-tax instalment you missed, on the part that was due, for three months "
             "(one month for the last instalment). <b>Section 234B (now 424)</b>: if you have paid less than 90% of your tax by "
             "31 March, on the unpaid tax from 1 April until you pay. <b>Section 234A (now 423)</b>: on tax still unpaid after the "
             "return’s due date. The first two do not apply when the tax left after TDS is under ₹10,000, or to residents aged 60 or over "
             "with no business income. The third applies to anyone who files late with tax unpaid. The calculator shows what each payment date costs.</p>"),
            ("A worked example", "<p>You earn ₹8 lakh at each of two employers. Each takes the ₹75,000 standard deduction, finds "
             "income of ₹7.25 lakh, and the rebate makes its tax nil, so no TDS is deducted at all. Together it is ₹16 lakh: "
             "after one ₹75,000 deduction, ₹15.25 lakh. The slabs give ₹20,000 + ₹40,000 + ₹48,750 = ₹1,08,750, and 4% cess "
             "makes ₹1,13,100. TDS was nil, so the shortfall is ₹1,13,100. Paid on 31 July 2027 with nothing paid earlier, it "
             "attracts ₹5,706 under 234C and ₹4,524 under 234B: about ₹10,230 of interest.</p>"),
            ("Mistakes to avoid", ui.bullets([
                "<b>Assuming the new employer will sort it out.</b> It deducts on your pay with it only if you give it Form 122. "
                "Without it, it knows nothing of the old pay.",
                "<b>Claiming the standard deduction twice.</b> Both Forms 130 show it. In your return you claim it once, and "
                "the department’s processing will check.",
                "<b>Waiting for the return.</b> Interest runs from the instalment dates, long before you file.",
                "<b>Forgetting the months not yet paid.</b> Enter the new employer’s salary for the whole year, "
                "including months to come."])),
            ("Questions", ui.faq([
                ("Was Form 12B replaced?", "Yes. Under the Income-tax Rules, 2026, Form 122 does the work of Forms 12B and 12BAA: "
                 "you give your current employer the pay and TDS from the other employer, and any income or loss from other sources."),
                # round-107 H28
                ("The year is over and I have two Form 130s. What now?", "Choose “Yes, it is over” at the top and copy the salary and the TDS from each form. The page then shows the gap to pay "
                 "as self-assessment tax before you file, or the refund. It is too late for an employer to deduct it."),
                ("Do I have to give the old salary to the new employer?", "The law lets you choose, and it is not "
                 "compulsory, but without it the new employer deducts too little and you pay the gap with interest."),
                ("What if the old employer’s TDS was more than the tax?", "Then the extra comes back as a refund when you file."),
                ("Does the new regime help?", "It often does, as the rebate removes tax up to ₹12 lakh, but "
                 "the two-employer gap is largest there when each salary is small. Compare with "
                 f"{ui.tool('old-vs-new', 'the old vs new regime calculator')}."),
            ])),
        ],
        sources=[FORM122, FORM122_FAQ, ACT_PDF, EPAY,
                 ("Income Tax Department: Gazette notification 22 of 2026 on Form 122", "https://www.incometaxindia.gov.in/documents/d/guest/notification-22-2026-1")],
        verified=VERIFIED,
        assume="Assumes a resident, salary as the only main income, and one payment of the shortfall with nothing paid "
               "in advance. A part of a month counts as a month. Interest on a refund-due return is not shown.",
    )


def marginal(ui):
    fld, seg = ui.fld, ui.seg
    form = ui.fs(
        "Your income",
        fld("inc", "Amount", "Your taxable income, or your gross salary for the year (choose below)", "12,10,000")
        + seg("kind", "The amount is your", [("ti", "Taxable income"), ("sal", "Gross salary")],
              small="Salary: the standard deduction comes off first, ₹75,000 (new) or ₹50,000 (old)")
        + seg("regime", "Regime", [("new", "New"), ("old", "Old")], p="regime")
        + fld("ded", "Deductions to take off a salary", "Employer NPS in the new regime; 80C, 80D and the rest (now sections 123 to 154) in the old. "
              "Used only when you enter salary"))
    return dict(
        slug="marginal-relief-calculator",
        group="tax",
        also=["salary"],
        order=30,
        name="Marginal relief calculator",
        blurb="Just over ₹12 lakh, or over ₹50 lakh, ₹1 crore or ₹2 crore? See the tax without relief, the relief and what you pay.",
        keywords=["marginal relief", "87a", "12 lakh", "12.7 lakh", "surcharge relief", "rebate cliff", "50 lakh", "1 crore"],
        h1="Marginal relief calculator",
        lede="Marginal relief stops a small rise in income from costing you more tax than the rise itself. Enter your "
             "income to see whether it applies, how much it saves and where it runs out.",
        form=form,
        script="t/struct-marginal.js",
        scripts=["t/struct-common.js"],
        example={"inc": "1210000", "kind": "ti", "regime": "new"},
        related=["marginal-relief-12-lakh", "rebate-87a-new-regime", "rebate-87a-old-regime", "employer-nps-contribution",
                 "standard-deduction"],
        css=".struct-svg{width:100%;height:auto;margin-top:16px;display:block}"
            ".struct-svg text{font-size:11px;fill:var(--muted)}"
            ".struct-ax{stroke:var(--rule);stroke-width:1}"
            ".struct-l1{fill:none;stroke:var(--muted);stroke-width:2;stroke-dasharray:6 4}"
            ".struct-l2{fill:none;stroke:var(--ink);stroke-width:2.5}"
            ".struct-mk{stroke:var(--acc);stroke-width:2}"
            ".struct-key{display:flex;flex-wrap:wrap;gap:4px 18px;margin:6px 0 0;font-size:13px;color:var(--muted)}"
            ".struct-k1:before,.struct-k2:before{content:\"\";display:inline-block;width:22px;border-top:2px solid var(--ink);vertical-align:middle;margin-right:6px}"
            ".struct-k1:before{border-top-style:dashed;border-color:var(--muted)}",
        sections=[
            ("What marginal relief is", "<p>Above ₹12 lakh of taxable income the new-regime rebate stops. Without relief, "
             "₹1 more income would bring ₹62,400 of tax, because the rebate would vanish at once. Marginal relief caps the tax "
             "at the income above ₹12 lakh (plus cess), so you never pay more tax than the extra you earned. Surcharge works "
             "the same way: crossing ₹50 lakh, ₹1 crore, ₹2 crore (and ₹5 crore in the old regime) cannot cost more than the "
             "income above the line.</p>"),
            ("Where each band starts and ends", ui.table(
                ["Band (new regime)", "Starts above", "Relief runs out at"],
                [["Rebate", "₹12 lakh taxable income", "about ₹12,70,588"],
                 ["Surcharge 10%", "₹50 lakh", "about ₹51.6 lakh"],
                 ["Surcharge 15%", "₹1 crore", "about ₹1.02 crore"],
                 ["Surcharge 25%", "₹2 crore", "about ₹2.09 crore"]])
             + "<p>The old regime has the same three surcharge bands, a 37% surcharge above ₹5 crore with relief up to about "
             "₹5.3 crore, and a rebate of up to ₹12,500 for taxable income up to ₹5 lakh that has no relief at all. For salary, "
             "add the ₹75,000 standard deduction: ₹12.75 lakh of salary is ₹12 lakh of taxable income.</p>"),
            ("A worked example", "<p>Taxable income ₹12,10,000, new regime. The slabs give ₹61,500 (₹20,000 + ₹40,000 + 15% of ₹10,000), "
             "and with cess that is ₹63,960 if there were no relief. With relief the tax is the ₹10,000 above ₹12 lakh, "
             "which is ₹10,400 with cess. Relief: ₹53,560. At ₹12,70,588 the slab tax equals the excess and relief is nil.</p>"
             "<p>Above ₹50 lakh the same idea. At ₹50,50,000 the slabs give ₹10,95,000 and the 10% surcharge adds ₹1,09,500. "
             "The most you can pay is the ₹10,80,000 due at ₹50 lakh plus the ₹50,000 above it: ₹11,30,000, or ₹11,75,200 with cess. "
             "Relief: ₹74,500 before cess.</p>"),
            ("If you are in the zone", ui.bullets([
                "<b>Cut taxable income to the line.</b> Employer NPS (up to 14% of basic in the new regime, 10% in the old) "
                "comes off before tax. Ask HR; it is part of CTC and so needs the pay structure changed.",
                "<b>Use tax-free pay.</b> Meal cards, phone bills and gift vouchers lower taxable salary. "
                f"The {ui.tool('salary-structure-optimiser', 'salary structure optimiser')} sizes them.",
                "<b>Old regime:</b> 80C, 80D and home-loan interest also lower the figure.",
                "<b>Mind a bonus or hike.</b> A raise that takes you from ₹12 lakh to ₹12.4 lakh of taxable income "
                "leaves you almost nothing after tax: the extra ₹40,000 brings ₹41,600 of tax."])),
            ("Questions", ui.faq([
                ("Is there relief for the old regime’s ₹5 lakh rebate?", "No. At ₹5,00,001 the whole rebate is lost, "
                 "and tax on income above ₹2.5 lakh is due in full."),
                ("Does it apply to capital gains?", "In the new regime the rebate does not cover tax on gains at special rates; in the old regime it can cover short-term gains on listed shares, but not long-term gains. The "
                 "surcharge on gains and dividends is capped at 15%. Use the income tax calculator for a mix of income."),
                ("Does my employer apply it?", "Payroll software usually does. Check the tax in Form 130 against this page."),
            ])),
        ],
        sources=[ACT_PDF,
                 ("Income Tax Department: tax rates for individuals", "https://incometaxindia.gov.in/"), ("Finance Act, 2026 and Budget documents", "https://www.indiabudget.gov.in/")],
        verified=VERIFIED,
        assume="For a resident individual with income taxed at slab rates and under 60. The surcharge rates are 10%, 15%, "
               "25% and, in the old regime only, 37%.",
    )


def payslip(ui):
    fld, seg = ui.fld, ui.seg
    months = ["April", "May", "June", "July", "August", "September", "October", "November", "December", "January",
              "February", "March"]
    opts = [(f"{2026 if i < 9 else 2027}-{(4 + i - 1) % 12 + 1:02d}", f"{m[:3]} {2026 if i < 9 else 2027}")
            for i, m in enumerate(months)]
    states = [("", "Not sure")] + sorted(((k, v) for k, v in ui.C.STATES.items()), key=lambda x: x[1])
    form = (
        ui.fs("One month’s payslip",
              ui.sel("month", "Payslip month", opts, pick="2026-11")
              + fld("basic", "Basic pay (with DA)", "For the month", "50,000")
              + fld("hra", "HRA", "For the month")
              + fld("special", "Special allowance", "For the month")
              + fld("oth", "Other allowances", "Conveyance, LTA, bonus paid this month and the like")
              + fld("pf", "Employee PF", "Deducted this month")
              + fld("pt", "Professional tax", "Deducted this month")
              + fld("tds", "TDS", "Income tax deducted this month")
              + fld("odd", "Other deductions", "Loan, insurance, meal card and the like")
              + fld("net", "Net pay on the slip", "Optional: to check that the sum adds up"))
        + ui.fs("About you",
                seg("regime", "Regime HR uses", [("new", "New"), ("old", "Old")], p="regime")
                + seg("city", "Where you live", [("metro", "Big 8 city"), ("other", "Elsewhere")], "Big 8: Mumbai, Delhi, Kolkata, Chennai, Bengaluru, Hyderabad, Pune, Ahmedabad", p="city")
                + ui.sel("state", "Your state", states, "For professional tax", p="state")
                + fld("rent", "Rent you pay in a year", "Old regime: for the HRA check", p="rent"))
        + ui.opt("For the tax check",
                 fld("months", "Months of pay this tax year", "12 if you worked all year", dec=True, val="12")
                 + fld("bonus", "Bonus and other pay for the year", "Beyond the monthly pay on this slip")
                 + fld("ded", "Deductions you have told HR about", "For the year, besides your PF: 80C, 80D, home-loan interest. Old regime"))
    )
    pt_table = ui.table(
        ["State", "Usual professional tax a month", "At a monthly pay of"],
        [["Maharashtra", "₹200 (₹300 in February)", "₹25,000 or more"], ["Karnataka", "₹200 (₹300 in February)", "₹25,000 or more"],
         ["Gujarat", "₹200", "₹12,000 or more"], ["Telangana and Andhra Pradesh", "₹200", "Over ₹20,000"],
         ["Delhi, Haryana, Rajasthan, Uttar Pradesh", "None", "Any"]])
    return dict(
        slug="payslip-checker",
        group="salary",
        order=50,
        name="Payslip checker",
        blurb="Enter one month’s payslip to check PF, professional tax, TDS, HRA and net pay, with what to do about each flag.",
        keywords=["payslip", "salary slip", "pf 12%", "wage ceiling 25000", "professional tax", "tds check", "net pay", "hr"],
        h1="Payslip checker",
        lede="Type the lines from one month’s payslip. You get a list of what looks right and what to raise with HR: "
             "PF, professional tax, TDS, HRA and whether the net pay adds up. "
             f"Rather paste or scan it? The {ui.tool('salary-slip-decoder', 'salary slip decoder')} reads a payslip for you.",
        form=form,
        script="t/struct-payslip.js",
        scripts=["t/struct-common.js"],
        example={"month": "2026-11", "basic": "50000", "hra": "20000", "special": "30000", "pf": "3000", "pt": "200",
                 "tds": "9000", "net": "87800", "regime": "new", "state": "MH"},
        css=".struct-chk{list-style:none;margin:16px 0 0;padding:0;border-top:2px solid var(--ink)}"
            ".struct-chk li{display:grid;grid-template-columns:74px minmax(0,1fr);gap:4px 12px;padding:12px 0;border-bottom:1px solid var(--hair)}"
            ".struct-chk b{font-weight:600}.struct-chk p{margin:4px 0 0;font-size:14.5px}"
            ".struct-st{font-size:12.5px;font-weight:700;letter-spacing:.02em;text-transform:uppercase;padding-top:2px}"
            ".struct-ok .struct-st{color:var(--green)}.struct-flag .struct-st{color:var(--red)}"
            ".struct-check .struct-st{color:var(--accText)}.struct-skip .struct-st{color:var(--muted)}"
            ".struct-do i{font-style:normal;font-weight:600}",
        related=["employer-pf-contribution", "epf-and-vpf", "professional-tax-deduction", "hra-exemption",
                 "claim-what-your-employer-missed", "standard-deduction"],
        sections=[
            ("What it checks", ui.steps([
                ("Provident fund", "Your employee PF should be 12% of basic pay (with DA), or 12% of the wage ceiling when "
                 "your basic is above it. The ceiling was ₹15,000 a month and is ₹25,000 from 17 September 2026, so the "
                 "minimum for a basic above ₹25,000 is now ₹3,000, up from ₹1,800. September 2026 is a split month."),
                ("Professional tax", "Checked against the usual amount for the states below, and against the ₹2,500 a year limit "
                 "for every state."),
                ("TDS", "Your pay for the year is projected from this slip, tax is worked out for the regime you pick with "
                 "the rebate, standard deduction and cess, and one month’s share is compared with the TDS on the slip."),
                ("HRA", "In the old regime, whether your TDS looks as if the tax-free part of HRA has been counted."),
                ("Net pay", "Gross pay less PF, professional tax, TDS and other deductions should equal the net pay."),
            ])),
            ("Professional tax: what we checked", pt_table
             + "<p>These are the usual top-band amounts reported by several payroll guides; the state’s own schedule "
             "decides. West Bengal, Tamil Nadu, Kerala and other states have different bands or collect half-yearly, "
             "so for them only the yearly limit is checked. Professional tax is deducted from income in the old regime only.</p>"),
            ("A worked example", "<p>Basic ₹50,000, HRA ₹20,000 and special allowance ₹30,000 make gross pay of ₹1,00,000 a "
             "month. PF at the wage ceiling is 12% of ₹25,000, which is ₹3,000 (12% of full basic, ₹6,000, would also pass). "
             "Maharashtra’s professional tax is ₹200. With TDS of ₹9,000, net pay is ₹1,00,000 − ₹3,000 − ₹200 − ₹9,000 = ₹87,800, "
             "and the sum adds up.</p><p>For the year, ₹12 lakh less the ₹75,000 standard deduction is ₹11.25 lakh, under the ₹12 lakh "
             "rebate limit, so the projected tax in the new regime is nil and the ₹9,000 of TDS is marked “Check”: ask HR whether "
             "it is using the old regime or has not applied the rebate.</p>"),
            ("Mistakes to avoid", ui.bullets([
                "<b>Entering the annual figure.</b> Every line is for the one month on the slip, except the yearly fields.",
                "<b>Forgetting a one-off.</b> A bonus paid this month changes TDS that month; put it in other allowances "
                "and in the yearly bonus field too.",
                "<b>Reading a flag as an error.</b> A flag means ask. Payroll knows things this page doesn’t, such as perks "
                "and income from other sources.",
                "<b>Using the old ceiling.</b> The Cabinet approved a PF wage ceiling of ₹25,000 from 17 September 2026; use it for wages from that date and check with your employer or EPFO for how your payroll applies it."])),
            ("Questions", ui.faq([
                ("Did the PF wage ceiling really rise?", "Yes. The Labour Ministry notified ₹25,000 a month as the wage ceiling "
                 "from 17 September 2026, replacing ₹15,000, which had stood since 2014. It limits the wages on which the "
                 "12% contribution is compulsory; you and your employer can agree to more."),
                ("Why is my TDS different from this page?", "Payroll works from your declarations: investments, rent, "
                 "previous employer’s pay. It also spreads tax over the months left, not a flat twelfth. Bring the gap to HR."),
                ("What should I submit to HR?", "Rent details and receipts, investment and insurance proofs and "
                 "the home-loan certificate, in Form 124, which replaced Form 12BB. See "
                 f"{ui.tool('hra-calculator', 'the HRA calculator')} for the exemption."),
            ])),
        ],
        sources=[EPF_PIB, ("Ministry of Labour and Employment", "https://labour.gov.in/"),
                 ("Employees’ Provident Fund Organisation", "https://www.epfindia.gov.in/"), RULE279, ACT_PDF,
                 ("Constitution of India, article 276: the ₹2,500 limit on professional tax (India Code)", "https://www.indiacode.nic.in/")],
        verified=VERIFIED,
        assume="Assumes this slip is typical of the year, apart from any bonus you enter. It does not know your "
               "perks, other income or earlier employer’s pay.",
    )


def tools(ui):
    return [optimiser(ui), two_employers(ui), marginal(ui), payslip(ui)]
