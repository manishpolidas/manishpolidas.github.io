"""Household perks perquisite calculator (round 71, English only): household staff, gas, electricity and water, club
bills and a credit card paid by your employer. The taxable value of each under rule 15 of the Income-tax Rules, 2026,
less what you pay, with the business-use and other exclusions; the total and the extra tax through TB.tax.compute.
Script: static/t/household-perks.js. Tests: tests/household_perks.json. CSS prefix: hp-.

Read on 27 December 2026:
  - Income-tax Act, 2025, Gazette text (egazette 265620), section 17(1) (page 38): "perquisite" includes "(c) the value
    of any benefit or amenity granted or provided free of cost or at concessional rate ... (i) by a company to an
    employee, who is a director thereof or who has a substantial interest in the company; (ii) by any employer ...
    whose income under the head “Salaries” by way of monetary payment ... exceeds such amount as may be prescribed";
    "(e) the value of any other benefit or amenity, as may be prescribed"; "(f) any sum paid by the employer in
    respect of any obligation which, but for such payment, would have been payable by the assessee".
    Section 2(79) (page 18): substantial interest is shares "carrying not less than 20% of the voting power".
    Finance Act 2026 does not amend section 17 (searched fa26/fact_plain.txt).
  - Income-tax Rules, 2026 (G.S.R. 198(E)): rule 17: "For the purposes of section 17(1)(c)(ii), the prescribed income
    under the head “Salaries” shall be ₹ 400000."
    Rule 15(4), Table III: serial 1, "Services of a sweeper, a gardener, a watchman or a personal attendant": "The
    total amount of salary paid or payable by the employer ... as reduced by any amount paid by the employee";
    serial 2(a), gas, electric energy or water bought from an outside agency: "The amount paid by the employer to
    the agency ... as reduced by any amount paid by the employee"; 2(b), from the employer's own resources: "the
    manufacturing cost per unit incurred by the employer, as reduced by any amount paid by the employee".
    Rule 15(5)(a), Table IV ("section 17(1)(e)"): serial 5, credit card expenses including membership and annual
    fees, less what is recovered; "no value ... where expenses are incurred wholly and exclusively for official
    purposes and the conditions specified in sub-rule (5)(b) are fulfilled"; serial 6, club expenditure incurred or
    reimbursed, less what is recovered; (bb) corporate membership: "shall not include the initial fee paid for
    acquiring such corporate membership"; (cc) not where "wholly and exclusively for business purposes" with the
    (5)(b) conditions, and "use of health club, sports and similar facilities are provided uniformly to all
    employees". Rule 15(5)(b): the employer keeps complete details (date and nature) and certifies the expense was
    wholly and exclusively for official duties.
Not settled by the text, so hedged on the page: rule 15(4) does not name the clause of section 17(1) its Table III
values; this page treats it as section 17(1)(c), so for staff and utilities in the employer's name it asks whether
you are a director, hold 20%, or earn over the rule 17 amount. Staff or bills in your own name, paid by the employer,
are treated as your obligation under section 17(1)(f), taxed for anyone. Rule 15(5)(a)(cc) joins the business-use and
health-club tests with "and"; the page takes a health club or sports facility given to all employees alike as nil
and says so."""

SLUG = "household-perks-perquisite-calculator"
VERIFIED = "2026-12-27"

# Rule 17: monetary salary above which section 17(1)(c)(ii) applies.
RULE = dict(specSal=400000)

ACT = ("Income-tax Act, 2025 (Gazette of India, Extraordinary, Part II, Section 1): section 17(1)(c), (e) and (f), "
       "perquisites (Gazette page 38); section 2(79), substantial interest (page 18) (e-Gazette)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026 (G.S.R. 198(E), 20 March 2026): rule 15(4), Table III, serials 1 and 2; rule 15(5), "
         "Table IV, serials 5 and 6, and clause (b); rule 17 (Income Tax Department)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")

CSS = ".hp-l{margin:6px 0 0;padding-inline-start:20px}.hp-l li{margin:4px 0}"


def tools(ui):
    fs, fld, seg, chk = ui.fs, ui.fld, ui.seg, ui.chk
    who = [("emp", "My employer"), ("me", "I do; my employer pays or repays me")]
    form = (
        fs("You",
           seg("regime", "Your regime", [("new", "New"), ("old", "Old")], p="regime")
           + fld("salary", "Gross salary in money a year, without these perks", "To work out the extra tax, and the "
                 "₹4 lakh test for staff and utilities", "15,00,000", p="salary")
           + chk("dir", "I am a director of my employer company, or hold shares with 20% or more of its votes"))
        + fs("Household staff",
             fld("staff", "Salary your employer pays a sweeper, gardener, watchman or personal attendant for you",
                 "For the year, all of them together")
             + fld("staffr", "What you pay towards it", "Paid by you or cut from your pay")
             + seg("staffw", "Who employs them", who))
        + fs("Gas, electricity and water at home",
             fld("util", "What your employer pays for them, a year",
                 "For supply from your employer's own plant: its cost to make each unit × the units you used")
             + fld("utilr", "What you pay towards them")
             + seg("utilw", "Whose name the connection is in", [("emp", "My employer's"), ("me", "Mine; my employer pays or repays")]))
        + fs("Club",
             fld("club", "Club bills your employer pays or repays, a year", "Fees, subscriptions and spends")
             + fld("clubfee", "Of that, the initial fee for a corporate membership", "Your employer's one-time entry fee")
             + fld("clubbiz", "Of that, spent wholly for business", "Only with details kept and your employer's certificate")
             + fld("clubr", "What you pay towards it")
             + chk("hclub", "It is a health club or sports facility my employer gives every employee alike"))
        + fs("Credit card",
             fld("card", "Spends and fees on a card your employer provides or pays, a year", "Add-on cards too")
             + fld("cardbiz", "Of that, wholly for official work", "Only with details kept and your employer's certificate")
             + fld("cardr", "What you pay towards it")))
    return [dict(
        slug=SLUG,
        group="salary", order=32,
        name="Household perks perquisite calculator",
        title=f"Household perks perquisite calculator: staff, utilities, club, card, FY {ui.TAX_YEAR}",
        blurb="Employer pays your gardener, electricity, club or credit card bills? See the taxable perquisite of "
              "each under rule 15 and the extra tax.",
        keywords=["gardener perquisite", "servant perquisite", "electricity perquisite", "gas water perquisite",
                  "club membership perquisite", "credit card perquisite", "rule 15", "table iii", "table iv",
                  "section 17(1)(c)", "specified employee", "household perks"],
        h1="Household perks perquisite calculator",
        desc=f"Household perks perquisite calculator for FY {ui.TAX_YEAR}: staff, utilities, club and credit card "
             "bills your employer pays, under rule 15, and the extra tax.",
        lede="Household staff, utility bills, a club and a credit card paid by your employer can be taxed as salary. "
             "Enter what your employer pays and what you pay back, and see each perquisite, what is left out and "
             "the extra tax. Nothing leaves your browser.",
        form=form, script="t/household-perks.js", css=CSS, layout="stack",
        data=dict(rule=RULE),
        example={"regime": "new", "salary": "2400000", "staff": "180000", "staffr": "24000", "staffw": "emp",
                 "util": "60000", "utilw": "emp", "club": "90000", "clubfee": "25000", "clubbiz": "20000",
                 "card": "120000", "cardbiz": "70000"},
        empty="Enter what your employer pays for staff, utilities, a club or a card.",
        out_title="Your household perks",
        next=[("employer-asset-perquisite-calculator", "Bought a laptop, car or furniture from your employer", "en"),
              ("employer-perks-tax-checker", "Gifts, loans, meals and phone bills from your employer"),
              ("rent-free-accommodation-perquisite-calculator", "A house from your employer? Its value", "en"),
              ("holiday-and-tour-perk-calculator", "Employer paid for a holiday or family on tour", "en"),  # round-75
              ("transport-employer-free-travel-perk", "Free family travel from a transport employer", "en"),  # round-75
              ("employer-paid-perk-tax-checker", "Employer pays the tax on a perk? What is exempt", "en"),  # round-76
              ("transfer-double-accommodation-perk-calculator", "Transferred and holding two company homes?", "en"),  # round-76
              ("form-123-perquisite-statement-checker", "Check the perquisite statement from your employer (Form 123)", "en")],  # round-76
        assume=f"Tax year {ui.TAX_YEAR}, a resident employee, amounts for one year. The extra tax is your tax with and "
               "without the perks, from the site's tax engine, with the standard deduction and cess. Your employer's "
               "payroll values the perks on Form 16.",
        sections=[
            ("How each is valued", ui.steps([
                ("Household staff", "A sweeper, gardener, watchman or personal attendant: the salary your employer "
                 "pays them, less what you pay (rule 15(4), Table III, serial 1)."),
                ("Gas, electricity and water", "Bought from a supplier: what your employer pays it. From your "
                 "employer's own plant: its cost to make each unit. Less what you pay (serial 2)."),
                ("Who is taxed on staff and utilities", "Where the staff or the connection are your employer's, this "
                 "page treats them as a benefit under section 17(1)(c): taxed if you are a director, hold 20% or more "
                 "of the votes (section 2(79)), or your salary in money is over ₹4 lakh (rule 17). Where they are "
                 "yours and your employer pays, it is your bill paid for you, under section 17(1)(f), taxed for anyone."),
                ("Club", "What your employer pays or repays, less what you pay. Left out: the initial fee for a "
                 "corporate membership, and spending wholly for business with details kept and your employer's "
                 "certificate (rule 15(5), Table IV, serial 6)."),
                ("Credit card", "Spends and fees on a card your employer provides or pays, less what you pay. Spending "
                 "wholly for official work, with details kept and the certificate, is left out (serial 5)."),
                ("The extra tax", "Your tax for the year with and without the perks, in the regime you pick. Perks "
                 "are taxed as salary in both regimes."),
            ])),
            ("What to ask payroll", ui.bullets([
                "Whose name the staff are employed in, and whose name the gas, electricity and water connections are in.",
                "Which club and card spends they hold details and a certificate for as official.",
                "Whether a health club or sports facility given to all employees is left out.",
                "That each perk shows on your Form 16 and that TDS was cut on it.",
            ])),
            ("Questions", ui.faq([
                ("My salary is under ₹4 lakh. Are my staff and utilities taxed?", "Not as a benefit under section "
                 "17(1)(c), unless you are a director or hold 20% of the votes, as this page reads it. If they are in "
                 "your name and your employer pays, they are taxed under 17(1)(f) whatever your salary."),
                ("Is a health club for all staff taxed?", "The rule leaves out a health club, sports or similar "
                 "facility given to all employees alike. Its wording joins this with the business-use test; this page "
                 "takes it as nil. Check with payroll."),
                # round-76: section 17(2)(e), Gazette page 39
                ("Is an office cab or bus taxed?", "What your employer spends on a vehicle for your trips between home "
                 "and work is not a perk (section 17(2)(e)). A cash transport allowance is different: it is usually "
                 "taxed as salary."),
                ("Is anything I type saved?", "Only in this browser, so the page remembers your figures; Start again "
                 "clears them."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body.",
        sources=[ACT, RULES], verified=VERIFIED,
    )]
