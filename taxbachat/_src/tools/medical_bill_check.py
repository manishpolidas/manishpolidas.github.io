"""Medical bill from employer checker (round 73, English only): treatment, medicines and health insurance premiums
your employer pays or repays, bill by bill: left out of the perquisite under section 17(2) of the Income-tax Act,
2025, or taxed as salary; treatment abroad under section 17(2)(f) and 17(3); the extra tax through TB.tax.compute.
Script: static/t/medical-bill-check.js. Tests: tests/medical_bill_check.json. CSS prefix: mb-.

Read on 27 December 2026:
  - Income-tax Act, 2025, Gazette text (egazette 265620), section 17(2) (page 39): "Nothing in sub-section (1) shall
    apply to–– (a) the value of any medical treatment provided to an employee or any member of his family in any
    hospital maintained by the employer; (b) any sum paid by the employer in respect of any expenditure actually
    incurred by the employee on his medical treatment or treatment of any member of his family— (i) in any hospital
    maintained by the Government, or any local authority, or any other hospital approved by the Government for the
    purposes of medical treatment of its employees; (ii) in respect of the prescribed diseases or ailments, in any
    hospital approved by the Principal Chief Commissioner or Chief Commissioner ...; (c) any portion of the premium
    paid by an employer in relation to an employee, to effect or to keep in force an insurance on the health of such
    employee under any scheme approved, for the purposes of section 30(c) ...; (d) any sum paid by the employer in
    respect of any premium paid by the employee to effect or to keep in force an insurance on his health or the
    health of any member of his family under any scheme, approved for the purposes of section 126 ...; (f) any
    expenditure incurred by the employer, or any sum paid by the employer in respect of any expenditure actually
    incurred by the employee, on— (i) medical treatment of the employee or any family member of such employee outside
    India; (ii) travel and stay abroad ... for medical treatment; (iii) travel and stay abroad of one attendant who
    accompanies the patient". Section 17(3) (page 40): "(a) the expenditure on medical treatment and stay abroad shall
    be excluded from the perquisite only to the extent permitted by the Reserve Bank of India; and (b) the
    expenditure on travel shall be excluded from perquisite only in the case of an employee whose gross total income,
    as computed before including therein the said expenditure, does not exceed such amount as may be prescribed."
    Section 17(4)(b): "family" has the meaning in Schedule III (Note 2) (page 513): "(i) the spouse and children of
    the individual; and (ii) the parents, brothers and sisters of the individual or any of them, wholly or mainly
    dependent on the individual." Section 126 (page 161, heading "Deduction in respect of health insurance
    premia"); section 30(c) (page 52): an employer's premium "to effect or to keep in force an insurance on the health of its
    employees". Finance Act 2026 does not amend section 17 (as read for round 71).
  - Income-tax Rules, 2026 (G.S.R. 198(E)): rule 18(3), the prescribed diseases or ailments for section 17(2)(b)(ii)
    (cancer, tuberculosis, AIDS, listed organ diseases needing surgery, and others, some with at least three or seven
    continuous days in hospital); rule 19: "For the purposes of section 17(3)(b), the prescribed gross total income
    shall be ₹ 800000."
Not settled by the text, so hedged on the page: what the Reserve Bank permits for treatment and stay abroad (the page
takes the amount above it from the user); section 17(2)(c) names only the employee's own health, so an employer's
premium for family cover is shown as taxable with a note to check with payroll; bills paid for a person outside the
Act's "family" are shown as taxable; ordinary treatment the employer pays or repays is taken as salary for anyone
(section 17(1)(f), the employee's own bill paid for him)."""

SLUG = "medical-bill-from-employer-checker"
VERIFIED = "2026-12-27"

# Rule 19: gross total income up to which travel abroad for treatment is left out (section 17(3)(b)).
RULE = dict(gti=800000)

ACT = ("Income-tax Act, 2025 (Gazette of India, Extraordinary, Part II, Section 1): section 17(2) and (3), medical "
       "treatment left out of perquisites (Gazette pages 39 and 40); Schedule III, Note 2, family (page 513) (e-Gazette)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026 (G.S.R. 198(E), 20 March 2026): rule 18, prescribed diseases and approved hospitals; "
         "rule 19, gross total income for section 17(3)(b) (Income Tax Department)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")

CSS = ".mb-l{margin:6px 0 0;padding-inline-start:20px}.mb-l li{margin:4px 0}"

KINDS = [
    ("ehosp", "Treatment in a hospital my employer runs"),
    ("ghosp", "Bill from a government or local-body hospital, or one the Government approved for its own staff"),
    ("lhosp", "A listed serious illness in a hospital approved by the Chief Commissioner"),
    ("other", "Other treatment, medicines or tests (private hospital, clinic, chemist)"),
    ("prem", "Health insurance premium my employer pays (a group policy)"),
    ("prem2", "Health insurance premium I paid and my employer repays"),
    ("abt", "Treatment and stay abroad"),
    ("abtr", "Travel abroad for treatment: the patient and one attendant"),
    ("allow", "A fixed medical allowance, paid without bills"),
]


def tools(ui):
    fs, fld, seg, sel = ui.fs, ui.fld, ui.seg, ui.sel
    bill = (sel("kind_{i}", "What the bill is", KINDS, pick="other")
            + sel("who_{i}", "For whom", [("me", "Me"), ("fam", "My spouse or child, or a parent, brother or sister who "
                                          "depends on me"), ("oth", "Someone else, such as a parent who does not depend on me")],
                  pick="me")
            + fld("amt_{i}", "What your employer paid or repaid", "For the year", "40,000"))
    form = (
        fs("You",
           seg("regime", "Your regime", [("new", "New"), ("old", "Old")], p="regime")
           + fld("salary", "Gross salary in money a year, without these bills", "To work out the extra tax", "15,00,000",
                 p="salary"))
        + ui.rep("bl", "Bills your employer paid or repaid", bill, label="Bill", add="Add another bill", most=20, least=1)
        + fs("Only for treatment abroad",
             fld("rbi", "Of the treatment and stay abroad, the part above what the Reserve Bank permits",
                 "Ask your bank; 0 if it is all within the limit")
             + fld("gti", "Your gross total income before the travel cost",
                   "Income from all heads, before deductions. Blank: your salary is used")))
    return [dict(
        slug=SLUG,
        group="salary", order=33,
        name="Medical bill from employer checker",
        title=f"Medical bill from employer checker: exempt or taxed, FY {ui.TAX_YEAR}",
        blurb="Employer paid or repaid your hospital bill, medicines or health insurance? See bill by bill what is "
              "left out of salary and the tax on the rest.",
        keywords=["medical reimbursement taxable", "employer paid hospital bill", "medical perquisite", "section 17(2)",
                  "treatment abroad perquisite", "group health insurance perquisite", "rule 18 diseases",
                  "approved hospital", "medical allowance taxable", "medical bill employer"],
        h1="Medical bill from employer checker",
        desc=f"Medical bill from employer checker for FY {ui.TAX_YEAR}: which treatment, medicine and insurance bills "
             "your employer pays are exempt under section 17(2), and the tax.",
        lede="When your employer pays or repays a medical bill, some kinds are left out of your salary and the rest are "
             "taxed as a perk. Enter each bill and see which it is, why, and the extra tax. Nothing leaves your browser.",
        form=form, script="t/medical-bill-check.js", css=CSS, layout="stack",
        data=dict(rule=RULE),
        example={"regime": "new", "salary": "1800000", "kind_1": "lhosp", "who_1": "fam", "amt_1": "250000",
                 "kind_2": "other", "who_2": "me", "amt_2": "30000", "kind_3": "prem", "who_3": "me", "amt_3": "12000",
                 "kind_4": "prem2", "who_4": "oth", "amt_4": "20000"},
        empty="Enter each medical bill your employer paid or repaid.",
        out_title="Your medical bills",
        next=[("employer-school-perk-calculator", "Your child at your employer's school? The perk", "en"),
              ("household-perks-perquisite-calculator", "Staff, utilities, club or card your employer pays", "en"),
              ("employer-perks-tax-checker", "Gifts, loans, meals and phone bills from your employer"),
              # ---- BEGIN round-74 health-deduction-proof-checker, serious-illness-prescription-checker
              ("health-claim-shortfall-calculator", "Insurance paid less than the bill? See why", "en"),  # round-86 health-claim-shortfall-calculator
              ("health-deduction-proof-checker", "Health costs you paid yourself: does each one count?", "en"),
              ("serious-illness-prescription-checker", "Listed serious illness? Which specialist must prescribe", "en")],
              # ---- END round-74 health-deduction-proof-checker, serious-illness-prescription-checker
        assume=f"Tax year {ui.TAX_YEAR}, a resident employee, amounts for one year. The extra tax is your tax with and "
               "without the taxable bills, from the site's tax engine, with the standard deduction and cess. Your "
               "employer's payroll decides how each bill is reported on Form 16.",
        sections=[
            ("Which bills are left out", ui.steps([
                ("A hospital your employer runs", "Treatment there for you or your family is not a perk (section "
                 "17(2)(a))."),
                ("Government and approved hospitals", "What your employer repays for treatment in a hospital run by the "
                 "Government or a local body, or one the Government approved for treating its own staff, is not a perk "
                 "(section 17(2)(b)(i))."),
                ("Listed serious illnesses", "Treatment of an illness listed in rule 18, such as cancer, tuberculosis "
                 "or heart surgery, in a hospital the Principal Chief Commissioner or Chief Commissioner approved, is "
                 "not a perk (section 17(2)(b)(ii))."),
                ("Health insurance", "A premium your employer pays for your health under a scheme approved for its "
                 "own deduction (section 30(c)), and a premium you paid for yourself or your family that your employer "
                 "repays, under a scheme approved for section 126, are not perks (section 17(2)(c) and (d))."),
                ("Treatment abroad", "Treatment and stay abroad for you or your family are left out up to what the "
                 "Reserve Bank permits; travel for the patient and one attendant only if your gross total income "
                 "before it is within the rule 19 amount (section 17(2)(f) and 17(3))."),
                ("Everything else", "Other bills your employer pays or repays, such as a private clinic, a chemist or "
                 "tests, and a fixed medical allowance, are taxed as salary. This page shows them as taxable in "
                 "both regimes."),
                ("Family", "Your spouse and children, and your parents, brothers and sisters who wholly or mainly "
                 "depend on you (Schedule III, Note 2). A bill for anyone else is shown as taxable."),
            ])),
            ("What to ask payroll", ui.bullets([
                "Whether the hospital is run by the Government or approved, and for a listed illness, its approval "
                "by the Chief Commissioner.",
                "Whether the group health policy covers your family, and how payroll treats the family part.",
                "For treatment abroad, what your bank says the Reserve Bank permits.",
                "That each taxable bill shows on your Form 16 and that TDS was cut on it.",
            ])),
            ("Questions", ui.faq([
                ("Is a medical reimbursement against bills tax-free?", "Only for the kinds above. Repaying ordinary "
                 "bills from a private clinic or chemist is taxed as salary."),
                ("Is my group health insurance a perk?", "The premium your employer pays for your own health under an "
                 "approved scheme is not. Section 17(2)(c) names only the employee's health; this page shows a family "
                 "share as taxable. Ask payroll how they treat it."),
                ("Is anything I type saved?", "Only in this browser, so the page remembers your figures; Start again "
                 "clears them."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body.",
        sources=[ACT, RULES], verified=VERIFIED,
    )]
