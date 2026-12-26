"""TDS late interest and late fee: for a payer who deducted TDS late, did not deduct it, or deposited it late, and for a
late TDS statement. Script: static/t/tds-late.js (TB.calc["tds-late-interest-fee-calculator"], helpers on TB.tdsLate).

Read on 2026-12-22 from the Gazette text of the Income-tax Act, 2025 (Gazette of India, 21 August 2025) and the
Income-tax Rules, 2026 (G.S.R. 198(E), 20 March 2026):
  - section 398(3)(a), Gazette page 423 (old 201(1A)): "simple interest— (i) at 1% for every month or part of a month on
    the amount of such tax from the date on which such tax was deductible or collectible to the date on which such tax is
    deducted or collected; and (ii) at 1.5% for every month or part of a month on the amount of such tax from the date on
    which such tax was deducted or collected to the date on which such tax is actually paid"; 398(3)(b): "the interest
    ... shall be paid before furnishing the statement as per the provisions of section 397(3)(b)"; 398(3)(c): where
    398(2) applies (the payee filed a return, counted the income and paid the tax, and an accountant certifies it, Form
    No. 149 under rule 221), the 1% runs "to the date of furnishing of return of income by the concerned payee".
  - section 427, Gazette page 449 (old 234E): "a sum of ₹200 for every day during which the failure continues"; 427(2):
    the fee shall "(a) not exceed the amount of tax deductible or collectible; and (b) be paid before delivering ... the
    statement". The Finance Bill, 2026 (clause 83, Gazette page 78) re-enacts 427(1) and (2) in the same terms.
  - section 461, Gazette page 461 (old 271H): penalty "not be less than ₹10000 but which may extend to ₹100000"; none under
    461(1)(a) if the tax, fee and interest were paid and the statement delivered "before the expiry of one month from the
    time prescribed".
  - rule 218(2): deposit "on or before 30th April" for March, otherwise "on or before seven days from the end of the month in
    which ... the deduction ... is made"; rule 218(3): rent (393(1) Sl. No. 2(i)), immovable property (3(i)), contract,
    professional fees or commission (6(ii)) and virtual digital assets (8(vi)) "within a period of thirty days from the end
    of the month in which the deduction is made", with a challan-cum-statement in Form No. 141.
  - rule 219(1) and (4): quarterly statements in Forms 138, 140 and 144, due 31 July, 31 October, 31 January and 31 May;
    rule 219(5): Form No. 141 "within thirty days from the end of the month in which the deduction is made".
  - rule 269(b): "where the interest is to be calculated for every month or part of a month comprised in a period, any
    fraction of a month shall be deemed to be a full month". Neither the Act nor the Rules say whether a month is a
    calendar month or a month counted from the start date, so the page offers both and says so (VERIFY.md row 48).
  - e-filing portal, TDS compliance FAQ (read 2026-12-22): Q6, the 1961 Act governs TDS whose payment or credit (the
    earlier) fell before 1 April 2026; Q8 and Q14, "1.5% per month from the date of deduction to the date of actual
    payment" and "1% per month for failure to deduct (from date deductible to date of deduction)"; Q16, the 398(2) relief.

The rates and the fee are kept in RATES below and reach the script as page data, not typed into it."""

VERIFIED = "2026-12-22"

# Section 398(3)(a)(i) and (ii) (Gazette page 423) and section 427(1) (Gazette page 449) of the Income-tax Act, 2025.
RATES = dict(
    late_deduct=0.01,   # 398(3)(a)(i): "at 1% for every month or part of a month" from deductible to deducted
    late_pay=0.015,     # 398(3)(a)(ii): "at 1.5% for every month or part of a month" from deducted to paid
    fee_day=200,        # 427(1): "a sum of ₹200 for every day during which the failure continues"
    start="2026-04-01",  # Income-tax Act, 2025 in force; earlier payments or credits stay under the 1961 Act (portal FAQ 6)
)

ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): sections 397(3) (page 421), 398(3) (page 423), "
       "427 (page 449) and 461 (page 461)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026, rules 218 (time to deposit TDS), 219 (statements and their due dates), 221 (Form No. 149) and "
         "269 (part of a month), as notified on 20 March 2026 (PDF, e-filing portal)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")
FAQ = ("e-Filing portal: TDS compliance FAQ, questions 6, 8, 14 and 16 (which Act applies; 1% and 1.5% interest; the payee’s return)",
       "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/tds-compliance")

FORMS = [
    ("140", "Form 140: quarterly statement, payments to residents (old 26Q)"),
    ("138", "Form 138: quarterly statement, salary (old 24Q)"),
    ("144", "Form 144: quarterly statement, payments to non-residents (old 27Q)"),
    ("141", "Form 141: challan-cum-statement, rent or property bought by an individual, 194M payments (now section 393), crypto"),
]


def tools(ui):
    fld, seg, sel, datef, fs = ui.fld, ui.seg, ui.sel, ui.date, ui.fs
    form = (
        fs("The TDS",
           fld("amt", "TDS amount", "The tax that should have been deducted on this payment", "50,000")
           + datef("due_on", "Date it should have been deducted", "The date you paid or credited the amount, whichever came first")
           + seg("st", "Did you deduct it?", [("late", "Yes, late"), ("time", "Yes, on time"), ("none", "No, not deducted")])
           + datef("ded_on", "Date you actually deducted it", "Only if you deducted it late")
           + datef("paid_on", "Date you deposited it", "Or the day you plan to deposit it"))
        + fs("The statement",
             sel("form", "Statement or return", FORMS, "This also sets the deposit due date", pick="140")
             + datef("ret_due", "Due date of the statement", "Blank: worked out from the Rules for the quarter or month of deduction")
             + datef("filed", "Date you filed it", "Or the day you plan to file it. Blank: no late fee is worked out")
             + fld("whole", "TDS in the whole statement", "The fee can’t be more than this. Blank: the TDS amount above", ""))
        + ui.opt("Counting months, and the payee’s own return",
                 seg("mc", "Count part of a month as", [("cal", "Each calendar month touched"), ("date", "Months from the start date")],
                     "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.")
                 + datef("payee", "Payee filed their return on", "Only if you did not deduct, the payee has filed, counted this income and paid "
                         "the tax, and an accountant certifies it in Form 149"),
                 "Optional")
    )
    sec_a = ui.table(["What went wrong", "Interest", "From", "To", "Section"], [
        ["Not deducted, or deducted late", "1% a month or part of a month", "The date it should have been deducted", "The date it was deducted",
         "398(3)(a)(i), old 201(1A)(i)"],
        ["Deducted, deposited late", "1.5% a month or part of a month", "The date it was deducted (not the deposit due date)", "The date it was deposited",
         "398(3)(a)(ii), old 201(1A)(ii)"],
        ["Statement filed late", "₹200 a day, up to the TDS in the statement", "The day after the due date", "The day it is filed",
         "427, old 234E"],
    ])
    sec_dates = ui.table(["What", "Due date (Income-tax Rules, 2026)"], [
        ["Deposit, Forms 138, 140, 144", "By the 7th of the next month; TDS deducted in March by 30 April (rule 218(2))"],
        ["Deposit and statement, Form 141", "Within 30 days from the end of the month of deduction (rules 218(3) and 219(5))"],
        ["Quarterly statement, Forms 138, 140, 144", "31 July (April to June), 31 October (July to September), 31 January (October to December), "
                                                     "31 May (January to March) (rule 219(4))"],
    ])
    return [dict(
        slug="tds-late-interest-fee-calculator",
        group="business", also=["filing", "money"], order=46,
        name="TDS late interest and fee calculator",
        title="TDS late interest and late fee calculator (old 201(1A) and 234E)",
        desc="TDS late interest and fee calculator: 1% and 1.5% a month for deducting or depositing late, and ₹200 a "
             "day for a late TDS statement, each step shown.",
        blurb="Deducted TDS late, never deducted it, or deposited it late? See the 1% and 1.5% interest and the ₹200 a day late-statement fee.",
        keywords=["201(1a)", "234e", "398", "427", "tds interest", "tds late payment interest", "tds late deduction interest",
                  "late tds deposit", "tds late fee", "late tds return fee", "1.5% interest tds", "tds default", "tds on rent late",
                  "form 141 late fee", "26qb late fee", "tds penalty"],
        h1="TDS late interest and late fee calculator",
        lede="For an employer, a business, a tenant who deducts TDS on rent or a property buyer. Enter the TDS, the date it should have been "
             "deducted, when you deducted and deposited it, and when you filed the statement. See the interest for each month of delay "
             "and the late fee, with every step of the sum.",
        form=form,
        script="t/tds-late.js", data=dict(r=RATES),
        example={"amt": "50000", "due_on": "2026-06-10", "st": "late", "ded_on": "2026-08-05", "paid_on": "2026-10-20",
                 "form": "140", "filed": "2026-11-25"},
        empty="Enter the TDS and its dates to see the interest and the fee.",
        out_title="Interest and fee on this TDS",
        rbar=True,
        related=["lower-tds-certificate"],
        next=[("tds-deductor-ledger", "Keep a TDS ledger for the year"), ("tds-rate-finder", "Check the TDS rate and limit")],
        assume="TDS that fell due from 1 April 2026, under the Income-tax Act, 2025, by a payer that is not a government office. One amount of TDS, "
               "deposited in one go. Interest is on the TDS amount as entered, rounded to the nearest rupee. This is a worksheet: the TDS "
               "processing on TRACES works out the figure that is demanded.",
        sections=[
            ("What is charged, and from when", sec_a + "<p>The interest is simple interest. Both parts can apply to the same TDS: deducted two months "
             "late and then deposited late, you pay 1% for the first stretch and 1.5% for the second. The interest must be paid before the "
             "statement is filed (section 398(3)(b)), and so must the fee (section 427(2)(b)).</p>"),
            ("Due dates used", sec_dates + "<p>Where you deducted late, the deposit and statement dates here follow the month you actually deducted. "
             "Where you never deducted, they follow the month the TDS was due. If your statement’s due date was different, for example an "
             "extension, enter it.</p>"),
            ("Counting the months", ui.bullets([
                "<b>Part of a month is a whole month.</b> Section 398(3)(a) says “every month or part of a month”, and rule 269(b) of the Rules says "
                "“any fraction of a month shall be deemed to be a full month”.",
                "<b>Which kind of month is not settled by the text.</b> One reading counts each calendar month the period touches: deductible on "
                "31 May, deducted on 1 June is 2 months. The other counts months from the start date: 31 May to 1 June is 1 month. This page uses "
                "calendar months unless you choose otherwise, and shows what the other reading gives. Check with your accountant or the TRACES "
                "default summary.",
                "<b>Rounding.</b> Rule 269(c) rounds the amount down to a multiple of ₹100 when interest “payable by the assessee” is worked out. "
                "Whether TDS processing applies it to a payer is not confirmed, so the page works on the exact amount and shows the rounded figure "
                "as a note when it differs.",
            ])),
            ("A worked example", ui.steps([
                ("The facts", "A firm paid a professional on 10 June 2026. It should have deducted ₹50,000 of TDS that day, but deducted it on "
                              "5 August, deposited it on 20 October and filed the July to September statement (Form 140) on 25 November."),
                ("Late deduction", "10 June to 5 August touches June, July and August: 3 months. ₹50,000 × 1% × 3 = ₹1,500."),
                ("Late deposit", "Deducted in August, so the deposit was due by 7 September. Paid on 20 October: interest runs from 5 August, "
                                 "the date of deduction, and touches August, September and October. ₹50,000 × 1.5% × 3 = ₹2,250."),
                ("Late statement", "Due 31 October, filed 25 November: 25 days × ₹200 = ₹5,000, under the ₹50,000 cap."),
                ("In all", "₹8,750. Counting months from the start date instead, the late deduction is 2 months (₹1,000), and the total ₹8,250."),
            ])),
            ("Questions", ui.faq([
                ("I never deducted the TDS. Until when does the 1% run?", "The Act runs it to the date the tax “is deducted”. Where it was never "
                 "deducted and you pay it yourself, this page counts to the date you deposit it, which is how it is commonly worked; that reading is "
                 "not confirmed. If the payee has already filed a return that includes the income and paid the tax, and an accountant certifies it "
                 "in Form 149, you are not treated as in default and the 1% runs only to the date of the payee’s return (section 398(2) and (3)(c))."),
                ("Is there a penalty as well?", "For a late statement, the Assessing Officer may impose ₹10,000 to ₹1,00,000 under section 461 (old "
                 "271H). There is none for lateness if the TDS, fee and interest were paid and the statement was filed within one month of its due "
                 "date. Not deducting at all can also lead to a penalty equal to the tax; ask a chartered accountant."),
                ("Is the fee capped?", "Yes. It can’t be more than the tax deductible, which for a quarterly statement is the TDS in the whole "
                 "statement. Enter that in “TDS in the whole statement”."),
                ("The TDS was due before April 2026. Can I use this?", "No. If the payment or credit, whichever came first, was on or before "
                 "31 March 2026, the 1961 Act governs it (sections 201(1A) and 234E), as the e-filing portal’s TDS compliance FAQ says."),
                ("Where do I pay it?", "With the TDS, in the challan on the e-filing portal, which has separate boxes for tax, interest and fee. "
                 "A demand raised after processing shows on TRACES."),
            ])),
            ("Related tools", ui.bullets([
                ui.tool("tds-deductor-ledger", "TDS ledger for payers"), ui.tool("tds-rate-finder", "TDS rate finder"),
                ui.tool("rent-tds-calculator", "Rent TDS calculator"), ui.tool("property-purchase-tds-calculator", "Property purchase TDS calculator"),
            ])),
        ],
        sources=[ACT, RULES, FAQ], verified=VERIFIED,
    )]
