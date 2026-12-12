"""Professional tax planning, part 3: family moves and a three-year view, for salaried people.

Limits come from this site's own data (data/health_family.py, data/savings.py) and tax.js (TB.tax.L): 80D ₹25,000 or ₹50,000
for a senior, the ₹5,000 preventive check-up inside it, 80CCD(1B) ₹50,000, 80C ₹1.5 lakh, home-loan interest ₹2 lakh.
Scripts: static/t/pro-family.js (the sums, TB.pro.family) and static/t/pro-family-page.js (the form and the report)."""

VERIFIED = "2026-12-12"

def steps(base):
    return ('<nav class="pro-steps" aria-label="Professional tax planning"><b>Professional tax planning:</b> '
            f'<a href="{base}pro-salary-restructuring/">1 Restructure salary</a> · '
            f'<a href="{base}pro-monthly-tax-plan/">2 Month by month</a> · '
            f'<a href="{base}pro-family-multi-year-plan/" aria-current="page">3 Family and 3 years</a> · '
            f'<a href="{base}professional-tax-planning/">4 Your full report</a></nav>')


CSS = ("@media print{.pro-steps,.pro-strip{display:none}}.pro-steps{margin:0 0 1rem;padding:.5rem .8rem;border:1px solid var(--rule);background:var(--face);line-height:1.8}"
       ".pro-steps a{margin:0 .15rem}.pro-steps a[aria-current]{font-weight:700;text-decoration:none;color:var(--ink)}"
       ".pf-mv{border-left:4px solid var(--rule);padding:.5rem .8rem;margin:.6rem 0;background:var(--face)}"
       ".pf-mv h4{margin:0 0 .2rem}.pf-mv p{margin:.25rem 0}.pf-mv .pf-s{font-weight:700}"
       ".pf-mv details{margin:.3rem 0}.pf-mv ul{margin:.2rem 0 .2rem 1.2rem}"
       ".pf-n{color:var(--muted)}")


def tools(ui):
    fld, seg, chk, fs, opt = ui.fld, ui.seg, ui.chk, ui.fs, ui.opt
    form = (
        steps(ui.BASE)
        + fs("Your pay, a year",
             fld("ctc", "Yearly pay package (CTC)", "Everything in the offer, bonus included", "30,00,000", p="salary")
             + fld("basic", "Basic pay with DA", "For the HRA and employer NPS limits", "0", p="basic")
             + fld("hra", "HRA you receive", "", "0", p="hra")
             + fld("epfEr", "Employer PF", "Part of the package, not paid to you", "0")
             + fld("enps", "Employer NPS", "Part of the package, not paid to you", "0")
             + fld("gratuity", "Gratuity in the package", "Not paid out while you work", "0")
             + fld("epf", "Your own PF and VPF", "", "0", p="epf"),
             "Gross pay used for tax = CTC less employer PF, employer NPS above its limit stays taxable, and gratuity.")
        + fs("Rent and where you live",
             fld("rent", "Rent paid a year", "", "0", p="rent")
             + seg("city", "City", [("metro", "8 big cities"), ("other", "Elsewhere")], p="city")
             + chk("famParHome", "I live in a home my parent owns and do not claim HRA on it yet",
                   "Rent paid to a parent by bank transfer can count, if the parent shows it as income")
             + fld("famRentMonths", "Months of rent still to pay to your parents this year", "1 to 12; blank means all 12", "12", dec=True))
        + fs("You",
             fld("age", "Your age", "Years", "35", p="age")
             + seg("regime", "Regime you use now", [("best", "Cheaper"), ("new", "New"), ("old", "Old")], p="regime")
             + fld("d80self", "Health premium: you, spouse and children", "Paid in the year", "0")
             + fld("d80par", "Health premium: your parents", "Paid in the year", "0")
             + chk("parSenior", "A parent is 60 or older")
             + fld("c80", "Other 80C", "PPF, ELSS, life insurance, tuition; not your PF", "0")
             + fld("nps1b", "Your own NPS (80CCD(1B))", "Up to ₹50,000", "0")
             + fld("homeInt", "Home-loan interest a year: your share", "Home you live in. Only the part you claim", "0", p="home")
             + fld("homePrin", "Home-loan principal a year: your share", "Only the part you claim", "0", p="prin")
             + chk("homeJoint", "The home loan is in joint names with my spouse")
             + fld("famLoanInt", "Whole loan: interest a year, both names", "Needed only to find the best split between you and your spouse", "0")
             + fld("famLoanPrin", "Whole loan: principal a year, both names", "Blank: no split is tried", "0"))
        + fs("Spouse and parents",
             seg("famMarried", "Married?", [("no", "No"), ("yes", "Yes")])
             + fld("spouseIncome", "Spouse’s salary a year", "Blank or 0 if they have no income", "0")
             + fld("spouseAge", "Spouse’s age", "", "33")
             + fld("famSpBasic", "Spouse’s basic pay with DA", "For their HRA; blank if no HRA", "0")
             + fld("famSpHra", "Spouse’s HRA a year", "", "0")
             + fld("famSpRent", "Rent your spouse pays a year", "Only if your spouse pays rent and claims HRA", "0")
             + fld("famSpC80", "80C your spouse already uses", "Their own PF and investments", "0")
             + fld("parentsIncome", "Your parents’ income a year", "Pension, interest and the like, taxed at slab rates", "0"))
        + fs("Three years ahead",
             fld("payRise", "Expected pay rise a year, %", "Used for the next two years", "8", dec=True),
             "The later years assume today’s slabs, limits and rebate. Budgets change them.")
    )
    srcs = [
        ("Income-tax Act, 2025, section 126 and the other deduction sections (Income Tax Department, PDF)",
         "https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf"),
        ("FAQs on clubbing of income under section 99 (Income Tax Department)", "https://www.incometaxindia.gov.in/documents/d/guest/faqs-on-clubbing-of-income"),
        ("Deductions for salaried individuals (e-filing portal)", "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-1"),
    ]
    return [dict(
        slug="pro-family-multi-year-plan",
        group="salary",
        order=46,
        name="Family and 3-year tax plan",
        title="Family and 3-year tax plan for salaried people",
        desc="Cut your household's tax with health cover, rent to parents, a joint loan split and spouse NPS, then see this year and the next two under both regimes.",
        blurb="Household moves with your spouse and parents, ranked by rupees saved, and your tax under both regimes for the next three years.",
        keywords=["family tax planning", "spouse nps", "rent to parents", "joint home loan", "80d parents", "three year tax plan", "regime flip", "clubbing",
                  "household tax", "salaried"],
        h1="Family and 3-year tax plan",
        lede="Step 3 of 4 in professional tax planning. Enter your pay, your spouse’s pay and your parents’ income. You get the household’s tax today and "
             "with each family move, ranked by rupees saved, then this year and the next two under both regimes.",
        form=form,
        script="t/pro-family-page.js",
        scripts=("t/struct-common.js", "t/pro-common.js", "t/pro-family.js"),
        css=CSS,
        example={"ctc": "3000000", "basic": "1200000", "hra": "480000", "epfEr": "144000", "epf": "144000", "rent": "420000", "city": "metro",
                 "age": "36", "d80self": "10000", "d80par": "0", "parSenior": True, "c80": "20000", "homeInt": "300000", "homePrin": "120000",
                 "homeJoint": True, "famMarried": "yes", "spouseIncome": "1400000", "spouseAge": "34", "parentsIncome": "150000", "payRise": "8"},
        layout="stack",
        out_title="Your household plan",
        empty="Enter your pay to see your plan.",
        sections=[
            ("How to read it", "<p>The household is you, your spouse and, for the rent move only, your parents. Each person is taxed in whichever regime costs "
             "them less. A move’s saving is the household’s tax before it less the tax after it, with nothing else changed. Moves overlap, so the "
             "savings in the list do not always add up to the total; the total is worked with every useful move switched on together. "
             "Most moves work only in the old regime, so each is worth something only when the old regime is the cheaper one for that person.</p>"),
            ("The rules this page uses", ui.bullets([
                "<b>80D (now 126).</b> Up to ₹25,000 for you, your spouse and children, and a separate ₹25,000 for parents; ₹50,000 where the person is 60 or older. "
                "₹5,000 of a preventive check-up sits inside the limit. Old regime. <i>Status: from this site’s health-insurance pages, checked 2026-12-08.</i>",
                "<b>Rent to parents.</b> HRA is the least of the HRA received, rent less 10% of basic pay, and 50% (8 big cities) or 40% of basic pay. "
                "Your parent adds the rent, less a 30% deduction, to their income. <i>Status: from this site’s rent-to-parents page; the 30% deduction is taken without municipal tax.</i>",
                "<b>Joint home loan.</b> Each co-owner can claim interest up to ₹2 lakh on a home they live in and principal within their own ₹1.5 lakh 80C. "
                "<i>Status: from this site’s home-loan page; ownership shares and who repays decide the split.</i>",
                "<b>Spouse NPS.</b> Up to ₹50,000 under 80CCD(1B) on top of 80C, old regime only. <i>Status: from this site’s NPS page.</i>",
                "<b>Clubbing.</b> Income on money you give your spouse is taxed as yours (section 99, old 64). Their own money, a genuine loan at interest, "
                "and income on reinvested income are theirs. <i>Status: from this site’s clubbing page; confirm the details with a chartered accountant.</i>",
            ])),
            ("Questions", ui.faq([
                ("Is my data sent anywhere?", "No. The sums run in your browser. The figures are kept in this browser only, so the other planning pages can reuse them."),
                ("Why is a move worth nothing?", "Because the new regime is cheaper for that person, or because they already use the limit. Both are shown."),
            ])),
        ],
        sources=srcs,
        verified=VERIFIED,
        assume="Information, not advice. A planning aid based on what you type and on this site’s own data. Later years assume today’s slabs and limits. "
               "Check each figure with the Income Tax Department’s portal and see a chartered accountant before you act.",
    )]
