"""Compliance penalty finder: the fee or penalty for a missed filing or a broken rule, with its cap. Where another
calculator already works out the sum (late return, TDS statement, under-reporting penalty), the result links to it
instead of working it out again. Script: static/t/compliance-penalty.js. See _src/TOOLS.md.

Read on 2026-12-25:
  - Income-tax Act, 2025 (Gazette of India, 21 August 2025, egazette 265620), Chapter XIX-F and Chapter XXI:
      section 427 and 428 (Gazette page 449), substituted by the Finance Act, 2026 (below).
      section 430 (Gazette page 449): Aadhaar not intimated under section 262(6): "such fee, as may be prescribed, not
        exceeding ₹1,000".
      section 439(9) and (10) (Gazette page 455): 50% of the tax on under-reported income, 200% for misreporting.
      section 441 (Gazette page 456): "A penalty of ₹25,000 may be imposed ... if he fails to— (a) keep and maintain the
        books of account and other documents as per section 62 ... or (b) retain such books".
      section 448 (Gazette page 458): failure to deduct or pay TDS, "a penalty equal to the tax which such person failed
        to deduct or pay".
      sections 450, 451, 453 (Gazette pages 458 to 459): a penalty equal to the loan or deposit taken, the sum received,
        or the loan or deposit repaid, against sections 185, 186 and 188.
      section 461 (Gazette page 461): late TDS or TCS statement, "not be less than ₹10,000 but which may extend to
        ₹1,00,000"; (2) none if the tax, fee and interest were paid and the statement delivered "before the expiry of one
        month from the time prescribed".
      section 465(1)(d) (Gazette page 462): "a penalty of ₹10,000 for each default or failure" where a person "fails to
        comply with a notice under section 268(1) or 270(8)".
      section 470 (Gazette page 464): no penalty under sections 441, 442, 446 to 463, 465(1)(c), (1)(d), (2), 466 to 468
        "if he proves that there was reasonable cause for the said failure". Section 439 and the fees of Chapter XIX-F are
        not in the list.
      section 471 (Gazette page 465): no penalty order unless the person has been heard.
  - Finance Act, 2026 (egazette 271439; in force 1 April 2026, section 1(2)(a)):
      section 96: new sections 427 and 428. 427(1): "₹200 for every day for which such failure continues" for a
        statement under section 397(3)(b); 427(2)(a): not more than "the amount of tax deductible or collectible";
        427(3): statement of financial transaction or reportable account under section 508(1) late, "₹200 for every day
        ... and such fee shall not exceed a sum of ₹1,00,000". 428(a): return late, "₹1,000, if the total income of such
        person does not exceed ₹5,00,000; and ... ₹5,000, in any other case"; 428(b): a return under section 263(5)
        "beyond nine months from the end of relevant tax year", the same amounts; 428(c): accounts not audited or the
        report not furnished as required under section 63, "₹75,000 for a delay up to one month for which such failure
        continues; and ... ₹1,50,000 thereafter"; 428(d): report under section 172, "₹50,000 for a delay up to one month
        ... and ... ₹1,00,000 thereafter".
      section 100 to 103: sections 443 and 447 omitted, 446 (the old audit penalty) replaced by a crypto-asset statement
        penalty, 454 substituted: "a penalty of ₹1,000 for every day for which such failure continues, beginning from the
        day immediately after the period specified in such notice [under section 508(7)] ... and such penalty shall not
        exceed ₹1,00,000".
      section 104: section 466, "1000" replaced by "25000" (not used here).
  - Income-tax Rules, 2026: rule 158(10), a person who did not intimate Aadhaar under section 262(6)(a) "by 30th June
    2023, shall, at the time of subsequent intimation ... be liable to pay, by way of fee, an amount equal to ₹1,000";
    rule 162, the PAN is inoperative until then.
Not in the Act text, so hedged on the page: how "one month" in section 428(c) and (d) is counted (this page takes up to
30 days), whether a fee can be waived for reasonable cause (section 470 names penalties only), and the 1961 Act numbers
for 271BA, 271FA, 234H, 272A(1)(d) and 271C, given from the 1961 Act as commonly cited (the 1961 text was not re-read).
"""

VERIFIED = "2026-12-25"
SLUG = "compliance-penalty-finder"

ACT = ("Income-tax Act, 2025: sections 427 to 430, fees, Gazette page 449; sections 439 to 471, penalties, Gazette pages "
       "454 to 465", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026, sections 96 and 100 to 103: new sections 427 and 428 (fees for late statements, returns, audit "
      "and section 172 reports), sections 446 and 454 substituted, 447 omitted", "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
RULES = ("Income-tax Rules, 2026, rules 158(10) and 162 (Aadhaar fee, inoperative PAN) (PDF, e-filing portal)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")

# Statutory amounts (Income-tax Act, 2025 as amended by the Finance Act, 2026; rule 158(10)), not Budget figures.
AMT = {
    "day": 200,                 # 427(1) and 427(3): a day
    "sftCap": 100000,           # 427(3): the most
    "noticeDay": 1000,          # 454: a day after the notice period
    "noticeCap": 100000,        # 454: the most
    "audit": [75000, 150000],   # 428(c): up to one month late, then
    "tp": [50000, 100000],      # 428(d): up to one month late, then
    "ret": [1000, 5000],        # 428(a) and (b)
    "retInc": 500000,           # 428(a) and (b): total income up to this pays the lower fee
    "aadhaar": 1000,            # 430 and rule 158(10)
    "books": 25000,             # 441
    "notice": 10000,            # 465(1)(d): each default
    "late461": [10000, 100000],  # 461: a late TDS or TCS statement, from and to
    "month": 30,                # days taken as "one month" in 428(c) and (d) (not in the Act; said on the page)
}

MISSED = [
    ("itr", "Income tax return filed after the due date"),
    ("rev", "Revised return filed more than nine months after the tax year"),
    ("tds", "TDS or TCS statement filed late"),
    ("tdsnd", "TDS not deducted or not paid"),
    ("audit", "Tax audit report late or not filed"),
    ("tp", "Section 172 accountant’s report late (transfer pricing)"),
    ("sft", "Statement of financial transactions (SFT) filed late"),
    ("sftn", "SFT still not filed after a notice"),
    ("aadhaar", "Aadhaar not linked to PAN in time"),
    ("books", "Books of account not kept"),
    ("notice", "Notice under section 268(1) not answered"),
    ("cash", "Cash loan, receipt or repayment over the limit"),
    ("under", "Income under-reported in the return"),
]

CSS = ".cpf-w .fld small{display:block}#trows dd{white-space:normal}"


def tools(ui):
    fld, fs, sel = ui.fld, ui.fs, ui.sel
    form = ('<div class="cpf-w">'
            + fs("What happened",
                 sel("w", "What did you miss?", MISSED, pick="audit")
                 + fld("days", "Days late", "For the tax audit report, the section 172 report and the SFT: days from the "
                       "due date (or from the end of the time in the notice) to the day you file")
                 + fld("amt", "Amount involved", "Total income for a late revised return; the tax not deducted or not paid "
                       "for TDS; the cash amount for a cash loan, receipt or repayment"))
            + "</div>")
    rows = [
        ["Return filed late", "428(a), old 234F", "Fee: ₹1,000 if total income is up to ₹5,00,000, else ₹5,000", "Fixed"],
        ["Revised return after nine months", "428(b)", "Fee: the same ₹1,000 or ₹5,000", "Fixed"],
        ["TDS or TCS statement late", "427(1), old 234E", "Fee: ₹200 a day", "The TDS or TCS in the statement"],
        ["TDS or TCS statement over a month late", "461, old 271H", "Penalty: ₹10,000 to ₹1,00,000", "₹1,00,000"],
        ["Tax audit report late or not filed", "428(c), old 271B", "Fee: ₹75,000 up to one month late, ₹1,50,000 after", "₹1,50,000"],
        ["Section 172 report late", "428(d), old 271BA", "Fee: ₹50,000 up to one month late, ₹1,00,000 after", "₹1,00,000"],
        ["SFT late", "427(3), old 271FA", "Fee: ₹200 a day", "₹1,00,000"],
        ["SFT not filed after a notice", "454, old 271FA", "Penalty: ₹1,000 a day after the notice period", "₹1,00,000"],
        ["Aadhaar not linked to PAN", "430, old 234H", "Fee: ₹1,000 (rule 158(10))", "Fixed"],
        ["Books of account not kept", "441, old 271A", "Penalty: ₹25,000", "Fixed"],
        ["Notice under section 268(1) not answered", "465(1)(d), old 272A(1)(d)", "Penalty: ₹10,000 for each default", "Fixed"],
        ["TDS not deducted or not paid", "448, old 271C", "Penalty: equal to the tax", "The tax"],
        ["Cash loan, receipt or repayment over the limit", "450, 451, 453 (old 271D, 271DA, 271E)", "Penalty: equal to the amount", "The amount"],
        ["Income under-reported", "439, old 270A", "Penalty: 50% of the tax on it, 200% if misreported", "Set by the tax"],
    ]
    return [dict(
        slug=SLUG,
        group="filing", also=["business"], order=59, who=["salaried", "biz", "inv", "senior"],
        name="Compliance penalty finder",
        blurb="Missed a return, a TDS statement, a tax audit or a notice? The fee or penalty, and the most it can be.",
        keywords=["late fee", "penalty", "234e", "234f", "271b", "271a", "271fa", "234h", "272a", "271c", "271d",
                  "271e", "section 427", "section 428", "section 454", "audit fee", "sft late fee", "aadhaar pan fee",
                  "notice not replied", "books of account penalty", "income tax penalty list"],
        h1="Compliance penalty finder",
        title="Income tax fees and penalties for missed filings: amounts and caps",
        desc="Missed a return, TDS statement, tax audit, SFT or notice? The fee or penalty under the Income-tax Act, 2025, "
             "the most it can be, and the section.",
        lede="Pick what you missed and how late you are. You see whether it is a fee or a penalty, the amount, the most "
             "it can be, and the section. Where another calculator works out the full sum, you get a link to it.",
        form=form,
        script="t/compliance-penalty.js",
        data={"amt": AMT},
        example={"w": "audit", "days": "45"},
        empty="Pick what you missed.",
        out_title="Fee or penalty",
        next=[("late-filing-fee-calculator", "Late filing fee and interest calculator"),
              ("tds-late-interest-fee-calculator", "TDS late interest and fee calculator"),
              ("penalty-and-waiver-calculator", "Penalty and waiver calculator"),
              ("high-value-transaction-report-checker", "Which transactions a bank or registrar reports", "en")],  # round-65 high-value-transaction-report-checker
        assume="Takes up to 30 days late as “up to one month” for the tax audit and section 172 report fees. Shows the "
               "law’s amounts; an officer can impose less than the most for some penalties, or none for reasonable cause.",
        css=CSS,
        sections=[
            ("Fees and penalties at a glance", ui.table(["What was missed", "Section", "Amount", "Most it can be"], rows)
             + "<p>Sections of the Income-tax Act, 2025, as the Finance Act, 2026 changed them from 1 April 2026; the old "
               "1961 Act numbers are for reference.</p>"),
            ("Fee or penalty?", ui.bullets([
                "A <b>fee</b> (sections 427 to 430) is due by law once you are late, and is paid before you file. "
                "Section 470’s relief for reasonable cause names penalties, not fees, so as we read the Act a fee is "
                "not excused.",
                "A <b>penalty</b> is imposed by an order, after you have been heard (section 471). For most of the "
                "penalties above, none is imposed if you show reasonable cause for the failure (section 470), such as "
                "illness or a portal failure, with proof.",
                "The Finance Act, 2026 turned the old penalties for a missed tax audit, a missed section 172 report and "
                "a late SFT into fixed fees, from tax year 2026-27.",
                "<b>Which year?</b> The amounts here are for tax year 2026-27 onward. A default for 2025-26 or an earlier year "
                "stays under the 1961 Act’s penalties, even if the order comes now (section 536(2)(d)). For a missed tax audit "
                "that was 0.5% of turnover, at most ₹1,50,000 (old 271B, now section 428(c)), not the fixed fee.",
            ])),
            ("Questions", ui.faq([
                ("How is “one month” counted for the audit fee?", "Section 428(c) charges the lower fee “for a delay up to "
                 "one month”. The Act does not say how a month is counted. This page takes up to 30 days; a delay of 28 "
                 "to 31 days can fall either side depending on the month, so check the dates."),
                ("Does the fee stop if I file?", "Yes. A fee for each day runs until the day you file, up to its cap. A "
                 "fixed fee does not change with the days."),
                ("Can I pay a fee and a penalty for the same thing?", "Sometimes. A late TDS statement carries the fee "
                 "under section 427 and, if it is more than a month late, a penalty under section 461. An SFT still not "
                 "filed after a notice can carry the fee and the section 454 penalty."),
                ("When is it paid?", "A fee is paid before you file the statement or return it is for (section "
                 "427(2)(b) says so for the TDS fee). A penalty is paid once an order asks for it, within the time in the "
                 "notice of demand."),
            ])),
        ],
        sources=[ACT, FA, RULES],
        verified=VERIFIED,
    )]
