"""Advance tax payment log: the user's estimate of the year's tax after TDS, the payments made (date, amount, optional challan
reference), and a table against the four instalment dates. Dates, the 15/45/75/100 split, the one payment by 15 March for the
presumptive scheme and the ₹10,000 threshold are the ones tools/tax_calendar.py, tools/income_tax.py and static/t/biz-common.js
state (section 408). Kept in this browser. Script: static/t/adv-log.js. See _src/TOOLS.md."""

VERIFIED = "2026-12-15"


def tools(ui):
    fld, datef, fs, chk = ui.fld, ui.date, ui.fs, ui.chk
    top = (fld("est", "Tax for the year after TDS", "₹, your own estimate of what is left to pay", "1,00,000")
           + chk("pres", "Presumptive scheme", "Tick if you pay all of it once, by 15 March (small business or profession under section 58, the old 44AD and 44ADA)"))
    row = (datef("dt_{i}", "Date paid", "The day the money went in")
           + fld("amt_{i}", "Amount", "₹ paid", "15,000")
           + fld("ref_{i}", "Challan reference", "Optional, for your own record", "", kind="text"))
    keep = ('<p class="al-keep"><button type="button" class="lnk" id="al-exp">Download my log (JSON)</button> '
            '<label class="lnk al-imp">Load a log <input type="file" id="al-file" accept=".json,application/json" hidden></label></p>'
            '<p id="al-msg" class="al-msg" role="status" aria-live="polite"></p>')
    form = (fs("Your estimate", top)
            + ui.rep("al", "Payments made", row, label="Payment", add="Add a payment", least=1, most=40,
                     note="Your log stays in this browser. It is saved here as you type and goes nowhere else.")
            + fs("Keep or move your log", keep))
    return [dict(
        slug="advance-tax-payment-log",
        group="tax", also=["business"], order=12,
        name="Advance tax payment log",
        blurb="Log each advance tax payment and see, instalment by instalment, what is on time, what is short and what to pay next.",
        keywords=["advance tax log", "advance tax tracker", "advance tax payments", "advance tax instalments", "challan record",
                  "15 june 15 september", "15 december 15 march", "advance tax shortfall", "section 408", "presumptive advance tax"],
        h1="Advance tax payment log",
        lede="Enter your estimate of the year's tax after TDS and each payment you have made. You see the amount due by each of the "
             "four dates, what you had paid by then, any shortfall, and what to pay by the next date.",
        form=form,
        script="t/adv-log.js",
        example={"est": "100000", "dt_1": "2026-06-15", "amt_1": "15000", "ref_1": "Challan 1",
                 "dt_2": "2026-09-16", "amt_2": "30000", "ref_2": "", "dt_3": "2026-12-10", "amt_3": "30000", "ref_3": ""},
        empty="Enter your estimate of the year's tax and a payment to see how it lines up with the dates.",
        out_title="Your payments against the dates",
        next=[("wrong-tax-payment-fixer", "Paid under the wrong year, head or PAN? Wrong tax payment fixer", "en"),  # round-69 wrong-tax-payment-fixer
              ("senior-advance-tax-exemption-checker", "60 or more? Check whether advance tax applies", "en"),  # round-75 senior-advance-tax-exemption-checker
              ("capital-gain-advance-tax-catchup", "Made a capital gain this year? What to pay now", "en")],  # round-76 capital-gain-advance-tax-catchup
        related=["advance-tax", "advance-tax-by-15-march", "one-advance-tax-payment-for-presumptive-tax", "no-advance-tax-for-seniors",
                 "pay-self-assessment-tax-before-filing"],
        assume="Assumes your estimate of the year's tax after TDS is right. A payment counts for the first date on or after the day it was paid. "
               "Your challan and the e-filing portal show what the department has recorded. Your log is kept only in this browser.",
        sections=[
            ("How the table is worked out", ui.steps([
                ("Targets", "Advance tax is due if the year's tax after TDS is ₹10,000 or more. The running totals due are 15% by 15 June, 45% by 15 September, "
                 "75% by 15 December and 100% by 15 March."),
                ("Presumptive scheme", "With income under section 58 (the old 44AD and 44ADA), all of it can be paid in one go by 15 March."),
                ("Paid by each date", "Every payment dated on or before a due date counts toward it, together with all earlier payments."),
                ("Next payment", "The first date still to come where your payments so far are below the target. The amount is the gap."),
            ])),
            ("Before you rely on it", ui.bullets([
                "This page does no interest sums. A shortfall at a date can cost interest under section 234C (now 425), and under 90% paid by 31 March, 234B (now 424) adds more. "
                "Work them out on the " + ui.tool("interest-234-calculator", "interest calculator") + ".",
                "Tax paid by 31 March still counts as advance tax for the 90% test, though interest for the March instalment still applies.",
                "Your estimate can change during the year. Work it out again with the " + ui.tool("advance-tax-calculator", "advance tax calculator") + " and update the box above.",
                "Business and freelance income: see the " + ui.tool("business-cash-flow-planner", "tax set-aside planner") + " for the dates against your monthly receipts.",
                "Your log stays in this browser. Download it to keep a copy or to move it to another browser.",
            ])),
            ("Questions", ui.faq([
                ("Does a payment a day late count?", "It counts toward the next date, not the one it missed. The table shows the missed date as short. Whether that costs interest is worked out on the interest calculator."),
                ("What if my estimate is under ₹10,000?", "No advance tax is due. The table says so and shows no targets."),
                ("Is my log sent anywhere?", "No. It is kept in this browser and never leaves it."),
            ])),
        ],
        sources=[("Income Tax Department: section 408, advance tax instalments", "https://www.incometaxindia.gov.in/w/section-408-6")],
        verified=VERIFIED,
        css=".al-t td:nth-child(n+2):nth-child(-n+5){text-align:right}.al-keep{display:flex;flex-wrap:wrap;gap:8px 18px;align-items:center}"
            ".al-imp{cursor:pointer}.al-msg{margin:6px 0 0;font-size:14px}.al-pay li{margin:3px 0}",
    )]
