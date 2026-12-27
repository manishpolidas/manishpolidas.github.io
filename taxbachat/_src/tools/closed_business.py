"""Closed business receipts tax calculator (round 71, English only): money that comes in after a business or
profession has closed (old fees, a bad debt recovered, a liability written off, a refund of an expense, a return of
capital). Enter what it is, the amount and the date; see whether it is taxed, under which rule, the tax year, any
costs or closing-year loss taken off, and the extra tax in the old and the new regime through TB.tax.compute.
Script: static/t/closed-biz.js. Tests: tests/closed_business.json. CSS prefix: cbr-.

Read on 2026-12-27 from the Gazette text of the Income-tax Act, 2025 (Gazette of India, 21 August 2025, egazette 265620):
  - section 320(4), Gazette page 351 (old 176(3A)): "Where any business is discontinued in any year, any sum received
    after the discontinuance shall be deemed to be the income of the recipient and charged to tax accordingly in the
    year of receipt, if such sum would have been included in the total income of the person who carried on the
    business had such sum been received before such discontinuance."
  - section 320(5), page 351 (old 176(4)): the same for a profession discontinued "on account of the cessation of the
    profession by, or the retirement or death of, the person carrying on the profession".
  - section 38(1), pages 64 to 65 (old 41): deemed profits and gains of business or profession: (a)(i) the benefit of
    a cessation or remission of a trading liability, (a)(ii) any amount obtained for a loss or expenditure, where an
    allowance or deduction was allowed for it, "whether the business or profession ... is in existence in such
    subsequent tax year or not"; (d) a bad debt recovered: the amount by which the recovery "exceeds the difference
    between such debt and the amount allowed"; 38(2)(a) only when a deduction was made; 38(3) a loss of the year the
    business ceased, not set off against other income of that year, is set off against income under 38(1)(a), (c), (d)
    or (e); 38(5) clauses (b) to (e) apply even if the business no longer exists.
The Finance Act, 2026 text read (fa26/fact.html) does not amend sections 38 or 320.
Not found in the text read, so hedged on the page: the head under which a section 320 receipt is shown (the Act says
"income of the recipient", not a head); taking off costs of collecting such a receipt; setting off brought-forward
business losses against these sums. Sales of business assets after closure (section 38(1)(b), capital gains) are not
worked out here.
"""
import config as C

VERIFIED = "2026-12-27"
SLUG = "closed-business-receipts-tax-calculator"
ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 320(4) and (5), sums received after a business or "
       "profession is discontinued (Gazette page 351); section 38, sums deemed profits of business, including a bad debt "
       "recovered and a liability written off (Gazette pages 64 to 65)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")

CSS = ".cbr-w .seg button{white-space:normal;height:auto;min-height:40px;padding:6px 8px;line-height:1.25}"

WHAT = [("fees", "Fees or sale money for work done before closing, not yet taxed"),
        ("taxed", "Dues you already showed as income when you billed them"),
        ("baddebt", "A bad debt you wrote off and claimed, now recovered"),
        ("liab", "A supplier or loan amount you owed, now waived or written off"),
        ("refund", "A refund or claim on an expense you deducted (deposit, insurance, rebate)"),
        ("capital", "Your own capital back, a loan repaid to you, or a deposit you never deducted")]


def tools(ui):
    fld, seg, sel, date, fs = ui.fld, ui.seg, ui.sel, ui.date, ui.fs
    form = '<div class="cbr-w">' + (
        fs("The business and the closure",
           seg("kind", "What closed", [("biz", "A business"), ("prof", "A profession (doctor, lawyer, consultant)")])
           + seg("recv", "Who received the money", [("me", "I did (I ran it)"), ("heir", "I am the heir of the person who ran it")])
           + date("cdate", "Date it closed", "The last day of the business, or the date of retirement or death")
           + date("rdate", "Date the money came in", "The tax year of this date is the year it is taxed"))
        + fs("The money",
             sel("what", "What it is", WHAT, pick="fees")
             + fld("amt", "Amount received", "", "2,00,000")
             + fld("costs", "Costs of collecting it", "Fees or legal costs paid to recover this sum, not claimed before. Only for fees or sale money")
             + fld("debt", "Bad debt: the full debt", "Only for a recovered bad debt", "3,00,000")
             + fld("allowed", "Bad debt: the amount you deducted as bad", "The part written off and claimed in an earlier return", "3,00,000")
             + seg("wasded", "Was the expense or liability deducted in an earlier return?", [("yes", "Yes"), ("no", "No")],
                   "Only for a waived liability or a refund. If it was never deducted, there is nothing to tax back")
             + fld("lossc", "Loss of the closing year not set off", "Business loss of the year it closed that no other income of that year absorbed"))
        + fs("You and your other income in the year it came in",
             seg("res", "Where you live for tax", [("res", "Resident"), ("nr", "Non-resident")], p="res")
             + fld("salary", "Salary a year", "Gross, before the standard deduction. Blank if none", "0", p="salary")
             + fld("other", "Other income taxed at slab rates", "Interest, rent after the 30% deduction, pension", "0")
             + fld("ded", "Deductions, old regime only", "80C, 80D and the like (now sections 123 to 154). Ignored in the new regime", "0")
             + fld("age", "Your age on 31 March", "Matters only in the old regime", "60", p="age"))
    ) + "</div>"
    t = dict(
        slug=SLUG, group="business", order=62,
        name="Closed business receipts tax calculator",
        title="Money received after closing a business or profession: is it taxed, and how much",
        blurb="Business or practice closed, but money still comes in? See if it is taxed, in which year, under which rule, "
              "and the extra tax in each regime.",
        keywords=["income after closure of business", "176(3A)", "section 320", "receipts after discontinuance",
                  "bad debt recovered after closure", "41(4)", "section 38", "liability written off after closure",
                  "fees received after retirement", "income received by legal heir of professional"],
        h1="Closed business receipts tax calculator",
        lede="When a business or a practice closes, money can keep coming in: old fees, a bad debt paid at last, a supplier "
             "who waives what you owed. Some of it is taxed in the year it arrives and some is not. Enter what it is, the "
             "amount and the date. See whether it is taxed, the rule, and the extra tax in the old and the new regime.",
        desc=f"FY {C.TAX_YEAR}: money received after your business or profession closed? See if it is taxed, the year, the "
             "rule and the extra tax in each regime.",
        form=form, script="t/closed-biz.js", layout="stack", css=CSS,
        who=["biz", "senior"],
        example={"kind": "prof", "recv": "me", "cdate": "2026-03-31", "rdate": "2026-08-10", "what": "fees",
                 "amt": "200000", "costs": "10000", "salary": "0", "other": "600000", "age": "62", "res": "res"},
        empty="Enter what came in, the amount and the dates to see if it is taxed.",
        out_title="Is it taxed, and the extra tax",
        assume="Tax is the extra tax for the year the money came in, worked out for 2025-26 and 2026-27, with the sum added "
               "to your other income at slab rates. Costs of collecting are taken off fees only. A loss of the closing year "
               "is set off only against a recovered bad debt, a waived liability or a refund, as section 38(3) says. "
               "Brought-forward losses and sales of business assets are not covered.",
        small="Information, not advice. For a large recovery, a firm or company, or a sale of business assets after closing, "
              "talk to a chartered accountant.",
        sections=[
            ("The rules", ui.bullets([
                "Section 320(4) of the Income-tax Act, 2025 (old 176(3A)): a sum received after a business is "
                "discontinued is income of the person who receives it, taxed in the year of receipt, if it would have been "
                "income had it come in before the closure. Section 320(5) (old 176(4)) says the same for a profession "
                "closed on retirement, death or simply stopping.",
                "So dues you already showed as income when you billed them are not taxed again when paid.",
                "Section 38 (old 41) taxes as business profit, even after the business has closed: a liability you "
                "deducted and that is later waived, any amount you get back for an expense you deducted, and a bad debt "
                "recovered to the extent it is more than the part not claimed.",
                "A loss of the year the business closed, not absorbed that year, can be set off against those section 38 "
                "sums (section 38(3)).",
            ])),
            ("Which head?", "<p>Section 38 sums are profits and gains of business or profession. For section 320 receipts "
             "the Act says only that they are the recipient’s income; showing them under business or profession is the "
             "usual reading, and an heir with no business of their own may be asked to show them under other sources. "
             "The tax is the same at slab rates; check the return form’s instructions.</p>"),
            ("Questions", ui.faq([
                ("I am the heir of a doctor who died. Are fees paid to me after the death taxed?", "Yes, in your hands in "
                 "the year you receive them, if they would have been the doctor’s income (section 320(5)). Fees already "
                 "shown as income in the doctor’s returns are not taxed again."),
                ("Can I take off what it cost to collect the money?", "Section 320 does not say. The page takes off costs spent "
                 "only to recover the sum, a common reading but not one the Act spells out; keep the bills."),
                ("Is my data sent anywhere?", "No. What you type stays in your browser; nothing is uploaded."),
            ])),
        ],
        next=[("loss-carry-forward-register", "Business losses brought forward: your register"),
              ("current-year-loss-setoff-planner", "A loss this year? What it can reduce", "en"),  # round-76 current-year-loss-setoff-planner
              ("tax-after-a-death", "Filing for someone who has died"),
              ("closing-a-firm-tax-checklist", "Closing the business? Notice, returns and who stays liable", "en"),  # round-82 closing-a-firm-tax-checklist
              ("dead-proprietor-business-tax-duties", "Looking after a family member’s business after a death", "en"),  # round-82 dead-proprietor-business-tax-duties
              ("advance-tax-calculator", "Advance tax on the extra income")],
        sources=[ACT], verified=VERIFIED,
    )
    return [t]
