"""Round 64: "Missed or wrong return? Your 2026-27 routes", ready for April 2027. The same idea as
tools/return_routes.py (2025-26), for tax year 2026-27, the first year under the Income-tax Act, 2025: on a date, which
of the original, belated, revised and updated return is open, the late fee (section 428(a)), the fee for a revised
return after nine months (section 428(b), as substituted by the Finance Act, 2026, section 96) and interest on unpaid
tax (section 423). Logic: static/t/ret-routes-2026.js, on the dates of TB.ret.dates (static/t/ret-core.js).

Act text read in the Gazette copy (21 August 2025) and the Finance Act, 2026 (egazette 2026/271439):
  263(1)(c) due dates, Table substituted by Finance Act 2026 section 66(a): 31 July; 31 August for business or
      profession with no audit; 31 October with an audit; 30 November with a section 172 report (not covered here).
  263(4) (Gazette page 292, not amended): a person who has not furnished a return "may furnish the return for any tax
      year at any time within nine months from the end of the relevant tax year, or before the completion of the
      assessment, whichever is earlier".
  263(5) as substituted by Finance Act 2026 section 66(b): "subject to the provisions of section 428(b), furnish a
      revised return at any time within twelve months from the end of the relevant tax year".
  263(6)(a) (page 292): an updated return "at any time within forty-eight months from the end of the financial year
      succeeding the relevant tax year"; 267(5) as substituted by Finance Act 2026 section 68: 25%, 50%, 60%, 70%.
  428 as substituted by Finance Act 2026 section 96: (a) a return not furnished within the due date, ₹1000 if total
      income does not exceed ₹500000, else ₹5000; (b) "furnishes a return of income under section 263(5) beyond nine
      months from the end of relevant tax year": the same amounts.
  423(1) (page 443): interest I = 1% x A x T from the day after the due date to the date of furnishing.
The dates themselves come from the revised-return-checker's and late-filing-fee-calculator's tables (tools/returns.py)
and the fee wording from data/basics.py, so nothing here is a second copy; the build fails if they stop matching."""
import re

from tools import returns as RET

VERIFIED = "2026-12-25"
SLUG = "return-routes-2026-27"

SRC_FA26 = ("Finance Act, 2026 (Gazette of 30 March 2026): section 66 (section 263(1)(c) due dates, 263(5) revised "
            "return within twelve months), section 68 (section 267(5) bands), section 96 (section 428 fees)",
            "https://egazette.gov.in/WriteReadData/2026/271439.pdf")


def tools(ui):
    E, seg, date, tool, steps, bullets, faq = ui.E, ui.seg, ui.date, ui.tool, ui.steps, ui.bullets, ui.faq
    bel, upd = ui.BYSLUG["belated-return-2025-26"], ui.BYSLUG["updated-return"]
    m = re.search(r"with a late fee of (.+?), plus interest", bel["line"])
    assert m, "belated-return-2025-26 no longer states its late fee in the expected words"
    fee = m.group(1)
    fee_b = re.sub(r" \(none if [^)]*\)$", "", fee)
    assert fee_b != fee, "the late fee no longer ends with its 'none if you weren't required to file' note"
    pct = [s for t, s in upd["steps"] if "25%" in s and "70%" in s]
    assert pct, "updated-return no longer lists its extra-tax percentages"
    # The 2026-27 rows of the revised return checker's and the late fee calculator's tables (tools/returns.py).
    pages = {t["slug"]: "".join(h for _, h in t["sections"]) for t in RET.tools(ui)}
    m2 = re.search(r"<td>2026-27</td><td>(\d+ \w+ 2027)</td><td>(\d+ \w+ 2028) \(fee after (\d+ \w+ 2027)\)</td>"
                   r"<td>After \d+ \w+ 2027, to (\d+ \w+ \d{4})", pages["revised-return-checker"])
    assert m2, "revised-return-checker's table no longer gives the 2026-27 windows"
    bel_d, rev_d, nine_d, upd_d = m2.groups()
    m3 = re.search(r"<td>2026-27</td><td>(\d+ \w+ 2027) \((\d+ \w+ 2027) for business without audit; (\d+ \w+ 2027) "
                   r"with audit\)</td>", pages["late-filing-fee-calculator"])
    assert m3, "late-filing-fee-calculator's table no longer gives the 2026-27 due dates"
    due_sal, due_biz, due_aud = m3.groups()
    assert due_sal == ui.DEADLINES["itr"]["long"] and due_biz == ui.DEADLINES["itrbiz"]["long"], \
        "config.DEADLINES and the late fee calculator disagree on the 2026-27 due dates"
    data = {"fee": fee, "feeB": fee_b, "pct": pct[0]}

    # round-94 F16: the year comes first (English on every language version; 2026-27 leaves the result as it was). Only the
    # question that matters is shown: the kind of income if not filed, the mistake if filed (static/t/ret-routes-2026.js).
    years = [("2026-27", "2026-27"), ("2025-26", "2025-26"), ("2024-25", "2024-25"), ("2023-24", "2023-24"), ("2022-23", "2022-23"),
             ("2021-22", "2021-22"), ("2020-21", "2020-21 or earlier")]
    when = lambda cond, inner, off=False: f'<div class="rr-if" data-if="{cond}"{" hidden" if off else ""}>{inner}</div>'
    form = ui.fs("Your 2026-27 return",
                 '<div lang="en-IN">' + ui.sel("yr", "Which year’s return?", years, "AY 2026-27 on a paper means 2025-26", pick="2026-27") + "</div>"
                 + seg("filed", "Filed your 2026-27 return?", [("no", "Not yet"), ("yes", "Yes")])
                 + when("filed=no", seg("kind", "Your income", [("sal", "Salary, pension or other income"),
                                             ("biz", "Business, no audit"), ("aud", "Accounts audited")]))
                 + when("filed=yes", seg("fix", "If filed: need to change something?",
                       [("no", "No"), ("yes", "Correct a mistake or add income")]), off=True)
                 + when("yr=2026-27", ui.opt("Fee and interest",
                          ui.fld("inc", "Total income for 2026-27", "Decides whether a fee is ₹1,000 or ₹5,000",
                                 "9,00,000")
                          + ui.fld("unpaid", "Tax unpaid at the due date", "Your tax less TDS and advance tax",
                                   "40,000"), "Optional"))
                 + ui.opt("Check another date", date("when", "Check another date", "Blank is today; pick a date to plan ahead"), "Optional"))
    cond = f'<a href="{ui.BASE}itr-filing-guide/#after-condonation">filing after condonation</a>'
    page = dict(
        slug=SLUG,
        group="filing", order=53, who=["salaried", "biz", "inv", "senior"],
        name="2026-27 return: your routes and fees",
        desc="Missed or wrong 2026-27 return? See the due date, the belated, revised and updated return windows, and "
             "the late fee and interest on a date.",
        blurb="Missed the due date or found a mistake in your 2026-27 return? The routes open on a date, from April "
              "2027: belated, revised or updated return, the fee and the interest.",
        keywords=["belated return 2026-27", "revised return 2026-27", "updated return", "itr-u", "late fee",
                  "section 428", "section 263", "section 423", "missed itr deadline", "2026-27", "234f", "139(4)",
                  "139(5)"],
        h1="Missed or wrong 2026-27 return? Your routes, fees and interest",
        lede="Say which year, and whether you filed. You get the one way to put it right and its last date. A 2026-27 "
             "return can go in only from April 2027. Fixing an older one? Change the year.",
        form=form,
        script="t/ret-routes-2026.js", scripts=["t/itax-lib.js", "t/ret-core.js"],
        css=".ret-note{font-size:13px;color:var(--muted)}", layout="stack",
        empty="Choose whether you filed your 2026-27 return.",
        example={"kind": "sal", "filed": "no", "fix": "no", "inc": "900000", "unpaid": "40000", "when": "2027-09-15"},
        assume="Tax year 2026-27 (the year from 1 April 2026 to 31 March 2027) only, and the usual cases: not a year "
               "under assessment, search or survey, and no transfer pricing report. Information, not advice.",
        related=["updated-return", "revised-return-2025-26", "belated-return-2025-26"],
        next=[("late-filing-fee-calculator", "Work out the late fee and interest"),
              ("updated-return-calculator", "Work out the tax on an updated return")],
        data=data,
        sections=[
            ("The windows for 2026-27", ui.table(
                ["Route", "For", "Last date", "Cost"],
                [["Original return (section 263(1))", "Filing on time",
                  f"{due_sal}; {due_biz} with business income and no audit; {due_aud} with an audit",
                  "No fee"],
                 ["Belated return (section 263(4))", "A return not filed by its due date", bel_d,
                  f"Late fee of {fee} (section 428(a)), plus 1% a month on unpaid tax (section 423)"],
                 ["Revised return (section 263(5))", "Correcting a return you filed", rev_d,
                  f"No fee up to {nine_d}; after that {fee_b} (section 428(b))"],
                 ["Updated return (section 263(6))", "Adding income or tax", upd_d,
                  "Additional tax of 25% to 70% of the tax and interest (section 267(5))"]])),
            ("What the Act says", bullets([
                f"Belated return, section 263(4): “within nine months from the end of the relevant tax year, or "
                f"before the completion of the assessment, whichever is earlier”. For 2026-27 that is {bel_d}.",
                f"Revised return, section 263(5) as substituted by the Finance Act, 2026: “within twelve months from "
                f"the end of the relevant tax year”, so {rev_d}, and “subject to the provisions of section 428(b)”, "
                f"the fee for a revised return filed “beyond nine months from the end of relevant tax year”, that is "
                f"after {nine_d}.",
                f"Updated return, section 263(6)(a): “within forty-eight months from the end of the financial year "
                f"succeeding the relevant tax year”, so to {upd_d}. {pct[0]}",
                "Interest for a late return, section 423 (old 234A): 1% for each month from the day after the due "
                "date to the day you file, on the tax unpaid at the due date.",
                "These are the dates and amounts as we read the Act. The e-filing portal’s return forms for 2026-27 "
                "were not out on 25 December 2026: check the dates and fees on the portal before you file."])),
            ("How to use it", steps([
                ("Answer three questions", "Your kind of income, whether you filed, and whether the return needs a change."),
                ("Add your income and unpaid tax", "Optional: the income decides the fee, the unpaid tax the interest."),
                ("Pick a date", "Blank uses today’s date in India. Pick a date after 31 March 2027 to see what will "
                 "be open then."),
                ("Follow the link for your route", f"The {tool('late-filing-fee-calculator', 'late filing fee calculator')}, "
                 f"the {tool('revised-return-checker', 'revised return checker')} or the "
                 f"{tool('updated-return-calculator', 'updated return calculator')} goes into the detail.")])),
            ("What this page does not do", bullets([
                "It does not file anything or reach the e-filing portal: it runs in your browser.",
                f"It does not decide whether condonation will be granted; see {cond} in the return filing guide.",
                f"It covers tax year 2026-27 only: for 2025-26, see {tool('return-routes-2025-26', 'your 2025-26 options today')}.",
                "It does not cover a return due on 30 November with a transfer pricing report."])),
            ("Questions", faq([
                ("Why can’t I file a 2026-27 return now?", "The tax year runs to 31 March 2027. A return for it can go "
                 "in only after the year ends, once the portal has the forms."),
                ("Is there a fee for a revised return?", f"Only after {nine_d}, nine months from the end of the tax "
                 f"year: {fee_b} (section 428(b), from the Finance Act, 2026). Up to then a revised return has no fee."),
                ("Do I have to e-verify?", "Yes. A return, revised or not, counts only once it is verified, within 30 days.")])),
        ],
        sources=[SRC_FA26, RET.SRC_ITR1, RET.SRC_RFAQ, RET.SRC_EV, RET.SRC_PORTAL],
        verified=VERIFIED, out_title="Your routes",
    )
    return [page]
