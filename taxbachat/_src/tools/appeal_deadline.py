"""Appeal deadline and fee calculator: the last date to appeal against an income tax order, the fee, the form, the tax
to pay first, and when rectification is the better route. Script: static/t/appeal-deadline.js. See _src/TOOLS.md.

Read on 2026-12-25:
  - Income-tax Act, 2025 (Gazette of India, 21 August 2025, egazette 265620):
      section 356 (Gazette pages 378 to 379): appeal to the Joint Commissioner (Appeals) against an order of an
        Assessing Officer below the rank of Joint Commissioner; (2) "No appeal shall be filed before the Joint
        Commissioner (Appeals) if an order ... is passed by or with the prior approval of an income-tax authority above
        the rank of Deputy Commissioner."
      section 357 (Gazette pages 379 to 380): orders appealable to the Commissioner (Appeals), among them an intimation
        under section 270(1), an assessment or reassessment, a penalty under Chapter XXI and a rectification under
        section 287 that enhances the assessment or refuses a claim.
      section 358 (Gazette page 380): (1) form "as may be prescribed"; (2) fee "(a) ₹ 250, where the total income of
        the assessee as computed by the Assessing Officer ... is ₹ 100000 or less; (b) ₹ 500, ... more than ₹ 100000
        but not more than ₹ 200000; (c) ₹ 1000, ... more than ₹ 200000; (d) ₹ 250, where the subject matter of an
        appeal is not covered under clauses (a), (b) and (c)"; (3) "The appeal shall be presented within thirty days,––
        (a) from the date of service of the notice of demand where the appeal relates to any assessment or penalty; or
        (b) in any other case, from the date on which intimation of the order sought to be appealed against is served";
        (4) "where an application made under section 440(1) is rejected, the period beginning from the date on which
        the application is made, to the date on which the order rejecting the application is served on the assessee,
        shall be excluded"; (5) late appeal admitted for "sufficient cause"; (6) "No appeal under this Chapter shall be
        admitted unless at the time of filing of the appeal,— (a) where a return has been filed by the assessee, the
        assessee has paid the tax due on the income returned by him; or (b) where no return has been filed by the
        assessee, the assessee has paid an amount equal to the amount of advance tax which was payable by him";
        (7) exemption from (6)(b) on application.
      section 362 (Gazette pages 382 to 383): (1) appeals to the Appellate Tribunal (orders of the Commissioner
        (Appeals) or Joint Commissioner (Appeals), orders after Dispute Resolution Panel directions, and others);
        (3) "Every appeal under sub-section (1) or (2) shall be filed within two months from the end of the month in
        which the order sought to be appealed against is communicated to the assessee"; (5) late appeal for "sufficient
        cause"; (6) fee "(a) ₹ 500, where the total income of the assessee as computed by the Assessing Officer ... is
        ₹ 100000 or less; (b) ₹ 1500, ... more than ₹ 100000 but not more than ₹ 200000; (c) an amount equal to 1% of
        the assessed income, subject to a maximum of ₹ 10000, ... more than ₹ 200000; (d) ₹ 500, where the subject
        matter of an appeal relates to any matter, other than those specified in clauses (a), (b) and (c)";
        (8) "An application for stay of demand shall be accompanied by a fee of ₹ 500."
      section 287 (Gazette pages 322 to 323): rectification of a mistake apparent from the record; (8) "No amendment
        under this section ... shall be made after four years from the end of the financial year in which the order or
        intimation sought to be amended was passed"; (9) order within six months from the end of the month the
        application is received.
      section 440 (Gazette page 456), as substituted in part by the Finance Act, 2026, section 99 (egazette 271439):
        "Waiver of penalty and immunity from prosecution"; (1)(d) "no appeal has been filed against the order of
        assessment or reassessment and levy of penalty"; (2) "within one month from the end of the month in which the
        order referred to in the said sub-section is received"; (3) the waiver is granted "after the expiry of the
        period of filing appeal as specified in section 358(3)(a)". Sub-sections (5) to (8) are unchanged: (5) order
        within three months from the end of the month of receipt; (8) no appeal once the application is accepted.
    Finance Act 2026 does not amend sections 287, 356, 357, 358 or 362 (searched fa26/fact.html).
  - Income-tax Rules, 2026: rule 167 ("An appeal to the Joint Commissioner (Appeals) or the Commissioner (Appeals)
    shall be made in Form No. 99", furnished electronically under digital signature or electronic verification code)
    and rule 193 ("An appeal under section 362(1) or (2) to the Appellate Tribunal shall be made in Form No.115";
    cross-objections in Form No. 116).
Not in the Act text, so hedged on the page: how the thirty days are counted (the day of service is left out here, as
is usual), what happens when the last day is a holiday, and how Form 115 is filed. The 1961 Act numbers (246A, 249,
253, 154, 270AA) are given as the site maps them elsewhere; the 1961 text itself was not re-read.
"""

VERIFIED = "2026-12-25"
SLUG = "appeal-deadline-and-fee-calculator"

ACT = ("Income-tax Act, 2025: sections 356 to 358, appeals to the Commissioner (Appeals), Gazette pages 378 to 380; "
       "section 362, Appellate Tribunal, Gazette pages 382 to 383; section 287, rectification, Gazette pages 322 to 323; "
       "section 440, Gazette page 456", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026, section 99: section 440 substituted in part (waiver of penalty and immunity from prosecution)",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
RULES = ("Income-tax Rules, 2026, rule 167 (Form No. 99) and rule 193 (Form No. 115) (PDF, e-filing portal)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")

# The fee slabs of sections 358(2) and 362(6) (statute, not Budget figures): [income up to, fee], then the fee above.
FEES = {"cit": {"slabs": [[100000, 250], [200000, 500]], "top": 1000, "other": 250},
        "itat": {"slabs": [[100000, 500], [200000, 1500]], "pct": 0.01, "cap": 10000, "other": 500}}

CSS = (".ad-w .seg button{white-space:normal;height:auto;min-height:40px;padding:6px 8px;line-height:1.25}"
       ".ad-ck{margin:6px 0 0;padding-inline-start:22px}.ad-ck li{margin:6px 0}")


def tools(ui):
    fld, fs, seg, sel, date, opt = ui.fld, ui.fs, ui.seg, ui.sel, ui.date, ui.opt
    form = ('<div class="ad-w">'
            + fs("The order",
                 seg("fo", "Where does the appeal go?", [("cit", "Commissioner (Appeals)"), ("itat", "Appellate Tribunal")],
                     small="A first appeal against an Assessing Officer’s order goes to the Commissioner (Appeals) or the "
                           "Joint Commissioner (Appeals). An appeal against their order goes to the Appellate Tribunal.")
                 + sel("ot", "What is the order?", [("asmt", "Assessment or reassessment"), ("pen", "Penalty order"),
                                                    ("intim", "Intimation that changed your return"),
                                                    ("rect", "Rectification order"), ("tds", "TDS or TCS order"),
                                                    ("other", "Other order")],
                       small="Used for an appeal to the Commissioner (Appeals)")
                 + date("sd", "Date you received it",
                        "For an assessment or penalty, the date the notice of demand reached you; for any other order, the date the order reached you")
                 + date("when", "Check as on", "Blank is today"))
            + fs("Fee",
                 fld("ai", "Total income in the order", "As the Assessing Officer worked it out. Leave blank if the appeal is not about total income"))
            + fs("Tax to pay before a first appeal",
                 seg("rf", "Did you file a return for that year?", [("yes", "Yes"), ("no", "No")])
                 + fld("tr", "Tax due on the income in your return", "Tax on the income you returned, before TDS and other payments")
                 + fld("tp", "Tax already paid for that year", "TDS, TCS, advance tax and self-assessment tax"))
            + opt("Waiver application (section 440)",
                  date("wa", "Date you applied for the waiver")
                  + date("wr", "Date the rejection reached you", "Blank if there is no decision yet"),
                  small="Only if you applied to the Assessing Officer for a waiver of penalty")
            + "</div>")
    return [dict(
        slug=SLUG,
        group="filing", order=58, rbar=True, who=["salaried", "biz", "inv", "senior"],
        name="Appeal deadline and fee calculator",
        blurb="The last date to appeal against an income tax order, the fee, the form, and the tax to pay before you file.",
        keywords=["income tax appeal", "appeal to cit appeals", "commissioner appeals", "itat appeal", "appeal fee",
                  "form 99", "form 115", "form 35", "form 36", "section 358", "section 362", "section 249", "section 253",
                  "section 246a", "appeal time limit", "condonation of delay", "jcit appeals", "rectification or appeal"],
        h1="Appeal deadline and fee calculator",
        title="Income tax appeal deadline and fee: Commissioner (Appeals) and Tribunal",
        desc="Last date to appeal against an income tax order, the fee, the form (Form 35 / 99 or Form 36 / 115) and the tax to pay "
             "first, under sections 358 and 362.",
        lede="Got an assessment, penalty or other order you think is wrong? Enter the date it reached you. You see the "
             "last date to appeal, the fee, the form, the tax to pay before a first appeal, and whether rectification "
             "would be simpler.",
        form=form,
        script="t/appeal-deadline.js",
        data={"fees": FEES},
        example={"fo": "cit", "ot": "asmt", "sd": "2026-12-10", "when": "2026-12-25", "ai": "1450000", "rf": "yes",
                 "tr": "120000", "tp": "120000"},
        empty="Enter the date you received the order.",
        out_title="Your appeal",
        next=[("notice-explainer", "Notice explainer"), ("revised-return-checker", "Revised return checker"),
              ("intimation-143-1-checker", "Intimation checker"),
              ("tax-time-limits-checker", "Is the notice in time?")],  # round-64 tax-time-limits-checker
        assume="Counts the thirty days from the day after the order reached you, as is usual, and does not move a last "
               "day that falls on a holiday. A guide to the time limits, not a ruling on your case.",
        css=CSS,
        sections=[
            ("Time limits, fees and forms", ui.table(["", "Commissioner (Appeals)", "Appellate Tribunal"], [
                ["Section", "358 (old 249)", "362 (old 253)"],
                ["Time limit", "30 days from the notice of demand (assessment or penalty) or from the order (anything else), "
                 "section 358(3)", "Two months from the end of the month the order reached you, section 362(3)"],
                ["Fee, total income up to ₹1,00,000", "₹250", "₹500"],
                ["Fee, over ₹1,00,000 up to ₹2,00,000", "₹500", "₹1,500"],
                ["Fee, over ₹2,00,000", "₹1,000", "1% of the assessed income, at most ₹10,000"],
                ["Fee, appeal not about total income", "₹250", "₹500"],
                ["Form", "Form 35 for years up to 2025-26; Form 99 (rule 167) from 2026-27. Online, with a digital signature or EVC", "Form 36 for years up to 2025-26; Form 115 (rule 193) from 2026-27"],
                ["Late appeal", "Admitted only for sufficient cause, section 358(5)", "Admitted only for sufficient cause, section 362(5)"],
            ]) + "<p>Fees are in sections 358(2) and 362(6) of the Income-tax Act, 2025. A stay of demand asked of the "
                 "Tribunal costs ₹500 more (section 362(8)). Cross-objections to the Tribunal, filed when the other side "
                 "appeals, carry no fee (section 362(7)) and use Form 116.</p>"),
            ("Pay the tax on your own return first", "<p>A first appeal is admitted only if, when you file it, you have "
             "paid the tax due on the income in your return (section 358(6)(a)). If you filed no return, you must first "
             "pay an amount equal to the advance tax you owed for that year (section 358(6)(b)); you can ask the "
             "Commissioner (Appeals) to excuse that (section 358(7)). This is the tax on what you yourself declared, not "
             "the extra demand you are appealing against.</p>"),
            ("A waiver application pauses the clock", "<p>Section 440 lets you ask the Assessing Officer to waive a "
             "penalty instead of appealing: you pay the tax and interest in the order, and additional income-tax in "
             "place of the penalty (Finance Act, 2026 changed section 440). The application is due within one month "
             "from the end of the month you received the order. If it is rejected, the days from the application to "
             "the rejection are left out of the thirty days (section 358(4)). If it is accepted, you cannot appeal. "
             "Whether to apply or appeal is a choice to make with a chartered accountant.</p>"),
            ("Rectification or appeal?", ui.bullets([
                "Rectification (section 287, old 154) corrects a mistake apparent from the record: a TDS credit left out, "
                "a sum added wrongly, a deduction in your return that the processing dropped. It is free, and can be "
                "asked for up to four years from the end of the financial year in which the order was passed (section "
                "287(8)). The officer has six months from the end of the month the request reaches them (section 287(9)).",
                "An appeal is for a disagreement: the officer read the facts or the law differently. Asking for "
                "rectification does not stop the appeal clock, as we read the Act: if the mistake is not plainly on the "
                "record, file the appeal in time as well.",
                "See the " + ui.tool("intimation-143-1-checker", "intimation checker") + " for a processing mismatch and the "
                + ui.tool("notice-explainer", "notice explainer") + " for what an order or notice means.",
            ])),
            ("Questions", ui.faq([
                ("How are the thirty days counted?", "The Act says the appeal must be presented within thirty days from "
                 "the date the notice of demand or the order was served. This page leaves out the day it reached you and "
                 "counts the next thirty days, which is the usual way of counting. It does not move a last day that "
                 "falls on a Sunday or holiday: file before it."),
                ("What if I have missed the date?", "You can still file, with a request to admit the delay. The "
                 "Commissioner (Appeals) or the Tribunal admits it only if you show sufficient cause, such as illness or "
                 "an order that never reached you. File as soon as you can and explain each day of delay."),
                ("Which officer hears a first appeal?", "The Joint Commissioner (Appeals) hears some appeals against orders "
                 "of officers below the rank of Joint Commissioner (section 356); the rest go to the Commissioner "
                 "(Appeals) (section 357). Both use the same form, with the same time limit and fee, and the portal sends the "
                 "appeal to the right one."),
                ("Can I go straight to the Tribunal?", "Only for some orders: an assessment made after directions of the "
                 "Dispute Resolution Panel, and certain orders of a Principal Commissioner or Commissioner (section 362(1)). "
                 "Most assessments go to the Commissioner (Appeals) first."),
                ("The old Act called them Form 35 and Form 36. Are these the same?", "They do the same job, but the year decides which you use. For years up to 2025-26 the 1961 Act’s procedure still applies "
                 "(section 536(2)(c)), so use Form 35 and Form 36. From tax year 2026-27 use Form 99 and Form 115. The "
                 "old section numbers in brackets on this page are for reference."),
            ])),
        ],
        sources=[ACT, FA, RULES],
        verified=VERIFIED,
    )]
