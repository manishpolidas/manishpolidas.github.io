"""Recognised PF: what is taxed as salary (round 74, English only). Employer PF above 12% of salary and interest above
the notified rate, by tax year. Script: static/t/pf-excess-salary.js. Tests: tests/pf_excess_salary.json.

Read on 27 December 2026:
  - Income-tax Act, 2025 as enacted (egazette 265620), Schedule XI Part A paragraph 6 (page 550): "The portion of the
    annual accretion in the tax year to the employee's balance in a recognised provident fund consisting of— (a)
    contributions made by the employer exceeding 12% of the employee's salary; and (b) interest credited on the balance
    to the credit of an employee in so far as it is allowed at a rate exceeding such rate as fixed by the Central
    Government by notification, shall be deemed to have been received by the employee and included in his total income".
  - Finance Act, 2026 (egazette 271439), section 127(a)(iii), in force 1 April 2026 (section 1(2)(a)): paragraph 6
    substituted; it now covers only "interest credited on the balance to the credit of an employee in so far as it is
    allowed at a rate exceeding such rate as fixed by the Central Government by notification". THE 12% LIMB IS GONE, so
    for 2026-27 the page shows the part above 12% but does not tax it.
  - Section 7(1)(a) (page 27), annual accretion deemed received "to the extent provided in paragraph 6 of Part A of
    Schedule XI"; section 16(i) (page 38), it is salary; Schedule XI Part A paragraph 2(i) (page 547): ""salary"
    includes dearness allowance, if provided for in the terms of employment, but excludes all other allowances and
    perquisites"; section 17(1)(h) (page 38), the separate yearly limit (TB.tax.L.retireCap), not worked out here.
Not confirmed, hedged on the page: (a) the notified rate (typed, never suggested); (b) the 1961 Act's own text for
2025-26 (Fourth Schedule, Part A, rule 6), taken as the same two limbs the 2025 Act was enacted with; (c) the interest
split in proportion to the rates; (d) how the 12% limb and the yearly perk limit overlapped in 2025-26."""
import config as C
from taxjs import F, rupees

SLUG = "recognised-pf-excess-salary-checker"
VERIFIED = "2026-12-27"
PREV = C.prev_year()
CAP = rupees(F.L["retireCap"])

ACT = ("Income-tax Act, 2025 as enacted: Schedule XI Part A paragraph 6, annual accretion deemed to be income (Gazette page "
       "550), and paragraph 2(i), salary (page 547); section 7(1)(a) (page 27); section 16(i) (page 38)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026, section 127(a)(iii): paragraph 6 replaced from 1 April 2026",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")


def tools(ui):
    fs, fld, seg = ui.fs, ui.fld, ui.seg
    form = (
        fs("Your PF for the year",
           seg("yr", "Tax year", [(C.TAX_YEAR, C.TAX_YEAR), (PREV, PREV)], "The rule changed on 1 April 2026")
           + fld("sal", "Basic pay and DA for the year", "DA only if your terms of employment count it; no other allowances", "12,00,000")
           + fld("er", "Employer's PF contribution for the year", "The employer's share only, from your payslips", "1,80,000"))
        + fs("The interest",
             fld("int", "Interest credited for the year", "On your whole PF balance, from the trust's statement", "2,00,000")
             + fld("rc", "Rate the trust credited, %", "From the same statement", "10", dec=True)
             + fld("rn", "Notified rate, %", "The rate fixed by the Central Government; ask the trust or payroll", "9", dec=True))
        + ui.opt("The tax on it",
                 fld("ti", "Your taxable income without this", "To work out the extra tax", "15,00,000")
                 + seg("rg", "Your regime", [("new", "New"), ("old", "Old")], p="regime")
                 + fld("age", "Your age", "", "35", p="age")))
    return [dict(
        slug=SLUG,
        group="salary", order=79, who=["salaried", "highearner"],
        name="Recognised PF excess checker",
        title=f"Employer PF above 12%: taxed as salary? FY {C.TAX_YEAR}",
        blurb="Employer PF above 12% of salary, or interest above the notified rate: the part taxed as salary, before and "
              "after the 2026 change.",
        keywords=["employer pf above 12%", "recognised provident fund", "pf trust interest rate", "notified rate pf interest",
                  "annual accretion", "exempted pf trust", "fourth schedule rule 6", "schedule xi paragraph 6",
                  "excess pf contribution taxable salary"],
        h1="Employer PF above 12%: is it taxed as salary?",
        desc=f"FY {C.TAX_YEAR}: does employer PF above 12% of salary, or PF interest above the notified rate, count as your "
             "salary? See the taxed part and the tax.",
        lede="Employer PF above 12% of your salary used to be added to your taxable salary. From 1 April 2026 that limit is "
             "gone; interest credited above the notified rate is still taxed. Enter your figures to see what counts in "
             "each year. Nothing leaves your browser.",
        form=form, script="t/pf-excess-salary.js", layout="stack",
        data=dict(year=C.TAX_YEAR, prev=PREV, pct=0.12),
        example={"yr": C.TAX_YEAR, "sal": "1200000", "er": "180000", "int": "200000", "rc": "10", "rn": "9",
                 "ti": "1500000", "rg": "new", "age": "35"},
        empty="Enter your employer's PF contribution or the interest credited for the year.",
        out_title="What is taxed as salary",
        related=["employer-pf-contribution", "epf-and-vpf"],
        next=[("pf-taxable-interest-calculator", "Your own PF and VPF: taxable interest year by year", "en"),
              ("employer-pf-nps-excess-calculator", "Employer PF, NPS and superannuation over the yearly limit", "en"),
              ("epf-withdrawal-tax-calculator", "Taking out your EPF? Tax on the withdrawal")],
        assume=f"Information, not advice. A recognised provident fund. The notified rate is the one you type; this site has "
               "not confirmed the current figure. Interest above it is split in proportion to the two rates. The "
               f"{PREV} result assumes the 1961 Act had the same two limits that the 2025 Act was first enacted with.",
        sections=[
            ("What changed on 1 April 2026", ui.table(["Part of your PF", f"Tax year {PREV}", f"Tax year {C.TAX_YEAR}"], [
                ["Employer's contribution above 12% of salary", "Added to salary", "Not taxed by this rule"],
                ["Interest above the notified rate", "Added to salary", "Added to salary"],
                [f"Employer PF, NPS and superannuation above {CAP} in all", "A taxable perk", "A taxable perk"],
            ]) + "<p>The Income-tax Act, 2025 was enacted with both limits in Schedule XI. The Finance Act, 2026 replaced "
               "that paragraph before the Act's first tax year began and kept only the interest limit.</p>"),
            ("How it is worked out", ui.steps([
                ("Salary", "Basic pay, with dearness allowance if your terms of employment count it. Other allowances and "
                 "perks are left out."),
                ("Contribution", "The employer's PF for the year less 12% of that salary."),
                ("Interest", "Interest credited × (rate credited less notified rate) ÷ rate credited."),
                ("Tax", "The total is added to your salary income and taxed at your slab, in either regime."),
            ])),
            ("Questions", ui.faq([
                ("Who does this affect?", "Mostly people whose employer runs its own PF trust, which sets its own interest "
                 "rate. If your PF is with EPFO, compare its declared rate with the notified rate in the same way."),
                ("Where do I find the notified rate?", "Your PF trust or payroll should know the rate the Central Government "
                 "has fixed. This page does not suggest one, because we could not confirm the notification in force."),
                ("Is my own PF or VPF covered?", "No. Interest on your own large contributions has its own limit: see the "
                 + ui.tool("pf-taxable-interest-calculator", "taxable PF interest calculator") + "."),
                ("Is anything I type sent anywhere?", "No. The working runs in your browser; Start again clears it."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body.",
        sources=[ACT, FA], verified=VERIFIED,
    )]
