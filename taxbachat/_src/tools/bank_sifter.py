"""Bank statement tax sifter: open a bank statement saved as CSV, map its columns, and the page sorts the lines that
matter at tax time (interest, dividends, tax refunds, rent, salary, cash deposits and withdrawals, insurance
premiums, tax paid). You confirm or change each tag; out come the income to report, possible deductions, the items
you may be asked to explain, and a CSV of the tagged lines. Everything happens in the browser: the file is read with
FileReader and never uploaded or saved (every field is data-nosave). English only (round 67).
Script: static/t/bank-sifter.js (CSV reading from static/t/cgi-core.js, TB.cgi.csv/num/date). Tests: tests/bank_sifter.json.
CSS prefix: bs-.

No tax figure is used: the page adds up the statement and says which head or break each line may belong to, with
links to the pages that work out the tax. Which head a line belongs to is the usual reading (interest and dividends
are income from other sources, rent received is income from house property) and the page hedges it: a bank line's
words can be wrong, so the reader confirms each tag. No section numbers are cited here.
"""
import re
import config as C

VERIFIED = "2026-12-26"
PORTAL = "https://www.incometax.gov.in/iec/foportal/"
SRC = [("Income Tax Department e-filing portal (where the AIS and Form 26AS are)", PORTAL)]
Y0 = int(C.TAX_YEAR[:4])
YEARS = [f"{Y0}-{str(Y0 + 1)[2:]}", f"{Y0 - 1}-{str(Y0)[2:]}"]

# key, label, side (cr = money in, dr = money out, "" = either), group (inc = income, ded = possible deduction,
# exp = may need explaining, info = for your records)
TAGS = [
    ("int", "Interest received", "cr", "inc"),
    ("div", "Dividend", "cr", "inc"),
    ("rent", "Rent received", "cr", "inc"),
    ("oth", "Other income (fees, commission, sale proceeds)", "cr", "inc"),
    ("refund", "Income tax refund", "cr", "info"),
    ("sal", "Salary", "cr", "info"),
    ("cashin", "Cash deposit", "cr", "exp"),
    ("big", "Gift, loan or own transfer (keep proof)", "cr", "exp"),
    ("cashout", "Cash withdrawal", "dr", "exp"),
    ("ins", "Insurance premium paid", "dr", "ded"),
    ("rentpaid", "Rent paid", "dr", "ded"),
    ("taxpaid", "Tax paid (advance or self-assessment)", "dr", "info"),
]

CSS = (".bs-t{width:100%;border-collapse:collapse;font-size:.92em}.bs-t td,.bs-t th{padding:4px 6px;border-bottom:1px solid "
       "var(--line,#ddd);text-align:start;vertical-align:top}.bs-t td.n{text-align:end;white-space:nowrap}"
       ".bs-t select{max-width:14em}.bs-w{overflow-x:auto}.bs-l{margin:6px 0 0;padding-inline-start:20px}")

SAMPLE = "\n".join([
    "Txn Date,Narration,Ref No,Withdrawal Amt,Deposit Amt,Balance",
    "02/04/2026,NEFT-ACME TECH PVT LTD-SALARY APR,N123,,96412.00,118402.00",
    "05/04/2026,ATM WDL MG ROAD,A11,8000.00,,110402.00",
    "10/04/2026,ACH D- LIC OF INDIA PREMIUM,L77,23417.00,,86985.00",
    "12/04/2026,UPI-RAVI KUMAR-RENT FOR FLAT 2B,U90,,21500.00,108485.00",
    "15/04/2026,ACH C- INFOSYS LTD DIVIDEND,D14,,1186.50,109671.50",
    "20/04/2026,CASH DEPOSIT BY SELF BNA,C02,,47000.00,156671.50",
    "30/06/2026,SB INT.PD 01-04-2026 TO 30-06-2026,I01,,2318.00,158989.50",
    "15/06/2026,ITD TAX PAYMENT ADVANCE TAX CHALLAN,T15,14200.00,,144789.50",
    "21/07/2026,NEFT-CPC REFUND ITDREFUND AY 2026-27,R21,,6880.00,151669.50",
    "03/08/2026,NEFT-PRIYA SHARMA-GIFT,G03,,140000.00,291669.50",
    "05/08/2026,ACH D- STAR HEALTH INSURANCE,S05,18920.00,,272749.50",
])


def tools(ui):
    fs, sel = ui.fs, ui.sel
    cols = [("", "Find it for me")]
    form = (
        fs("1. Your bank statement",
           '<p class="small"><b>Your file never leaves this device.</b> Your browser reads it here; nothing is uploaded, '
           "sent or saved, and it is gone when you close the tab.</p>"
           '<p><label class="btn bs-file">Choose a CSV file<input type="file" class="bs-in" accept=".csv,.txt,text/csv,'
           'text/plain" aria-label="Choose your bank statement CSV" hidden></label> '
           '<button type="button" class="btn ghost small bs-clear">Clear</button></p>'
           '<p class="small bs-st" role="status" aria-live="polite"></p>'
           + ui.area("csv", "Or paste the statement", "Comma, semicolon or tab separated, with a row of column names",
                     "Date,Narration,Withdrawal,Deposit,Balance", rows=5)
           + sel("yr", "Which dates to count", [("all", "All dates in the file")]
                 + [(y, f"Tax year {y} only (1 April to 31 March)") for y in YEARS], pick="all"))
        + fs("2. Check the columns",
             '<p class="small">We guess them from the column names. Change any that are wrong.</p>'
             + sel("c_date", "Date", cols) + sel("c_desc", "Description (narration)", cols)
             + sel("c_dr", "Money out (withdrawal, debit)", cols) + sel("c_cr", "Money in (deposit, credit)", cols)
             + sel("c_amt", "Or one amount column", cols, "Used only when there are no separate in and out columns")
             + '<input type="hidden" id="ov" data-kind="text" value="">')
    )
    form = re.sub(r"<(input|select|textarea)\b", r"<\1 data-nosave data-noshare", form)

    t = dict(
        slug="bank-statement-tax-sifter", group="filing", also=["money"], order=47,
        name="Bank statement tax sifter",
        blurb="Open your bank statement CSV and pick out interest, dividends, rent, refunds, cash and premiums for your "
              "return. Read in your browser; nothing is uploaded.",
        keywords=["bank statement", "csv", "passbook", "interest", "dividend", "cash deposit", "cash withdrawal",
                  "rent received", "insurance premium", "refund", "what to report", "ais", "income from other sources"],
        h1="Bank statement tax sifter: what in your statement matters for tax",
        lede="A year of bank lines hides the few that matter at tax time: savings and deposit interest, dividends, rent, "
             "a tax refund, large cash deposits, insurance premiums. Open your statement as a CSV and this page sorts "
             "them for you to check. Your file is read in this browser and never uploaded.",
        desc="Open your bank statement CSV in the browser and sort out interest, dividends, rent, cash deposits and "
             "premiums for your return. Nothing is uploaded.",
        form=form, script="t/bank-sifter.js", scripts=["t/cgi-core.js"], css=CSS, layout="stack",
        data=dict(tags=[dict(k=k, say=s, side=d, g=g) for k, s, d, g in TAGS], years=YEARS),
        example={"csv": SAMPLE},
        empty="Choose your statement CSV, paste it, or try the example.",
        out_title="What your statement shows",
        assume="Tags are guesses from the words in each line and can be wrong: check them. Totals are what the "
               "statement shows, not the tax. Interest on a fixed deposit held in another bank, dividends paid to "
               "another account and income paid in cash are not in this statement.",
        small="Information, not advice. Match the totals with your AIS and Form 26AS on the e-filing portal before you "
              "file.",
        sections=[
            ("How to get a CSV of your statement", ui.bullets([
                "In net banking, open the account statement, choose the tax year’s dates (1 April to 31 March) and "
                "download it as CSV or Excel. Most banks offer one of these.",
                "Got Excel only? Open it in Excel, Google Sheets or Numbers and save it as CSV. A PDF statement can’t "
                "be read here.",
                "Several accounts? Run each one, or paste them one after the other with the same columns.",
            ])),
            ("What each tag usually means for your return", ui.table(["Tag", "Usually"], [
                ["Interest, dividends, other income", "Income to report, normally under income from other sources. "
                 "Savings interest may get a deduction: see "
                 + ui.tool("deposit-interest-tax-calculator", "the deposit interest calculator") + "."],
                ["Rent received", "Income from house property, with a standard deduction for repairs."],
                ["Income tax refund", "Not income. Interest paid with a refund is usually income of the year you got it."],
                ["Salary", "Already on your Form 16; shown so you can tick it off."],
                ["Cash deposits, gifts, loans", "Not income in themselves, but large ones are reported to the department "
                 "and may be asked about. Keep a note of where the money came from."],
                ["Cash withdrawals", "Very large withdrawals in a year can attract TDS by the bank; see your Form 26AS."],
                ["Insurance premiums, rent paid", "May give a deduction in the old regime (life and health insurance, "
                 "HRA or rent paid). The new regime allows few deductions."],
                ["Tax paid", "Advance and self-assessment tax you paid: claim it in your return."],
            ]) + "<p>These are the usual cases, not a rule for every line: the same words can mean different things.</p>"),
            ("Questions", ui.faq([
                ("Is my statement uploaded anywhere?", "No. The page reads the file in your browser, does not save it, "
                 "and has no server to send it to. Closing the tab clears it."),
                ("Why is a line I know is interest not tagged?", "Banks word their lines differently. Pick the tag "
                 "yourself in the list of lines; the totals change at once."),
                ("Do I need this if I have the AIS?", "The AIS lists what was reported about you; your statement shows "
                 "what actually came in. Checking both catches gaps either way, such as interest from a bank that "
                 f"did not report it. Then use the {ui.tool('ais-matcher', 'AIS matcher')}."),
            ])),
        ],
        related=["savings-interest-80tta", "deposit-interest-for-seniors-80ttb", "health-insurance-80d", "section-80c"],
        next=[("deposit-interest-tax-calculator", "Work out the tax on your interest"),
              ("ais-matcher", "Match your AIS against what you will report"),
              ("high-value-transaction-report-checker", "Which cash deposits get reported"),
              ("hra-proof-reconciler", "Match your rent paid to your HRA proof"),  # round-68 hra-proof-reconciler
              ("salary-credit-reconciler", "Match salary credits with payslips and Form 16", "en"),  # round-68 salary-credit-reconciler
              ("upi-turnover-checker", "Tag UPI credits and check your business turnover", "en")],  # round-69 upi-turnover-checker
        sources=SRC, verified=VERIFIED,
    )
    return [t]
