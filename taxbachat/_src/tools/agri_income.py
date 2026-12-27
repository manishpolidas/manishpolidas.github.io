"""Agricultural income: tax-free, but above ₹5,000 it is added in to set the rate on your other income
(partial integration, Finance Act 2026 section 3(2)). Both regimes. Script: static/t/agri-income.js. See _src/TOOLS.md."""

VERIFIED = "2026-12-22"

FA26 = ("Finance Act, 2026, section 3(2): net agricultural income and the rate of tax, tax year 2026-27 (Gazette)",
        "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
ACT = ("Income-tax Act, 2025: section 2(5) (meaning of agricultural income), section 11 and Schedule II, serial 1 (Gazette)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
ITD = ("Income Tax Department", "https://incometaxindia.gov.in/")

QUOTE = ("“Where an assessee as specified in column B of the Table below, has, in the tax year, any net agricultural income "
         "exceeding ₹ 5000, in addition to the total income, and the total income exceeds the maximum amount not chargeable to "
         "income-tax as specified in column C of the said Table, in respect of the said assessee, the net agricultural income shall "
         "be taken into account only for the purpose of charging income-tax in respect of the total income.”")


def tools(ui):
    fld, seg, fs = ui.fld, ui.seg, ui.fs
    form = (
        fs("Your income other than farming",
           fld("salary", "Salary for the year", "Gross, before tax. The standard deduction comes off by itself.", "0", p="salary")
           + fld("other", "Other income taxed at slab rates", "Interest, rent after the 30% deduction, business or professional profit, "
                 "the taxed share of tea, coffee or rubber income", "0")
           + fld("ded", "Deductions in the old regime", "80C, 80D and the rest (now sections 123 to 154). Used only for the old regime.", "0"))
        + fs("Your farm income",
             fld("agri", "Net agricultural income for the year", "What you earned from farming land in India after farming costs: crop sales, "
                 "farmland rent, the tax-free share of tea, coffee or rubber income", "3,00,000"))
        + fs("About you",
             fld("age", "Your age on 31 March 2027", "", "30", p="age")
             + seg("res", "Where you live for tax", [("res", "Resident"), ("nr", "Non-resident")], p="res")
             + seg("regime", "Regime you’ll use", [("new", "New"), ("old", "Old")], p="regime",
                   small="Both are shown; this picks the headline."))
    )
    worked = ui.table(
        ["Step", "How", "Amount"],
        [["Other income (total income)", "Taxable income after deductions, old regime", "₹8,00,000"],
         ["Farm income", "Net agricultural income", "₹3,00,000"],
         ["Tax on ₹11,00,000", "₹1,12,500 + 30% of ₹1,00,000", "₹1,42,500"],
         ["Tax on ₹5,50,000", "Farm income + ₹2,50,000 basic exemption: ₹12,500 + 20% of ₹50,000", "₹22,500"],
         ["Tax on your other income", "₹1,42,500 − ₹22,500", "₹1,20,000"],
         ["With 4% cess", "₹1,20,000 × 1.04", "₹1,24,800"],
         ["Without farm income", "Tax on ₹8,00,000 = ₹72,500, with cess", "₹75,400"],
         ["Extra tax", "₹1,24,800 − ₹75,400", "₹49,400"]])
    return [dict(
        slug="agricultural-income-tax-calculator",
        group="tax", also=["family"], order=62,
        name="Agricultural income: how it changes your tax",
        blurb="Farm income is tax-free, but above ₹5,000 it can raise the rate on your other income. See the extra tax in both regimes.",
        keywords=["agricultural income", "farm income", "partial integration", "kheti", "krishi", "farmer income tax", "10(1)",
                  "agricultural income tax", "rate purpose", "tea coffee rubber", "schedule ii"],
        h1="Agricultural income: how it changes your tax",
        lede="Income from farming land in India is tax-free, but above ₹5,000 it is added to your other income to set the rate of tax "
             "on that other income. Enter both to see your tax with and without it, in each regime.",
        form=form,
        script="t/agri-income.js",
        example={"other": "800000", "agri": "300000", "age": "40", "res": "res", "regime": "old"},
        empty="Enter your other income and your farm income to see the tax.",
        out_title="Tax year 2026-27",
        related=["agricultural-income", "tea-coffee-and-rubber-growers", "tea-coffee-and-rubber-development-account",
                 "rural-agricultural-land"],
        who=["farmer"],
        assume="Tax year 2026-27. Your other income is all taxed at slab rates; capital gains at special rates, crypto and lottery "
               "winnings are left out. Farm income is entered after its own costs. Tax is rounded to the rupee.",
        sections=[
            ("How partial integration works", ui.steps([
                ("Check whether it applies", "Only when your net agricultural income is more than ₹5,000 and your other (total) income is "
                 "above the amount not taxed: ₹4 lakh in the new regime; in the old regime ₹2.5 lakh, or ₹3 lakh for a resident aged 60 to "
                 "79 and ₹5 lakh at 80 or more. Otherwise your farm income makes no difference."),
                ("Add it in", "Work out the tax on your other income plus your farm income, as if it were all taxable."),
                ("Take it out again", "Work out the tax on your farm income plus the amount not taxed, and subtract it. What is left is the tax "
                 "on your other income. The farm income itself is never taxed; it only pushes your other income into higher slabs."),
                ("Then the usual steps", "The rebate (section 156, old 87A), surcharge with marginal relief, and 4% cess are applied to that "
                 "figure, on the basis of your other income alone."),
            ])),
            ("What the law says", ui.bullets([
                "Agricultural income is listed as income not included in total income: Income-tax Act, 2025, Schedule II, serial 1 "
                "(section 11), with the meaning in section 2(5). Under the 1961 Act this was sections 10(1) and 2(1A).",
                "The rate rule is in the yearly Finance Act. For tax year 2026-27, Finance Act, 2026, section 3(2)(a): " + ui.E(QUOTE),
                "Section 3(2)(b) gives the sum: tax on (total income + net agricultural income), less tax on (net agricultural income + "
                "the amount in column C). Column C is ₹2,50,000 for most individuals, ₹3,00,000 for a resident aged 60 to 79, ₹5,00,000 "
                "for a resident aged 80 or more, and ₹4,00,000 for anyone taxed under section 202 (the new regime).",
                "The new regime integrates the same way: section 3(2)(b) works out both amounts “at the rates specified in the said "
                "Paragraph A or section 202”, the only difference being the ₹4,00,000 in column C.",
            ])),
            ("A worked example", "<p>Old regime, age 40, taxable income of ₹8,00,000 and farm income of ₹3,00,000.</p>" + worked
             + "<p>In the new regime the same person pays nothing either way: the tax works out to ₹35,000 and the rebate covers it.</p>"),
            ("Tea, coffee and rubber", "<p>If you grow and process your own tea, coffee or rubber, only part of the income is business "
             "income and the rest is agricultural. Split it first, as " + ui.brk("tea-coffee-and-rubber-growers") + " explains: put the "
             "business share in “Other income” and the rest in “Net agricultural income”. Deposits in a "
             + ui.brk("tea-coffee-and-rubber-development-account") + " can reduce the business share in the old regime. Selling farmland "
             "is a separate question: see " + ui.brk("rural-agricultural-land") + ".</p>"),
            ("Questions", ui.faq([
                ("Is agricultural income taxed?", "No. It is not part of your total income. Above ₹5,000 it is used only to set the rate "
                 "on your other income."),
                ("I only have farm income. Do I pay tax?", "No. Integration applies only when your other income is above the amount not "
                 "taxed, so with no other income there is nothing to tax."),
                ("Does the rebate still make me tax-free up to ₹12 lakh?", "The rebate is on the tax worked out after integration and is "
                 "capped at ₹60,000 in the new regime (₹12,500 in the old, up to ₹5 lakh). With large farm income the tax can be more "
                 "than that, so some tax is left. Section 156 takes the rebate off the tax worked out this way, before surcharge and "
                 "cess. Above ₹50 lakh of other income, have a chartered accountant check the marginal relief."),
                ("Which return form do I use?", "Up to ₹5,000 of agricultural income can go in ITR-1 or ITR-4; above that, ITR-2 or ITR-3. "
                 "Check the forms for the year on the e-filing portal."),
                ("Is my data sent anywhere?", "No. The sums run in your browser; nothing is uploaded."),
            ])),
        ],
        next=[("income-tax-calculator", "Income tax calculator"), ("advance-tax-calculator", "Advance tax calculator"),
              ("development-deposit-deduction-calculator", "Tea, coffee or rubber deposit with NABARD: the deduction", "en")],  # round-72 development-deposit-deduction-calculator
        sources=[FA26, ACT, ITD],
        verified=VERIFIED,
    )]
