"""Professional tax planning, planner tool: compare your tax plan scenarios side by side, for salaried people.

Today comes from the same saved inputs as the planning steps. Each scenario is Today with a few levers changed. Limits come from this site's own data
(static/tax.js TB.tax.L and static/t/struct-common.js): standard deduction, 80C ₹1.5 lakh, 80D ₹25,000 or ₹50,000, 80CCD(1B) ₹50,000, home-loan interest
₹2 lakh, employer NPS 14% (new) or 10% (old) of basic pay inside ₹7.5 lakh with employer PF, the meal and car-lease values.
Scripts: static/t/pro-scenarios.js (the sums, TB.pro.scenarios) and static/t/pro-scenarios-page.js (the form and the report)."""

VERIFIED = "2026-12-12"

import config as C
from tools._pro_steps import strip, CSS as STEPS_CSS


CSS = (STEPS_CSS
       + ".sc-t td,.sc-t th{vertical-align:top}.sc-t td:first-child{font-weight:600}.sc-best{font-weight:700;text-decoration:underline}"
       ".sc-n{color:var(--muted)}.sc-w{border-left:4px solid var(--rule);padding:.5rem .8rem;background:var(--face)}"
       ".sc-pre{display:flex;flex-wrap:wrap;gap:.4rem .9rem;margin:.2rem 0 .8rem}"
       "#tout details{margin:.4rem 0}#tout details ul{margin:.3rem 0 .3rem 1.2rem}@media print{.sc-pre{display:none}}")

PRESETS = [("job", "Take the new job offer"), ("home", "Buy a home"), ("max", "Max out old-regime deductions"), ("metro", "Move to a metro")]


def tools(ui):
    fld, seg, chk, fs, opt = ui.fld, ui.seg, ui.chk, ui.fs, ui.opt

    def scenario(n):
        p = f"sc{n}"
        same = "Blank means the same as Today."
        return (chk(p + "on", "Use this scenario", "Tick it to show this column")
                + fld(p + "name", "Name", "Kept in this browser; not put in a share link", "Scenario " + str(n), kind="text")
                + fld(p + "ctc", "Yearly package (CTC)", same, "same as Today")
                + fld(p + "inc", "Increment on the package, %", "Applied to the package above", "0", dec=True)
                + fld(p + "bonusX", "Extra bonus on top of the package", "Taxed as salary", "0")
                + seg(p + "regime", "Regime", [("same", "As Today"), ("best", "Cheaper"), ("new", "New"), ("old", "Old")])
                + fld(p + "enps", "Employer NPS a year", "Salary structure: part of the package", "same as Today")
                + fld(p + "food", "Meal card a year", "", "same as Today")
                + fld(p + "lta", "LTA a year", "Old regime; taken as claimed against tickets", "same as Today")
                + fld(p + "car", "Car lease a year", "Taxed at a flat monthly value; see the notes", "same as Today")
                + fld(p + "rent", "Rent a year", "", "same as Today")
                + seg(p + "city", "City", [("same", "As Today"), ("metro", "8 big cities"), ("other", "Elsewhere")], "Big 8: Mumbai, Delhi, Kolkata, Chennai, Bengaluru, Hyderabad, Pune, Ahmedabad")
                + fld(p + "homeInt", "Home-loan interest a year: your share", "", "same as Today")
                + fld(p + "homePrin", "Home-loan principal a year: your share", "", "same as Today")
                + fld(p + "c80", "Other 80C a year", "PPF, ELSS, life insurance; not your PF", "same as Today")
                + fld(p + "d80self", "Health premium: you and family", "", "same as Today")
                + fld(p + "nps1b", "Your own NPS (80CCD(1B))", "", "same as Today")
                + fld(p + "swM", "Job switch: months with today’s employer", "1 to 11, counted from April. Blank: no switch", "6")
                + fld(p + "ctc2", "Job switch: new employer’s yearly package", "Blank: the same package", "same as Today")
                + fld(p + "spouseIncome", "Spouse’s salary a year", "", "same as Today"))

    pre = '<p class="sc-pre">' + "".join(f'<button type="button" class="lnk" data-preset="{k}">{t}</button>' for k, t in PRESETS) + "</p>"
    form = (
        strip("pro-scenario-compare")
        + fs("Today: your pay, a year",
             fld("ctc", "Yearly pay package (CTC)", "Everything in the offer, bonus included", "30,00,000", p="salary")
             + fld("basic", "Basic pay with DA", "Blank: half of the package", "0", p="basic")
             + fld("hra", "HRA you receive", "", "0", p="hra")
             + fld("epfEr", "Employer PF", "Part of the package, not paid to you", "0")
             + fld("epf", "Your own PF and VPF", "", "0", p="epf")
             + fld("enps", "Employer NPS", "Part of the package", "0")
             + fld("food", "Meal card", "Part of the package", "0")
             + fld("lta", "LTA", "Part of the package", "0")
             + fld("phone", "Phone and internet reimbursement", "Part of the package", "0")
             + fld("car", "Car lease", "Part of the package", "0")
             + fld("gratuity", "Gratuity in the package", "Not paid out while you work", "0"),
             "Cash pay = package less employer PF, gratuity, employer NPS, car lease and your own PF, then less tax.")
        + fs("Today: where you live and what you claim",
             fld("rent", "Rent paid a year", "", "0", p="rent")
             + seg("city", "City", [("metro", "8 big cities"), ("other", "Elsewhere")], "Big 8: Mumbai, Delhi, Kolkata, Chennai, Bengaluru, Hyderabad, Pune, Ahmedabad", p="city")
             + fld("age", "Your age", "Years", "35", p="age")
             + seg("regime", "Regime you use now", [("best", "Cheaper"), ("new", "New"), ("old", "Old")], p="regime")
             + fld("d80self", "Health premium: you, spouse and children", "Paid in the year", "0")
             + fld("d80par", "Health premium: your parents", "Paid in the year", "0")
             + chk("parSenior", "A parent is 60 or older")
             + fld("c80", "Other 80C", "PPF, ELSS, life insurance, tuition; not your PF. 80C is now section 123", "0")
             + fld("nps1b", "Your own NPS (80CCD(1B))", "Over ₹50,000 counts under 80CCD(1), within the 80C limit (now sections 124 and 123)", "0")
             + fld("homeInt", "Home-loan interest a year: your share", "Only the part you claim", "0", p="home")
             + fld("homePrin", "Home-loan principal a year: your share", "Only the part you claim", "0", p="prin")
             + fld("spouseIncome", "Spouse’s salary a year", "Blank or 0 if none", "0"))
        + fs("Start from an example", pre,
             "An example fills the next empty scenario with round, made-up figures. Change them to yours.")
        + fs("Scenario 1", scenario(1), "Type only what changes. Whatever you leave blank stays as Today.")
        + opt("Scenario 2", scenario(2), "Optional")
        + opt("Scenario 3", scenario(3), "Optional")
        + fs("Three years ahead",
             fld("scRise", "Expected pay rise a year, %", "Used for the next two years; blank means 8", "8", dec=True),
             "The later years assume today’s slabs, limits and rebate. Budgets change them.")
    )
    srcs = [
        ("Income-tax Act, 2025, the sections on salary, HRA and deductions (Income Tax Department, PDF)",
         "https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf"),
    ]
    return [dict(
        slug="pro-scenario-compare",
        group="salary",
        order=49,
        name="Compare your tax plan scenarios",
        title="Compare your tax plan scenarios side by side",
        desc="Compare your tax plan scenarios: a new job, a home, old-regime deductions or a metro move beside today, "
             "with tax, take-home, money locked in and three years.",
        blurb="Up to three what-if scenarios beside today: tax in both regimes, take-home a month, money locked in, three years and what drives each gap.",
        keywords=["compare tax scenarios", "new job tax", "buy a home tax", "old vs new regime", "take home salary", "job switch tax", "tax what if", "salary planning", "metro move hra", "salaried"],
        h1="Compare your tax plan scenarios",
        lede="A planner tool for salaried people. Start from today’s pay and claims, change a few levers in up to three scenarios, and see tax in both regimes, what you "
             "keep to spend each month, what is locked in, and the next three years, side by side. Pick one and its lever changes join your plan.",
        form=form,
        script="t/pro-scenarios-page.js",
        scripts=("t/struct-common.js", "t/pro-common.js", "t/pro-scenarios.js"),
        css=CSS,
        example={"ctc": "3000000", "basic": "1200000", "hra": "480000", "epfEr": "144000", "epf": "144000", "rent": "420000", "city": "metro", "age": "35",
                 "c80": "20000", "scRise": "8", "sc1on": True, "sc1name": "Take the new job offer", "sc1swM": "6", "sc1ctc2": "3750000",
                 "sc2on": True, "sc2name": "Max out old-regime deductions", "sc2regime": "old", "sc2c80": "6000", "sc2nps1b": "50000", "sc2d80self": "25000"},
        layout="stack",
        out_title="Your scenarios side by side",
        empty="Enter your pay to see your scenarios.",
        sections=[
            ("How to read it", "<p>Every column starts from Today and changes only the levers you typed. “Left to spend” is what is left of your pay after tax, your own "
             "80C, NPS and loan-principal money, health premiums, rent and loan interest, plus your spouse’s pay after tax if you entered it. “Locked in” is employer and own "
             "PF, employer NPS, your own 80C and NPS money and loan principal: it is yours, but not for spending now. Total wealth is the two added. A scenario can win on one and "
             "lose on the other, and the page says so. “Choose this scenario” saves it in this browser, with the lever changes that move you from Today to it as actions for your full report.</p>"),
            ("The rules this page uses", ui.bullets([
                "<b>Regimes.</b> Slabs, rebate and the standard deduction come from this site’s own tax data for the year shown. Old regime: HRA, LTA, 80C, 80D, 80CCD(1B) (now sections 123, 126 and 124) and up to ₹2 lakh of home-loan interest. "
                "<i>Status: from this site’s slab and deduction pages.</i>",
                "<b>Job switch.</b> Two employers in a year share one standard deduction, taken once on the combined salary. Each employer deducts TDS without knowing the other’s pay, so the "
                "final tax comes out in the return. <i>Status: general rule; check your payslips and Form 16 from both employers.</i>",
                "<b>Employer NPS.</b> Deductible up to 14% of basic pay (new regime) or 10% (old), with employer PF and NPS together inside ₹7.5 lakh. <i>Status: from this site’s salary-structure pages; confirm with your employer.</i>",
                "<b>Meal card and car lease.</b> Meal value of ₹200 a meal for 22 days a month; a car lease taxed at a flat monthly value. <i>Status: from this site’s salary-structure pages; "
                "figures that this site has not confirmed at the source are flagged there.</i>",
                "<b>New package after a switch.</b> Taken to keep the shape of today’s package, with no meal card, LTA, car lease or employer NPS. Replace it by typing a package and changing the levers.",
            ])),
            ("Questions", ui.faq([
                ("Is my data sent anywhere?", "No. The sums run in your browser and the figures are kept in this browser only. A share link carries the figures you typed in its address, so send it only to someone you are happy to show them to."),
                ("Why is “left to spend” lower when I save more?", "Because money you put into your own investments or loan principal is no longer spendable. It reappears in “locked in”, and the total wealth row counts both."),
            ])),
        ],
        sources=srcs + [C.NPS_80CCE],
        verified=VERIFIED,
        assume="Information, not advice. A planning aid based on what you type and on this site’s own data. Later years assume today’s slabs and limits. "
               "Check each figure with the Income Tax Department’s portal and see a chartered accountant before you act.",
    )]
