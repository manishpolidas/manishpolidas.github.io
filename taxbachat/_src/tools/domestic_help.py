"""Domestic help salary planner: this month's pay after leave and advance, a slip, and the cash needed for a year. (round 114 I33, English only.)
Script: static/t/domestic-help.js with t/gstb-lib.js. Tests: tests/domestic_help.json.

Read on India Code on 27 December 2026, Code on Wages, 2019 (as on 21 November 2025): 50(4) registers, notices and wage slips do not apply "to the extent he employs not
more than five persons for agriculture or domestic purpose", but the employer "shall produce ... the reasonable proof of the payment of wages" when asked (page 23);
17(1)(iv) monthly pay "before the expiry of the seventh day of the succeeding month" (page 12); 18(2)(b), (f)(i) cuts for absence and advances; 18(3) all cuts "shall
not exceed fifty per cent. of such wages" (page 13); 20(2) the cut for absence in proportion (page 14); 41(2) yearly bonus: "twenty or more persons" (page 20).
NOT settled: "employee" means a person employed "by an establishment" (2(k)), a place of "industry, trade, business, manufacture or occupation" (2(m)). Whether a home is
one was not confirmed, so the page gives these as a fair guide, not as a duty. NOT read: any state's minimum wage for domestic work, any state rule or welfare board."""
from tools.overtime_pay import SRC_WAGES

SLUG = "domestic-help-salary-planner"
VERIFIED = "2026-12-27"
LAW = dict(half=0.5)
CSS = ".dhs-m{width:100%;font:inherit;min-height:15em}.dhs-l{margin:6px 0 0;padding-inline-start:20px}.dhs-l li{margin:4px 0}"


def tools(ui):
    fs, fld, seg, opt, t = ui.fs, ui.fld, ui.seg, ui.opt, ui.tool
    form = (
        fs("This month",
           fld("pay", "Monthly pay, ₹", "For a full month", "9,000", dec=True)
           + fld("leave", "Days off taken this month", "Leave out the weekly day off. A half day is 0.5", "4", dec=True)
           + fld("free", "Paid days off you give in a month", "Days off up to this number are not cut", "2", dec=True))
        + opt("Advance, extra days or a gift this month",
              fld("adv", "Advance still to be paid back, ₹", "Before this month", "6,000", dec=True)
              + fld("rec", "Take back this month, ₹", "Agree on it first", "1,000", dec=True)
              + fld("extra", "Extra days worked", "Paid at the same day rate", "0", dec=True)
              + fld("gift", "Bonus or gift this month, ₹", "", "0", dec=True))
        + opt("Plan the year, and check the minimum wage",
              fld("bonus", "Festival bonus in a year, ₹", "Many homes give one month’s pay. It is your choice", "9,000", dec=True)
              + fld("min", "Your state’s minimum for this work and these hours, ₹ a month", "From the state labour department’s list", "", dec=True)
              + seg("basis", "Work out one day’s pay by", [("30", "30 days"), ("26", "26 days")], "26 leaves out weekly days off, so each day is worth more")))
    return [dict(
        slug=SLUG, group="money", also=["salary"], order=74, who=["salaried", "home"],
        name="Domestic help salary planner",
        title="Maid salary calculator: leave and advance",
        blurb="Pay a maid, cook, driver or carer? Work out this month’s pay after leave and advance, copy a pay slip, and see the cost for a year.",
        desc="Maid salary calculator for homes: work out this month’s pay after leave and advance, copy a simple pay slip, and see what you need for the whole year.",
        keywords=["maid salary calculator", "maid salary leave and bonus", "domestic help salary", "house help salary slip", "cook salary", "driver salary", "nanny salary",
                  "servant salary leave cut", "maid advance recovery", "maid bonus diwali", "kaamwali salary", "bai ki salary"],
        h1="Work out your house help’s pay",
        lede="For a maid, cook, driver, nanny or carer you pay yourself. Enter the monthly pay and the days off. You see what to pay this month, a slip you can share, and the cost for a year.",
        form=form, script="t/domestic-help.js", scripts=("t/gstb-lib.js",), css=CSS, data=LAW, layout="stack",
        example={"pay": "9000", "leave": "4", "free": "2", "adv": "6000", "rec": "1000", "bonus": "9000", "basis": "30"},
        empty="Enter the monthly pay.",
        out_title="What to pay",
        next=[("minimum-wage-checker", "Compare the pay with the minimum wage by day or hour", "en"),
              ("household-budget-planner", "Fit this in your household budget", "en"),
              ("overtime-and-per-day-salary-calculator", "Extra hours? Work out overtime", "en")],
        assume="Every day is worth the same: the monthly pay divided by 30 or 26. The year counts 12 full months and the festival bonus, with no unpaid leave. PF, insurance and tax are not worked out.",
        small="Information, not advice. Not connected with any labour office. The slip is a simple note between you and your worker, not an official form.",
        sections=[
            ("A worked example", "<p>Lakshmi cooks for a family for ₹9,000 a month. She took 4 days off. The family gives 2 paid days off. She is also paying back an advance of ₹6,000.</p>"
             + ui.table(["Step", "Amount"], [
                 ["Full month", "₹9,000"], ["One day: ₹9,000 ÷ 30", "₹300"], ["Cut for 2 unpaid days", "₹600"], ["Advance taken back", "₹1,000"], ["Pay this month", "₹7,400"]])
             + "<p>The advance left is ₹5,000. With a festival bonus of ₹9,000, the year costs ₹1,17,000, or ₹9,750 a month.</p>"),
            ("Agree on these on day one", ui.bullets([
                "The work, the hours and the weekly day off.", "The pay, and the day of the month you pay it.", "Paid days off, and what one extra day off costs.",
                "How an advance is paid back, a little each month.", "Festival bonus, yearly raise, meals and travel."])),
            ("What the law says", "<p>The Code on Wages, 2019 speaks of homes in one place. If you employ up to five people only for home or family work, you need not keep registers or "
             "give wage slips. But you must show fair proof that you paid, if an officer asks (section 50, page 23). So a signed slip or a bank or UPI record is useful to you both.</p>"
             "<p>We could not confirm that every other part of the Code covers work in a home. These parts are still a fair guide:</p>" + ui.bullets([
                 "Pay by the 7th of the next month.", "Cut only for the days not worked, in proportion.", "Keep all cuts together within half of the month’s pay."])
             + "<p>Some states may fix a minimum wage for house work or run a welfare fund for these workers. We have not checked the states. Ask your state’s labour department.</p>"),
            ("Is a yearly bonus required?", "<p>The yearly bonus in the Code is for places with 20 or more people. We found no rule there for one home, so a festival bonus is by custom and by what you agreed. "
             "Put a little aside each month for it.</p>"),
            ("Questions", ui.faq([
                ("Should I divide by 30 or 26?", "Both are used. With 30, a day off costs the worker less. With 26, it costs more, but an extra day also earns more. Pick one, tell your worker, and stay with it."),
                ("Can I cut pay for the weekly day off?", "Leave the weekly day off out of this sum. A monthly pay normally covers it."),
                ("We were away for two weeks. Do I pay?", "The worker was ready to work, so many homes pay in full. It is best to agree on this before you go."),
                ("How do I take back a big advance?", "Take a small part each month. The result shows how many months it needs."),
                ("Is anything I type sent?", "No. It stays in this browser until you press Start again."),
            ])),
        ],
        sources=[SRC_WAGES], verified=VERIFIED,
    )]
