"""Salary TDS with Form 122: what giving your employer a house property loss, other income and TDS or TCS from elsewhere does
to the TDS on your January to March payslips. Script: static/t/tds-form122.js (TB.calc["salary-tds-other-credits-form-122"]).

Law, read in the local texts on 2026-12-25:
- Income-tax Act, 2025, section 392(1) (Gazette page 396): the employer "shall deduct income-tax on the amount payable ... at
  the average rate of income-tax ... on the estimated income of the assessee under this head for such year".
- Section 392(4)(a) (Gazette page 397): the employer "shall take into account the following particulars furnished by the
  assessee, at his option ... (iii) any loss under the head 'Income from house property' for the same tax year; (iv) any
  income chargeable under any other head of income, not being a loss under any such head other than the loss specified in
  sub-clause (iii) ...; (v) any tax deducted or collected at source under this Chapter for the same tax year".
- Section 392(4)(b) (Gazette page 397): "the tax deductible from income under the head 'Salaries' shall not be reduced in any
  case, except on account of (i) loss under the head 'Income from house property'; and (ii) the tax deducted and collected as
  per other provisions of this Chapter."
- Section 392(5)(c) (Gazette page 397): the employer "may, increase or reduce the amount to be deducted under this section for
  adjusting any excess or deficiency arising out of any previous deduction or failure to deduct during the tax year."
- Finance Act, 2026 does not amend section 392(4) or (5) (searched the enacted text: it names section 392 only in the
  rates Schedule and the "rates in force" Part).
- Income-tax Rules, 2026, rule 204(1): the particulars go in Form No. 122 to the employer paying under section 392(1):
  "(a) any income under the head 'Salaries' ... from any other employer ...; (b) any loss under the head 'Income from house
  property' for the same tax year; (c) any income chargeable under any head of income other than 'Salaries', not being a loss
  under any such head [other than the loss specified in clause (b)] ...; and (d) any tax deducted or collected at source under
  Chapter XIX-B of the Act for the same tax year."
- Rule 205 (Form No. 124), table serial 3: for interest under house property, the lender's name, address and PAN.

The loss in each regime is the site's existing logic, from TB.tax.compute (static/tax.js; the same as t/rent-let.js and
t/allow-home.js): old regime, up to TB.tax.L.hpLoss comes off other income and the rest carries forward 8 years against house
property income (sections 109 and 110); new regime, none of it comes off other income. No tax figures of its own."""

from taxjs import F, rupees
from tools.tds_rest import FAQ

VERIFIED = "2026-12-25"
SLUG = "salary-tds-other-credits-form-122"

ACT = ("Income-tax Act, 2025: section 392(1), salary TDS, and section 392(4) and (5), particulars the employer takes into account "
       "(Gazette pages 396 and 397)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026: rule 204(1), particulars in Form No. 122, and rule 205, Form No. 124",
         "https://www.incometaxindia.gov.in/en/income-tax-rule-2026")
FORM122 = ("Form No. 122 (PDF)", "https://www.incometaxindia.gov.in/documents/d/guest/fn-122")


def _new_tax(ti):
    """New-regime tax with 4% cess on slab income above the rebate limit and below any surcharge, from F.slabs."""
    t = sum((min(ti, hi if hi is not None else ti) - lo) * r for lo, hi, r in F.slabs if ti > lo)
    return round(t * 1.04)


def _example(ui):
    """The worked example, from the Budget figures in static/tax.js: ₹20 lakh salary, ₹1 lakh interest, ₹30,000 TCS."""
    sal, oth, tcs, tds, std = 2000000, 100000, 30000, 140000, F.L["stdNew"]
    a, b = _new_tax(sal - std), _new_tax(sal - std + oth)
    na, nb = a - tds, b - tcs - tds
    return (f"<p>New regime, salary ₹20 lakh, TDS so far ₹1,40,000, three months left. Without Form 122 the employer works on "
            f"salary alone: ₹20 lakh less the {rupees(std)} standard deduction is {ui.inr(sal - std)}, and the tax on it with cess is "
            f"{ui.inr(a)}. {ui.inr(na)} is left: about {ui.inr(round(na / 3))} a month.</p><p>You also have ₹1 lakh of interest and ₹30,000 of TCS "
            f"on money sent abroad. With the interest, the tax for the year is {ui.inr(b)}. Less the ₹30,000 TCS, the employer needs "
            f"{ui.inr(b - tcs)}, so {ui.inr(nb)} is left: about {ui.inr(round(nb / 3))} a month. You keep {ui.inr(na - nb)} more in your pay to March, "
            f"and nothing is left over to settle when you file.</p>")


def tools(ui):
    fld = ui.fld
    form = (
        ui.seg("regime", "Your tax regime", [("new", "New regime"), ("old", "Old regime")], p="regime",
               small="The one your employer deducts TDS under")
        + ui.fs("Your salary and TDS",
                fld("salary", "Salary for the year", f"Gross salary for tax year {ui.TAX_YEAR}, after tax-free allowances such as HRA",
                    "20,00,000", p="salary")
                + fld("ded", "Deductions your employer already counts", "Old regime: section 123 (old 80C), 126 (old 80D) and the rest. "
                      "New regime: usually only your employer’s NPS contribution. Leave blank if none", "0")
                + fld("tds", "TDS deducted so far", "Add up the TDS on your payslips from April", "1,40,000")
                + fld("months", "Months left, this month included", "Blank counts from today’s date in India: January 3, February 2, "
                      "March 1", "", dec=True))
        + ui.fs("What you can give your employer on Form 122",
                fld("other", "Other income for the year", "Interest, rent after its 30%, dividends and the like. Not a loss: only a house "
                    "property loss can be given", "1,00,000")
                + fld("hploss", "Loss from house property", "Usually home-loan interest more than the rent. Type the loss as a plain figure",
                      "0")
                + fld("credits", "TDS and TCS from elsewhere", "TDS on interest or rent, TCS on a car or money sent abroad: see Form 26AS "
                      "or your AIS", "30,000"))
        + ui.opt("Your age", fld("age", "Age on 31 March 2027", "Changes the old regime’s basic exemption at 60 and 80", "", dec=True))
    )
    calc = dict(
        slug=SLUG, group="salary", order=28,
        name="Salary TDS with Form 122: other income, loss and TCS",
        title="Lower your salary TDS with Form 122: house loss, other income, TCS",
        desc="Give your employer your house property loss, other income and TDS or TCS from elsewhere on Form 122. See the TDS "
             "for January to March and what you keep.",
        blurb="What Form 122 does to your January to March TDS when you have a home-loan loss, other income or TCS.",
        keywords=["form 122", "form 12c", "form 12ba", "tcs credit salary", "tds credit employer", "house property loss tds",
                  "home loan loss employer", "other income employer", "declare other income to employer", "tcs on foreign remittance",
                  "salary tds reduce", "392(4)", "rule 204"],
        h1="Lower your salary TDS with Form 122",
        lede="If you have a loss from a let-out house, other income, or TDS and TCS already taken elsewhere, you can tell your employer "
             "on Form 122. See the TDS for the months left to March, with and without it, and what to put on the form.",
        form=form, script="t/tds-form122.js",
        example={"regime": "new", "salary": "2000000", "tds": "140000", "months": "3", "other": "100000", "hploss": "0",
                 "credits": "30000"},
        related=["house-property-loss-against-salary"],
        who=["salaried"],
        rbar=True,
        out_title="Your TDS to March",
        empty="Enter your salary to see the TDS to March.",
        next=[("tds-rest-of-year-calculator", "TDS for the rest of the year"), ("two-employers-tax-calculator", "Two employers this year"),
              ("payslip-xray", "Payslip X-ray: full-year TDS check from one payslip", "en")],  # round-66 payslip-xray
        assume="A resident with salary from one employer, tax year " + ui.TAX_YEAR + ". Your employer is assumed to work out the "
               "year’s tax on your figures and spread what is left evenly over the months to March, rounded to the nearest rupee. "
               "Special-rate income, such as capital gains, is left out. Your employer’s payroll may differ.",
        sections=[
            ("How it works", ui.steps([
                ("The rule", "Your employer deducts TDS on salary under section 392(1) of the Income-tax Act, 2025, at the average rate on "
                             "your estimated salary for the year."),
                ("What you can add", "Under section 392(4)(a) the employer takes into account, if you choose to give them: salary from "
                                     "another employer this year, a loss from house property, income under other heads, and tax deducted "
                                     "or collected at source elsewhere. Rule 204(1) of the Income-tax Rules, 2026 says these go on Form 122."),
                ("What can lower TDS", "Section 392(4)(b): salary TDS is not reduced in any case except for a house property loss and TDS or "
                                       "TCS taken elsewhere. Other income can only raise it."),
                ("No other losses", "A loss under any other head, such as a capital loss or a business loss, can’t go on Form 122. "
                                    "Rule 204(1)(c) leaves it out. It counts only in your return."),
                ("The months left", "The employer works out the year’s tax again, takes off the TDS so far and spreads the rest over the "
                                    "months left. Section 392(5)(c) lets it raise or cut later deductions to correct earlier ones.")])),
            ("The house property loss in each regime", ui.bullets([
                "<b>Old regime.</b> The loss comes off your salary and other income, up to " + rupees(F.L["hpLoss"]) + " a year (section 109). The rest carries "
                "forward for 8 years, against house property income only (section 110).",
                "<b>New regime.</b> The loss can’t reduce your salary or other income at all, so it doesn’t lower your TDS. Interest on "
                "a home you live in doesn’t count in the new regime. On a let-out home, interest comes off that home’s rent, but a "
                "loss left over is not set off and can’t be carried forward.",
                "Not sure which regime is cheaper with the loss? Compare them on the " + ui.tool("home-loan-tax-calculator", "home loan tax calculator")
                + " or the " + ui.tool("rental-income-tax-calculator", "rental income tax calculator") + "."])),
            ("A worked example", _example(ui)),
            ("Questions", ui.faq([
                ("Is Form 122 the same as the old Form 12B or 12C?", "Form 122 is the form named in rule 204 of the Income-tax Rules, 2026 for these "
                 "particulars, from tax year 2026-27. Ask payroll which format it wants: many employers take it through their own portal."),
                ("Must I declare other income to my employer?", "No: section 392(4)(a) says the employee gives it at their option. If you don’t, "
                 "the tax on it is still due, by advance tax or when you file, with interest if it was paid late."),
                ("What proof does my employer need?", "For the home-loan interest, Form 124 asks for the lender’s name, address and PAN "
                 "(rule 205). For TDS or TCS, keep the certificates or your Form 26AS. Your employer may ask for more."),
                ("It is March. Is it too late?", "Payroll can still use it for March if it gets the form before it runs. If not, everything "
                 "is settled in your return: a refund or tax to pay."),
            ])),
        ],
        sources=[ACT, RULES, FORM122, FAQ],
        verified=VERIFIED,
    )
    return [calc]
