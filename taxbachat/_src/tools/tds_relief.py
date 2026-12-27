"""Missed TDS where the payee already paid the tax: the three conditions for not being an assessee in default, the accountant's
certificate, and interest only up to the payee's filing date. Script: static/t/tds-relief.js, with t/tds-late.js for the interest.

Read on 2026-12-27 in the Gazette text of the Income-tax Act, 2025 and the Income-tax Rules, 2026 as first notified:
  - section 398(2), pages 422 to 423 (old 201(1), first proviso): a person "who fails to deduct ... the whole or any part of the
    tax ... shall not be deemed to be an assessee in default in respect of such tax, if the payee ... has— (i) furnished his
    return of income under section 263; (ii) taken into account the amount for computing income in that return of income; and
    (iii) paid the tax due on the income declared by him in such return of income, and the person furnishes a certificate to
    this effect from an accountant in the form as may be prescribed". It names no residence test for the payee.
  - section 398(3)(c), page 423 (old 201(1A), proviso): the 1% then runs "from the date on which that tax was deductible ... to
    the date of furnishing of return of income by the concerned payee"; 398(3)(b): paid before the TDS statement.
  - rule 221(1)(a) and (2): "in Form No. 149, for non-deduction or short deduction of tax", furnished to the Director General of
    Income-tax (Systems); (1)(b) Form No. 150 for tax collected at source (not covered here).
  - section 515(3)(b): accountant, a chartered accountant with a certificate of practice; section 448: penalty, not worked out."""

from tools.tds_late import RATES

SLUG = "tds-default-relief-payee-filed"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): sections 398(2) and (3) (pages 422 to 423) and 35(b) (page 59)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026, rule 221 (Form No. 149), as first notified on 20 March 2026 (PDF, e-filing portal)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")

YNS = [("yes", "Yes"), ("no", "No"), ("ns", "Not sure")]


def tools(ui):
    fld, fs, seg, date = ui.fld, ui.fs, ui.seg, ui.date
    y = ui.TAX_YEAR

    def k(kind, inner):
        return f'<div class="tr-k" data-k="{kind}">{inner}</div>'

    form = (
        fs("The TDS you missed",
           fld("amt", "TDS amount you missed", "Only the part not deducted", "50,000")
           + date("due_on", "Date it was due", "When you paid or credited the amount, whichever came first")
           + seg("st", "What happened", [("none", "Not deducted"), ("ded", "Deducted, not deposited")]))
        + k("all", fs("The payee",
                      seg("pret", "Has the payee filed a return for that year?", [("yes", "Yes"), ("no", "Not yet")])
                      + k("ret", date("payee", "Date the payee filed it", "From the return acknowledgement"))
                      + seg("pcnt", "Did the return count this amount as income?", YNS, pick=2)
                      + seg("ptax", "Was the tax due on that return paid?", YNS, pick=2)
                      + seg("cert", "Accountant’s certificate in Form 149", [("yes", "Have it"), ("can", "Not yet"), ("no", "Can’t get it")], pick=1)))
        + fs("To compare",
             date("comp", "Date you would otherwise deposit the TDS", "Blank: today, if the payee has already filed")
             + seg("mc", "Count part of a month as", [("cal", "Each calendar month touched"), ("date", "Months from the start date")],
                   "The Act does not say which. Calendar months give the same or more.")))
    return [dict(
        slug=SLUG, group="business", also=["filing"], order=48, who=["biz"],
        name="Missed TDS relief: payee already paid the tax",
        title=f"Missed TDS but payee paid the tax: Form 149 relief, FY {y}",
        desc="Missed TDS, but the payee filed a return and paid the tax? Check the three conditions, the Form 149 certificate and the "
             "interest you save.",
        blurb="Missed TDS but the payee already paid the tax? Check the three conditions and the interest you save.",
        keywords=["201(1) proviso", "section 398(2)", "form 149", "form 26a", "assessee in default", "tds not deducted payee paid tax",
                  "ca certificate tds default", "tds default relief", "interest till payee return date"],
        h1="Missed TDS, but the payee paid the tax: check the relief",
        lede="If the payee filed a return, counted your payment and paid the tax, you may not have to pay the TDS again. Answer a few "
             "questions to see if you qualify, what certificate you need and how much interest is left. Nothing leaves your browser.",
        form=form, script="t/tds-relief.js", scripts=["t/tds-late.js"], data=dict(r=RATES),
        example={"amt": "50000", "due_on": "2026-08-28", "st": "none", "pret": "yes", "payee": "2027-07-25", "pcnt": "yes", "ptax": "yes",
                 "cert": "can", "comp": "2027-12-15", "mc": "cal"},
        empty="Enter the TDS you missed and the date it was due.",
        out_title="Relief for the TDS you missed",
        assume="For TDS due from 1 April 2026 that was not deducted, for one payment. Tax collected at source (TCS) has a similar "
               "relief with Form 150, not covered here. Late statement fees and penalties are not included. Information, not advice.",
        related=["business-expenses"],
        next=[("tds-not-deducted-expense-disallowance", "Was it a business cost? See what is disallowed", "en"),
              ("tds-statement-correction-window", "Mistake in a filed TDS statement? Last date to correct it", "en"),  # round-80 tds-statement-correction-window
              ("tds-late-interest-fee-calculator", "Interest and late fee, step by step"),
              ("no-pan-higher-tds-rate", "Short because there was no PAN? The higher rate", "en"),  # round-80 no-pan-higher-tds-rate
              ("tds-deductor-ledger", "Keep a TDS ledger for the year")],
        sections=[
            ("The conditions", ui.steps([
                ("The payee filed a return", "It must be the return for the year your payment belongs to."),
                ("The return counted your payment", "The amount must be in the income worked out in that return."),
                ("The tax on that return was paid", "All the tax due on the income declared, not only on your payment."),
                ("You furnish a certificate", "A chartered accountant certifies these points in Form 149 (rule 221). It is furnished online to "
                 "the tax department. As we understand it, this takes the place of the old Form 26A."),
            ]) + "<p>If all are met, you are not treated as in default for that TDS (section 398(2), old 201(1)).</p>"),
            ("What you still pay", ui.table(["", "With the relief", "Without it"], [
                ["The TDS itself", "Not payable by you", "Payable"],
                ["Interest at 1% a month", "Up to the day the payee filed", "Up to the day the TDS is deducted; we count to the day you deposit it"]])
             + "<p>The interest must be paid before you file the TDS statement. A penalty for not deducting is a separate matter (section 448, old "
             "271C). The tax officer looks at whether you had a good reason.</p>"),
            ("A worked example", "<p>You missed ₹50,000 of TDS on 28 August 2026. The payee filed on 25 July 2027 and paid the tax. You would "
             "otherwise have paid it late, on 15 December 2027.</p>" + ui.table(["", "Months", "Interest"], [
                 ["To the payee’s return, 25 July 2027", "12", "₹6,000"], ["To your deposit, 15 December 2027", "17", "₹8,500"],
                 ["Interest saved", "", "₹2,500"]])
             + "<p>You also do not pay the ₹50,000. Counted from the start date instead of by calendar month, interest to the payee’s "
             "return is 11 months, ₹5,500.</p>"),
            ("If it was a business cost", "<p>Part of the cost may be disallowed this year. With the relief, the TDS counts as deducted and paid on "
             "the day the payee filed, so the disallowed part comes back in the year of that date (section 35(b)). The "
             + ui.tool("tds-not-deducted-expense-disallowance", "missed TDS on a cost page") + " uses the same date and the same interest.</p>"),
            ("Questions", ui.faq([
                ("I deducted the TDS but did not deposit it. Can I use this?", "No. The relief is for tax that was not deducted. Deposit it with interest."),
                ("What if I deducted too little?", "The relief covers “the whole or any part of the tax”. Enter only the part you missed."),
                ("The payee filed late. Does that matter?", "A late return is also furnished under section 263, so it appears to count. Your interest "
                 "runs up to that later date."),
                ("Can the payee’s word be enough?", "No. The Act asks for the accountant’s certificate. Ask the payee for the return acknowledgement and "
                 "proof of tax paid, which the accountant will want to see."),
            ])),
        ],
        sources=[ACT, RULES], verified=VERIFIED,
    )]
