"""TDS for the rest of the year: the tax for the year less the TDS deducted so far, spread evenly over the months left to March.
Script: static/t/tds-rest.js (TB.calc["tds-rest-of-year-calculator"], helpers on TB.tdsRest).

No tax figures of its own: the person types the tax for the year (or works it out on the income tax calculator).
Rule checked on the e-filing portal's TDS compliance FAQ (questions 19 and 20), 2026-12-18: salary TDS for tax year 2026-27 is
under section 392(1) of the Income-tax Act, 2025, deducted at the time of payment, with the computation reset from 1 April 2026
"considering projected income, deductions, and tax regime". The even spread over the months left is the usual payroll method, not
a figure from the Act, so the page calls it typical."""

VERIFIED = "2026-12-18"

FAQ = ("e-Filing portal: TDS compliance FAQ, questions 19 and 20 (TDS on salary under section 392(1) of the Income-tax Act, 2025)",
       "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/tds-compliance")


def tools(ui):
    fld = ui.fld
    # round-98 G5: one question first. "No" works the tax out from the salary with the shared engine (static/tax.js). The question
    # is in English only, so a page in another language keeps its boxes as before (static/t/jan-path.js, data-en).
    form = (
        '<div class="jp-if" data-if="ask" data-en lang="en-IN">'
        + ui.seg("how", "Do you know your tax for the whole year?", [("tax", "Yes"), ("sal", "No, use my salary")])
        + '<div class="jp-if" data-if="sal" hidden>'
        + fld("salary", "Gross salary for the year", "All 12 months, before any deduction. Not one month", "15,00,000")
        # round-112 I2: the salary, then the TDS so far; the regime and what only the old one uses are folded
        + ui.opt("Old regime, deductions and age", ui.seg("regime", "Regime your employer uses", [("new", "New"), ("old", "Old")], "Not sure? New is the usual one unless you chose old")
        + '<div class="jp-if" data-if="old" hidden>'
        + fld("ded", "Deductions payroll has accepted", "80C (now section 123), health insurance, HRA, home loan, added up. Leave out the standard deduction", "0")
        + fld("age", "Your age on 31 March", "", "30")
        + '</div>', "New regime unless you change it")
        + '</div><p class="small" id="jp-both" hidden></p></div>'
        + ui.fs("Your tax and TDS",
              '<div class="jp-if" data-if="tax"><p class="jp-off">Don’t know your tax for the year? Work it out on the '
              + ui.tool("income-tax-calculator", "income tax calculator") + " and come back.</p>"
              + fld("tax", "Tax for the year, estimated", f"Your whole tax for tax year {ui.TAX_YEAR}, cess included", "1,20,000", neg=True) + "</div>"
              + fld("tds", "TDS deducted so far", "Add up the TDS on your payslips from April, or read it from your last payslip", "80,000", neg=True)
              + ui.opt("Months left", fld("months", "Months left, this month included", "Blank counts from today’s date in India: January 3, February 2, March 1; "
                    "April to December, the months to March with this one included", "", dec=True, neg=True)))
    )
    rest = dict(
        slug="tds-rest-of-year-calculator", group="salary", order=27,
        name="TDS for the rest of the year",
        title="TDS for the rest of the year: January to March payslips",
        desc="TDS for the rest of the year: what your payslips will likely show to March, the year’s tax less TDS so "
             "far, spread evenly over the months left.",
        blurb="What your January to March payslips will likely deduct: the tax left for the year spread over the months to March.",
        keywords=["tds january", "tds february", "tds march", "remaining tds", "monthly tds", "tds rest of year", "tds on salary",
                  "payslip tds", "tax left", "tds over deducted", "refund", "months left"],
        h1="TDS for the rest of the year",
        lede="Is your pay lower in January, February or March? Enter your salary or your tax for the year, and the TDS cut so far. See what each payslip to March will likely lose, and why.",
        form=form, script="t/tds-rest.js", scripts=["t/jan-path.js"], css="html[lang^=en] .jp-off{display:none}",
        example={"tax": "120000", "tds": "80000", "months": "3"},
        related=["choose-the-cheaper-regime", "section-80c"],
        who=["salaried"],
        out_title="Your TDS to March",
        empty="Enter your tax for the year to see the months left.",
        next=[("march-tax-saver", "Cut the tax before 31 March"), ("payroll-investment-declaration", "Check your declaration and proofs"),
              ("salary-tds-other-credits-form-122", "Lower it with Form 122: loss, other income, TCS", "en"),
              ("proof-gap-rescue", "Proofs short of what you declared? Proof-gap rescue", "en")],  # round-68 proof-gap-rescue   # "en": that page is English only
        assume="A resident with salary from one employer, tax year " + ui.TAX_YEAR + ". The tax left is spread evenly over the months left, rounded to the nearest "
               "rupee, with the last month taking the rupee or two left over. That is typical; your employer’s payroll may differ, for example "
               "after a bonus, a late declaration or proofs it did not accept.",
        sections=[
            ("How it works", ui.steps([
                ("The rule", "Your employer deducts TDS on salary when it pays you, under section 392(1) of the Income-tax Act, 2025, working from "
                             "your projected income, deductions and regime for the year."),
                ("The usual method", "Each month payroll works out the tax for the whole year, takes off the TDS already deducted and divides "
                                     "the rest by the months left. This page does the same with your figures."),
                ("Months left", "This month counts. January leaves 3 months (January, February, March), February 2 and March 1. From April to "
                                "December it is the months up to March, this one included: 12 in April, 4 in December. The date is India’s."),
                ("Already over", "If the TDS so far is more than the tax for the year, payroll typically deducts nothing more. The extra comes back "
                                 "as a refund when you file your return.")])),
            ("A worked example", "<p>Tax for the year ₹1,20,000, TDS so far ₹80,000, three months left (January to March). Tax left: ₹40,000. "
             "₹40,000 ÷ 3 = ₹13,333.33, so about ₹13,333 a month, with ₹13,334 in March. Nine months have gone, so the average so far was "
             "₹80,000 ÷ 9 = ₹8,889 a month: each of the last three payslips takes about ₹4,444 more.</p>"),
            ("Questions", ui.faq([
                ("Why is my salary less in March?", "Often because tax that was not cut earlier is cut now. Say your tax for the year is "
                 "₹1,20,000. Spread over 12 months that is ₹10,000 a month. If only ₹80,000 was cut in the first nine months, ₹40,000 has to come "
                 "out of three payslips: about ₹13,333 each. Your salary did not fall; the tax was catching up. The fewer the months left, the bigger "
                 "each cut."),
                ("Why does my TDS jump in January?", "Often because proofs were not accepted, a bonus was paid or the regime changed. The tax for the "
                 "year went up and fewer months are left to spread it over."),
                ("I don’t know my tax for the year. What then?", "Choose “No, use my salary”. The page works out the tax from your salary "
                 "and regime, the same way as the " + ui.tool("income-tax-calculator", "income tax calculator") + ", for salary from one employer "
                 "and no other income."),
                ("What if no months are left?", "Tax still due can no longer come out of this year’s salary. Pay it yourself before you file your return; "
                 "the " + ui.tool("advance-tax-calculator", "advance tax calculator") + " shows the dates and any interest."),
                ("Can other income, a home-loan loss or TCS change my TDS?", "Yes, if you give them to your employer on Form 122: a "
                 "house property loss and TDS or TCS taken elsewhere can lower it, other income raises it. See what it does on the "
                 + ui.tool("salary-tds-other-credits-form-122", "salary TDS with Form 122 calculator") + "."),
                ("My payslip shows a different figure. Who is right?", "Your employer’s payroll works from its own records: what you declared, the "
                 "proofs it accepted, a bonus or arrears. Ask payroll for its working. Whatever is over or short is settled in your return."),
            ])),
        ],
        sources=[FAQ],
        verified=VERIFIED,
    )
    return [rest]
