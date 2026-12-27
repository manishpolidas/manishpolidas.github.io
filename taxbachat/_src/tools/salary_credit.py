"""Salary credit reconciler (round 68, English only): the salary credits in a bank statement CSV against the net pay on each
payslip and the Form 16 (Form 130) totals. Month by month gaps with the likely reasons (timing, arrears, bonus,
reimbursements, recoveries, two employers), and the year against Form 16: gross salary less TDS less other payroll
deductions. Everything happens in the browser: the file is read with FileReader and never uploaded or saved (every field
is data-nosave).
Script: static/t/salary-credit.js. It loads static/t/bank-sifter.js (TB.calc["bank-statement-tax-sifter"]: the CSV
reading, column mapping and salary tagging) and static/t/cgi-core.js; the page data carries the sifter's tags for it.
Tests: tests/salary_credit.json. CSS prefix: sc-.

No tax figure and no section number is used: the page compares amounts the reader gives it. The reasons are the usual
ones and are worded as likely, not certain."""
import re
from tools import bank_sifter as BS

VERIFIED = "2026-12-27"
SRC = [("Income Tax Department e-filing portal (Form 16 and Form 26AS details)", BS.PORTAL)]

CSS = (".sc-t{width:100%;border-collapse:collapse;font-size:.92em}.sc-t td,.sc-t th{padding:4px 6px;border-bottom:1px solid "
       "var(--line,#ddd);text-align:start;vertical-align:top}.sc-t td.n{text-align:end;white-space:nowrap}.sc-w{overflow-x:auto}"
       ".sc-l{margin:6px 0 0;padding-inline-start:20px}")

SAMPLE = "\n".join(["Txn Date,Narration,Ref No,Withdrawal Amt,Deposit Amt,Balance"] + [
    f"{d},{n},R{i},,{a},"
    for i, (d, n, a) in enumerate([
        ("30/04/2026", "NEFT-ACME TECH PVT LTD-SALARY APR", "96412.00"),
        ("30/05/2026", "NEFT-ACME TECH PVT LTD-SALARY MAY", "96412.00"),
        ("30/06/2026", "NEFT-ACME TECH PVT LTD-SALARY JUN", "96412.00"),
        ("31/07/2026", "NEFT-ACME TECH PVT LTD-SALARY JUL", "96412.00"),
        ("31/08/2026", "NEFT-ACME TECH PVT LTD-SALARY AUG", "96412.00"),
        ("30/09/2026", "SB INT.PD 01-07-2026 TO 30-09-2026", "1840.00"),
        ("02/10/2026", "NEFT-ACME TECH PVT LTD-SALARY SEP", "96412.00"),
        ("31/10/2026", "NEFT-ACME TECH PVT LTD-SALARY OCT", "96412.00"),
        ("30/11/2026", "NEFT-ACME TECH PVT LTD-SALARY NOV", "96412.00"),
        ("30/11/2026", "NEFT-ACME TECH PVT LTD-ARREARS", "25000.00"),
        ("31/12/2026", "NEFT-ACME TECH PVT LTD-SALARY DEC", "96412.00"),
        ("31/12/2026", "NEFT-ACME TECH PVT LTD-REIMB TRAVEL", "8000.00"),
        ("31/01/2027", "NEFT-ACME TECH PVT LTD-SALARY JAN", "96412.00"),
        ("28/02/2027", "NEFT-ACME TECH PVT LTD-SALARY FEB", "91412.00"),
        ("31/03/2027", "NEFT-ACME TECH PVT LTD-SALARY MAR", "96412.00"),
    ], 1)])


def tools(ui):
    fs, sel, fld = ui.fs, ui.sel, ui.fld
    cols = [("", "Find it for me")]
    form = (
        fs("1. Your bank statement",
           '<p class="small"><b>Your file never leaves this device.</b> Your browser reads it here; nothing is uploaded, '
           "sent or saved, and it is gone when you close the tab.</p>"
           '<p><label class="btn sc-file">Choose a CSV file<input type="file" class="sc-in" accept=".csv,.txt,text/csv,'
           'text/plain" aria-label="Choose your bank statement CSV" hidden></label> '
           '<button type="button" class="btn ghost small sc-clear">Clear</button></p>'
           '<p class="small sc-st" role="status" aria-live="polite"></p>'
           + ui.area("csv", "Or paste the statement", "Comma, semicolon or tab separated, with a row of column names",
                     "Date,Narration,Withdrawal,Deposit,Balance", rows=5)
           + sel("yr", "Which tax year", [(y, f"Tax year {y} (1 April to 31 March)") for y in BS.YEARS]
                 + [("all", "All dates in the file")], pick=BS.YEARS[0])
           + fld("emp", "Employer’s name as it shows in the statement", "Optional. A word from the line, such as ACME. "
                 "Two employers? Separate them with a comma", "ACME", kind="text"))
        + fs("2. Check the columns",
             '<p class="small">We guess them from the column names. Change any that are wrong.</p>'
             + sel("c_date", "Date", cols) + sel("c_desc", "Description (narration)", cols)
             + sel("c_dr", "Money out (withdrawal, debit)", cols) + sel("c_cr", "Money in (deposit, credit)", cols)
             + sel("c_amt", "Or one amount column", cols, "Used only when there are no separate in and out columns")
             + '<input type="hidden" id="ov" data-kind="text" value="">')
        + fs("3. Your payslips and Form 16",
             fld("net", "Net pay on your payslip, a usual month", "The amount paid to the bank", "96,412")
             + ui.area("netx", "Months with a different net pay", "One a line, such as: Feb 91,412", "Feb 91,412", rows=3)
             + fld("f16g", "Form 16: gross salary", "Part B, gross salary (Form 16 or Form 130)", "15,00,000")
             + fld("f16t", "Form 16: TDS for the year", "Part A, total tax deducted", "2,00,000")
             + fld("f16d", "Other payroll deductions for the year", "Your PF, professional tax, and the like, from the "
                   "March payslip’s year-to-date column", "1,48,056"))
    )
    form = re.sub(r"<(input|select|textarea)\b", r"<\1 data-nosave data-noshare", form)

    t = dict(
        slug="salary-credit-reconciler", group="filing", also=["salary"], order=48,
        name="Salary credit reconciler",
        title="Salary credit reconciler: bank credits against payslips and Form 16",
        blurb="Match the salary credits in your bank statement CSV with your payslips and Form 16, month by month, with "
              "the likely reason for each gap.",
        keywords=["salary credit", "bank statement", "payslip", "net pay", "form 16", "form 130", "reconcile salary",
                  "arrears", "reimbursement", "two employers", "salary mismatch", "csv"],
        h1="Salary credit reconciler: bank, payslips and Form 16",
        lede="Your bank shows what was paid, your payslips what payroll worked out, your Form 16 the year’s totals. Open "
             "your statement as a CSV, enter your net pay and Form 16 totals, and see month by month where they differ "
             "and why that usually happens. Read in your browser; nothing is uploaded.",
        desc="Match the salary credits in your bank statement with your payslip net pay and Form 16 totals, month by "
             "month, with likely reasons. Nothing is uploaded.",
        form=form, script="t/salary-credit.js", scripts=["t/cgi-core.js", "t/bank-sifter.js"], css=CSS, layout="stack",
        data=dict(tags=[dict(k=k, say=s, side=d, g=g) for k, s, d, g in BS.TAGS], years=BS.YEARS),
        example={"csv": SAMPLE, "emp": "ACME", "net": "96412", "netx": "Feb 91,412", "f16g": "1500000", "f16t": "200000",
                 "f16d": "148056"},
        empty="Choose your statement CSV, paste it, or try the example.",
        out_title="Your salary, month by month",
        assume="Salary lines are picked from words such as salary or payroll, or your employer’s name: check them. "
               "A credit is counted in the month it reached the bank. The reasons are the usual ones, not certain.",
        small="Information, not advice. If a gap stays unexplained, ask payroll for the month’s working.",
        sections=[
            ("Why the bank and your payslip differ", ui.table(["What you see", "Usually because"], [
                ["A month with no credit, the next with two", "Pay arrived a day or two late or early: timing, not a gap."],
                ["More in the bank than the payslip", "Arrears, a bonus or a reimbursement paid as a separate credit."],
                ["Less in the bank", "A loan or advance recovered, notice pay, or a deduction made after the payslip."],
                ["Bank total above Form 16 net", "Reimbursements that are not salary, last year’s March pay credited in "
                 "April, or a second employer not in this Form 16."],
                ["Bank total below Form 16 net", "Perquisites taxed but not paid in cash (shares, a car, a flat), this "
                 "year’s March pay credited in April, or deductions not entered."],
            ])),
            ("Questions", ui.faq([
                ("Is my statement uploaded anywhere?", "No. The page reads the file in your browser and does not save it. "
                 "Closing the tab clears it."),
                ("I changed jobs this year. What then?", "Each employer gives its own Form 16. Enter both names, separated "
                 "by a comma, and add the two Form 16 totals together."),
                ("Why does Form 16 matter more than the bank?", "Your return is filed on the salary in Form 16 and the TDS in "
                 f"Form 26AS. Check the TDS with the {ui.tool('form-16-reader', 'Form 16 reader')}."),
            ])),
        ],
        next=[("payslip-checker", "Check a payslip line by line"),
              ("form-16-reader", "Read your Form 16 and match the TDS"),
              ("bank-statement-tax-sifter", "Sift the rest of your statement for interest and dividends"),
              ("epf-passbook-reconciler", "Match the PF cut on your payslips with the EPF passbook", "en")],  # round-69 epf-passbook-reconciler
        sources=SRC, verified=VERIFIED,
    )
    return [t]
