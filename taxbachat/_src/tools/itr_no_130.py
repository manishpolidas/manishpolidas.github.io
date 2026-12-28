"""File your return without Form 130 or Form 16 (round 103, English only): the employer gave no salary TDS certificate. The visitor types payslip
figures and what the tax department's statement shows; the page adds up salary and TDS, lists what is missing or does not match, and drafts a
request to the employer. No tax is worked out here: the income tax calculator does that. No PAN, TAN or name is asked for.
Script: static/t/itr-no-130.js. Tests: tests/itr_no_130.json. CSS prefix: n130-.
Near it, and what each does instead: missing-tds-chaser (TDS missing from the statement, three letters), form-16-reader (reads the certificate),
salary-certificate-correction (compares a certificate with payslips), tds-certificate-tracker (due dates of every certificate). All but the first
and last need the certificate in hand.

Read on 28 December 2026:
  - Income-tax Act, 2025 (egazette 265620), section 395(4)(a), page 419: "Every person deducting or collecting tax shall issue a certificate to the
    deductee or collectee, as the case may be, specifying (i) the amount of tax that has been deducted or collected". So the duty is on a person
    who cut tax. Section 465(2)(g) and (3)(b), page 462: a daily penalty, not above the tax deductible. Section 15(1): salary due "whether
    paid or not". Section 390(5): TDS "paid to the Central Government shall be treated as payment of tax on behalf of the person (a) from whose
    income such tax has been deducted". Section 263(2)(a)(iii), page 292: documents "which may not be furnished along with the return in electronic
    form but shall be produced before the Assessing Officer on demand". Section 536(2)(c), page 491: earlier years stay with the 1961 Act.
  - Income-tax Rules, 2026, as first notified (20 March 2026): rule 203(1), credit "on the basis of information relating to deduction or collection
    of tax furnished by the deductor", and 203(8), with "the information in the return of income in respect of the claim for the credit, subject to
    verification"; rule 215(1) Table Sl. No. 1, Form 130 "By the 15 th of June of the financial year immediately following the tax year"; rule 219(4),
    the January to March statement is due 31 May; rule 245, Form 168.
Hedged on the page: the 1962 Rules (Form 16, its date, and credit for years up to 2025-26) were not read. NEAR is the site's own rounding allowance."""

SLUG = "itr-without-form-130"
VERIFIED = "2026-12-28"
NEAR = 12

ACT = ("Income-tax Act, 2025 (Gazette of India): section 395(4), certificate (page 419); section 465(2), penalty (page 462); section 263(2), papers not sent "
       "with the return (page 292); section 536(2)(c), earlier years (page 491)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026, as first notified on 20 March 2026: rule 203, credit for TDS; rule 215, Form 130; rule 219, TDS statements; rule 245, Form 168 "
         "(Income Tax Department)", "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")
CSS = ".n130-t{width:100%;font:inherit;min-height:17em}.n130-l{margin:6px 0 0;padding-inline-start:20px}.n130-l li{margin:4px 0}"


def tools(ui):
    fs, fld, sel, chk, opt, tool = ui.fs, ui.fld, ui.sel, ui.chk, ui.opt, ui.tool
    form = (
        fs("The year", sel("yr", "Year of the salary", [("", "Choose the year"), ("2026", "2026-27 (Form 130)"), ("2025", "2025-26 (Form 16)"),
                                                        ("2024", "2024-25 (Form 16)")], pick="")
           + fld("wk", "Months you worked for this employer that year", "Blank means the whole year", "12"))
        + ui.rep("ps", "Your payslips",
                 fld("pn_{i}", "How many months look like this", "Blank means 1", "12")
                 + fld("pg_{i}", "Gross pay on each", "Before any deduction. Leave out expenses paid back to you", "1,00,000")
                 + fld("pt_{i}", "TDS on each", "Also called income tax", "6,000"),
                 label="Payslips", add="Add months with different figures", most=12,
                 note="Put months with the same figures in one group.")
        + fs("The tax department’s statement",
             fld("ss", "Salary shown from this employer", "Leave blank if you have not looked yet", "12,00,000")
             + fld("st", "TDS shown from this employer", "0 if the employer is not there at all", "54,000"),
             "Log in to incometax.gov.in and open Form 26AS or the AIS. From 2026-27 the statement is Form 168.")
        + opt("Bonus, perks or another job",
              fld("bon", "Bonus, arrears or other pay not on those slips", "Total for the year")
              + fld("bont", "TDS cut from it")
              + chk("perk", "I had a company car, house or other perk")
              + chk("job2", "I had another employer in the same year"), "If any apply"))
    return [dict(
        slug=SLUG, group="filing", also=["salary"], order=12, who=["salaried", "govt"],
        name="File your return without Form 130 or Form 16",
        title="File ITR without Form 16 or Form 130: what to use",
        blurb="No Form 16 or Form 130 from your employer? Add up salary and TDS from payslips, see what is missing, and get a request to send.",
        desc="No Form 16 or Form 130 from your employer? Add up salary and TDS from your payslips, check them with the tax statement, and get a request to send.",
        keywords=["file itr without form 16", "itr without form 130", "employer not giving form 16", "form 16 not received", "no form 16", "form 16 nahi mila",
                  "salary from payslips itr", "company closed form 16", "old employer form 16", "form 16 request letter"],
        h1="No Form 130 or Form 16? File without it",
        lede="You can still file your return if your employer has not given you this yearly paper. Type the figures from your payslips and from the tax department’s "
             "statement. See your salary and TDS for the year, what is missing or does not match, and a request to send your employer.",
        form=form, script="t/itr-no-130.js", css=CSS, layout="stack", data=dict(near=NEAR),
        example={"yr": "2025", "pn_1": "12", "pg_1": "100000", "pt_1": "6000", "ss": "1200000", "st": "54000"},
        empty="Choose the year, then add the pay and TDS from your payslips.",
        out_title="Your figures without the certificate",
        next=[("change-tax-regime-when-filing", "Employer used the other tax regime? See if you can switch", "en"),  # round-105
              ("income-tax-calculator", "Work out your tax on this salary"),
              ("itr-e-verification-checker", "Not verified the return yet? See the last day", "en"),  # round-104
              ("missing-tds-chaser", "TDS still missing? Follow it up in steps", "en"),
              ("two-employers-tax-calculator", "Two jobs in one year? Add both"),
              ("tds-certificate-tracker", "When is each TDS certificate due?", "en"),
              ("salary-certificate-correction", "The certificate came, but it is wrong", "en")],
        assume=f"You type every figure; the page cannot see your payslips or the statement. A gap of up to ₹{NEAR} is treated as rounding. Salary here is before the standard "
               "deduction, tax-free allowances and other deductions.",
        small="Information, not advice. Not the Income Tax Department. This page does not ask for a PAN, a TAN or a name.",
        sections=[
            ("A worked example", "<p>Ravi’s old employer did not reply about his Form 16 for 2025-26. He has 12 payslips of ₹1,00,000, each with ₹6,000 of TDS.</p>"
             + ui.table(["", "Payslips", "Statement", "Gap"], [["Salary", "12 × ₹1,00,000 = ₹12,00,000", "₹12,00,000", "None"],
                                                               ["TDS", "12 × ₹6,000 = ₹72,000", "₹54,000", "<b>₹18,000 not shown</b>"]])
             + "<p>His salary is clear. But three months of TDS (3 × ₹6,000) are not in the statement. He asks the employer to correct that before he files, because credit for TDS "
               "normally follows the statement.</p>"),
            ("What to use in its place", ui.table(["What the certificate shows", "Where else to find it"], [
                ["Salary for the year", "Your payslips, added up. Check the total with the statement and the salary credits in your bank"],
                ["TDS", "Your payslips, then Form 26AS or Form 168"],
                ["Tax-free part of HRA", f"The {tool('hra-calculator', 'HRA calculator')}, with your rent receipts. Old regime only"],
                ["Your PF, insurance and other deductions", "Payslips and receipts. Most need the old regime"],
                ["Value of a car, house or other perk", "Only the employer can tell you how it was valued. Ask"]])),
            ("What the law says", ui.bullets([
                "<b>The employer’s duty.</b> A person who cuts tax must give a certificate of it (section 395(4) of the Income-tax Act, 2025). If it does not, the department can charge a "
                "penalty for each day (section 465(2)). That money does not come to you.",
                "<b>Its date.</b> Form 130 is due by 15 June after the tax year ends (rule 215(1), as first notified).",
                "<b>If no tax was cut,</b> that duty does not apply. Ask for a yearly salary statement instead.",
                "<b>Credit for TDS</b> is given on what the employer reported and what you claim in your return, and it can be checked (rule 203).",
                "<b>Papers.</b> You do not send the certificate with an online return. Keep your payslips: the tax officer can ask for them (section 263(2)).",
                "<b>Earlier years.</b> For 2025-26 and before, the certificate is Form 16 and the 1961 Act still applies (section 536(2)(c)). We did not read the old rules behind Form 16, so ask "
                "the employer or a chartered accountant if a date matters."])),
            ("Questions", ui.faq([
                ("My company has closed, or will not answer. Can I still file?", "Yes. Use your payslips, bank credits and the statement. Keep copies of your requests. If the TDS is not in the "
                 f"statement, see the {tool('missing-tds-chaser', 'missing TDS page')} for what to do next."),
                ("The statement shows less TDS than my payslips. Which do I claim?", "Try to get it corrected first. You can claim what was really cut and keep the payslips as proof, but the "
                 "part that is not in the statement may be refused at first."),
                ("The statement shows more salary than my payslips.", "Look for a bonus, arrears, leave pay or a perk. Do not leave it out: a lower figure in your return can bring a query."),
                ("Should I wait for the certificate?", f"Not past your last date to file. See the {tool('tax-time-limits-checker', 'last date for your return')}. If the certificate comes later and "
                 "shows something else, you may be able to correct the return."),
                ("Is anything I type sent?", "No. The figures stay in this browser. Start again clears them.")])),
        ],
        sources=[ACT, RULES], verified=VERIFIED,
    )]
