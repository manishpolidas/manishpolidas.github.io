"""Statutory bonus calculator (round 85, English only): the yearly bonus in chapter IV of the Code on Wages, 2019. Script:
static/t/statutory-bonus.js with t/biz-common.js (dates). Tests: tests/statutory_bonus.json.

Read on India Code on 27 December 2026 (quotes in VERIFY.md, round-85 block): sections 2, 26 to 31, 36 to 41, 60 and 69. The two
monthly wage limits in section 26(1) and (2) are fixed by notification. No notification under the Code could be opened, so both are
visitor fields with nothing preset. The ₹21,000 and ₹7,000 in the text are the old Act's, from the PIB note on the 2015 amendment."""

from tools import overtime_pay as OT

SLUG = "statutory-bonus-calculator"
VERIFIED = "2026-12-27"
SRC_OLD = ("PIB: the Payment of Bonus (Amendment) Act, 2015, the old limits of ₹21,000 and ₹7,000",
           "https://www.pib.gov.in/newsite/printrelease.aspx?relid=134313")


def tools(ui):
    fld, seg, sel, chk, fs, t = ui.fld, ui.seg, ui.sel, ui.chk, ui.fs, ui.tool
    form = (
        fs("Your job",
           sel("place", "Where you work", [
               ("firm", "Company, shop or factory with 20 or more people"), ("small", "Fewer than 20 people"),
               ("govt", "Government office or local body"), ("out", "School, college, non-profit hospital, LIC or RBI")],
               "20 people on any day of the year is enough", pick="firm")
           + seg("year", "Bonus for the year", [("2025-26", "2025-26"), ("2026-27", "2026-27")], "April to March. A Diwali 2026 bonus is usually for 2025-26"))
        + fs("Your pay and days",
             fld("basic", "Basic pay and DA, a month, ₹", "From your payslip. Take an average if it changed", "12,000")
             + fld("total", "Total pay, a month, ₹", "Optional: with HRA and all allowances. Raises your wages if basic is less than half", "20,000")
             + fld("days", "Days you worked in the year", "Count paid leave too", "300", dec=True)
             + fld("full", "Working days in the full year", "Leave out weekly offs", "300", dec=True))
        + fs("The limits fixed by your government",
             fld("lim", "Monthly wage limit to get a bonus, ₹", "Ask HR or the labour office. Blank if you don’t know", "")
             + fld("cap", "Monthly wage the bonus is worked on, ₹", "A separate, often lower, figure. Blank if you don’t know", "")
             + fld("minw", "Minimum wage for your work, a month, ₹", "Used when it is higher than the figure above", ""))
        + fs("What your employer has said",
             fld("rate", "Bonus declared, %", "Blank if not announced", "10", dec=True)
             + fld("had", "Puja or Diwali bonus already paid, ₹", "For the same year. The employer may subtract it", "0")
             + chk("fired", "I was dismissed for fraud, violence, theft or sexual harassment", "Theft includes damaging the firm’s property. The law stops the bonus in these cases"))
    )
    return [dict(
        slug=SLUG, group="salary", also=["money"], order=16, who=["salaried"],
        name="Statutory bonus calculator",
        blurb="The least and most yearly bonus the wages law gives you, from your pay and days worked, and the date it must be paid by.",
        keywords=["statutory bonus", "diwali bonus", "bonus calculator", "8.33 bonus", "minimum bonus", "payment of bonus act", "yearly bonus",
                  "annual bonus", "puja bonus", "bonus eligibility", "bonus kitna milega", "code on wages bonus"],
        h1="Statutory bonus calculator",
        title=f"Statutory bonus calculator: minimum 8.33% to 20% and last date, FY {ui.TAX_YEAR}",
        desc="Statutory bonus calculator: the least and most yearly or Diwali bonus under the Code on Wages, from your pay and days worked, "
             "and its last date.",
        lede="Many workers must get a bonus every year, even when the business makes no profit. Enter your pay and days worked to see the "
             "least you should get, the most the law asks for, and when it is due.",
        form=form,
        script="t/statutory-bonus.js", scripts=("t/biz-common.js",),
        example={"place": "firm", "year": "2025-26", "basic": "12000", "total": "20000", "days": "300", "full": "300", "rate": "10"},
        empty="Enter your basic pay and DA for one month.",
        out_title="Your yearly bonus",
        rbar=True,
        next=[("bonus-tax-calculator", "See the tax on your bonus"),
              ("overtime-and-per-day-salary-calculator", "Work out overtime or a leave cut", "en"),
              ("minimum-wage-checker", "Check if you are paid below the minimum wage", "en"),  # round-87 minimum-wage-checker
              ("household-budget-planner", "Plan where the bonus goes", "en"),
              ("salary-not-paid-on-time", "Salary itself is late? What to do", "en"),
              ("labour-code-salary-impact", "Will the 50% wage rule change your take-home?", "en")],  # round-115
        assume="Wages for the year are your monthly wages × 12, cut for the days you did not work. The least bonus is one-twelfth (8.33%) of "
               "that and the most is 20%. Whether your employer’s profits call for more than the least can’t be worked out here.",
        small="Information, not advice. The wage limits are the ones you type. State governments fix them for most private firms, so they can differ.",
        sections=[
            ("A worked example", "<p>Sunita’s basic pay and DA are ₹12,000 a month. She worked all 300 working days of the year. Her employer declares "
             "10%. We assume she is within the wage limit and no lower figure applies.</p>"
             + ui.table(["Step", "Amount"], [
                 ["Wages for the year: ₹12,000 × 12", "₹1,44,000"],
                 ["Least bonus: one-twelfth", "₹12,000"],
                 ["Most: 20%", "₹28,800"],
                 ["Her bonus at 10%", "₹14,400"]])
             + "<p>At 8.33%, a full year’s bonus is about one month’s wages. If she had worked 150 of the 300 days, each figure would be half.</p>"),
            ("What the law says", ui.bullets([
                "<b>Who gets it.</b> An employee with at least 30 days’ work in the year and wages within a monthly limit (section 26 of the Code on Wages, "
                "2019, page 15). The place must have 20 or more people (section 41, pages 19 and 20).",
                "<b>The least.</b> 8⅓% of your wages for the year or ₹100, whichever is higher, “whether or not the employer has any allocable surplus”. "
                "So it is due even without a profit.",
                "<b>The most.</b> 20% of your wages. It goes above the least only if the employer’s profits, worked out under the law, are enough.",
                "<b>By when.</b> Within eight months of the year’s end, into your bank account (section 39, page 19). The year runs from April to March, so that is "
                "30 November. The government can give the employer more time, up to two years in all.",
                "<b>You can’t sign it away.</b> An agreement giving up your bonus has no effect (section 60).",
            ])),
            ("The wage limits: please check them", "<p>There are two. One decides who gets a bonus. The other is the wage the bonus is worked on "
             "when you earn more than it; if the minimum wage is higher, that is used.</p>"
             "<p>Under the old bonus law, changed in 2015, they were ₹21,000 and ₹7,000 a month. The new Code keeps old amounts going until they "
             "are replaced (section 69), and lets each government fix new ones. We could not open any new notification, so we have not "
             "confirmed today’s figures and fill in nothing for you. Ask HR or the labour office.</p>"
             "<p>For most private firms the state government decides. For banks, railways, mines, telecom, insurance and central public "
             "companies, the central government does.</p>"),
            ("What can lower it or stop it", ui.bullets([
                "<b>Days not worked.</b> Your wages for the year are lower, so the bonus is too. Paid leave, paid maternity leave, lay-off and time off for "
                "a work injury count as days worked.",
                "<b>A festival bonus already paid.</b> The employer may subtract it (section 37).",
                "<b>Misconduct that cost the firm money.</b> The loss may be taken from that year’s bonus (section 38).",
                "<b>Dismissal</b> for fraud, violence at work, theft or damage, or a conviction for sexual harassment (section 29).",
                "<b>A new business.</b> In its first five years of selling, it owes a bonus only for a year with a profit.",
                "<b>Public sector.</b> A public company is covered only if it competes with private firms and earns enough from that.",
            ])),
            ("If you did not get it", ui.steps([
                ("Check the date", "Has 30 November passed? If so, ask whether the employer was given more time."),
                ("Ask in writing", "Give your monthly wages, days worked and the figure from this page. Ask which wage limits they used."),
                ("Go to the labour office", "It can tell you how to make a claim. Claims have a time limit, so don’t wait."),
            ])),
            ("Questions", ui.faq([
                ("Is a Diwali bonus the same thing?", "It can be. If your employer pays a festival bonus, it may count towards the yearly bonus. If the "
                 "two together are less than the least bonus, the rest is still due."),
                ("I left during the year. Do I still get it?", "The law asks for at least 30 days’ work in the year, not that you stay to the end. Ask for it "
                 f"with your {t('full-and-final-settlement-calculator', 'final settlement')}."),
                ("Do managers get it?", "They can. The law counts supervisors and managers as employees, but the wage limit leaves many out."),
                ("Which days count towards the 30?", "The law says “thirty days work”. Paid leave counts when the bonus is cut for days missed, but it "
                 "may not count towards the 30. If you are close to 30, ask the labour office."),
                ("What are wages here?", "Basic pay, DA and any retaining allowance. HRA, overtime, commission and conveyance are left out, unless what is left "
                 "out is more than half of your total pay. Then the extra is added back. Enter your total pay to have this done."),
                ("Is anything I type sent anywhere?", "No. It is worked out in your browser. It may be kept on this device; Start again clears it."),
            ])),
        ],
        sources=[OT.SRC_WAGES, SRC_OLD, OT.SRC_PIB], verified=VERIFIED,
    )]
