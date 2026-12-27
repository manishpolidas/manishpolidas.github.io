"""Donations deduction calculator: donations to funds and charities (80G, now section 133), research donations (80GGA, now
135) and contributions to political parties (80GGC, now 137). Script: static/t/donation-calc.js.
Every rule is read from the Income-tax Act, 2025 as printed in the Gazette (sections 122, 133, 135, 137 and 202(2)),
checked 2026-12-22."""

VERIFIED = "2026-12-22"

ACT = ("Income-tax Act, 2025, sections 122, 133, 135, 137 and 202 (Income Tax Department, PDF)",
       "https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf")
RULES = ("Income-tax Rules, 2026: rule 190 (Forms 113 and 114) and rule 31 (Forms 15 and 16) (Income Tax Department, PDF)",
         "https://www.incometaxindia.gov.in/documents/d/guest/en-notified-it-rules-2026-20-03-2026-pdf")

TYPES = [
    ("full", "100%, no limit: PM CARES, PM’s National Relief Fund, National Defence Fund, a CM’s relief fund and the like"),
    ("half", "50%, within the 10% limit: a registered charity or NGO with 80G approval"),
    ("halfgov", "50%, within the 10% limit: Government or a local body for a charitable purpose, or a notified place of worship’s repair"),
    ("fullfp", "100%, within the 10% limit: family planning (Government or an approved body)"),
    ("drought", "50%, no limit: Prime Minister’s Drought Relief Fund"),
    ("research", "Approved scientific, social science or statistical research body (80GGA, section 135)"),
    ("party", "Registered political party or electoral trust (80GGC, section 137)"),
]
MODES = [("bank", "Bank transfer, cheque, card or UPI"), ("cash", "Cash"), ("kind", "In kind (goods, food, clothes)")]


def tools(ui):
    fld, sel, seg, chk = ui.fld, ui.sel, ui.seg, ui.chk
    row = (sel("ty_{i}", "Given to", TYPES, pick="half")
           + fld("am_{i}", "Amount", "What you gave between 1 April 2026 and 31 March 2027", "10,000")
           + sel("md_{i}", "How you paid", MODES, pick="bank"))
    form = (
        ui.fs("You and your income",
              seg("reg", "Regime you file under", [("old", "Old regime"), ("new", "New regime")], "The new regime allows none of these", p="regime")
              + fld("gti", "Gross total income", "All your income for the year at slab rates, after the standard deduction, before any deductions", "10,00,000")
              + fld("oded", "Your other deductions", "80C, 80D, 80CCD(1B), 80TTA and so on (now sections 123 to 154); not the donations below", "1,50,000")
              + fld("age", "Your age on 31 March 2027", "Sets the old-regime slabs for the tax saved", "40", p="age")
              + chk("biz", "Your income includes business or professional income", "Then research donations (80GGA) get nothing"))
        + ui.rep("d", "Your donations", row, label="Donation", add="Add another donation", most=30,
                 note="One row per payment. A cash payment over ₹2,000 to a charity, fund or research body gets nothing; any cash to a political party gets nothing.")
    )
    s = ui.brk
    return [dict(
        slug="donation-deduction-calculator",
        group="tax", also=["family"], order=36,
        name="Donations deduction calculator",
        title="Donations deduction calculator: 80G, 80GGA and 80GGC",
        desc="Donations deduction calculator: the deduction for gifts to charities, relief funds, research and "
             "political parties, and old-regime tax saved.",
        blurb="Donations to charities, PM CARES, research and political parties: the deduction after the 50%, 10% and cash rules, and the tax saved.",
        keywords=["80g", "80gga", "80ggc", "donation", "charity", "pm cares", "political party", "section 133", "section 135",
                  "section 137", "10% limit", "adjusted gross total income", "cash donation"],
        h1="Donations deduction calculator",
        lede="List what you gave this year. See how much each donation is worth as a deduction after the 50% rule, the 10% limit "
             "and the cash rule, what the limits cost you, and the tax it saves in the old regime.",
        form=form, script="t/donation-calc.js", rbar=True,
        example={"reg": "old", "gti": "1200000", "oded": "150000", "age": "40",
                 "ty_1": "full", "am_1": "25000", "md_1": "bank",
                 "ty_2": "half", "am_2": "1,50,000", "md_2": "bank",
                 "ty_3": "half", "am_3": "5000", "md_3": "cash"},
        empty="Add a donation and your income to see the deduction.",
        out_title="Your donations, tax year 2026-27",
        assume="Old regime, an individual, and all your income taxed at slab rates. It does not check that a charity or fund is "
               "approved, or that the charity has reported your gift under your PAN; your deduction depends on both.",
        related=["donations-80g", "relief-funds-80g", "political-donations-80ggc", "research-and-rural-development-80gga"],
        next=[("old-vs-new", "Old regime or new?"), ("deduction-checker", "Deductions you may be missing"),
              ("income-tax-calculator", "Your full tax"),
              ("trust-income-application-calculator", "Run a charitable trust? The 85% test", "en"),  # round-65 trust-income-application-calculator
              ("trust-registration-deadline-checker", "Trust registration and renewal deadlines", "en")],  # round-72 trust-registration-deadline-checker
        sections=[
            ("How this is worked out", ui.steps([
                ("Sort each donation", "Section 133 (the old 80G) gives the whole of a donation to the funds in its first list "
                 "(PM CARES, the PM’s National Relief Fund, the National Defence Fund, a Chief Minister’s relief fund, Swachh "
                 "Bharat Kosh and others) and half of a donation to the ones in its second list (registered charities, the "
                 "Government or a local body for a charitable purpose, the PM’s Drought Relief Fund, and a few more)."),
                ("Drop what can’t count", "Only money counts, not goods. A donation over ₹2,000 in cash gets nothing under section 133 "
                 "or 135; a political contribution gets nothing if paid in cash at all."),
                ("Take off research and party donations in full", "Section 135 (the old 80GGA, research bodies, only with no business "
                 "income) and section 137 (the old 80GGC, political parties and electoral trusts) have no percentage and no limit."),
                ("Apply the 10% limit", "For registered charities, the Government and local bodies (charitable use), housing and town "
                 "planning authorities, minority corporations, notified places of worship and family planning, the total given counts "
                 "only up to 10% of your adjusted gross total income: your gross total income less your other deductions, research and "
                 "party donations included. The rest is ignored."),
                ("Add up and test the tax", "Half of the 50% gifts that count, plus all of the 100% ones, is your deduction. The "
                 "calculator works out your old-regime tax with and without it."),
            ])),
            ("Which donations get what", ui.table(
                ["Given to", "Share deducted", "10% limit"],
                [["PM CARES, PM’s National Relief Fund, National Defence Fund, Chief Minister’s or Lieutenant Governor’s relief fund, "
                  "Swachh Bharat Kosh, Clean Ganga Fund (residents), National Children’s Fund, armed forces welfare funds and others in section 133(1)(a)", "100%", "No"],
                 ["The Government or an approved body for family planning", "100%", "Yes"],
                 ["Prime Minister’s Drought Relief Fund", "50%", "No"],
                 ["A registered charity or fund approved under section 354; the Government or a local body for a charitable "
                  "purpose; a housing or town planning authority; a notified minority corporation; repair of a notified temple, "
                  "mosque, gurudwara, church or other place", "50%", "Yes"],
                 ["An approved research association, university or institution (section 135), with no business income", "100%", "No"],
                 ["A political party registered under section 29A of the Representation of the People Act, or an electoral trust (section 137)", "100%", "No"]])),
            ("Things to check", ui.bullets([
                "Old regime only: section 202(2) leaves all of Chapter VIII out of the new regime except a few, and these are not among them. "
                "Compare the two in the " + ui.tool("old-vs-new", "old vs new regime calculator") + ".",
                "A charity’s donation counts only if the charity reports it under your PAN (Form 113, with a Form 114 certificate to you; for gifts of 2025-26 and earlier, Forms 10BD and 10BE). "
                "Research donations work the same way (Forms 15 and 16). Ask for the certificate by 31 May.",
                "Where 100% and 50% donations both fall under the 10% limit and it binds, the Act does not say which uses the limit first. "
                "This calculator lets the 100% (family planning) gifts use it first, as the return forms under the old law did; check before relying on it.",
                "The Act defines adjusted gross total income as gross total income less income on which no tax is payable and your other "
                "deductions. Under the old law, long-term capital gains and some short-term gains were also taken off; section 133(7) as printed "
                "does not say so. If you have capital gains, ask a chartered accountant.",
                "The ₹2,000 cash rule is per donation. Splitting one gift into several cash payments to stay under it may not hold up.",
                "Your total deductions can’t be more than your gross total income (section 122(2)).",
                "Giving through your employer’s payroll? It is usually already in your Form 130 (the old Form 16); don’t claim it twice.",
                "Guides: " + s("donations-80g") + ", " + s("relief-funds-80g") + ", " + s("political-donations-80ggc") + " and "
                + s("research-and-rural-development-80gga") + ".",
            ])),
            ("Questions", ui.faq([
                ("Is the 10% limit on what I give or on what I deduct?",
                 "On what you give. Section 133(2) ignores the part of the donations above 10% of your adjusted gross total income; the 50% "
                 "is then taken on what is left. Give ₹2 lakh to a charity with an adjusted income of ₹8.5 lakh: ₹85,000 counts, and your "
                 "deduction is ₹42,500."),
                ("I gave ₹2,000 in cash. Does it count?",
                 "Yes for a charity or fund: the rule bites on a donation over ₹2,000. Not for a political party, where any cash is refused."),
                ("Do donations save tax in the new regime?",
                 "No. None of these deductions is allowed in the new regime."),
                ("What about the Jawaharlal Nehru Memorial Fund and the Rajiv Gandhi Foundation?",
                 "They had their own lines in the old 80G. Section 133 of the 2025 Act does not name them. A gift to one may still count "
                 "as a gift to a registered charity, at 50% within the limit, if it holds that approval; check its receipt."),
            ])),
        ],
        sources=[ACT, RULES], verified=VERIFIED,
    )]
