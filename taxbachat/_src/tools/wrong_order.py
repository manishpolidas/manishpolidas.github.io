"""Wrong order or intimation: which remedy (round 70, English only). Enter the kind of order, the date it reached you,
what is wrong with it and what you have paid; see each route (rectification, appeal, revision, updated return) as open
or closed, with its last date, a calendar file for each open one and the best one to start with.
Script: static/t/wrong-order.js (TB.calc["wrong-order-remedy-chooser"]). Tests: tests/wrong_order.json. CSS prefix: wo-.
The appeal time limits and fee slabs are the ones of tools/appeal_deadline.py (its FEES are imported, not copied).

Read on 2026-12-27 from the Gazette text of the Income-tax Act, 2025 (Gazette of India, 21 August 2025), local copy:
  - section 287, "Rectification of mistake", Gazette pages 322 to 323 (old 154): (1) an authority "for rectifying any
    mistake apparent from the record, may amend any— (a) order passed by it under the provisions of this Act;
    (b) intimation or deemed intimation under section 270(1)"; (3)(b)(i) shall amend a mistake brought to its notice
    by the assessee; (8) no amendment "after four years from the end of the financial year in which the order or
    intimation sought to be amended was passed" (as read for tools/appeal_deadline.py).
  - sections 357 and 358, Gazette pages 379 to 380 (old 246A and 249): appeal to the Commissioner (Appeals) within
    thirty days of service (358(3)); tax on the returned income paid first (358(6)); fee slabs (358(2)). Section 362,
    pages 382 to 383 (old 253): Appellate Tribunal, "within two months from the end of the month in which the order
    sought to be appealed against is communicated" (362(3)). All as read for tools/appeal_deadline.py.
  - section 378, "Revision of other orders", Gazette pages 391 to 392 (old 264): (1) the Competent Authority may, on
    an application by the assessee, revise an order "passed by an authority subordinate to him" and pass an order "not
    being an order prejudicial to the assessee"; (3) "An application for revision under this section shall be made by
    the assessee, within one year from the date on which the order in question was communicated to him or the date on
    which he otherwise came to know of it, whichever is earlier"; (4) late application for "sufficient cause";
    (5) no revision "(a) where an appeal ... has not been made and the time within which such appeal may be made has
    not expired; (b) where ... the assessee has not waived his right of appeal; or (c) where the order has been made
    the subject of an appeal"; (6) "Every application by an assessee for revision under this section shall be
    accompanied by a fee of ₹ 500."
  - section 263(6), Gazette pages 292 to 293 (old 139(8A)): an updated return "at any time within forty-eight months
    from the end of the financial year succeeding the relevant tax year"; not where (c)(ii) it decreases the tax,
    (c)(iii) it raises or increases a refund, or (c)(v) an assessment, reassessment, recomputation or revision "is
    pending or has been completed for the said tax year".
Finance Act, 2026 (fa26/fact.html, searched): no amendment to sections 263(6), 287, 357, 358, 362 or 378 (section 68
amends section 267(5), the extra tax on an updated return, which this page does not compute).
e-filing portal, Raise Rectification Request FAQs (read 2026-12-27): "A request for rectification can be submitted on
the e-Filing portal if there is any mistake apparent from record, in an Intimation issued u/s 143(1) or in an order u/s
154 passed by the CPC or in an Assessment Order passed by the Assessing Officer."
Not in the Act text, so hedged on the page: whether an intimation under section 270(1) is an "order" a Commissioner
can revise under section 378; that the four years of section 287(8) are counted here from the date the order reached
you (the Act counts from the year it was passed); how days are counted and what happens when a last day is a holiday;
whether an updated return is barred once an intimation has been issued (processing under section 270(1) is not the
assessment of (c)(v) as the page reads it, but this is not settled here)."""
from tools.appeal_deadline import FEES, RULES

VERIFIED = "2026-12-27"
SLUG = "wrong-order-remedy-chooser"
ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 287, rectification (Gazette pages 322 to 323); "
       "sections 357, 358 and 362, appeals (pages 379 to 383); section 378, revision on your application (pages 391 to "
       "392); section 263(6), updated return (pages 292 to 293)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
PORTAL = ("e-Filing portal: Raise Rectification Request FAQs (a mistake apparent from record in an intimation, a "
          "rectification order or an assessment order)",
          "https://www.incometax.gov.in/iec/foportal/help/perform-rectification-faq")

# Section 378(6): the fee for a revision application (statute, not a Budget figure).
DATA = {"fees": FEES, "revFee": 500}

CSS = (".wo-n{margin:6px 0 0;padding-inline-start:20px}.wo-l{margin:6px 0 0;padding-inline-start:0;list-style:none}"
       ".wo-l li{margin:.5em 0;padding:8px 10px;border:1px solid var(--line,#ddd);border-radius:8px}"
       ".wo-l li.wo-x{opacity:.75}.wo-l b{display:block}.wo-w .seg button{white-space:normal;height:auto;"
       "min-height:40px;padding:6px 8px;line-height:1.25}")


def tools(ui):
    fld = ui.fld
    form = ('<div class="wo-w">'
            + ui.fs("The order",
                    ui.sel("ot", "What did you get?", [
                        ("pick", "Pick one"),
                        ("int", "Intimation after processing: section 270(1) (old 143(1))"),
                        ("asmt", "Assessment or reassessment order"),
                        ("pen", "Penalty order"),
                        ("rect", "Rectification order: section 287 (old 154)"),
                        ("cita", "Order of the Commissioner (Appeals)"),
                    ], pick="pick")
                    + ui.date("sd", "Date it reached you", "The date of service: the email or the date you received it")
                    + fld("ty", "Tax year it is about", "Optional; needed for the updated return date, for example "
                          "2024-25", "2024-25", kind="text"))
            + ui.fs("What is wrong",
                    ui.sel("et", "The problem", [
                        ("pick", "Pick one"),
                        ("mistake", "A plain mistake: TDS or tax paid missed, a sum wrong, a figure misread"),
                        ("dispute", "I disagree: an addition or a claim refused that needs arguing"),
                        ("missed", "I left out a deduction or loss in my own return"),
                        ("under", "My own return left out income, so I owe more"),
                    ], pick="pick")
                    + ui.seg("paid", "What have you paid?", [("own", "Tax on my own return"),
                                                             ("all", "The demand too"),
                                                             ("none", "Not even the tax on my return")],
                             "An appeal to the Commissioner (Appeals) needs the tax on your own return paid first")
                    + ui.chk("appealed", "I have already filed an appeal against this order"))
            + "</div>")
    t = dict(
        slug=SLUG, group="filing", order=44,
        name="Wrong order or intimation: which remedy",
        title="Wrong tax order or intimation: rectify, appeal, revise or update",
        blurb="Tax order or intimation wrong? See which routes are still open (rectification, appeal, revision, "
              "updated return) and the last date of each.",
        keywords=["wrong intimation", "wrong assessment order", "rectification or appeal", "section 154 or appeal",
                  "section 264 revision", "section 378 revision", "appeal or rectification which is better",
                  "updated return after intimation", "order wrong what to do"],
        h1="Wrong order or intimation: which remedy?",
        lede="A wrong intimation or order can be fixed in more than one way, and each way has its own last date. Enter "
             "what you got, when it reached you and what is wrong. See which routes are open, which to start with, "
             "the last date for each and a calendar reminder.",
        desc="Tax order or intimation wrong? Compare rectification, appeal, revision and an updated return under the "
             "2025 Act: which are open and the last date of each.",
        form=form, script="t/wrong-order.js", css=CSS, layout="stack", who=["salaried", "biz", "inv", "senior"],
        data=DATA,
        example={"ot": "int", "sd": "2026-12-10", "et": "mistake", "paid": "own", "ty": "2025-26"},
        empty="Enter the date the order reached you, then pick the order and the problem.",
        out_title="Your open routes",
        assume="Sections 287, 357, 358, 362, 378 and 263(6) of the Income-tax Act, 2025, none changed by the Finance Act, "
               "2026. Days are counted from the day after the order reached you. The four years for rectification are "
               "counted from the financial year the order reached you, which can be later than the year it was passed.",
        small="Information, not advice. For an assessment or penalty order, or a large demand, talk to a chartered "
              "accountant before you choose.",
        sections=[
            ("The four routes", ui.steps([
                ("Rectification", "Section 287 (old 154): for a mistake apparent from the record, such as TDS that was "
                                  "not credited. Free, filed online, and open for four years from the end of the "
                                  "financial year of the order. Not for a point that needs arguing."),
                ("Appeal", "Sections 357 and 358 (old 246A and 249): to the Commissioner (Appeals) within thirty days of "
                           "the order reaching you, with a fee and the tax on your own return paid first. Against "
                           "the Commissioner (Appeals), section 362 (old 253): to the Appellate Tribunal within two "
                           "months from the end of the month."),
                ("Revision", "Section 378 (old 264): ask the Commissioner to revise an order of a lower authority, within "
                             "one year. Only if you have not appealed and either the appeal time is over or you give "
                             "up the appeal. The Commissioner cannot make it worse for you. A fee comes with it."),
                ("Updated return", "Section 263(6) (old 139(8A)): only to add income or pay more tax, with extra tax, "
                                   "and not once an assessment for that year is pending or done. It can't cut your "
                                   "tax or raise a refund.")])
             + "<p><b>Which section to quote:</b> for a year up to 2025-26, the old one in brackets. Section 536(2)(c) keeps the 1961 "
               "Act’s procedure for those years, even for an order made now. We understand its time limits and fees to be the same.</p>"),
            ("Questions", ui.faq([
                ("Can I file rectification and appeal together?", "You can ask for rectification and, while it is "
                 "pending, still file the appeal within its thirty days, so the appeal time is not lost. Section 287(2) "
                 "lets the authority rectify only matters not already decided in an appeal or revision."),
                ("I missed a deduction in my return. Will an updated return help?", "No. An updated return can't reduce "
                 "the tax or raise a refund (section 263(6)(c)). Ask for revision under section 378 (old 264), or raise it "
                 "in an appeal."),
                ("Can the Commissioner revise an intimation?", "Section 378 speaks of an order passed by a lower "
                 "authority. Whether an intimation counts is not settled here; if this is your only route, ask a "
                 "chartered accountant."),
                ("The last date has passed.", "An appeal or a revision filed late can still be admitted for sufficient "
                 "cause (sections 358(5) and 378(4)). Rectification has no such extension after its four years."),
            ])),
        ],
        related=["rectification-request", "updated-return"],
        next=[("appeal-deadline-and-fee-calculator", "Appeal deadline and fee in detail"),
              ("tribunal-appeal-readiness", "Lost the first appeal? Get ready for the Tribunal", "en"),  # round-81 tribunal-appeal-readiness
              ("tax-time-limits-checker", "Was the order itself made in time?"),
              ("refund-adjusted-against-demand", "Refund cut against this demand? Your reply", "en"),
              ("dispute-resolution-committee-checker", "Small dispute? See if the Committee can take it", "en")],  # round-80 dispute-resolution-committee-checker
        sources=[ACT, RULES, PORTAL], verified=VERIFIED,
    )
    return [t]
