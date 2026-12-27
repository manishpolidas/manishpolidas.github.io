"""A mistake in a filed TDS or TCS statement (round 80, English only): the last date to correct it, the last date for the processing intimation and
the last date for a default order. tds-late-interest-fee-calculator is for late deposits. Script: static/t/tds-correction.js.
Tests: tests/tds_correction.json. CSS: none.

Read on 27 December 2026 in the Income-tax Act, 2025 (egazette 265620):
  - section 397(3)(f), page 422: a correction statement "within two years from the end of the tax year in which such statement is required to be
    delivered under the said clauses or under section 200 of the Income-tax Act, 1961";
  - section 399(1), (2), pages 423 to 424: all statements "including a correction statement" are processed; the intimation is sent within one
    year "from the end of the tax year in which the statement is filed";
  - section 398(5), page 423: no default order for failure to deduct or collect after the later of six years from the end of the tax year in which tax
    was deductible, or two years from the end of the tax year in which the correction statement is delivered; 398(6): section 286(1), (3) apply;
  - section 461(1)(b), page 461: penalty of ₹10,000 to ₹1,00,000 for incorrect information; section 470, page 464: reasonable cause;
  - section 536(2)(c), page 491: the 1961 Act goes on for proceedings of years before 1 April 2026.
The Finance Act, 2026 changes section 399 only in its references to section 427. Statement dates: rule 219(4), (5) of the 2026 Rules.
A correction inside its window never moves the default limit past six years (at most 1 + 2 + 2 = 5 years); the script still takes the later.
Hedged on the page: old TCS statements (the clause names section 200 only); processing and default dates of years before 2026-27 (1961 Act,
no local source: the first is shown as our understanding, the second is not worked out); Form 141 corrections; portal steps; holidays."""
VERIFIED = "2026-12-27"
SLUG = "tds-statement-correction-window"
ACT = ("Income-tax Act, 2025: section 397(3)(f), correction statement (Gazette page 422); section 398(5), default order (page 423); section 399, "
       "processing (pages 423 to 424); section 461, penalty (page 461); section 536(2), earlier years (page 491)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026, as first notified on 20 March 2026: rule 219, statement forms and due dates (Income Tax Department)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")
YEARS = [(str(y), f"{y}-{(y + 1) % 100:02d}") for y in range(2027, 2020, -1)]


def tools(ui):
    form = (
        ui.fs("The statement",
              ui.sel("ty", "Tax year of the deduction", YEARS, "The year the tax was deducted or collected in", pick="2026")
              + ui.sel("sk", "Statement", [("tds", "Quarterly TDS statement"), ("tcs", "Quarterly TCS statement"),
                                           ("f141", "Form 141: rent, property, crypto or a large payment")], pick="tds")
              + ui.sel("qt", "Quarter, or month for Form 141", [
                  ("1", "April to June"), ("2", "July to September"), ("3", "October to December"), ("4", "January to March"),
                  ("5", "Form 141: deducted in April to February"), ("6", "Form 141: deducted in March")], pick="1")
              + ui.date("fd", "Date you filed it", "The first filing, not a correction"))
        + ui.fs("The mistake",
                ui.sel("er", "What is wrong", [("pan", "Wrong or missing PAN"), ("amt", "Wrong amount paid or tax"), ("chn", "Wrong challan details"),
                                               ("sec", "Wrong section or rate"), ("row", "A person left out, or added by mistake")], pick="pan")
                + ui.date("cd", "Date of the correction", "Filed or planned. Blank if you have not decided")))
    return [dict(
        slug=SLUG, group="business", also=["filing"], order=47, who=["biz"],
        name="TDS statement correction dates",
        title="Correct a filed TDS statement: the last date",
        desc=f"Wrong PAN or amount in a filed TDS statement? See the last date to correct it, for FY {ui.TAX_YEAR} and earlier years, and when a "
             "notice can still come.",
        blurb="Wrong PAN or amount in a filed TDS statement? The last date to correct it, and until when the department can act.",
        keywords=["tds return correction", "tds correction statement last date", "wrong pan in tds return", "revise tds return", "tds return correction time limit",
                  "section 397(3)(f)", "section 399", "tds processing intimation", "assessee in default time limit", "form 140 correction", "26q correction"],
        h1="Mistake in a filed TDS statement: the last date to correct it",
        lede="You can correct a TDS or TCS statement for two years after the tax year in which it was due. Enter the quarter and the filing date to see "
             "your last date, and how long the department has to respond.",
        form=form, script="t/tds-correction.js", data=dict(penMin=10000, penMax=100000),
        example={"ty": "2026", "sk": "tds", "qt": "1", "fd": "2026-07-28", "er": "pan", "cd": "2027-01-10"},
        empty="Enter the date you filed the statement.",
        out_title="Your dates",
        assume="Uses the due dates in the 2026 Rules to find the year a statement was due in. Time the law leaves out, such as a court stay, can move "
               "the department’s dates. If a last date falls on a holiday, do not count on extra time.",
        next=[("tds-certificate-issue-planner", "Certificates to give out, and by when", "en"),
              ("tds-late-interest-fee-calculator", "Short or late TDS? Interest and fee"),
              ("tds-default-relief-payee-filed", "Payee already paid the tax? Check the relief", "en"),
              ("wrongly-borne-tds-refund", "Bore the TDS yourself and none was due? Claim it back", "en")],  # round-81 wrongly-borne-tds-refund
        sections=[
            ("The three dates", ui.table(["What", "Last date"], [
                ["You correct the statement", "Two years from the end of the tax year in which it was due"],
                ["The department sends the result of processing", "One year from the end of the tax year in which you filed. A correction starts its own year"],
                ["An officer treats you as in default for tax not deducted", "Six years from the end of the tax year in which it should have been "
                 "deducted, or two years from the end of the tax year of the correction, whichever is later"]])
             + "<p>A correction filed inside its two years does not push the third date past the six years.</p>"),
            ("The January to March quarter gets a year more", "<p>Its statement is due on 31 May, which is in the next tax year. So the two years start "
             "a year later.</p>" + ui.table(["Statement for", "Was due", "Correct it by"], [
                 ["October to December 2026", "31 January 2027", "31 March 2029"], ["January to March 2027", "31 May 2027", "31 March 2030"]])
             + "<p>Form 141 works the same way for a deduction in March, because it is due on 30 April.</p>"),
            ("What a mistake can cost", "<p>An officer may impose a penalty of ₹10,000 to ₹1,00,000 for incorrect information in a statement, but not if you "
             "prove a reasonable cause. For the other person, a wrong PAN or amount can mean the tax credit does not show when they file their "
             "return. Tell them, and correct it early.</p>"),
            ("Questions", ui.faq([
                ("Do statements from before April 2026 get the two years too?", "The 2025 Act names statements due under section 200 of the 1961 Act, "
                 "so this page gives them the same two years. That closed the window on 31 March 2026 for every quarter up to October to December 2023. "
                 "It does not name old TCS statements, so check those on the TDS portal."),
                ("Can I correct the same statement twice?", "The Act sets a last date but no limit on the number of corrections. The portal may have its "
                 "own steps, so check there."),
                ("I missed the last date. What now?", "The Act has no late route for a correction statement. Speak to a chartered accountant about the "
                 "default and about the other person’s credit."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department.",
        sources=[ACT, RULES], verified=VERIFIED,
    )]
