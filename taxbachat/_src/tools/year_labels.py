"""Which year is it? A date (or a financial year) turned into the financial year, the old assessment-year label and the
Act that applies. Group "filing". Due dates come from config.DEADLINES and the updated-return window from
static/t/ret-core.js (TB.ret.checker), so nothing here is a second copy. Logic: static/t/year-labels.js."""
from tools import returns as RET

VERIFIED = "2026-12-18"
FIRST_FY = 2000  # the earliest financial year the page answers for (2000-01)

SRC_SCOPE = ("Income Tax Department: Objective and scope of the new Act, FAQs (FAQ 8: “the use of term ‘assessment "
             "year’ has been discontinued”; FAQ 21: the 1961 Act’s provisions “will continue to govern all tax years "
             "beginning before 1st April, 2026”)",
             "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/objective-and-scope-new-act-faq")


def tools(ui):
    E, seg, date, fld, tool, steps, bullets, faq = ui.E, ui.seg, ui.date, ui.fld, ui.tool, ui.steps, ui.bullets, ui.faq
    D = ui.DEADLINES
    max_fy = int(ui.TAX_YEAR[:4])
    nxt = f"{max_fy + 1}-{(max_fy + 2) % 100:02d}"
    data = {"maxFy": max_fy, "minFy": FIRST_FY, "belated": D["dec31"]["iso"], "revised": D["mar31"]["iso"],
            "itr": D["itr"]["long"]}

    form = ui.fs("When was the income earned?",
                 seg("by", "Look up by", [("date", "A date"), ("fy", "A financial year")])
                 + date("when", "Date the income was earned", "A salary month, a sale date, the day interest was credited")
                 + fld("fy", "Or a financial year", "Like 2021-22; used when you pick “A financial year”", ph="2021-22",
                       kind="text"))
    act61, act25 = "Income-tax Act, 1961", "Income-tax Act, 2025"
    page = dict(
        slug="tax-year-converter",
        next=[("old-to-new-form-finder", "Old to new form numbers"), ("sections", "Old to new section numbers"),
              ("tax-year-of-this-money", "Due in March, paid in April? Which year it is", "en")],
        group="filing", order=8, who=["salaried", "biz", "inv", "senior"],
        name="Which year is it? Tax year and assessment year",
        blurb="Turn a date into its financial year, the old assessment year and the Act that applies: the 1961 Act up to "
              "2025-26, tax year 2026-27 under the 2025 Act.",
        desc="Which year is it? Tax year and assessment year of a date: financial year, old assessment year and Act "
             "(1961 Act to 2025-26, 2025 Act from tax year 2026-27).",
        keywords=["assessment year", "ay", "fy", "financial year", "previous year", "tax year", "ay vs fy",
                  "which assessment year", "ay 2026-27", "tax year 2026-27", "income-tax act 2025", "year converter"],
        h1="Which year is it? Tax year and assessment year",
        lede="Enter the date you earned some income, or a financial year. You get the year it belongs to, the old "
             "assessment-year label if it has one, and which Act applies. From 1 April 2026 the Income-tax Act, 2025 "
             "speaks only of the tax year: there is no assessment year.",
        form=form,
        script="t/year-labels.js", scripts=["t/ret-core.js"],
        empty="Enter a date or a financial year.",
        example={"by": "date", "when": "2026-03-15"},
        assume=f"A financial year runs from 1 April to 31 March. This page covers {FIRST_FY}-{(FIRST_FY + 1) % 100:02d} "
               f"to {ui.TAX_YEAR}. A business set up during the year has a shorter first tax year; the label is the "
               f"same. Information, not advice.",
        related=["belated-return-2025-26", "updated-return"],
        data=data,
        sections=[
            ("The rule", ui.table(
                ["Income earned", "Year", "Old label", "Law"],
                [["1 April 2025 to 31 March 2026", "Financial year 2025-26 (the “previous year”)",
                  "Assessment year 2026-27", act61],
                 ["1 April 2026 to 31 March 2027", "Tax year 2026-27", "None: no assessment year", act25],
                 [f"From 1 April {max_fy + 1}", f"Tax year {nxt}", "None", "Not added to this site yet"]])
             + f"<p>Under the 1961 Act, income of one financial year (the previous year) was taxed in the next one, the "
               f"assessment year: income of 2025-26 has assessment year 2026-27. The 2025 Act replaces both words with "
               f"the tax year, the financial year you earn the income in. The department’s FAQ on the new Act says "
               f"“the use of term ‘assessment year’ has been discontinued”, and that the 1961 Act’s provisions “will "
               f"continue to govern all tax years beginning before 1st April, 2026”.</p>"),
            ("How to use it", steps([
                ("Pick a date or a year", "A date is easiest: the day a salary, sale or interest was paid to you."),
                ("Read the year and the Act", "Years before 2026-27 keep the old assessment-year label and the 1961 Act, "
                 "including when you file or fix their returns later."),
                ("Follow the link", f"For 2025-26 income, {tool('return-routes-2025-26', 'your 2025-26 options today')}; "
                 f"for 2026-27, the {tool('income-tax-calculator', 'income tax calculator')}.")])),
            ("Questions", faq([
                ("I am filing in 2026 for income of 2025-26. Which Act?", "The 1961 Act. The year is financial year "
                 "2025-26, assessment year 2026-27, even though the return is filed after 1 April 2026."),
                ("Is “tax year 2026-27” the same as “AY 2026-27”?", "No. AY 2026-27 is the old label for income of "
                 "2025-26. Tax year 2026-27 is income earned from 1 April 2026 to 31 March 2027."),
                ("Why does an older year say the window has closed?", "Each year’s returns have time limits: belated "
                 "and revised returns, then the updated return (ITR-U). Once they pass, only a notice or condonation "
                 f"reopens the year. See the {tool('revised-return-checker', 'revised return checker')}.")])),
        ],
        sources=[SRC_SCOPE, RET.SRC_RFAQ, RET.SRC_ACT, RET.SRC_ITR1],
        verified=VERIFIED, out_title="Your year",
    )
    return [page]
