"""Employer-paid perk tax checker (round 76, English only): your employer bears the income tax on a perk. How much of that
tax is left out of your income (Schedule III, Sl. No. 10, old 10(10CC)), how much is taxed, and the cash that would
leave you with the same. Tax through TB.tax.compute. Script: static/t/perk-tax-paid.js. Tests: tests/perk_tax_paid.json.
CSS prefix: pt-.

Read on 27 December 2026, Income-tax Act, 2025, Gazette text (egazette 265620):
  - Schedule III, Table, Sl. No. 10 (page 506): "Income in the nature of a perquisite." / "An employee, being an
    individual." / "(a) Such perquisite is not provided for by way of monetary payment, within the meaning of section
    17(1); and (b) the tax on such income actually paid by his employer, at the option of the employer, on behalf of
    such employee."
  - Section 392(2) (page 396): "(a) ... the person responsible for paying any income in the nature of a non-monetary
    perquisite chargeable to tax under section 17(1), may pay, at his option, tax on the whole or part of such income
    without making any deduction therefrom ...; (b) the tax under clause (a) shall be determined at the average rate as
    per sub-section (1), on the income chargeable under the head “Salaries” including the income referred to in the said
    clause". Section 2(16): "“average rate of income-tax” means the rate arrived at by dividing the amount of income-tax
    calculated on the total income, by such total income".
  - Section 390(5) (page 396): the sum paid under 392(2)(a) "shall be treated as payment of tax on behalf of the person".
  - Section 17(1)(f) (page 38): "any sum paid by the employer in respect of any obligation which, but for such payment,
    would have been payable by the assessee".
  - Section 35(a)(ii) (page 59): the employer cannot deduct "tax paid by employer referred to in Schedule III (Table:
    Sl. No. 10)".
  - Section 202(2)(a) does not list Schedule III Sl. No. 10, so the exemption stays in the new regime.
  Finance Act 2026 section 123 adds serials to Schedule III but does not touch Sl. No. 10, and does not amend 392(2).
Not settled by the text, so hedged on the page: (a) tax paid above the average-rate figure is taken as taxable under
17(1)(f); (b) your own bill paid straight to a third party: whether that is "monetary payment" is not stated, so it is
shown as taxed, with the other figure in a note; (c) cess and any surcharge are counted in the average rate."""

SLUG = "employer-paid-perk-tax-checker"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025 (Gazette of India, Extraordinary, Part II, Section 1): Schedule III, Table, Sl. No. 10 (page "
       "506); section 392(2) and 390(5) (page 396); section 17(1)(f) (page 38); section 35(a)(ii) (page 59); section "
       "2(16), average rate (e-Gazette)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")

CSS = ".pt-l{margin:6px 0 0;padding-inline-start:20px}.pt-l li{margin:4px 0}"


def tools(ui):
    fs, fld, seg, sel = ui.fs, ui.fld, ui.seg, ui.sel
    form = (
        fs("You",
           seg("regime", "Your regime", [("new", "New"), ("old", "Old")], p="regime")
           + fld("salary", "Gross salary in money a year, without the perk", "Before the standard deduction", "24,00,000",
                 p="salary")
           + fld("ded", "Old regime only: your deductions", "80C, health insurance and others; not the standard deduction"))
        + fs("The perk",
             fld("perk", "Taxable value of the perk, a year", "After what you pay for it, as on Form 123", "3,00,000")
             + sel("kind", "How you get it", [
                 ("kind", "In kind: a flat, car, shares or other benefit from my employer"),
                 ("cash", "In money: an allowance, bonus or cash paid to me"),
                 ("bill", "My own bill, which my employer pays directly")], pick="kind"))
        + fs("The tax your employer pays",
             fld("paid", "Income tax your employer pays on the perk, a year",
                 "Not cut from your pay. Blank: the full tax on the perk at your average rate")))
    return [dict(
        slug=SLUG,
        group="salary", order=37,
        name="Employer-paid perk tax checker",
        title=f"Employer-paid perk tax checker: exempt or taxed, FY {ui.TAX_YEAR}",
        blurb="Employer pays the income tax on your flat, car or other perk? See how much of that tax is exempt, what is "
              "taxed, and the cash it is worth.",
        keywords=["employer paid tax on perquisites", "10(10CC)", "tax on tax", "gross up salary", "tax borne by employer",
                  "non-monetary perquisite", "section 392(2)", "192(1A)", "perquisite tax paid by employer",
                  "net of tax salary"],
        h1="Employer-paid perk tax checker",
        desc=f"Employer-paid perk tax checker for FY {ui.TAX_YEAR}: how much of the tax your employer pays on a non-cash "
             "perk is exempt, what is taxed, and the grossed-up cash.",
        lede="When your employer pays the income tax on a perk in kind, that tax is not added to your income. On a perk in "
             "money, it is. Enter the perk and the tax paid, and see what is exempt, what is taxed and how much cash "
             "would leave you with the same. Nothing leaves your browser.",
        form=form, script="t/perk-tax-paid.js", css=CSS, layout="stack",
        example={"regime": "new", "salary": "2400000", "perk": "300000", "kind": "kind"},
        empty="Enter your salary and the value of the perk.",
        out_title="Tax your employer pays",
        next=[("rent-free-accommodation-perquisite-calculator", "A house from your employer? Its value", "en"),
              ("household-perks-perquisite-calculator", "Staff, utilities, club or card your employer pays", "en"),
              ("medical-bill-from-employer-checker", "Medical bills and health insurance from your employer", "en"),
              ("company-car-perquisite-calculator", "Use a company car? Its monthly perquisite")],
        assume=f"Tax year {ui.TAX_YEAR}, a resident employee under 60 with no other income, amounts for one year. Tax is from "
               "the site's tax engine, with the standard deduction and cess. We count cess and any surcharge in the average rate, which is our reading. Your employer's payroll decides the figure it "
               "pays and reports.",
        sections=[
            ("How it works", ui.steps([
                ("The perk is still taxed", "Its value is part of your salary whoever pays the tax."),
                ("In kind: the tax is exempt", "Tax your employer chooses to pay on a perk not given as money is left out of "
                 "your income (Schedule III, Sl. No. 10; old section 10(10CC)). This holds in both regimes."),
                ("How much tax that is", "Your average rate: the tax on your income with the perk, divided by that income "
                 "(section 392(2)(b)). Your employer may pay it on all or part of the perk."),
                ("In money: the tax is taxed", "Tax your employer pays on cash is your own bill paid for you, so it is added "
                 "to your salary (section 17(1)(f)). This page treats tax paid above the average-rate figure the same way."),
                ("The cash it is worth", "To leave you with the same after tax, your employer would have to pay a larger sum "
                 "in cash, because that cash is taxed. That is the grossed-up figure."),
            ])),
            ("What to ask payroll", ui.bullets([
                "Whether the company bears the tax on this perk, on all or part of it, and where your contract says so.",
                "What Form 123 shows as the tax paid by your employer on your behalf.",
                "Whether they treat a bill of yours that they pay directly as a perk in kind or in money.",
            ])),
            ("Questions", ui.faq([
                ("Why does my own tax still go up?", "The average rate is usually lower than the rate on your last rupee. So "
                 "the tax your employer pays can be less than the extra tax the perk causes, and the rest comes from your pay."),
                ("Do I get credit for the tax my employer pays?", "Yes. It is treated as tax paid on your behalf (section "
                 "390(5)). Check that it shows in your Form 168 before you file."),
                ("Does it cost my employer more?", "A business employer can't deduct the exempt tax as an expense (section "
                 "35(a)(ii)). This page does not count that cost."),
                ("Is anything I type saved?", "Only in this browser, so the page remembers your figures; Start again "
                 "clears them."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body.",
        sources=[ACT], verified=VERIFIED,
    )]
