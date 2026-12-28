"""Refund adjusted against an old demand (round 69, English only): the refund was cut, or is about to be, against a
demand from another year. Enter the intimation, the amounts, the demand's year and its status (right, already paid,
in appeal, wrong, not known); see the route (agree or disagree), what is left, the evidence to gather, a reply draft
and the reply period. Script: static/t/refund-setoff.js (TB.calc["refund-adjusted-against-demand"]).
Tests: tests/refund_setoff.json. CSS prefix: rs-.

Read on 2026-12-27 from the Gazette text of the Income-tax Act, 2025 (Gazette of India, 21 August 2025) and the
Finance Act, 2026 (Gazette of India, 30 March 2026), local copies:
  - section 438(1), Gazette page 452 (old 245), "Set off and withholding of refunds in certain cases": "Where a
    refund becomes due or is found to be due to any person under this Act, the Assessing Officer or Commissioner ...
    may in lieu of payment of the refund, set off the amount to be refunded or any part of that amount, against the
    sum, if any, remaining payable under this Act by such person." Section 97 of the Finance Act, 2026 inserted "the
    Income-tax Act, 1961, or" after "remaining payable under", so a demand of a year under the old Act can be set off
    too.
  - section 438(2), page 452: "Any action under sub-section (1) shall be taken after giving an intimation in writing to
    such person of the action proposed to be taken." The Act gives no number of days for a reply; neither do the
    Income-tax Rules, 2026 (no rule found on section 438 in the local copy). The page asks for the days written in the
    intimation and never assumes one.
  - section 287(1) and (3)(b)(i), page 322 (old 154): a mistake apparent from the record in an order or an intimation
    under section 270(1) (old 143(1)) is rectified, on the authority's own motion or when the assessee points it out.
  - section 411(12), page 436 (as read for tools/demand_interest.py): with an appeal presented, the Assessing Officer
    "may, in his discretion" treat the assessee as not in default on the amount in dispute. Whether a set-off waits
    for the appeal is hedged: the page says to ask.
e-filing portal, Respond to outstanding demand FAQ (read 2026-12-27): with no response "the demand will be confirmed
and will be adjusted against your refund (if any)"; "Disagree with demand (Either in Full or Part)" with reasons;
"In case you partially disagree with the demand, you should pay the portion of the demand which is undisputed"."""
import config as C

VERIFIED = "2026-12-27"
SLUG = "refund-adjusted-against-demand"
ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 438(1) and (2), set off of refunds after an "
       "intimation in writing (Gazette page 452); section 287, rectification of mistakes (page 322); section 411(12), "
       "not in default during an appeal (page 436)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026, section 97: section 438(1) amended so a refund can be set off against a sum payable under "
      "the Income-tax Act, 1961 too (Gazette of India, 30 March 2026)",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
FAQ = ("e-Filing portal: Respond to outstanding demand, FAQs (agree, disagree in full or in part, and the refund "
       "adjustment with no response)",
       "https://www.incometax.gov.in/iec/foportal/help/respond-to-outstanding-demand-faq")

CSS = (".rs-l{margin:6px 0 0;padding-inline-start:20px}.rs-l li{margin:.35em 0}"
       ".rs-m{width:100%;min-height:15em;font:inherit;font-size:.92em;padding:8px;box-sizing:border-box}")


def tools(ui):
    fld = ui.fld
    form = (
        ui.fs("The intimation",
              ui.seg("stage", "Where it stands", [("proposed", "Set-off proposed"), ("done", "Refund already cut")],
                     "Proposed: an intimation says the refund will be adjusted. Cut: the refund came in smaller, or "
                     "not at all")
              + fld("refund", "Refund due to you", "The refund for the year you filed, before any set-off", "25,000")
              + fld("demand", "Old demand named", "The outstanding demand the intimation names", "18,000")
              + fld("setoff", "Amount set off, or to be set off", "Optional. Blank takes the smaller of the two", "")
              + fld("demyear", "Tax year of the old demand", "As on the intimation, for example 2021-22 or AY 2022-23",
                    "2021-22", kind="text")
              + fld("drn", "Demand reference number", "Optional; only goes into your reply draft", "", kind="text")
              + ui.date("intim", "Date of the intimation", "Optional")
              + fld("days", "Days to reply, as written in the intimation", "Optional. Read it on the intimation; "
                    "the Act gives no fixed number", "", dec=True))
        + ui.fs("The old demand",
                ui.sel("status", "What you know about it", [
                    ("pick", "Pick one"),
                    ("right", "It is right and still unpaid"),
                    ("paid", "I already paid it"),
                    ("appeal", "It is in appeal"),
                    ("wrong", "It is wrong: TDS, tax paid or a figure missed"),
                    ("unknown", "I don’t know what it is"),
                ], pick="pick")
                + ui.chk("rect", "A rectification request on that year is already filed"))
    )
    t = dict(
        slug=SLUG, group="filing", order=43,
        name="Refund adjusted against an old demand",
        title="Refund adjusted against an old demand: agree or disagree, and your reply",
        blurb="Refund cut for an old demand? See whether to agree or disagree, what is left, the evidence to gather "
              "and a reply draft.",
        keywords=["refund adjusted against demand", "section 245 intimation", "section 438", "refund set off",
                  "outstanding demand", "refund less than expected", "response to outstanding demand",
                  "disagree with demand"],
        h1="Refund adjusted against an old demand",
        lede="The department can set off your refund against a demand still payable for another year, after telling "
             "you in writing. Enter the intimation, the amounts and what you know of the old demand. See whether to "
             "agree or disagree, what you are left with, the evidence to gather and a reply you can adapt.",
        desc=f"FY {C.TAX_YEAR}: refund adjusted against an old demand under section 438 (old 245)? See whether to "
             "agree or disagree, the evidence and a reply draft.",
        form=form, script="t/refund-setoff.js", css=CSS, layout="stack", who=["salaried", "biz", "inv", "senior"],
        example={"stage": "proposed", "refund": "25000", "demand": "18000", "demyear": "2021-22", "status": "paid"},
        empty="Enter the refund and the old demand, then pick what you know about it.",
        out_title="Your set-off and reply",
        assume="Section 438 of the Income-tax Act, 2025 (old 245), as amended by the Finance Act, 2026, and the e-filing "
               "portal’s guidance on responding to an outstanding demand. The reply period is the one on your "
               "intimation; the Act gives no fixed number.",
        small="Information, not advice. For a large or disputed demand, or one in appeal, talk to a chartered "
              "accountant.",
        sections=[
            ("How it works", ui.steps([
                ("The rule", "Section 438(1) of the Income-tax Act, 2025 (old 245) lets the department keep all or part "
                             "of a refund against a sum you still owe. Since the Finance Act, 2026 that includes a "
                             "demand of a year under the old Act."),
                ("The warning", "Section 438(2): it must tell you in writing first. The e-filing portal shows it under "
                                "Pending Actions, Response to Outstanding Demand."),
                ("Your answer", "Agree, or disagree in full or in part with a reason. If you don’t answer, the portal "
                                "says the demand is confirmed and adjusted against your refund."),
                ("If it is wrong", "Disagree with the proof, and fix the old demand itself, usually by a "
                                   "rectification request: section 154 for a year up to 2025-26, section 287 after that.")])),
            ("Questions", ui.faq([
                ("The refund is already cut. Is it too late?", "No. You can still respond to the outstanding demand "
                 "and ask for rectification of the old year; if the demand goes, the amount set off is due back to "
                 "you as a refund. Keep the intimation and your proof."),
                ("Can they set off a demand that is in appeal?", "The Assessing Officer may treat you as not in "
                 "default on the amount in appeal (section 411(12)), but it is a discretion. Say in your reply that "
                 "the appeal is pending, attach its acknowledgement, and ask that the disputed amount not be set off."),
                ("How long do I have to reply?", "The intimation states it. The Act and the Rules give no fixed number "
                 "of days, so read yours and reply before it ends."),
            ])),
        ],
        related=["rectification-request", "claim-a-tds-refund"],
        next=[("tax-demand-interest-calculator", "Interest on the demand left to pay"),
              ("intimation-143-1-checker", "Check the intimation for the year of the refund"),
              ("appeal-deadline-and-fee-calculator", "Appeal deadline and fee"),
              ("wrong-order-remedy-chooser", "Old demand wrong? Rectify, appeal or revise", "en"),  # round-70 wrong-order-remedy-chooser
              ("pay-demand-or-stay-planner", "Can’t pay what is left? Ask for time", "en"),
              ("refund-not-received", "Rest of the refund not come? What to do", "en")],  # round-110
        sources=[ACT, FA, FAQ], verified=VERIFIED,
    )
    return [t]
