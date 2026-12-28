"""Overtime and per-day salary calculator (round 85, English only): overtime at twice the hourly wage, the cut for unpaid leave and
pay for part of a month. Script: static/t/overtime-pay.js with t/gstb-lib.js (rupees and paise). Tests: tests/overtime_pay.json.

Read on India Code on 27 December 2026 (quotes in VERIFY.md, round-85 block): Code on Wages, 2019, sections 13, 14, 17, 18, 20;
Occupational Safety, Health and Working Conditions Code, 2020, sections 25 and 27. The Code on Wages (Central) Rules, 2026 could
not be opened, so nothing here rests on them. The 26 or 30 day divisor is the visitor's choice."""

SLUG = "overtime-and-per-day-salary-calculator"
VERIFIED = "2026-12-27"

SRC_WAGES = ("Code on Wages, 2019 (Act 29 of 2019), as on 21 November 2025, on India Code",
             "https://indiacode.gov.in/items/77a51a9b-c4c0-455c-809c-13d2efb3c8e5")
SRC_OSH = ("Occupational Safety, Health and Working Conditions Code, 2020, sections 25 and 27, on India Code",
           "https://indiacode.gov.in/items/68f0e43a-9120-4028-8e08-0f63f5a0e061")
SRC_PIB = ("PIB, 23 November 2025: what the Code on Wages, 2019 changes",
           "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2193095")


def tools(ui):
    fld, seg, fs, t = ui.fld, ui.seg, ui.fs, ui.tool

    def k(kind, inner):
        return f'<div class="otp-k" data-k="{kind}">{inner}</div>'

    form = (
        fs("What to work out",
           seg("what", "I want to know", [("ot", "Overtime"), ("cut", "Leave cut"), ("part", "Part month")],
               "Leave cut: unpaid days. Part month: you joined or left mid-month")
           + fld("pay", "Your monthly pay, ₹", "Basic pay and DA, plus any allowances your employer counts. Before PF and tax", "26,000", dec=True)
           + seg("basis", "Divide the month by", [("26", "26 days"), ("30", "30 days"), ("own", "Other")],
                 "26 leaves out weekly offs; 30 counts every day. Look in your appointment letter")
           + k("own", fld("own", "Days to divide by", "Such as 22 for a five-day week, or 31", "22", dec=True)))
        + fs("Your days and hours",
             k("ot", fld("normal", "Hours in your normal day", "Without overtime", "8", dec=True)
               + fld("hrs", "Extra hours you worked", "Count part hours too: 1 hour 30 minutes is 1.5", "10", dec=True))
             + k("cut", fld("away", "Unpaid days", "A half day is 0.5", "2", dec=True)
                 + fld("due", "Days you were due to work this month", "Optional: checks the cut against the legal limit", "26", dec=True))
             + k("part", fld("worked", "Days to be paid for", "Counted the same way as the days above", "12", dec=True))
             + fld("got", "What your employer paid or cut, ₹", "Optional: compares it with this working", "2,000", dec=True))
    )
    return [dict(
        slug=SLUG, group="salary", also=["money"], order=17, who=["salaried"],
        name="Overtime and per-day salary calculator",
        blurb="Overtime at twice your hourly pay, the cut for unpaid leave, and pay for part of a month, with the working.",
        keywords=["overtime", "overtime pay", "per day salary", "one day salary", "loss of pay", "lop", "leave deduction", "salary cut",
                  "half day salary", "part month salary", "26 days or 30 days", "overtime kitna banta hai", "hourly pay"],
        h1="Overtime and per-day salary calculator",
        title=f"Overtime and per-day salary calculator: leave cut and part month, FY {ui.TAX_YEAR}",
        desc="Overtime and per-day salary calculator: overtime at twice your hourly pay, the salary cut for unpaid leave, and pay for part "
             "of a month.",
        lede="Worked extra hours, took unpaid leave, or joined mid-month? Enter your monthly pay to see what one day and one hour are worth, "
             "and what you should get.",
        form=form,
        script="t/overtime-pay.js", scripts=("t/gstb-lib.js",),
        css=".otp-k[hidden]{display:none!important}",
        example={"what": "ot", "pay": "26000", "basis": "26", "normal": "8", "hrs": "10"},
        empty="Enter your monthly pay.",
        out_title="Your pay",
        rbar=True,
        next=[("salary-not-paid-on-time", "Salary not paid at all? See how late it is and what to do", "en"),  # round-105
              ("leave-carry-forward-checker", "Unused leave about to lapse? Check the rule", "en"),  # round-114
              ("minimum-wage-checker", "Check if you are paid below the minimum wage", "en"),  # round-87 minimum-wage-checker
              ("statutory-bonus-calculator", "Check the yearly bonus the law gives you", "en"),
              ("full-and-final-settlement-calculator", "Leaving? Work out your final settlement"),
              ("in-hand-salary-calculator", "In-hand salary after unpaid leave, PF and tax")],
        assume="One day is your monthly pay divided by the number you pick, and one hour is one day divided by your normal hours. Overtime is "
               "worked at exactly twice that, the least the law allows. PF, ESI, tax and other cuts are not worked out here.",
        small="Information, not advice. Labour rules differ by state, and many states make their own under the same law. Check the rule for "
              "your state and your job.",
        sections=[
            ("A worked example", "<p>Ravi earns ₹26,000 a month for an 8-hour day. His employer divides the month by 26. He works 10 extra hours.</p>"
             + ui.table(["Step", "Amount"], [
                 ["One day: ₹26,000 ÷ 26", "₹1,000"],
                 ["One hour: ₹1,000 ÷ 8", "₹125"],
                 ["One overtime hour: ₹125 × 2", "₹250"],
                 ["10 overtime hours", "₹2,500"]])
             + "<p>If he takes 2 days of unpaid leave instead, the cut is 2 × ₹1,000 = ₹2,000. If the month is divided by 30, one day is "
               "₹866.67 and the cut is ₹1,733.33.</p>"),
            ("What the law says", ui.bullets([
                "<b>Overtime is at least double.</b> Section 14 of the Code on Wages, 2019 (page 11) says the overtime rate “shall not be less than twice "
                "the normal rate of wages”. It counts every hour “or part of an hour” beyond the normal working day. The Code has been in "
                "force since 21 November 2025.",
                "<b>A leave cut must be in proportion.</b> Under section 20 (page 14), the cut can’t be a bigger share of your pay than the share of working "
                "time you missed. Miss 2 of 26 working days, and the cut can be up to 2/26 of the month’s pay.",
                "<b>A normal day is up to 8 hours for workers.</b> The workplace safety code of 2020 (section 25) sets this. Its section 27 also "
                "asks for the worker’s consent before overtime.",
                "<b>Monthly pay has a date.</b> Section 17 (page 12) says it must reach you before the seventh day of the next month ends.",
            ])),
            ("26 days or 30 days?", "<p>The Code does not name a number for a monthly salary. A smaller number makes one day worth more. That "
             "helps you on overtime but makes a leave cut bigger. The fair test is that your employer uses the same number for both. The "
             "table in your result shows each way.</p>"),
            ("Who may not get overtime at double", ui.bullets([
                "Section 14 speaks of employees whose minimum wage has been fixed by the hour, the day or a longer period. Managers and some "
                "office staff may find it does not reach them.",
                "Emergency work, on-and-off duty and a few other kinds of work have their own conditions (section 13).",
                "Most private firms come under their state’s rules. Banks, railways, mines, telecom, insurance and central public companies "
                "come under the central rules. We could not open the Code on Wages (Central) Rules, 2026 or the state rules, so extra "
                "conditions in them are not shown.",
            ])),
            ("If the figure looks wrong", ui.steps([
                ("Collect proof", "Attendance record, shift messages, payslip and appointment letter."),
                ("Ask for the working in writing", "Which pay was used, which number of days and how many hours."),
                ("Go to the labour office", "If it is not settled, your area’s labour office can tell you how to make a claim."),
            ])),
            ("Questions", ui.faq([
                ("Which pay counts for overtime, basic or gross?", "Start with basic pay and DA. The Code’s meaning of wages leaves out some "
                 "allowances, but adds them back when they are more than half of total pay, and counts HRA and conveyance for paying wages. "
                 "This is not simple, so try both figures and ask your employer which they use."),
                ("Is work on my weekly off overtime?", "The government may fix pay for work on a rest day at not less than the overtime rate. "
                 "Check your state’s rule, and enter those hours as extra hours if it applies."),
                ("Can my employer cut pay for coming late?", "The law allows a cut for part of a day, but only in proportion to the time missed. "
                 "For two hours of an 8-hour day, enter 0.25 of a day."),
                ("Is overtime taxed?", f"Yes, as salary. See the {t('bonus-tax-calculator', 'bonus tax calculator')} for the tax on a one-off amount."),
                ("Is anything I type sent anywhere?", "No. It is worked out in your browser. It may be kept on this device; Start again clears it."),
            ])),
        ],
        sources=[SRC_WAGES, SRC_OSH, SRC_PIB], verified=VERIFIED,
    )]
