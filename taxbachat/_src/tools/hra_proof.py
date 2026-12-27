"""HRA proof reconciler: your monthly rent, the months you rented and your bank statement CSV (the same column mapping
as the bank statement tax sifter). The page finds the rent debit for each month, lists months with no matching
debit, months paid in cash, months with no receipt, whether the landlord's PAN is needed, and builds a proof pack
checklist. Everything happens in the browser: the file is read with FileReader and never uploaded or saved (every
field is data-nosave and data-noshare). English only (round 68).
Script: static/t/hra-proof.js (CSV reading from static/t/cgi-core.js). Tests: tests/hra_proof.json. CSS prefix: hp-.

Figures, each read in the local text:
  - Landlord's PAN above ₹1 lakh of rent a year: Income-tax Rules, 2026, rule 205(2), Table Sl. No. 1, column C:
    "Name, address and Permanent Account Number of the landlord or landlords, where the aggregate rent paid during
    the tax year exceeds ₹ 100000 and relationship with the landlord, if any." (read 27 Dec 2026)
  - Rent TDS by a tenant above ₹50,000 a month: Income-tax Act, 2025, section 393(1) Table item 2(i), "Threshold
    limit: ₹ 50,000 for a month or part of a month" (Gazette text, page 399; read 27 Dec 2026). Shown only as a
    pointer to the rent TDS calculator, which has the detail on who must deduct.
No HRA exemption is worked out here: the HRA calculator does that. Not a Budget figure, so nothing from TB.tax.
"""
import re
import config as C

VERIFIED = "2026-12-27"
Y0 = int(C.TAX_YEAR[:4])
MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
       "November", "December"]
PAN_LIMIT = 100000      # rule 205(2) Table Sl. No. 1: aggregate rent in the tax year above which the landlord's PAN is given
TDS_MONTH = 50000       # section 393(1) Table item 2(i): rent for a month above which a tenant may have to deduct TDS

RULES = ("Income-tax Rules, 2026, rule 205(2), Table Sl. No. 1 (landlord’s name, address and PAN where rent paid in the "
         "tax year exceeds ₹1 lakh), on the e-filing portal", "https://www.incometax.gov.in/iec/foportal/")
ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025), section 393(1) Table item 2(i), page 399: rent "
       "threshold ₹50,000 for a month or part of a month", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")

CSS = (".hp-t{width:100%;border-collapse:collapse;font-size:.92em}.hp-t td,.hp-t th{padding:4px 6px;border-bottom:1px solid "
       "var(--line,#ddd);text-align:start;vertical-align:top}.hp-t td.n{text-align:end;white-space:nowrap}"
       ".hp-t select{max-width:12em}.hp-w{overflow-x:auto}.hp-l{margin:6px 0 0;padding-inline-start:20px}"
       ".hp-ok{color:var(--ok,#1a7f37)}.hp-no{color:var(--bad,#b42318)}")

SAMPLE = "\n".join([
    "Txn Date,Narration,Ref No,Withdrawal Amt,Deposit Amt,Balance",
    f"02/04/{Y0},NEFT-ACME TECH PVT LTD-SALARY APR,N123,,96412.00,118402.00",
    f"05/04/{Y0},UPI-RAVI KUMAR-RENT APR,U01,24000.00,,94402.00",
    f"04/05/{Y0},UPI-RAVI KUMAR-RENT MAY,U02,24000.00,,70402.00",
    f"12/05/{Y0},ATM WDL MG ROAD,A11,8000.00,,62402.00",
    f"06/06/{Y0},UPI-RAVI KUMAR-RENT JUN,U03,24000.00,,38402.00",
    f"05/08/{Y0},UPI-RAVI KUMAR-RENT AUG,U05,12000.00,,26402.00",
    f"03/09/{Y0},UPI-RAVI KUMAR-RENT SEP,U06,24000.00,,2402.00",
])


def _months():
    out, y, m = [], Y0, 4
    for _ in range(12):
        out.append((f"{y}-{m:02d}", f"{MON[m - 1]} {y}"))
        m += 1
        if m > 12:
            m, y = 1, y + 1
    return out


def tools(ui):
    fld, sel = ui.fld, ui.sel
    ms = _months()
    cols = [("", "Find it for me")]
    form = (
        ui.fs("1. Your rent",
              fld("rent", "Rent a month", "What the rent agreement says", "24,000")
              + sel("from", "First month you rented", ms, pick=ms[0][0])
              + sel("to", "Last month you rented", ms, pick=ms[-1][0], small=f"Tax year {C.TAX_YEAR}")
              + sel("pay", "How you usually pay", [("bank", "Bank transfer, UPI or cheque"), ("cash", "In cash"),
                                                   ("mix", "Some months each way")], pick="bank")
              + fld("kw", "Landlord’s name as it shows in your statement", "Optional: a word from the payment lines, "
                    "such as RAVI KUMAR. Blank: we match on the amount", "RAVI KUMAR", kind="text")
              + sel("pan", "Landlord’s PAN", [("have", "I have it"), ("no", "The landlord has no PAN"),
                                             ("ask", "I have not asked yet")], pick="have")
              + sel("rcpt", "Rent receipts you have", [("all", "One for every month"), ("none", "None yet"),
                                                       ("pick", "Some: I will tick them below")], pick="all"))
        + ui.fs("2. Your bank statement (optional)",
                '<p class="small"><b>Your file never leaves this device.</b> Your browser reads it here; nothing is '
                "uploaded, sent or saved, and it is gone when you close the tab.</p>"
                '<p><label class="btn hp-file">Choose a CSV file<input type="file" class="hp-in" accept=".csv,.txt,text/csv,'
                'text/plain" aria-label="Choose your bank statement CSV" hidden></label> '
                '<button type="button" class="btn ghost small hp-clear">Clear</button></p>'
                '<p class="small hp-st" role="status" aria-live="polite"></p>'
                + ui.area("csv", "Or paste the statement", "Comma, semicolon or tab separated, with a row of column names",
                          "Date,Narration,Withdrawal,Deposit,Balance", rows=5)
                + sel("c_date", "Date column", cols) + sel("c_desc", "Description (narration) column", cols)
                + sel("c_dr", "Money out (withdrawal, debit) column", cols)
                + sel("c_amt", "Or one amount column", cols, "Used only when there is no separate money out column")
                + '<input type="hidden" id="mo" data-kind="text" value="">'
                + '<input type="hidden" id="rm" data-kind="text" value="">')
    )
    form = re.sub(r"<(input|select|textarea)\b", r"<\1 data-nosave data-noshare", form)

    t = dict(
        slug="hra-proof-reconciler", group="salary", also=["filing"], order=46,
        name="HRA proof reconciler",
        blurb="Match your rent to your bank statement month by month: missing debits, cash months, receipts and "
              "landlord PAN, with a proof checklist.",
        keywords=["hra proof", "rent proof", "rent receipts", "bank statement", "landlord pan", "hra claim",
                  "form 124", "rent paid in cash", "hra documents", "employer proof submission"],
        h1="HRA proof reconciler: check your rent proof month by month",
        lede="Your employer, or later the department, may ask you to show the rent behind your HRA claim. Enter "
             "your rent and open your bank statement CSV: this page finds the rent debit for each month and lists "
             "the gaps, the cash months, the receipts you still need and whether the landlord’s PAN is needed. "
             "Your file is read in this browser and never uploaded.",
        desc="HRA proof reconciler: match rent to your bank statement CSV month by month; see missing debits, "
             "cash months, receipts and landlord PAN. Nothing uploaded.",
        form=form, script="t/hra-proof.js", scripts=["t/cgi-core.js"], css=CSS, layout="stack",
        data=dict(months=[m for m, _ in ms], names=[n for _, n in ms], panLimit=PAN_LIMIT, tdsMonth=TDS_MONTH),
        example={"rent": "24000", "kw": "RAVI KUMAR", "pay": "mix", "rcpt": "pick", "csv": SAMPLE},
        empty="Enter your monthly rent, then choose your bank statement CSV or paste it, or try the example.",
        out_title="Your rent proof, month by month",
        assume="A month counts as backed by the bank when a debit of about the rent (within 2%), or any debit with "
               "the landlord’s name you typed, is dated in that month or close to it (from the 25th of the month "
               "before to the 10th of the month after). Bank words can mislead: check each month. Rent paid from "
               "another account is not in this statement.",
        small="Information, not advice. Your employer decides what proof it accepts; claim HRA only for rent you "
              "actually paid.",
        sections=[
            ("What makes good HRA proof", ui.bullets([
                "<b>A rent agreement</b> naming you as tenant, the landlord, the address and the rent.",
                "<b>A payment trail.</b> Bank transfers, UPI or cheques to the landlord are the strongest proof, as "
                "each one shows who was paid, how much and when.",
                "<b>Rent receipts</b> signed by the landlord, one a month or a quarter. They matter most for months "
                "paid in cash. Make them with the " + ui.tool("rent-receipt-generator", "rent receipt generator") + ".",
                "<b>The landlord’s PAN</b> once the rent you pay in the tax year is over ₹1 lakh: you give your "
                "employer the landlord’s name, address and PAN, and say whether the landlord is a relative (rule "
                "205(2) of the Income-tax Rules, 2026, Table Sl. No. 1; Form 124). If the landlord has no PAN, "
                "employers usually ask for a written declaration saying so: ask your payroll team.",
                "<b>How much HRA is tax-free</b> is a separate sum, the least of three limits, and only in the old "
                "regime: see the " + ui.tool("hra-calculator", "HRA calculator") + ".",
            ])),
            ("What the gaps usually mean", ui.table(["What the page finds", "Usually"], [
                ["No matching debit", "Paid in cash, from another account (a spouse’s or a joint one), in one "
                 "lump sum, or not paid. Pick which below so the checklist fits."],
                ["Paid in cash", "The signed receipt is the main proof. Keep cash withdrawals of about the rent "
                 "near the date, if you have them."],
                ["Less than the rent", "Part paid, a deduction such as maintenance, or the rest paid another way. "
                 "Claim HRA on the rent you actually paid."],
                ["Rent above ₹50,000 a month", "The tenant may have to deduct TDS on the rent (section 393(1) of "
                 "the Income-tax Act, 2025, Table item 2(i)). See the "
                 + ui.tool("rent-tds-calculator", "rent TDS calculator") + "."],
            ]) + "<p>These are the usual cases, not a rule for every claim.</p>"),
            ("Questions", ui.faq([
                ("Is my statement uploaded anywhere?", "No. The page reads the file in your browser, does not save "
                 "it, and has no server to send it to. Closing the tab clears it."),
                ("Rent goes from my spouse’s account. Does that count?", "Run that account’s statement too, or mark "
                 "the months as “Paid from another account”. Who actually paid the rent can matter for who claims "
                 "the HRA: ask your payroll team or a chartered accountant if it is not you."),
                ("I pay rent to my parents. Is that fine?", "It can be, if the rent is real and they own the home: "
                 "see the " + ui.tool("rent-to-parents-calculator", "rent to parents calculator") + "."),
            ])),
        ],
        related=["hra-exemption", "pay-rent-to-your-parents", "rent-without-hra-80gg"],
        next=[("hra-calculator", "Work out your tax-free HRA"),
              ("rent-receipt-generator", "Make rent receipts for the missing months"),
              ("rent-tds-calculator", "Check TDS on rent above ₹50,000 a month"),
              ("rent-split-and-shared-expense-calculator", "Share the flat? Split the rent and bills", "en"),  # round-84 rent-split-and-shared-expense-calculator
              ("bank-statement-tax-sifter", "Sift the rest of your bank statement")],
        sources=[RULES, ACT], verified=VERIFIED, who=["salaried", "tenant"],
    )
    return [t]
