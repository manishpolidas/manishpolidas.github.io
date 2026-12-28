"""Year-end planner, 31 March (round 69, English only): January to March of the tax year. Pick your regime, the kinds
of income you have and what is already done; see only the dated actions that apply, in date order, as a list to print
and an .ics file. Script: static/t/year-end-planner.js (TB.calc["year-end-31-march-planner"]). Tests:
tests/year_end_planner.json. CSS prefix: yp-.

Every date and every line of "what to do" is read from the tax calendar (tools/tax_calendar.py items(), each row with
its own source and status) and handed to the page through TB.T.data(); config.DEADLINES (mar15, mar31) is checked
against the same rows, as tools/year_end_checklist.py does. No date, rate or limit is typed here or in the script.
The investment maths stays on march-tax-saver and proof-gap-rescue; this page only links them.
The updated-return window has no row in the calendar, so the page sends the reader to the updated return calculator
for it instead of giving a date."""
import config as C
from tools import tax_calendar as CAL

VERIFIED = "2026-12-27"
SLUG = "year-end-31-march-planner"

# calendar row id -> the page (calculator or guide) that does the working for it: (slug, label)
ROWS = {
    "belated-ay2627": ("late-filing-fee-calculator", "Late filing fee calculator"),
    "proofs-2027": ("proof-gap-rescue", "Proof-gap rescue: declared against proven"),
    "adv4-2027": ("advance-tax-calculator", "Advance tax calculator"),
    "mar31-80c": ("march-tax-saver", "March tax saver: the room left in each limit"),
    "mar31-harvest": ("tax-loss-harvesting-calculator", "Tax-loss harvesting calculator"),
    "revised-ay2627": ("revised-return-checker", "Revised return checker"),
    "mar31-msme": ("pay-msme-suppliers-within-45-days", "Pay MSME suppliers within 45 days"),
    "apr1-forms": ("choose-the-cheaper-regime", "Old or new regime for next year"),
}

CSS = (".yp-l{margin:6px 0 0;padding-inline-start:20px}.yp-l li{margin:.5em 0}.yp-l .yp-d{font-weight:600}"
       ".yp-l small{display:block;color:var(--mut,#555)}.yp-b{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0}"
       ".yp-p{color:var(--mut,#555)}")


def _data():
    cal = {i["id"]: i for i in CAL.items()}
    for cid, key in (("adv4-2027", "mar15"), ("mar31-80c", "mar31"), ("mar31-harvest", "mar31"),
                     ("revised-ay2627", "mar31")):
        assert cal[cid]["iso"] == C.DEADLINES[key]["iso"], f"tax calendar {cid} and config.DEADLINES[{key}] disagree"
    rows = {}
    for cid, (slug, label) in ROWS.items():
        r = cal[cid]
        rows[cid] = dict(iso=r["iso"], title=r["title"], what=r["what"], approx=bool(r["approx"]),
                         status=CAL.STATUS[r["status"]], href=f"{slug}/", label=label)
    return dict(rows=rows, year=C.TAX_YEAR, end=C.DEADLINES["mar31"]["iso"])


def tools(ui):
    fld = ui.fld
    form = (
        ui.fs("You",
              ui.seg("regime", "Regime for " + ui.TAX_YEAR, [("old", "Old"), ("new", "New"), ("unsure", "Not sure")],
                     "The regime you told your employer, or the one you will pick in your return")
              + ui.chk("sal", "Salary or pension")
              + ui.chk("biz", "Business or profession, freelance fees included")
              + ui.chk("pres", "On the presumptive scheme for that business or profession")
              + ui.chk("cg", "Shares, mutual funds or other assets sold, or held to sell")
              + ui.chk("oth", "Rent, interest or other income with little or no TDS"))
        + ui.fs("What is already done",
                ui.chk("advdone", "Advance tax for " + ui.TAX_YEAR + " is fully paid, or TDS covers all the tax")
                + ui.chk("proofdone", "Investment proofs given to my employer")
                + ui.chk("invdone", "Tax-saving investments for the year are done")
                + ui.chk("gaindone", "Gains and losses for the year reviewed")
                + ui.chk("lastnot", "My return for the previous tax year (2025-26) is not filed yet")
                + ui.chk("lastfix", "My filed return for 2025-26 needs a correction")
                + ui.chk("leftout", "Income was left out of an earlier year’s return"))
        + ui.fs("Optional",
                ui.date("cutoff", "Your employer’s last date for proofs", "Your employer sets it; leave blank if you "
                        "don’t know it")
                + fld("who", "Name on the list", "Only for the printout; stays in this browser", "Me", kind="text"))
    )
    t = dict(
        slug=SLUG, group="tax", also=["salary", "invest"], order=72,
        name="Year-end planner, 31 March",
        title="Year-end planner: your dated tax actions to 31 March",
        blurb="January to March: pick your regime, your income and what is done. Get only the dated actions that "
              "apply to you, as a list to print and a calendar file.",
        keywords=["31 march tax planner", "year end tax checklist", "before 31 march", "advance tax 15 march",
                  "investment proof deadline", "revised return deadline", "tax deadlines january to march",
                  "tax calendar ics"],
        h1="Year-end planner: your tax actions before 31 March",
        lede="Pick your regime, the income you have and what is already done. See only the dated actions left for you, "
             "from the site’s tax calendar, in date order. Print the list or add it to your calendar.",
        desc=f"FY {C.TAX_YEAR} year-end planner: pick your regime, income and what is done, and get only your dated "
             "actions before 31 March, to print or add to a calendar.",
        form=form, script="t/year-end-planner.js", css=CSS, layout="stack", who=["salaried", "biz", "inv", "senior"],
        example={"regime": "old", "sal": "true", "cg": "true", "oth": "true"},
        empty="Choose your regime and tick your income to see your dated actions.",
        out_title="Your actions before 31 March",
        assume="Dates from the site’s tax calendar for tax year " + ui.TAX_YEAR + ", each with its own source and "
               "status. Dates already behind today’s date in India are listed as passed. Your employer sets its own "
               "date for proofs.",
        small="Information, not advice. A date marked “usual” or “set by your employer” can change: confirm it.",
        sections=[
            ("How it works", ui.steps([
                ("Calendar", "Each action is a row of the site’s " + ui.tool("calendar", "tax calendar")
                 + ", with its own source. Nothing is typed in twice."),
                ("Only yours", "Your regime, income and what is done decide which rows apply. Tax-saving investments "
                               "and proofs matter only in the old regime."),
                ("The working", "This page gives the date and the step. The figures are on the linked calculators, such "
                                "as the " + ui.tool("march-tax-saver", "March tax saver") + " for the room left in each "
                                "deduction."),
                ("Keep it", "Print the list or download the calendar file. Nothing leaves your browser.")])),
            ("Questions", ui.faq([
                ("Why is advance tax on my list when I have a salary?", "Salary TDS usually covers the tax on salary. "
                 "Interest, rent, gains or fees with little TDS can leave tax that is due as advance tax. Tick "
                 "“fully paid” if TDS and what you paid already cover it."),
                ("What if a date has passed?", "It is listed as passed, with the route that is still open, such as "
                 "claiming a deduction in your return or an " + ui.tool("updated-return-calculator", "updated return")
                 + "."),
                ("Does the new regime need any of this?", "Advance tax, gains and return corrections apply in both "
                 "regimes. Tax-saving investments and proofs for 80C and 80D (now sections 123 and 126) only count in "
                 "the old regime."),
            ])),
        ],
        related=["advance-tax-by-15-march", "section-80c"],
        next=[("advance-tax-payment-log", "Log your advance tax payments"),
              ("paid-by-31-march-checker", "Paying near 31 March? See if it counts", "en"),
              ("tds-rest-of-year-calculator", "TDS on your January to March payslips"),
              ("updated-return-calculator", "Updated return: income left out of an earlier year")],
        data=_data(),
        sources=[CAL.FAQ, CAL.ADV, CAL.F124], verified=VERIFIED,
    )
    return [t]
