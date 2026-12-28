"""Minimum wage checker (round 87 D38, English only): your pay against the minimum wage you type, per day and per month, the shortfall so
far and a letter in the worker's own words. Script: static/t/min-wage.js with t/gstb-lib.js (rupees and paise). Tests: tests/min_wage.json.

Read on India Code on 27 December 2026, Code on Wages, 2019 (the copy tools/overtime_pay.py uses, as on 21 November 2025): sections 2(d),
2(k), 2(y), 5, 6, 9, 10, 45, 54(1)(a), 59, 60, 69(2). Quotes in VERIFY.md, round-87 block. PIB releases 2059119 and 2035284.
NOT read: any current rate notification, any floor wage, the Code on Wages (Central) Rules, 2026, any state rules. So no rate is shipped:
the visitor types it. The 2024 central rate below is shown only as a dated example."""

from tools.overtime_pay import SRC_WAGES, VERIFIED

SLUG = "minimum-wage-checker"

SRC_RATE = ("PIB, 26 September 2024: central minimum wage rates from 1 October 2024",
            "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2059119")
SRC_ALL = ("PIB, 22 July 2024: the Code on Wages makes minimum wages apply across jobs",
           "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2035284")
# PIB 2059119, read 27 December 2026: "Rs 783 a day ( Rs 20,358 per month)", area A, unskilled; the month is 26 days' pay.
OLD_RATE = dict(day="₹783", month="₹20,358", since="1 October 2024")
# Code on Wages: 2(y) first proviso, "exceeds one-half"; 45(6), "within a period of three years".
LAW = dict(half=0.5, claimMonths=36)

CSS = ".mw-k[hidden]{display:none!important}.mw-m{width:100%;font:inherit;min-height:17em}"


def tools(ui):
    fld, seg, sel, fs, t = ui.fld, ui.seg, ui.sel, ui.fs, ui.tool
    form = (
        fs("The minimum wage for your work",
           fld("rate", "Minimum wage, ₹", "From your government’s latest list, with dearness allowance (DA or VDA) added", "500", dec=True)
           + seg("rper", "That rate is for", [("d", "A day"), ("m", "A month"), ("h", "An hour")])
           + seg("who", "Where do you work?", [("s", "Most jobs"), ("c", "Bank, railway, central")],
                 "Second choice: also mines, oil fields, major ports, air transport, telecom, insurance, central public companies, and their contractors"))
        + fs("Your pay",
             fld("wage", "Your basic pay and DA, ₹", "For full work, before PF and other cuts. Leave out overtime and bonus", "10,000", dec=True)
             + seg("wper", "That pay is for", [("m", "A month"), ("d", "A day"), ("h", "An hour")])
             + fld("allow", "Other allowances for the same time, ₹", "Such as HRA and travel. Blank if none", "0", dec=True)
             + fld("days", "Paid days in a full month", "26 leaves out weekly offs. Use the number on your state’s list if it gives one", "26", dec=True, val="26")
             + '<div class="mw-k" hidden>' + fld("hours", "Hours in your normal day", "Used to turn hourly pay into a day’s pay", "8", dec=True, val="8") + "</div>"
             + fld("months", "Months you have been paid this much", "Blank counts one month", "1"))
        + ui.opt("For the letter", sel("cat", "Your kind of work", [("", "Not sure")] + [(x, x) for x in ("Unskilled", "Semi-skilled", "Skilled", "Highly skilled")],
                                       "As the rate list calls it")
                 + sel("area", "Your area on the list", [("", "Not sure"), ("A", "A"), ("B", "B"), ("C", "C"), ("1", "Zone 1"), ("2", "Zone 2"), ("3", "Zone 3")],
                       "Many lists have a different rate for each area"))
    )
    return [dict(
        slug=SLUG, group="salary", also=["money"], order=18, who=["salaried"],
        name="Minimum wage checker",
        title=f"Minimum wage checker: am I paid less? FY {ui.TAX_YEAR}",
        blurb="Paid less than the minimum wage? Compare your pay with the rate for your work, see the shortfall and get a letter to send.",
        desc="Check if you are paid below the minimum wage. Type the rate for your work and your pay to see the shortfall for a day and a "
             "month, with a letter to copy.",
        keywords=["minimum wage", "minimum wages", "paid less than minimum wage", "nyuntam vetan", "minimum wage shortfall", "low salary complaint",
                  "labour office complaint", "unskilled wage", "skilled wage", "daily wage", "code on wages section 5", "kam salary"],
        h1="Am I paid below the minimum wage?",
        lede="Type the minimum wage for your work and what you are paid. You see at once if you are paid less, by how much, and what to do next.",
        form=form, script="t/min-wage.js", scripts=("t/gstb-lib.js",), data=LAW, css=CSS,
        example={"rate": "500", "rper": "d", "wage": "10000", "wper": "m", "days": "26", "months": "6"},
        empty="Enter the minimum wage for your work.",
        out_title="Your pay against the minimum",
        rbar=True,
        next=[("salary-not-paid-on-time", "Pay is late or missing? What to do", "en"),  # round-105
              ("domestic-help-salary-planner", "You pay a house help? Work out the month’s pay", "en"),  # round-114
              ("overtime-and-per-day-salary-calculator", "Work out overtime or a pay cut for leave", "en"),
              ("statutory-bonus-calculator", "Check the yearly bonus the law gives you", "en")],
        assume="A month’s pay is a day’s pay times the paid days you enter, and a day’s pay is an hour’s pay times your normal hours. The rate is the one "
               "you type: this page does not know today’s rate for your state or your work.",
        small="Information, not advice. Not connected with any labour office. The officer who hears a claim decides what is due.",
        sections=[
            ("A worked example", "<p>Meena cleans an office. Say her state’s list gives ₹500 a day for her work. She is paid ₹10,000 a month for 26 days.</p>"
             + ui.table(["Step", "Amount"], [
                 ["Minimum for the month: ₹500 × 26", "₹13,000"],
                 ["She is paid", "₹10,000"],
                 ["Short each month", "₹3,000"],
                 ["Short over 6 months", "₹18,000"]])),
            ("How to find the rate for your work", ui.steps([
                ("See who sets it", "Your state government sets it for most jobs. The Central Government does for banks, railways, mines, telecom, "
                 "insurance, air transport, major ports and central public companies, and for contractors working there."),
                ("Get the latest list", "Look on your state labour department’s site, or ask the labour office. For central rates, use the Chief Labour "
                 "Commissioner’s site, clc.gov.in."),
                ("Pick your row", "Match your kind of work, your skill level and your area. Add the dearness allowance if it is listed on its own."),
            ]) + f"<p>We could not open today’s lists, so no rate is filled in for you. As an old example, the central rate for unskilled cleaning or "
                 f"building work in area A was {OLD_RATE['day']} a day ({OLD_RATE['month']} a month) from {OLD_RATE['since']}. The Central Government "
                 "said then that it revises its rates every April and October, so do not use that figure for today.</p>"),
            ("What the law says", ui.bullets([
                "<b>No one may pay less.</b> Section 5 of the Code on Wages, 2019 (page 9): “No employer shall pay to any employee wages less than the "
                "minimum rate of wages notified by the appropriate Government.”",
                "<b>You cannot sign it away.</b> An agreement to take less has no effect on what you are owed (section 60, page 27).",
                "<b>The employer has to prove payment.</b> In a claim for less pay, the burden is on the employer (section 59, page 27).",
                "<b>You have three years to claim</b>, counted from when the money was due. A later claim needs a good reason (section 45, page 22).",
                "<b>Extra money is possible.</b> The officer may add compensation of up to ten times the claim (section 45, page 22). That is the most, "
                "not what to expect.",
                "<b>Sent home early?</b> If your rate is by the day and there was no work to give you, you normally still get the full day’s wage (section 10, page 10).",
            ]) + "<p>Older rate lists stay in force until they are replaced (section 69, page 30).</p>"),
            ("Which pay counts", "<p>Basic pay and DA count. The Code leaves out HRA, travel, overtime, bonus and the employer’s PF. If the "
             "left-out part is more than half of your total pay, the part above half is added back (section 2(y), pages 7 and 8). Another line there counts "
             "HRA and travel for “payment of wages”. We have not confirmed how officers read the two together. So when your allowances decide the "
             "answer, this page says so and does not guess.</p>"),
            ("If you are paid less", ui.steps([
                ("Collect proof", "Payslips, bank entries or payment messages, attendance, your ID card, and the rate list."),
                ("Ask in writing", "Use the letter in your result. Keep a copy and note the date you gave it."),
                ("Go to the labour office", "You can file a claim yourself, or your registered trade union can file it for you. Ask which office hears wage claims in your area."),
            ])),
            ("Questions", ui.faq([
                ("Does it apply to private firms and small shops?", "Yes. The labour ministry says the Code makes minimum wages apply across all jobs, not only "
                 "a list of trades. Apprentices under the Apprentices Act are not counted as employees."),
                ("I am paid by the piece. What then?", "If only a time rate is fixed for your work, you must get at least that (section 12). Add up what you earn in "
                 "a day and enter it as a day’s pay."),
                ("I work more than my normal hours for this pay.", f"Then you may be owed overtime too. Compare pay for normal hours here, and use the "
                 f"{t('overtime-and-per-day-salary-calculator', 'overtime calculator')} for the rest."),
                ("Is there one minimum for all of India?", "The Code asks the Central Government to fix a floor wage that no state may go below (section 9). "
                 "We have not found an official notice fixing it, so check your state’s rate."),
                ("Is anything I type sent anywhere?", "No. It is worked out in your browser. It may be kept on this device; Start again clears it."),
            ])),
        ],
        sources=[SRC_WAGES, SRC_RATE, SRC_ALL], verified=VERIFIED,
    )]
