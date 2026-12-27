"""UPI turnover checker (round 69, English only): the money in a bank or UPI statement CSV, tagged by the reader as a
sale, family money, a loan, an own transfer, a refund or other money, added up into the year's business turnover and
set against the GST registration limit and the presumptive scheme and tax audit limits. The limits are not typed here:
they come from the shared rules the GST registration checker and the business limits meter use,
TB.gstb.regLimit (static/t/gstb-lib.js, with tools/gst_basics.py GROUPS) and TB.auditRule (static/t/audit-rule.js).
Everything happens in the browser: the file is read with FileReader and never uploaded or saved (every field is
data-nosave).
Script: static/t/upi-turnover.js. It loads static/t/bank-sifter.js (TB.calc["bank-statement-tax-sifter"]: the CSV
reading and column mapping) and static/t/cgi-core.js; the page data carries the sifter's tags and the GST state groups.
Tests: tests/upi_turnover.json. CSS prefix: ut-.

Section numbers, read for this page (2026-12-27) in the local Gazette text of the Income-tax Act, 2025: section 58
("Special provision for computing profits and gains of business or profession on presumptive basis", sub-section (2)
and its Table) and section 63 ("Tax audit", sub-section (1) and its Table); the business limits meter
(tools/business_limits.py) gives the Gazette pages. GST: CGST Act, 2017, section 22, as the GST registration checker."""
import re
from tools import bank_sifter as BS
from tools.business_limits import S_ACT
from tools.gst_basics import GROUPS, S_22

VERIFIED = "2026-12-27"

# The reader's tags: key, label, what to keep as evidence.
TAGS = [
    ("sale", "Sale or fee (business)", "Invoices or bills, and the UPI or payment app’s merchant report"),
    ("family", "Family money or gift", "A note of who sent it and why; for a gift, a short gift letter"),
    ("loan", "Loan received", "The loan agreement or messages, and the repayments from your account"),
    ("own", "Own transfer", "The statement of your other account showing the same amount going out"),
    ("refund", "Refund or reversal", "The original payment and the refund or reversal message"),
    ("other", "Other, not business", "Salary slip, interest certificate or other record of what it was"),
]

CSS = (".ut-t{width:100%;border-collapse:collapse;font-size:.92em}.ut-t td,.ut-t th{padding:4px 6px;border-bottom:1px solid "
       "var(--line,#ddd);text-align:start;vertical-align:top}.ut-t td.n{text-align:end;white-space:nowrap}.ut-w{overflow-x:auto}"
       ".ut-l{margin:6px 0 0;padding-inline-start:20px}")

SAMPLE = "\n".join(["Date,Narration,Ref No,Withdrawal Amt,Deposit Amt,Balance"] + [
    f"{d},{n},R{i},{w},{a}," for i, (d, n, w, a) in enumerate([
        ("05/04/2026", "UPI/RAZORPAY SETTLEMENT/APR W1", "", "185000.00"),
        ("12/04/2026", "UPI/PRIYA SHARMA/ORDER 112", "", "4500.00"),
        ("20/04/2026", "UPI/RAZORPAY SETTLEMENT/APR W3", "", "210000.00"),
        ("02/05/2026", "NEFT/RAMESH KUMAR/FAMILY", "", "50000.00"),
        ("15/05/2026", "UPI/RAZORPAY SETTLEMENT/MAY", "", "640000.00"),
        ("18/05/2026", "UPI/AMIT TRADERS/REFUND ORDER 98", "", "3200.00"),
        ("01/06/2026", "IMPS/SELF/FROM HDFC SB", "", "100000.00"),
        ("10/06/2026", "UPI/RAZORPAY SETTLEMENT/JUN", "", "720000.00"),
        ("22/06/2026", "NEFT/XYZ FINANCE/LOAN DISB", "", "300000.00"),
        ("05/07/2026", "UPI/RAZORPAY SETTLEMENT/JUL", "", "690000.00"),
        ("19/07/2026", "UPI/NEHA GUPTA/PAYMENT", "", "75000.00"),
        ("30/07/2026", "UPI/GROCERY MART", "2400.00", ""),
    ], 1)])


def tools(ui):
    fs, sel, fld = ui.fs, ui.sel, ui.fld
    cols = [("", "Find it for me")]
    states = [("", "Pick your state")] + sorted(ui.C.STATES.items(), key=lambda x: x[1])
    kinds = [("goods", "Selling goods"), ("svc", "Selling services"), ("mixed", "Selling goods and services"),
             ("spec", "A profession on the section 62(4) list"), ("prof", "Another profession or freelancing")]
    form = (
        fs("1. Your bank or UPI statement",
           '<p class="small"><b>Your file never leaves this device.</b> Your browser reads it here; nothing is uploaded, '
           "sent or saved, and it is gone when you close the tab.</p>"
           '<p><label class="btn ut-file">Choose a CSV file<input type="file" class="ut-in" accept=".csv,.txt,text/csv,'
           'text/plain" aria-label="Choose your bank or UPI statement CSV" hidden></label> '
           '<button type="button" class="btn ghost small ut-clear">Clear</button></p>'
           '<p class="small ut-st" role="status" aria-live="polite"></p>'
           + ui.area("csv", "Or paste the statement", "Comma, semicolon or tab separated, with a row of column names",
                     "Date,Narration,Withdrawal,Deposit,Balance", rows=5)
           + sel("yr", "Which tax year", [(y, f"Tax year {y} (1 April to 31 March)") for y in BS.YEARS]
                 + [("all", "All dates in the file")], pick=BS.YEARS[0])
           + fld("me", "Words that mark your own transfers", "Optional. Your name or other bank as it shows in the "
                 "statement; separate with commas", "SELF, HDFC SB", kind="text"))
        + fs("2. Check the columns",
             '<p class="small">We guess them from the column names. Change any that are wrong.</p>'
             + sel("c_date", "Date", cols) + sel("c_desc", "Description (narration)", cols)
             + sel("c_dr", "Money out (withdrawal, debit)", cols) + sel("c_cr", "Money in (deposit, credit)", cols)
             + sel("c_amt", "Or one amount column", cols, "Used only when there are no separate in and out columns")
             + '<input type="hidden" id="tg" data-kind="text" value="">')
        + fs("3. Your business",
             sel("kind", "Your work", kinds, "For the limits that apply to you")
             + sel("state", "Your state or union territory", states, "The GST limit is lower in some states", p="state")
             + fld("cash", "Cash sales not in this statement", "Optional. Takings you did not bank", "")
             + fld("more", "Sales in other accounts or apps", "Optional. Business receipts this file doesn’t have", ""))
    )
    form = re.sub(r"<(input|select|textarea)\b", r"<\1 data-nosave data-noshare", form)

    t = dict(
        slug="upi-turnover-checker", group="business", also=["money"], order=14,
        name="UPI turnover checker",
        title="UPI turnover checker: bank credits, GST and presumptive limits",
        blurb="Tag the money in your bank or UPI statement as sales, family, loans, own transfers or refunds, and see "
              "your business turnover against the GST and presumptive limits.",
        keywords=["upi turnover", "upi payments", "business turnover", "gst limit", "gst registration", "bank credits",
                  "presumptive", "tax audit", "small business", "shop", "freelancer", "own transfer", "csv"],
        h1="UPI turnover checker: how much of your money in is business?",
        lede="Not every UPI or bank credit is a sale. Open your statement as a CSV, tag each credit as a sale, family "
             "money, a loan, an own transfer or a refund, and see your business turnover for the year against the GST "
             "registration and presumptive limits. Read in your browser; nothing is uploaded.",
        desc="UPI turnover checker: tag bank or UPI credits as sales, family money, loans, own transfers or refunds, "
             "and check turnover against GST and tax limits.",
        form=form, script="t/upi-turnover.js", scripts=["t/cgi-core.js", "t/bank-sifter.js", "t/audit-rule.js", "t/gstb-lib.js"],
        css=CSS, layout="stack",
        data=dict(tags=[dict(k=k, say=s, side=d, g=g) for k, s, d, g in BS.TAGS], years=BS.YEARS, groups=GROUPS,
                  ut=[dict(k=k, say=s, keep=e) for k, s, e in TAGS]),
        example={"csv": SAMPLE, "me": "SELF", "kind": "goods", "state": "MH"},
        empty="Choose your statement CSV, paste it, or try the example.",
        out_title="Your business turnover",
        assume="Only the credits you tag as sales count, plus the cash and other sales you enter. Tags are guessed from "
               "the words in each line: check them. Turnover for GST counts every supply under your PAN in the state, "
               "and for income tax all your business receipts, not only this account.",
        small="Information, not advice. A credit you can’t explain is worth a note now, while you remember it.",
        sections=[
            ("Which credits are turnover", ui.table(["Money in", "Turnover?"], [
                ["A customer paying by UPI, card or bank", "Yes: a sale or fee, whatever the app calls it."],
                ["A payment gateway settlement", "Yes, and the gateway’s fee was taken out of it: the sale is the full "
                 "amount billed."],
                ["Family money, a gift or a loan", "No, but keep a note of who sent it and why."],
                ["Moving money between your own accounts", "No. Keep the other account’s statement."],
                ["A refund of something you bought", "No: it is your own money coming back."],
            ])),
            ("Questions", ui.faq([
                ("Is my statement uploaded anywhere?", "No. The page reads the file in your browser and does not save it. "
                 "Closing the tab clears it."),
                ("Where do the limits come from?", "From the same rules as the "
                 f"{ui.tool('gst-registration-checker', 'GST registration checker')} and the "
                 f"{ui.tool('business-limits-meter', 'business limits meter')}: the presumptive scheme (section 58) "
                 "and tax audit (section 63) of the Income-tax Act, 2025, and GST registration (CGST Act section 22)."),
                ("I have two accounts. What then?", "Run each statement, or enter the sales in the other account under "
                 "“Sales in other accounts or apps”. Tag the transfers between them as own transfers."),
            ])),
        ],
        next=[("business-limits-meter", "See every business limit on one meter"),
              ("gst-registration-checker", "Check GST registration in detail"),
              ("presumptive-tax-calculator", "Work out presumptive tax on your turnover")],
        sources=[S_ACT, S_22], verified=VERIFIED,
    )
    return [t]
