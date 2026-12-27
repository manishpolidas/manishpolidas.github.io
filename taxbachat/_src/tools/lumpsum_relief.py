"""Retirement lump-sum relief calculator: relief under section 157(1) of the Income-tax Act, 2025 (old section 89) on
taxable gratuity, compensation on termination of employment, or commuted pension, by the average-rate method of rule 73
of the Income-tax Rules, 2026 (Table, Sl. No. 2 to 5). Salary and family pension arrears (Sl. No. 1) have their own page,
salary-arrears-relief-calculator. English only (owner, 26 Dec 2026). Script: static/t/lumpsum-relief.js.
Tests: tests/lumpsum_relief.json.

Read on 2026-12-26:
  - Income-tax Act, 2025 (Gazette of India, 21 August 2025, egazette 265620):
      section 157(1) (Gazette page 186): "Where the total income of an assessee is assessed at a rate higher than the
        rate at which it would otherwise have been assessed, due to the following receipts,— (a) a sum in the nature of
        arrear or advance salary; or (b) salary for more than twelve months in any one tax year; or (c) a payment in the
        nature of "profits in lieu of salary" under section 18(1); or (d) arrears of "family pension" ... the Assessing
        Officer shall on an application made to him by the assessee in this behalf, grant such relief, as may be
        prescribed."
      section 157(2) (Gazette page 187): "No relief shall be granted on any income on which deduction has been claimed by
        the assessee in section 19(1)(Table: Sl. No. 12) for any amount mentioned therein, for such, or any other, tax
        year."
      section 19(1) Table Sl. No. 12 (Gazette page 43): "Amount received or receivable on voluntary retirement or
        termination of service under a scheme or schemes of voluntary retirement".
      section 392(1) (Gazette page 396): the employer deducts tax on salary.
    Finance Act, 2026 (egazette 271439): no amendment of section 157 or of section 19(1) Table Sl. No. 12 found in the
    enacted text (fa26/fact.html; its own section 157 amends section 13).
  - Income-tax Rules, 2026, rule 73(1) Table:
      Sl. No. 2: "Gratuity received in respect of past services extending over a period of greater than or equal to five
        years but less than fifteen years." "Relief = G x (R1 -RAvg), if R1 exceeds R Avg ... R1 = average rate of tax
        on the total income including gratuity amount received in Y1: RAvg = ( R2+R3)/2; R2 = average rate of tax on
        the total income for Y2 as increased by one-half of the gratuity received ..."
      Sl. No. 3: "Gratuity received in respect of past services extending over a period of not less than fifteen
        years." RAvg = (R2+R3+R4)/3, each year "increased by one-third of the gratuity".
      Sl. No. 4: "Compensation received from the employer or the former employer at or in connection with the
        termination of employment after continuous service for not less than three years and where the unexpired
        portion of term of employment is also not less than three years". "Relief = C x (R1-RAvg)", thirds over Y2-Y4.
      Sl. No. 5: "Commutation of pension received". "Relief = P x (R1-RAvg)", thirds over Y2-Y4.
      rule 73(2): "In case of any other receipts, the Board may, having regard to the circumstances of the case, allow
        such relief as it deems fit."
      rule 73(3): "To claim relief under section 157(1), the assessee shall furnish the particulars specified in Form
        No. 39 on or before the due date specified under section 263(1)(c)."
      rule 73(4): a Government servant or an employee in a company, co-operative society, local authority, university,
        institution, association or body "may furnish the particulars specified in Form No. 39 to the person
        responsible for making the payment referred to in section 392(1)".
Our readings, hedged on the page: (a) "average rate of tax" is worked on tax before the 4% cess (as the arrears page and
Form 10E practice do), and the saving is shown with cess; (b) the age typed is taken one year lower for each earlier
year; (c) years of service are taken as typed (how a part year counts is not said in rule 73); (d) section 157(2) is
read as: once the VRS deduction is claimed for any year, no relief for that lump sum; (e) which of 157(1)(a)-(d) a
gratuity or commuted pension falls under is not said in the Act; rule 73 lists them, so the page relies on the rule;
(f) leave encashment and other lump sums are not in the rule 73 Table (rule 73(2): the Board may allow relief);
(g) the earlier years' tax uses this site's slabs for 2023-24 to 2025-26 (static/tax.js) on total income as typed.
"""

VERIFIED = "2026-12-26"
SLUG = "retirement-lumpsum-relief-calculator"

ACT = ("Income-tax Act, 2025: section 157 relief when salary is paid in arrears or in advance, Gazette pages 186 and 187; "
       "section 19(1) Table Sl. No. 12, page 43; section 392(1), page 396",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026: no amendment of section 157 found",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
RULES = ("Income-tax Rules, 2026, rule 73: relief for gratuity, compensation and commuted pension; Form 39 (PDF, e-filing portal)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")

CSS = (".lsr .seg button{white-space:normal;height:auto;min-height:40px;padding:6px 8px;line-height:1.25}"
       ".lsr-r{margin:6px 0;padding-inline-start:22px}.lsr-r li{margin:6px 0}")


def tools(ui):
    fs, seg, chk, fld = ui.fs, ui.seg, ui.chk, ui.fld

    def year(k, label, ph):
        return fs(label,
                  fld("inc" + k, "Total income that year", "After the standard deduction and deductions, as in that year’s return", ph)
                  + seg("rg" + k, "Regime you used that year", [("new", "New"), ("old", "Old")]))

    form = ('<div class="lsr">'
            + fs("The lump sum, received in 2026-27",
                 seg("kind", "What was it?", [("grat", "Gratuity"), ("comp", "Compensation on termination of the job"),
                                              ("comm", "Commuted pension")])
                 + fld("amt", "Taxable part of it", "Only the part that is taxed, after the tax-free part under section 19; "
                       "the gratuity calculator works this out for gratuity", "6,00,000")
                 + fld("yrs", "Years of service", "With the employer that paid it. Needed for gratuity and compensation", "16", dec=True)
                 + fld("unex", "Years left on the term when it ended", "Compensation only: the unexpired part of the term of employment", "0", dec=True)
                 + chk("vrs", "I claimed the voluntary retirement deduction",
                       "Section 19(1) Table Sl. No. 12 (old 10(10C)), for this or any other year"))
            + fs("This year, 2026-27",
                 fld("inc1", "Your total income without the lump sum", "After the standard deduction and deductions", "20,00,000")
                 + seg("rg1", "Regime this year", [("new", "New"), ("old", "Old")], p="regime")
                 + fld("age", "Your age on 31 March 2027", "", "60", p="age"))
            + year("2", "2025-26, the year before", "10,00,000")
            + year("3", "2024-25", "10,00,000")
            + year("4", "2023-24 (not needed for gratuity under 15 years)", "10,00,000")
            + "</div>")
    return [dict(
        slug=SLUG,
        group="salary", order=44, who=["salaried", "govt", "senior"],
        name="Retirement lump sum relief calculator",
        blurb="Relief under section 157 on taxable gratuity, compensation on termination or commuted pension, by the "
              "average-rate method of rule 73, with the Form 39 reminder.",
        keywords=["section 89 gratuity", "section 157", "rule 73", "form 39", "relief on gratuity", "relief on commuted pension",
                  "termination compensation relief", "retrenchment compensation tax relief", "average rate of tax",
                  "rule 21a", "form 10e gratuity"],
        h1="Relief on gratuity, termination compensation and commuted pension",
        title="Retirement lump sum relief: gratuity, compensation, commuted pension (section 157)",
        desc="Taxable gratuity, compensation on termination or commuted pension in 2026-27? Work out the section 157 relief "
             "by rule 73's average rates.",
        lede="A lump sum paid when a job ends can push one year’s income into a higher slab. Rule 73 lets you compare this "
             "year’s average rate of tax with the average of the earlier years, each with a share of the lump sum added, "
             "and claim the difference as relief. Enter the lump sum and your incomes to see it.",
        form=form,
        script="t/lumpsum-relief.js",
        layout="stack",
        example={"kind": "grat", "amt": "600000", "yrs": "16", "inc1": "2000000", "rg1": "new", "age": "60",
                 "inc2": "1000000", "rg2": "new", "inc3": "1000000", "rg3": "new", "inc4": "1000000", "rg4": "new"},
        empty="Enter the taxable lump sum and your incomes to see the relief.",
        out_title="Your relief",
        next=[("retirement-path", "Retiring soon: what you will get and what to do", "en"),  # round-90
              ("salary-arrears-relief-calculator", "Salary arrears relief calculator"),
              ("gratuity-calculator", "Gratuity calculator: the tax-free part"),
              ("full-and-final-settlement-calculator", "Full and final settlement calculator"),
              ("leave-encashment-calculator", "Leave encashment calculator"),
              ("vrs-exemption-calculator", "VRS exemption calculator: voluntary retirement pay", "en"),  # round-73 vrs-exemption-calculator
              ("retrenchment-compensation-calculator", "Retrenchment compensation calculator: the exempt part", "en"),  # round-73 retrenchment-compensation-calculator
              ("advance-salary-relief-calculator", "Salary paid in advance: relief calculator", "en"),  # round-73 advance-salary-relief-calculator
              ("joining-and-exit-payment-head-checker", "Joining bonus, non-compete or exit payment: is it salary?", "en")],  # round-73 joining-and-exit-payment-head-checker
        related=["relief-for-salary-arrears", "gratuity", "retrenchment-compensation", "commuted-pension"],
        assume="Information, not advice. The method is rule 73 of the Income-tax Rules, 2026 (Table, Sl. No. 2 to 5) under "
               "section 157 of the Income-tax Act, 2025. Average rates use tax before the 4% cess, from this site's slab "
               "data for each year; the saving is shown with cess. Your age is taken one year lower for each earlier year. "
               "Only the taxable part of the lump sum is used: work out the tax-free part first.",
        css=CSS,
        sections=[
            ("Which lump sums, and over how many years", ui.table(["Receipt", "Condition in rule 73", "Earlier years used", "Share added each year"], [
                ["Gratuity", "Past service of five years or more but under fifteen (Sl. No. 2)", "Two", "One half"],
                ["Gratuity", "Past service of fifteen years or more (Sl. No. 3)", "Three", "One third"],
                ["Compensation on termination", "Continuous service of at least three years, and at least three years of the "
                 "term still unexpired (Sl. No. 4)", "Three", "One third"],
                ["Commuted pension", "None stated (Sl. No. 5)", "Three", "One third"],
            ]) + "<p>Salary or family pension paid in arrears is Sl. No. 1, worked on the "
               + ui.tool("salary-arrears-relief-calculator", "salary arrears relief calculator") + ". For any other "
               "receipt, rule 73(2) says the Board may allow such relief as it deems fit.</p>"),
            ("How the relief works", ui.steps([
                ("R1: this year's average rate", "Tax on this year's total income with the lump sum, divided by that income."),
                ("R2, R3 (and R4): the earlier years' average rates", "For each earlier year, add a half or a third of the lump "
                 "sum to that year's total income, and divide the tax on it by that income."),
                ("RAvg", "The average of R2, R3 and, where used, R4."),
                ("Relief", "The lump sum × (R1 − RAvg), if R1 is higher. If not, there is no relief."),
                ("Claim it with Form 39", "Rule 73(3): furnish Form 39 on or before the due date of your return (section "
                 "263(1)(c)). Rule 73(4): an employee of the Government, a company, a co-operative society, a local "
                 "authority, a university or a similar body may give it to the employer, who deducts the tax on salary."),
            ])),
            ("When there is no relief", ui.bullets([
                "You claimed the voluntary retirement deduction (section 19(1) Table Sl. No. 12, old 10(10C)): section 157(2) "
                "says no relief is granted on income on which that deduction was claimed, for such or any other tax year.",
                "Gratuity for under five years of service, or compensation without three years of service and three years "
                "of the term left: not in the rule 73 Table.",
                "This year's average rate is not higher than the earlier years' average, for example when the earlier "
                "years' incomes were higher.",
                "The lump sum is fully tax-free: there is nothing to relieve.",
            ])),
            ("Questions", ui.faq([
                ("Is this section 89?", "Section 89 of the Income-tax Act, 1961 is section 157 of the Income-tax Act, 2025, "
                 "and Form 10E is now Form 39 (rule 73). For lump sums received before 1 April 2026 the old rules and Form "
                 "10E apply."),
                ("Which amount do I enter?", "Only the taxable part. Work out the tax-free part first: the "
                 + ui.tool("gratuity-calculator", "gratuity calculator") + " does it for gratuity; for commuted pension and "
                 "retrenchment compensation see the guides linked below."),
                ("What income do I enter for earlier years?", "The total income as filed (after deductions), without any "
                 "share of this lump sum; the page adds the share."),
                ("Does it cover leave encashment?", "Leave encashment is not in the rule 73 Table. See the "
                 + ui.tool("leave-encashment-calculator", "leave encashment calculator") + " for its tax-free part."),
                ("What should I check?", "How a part year of service is counted, and whether \"average rate\" includes the "
                 "cess, are not spelt out in rule 73; this page uses the years you type and tax before cess. Check Form 39 "
                 "on the e-filing portal before you file."),
                ("Is my data sent anywhere?", "No. The working runs in your browser; nothing is uploaded."),
            ])),
        ],
        sources=[ACT, FA, RULES],
        verified=VERIFIED,
    )]
