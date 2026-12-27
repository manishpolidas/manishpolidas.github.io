"""TDS certificates to give out, for the deductor (round 80, English only): each deduction gives a certificate form, a due date, days late and
the most the daily penalty can come to. tds-certificate-tracker is the payee's side; tds-deductor-ledger works out the TDS.
Script: static/t/tds-cert-issue.js. Tests: tests/tds_cert_issue.json. CSS: none.

Read on 27 December 2026:
  - Income-tax Act, 2025 (egazette 265620), section 395(4)(a) and (b), pages 419 to 420: every person deducting or collecting tax, and an
    employer paying it for the employee, issues a certificate "within such period as may be prescribed". Section 465(2)(g), page 462:
    "₹500 for every day during which the following failures continue"; 465(3)(b): not above "the amount of tax deductible or collectible".
    465(4)(d), page 463: imposed by the Joint Director or Joint Commissioner. Section 470, page 464: none on proof of reasonable cause.
    The Finance Act, 2026 changes section 395 only in sub-section (1) and new (6); it does not change 465(2) or (3).
  - Income-tax Rules, 2026 as first notified, rule 215(1) Table: Form 130 by 15 June after the tax year; Forms 131 and 133 "Within fifteen
    days from the due date for furnishing statement" under rule 219; Form 132 within fifteen days from the Form 141 due date. Rule 219(4)
    Table: 31 July, 31 October, 31 January, 31 May. Rule 219(5): Form 141 "within thirty days from the end of the month".
Hedged on the page: how days late are counted (from the day after the due date); one penalty per certificate; one certificate per payee per
period; holidays; later changes to the rules."""
import re

VERIFIED = "2026-12-27"
SLUG = "tds-certificate-issue-planner"
ACT = ("Income-tax Act, 2025: section 395(4), certificates (Gazette pages 419 to 420); section 465(2)(g) and (3)(b), the daily penalty "
       "(page 462); section 470, reasonable cause (page 464)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026, as first notified on 20 March 2026: rule 215, certificate forms and dates; rule 219(4) and (5), statement "
         "dates (Income Tax Department)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")

# kind: (label in the form, short name in the result, certificate form, how its date is found)
KINDS = [
    ("sal", "Salary", "Salary", "130", "year"),
    ("oth", "Contractor, professional, rent, interest, commission...", "Business TDS", "131", "quarter"),
    ("nr", "Payment to a non-resident", "Non-resident", "131", "quarter"),
    ("rent", "House rent, paid by an individual or HUF (Form 141)", "Rent", "132", "month"),
    ("prop", "Property you bought from a resident (Form 141)", "Property", "132", "month"),
    ("big", "Contractor or professional above ₹50 lakh, paid by an individual or HUF (Form 141)", "Large payment", "132", "month"),
    ("vda", "Crypto you bought (Form 141)", "Crypto", "132", "month"),
    ("sen", "Senior citizen’s pension and interest, by a specified bank", "Senior citizen", "130", "year"),
    ("tcs", "Tax you collected from a buyer (TCS)", "TCS", "133", "quarter"),
]


def tools(ui):
    y = ui.TAX_YEAR
    row = (ui.fld("nm_{i}", "Who it is for", "A name or initials. No PAN", "R. Traders", kind="text")
           + ui.sel("kd_{i}", "What the tax was on", [(k[0], k[1]) for k in KINDS], pick="oth")
           + ui.date("dd_{i}", "Date you deducted or collected it", "From 1 April 2026")
           + ui.fld("tx_{i}", "Tax on it", "Sets the most the penalty can be", "20,000")
           + ui.date("gv_{i}", "Date you gave the certificate", "Blank if not yet"))
    form = (ui.rep("ci", "Tax you deducted or collected", row, label="Deduction", add="Add another deduction", least=1, most=60,
                   note="Use the same name each time for the same person. Deductions that share a certificate are added together.")
            + ui.fs("Check on", ui.date("asof", "Date", "Blank is today")))
    form = re.sub(r"<(input|select|textarea)\b", r"<\1 data-nosave", form)
    return [dict(
        slug=SLUG, group="business", also=["filing"], order=46, who=["biz"],
        name="TDS certificates to give out",
        title=f"TDS certificates you must issue: due dates, FY {y}",
        desc=f"Deducted TDS or collected TCS in FY {y}? See which certificate each person gets, the last date for it, how late you are and the "
             "most the penalty can be.",
        blurb="Deducted TDS or collected TCS? Which certificate each person gets, by what date, and the penalty if you are late.",
        keywords=["issue tds certificate", "form 131 due date", "form 130 due date for employer", "form 132", "form 133", "form 16a issue date",
                  "form 16 issue last date", "late tds certificate penalty", "section 395(4)", "rule 215", "deductor certificate"],
        h1="TDS certificates to give out: which form, and by when",
        lede="If you deduct TDS or collect TCS, you must give each person a certificate by a fixed date. Enter what you deducted to get a "
             "dated list, with calendar reminders.",
        form=form, script="t/tds-cert-issue.js",
        data=dict(kinds={k[0]: dict(name=k[2], form=k[3], per=k[4]) for k in KINDS}, day=500),
        example={"nm_1": "R. Traders", "kd_1": "oth", "dd_1": "2026-05-12", "tx_1": "20000", "gv_1": "2026-08-25",
                 "nm_2": "R. Traders", "kd_2": "oth", "dd_2": "2026-08-20", "tx_2": "15000",
                 "nm_3": "A. Mehta", "kd_3": "sal", "dd_3": "2026-11-30", "tx_3": "60000", "asof": "2026-12-27"},
        empty="Enter the date you deducted or collected the tax.",
        out_title="Certificates to give",
        assume="For tax deducted or collected from 1 April 2026. One certificate is counted for each person, form and period, and days late "
               "start the day after the due date. If a last date falls on a holiday, do not count on extra time. What you type is not saved.",
        next=[("tds-statement-correction-window", "Wrong PAN or amount in a filed statement? Last date to fix it", "en"),
              ("tcs-seller-ledger", "Work out the TCS on each sale", "en"),  # round-81 tcs-seller-ledger
              ("tds-deductor-ledger", "Work out the TDS on each payment"),
              ("tds-late-interest-fee-calculator", "Deposit or statement late? Interest and fee")],
        sections=[
            ("Which certificate, and when", ui.table(["What you deducted on", "Certificate", "Last date"], [
                ["Salary, or a senior citizen’s pension and interest at a specified bank", "Form 130", "15 June after the tax year"],
                ["Most other TDS, including to non-residents", "Form 131", "15 August, 15 November, 15 February, 15 June"],
                ["TDS you paid with Form 141: house rent, property, crypto, large payments by an individual", "Form 132",
                 "15 days after the Form 141 due date"],
                ["TCS", "Form 133", "15 August, 15 November, 15 February, 15 June"]])
             + "<p>The four dates are 15 days after each quarterly statement is due. Form 141 is due 30 days after the end of the month of "
             "the deduction.</p>"),
            ("The penalty for a late certificate", "<p>It is ₹500 for each day the failure continues, and not more than the tax itself. It is "
             "not automatic. A Joint Commissioner or Joint Director imposes it, and not if you prove a reasonable cause.</p>"
             "<p>Example: tax of ₹20,000 deducted in May 2026. The certificate was due on 15 August and given on 25 August, which is 10 days late. The most "
             "the penalty can be is ₹5,000. After 40 days it stops growing, at ₹20,000.</p>"),
            ("Before you can issue one", ui.bullets([
                "The certificate has to be generated and downloaded from the tax department’s TDS portal. One you type yourself does not count.",
                "The portal builds it from your statement, so file the statement first.",
                "A digital signature is allowed, but not required.",
                "If the person loses it, you may give a duplicate, marked as a duplicate.",
            ])),
            ("Questions", ui.faq([
                ("An employee left in the middle of the year. When is the certificate due?", "The rule gives the same last date, 15 June after "
                 "the tax year. It covers only the months they worked for you."),
                ("I deducted nothing. Do I give a certificate?", "This page lists certificates only for tax deducted, collected or paid. For an "
                 "employee with no tax deducted, ask your accountant what to give."),
                ("What about tax deducted before 1 April 2026?", "Those certificates are under the 1961 Act, such as Form 16 and Form 16A. They "
                 "are not covered here."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department.",
        sources=[ACT, RULES], verified=VERIFIED,
    )]
