"""Unpaid dues deduction checker: which business costs that count only when paid (section 37 of the Income-tax Act,
2025, old 43B) and employees' own PF and ESI contributions (section 29(1)(e), old 36(1)(va)) are deductible in tax
year 2026-27, which move to the year they are paid, and which are lost; the tax effect and the next date to pay by.
Script: static/t/unpaid-dues.js. English only (round 65).

Rules (local copy of the Act as published in the Gazette, and of the Finance Act, 2026; read 2026-12-26):
- 37(1), Gazette page 63: the sums in 37(2) "shall be allowed as a deduction ... only in the tax year in which such
  sums are actually paid irrespective of ... (c) the tax year in which the liability was incurred".
- 37(2)(a) to (g), pages 63 to 64: (a) tax, duty, cess, surcharge or fee; (b) the employer's contribution to a
  provident, superannuation, gratuity or employee welfare fund; (c) leave encashment; (d) any sum in section 32(a)
  (bonus or commission to an employee, page 53); (e) interest on loans from specified financial entities (37(7));
  (f) Indian Railways for use of railway assets; (g) a micro or small enterprise paid beyond section 15 of the MSMED
  Act.
- 37(3), page 64: (a) to (f), not (g), "paid after the end of the tax year in which the liability was incurred, but on
  or before the due date of filing of return of income under section 263(1) for such tax year" are allowed in that year.
- 37(4), page 64: interest converted into a loan, debenture or other deferred instrument is not deemed actually paid.
- 37(5): a sum allowed in the year the liability was incurred is not allowed again when paid. 37(6): section 37 does
  not apply to employees' contributions (section 2(49)(o), page 14: PF, superannuation, ESI and other welfare funds).
- 29(1)(e), page 51, as substituted by section 39 of the Finance Act, 2026 (in force 1 April 2026, its section
  1(2)(a)): the employees' contribution is deductible "if it is credited by the assessee to the account of the
  employee in the relevant fund or funds, on or before the due date of filing of return of income under section 263(1)
  for the tax year". As enacted, the clause asked for the fund's own due date and kept section 37 out.
- 263(1)(c), as substituted by the Finance Act, 2026: 31 August (business, no audit), 31 October (audit or a company),
  30 November (a section 172 transfer pricing report). The dates come from tools/tax_calendar.py.
"""

from tools import tax_calendar as TC

SLUG = "unpaid-dues-deduction-checker"
VERIFIED = "2026-12-26"
ACT_URL = "https://egazette.gov.in/WriteReadData/2025/265620.pdf"
FA_URL = "https://egazette.gov.in/WriteReadData/2026/271439.pdf"

_CAL = {i["id"]: i["iso"] for i in TC.items()}
# The return due dates for tax year 2026-27 (section 263(1)(c) as substituted by the Finance Act, 2026).
DUE = {"aug": _CAL["itr34-ty2627"], "oct": _CAL["itr-audit-ty2627"], "nov": _CAL["itr-tp-ty2627"]}
YEAR = {"from": "2026-04-01", "to": "2027-03-31"}

TYPES = [
    ("tax", "Tax, duty, cess or fee (GST, professional tax, a licence fee)", "37(2)(a)"),
    ("efund", "Your contribution as employer to PF, superannuation, gratuity or a staff welfare fund", "37(2)(b)"),
    ("eshare", "Employees’ own PF or ESI share, cut from their pay", "29(1)(e)"),
    ("bonus", "Bonus or commission to employees", "37(2)(d)"),
    ("leave", "Leave encashment to employees", "37(2)(c)"),
    ("int", "Interest to a bank, co-operative bank or public financial institution", "37(2)(e)"),
    ("intconv", "That interest, turned into a new loan, debenture or other deferred liability", "37(4)"),
    ("rail", "Charges to Indian Railways for using its assets", "37(2)(f)"),
    ("msme", "Bill from a micro or small supplier on Udyam", "37(2)(g)"),
]

CSS = (".ud-k[hidden]{display:none!important}"
       ".ud-pay{margin:14px 0 0;padding:0;list-style:none}"
       ".ud-pay li{padding:8px 0;border-bottom:1px solid var(--hair);font-size:14.5px}"
       ".ud-pay b{font-weight:600}.ud-pay span{display:block;color:var(--muted);font-size:13.5px}")


def _words(iso):
    y, m, d = (int(x) for x in iso.split("-"))
    return f"{d} {['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'][m - 1]} {y}"


def tools(ui):
    fld, fs, seg, sel, date = ui.fld, ui.fs, ui.seg, ui.sel, ui.date

    def k(kinds, inner):
        return f'<div class="ud-k" data-k="{kinds}">{inner}</div>'

    row = (
        sel("typ_{i}", "What it is", [(t, n) for t, n, _ in TYPES])
        + fld("amt_{i}", "Amount", "", "1,00,000")
        + date("inc_{i}", "Date the cost was incurred", "For the employees’ share: the payday it was cut. Blank: taken "
               "as a cost of 2026-27")
        + date("paid_{i}", "Date paid or credited to the fund", "Leave blank if it is still unpaid")
        + date("msd_{i}", "Micro or small supplier only: last day to pay under the MSMED Act",
               "The agreed days, at most 45, or 15 days with no written agreement, from accepting the goods or services")
    )
    form = (
        ui.rep("dues", "Costs that count only when paid", row, label="Item", add="Add another item", least=1, most=30,
               note="List each cost of tax year 2026-27 that was unpaid on 31 March 2027 or paid late, and any cost of an "
                    "earlier year you paid during 2026-27.")
        + fs("Your return for 2026-27",
             sel("due", "Your return’s due date", [
                 ("aug", f"{_words(DUE['aug'])}: business or profession, accounts not audited"),
                 ("oct", f"{_words(DUE['oct'])}: a company, or accounts audited"),
                 ("nov", f"{_words(DUE['nov'])}: transfer pricing report (section 172)")],
                 "Section 263(1)(c), as substituted by the Finance Act, 2026"))
        + fs("For the tax effect",
             sel("ent", "Who runs the business", [("ind", "You, as an individual or HUF, at slab rates"),
                                                  ("rate", "A firm, LLP or company: enter the rate")])
             + k("ind", fld("inc", "Taxable income for 2026-27", "With all these costs claimed", "15,00,000")
                 + seg("regime", "Regime", [("new", "New"), ("old", "Old")], p="regime"))
             + k("rate", fld("rate", "Tax rate, with surcharge and cess, %", "Your marginal rate", "", dec=True)))
    )
    return [dict(
        slug=SLUG,
        group="business", order=41, rbar=True, who=["biz"],
        name="Unpaid dues deduction checker (section 37, old 43B)",
        blurb="Which unpaid taxes, PF, bonus, leave pay and bank interest count for 2026-27, which move to the year you "
              "pay, the tax effect, and the date to pay by.",
        keywords=["43b", "section 37", "unpaid expenses", "actual payment", "pf late payment", "esi late payment",
                  "employee contribution pf", "36(1)(va)", "29(1)(e)", "bonus paid after year end", "leave encashment",
                  "bank interest unpaid", "interest converted into loan", "gst unpaid deduction", "return due date"],
        h1="Unpaid dues deduction checker",
        title="Unpaid business dues: which count for 2026-27 (section 37, old 43B)",
        desc="Unpaid dues deduction checker (section 37, old 43B): which unpaid taxes, PF, ESI, bonus, leave pay and "
             "bank interest count for 2026-27, and the pay-by date.",
        lede="Some business costs count only when they are paid. List the ones unpaid at the year end or paid late: "
             "see which are deductible in 2026-27, which move to the year you pay, which are lost, the extra tax, and "
             "the next date to pay by.",
        form=form,
        script="t/unpaid-dues.js",
        css=CSS,
        layout="stack",
        data=dict(due=DUE, year=YEAR, types={t: dict(name=n, sec=s) for t, n, s in TYPES}),
        example={"typ_1": "bonus", "amt_1": "300000", "inc_1": "2027-03-31", "paid_1": "2027-06-15",
                 "typ_2": "eshare", "amt_2": "40000", "inc_2": "2027-03-31", "paid_2": "",
                 "typ_3": "int", "amt_3": "120000", "inc_3": "2027-03-31", "paid_3": "2027-09-20",
                 "due": "aug", "ent": "ind", "inc": "1500000", "regime": "new"},
        empty="Add a cost: what it is, the amount and the date paid.",
        out_title="Your unpaid dues, tax year 2026-27",
        related=["pay-taxes-bonus-and-loan-interest-before-filing", "pay-msme-suppliers-within-45-days",
                 "business-expenses"],
        next=[("msme-payment-tracker", "Check each micro and small supplier bill"),
              ("udyam-msme-category-checker", "Are you micro or small yourself? Check your class", "en"),  # round-87 udyam-msme-category-checker
              ("business-expense-calculator", "Business expense calculator"),
              ("tds-not-deducted-expense-disallowance", "Paid a cost without cutting TDS? See how much is disallowed", "en"),  # round-79 tds-not-deducted-expense-disallowance
              ("tax-audit-checker", "Do you need a tax audit?")],
        assume="For a business or profession that keeps books (not presumptive tax) and claims these costs as expenses. "
               "A blank date incurred is taken as a cost of 2026-27; a blank date paid as unpaid today.",
        sections=[
            ("How the rule works", ui.steps([
                ("Counted only when paid", "Taxes, duties and fees; your contribution as employer to PF, superannuation, "
                 "gratuity or a welfare fund; leave encashment; staff bonus and commission; interest due to banks and "
                 "public financial institutions; and Indian Railways charges are deductible only in the tax year they are "
                 "actually paid, whatever your method of accounting (section 37(1) and (2) of the Income-tax Act, 2025; "
                 "old 43B)."),
                ("Grace to the return’s due date", "Paid after 31 March but on or before the due date of your return under "
                 "section 263(1), they still count for the year the cost belongs to (section 37(3)). Paid later, they "
                 "count in the year you pay."),
                ("Micro and small suppliers", "Bills from micro and small enterprises get no such grace: unpaid on 31 March "
                 "after their MSMED Act time, they count only in the year paid (section 37(2)(g), old 43B(h)). The "
                 + ui.tool("msme-payment-tracker", "MSME payment tracker") + " works out each bill’s last day."),
                ("Interest rolled into a loan", "Interest turned into a new loan, debenture or other liability paid later is "
                 "not paid (section 37(4)): it counts when that amount is actually paid."),
                ("Employees’ own PF and ESI share", "The share you cut from employees’ pay is your income when you receive "
                 "it (section 2(49)(o)) and deductible only if credited to their fund account on or before the due date "
                 "of your return (section 29(1)(e), as substituted by section 39 of the Finance Act, 2026). Credited "
                 "later, as we read it, it is not deductible in any year, because section 37(6) keeps these "
                 "contributions out of the paid-later rule."),
            ])),
            ("A worked example", "<p>Three items unpaid at the end of tax year 2026-27, for a trader whose return is due on 31 August 2027:</p>"
             + ui.bullets([
                 "Staff bonus of ₹3,00,000, paid on 15 June 2027: before the due date, so it counts for 2026-27.",
                 "Employees’ PF share of ₹40,000, unpaid: credited by 31 August 2027, it counts for 2026-27; credited "
                 "later, it counts in no year.",
                 "Bank interest of ₹1,20,000, paid on 20 September 2027: after the due date, so it counts for 2027-28 "
                 "instead. The tax for 2026-27 goes up by the tax on ₹1,20,000.",
             ])),
            ("What changed for 2026-27", "<p>Under the 1961 Act, and in section 29(1)(e) of the 2025 Act as first "
             "enacted, the employees’ share had to reach the fund by the fund’s own due date (under the PF or ESI law), "
             "and paying it before the return did not help. The Finance Act, 2026 replaced that clause from 1 April 2026: "
             "the test is now the due date of the return. The PF and ESI laws keep their own monthly due dates, "
             "interest and damages, which this page does not work out.</p>"),
            ("Questions", ui.faq([
                ("Does GST unpaid on 31 March count?", "GST that is a cost to you, not one you collect and pass on as "
                 "input tax credit, counts in the year paid, or in 2026-27 if paid by your return’s due date. GST you "
                 "only collect and pay over is usually not claimed as an expense at all."),
                ("A cost from 2025-26 that I paid this year?", "It counts in 2026-27 if it was not already deducted for "
                 "2025-26 (section 37(5)). It would have been, under the 1961 Act’s section 43B, if paid by that year’s "
                 "return due date. Check last year’s return."),
                ("Does a late return change the due date?", "No. The grace runs to the due date under section 263(1), not "
                 "the day you file, so a late return does not give more time."),
                ("Is my information sent anywhere?", "No. It is worked out in this browser."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body. On presumptive tax "
              "(section 58) there is no separate claim for these costs. Check a large or unusual item, or a cost of an "
              "earlier year, with a chartered accountant.",
        sources=[("Income-tax Act, 2025: section 37 (old 43B), deductions on actual payment, Gazette pages 63 to 64; "
                  "section 29(1)(e) (old 36(1)(va)), employees’ contributions, page 51; section 2(49)(o), page 14",
                  ACT_URL),
                 ("Finance Act, 2026: section 39, section 29(1)(e) substituted (credit by the return’s due date); section "
                  "263(1)(c) substituted, the due dates for returns", FA_URL)],
        verified=VERIFIED,
    )]
