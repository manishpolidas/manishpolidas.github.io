"""First appeal: grounds, facts and papers organiser (round 81, English only). Turns each addition into a numbered ground, with a statement of
facts, an index of papers and an estimate of the tax at stake. Script: static/t/appeal-grounds.js. Tests: tests/appeal_grounds.json.
The appeal date and fee come from appeal-deadline.js and the tax from TB.tax: no rate, fee or day count is kept here.

Read on 27 December 2026:
  - Income-tax Rules, 2026 as first notified on 20 March 2026, rule 167: "(1) An appeal ... shall be made in Form No. 99"; (2) electronically;
    "(4) Any document accompanying Form No. 99 shall be furnished in the manner in which the said Form is furnished."; rule 192, new evidence.
  - Income-tax Act, 2025 (egazette 265620): section 356(1) (page 378), section 358(3) and (6) (page 380): thirty days, tax on the returned
    income paid first; section 359(3)(c) (page 381): "allow the appellant to go into any ground of appeal not specified in the grounds of
    appeal, if he is satisfied that the omission of that ground from the form of appeal was not wilful or unreasonable"; section 360(1)(a)
    (page 381): "confirm, reduce, enhance or annul the assessment"; 360(2) (page 381): no enhancement without a reasonable opportunity;
    section 536(2)(c) (page 491): appeals for tax years beginning before 1 April 2026 follow the repealed Act's procedure.
Not read, hedged on the page: the boxes and length limits of Form 99; the 1961 Act's sections 246A, 249 and 251, rules 45 and 46A and Form
35 (general knowledge; same thirty days and fee slabs assumed)."""

SLUG = "appeal-grounds-organiser"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025: sections 356 to 358, first appeals (Gazette pages 378 to 380); sections 359 and 360, hearing and powers "
       "(Gazette page 381); section 536(2)(c), older years (Gazette page 491)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026 as first notified: rule 167, Form No. 99, and rule 192, additional evidence (PDF, e-filing portal)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")

CSS = (".ap-m{width:100%;min-height:30em;font:inherit;font-size:.92em;padding:8px;box-sizing:border-box}"
       ".tt.ap-t th,.tt.ap-t td{text-align:start;white-space:normal}")


def tools(ui):
    from tools.appeal_deadline import FEES
    from tools.appeal_evidence import private
    fs, fld, seg, sel, date, chk = ui.fs, ui.fld, ui.seg, ui.sel, ui.date, ui.chk
    y0 = int(ui.TAX_YEAR[:4])
    years = [(f"{y}-{str(y + 1)[2:]}", f"{y}-{str(y + 1)[2:]}") for y in range(y0, 2022, -1)]
    row = (sel("hd_{i}", "What was changed", [("sal", "Salary"), ("hp", "House property or rent"), ("biz", "Business or profession"),
                                              ("cg", "Sale of shares, funds or property"), ("int", "Interest, dividends or other income"),
                                              ("ded", "Deduction or exemption refused"), ("cash", "Cash deposit or credit treated as unexplained"),
                                              ("exp", "Expense disallowed"), ("oth", "Something else")])
           + fld("am_{i}", "Amount added to your income", "From the order", "3,00,000")
           + fld("dq_{i}", "Part you dispute", "Blank: all of it. 0 if you accept it", "All")
           + sel("rs_{i}", "Why you disagree", [("fact", "The facts are wrong"), ("pap", "A paper I gave was not considered"),
                                                ("law", "The rule does not apply to my facts"), ("twice", "The same income is counted twice"),
                                                ("calc", "The amount is worked out wrongly"), ("own", "Another reason")])
           + chk("sp_{i}", "Taxed at a special rate", "Capital gains, crypto, winnings or unexplained money")
           + chk("nw_{i}", "I have a paper the officer never saw")
           + private(ui, "wy_{i}", "Your reason in one or two lines", "", "The deposit was sale money from my old car")
           + private(ui, "pp_{i}", "Papers that prove it", "Put ; between papers", "Sale letter; bank statement"))
    form = (fs("The order",
               sel("ty", "Tax year of the order", [("", "Choose the year")] + years + [("before", "2022-23 or earlier")], "Assessment year 2025-26 means 2024-25")
               + sel("ot", "What is the order?", [("asmt", "Assessment"), ("best", "Assessment without your reply (best judgment)"),
                                                  ("re", "Reassessment"), ("intim", "Intimation that changed your return")])
               + date("od", "Date of the order")
               + date("sd", "Date it reached you", "For an assessment, the day the notice of demand reached you")
               + fld("ret", "Income in your return", "Blank if you did not file. Total income after deductions", "12,00,000")
               + fld("ass", "Total income in the order", "As the officer worked it out", "15,00,000"))
            + ui.rep("add", "Each change in the order", row, label="Change", add="Add another change", most=12)
            + fs("For the tax estimate", seg("regime", "Regime used in the order", [("new", "New"), ("old", "Old")])
                 + fld("age", "Your age in that year", "Used in the old regime only", "40"))
            + ui.opt("Other points to raise", chk("g_hear", "I did not get a fair chance to explain") + chk("g_time", "The notice or order looks out of time")
                     + chk("g_tds", "TDS or tax paid was not counted") + chk("g_int", "Interest should fall with the tax")))
    return [dict(
        slug=SLUG, group="filing", order=59, who=["salaried", "biz", "inv", "senior"],
        name="Appeal grounds organiser",
        title="Income tax appeal grounds: organise facts and papers",
        blurb="Preparing a first appeal? Turn each change in the order into a numbered ground, with your facts, papers and the tax at stake.",
        keywords=["grounds of appeal", "statement of facts", "cit appeals grounds", "form 99", "form 35", "first appeal draft",
                  "appeal enclosures", "tax in dispute"],
        h1="Organise your grounds for a first appeal",
        desc="Preparing a first income tax appeal? Turn each change into a numbered ground, with your facts, an index of papers and the tax at stake.",
        lede="Enter the order and each change you disagree with. You get numbered grounds, a statement of facts and an index of papers as "
             "your own notes to edit and download, with the tax at stake. Nothing leaves your browser.",
        form=form, script="t/appeal-grounds.js", scripts=["t/eq-common.js", "t/appeal-deadline.js"], css=CSS, layout="stack",
        data={"fees": FEES},
        example={"ty": "2024-25", "ot": "asmt", "od": "2026-12-05", "sd": "2026-12-10", "ret": "1200000", "ass": "1500000", "regime": "new",
                 "hd_0": "cash", "am_0": "200000", "rs_0": "fact", "sp_0": True, "nw_0": True, "hd_1": "int", "am_1": "100000", "rs_1": "twice", "g_int": True},
        empty="Choose the tax year of the order.",
        out_title="Your appeal notes",
        next=[("appeal-additional-evidence-checker", "Have a paper the officer never saw? Check if it can be taken"),
              ("appeal-deadline-and-fee-calculator", "Appeal date, fee and tax to pay first"),
              ("pay-demand-or-stay-planner", "Hold the disputed demand meanwhile"),
              ("ca-handoff-pack", "Pack your papers for a chartered accountant")],
        assume="The tax at stake is an estimate for an individual resident in India. It leaves out interest, penalty and anything taxed at a special rate.",
        small="Information, not advice. The result is your own notes to edit, not an official form. Not the Income Tax Department.",
        sections=[
            ("What makes a clear ground", ui.bullets([
                "One change, one ground. Give the amount and say what you want done with it.",
                "Say why in a line or two. Keep the story for the statement of facts.",
                "Number your papers, and quote the number beside each point.",
                "Include every point now. A ground you leave out may be allowed later only if leaving it out was not wilful or unreasonable (section 359(3)(c)).",
            ])),
            ("Before you appeal", ui.steps([
                ("Pay the tax on your own return", "A first appeal is admitted only if the tax on the income you returned is paid. This is not the extra demand."),
                ("Know the risk", "The appeal officer can also raise your income, after giving you a chance to object."),
                ("Copy your notes across", "The appeal is made online in Form 99 (rule 167), or the older Form 35 for older years. The form has its own boxes, "
                 "so check their length limits on the portal."),
                ("Get it checked", "Ask a chartered accountant to read the grounds before you submit, above all where the sum is large."),
            ])),
            ("Orders for 2025-26 and earlier", "<p>Appeals for these years follow the 1961 Act’s procedure, under section 536(2)(c) of the 2025 Act. "
             "We take the time limit and fee as the same, but have not re-read the old text. Check the form the portal offers you.</p>"),
            ("Questions", ui.faq([
                ("Can I send this as my appeal?", "No. An appeal is made on the portal in the prescribed form. This gives you the words and papers to prepare it."),
                ("How is the tax at stake worked out?", "It is the tax on the income in the order, less the tax with your disputed amounts taken out. Both use the same tax engine as our other calculators."),
                ("Why are special-rate amounts left out?", "Their tax depends on the kind of income and the date. The result shows how much is left out."),
                ("Is anything I type saved?", "Your choices, dates and amounts stay in this browser, and Start again clears them. Your reasons and paper names are not saved."),
            ])),
        ],
        sources=[ACT, RULES], verified=VERIFIED,
    )]
