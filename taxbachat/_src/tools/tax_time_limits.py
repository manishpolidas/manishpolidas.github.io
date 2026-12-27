"""Tax time limits checker: is an intimation, a scrutiny notice, a notice about escaped income or a rectification within
the time the Income-tax Act, 2025 allows? Script: static/t/tax-time-limits.js. See _src/TOOLS.md.

Read on 2026-12-25 in the Gazette text of the Income-tax Act, 2025 (Gazette of India, 21 August 2025, egazette 265620):
  - section 270(4) (Gazette page 305): "No intimation under sub-section (1) shall be sent after the expiry of nine
    months from the end of the financial year in which the return is made."
  - section 270(9) (Gazette page 305): "No notice under sub-section (8) shall be served on the assessee after the expiry
    of three months from the end of the financial year in which the return is furnished."
  - section 282(1) (Gazette pages 316 to 317): "No notice under section 280 shall be issued for the relevant tax year,—
    (a) if four years and three months have elapsed from the end of the relevant tax year, unless the case falls under
    clause (b); (b) if four years and three months, but not more than six years and three months, have elapsed from the
    end of the relevant tax year, unless the Assessing Officer has in his possession books of account or other documents
    or evidence related to any asset or expenditure or transaction or entry which shows that the income chargeable to
    tax, which has escaped assessment, amounts to or is likely to amount to fifty lakh rupees or more."
  - section 282(2) (Gazette page 317): "No notice to show cause under section 281 shall be issued for the relevant tax
    year,— (a) if four years have elapsed from the end of the relevant tax year, unless the case falls under clause (b);
    (b) if four years, but not more than six years, have elapsed ... unless the income chargeable to tax which has
    escaped assessment, as per the information with the Assessing Officer, amounts to or is likely to amount to fifty
    lakh rupees or more."
  - section 282(3) (Gazette page 317): "No notice under section 280 or 281 shall be issued within one year from the end
    of any tax year."
  - section 281(1) (Gazette page 316): before a section 280 notice the officer serves "a notice to show cause as to why
    notice under section 280 should not be issued".
  - section 287(8) (Gazette page 323): "No amendment under this section, except as provided in section 288, shall be made
    after four years from the end of the financial year in which the order or intimation sought to be amended was
    passed."
  - section 536 (Gazette page 491 onward): repeal of the 1961 Act and savings (not worked out here; older years are
    sent to a chartered accountant).
Finance Act, 2026 (egazette 2026/271439; sections 2 to 129 in force from 1 April 2026, section 1(2)(a)):
  - section 69 amends section 270(1)(a)(vi) only; sub-sections (4) and (9) are unchanged.
  - section 72 substitutes section 280(1)(c): "the period specified in the notice referred to in clause (a) shall not be
    less than thirty days from the date of such notice but shall not exceed three months from the end of the month in
    which such notice is issued."
  - section 73 substitutes section 283: a section 280 notice "may be issued at any time" to give effect to a finding or
    direction of an authority, Tribunal or Court, or to Approving Panel directions; (3) "within three months from the
    end of the quarter in which the certified copy of the order ... is received".
  - sections 282 and 287 are not amended (searched fa26/fact.html).
Not in the Act text, so hedged on the page: how "four years from the end of the tax year" is counted to a day (taken here
as ending on 31 March, and four years and three months on 30 June); which date on a notice counts (270(9) says served,
282 says issued); and the old Act's limits for tax years before 2026-27.
"""

VERIFIED = "2026-12-25"
SLUG = "tax-time-limits-checker"

ACT = ("Income-tax Act, 2025: section 270(4) and (9), Gazette page 305; sections 281 and 282, Gazette pages 316 to 317; "
       "section 287(8), Gazette page 323", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026, sections 72 and 73: section 280(1)(c) and section 283 replaced",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")

# Section 282(1)(b) and (2)(b): "fifty lakh rupees or more" (statute, not a Budget figure).
BIG = 5000000

CSS = ".ttl-w select{max-width:100%}"
YEARS = [(str(y), f"{y}-{str(y + 1)[2:]}") for y in range(2026, 2031)]


def tools(ui):
    fld, fs, sel, date, opt = ui.fld, ui.fs, ui.sel, ui.date, ui.opt
    form = ('<div class="ttl-w">'
            + fs("The tax year and your return",
                 sel("ty", "Tax year", YEARS + [("old", "Before 2026-27")], small="The year the income was earned")
                 + date("fd", "Date you filed the return", "Blank if you have not filed"))
            + fs("The notice or order",
                 sel("nt", "What did you get?", [("none", "Nothing yet: show the dates"),
                                                 ("intim", "Intimation after processing (section 270(1))"),
                                                 ("scr", "Scrutiny notice (section 270(8))"),
                                                 ("scn", "Notice to show cause (section 281)"),
                                                 ("reo", "Notice about escaped income (section 280)"),
                                                 ("rect", "Rectification order (section 287)")])
                 + date("nd", "Date on the notice or order", "For a scrutiny notice, the date it was served on you")
                 + fld("ei", "Escaped income named in the notice", "Blank if the notice does not say"))
            + opt("Rectification",
                  date("od", "Date of the order or intimation being corrected"),
                  small="Only for a rectification order")
            + "</div>")
    return [dict(
        slug=SLUG,
        group="filing", order=59, rbar=True, who=["salaried", "biz", "inv", "senior"],
        name="Tax time limits checker",
        blurb="Is the notice in time? The last date for an intimation, a scrutiny notice, a reassessment notice and a rectification.",
        keywords=["time limit for notice", "notice time barred", "reassessment time limit", "section 148 time limit",
                  "section 148a", "section 143(2) time limit", "scrutiny notice last date", "143(1) intimation time limit",
                  "section 282", "section 280", "section 281", "section 270", "section 287", "rectification time limit",
                  "50 lakh reassessment", "escaped income", "limitation"],
        h1="Tax time limits checker",
        title="Is the income tax notice in time? Time limits under the 2025 Act",
        desc="Tax time limits checker: whether an intimation, scrutiny, reassessment notice or rectification came in "
             "time, by sections 270, 282 and 287 of the 2025 Act.",
        lede="Got an intimation, a scrutiny notice, a notice about escaped income or a rectification order? Enter the "
             "tax year, your filing date and the date on the notice. You see the last date the Act allows for each "
             "step, and whether yours came within it.",
        form=form,
        script="t/tax-time-limits.js",
        data={"big": BIG},
        example={"ty": "2026", "fd": "2027-07-31", "nt": "reo", "nd": "2031-08-10", "ei": "6000000"},
        empty="Pick the tax year to see the time limits.",
        out_title="Time limits",
        next=[("notice-explainer", "Notice explainer"),
              ("notice-served-date-and-reply-clock", "When was it served, and when is the reply due?", "en"),  # round-80 notice-served-date-and-reply-clock
              ("scrutiny-notice-first-response", "Scrutiny or inquiry notice? Papers and a draft reply", "en"),  # round-80 scrutiny-notice-first-response
              ("appeal-deadline-and-fee-calculator", "Appeal deadline and fee calculator"),
              ("intimation-143-1-checker", "Intimation checker"),
              ("trust-income-application-calculator", "Trust income: the 85% test and accumulation years", "en")],  # round-65 trust-income-application-calculator
        assume="Works out the Income-tax Act, 2025’s limits for tax year 2026-27 onward. Counts four years from the end of "
               "a year as ending on 31 March, and four years and three months as ending on 30 June. A reading of the Act, "
               "not a ruling on your case.",
        css=CSS,
        sections=[
            ("The time limits", ui.table(["Step", "Last date", "Section"], [
                ["Intimation after processing your return", "Nine months from the end of the financial year in which you "
                 "filed the return", "270(4) (old 143(1))"],
                ["Scrutiny notice", "Three months from the end of the financial year in which you filed the return",
                 "270(9) (old 143(2))"],
                ["Notice to show cause before reopening", "Four years from the end of the tax year; six years where the "
                 "escaped income is ₹50 lakh or more. Not within one year from the end of the tax year", "282(2), 282(3) (old 148A)"],
                ["Notice about escaped income (reopening)", "Four years and three months from the end of the tax year; six "
                 "years and three months where the officer holds evidence of escaped income of ₹50 lakh or more",
                 "282(1) (old 148)"],
                ["Rectification of a mistake", "Four years from the end of the financial year in which the order or "
                 "intimation was passed", "287(8) (old 154)"],
            ]) + "<p>For tax year 2026-27 (1 April 2026 to 31 March 2027), a return filed on 31 July 2027 can be processed "
                 "until 31 December 2028 and picked for scrutiny until 30 June 2028. A notice about escaped income can be "
                 "issued from 1 April 2028 to 30 June 2031, or to 30 June 2033 for ₹50 lakh or more.</p>"),
            ("What each notice is", ui.bullets([
                "An <b>intimation</b> is the result of processing your return: it may change the refund or ask for tax "
                "(section 270(1)). The " + ui.tool("intimation-143-1-checker", "intimation checker") + " compares it with your return.",
                "A <b>scrutiny notice</b> asks you to attend or produce evidence for your return (section 270(8)).",
                "Before reopening a year, the officer must send a <b>notice to show cause</b> with the information held "
                "(section 281), and then pass an order. The <b>notice about escaped income</b> (section 280) asks for a "
                "return for that year. Since the Finance Act, 2026, it must give you at least thirty days, and at most "
                "until three months after the end of its month.",
                "A <b>rectification</b> corrects a mistake apparent from the record (section 287).",
            ])),
            ("Before you rely on it", ui.bullets([
                "This page works for tax year 2026-27 onward. For an earlier year, the Income-tax Act, 1961 and the 2025 "
                "Act’s transition rules (section 536) decide which limits apply: verify them with a chartered accountant.",
                "A notice to give effect to an order in an appeal or of a court, or to directions of the Approving Panel, "
                "can come at any time (section 283, as replaced by the Finance Act, 2026).",
                "How the last day is counted, which date on the notice counts, and whether a late notice is invalid are "
                "points courts decide. If a date is close, or a notice looks late, see a chartered accountant and still "
                "reply in time. See the " + ui.tool("notice-explainer", "notice explainer") + " for what a notice means.",
            ])),
            ("Questions", ui.faq([
                ("Is a notice after the time limit invalid?", "The Act says no such notice shall be sent or issued after the "
                 "limit. Whether a particular notice is late, and what follows, is for the officer, the appeal authority or "
                 "a court to decide. Raise it in your reply, and do not ignore the notice."),
                ("What is the ₹50 lakh rule?", "A year can be reopened after the shorter limit only where the escaped income "
                 "is ₹50 lakh or more: for the notice to show cause, as per the information with the officer (section "
                 "282(2)(b)); for the notice itself, shown by books, documents or evidence the officer holds (section 282(1)(b))."),
                ("Why can no notice come in the first year?", "Section 282(3) bars a notice under section 280 or 281 within "
                 "one year from the end of the tax year. For tax year 2026-27, the earliest is 1 April 2028."),
                ("The old Act called these 143(1), 143(2), 148A and 148. Are they the same?", "They do the same jobs. Under "
                 "the 2025 Act the numbers are 270(1), 270(8), 281 and 280; the old numbers in brackets are for reference."),
            ])),
        ],
        sources=[ACT, FA],
        verified=VERIFIED,
    )]
