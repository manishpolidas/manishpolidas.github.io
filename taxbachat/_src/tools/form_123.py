"""Form 123 perquisite statement checker (round 76, English only): the employee checks the statement of perquisites the
employer gives: the right form for the salary line, each line's sum, and the match with payslips and Form 130.
Script: static/t/form-123.js. Tests: tests/form_123.json. CSS prefix: ff-.

Read on 27 December 2026:
  - Income-tax Rules, 2026 (G.S.R. 198(E)), rule 204(2): "The person responsible for paying any income chargeable under the
    head "Salaries" shall furnish to the person to whom such payment is made, a statement giving correct and complete
    particulars of perquisites or profits in lieu of salary and the value thereof in— (a) the relevant columns provided in
    Form No. 130, if the amount of salary paid or payable to the employee for the tax year is not more than ₹ 150000; or
    (b) Form No. 123, if the amount of salary paid or payable to the employee for the tax year is more than ₹ 150000."
    Rule 204(3): "salary" as in rule 15 (15(8)(k)).
  - Income-tax Act, 2025, Gazette text: section 392(5)(a) (page 397). No amendment by the Finance Act 2026 found.
Not confirmed, hedged on the page: (a) the layout of Form 123 was not read, so the page asks for value, recovered and
taxable amount without naming its columns; (b) neither the rule nor the section gives a date for the statement in the text
read; (c) RULE["near"] is the site's own rounding allowance (₹1 a month), not from the law."""

SLUG = "form-123-perquisite-statement-checker"
VERIFIED = "2026-12-27"

RULE = dict(limit=150000, near=12)

# value: (name on the page, calculator slug or "", its link text)
KINDS = {
    "house": ("House or hotel", "rent-free-accommodation-perquisite-calculator", "rent-free accommodation calculator"),
    "car": ("Car or driver", "company-car-perquisite-calculator", "company car calculator"),
    "staff": ("House staff, power or water", "household-perks-perquisite-calculator", "household perks calculator"),
    "loan": ("Low-interest loan", "employer-perks-tax-checker", "employer perks checker"),
    "gift": ("Gifts, meals or vouchers", "employer-perks-tax-checker", "employer perks checker"),
    "trip": ("Holiday or travel", "holiday-and-tour-perk-calculator", "holiday and tour perk calculator"),
    "school": ("Children's schooling", "employer-school-perk-calculator", "employer school perk calculator"),
    "asset": ("Laptop, car or furniture bought from employer", "employer-asset-perquisite-calculator", "employer asset calculator"),
    "shares": ("Shares or ESOPs", "", ""),
    "fund": ("Employer PF, NPS or superannuation above the limit", "employer-pf-nps-excess-calculator", "employer PF and NPS excess calculator"),
    "other": ("Other perk", "", ""),
}

ACT = ("Income-tax Act, 2025 (Gazette of India, Extraordinary, Part II, Section 1): section 392(5)(a), the statement of "
       "perquisites (Gazette page 397) (e-Gazette)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026 (G.S.R. 198(E), 20 March 2026): rule 204(2) and (3), Form 123 or the columns of Form 130; "
         "rule 15(8)(k), salary (Income Tax Department)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")

CSS = (".ff-l{margin:6px 0 0;padding-inline-start:20px}.ff-l li{margin:4px 0}"
       ".ff-m{width:100%;font:inherit;min-height:16em}.ff-k{margin:6px 0 12px}")


def tools(ui):
    fs, fld, seg, sel = ui.fs, ui.fld, ui.seg, ui.sel
    line = ui.inr(RULE["limit"])
    row = (sel("kind_{i}", "Perk", [(k, x[0]) for k, x in KINDS.items()])
           + fld("name_{i}", "Its name on the statement", "Optional", "", kind="text")
           + fld("val_{i}", "Statement: value under the rules", "Blank if it is not on the statement", "1,80,000")
           + fld("rec_{i}", "Statement: amount recovered from you", "Blank counts as 0")
           + fld("tax_{i}", "Statement: taxable amount", "Blank: value less recovered", "1,20,000")
           + fld("pay_{i}", "Payslips: taxable amount, whole year", "Add up the months. Blank if your payslips don't show it")
           + fld("cut_{i}", "Payslips: amount cut from your pay for it", "Whole year. Blank to skip"))
    form = (
        fs("Your salary and the statement",
           fld("salary", "Salary for the year, as rule 15 counts it", "Basic, allowances, bonus, commission, from every "
               "employer. Leave out perks, employer PF, tax-free allowances, and DA that doesn't count for retirement",
               "15,00,000", p="salary")
           + sel("form", "What your employer gave you", [
               ("f123", "Form 123"), ("f130", "Only the perk columns of Form 130"),
               ("f12", "Form 12BA (the old form)"), ("none", "Nothing yet")])
           + seg("regime", "Your regime", [("new", "New"), ("old", "Old")], p="regime"))
        + ui.rep("pq", "Perks, line by line", row, label="Perk", add="Add another perk", most=20, least=1,
                 note="Copy each line of the statement, then the same perk from your payslips.")
        + ui.opt("Totals", fld("stot", "Total taxable value on the statement") + fld("f130", "Perquisites on Form 130",
                                                                                 "The total for perks in the salary part"))
    )
    return [dict(
        slug=SLUG,
        group="salary", order=38, who=["salaried", "govt"],
        name="Form 123 perquisite statement checker",
        title=f"Form 123 perquisite statement checker, FY {ui.TAX_YEAR}",
        blurb="Check the perk statement your employer gives you: the right form for your salary, the sums, and the match with "
              "your payslips. With a letter to payroll.",
        keywords=["form 123", "form 12ba", "statement of perquisites", "perquisite statement", "form 130 perquisites",
                  "perks mismatch payslip", "rule 204", "section 392(5)", "letter to payroll"],
        h1="Form 123 perquisite statement checker",
        desc=f"Form 123 perquisite statement checker for FY {ui.TAX_YEAR}: the right form for your salary, each line's sum, the "
             "match with payslips, and a letter to payroll.",
        lede=f"Your employer must give you a statement of your perks and their value: in Form 123 if your salary is over {line}, "
             "or in the columns of Form 130 if it is not. Copy the lines here to check the form, the sums and the match with "
             "your payslips, and get a letter for anything wrong. Nothing leaves your browser.",
        form=form, script="t/form-123.js", css=CSS, layout="stack",
        data=dict(rule=RULE, kinds=KINDS, year=ui.TAX_YEAR),
        example={"salary": "1500000", "form": "f123", "regime": "new", "kind_1": "house", "val_1": "180000", "rec_1": "60000",
                 "tax_1": "120000", "pay_1": "120000", "kind_2": "car", "val_2": "60000", "tax_2": "60000", "pay_2": "36000"},
        empty="Enter your salary and at least one line from the statement.",
        out_title="Your perquisite statement, tax year " + ui.TAX_YEAR,
        next=[("form-16-reader", "Read the rest of your Form 16 or Form 130"),
              ("employer-perks-tax-checker", "Gifts, loans, meals and phone bills from your employer"),
              ("transfer-double-accommodation-perk-calculator", "Two company homes after a transfer", "en"),
              ("salary-certificate-correction", "Form 130 or Form 16 does not match your payslips? What to ask", "en")],  # round-102 salary-certificate-correction
        assume=f"Tax year {ui.TAX_YEAR}, a resident employee. The tax on a gap comes from the site's tax engine with the salary "
               "you enter, the standard deduction and cess; other income and deductions are left out. We have not seen the layout of Form 123, so its columns may be named differently from the boxes here.",
        sections=[
            ("What is checked", ui.steps([
                ("The form", f"Salary over {line} for the tax year: Form 123. {line} or less: the columns of Form 130 "
                 "(rule 204(2)). Salary has the rule 15 meaning, so perks are not counted towards that line."),
                ("The sum on each line", "Value less what was recovered from you should be the taxable amount."),
                ("Statement and payslips", "The taxable amount for the year, and what was cut from your pay, against your "
                 "payslips. A perk on your payslips but not on the statement is flagged too."),
                ("The totals", "The lines against the printed total, and the statement against Form 130."),
                ("The tax", "What the gap means for your tax in the regime you pick."),
            ])),
            ("Before you write to payroll", ui.bullets([
                "Add up all the months, including any perk added in one go in March.",
                "Check the payslip figure is the taxable value, not what the perk cost.",
                "Look for one line on the statement that covers two on your payslips.",
                "Changed jobs? Each employer gives its own statement: check them one at a time, with your salary from both.",
            ])),
            ("Questions", ui.faq([
                ("Is this the old Form 12BA?", f"Form 123 does its job from tax year {ui.TAX_YEAR}. For an earlier year, Form 12BA is "
                 "the right form."),
                ("My employer says the form is not needed.", "Section 392(5)(a) says the employer shall give correct and complete "
                 "particulars of perquisites and their value, and rule 204(2) names the form. The letter quotes both."),
                ("What if it isn't corrected before I file?", "You report your correct salary in your return. Keep your payslips "
                 "and letters, and speak to a chartered accountant if the gap is large."),
                ("Is anything I type saved?", "Only in this browser, so the page remembers your figures; Start again clears them."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body.",
        sources=[ACT, RULES], verified=VERIFIED,
    )]
