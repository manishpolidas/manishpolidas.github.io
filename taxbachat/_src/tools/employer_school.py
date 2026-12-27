"""Employer school perk calculator (round 73, English only): a child educated free or cheaply at a school your
employer owns and runs, at another school because of your job, or with fees your employer pays. The perquisite per
child under rule 15(4), Table III, serial 3 of the Income-tax Rules, 2026, after the per-child monthly amount and what
you pay; the total and the extra tax through TB.tax.compute. Script: static/t/employer-school.js.
Tests: tests/employer_school.json. CSS prefix: es-.

Read on 27 December 2026:
  - Income-tax Rules, 2026 (G.S.R. 198(E)): rule 15(4), Table III, serial 3: "Provision of free or concessional
    educational facilities for any member of the employee's household": "The amount of expenditure incurred by the
    employer in this regard, as reduced by any amount paid or recovered from the employee on that account"; "where the
    educational institution is itself maintained and owned by the employer": "Cost of such education in a similar
    institution in or near the locality, as reduced by any amount paid or recovered from the employee on that
    account, where the cost of such education or value of such benefit per child exceeds ₹3,000 per month"; and the
    same words for "free educational facilities for any member of employees' household in any other educational
    institution by reason of his employment". Rule 17: the section 17(1)(c)(ii) salary amount (shared with
    tools/household_perks.py, imported).
  - Income-tax Act, 2025, Gazette text (egazette 265620), section 17(1)(c) and (f) (page 38), as read for round 71
    (tools/household_perks.py); section 2(79), substantial interest (page 18). Finance Act 2026 does not amend
    section 17.
Not settled by the text, so hedged on the page: (a) whether the whole value or only the part above ₹3,000 a month is
taxed once a child's value is over it (the page taxes the whole value and shows the excess-only figure in a note);
(b) whether the ₹3,000 test is on the cost or on the value after what you pay (the words say "cost ... or value";
the page tests the value after what you pay); (c) which clause of section 17(1) Table III values (as in
tools/household_perks.py, a school benefit is taken as section 17(1)(c), taxed for a director, a 20% holder or salary
in money over the rule 17 amount; fees your employer pays to a school of your choice as your own bill paid for you,
section 17(1)(f), taxed for anyone)."""

from tools.household_perks import RULE as HP_RULE

SLUG = "employer-school-perk-calculator"
VERIFIED = "2026-12-27"

# Rule 15(4), Table III, serial 3: per child per month; rule 17 salary amount from household_perks.
RULE = dict(perChild=3000, specSal=HP_RULE["specSal"])

ACT = ("Income-tax Act, 2025 (Gazette of India, Extraordinary, Part II, Section 1): section 17(1)(c) and (f), "
       "perquisites (Gazette page 38); section 2(79), substantial interest (page 18) (e-Gazette)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026 (G.S.R. 198(E), 20 March 2026): rule 15(4), Table III, serial 3, free or "
         "concessional education; rule 17 (Income Tax Department)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")

CSS = ".es-l{margin:6px 0 0;padding-inline-start:20px}.es-l li{margin:4px 0}"


def tools(ui):
    fs, fld, seg, chk = ui.fs, ui.fld, ui.seg, ui.chk
    child = (fld("cost_{i}", "Fee a similar school nearby charges, a month",
                 "For fees your employer pays to a school: what it pays a month", "6,000")
             + fld("pay_{i}", "What you pay, or is cut from your pay, a month", "0 if free")
             + fld("mo_{i}", "Months at the school in the year", "Up to 12", "12"))
    form = (
        fs("You",
           seg("regime", "Your regime", [("new", "New"), ("old", "Old")], p="regime")
           + fld("salary", "Gross salary in money a year, without this perk", "To work out the extra tax, and the "
                 "₹4 lakh test", "15,00,000", p="salary")
           + chk("dir", "I am a director of my employer company, or hold shares with 20% or more of its votes"))
        + fs("The school",
             seg("how", "How your child is taught", [("own", "At a school my employer owns and runs"),
                                                       ("tie", "At another school, free or cheaper because of my job"),
                                                       ("pays", "My employer pays the fees to a school")]))
        + ui.rep("ch", "Your children", child, label="Child", add="Add another child", most=8, least=1))
    return [dict(
        slug=SLUG,
        group="salary", order=34,
        name="Employer school perk calculator",
        title=f"Employer school perk calculator: free schooling for your child, FY {ui.TAX_YEAR}",
        blurb="Your child studies free or cheaply at your employer's school? See the taxable perk per child after "
              "the monthly limit and what you pay.",
        keywords=["free education perquisite", "employer school perquisite", "children education perk",
                  "school fee concession employee", "rule 15 table iii", "educational facilities perquisite",
                  "company school fees taxable", "employee child school"],
        h1="Employer school perk calculator",
        desc=f"Employer school perk calculator for FY {ui.TAX_YEAR}: the taxable value of free or cheaper schooling "
             "for each child under rule 15, and the extra tax.",
        lede="Free or cheaper schooling for your child at your employer's school, or at another school because of "
             "your job, is a perk above a monthly amount for each child. Enter each child and see the taxable "
             "value and the extra tax. Nothing leaves your browser.",
        form=form, script="t/employer-school.js", css=CSS, layout="stack",
        data=dict(rule=RULE),
        example={"regime": "new", "salary": "1500000", "how": "own", "cost_1": "6000", "pay_1": "1000", "mo_1": "12",
                 "cost_2": "4000", "pay_2": "1500", "mo_2": "12"},
        empty="Enter the fee a similar school charges for each child.",
        out_title="Your school perk",
        next=[("medical-bill-from-employer-checker", "Medical bills your employer paid: exempt or taxed", "en"),
              ("salary-allowances-tax-free-calculator", "A children's education allowance in cash: the tax-free part"),
              ("household-perks-perquisite-calculator", "Staff, utilities, club or card your employer pays", "en"),
              ("transport-employer-free-travel-perk", "Free family travel from a transport employer", "en"),  # round-75
              ("school-fees-80c-checker", "You pay the fees yourself? What counts for 80C", "en")],  # round-75 school-fees-80c-checker,
        assume=f"Tax year {ui.TAX_YEAR}, a resident employee, amounts for one year. The extra tax is your tax with and "
               "without the perk, from the site's tax engine, with the standard deduction and cess. Your employer's "
               "payroll values the perk on Form 16.",
        sections=[
            ("How it is valued", ui.steps([
                ("Your employer's own school, or another school because of your job", "The fee a similar school in or "
                 "near your locality charges, less what you pay. Nothing is taxed for a child while that value is "
                 "within the monthly amount in rule 15(4), Table III, serial 3; above it, this page taxes the whole "
                 "value."),
                ("Fees your employer pays", "What your employer spends, less what you pay, with no monthly amount "
                 "left out. Where the school is one you chose, it is your own bill paid for you (section 17(1)(f))."),
                ("Each child counts separately", "The monthly amount is for each child, and the rule sets no limit on "
                 "the number of children."),
                ("Who is taxed on a school benefit", "This page treats it as a benefit under section 17(1)(c): taxed "
                 "if you are a director, hold 20% or more of the votes (section 2(79)), or your salary in money is "
                 "over ₹4 lakh (rule 17)."),
                ("Not the education allowance", "A children's education or hostel allowance paid in cash is a "
                 "different item, partly tax-free in the old regime only. Check it with the "
                 + ui.tool("salary-allowances-tax-free-calculator", "salary allowances calculator") + "."),
                ("The extra tax", "Your tax for the year with and without the perk, in the regime you pick. The perk "
                 "is taxed as salary in both regimes."),
            ])),
            ("What to ask payroll", ui.bullets([
                "Which school they compare with to value the fee, and the fee they take.",
                "Whether they tax the whole value or only the part above the monthly amount.",
                "That the perk shows on your Form 16 and that TDS was cut on it.",
            ])),
            ("Questions", ui.faq([
                ("Is free schooling at my employer's school tax-free?", "While the value for a child is within the "
                 "monthly amount, yes. Above it the rule values the benefit as a perk; payroll may read the rule as "
                 "taxing only the excess, so this page shows both."),
                ("I pay part of the fee. Does that help?", "Yes. What you pay, or what is cut from your pay, comes off "
                 "the value."),
                ("Is anything I type saved?", "Only in this browser, so the page remembers your figures; Start again "
                 "clears them."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body.",
        sources=[ACT, RULES], verified=VERIFIED,
    )]
