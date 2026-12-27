"""Advance salary relief calculator: salary received in advance is taxed in the year it is paid (section 15(1)(b) of
the Income-tax Act, 2025) and not again when it falls due (section 15(3)); relief under section 157(1)(a) (old section
89) by rule 73(1) Table Sl. No. 1 of the Income-tax Rules, 2026, with the Form 39 reminder. Salary paid in arrears has
its own page, salary-arrears-relief-calculator, which works for earlier years only. English only (owner, 26 Dec 2026).
Script: static/t/advance-salary.js. Tests: tests/advance_salary.json.

Read on 2026-12-27:
  - Income-tax Act, 2025 (Gazette of India, 21 August 2025, egazette 265620):
      section 15(1) (Gazette page 37): "The following income shall be chargeable to income-tax under the head
        "Salaries":— (a) any salary due from an employer to an assessee in the tax year, whether paid or not; (b) any
        salary paid or allowed to him in the tax year by or on behalf of an employer though not due or before it
        became due to him; ..."
      section 15(3) (page 37): "If any salary paid in advance is included in the total income of any person for any
        tax year, it shall not be included again in the total income of such person when the salary becomes due."
      section 16(g) (page 37): "salary" includes "any advance of salary".
      section 157(1)(a) (page 186): relief where total income is assessed at a higher rate due to "a sum in the nature
        of arrear or advance salary".
      section 263(1)(c) (pages 291-292): due date of the return; section 392(1) (page 396): tax deducted on salary.
    Finance Act, 2026 (egazette 271439): no amendment of sections 15, 16 or 157 found in the enacted text
    (fa26/fact_txt.txt; its "section 15" amendment is of the CGST Act).
  - Income-tax Rules, 2026, rule 73(1) Table Sl. No. 1: "Any portion of salary received in arrears or in advance ...
      Relief = A-B, if A exceeds B, where – A=C-D; B=Aggregate of E; E=F-G". Step 2: "C = tax on total income of the
      relevant tax year; D= tax on total income, as reduced by the additional salary ...". Step 3: "G = tax payable in
      respect of the total income of each tax year ascertained in Step-1; F= tax payable on the total income of such
      tax year as increased by the amount relating to such tax year". Rule 73(3): Form No. 39 "on or before the due
      date specified under section 263(1)(c)". Rule 73(4): a Government or company (and similar) employee may give
      Form 39 to the employer.
Our readings, hedged on the page: (a) tax is compared before the 4% cess, as the arrears page does; (b) the later
years' slabs are not known yet, so this page uses the 2026-27 slabs (static/tax.js) for them and says so; (c) the age
typed is taken one year higher for each later year; (d) whether a recoverable loan or "advance against salary" is
"advance salary" is not said in section 16(g); the page asks the reader to check with the employer.
"""

VERIFIED = "2026-12-27"
SLUG = "advance-salary-relief-calculator"

ACT = ("Income-tax Act, 2025: section 15(1)(b) and 15(3) and section 16(g), Gazette page 37; section 157 relief, pages 186 "
       "and 187; section 263(1)(c), pages 291 and 292; section 392(1), page 396",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026: no amendment of sections 15, 16 or 157 found",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
RULES = ("Income-tax Rules, 2026, rule 73 (Table Sl. No. 1): relief for salary paid in arrears or in advance; Form 39 (PDF, e-filing portal)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")


def tools(ui):
    fs, seg, fld = ui.fs, ui.seg, ui.fld
    Y = ui.TAX_YEAR
    y0 = int(Y[:4])
    later = [f"{y0 + 1}-{str(y0 + 2)[2:]}", f"{y0 + 2}-{str(y0 + 3)[2:]}"]

    def year(k, yl):
        return fs(f"{yl}: the advance that belongs to that year",
                  fld("adv" + k, "Advance salary for that year", "The part of the advance that would have fallen due in " + yl, "0")
                  + fld("inc" + k, "Your expected total income that year, without the advance",
                        "After the standard deduction and deductions; your best estimate", "10,00,000")
                  + seg("rg" + k, "Regime you expect to use", [("new", "New"), ("old", "Old")]))

    form = (fs(f"This year, {Y}",
               fld("sal", "Your salary this year, without the advance", f"Gross salary for {Y} before the standard deduction", "20,00,000")
               + fld("ded", "Deductions in the old regime", "Sections 123 to 154 (old 80C and the rest); ignored in the new regime", "0")
               + seg("regime", f"Regime for {Y}", [("new", "New"), ("old", "Old")], p="regime")
               + fld("age", f"Your age on 31 March {y0 + 1}", "", "35", p="age"))
            + year("2", later[0]) + year("3", later[1]))
    return [dict(
        slug=SLUG,
        group="salary", order=45, who=["salaried", "govt"],
        name="Advance salary relief calculator",
        blurb="Salary paid before it falls due is taxed in the year you get it. Work out the section 157 relief by rule 73 "
              "and the Form 39 numbers.",
        keywords=["advance salary", "salary in advance", "section 157", "section 89 advance salary", "rule 73", "form 39",
                  "advance salary tax", "relief on advance salary", "form 10e advance"],
        h1="Advance salary relief calculator",
        title=f"Advance salary relief calculator, FY {Y}: section 157 and Form 39",
        desc=f"Got salary in advance in FY {Y}? It is taxed in the year paid. Work out the section 157 relief by rule 73 "
             "and what goes in Form 39.",
        lede="Salary paid before it falls due is taxed in the year you receive it, not again later. If that pushes this "
             "year into a higher slab, rule 73 lets you compare the extra tax now with the extra tax the same pay would "
             "cause in the years it belongs to. Enter the advance and your incomes to see the relief.",
        form=form,
        script="t/advance-salary.js",
        layout="stack",
        example={"sal": "1800000", "regime": "new", "age": "35", "adv2": "600000", "inc2": "600000", "rg2": "new"},
        empty="Enter your salary this year and the advance for each later year to see the relief.",
        out_title="Your relief",
        next=[("joining-and-exit-payment-head-checker", "Joining bonus, non-compete or exit payment: is it salary?", "en"),
              ("salary-arrears-relief-calculator", "Salary paid late: arrears relief calculator"),
              ("retirement-lumpsum-relief-calculator", "Relief on gratuity, compensation or commuted pension", "en"),
              ("8th-pay-commission-salary-estimator", "8th Pay Commission: a what-if on pay and arrears", "en")],  # round-86 8th-pay-commission-salary-estimator
        related=["relief-for-salary-arrears"],
        assume="Information, not advice. The method is rule 73 of the Income-tax Rules, 2026 (Table, Sl. No. 1) under section "
               f"157 of the Income-tax Act, 2025. Tax is compared before the 4% cess. The slabs for years after {Y} are not "
               f"known yet, so the later years use the {Y} slabs; your age is taken one year higher for each later year.",
        sections=[
            ("When advance salary is taxed", ui.bullets([
                "Section 15(1)(b): salary paid or allowed in the tax year, though not due or before it became due, is "
                "taxed under \"Salaries\" in that year. Section 16(g) says salary includes any advance of salary.",
                "Section 15(3): once taxed in the year paid, it is not included again when it falls due.",
                "So an advance for next year's months is added to this year's salary. The employer deducts tax on it "
                "with the rest of your salary (section 392(1)).",
                "A loan from your employer that you repay is not named in section 16(g); whether it is \"advance "
                "salary\" depends on its terms. Ask your employer how it is treated in your Form 16.",
            ])),
            ("How the relief works", ui.steps([
                ("A: tax this year on the advance", "Tax on this year's total income less tax on it without the advance."),
                ("E: tax in each later year on its share", "Tax on that year's total income with its share of the advance, "
                 "less tax on it without. Add these up: that is B."),
                ("Relief = A − B", "If A is not higher than B, there is no relief."),
                ("Claim it with Form 39", "Rule 73(3): furnish Form 39 on or before the due date of your return (section "
                 "263(1)(c)). Rule 73(4): an employee of the Government, a company, a co-operative society, a local "
                 "authority, a university or a similar body may give it to the employer."),
            ])),
            ("Questions", ui.faq([
                ("Is this section 89?", "Section 89 of the Income-tax Act, 1961 is section 157 of the Income-tax Act, 2025, "
                 "and Form 10E is now Form 39 (rule 73). For advances received before 1 April 2026 the old rules apply."),
                ("Which slabs are used for the later years?", f"The slabs for years after {Y} are set by later Finance Acts "
                 f"and are not known yet. This page uses the {Y} slabs for them. Rule 73 uses the tax of that year, so "
                 "check the figure again once that year's slabs are out."),
                ("What income do I enter for a later year?", "Your expected total income for that year after deductions, "
                 "without the advance. Because the advance is not taxed again in that year (section 15(3)), it is left out."),
                ("What if the relief shows nil?", "Then taking the advance this year does not cost more tax than it would "
                 "in the later years, and Form 39 will not help."),
                ("Is my data sent anywhere?", "No. The working runs in your browser; nothing is uploaded."),
            ])),
        ],
        sources=[ACT, FA, RULES],
        verified=VERIFIED,
    )]
