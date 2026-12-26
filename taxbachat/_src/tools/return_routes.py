"""Missed or need to fix your 2025-26 return? One "filing" tool that says which route is open on a given date. The
dates come from config.DEADLINES, the fees and hedges from data/basics.py and the updated-return end from
tools/returns.py, so nothing here is a second copy; the build fails if they stop matching. Logic: static/t/ret-routes.js."""
import re

import config as C
from tools import returns as RET

VERIFIED = RET.VERIFIED


def tools(ui):
    E, seg, date, tool, steps, bullets, faq = ui.E, ui.seg, ui.date, ui.tool, ui.steps, ui.bullets, ui.faq
    D, R = ui.DEADLINES["dec31"], ui.DEADLINES["mar31"]
    bel, rev, upd = ui.BYSLUG["belated-return-2025-26"], ui.BYSLUG["revised-return-2025-26"], ui.BYSLUG["updated-return"]
    assert D["long"] in bel["line"] and R["long"] in rev["line"], "DEADLINES and the 2025-26 return pages disagree"
    m = re.search(r"with a late fee of (.+?), plus interest", bel["line"])
    assert m, "belated-return-2025-26 no longer states its late fee in the expected words"
    fee = m.group(1)
    rev_fee = [w for w in rev["watch"] if "reported" in w]
    assert rev_fee, "revised-return-2025-26 no longer carries its hedged fee note"
    rev_fee = rev_fee[0]
    pct = [s for t, s in upd["steps"] if "25%" in s and "70%" in s]
    assert pct, "updated-return no longer lists its extra-tax percentages"
    # The end of the updated-return window for 2025-26, read from the revised return checker's table.
    chk = next(t for t in RET.tools(ui) if t["slug"] == "revised-return-checker")
    m2 = re.search(r"After " + re.escape(D["long"]) + r", to (\d+ \w+ \d{4})", "".join(h for _, h in chk["sections"]))
    assert m2, "revised-return-checker's table no longer gives the 2025-26 updated-return window"
    upd_end = m2.group(1)
    data = {"belated": D["iso"], "revised": R["iso"], "fee": fee, "revFee": rev_fee, "updEnd": upd_end,
            "pct": pct[0]}

    form = ui.fs("Your 2025-26 return",
                 seg("filed", "Filed your 2025-26 return?", [("no", "Not yet"), ("yes", "Yes")])
                 + seg("fix", "If filed: need to change something?",
                       [("no", "No"), ("yes", "Correct a mistake or add income")])
                 + date("when", "Check another date", "Blank is today; pick a date to test or plan ahead"))
    cond = f'<a href="{ui.BASE}itr-filing-guide/#after-condonation">filing after condonation</a>'
    page = dict(
        slug="return-routes-2025-26",
        group="filing", order=54, who=["salaried", "biz", "inv", "senior"],
        name="2025-26 return: your options today",
        desc=f"{C.fy('2025-26')} return: your options today. Missed the deadline or found a mistake? See the routes still "
             "open: belated, revised or updated return, or condonation.",
        blurb=f"Missed the deadline or found a mistake in your 2025-26 return? See which routes are still open today: "
              f"belated, revised or updated return, or filing after condonation.",
        keywords=["belated return", "revised return", "updated return", "missed itr deadline", "itr after 31 december",
                  "condonation", "2025-26", "late itr", "139(4)", "139(5)", "139(8a)"],
        h1="Missed or need to fix your 2025-26 return? Your options today",
        lede=f"Say whether you filed your 2025-26 return and whether it needs a change. You get the routes still open on "
             f"today’s date, the last day for each, and what each costs. "
             + ui.until(D["iso"], f"The belated return closes on {E(D['long'])}; a revised return on {E(R['long'])}.",
                        ui.until(R["iso"], f"The belated return closed on {E(D['long'])}; a revised return can be filed "
                                 f"until {E(R['long'])}.",
                                 f"The belated return closed on {E(D['long'])} and the revised return on "
                                 f"{E(R['long'])}.")),
        form=form,
        script="t/ret-routes.js", scripts=["t/ret-core.js"],
        css=".ret-note{font-size:13px;color:var(--muted)}", layout="stack",
        empty="Choose whether you filed your 2025-26 return.",
        example={"filed": "no", "fix": "no", "when": "2026-12-18"},
        assume="This covers tax year 2025-26 (assessment year 2026-27) only, and the usual cases: not a year under "
               "assessment, search or survey. Information, not advice.",
        related=["belated-return-2025-26", "revised-return-2025-26"],
        data=data,
        sections=[
            ("The routes and their dates", ui.table(
                ["Route", "For", "Open until"],
                [["Belated return", "A 2025-26 return not filed by its due date", D["long"]],
                 ["Revised return", "Correcting a 2025-26 return you filed", R["long"]],
                 ["Updated return (ITR-U)", "Adding income or tax, once the belated window has closed", upd_end],
                 ["Filing after condonation", "A late return the department lets you file on genuine hardship",
                  "Only once the request is approved"]])
             + f"<p>{E(rev_fee)}</p>"),
            ("How to use it", steps([
                ("Answer two questions", "Whether you filed, and whether the return needs a change."),
                ("Leave the date blank", "It uses today’s date in India. Pick another date to see what will be open then."),
                ("Follow the link for your route", f"The {tool('late-filing-fee-calculator', 'late filing fee calculator')}, "
                 f"the {tool('revised-return-checker', 'revised return checker')} or the "
                 f"{tool('updated-return-calculator', 'updated return calculator')} works out the cost.")])),
            ("What this page does not do", bullets([
                "It does not file anything or reach the e-filing portal: it runs in your browser.",
                f"It does not decide whether condonation will be granted; see {cond} in the return filing guide.",
                "It does not cover other tax years: use the revised return checker for those.",
                f"Not sure which year your income belongs to? {tool('tax-year-converter', 'Which year is it?')} gives the year and the Act."])),
            ("Questions", faq([
                ("Why does the date matter?", f"A belated return is possible until {D['long']}. After that, a "
                 f"return you never filed can only go in as an updated return or after condonation. "
                 + ui.until(R["iso"], f"A filed return can be revised until {R['long']}.",
                            f"A filed return was open to revision until {R['long']}; after that, only an updated "
                            f"return can change it.")),
                ("Do I have to e-verify?", "Yes. A return, revised or not, counts only once it is verified, within 30 days.")])),
        ],
        sources=[RET.SRC_RFAQ, RET.SRC_ITR1, RET.SRC_CAL, RET.SRC_EV, RET.SRC_ACT, RET.SRC_PORTAL],
        verified=VERIFIED, out_title="Your options",
        next=[("return-routes-2026-27", "Your 2026-27 routes and fees"),  # round-64 return-routes-2026-27
              ("after-filing-second-look", "Return filed by an agent? Give it a second look", "en")],  # round-67 after-filing-second-look
    )
    return [page]
