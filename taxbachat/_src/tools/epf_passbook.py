"""EPF passbook reconciler (round 69, English only): the PF cut on each payslip against the employee share credited in
the EPF passbook, month by month. Shows missing, short and (when the reader gives the day it should be in) late months,
an evidence sheet to download, and two polite letters (payroll, then the employer's head of HR) with the EPFO
grievance route named as plain text. Everything happens in the browser: the passbook is read with FileReader or
pasted, and never uploaded or saved (every field is data-nosave).
Script: static/t/epf-passbook.js (uses TB.cgi from static/t/cgi-core.js for CSV, numbers and dates, the same reader the
bank statement sifter and salary credit reconciler use). Tests: tests/epf_passbook.json. CSS prefix: ep-.

No EPF rate and no due date is typed here: the PF cut is the reader's payslip figure, and the day a deposit should be
in the passbook is the reader's own entry, hedged ("as your employer or EPFO states it"). No tax figure and no section
number is used."""
import re
from tools import bank_sifter as BS

VERIFIED = "2026-12-27"
SRC = [("EPFO: frequently asked questions (passbook, UAN and grievances)", "https://www.epfindia.gov.in/site_en/FAQ.php")]

CSS = (".ep-t{width:100%;border-collapse:collapse;font-size:.92em}.ep-t td,.ep-t th{padding:4px 6px;border-bottom:1px solid "
       "var(--line,#ddd);text-align:start;vertical-align:top}.ep-t td.n{text-align:end;white-space:nowrap}.ep-w{overflow-x:auto}"
       ".ep-l{margin:6px 0 0;padding-inline-start:20px}.ep-m{width:100%;min-height:12em;font:inherit;font-size:.92em}")

ROWS = [("APR-2026", "15/05/2026", 7200, 2200, 1250), ("MAY-2026", "14/06/2026", 7200, 2200, 1250),
        ("JUN-2026", "15/07/2026", 7200, 2200, 1250), ("AUG-2026", "12/09/2026", 7200, 2200, 1250),
        ("SEP-2026", "02/11/2026", 7200, 2200, 1250), ("OCT-2026", "14/11/2026", 6000, 1950, 1250),
        ("NOV-2026", "15/12/2026", 7200, 2200, 1250)]
SAMPLE = "\n".join(["Wage Month,Date of credit,Employee Share,Employer Share,Pension Share"] +
                   [f"{w},{d},{a},{b},{c}" for w, d, a, b, c in ROWS])


def tools(ui):
    fs, sel, fld = ui.fs, ui.sel, ui.fld
    cols = [("", "Find it for me")]
    form = (
        fs("1. Your EPF passbook",
           '<p class="small"><b>Your passbook never leaves this device.</b> Your browser reads it here; nothing is '
           "uploaded, sent or saved, and it is gone when you close the tab.</p>"
           '<p><label class="btn ep-file">Choose a CSV file<input type="file" class="ep-in" accept=".csv,.txt,text/csv,'
           'text/plain" aria-label="Choose your EPF passbook as CSV" hidden></label> '
           '<button type="button" class="btn ghost small ep-clear">Clear</button></p>'
           '<p class="small ep-st" role="status" aria-live="polite"></p>'
           + ui.area("pb", "Or paste or type the passbook lines",
                     "One month a line: wage month, date credited, employee share, employer share, pension share. "
                     "Copy the table from the passbook PDF, or type the months you need",
                     "Apr-2026, 15/05/2026, 7200, 2200, 1250", rows=6)
           + sel("yr", "Which tax year", [(y, f"Tax year {y} (1 April to 31 March)") for y in BS.YEARS]
                 + [("all", "Only the months in the passbook")], pick=BS.YEARS[0]))
        + fs("2. Check the columns",
             '<p class="small">We guess them from the column names. Change any that are wrong.</p>'
             + sel("c_wm", "Wage month", cols, "The month the pay was for; a “Due-Month” is read as the month after it")
             + sel("c_dt", "Date credited", cols)
             + sel("c_ee", "Employee share (your own PF)", cols)
             + sel("c_er", "Employer share (EPF)", cols)
             + sel("c_ps", "Pension share (EPS)", cols))
        + fs("3. Your payslips",
             fld("pf", "PF cut on your payslip, a usual month", "Your own share, the “PF” or “EPF” deduction line", "7,200")
             + ui.area("pfx", "Months with a different PF cut", "One a line, such as: Oct 6,000. Type 0 for a month "
                       "with no pay", "Oct 6,000", rows=3)
             + fld("er", "Employer’s PF and pension a month", "Optional. From your payslip or offer letter, if it shows "
                   "the employer’s share (EPF plus EPS)", "3,450")
             + fld("due", "Day of the next month it should be in your passbook", "Optional. As your employer or EPFO "
                   "states it; we do not assume a day. Blank: no late check", "", dec=True)
             + fld("emp", "Employer’s name", "Optional, for the letters", "Acme Tech Pvt Ltd", kind="text"))
    )
    form = re.sub(r"<(input|select|textarea)\b", r"<\1 data-nosave data-noshare", form)

    t = dict(
        slug="epf-passbook-reconciler", group="schemes", also=["salary"], order=13,
        name="EPF passbook reconciler",
        title="EPF passbook reconciler: payslip PF cut against your passbook",
        blurb="Match the PF cut on your payslips with the EPF passbook, month by month: missing, short and late "
              "deposits, an evidence sheet and polite letters to chase them.",
        keywords=["epf passbook", "pf not credited", "pf missing", "pf deducted not deposited", "employee share",
                  "employer share", "uan", "epfigms", "pf grievance", "payslip pf", "reconcile pf"],
        h1="EPF passbook reconciler: is your PF reaching the fund?",
        lede="Your payslip shows the PF cut from your pay; your EPF passbook shows what reached the fund. Paste the "
             "passbook, enter your payslip PF, and see which months are missing, short or late, with an evidence sheet "
             "and letters to send. Read in your browser; nothing is uploaded.",
        desc="Match the PF cut on your payslips with your EPF passbook month by month: missing, short or late deposits, "
             "evidence and polite letters. Nothing is uploaded.",
        form=form, script="t/epf-passbook.js", scripts=["t/cgi-core.js"], css=CSS, layout="stack",
        data=dict(years=BS.YEARS),
        example={"pb": SAMPLE, "pf": "7200", "pfx": "Oct 6,000", "er": "3450", "due": "15", "emp": "Acme Tech Pvt Ltd"},
        empty="Enter your passbook lines, choose a CSV, or try the example.",
        out_title="Your PF, month by month",
        assume="The employee share in the passbook is matched with the PF cut on your payslip for the same wage month. "
               "A difference of ₹1 is taken as rounding. The reasons are the usual ones, not certain.",
        small="Information, not advice. Ask payroll for the challan details of any month that stays unexplained.",
        sections=[
            ("Why a month can be missing or short", ui.table(["What you see", "Usually because"], [
                ["A month missing, the next with two credits", "Deposited late in one go: the money is there, but late."],
                ["A month missing for good", "Not deposited, or credited to another member ID (an old UAN or a new "
                 "employer’s account)."],
                ["Less than the payslip", "PF worked on a smaller wage than the payslip used, or a part-month entry."],
                ["More than the payslip", "Arrears, a catch-up of an earlier month, or voluntary PF."],
            ])),
            ("Questions", ui.faq([
                ("Where do I get the passbook?", "From the EPFO member passbook service or the UMANG app, after you log "
                 "in with your UAN. Save it as PDF, then copy the table here, or type the months you need."),
                ("Why don’t you tell me the due date?", "This page does not hold an EPF due date. Enter the day your "
                 "employer or EPFO gives, and the page marks months credited after it."),
                ("Is my passbook uploaded?", "No. The page reads it in your browser and does not save it. Closing the tab "
                 "clears it."),
                ("Does this change my tax?", "Your PF cut is still shown in your Form 16. Check the salary side with the "
                 f"{ui.tool('salary-credit-reconciler', 'salary credit reconciler')}."),
            ])),
        ],
        next=[("epf-calculator", "Project your EPF at retirement"),
              ("pf-claim-rejected", "PF claim rejected? What to fix first", "en"),  # round-104
              ("salary-credit-reconciler", "Match your salary credits with payslips", "en"),
              ("payslip-checker", "Check a payslip line by line"),
              ("pf-withdrawal-eligibility-checker", "How much PF you can take out now", "en"),  # round-85
              ("pf-taxable-interest-calculator", "Large VPF? Taxable PF interest year by year", "en"),  # round-74
              ("pf-early-withdrawal-recompute", "Out before five years? The tax, year by year", "en")],  # round-74 pf-early-withdrawal-recompute
        sources=SRC, verified=VERIFIED,
    )
    return [t]
