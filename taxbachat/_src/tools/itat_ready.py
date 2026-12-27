"""Tribunal appeal readiness (round 81, English only): can this order go to the Appellate Tribunal, by when, at what fee, and is a
cross-objection open after the department appeals? Script: static/t/itat-ready.js. Tests: tests/itat_ready.json. The two-month date and the
fee come from the appeal deadline calculator (appeal-deadline.js), which has no order list, cross-objection date or stay.

Read on 27 December 2026 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - section 362(1) (pages 382 to 383): the orders open to appeal, clauses (a) to (f); 362(2): the department's appeal against an order of the
    Joint Commissioner (Appeals) or Commissioner (Appeals).
  - 362(3) (page 383): "within two months from the end of the month in which the order sought to be appealed against is communicated".
  - 362(4) (page 383): the other party "may, irrespective of that he may not have appealed against such order or any part thereof, within thirty
    days of the receipt of the notice, file a memorandum of cross-objections"; 362(5): both can be admitted late for "sufficient cause".
  - 362(6) to (8) (page 383): fees; "No fee shall be payable for ... a memorandum of cross objections"; stay application ₹ 500.
  - section 363(6) to (8) (page 384): stay up to 180 days if the assessee "deposits not less than 20%" or "furnishes security of equal amount";
    365 days in all; the stay ends if the appeal is not decided in that time.
  - section 536(2)(c) (page 491): appeals for tax years beginning before 1 April 2026 stay with the 1961 Act.
Finance Act, 2026, section 82 changes section 363(10) only (how the Tribunal's order is sent). Section 362 is not amended.
Income-tax Rules, 2026 as first notified: rule 193, Form No. 115 (appeal) and Form No. 116 (cross-objections), signed as in rule 167(3).
Not read, hedged on the page: section 253 of the 1961 Act and Forms 36 and 36A; the Tribunal's own procedure rules (copies, paper books,
e-filing); how the days are counted and holidays."""

from tools.appeal_deadline import FEES

SLUG = "tribunal-appeal-readiness"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025: section 362, appeals to the Tribunal (Gazette pages 382 to 383), section 363, stay of demand (pages 383 to 384), "
       "section 536(2) (page 491)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026 as first notified: rule 193, Forms 115 and 116 (PDF, e-filing portal)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")

# Statute, not Budget figures: the stay fee of section 362(8), and the deposit and day limits of section 363(6) and (7).
STAY = {"fee": 500, "part": 0.2, "days": 180, "max": 365}

CSS = ".it-l{margin:6px 0 0;padding-inline-start:20px}.it-l li{margin:4px 0}"


def tools(ui):
    fs, fld, sel, seg, date, chk = ui.fs, ui.fld, ui.sel, ui.seg, ui.date, ui.chk
    y0 = int(ui.TAX_YEAR[:4])
    form = (fs("Your position",
               seg("side", "Who is appealing?", [("me", "I want to appeal"), ("dep", "The department has appealed")])
               + sel("ty", "Tax year of the case", [("old", "2025-26 or earlier"), ("new", "2026-27 or later")], "Older years stay under the 1961 Act")
               + sel("ot", "The order you got", [
                   ("cita", "First appeal decided: Commissioner or Joint Commissioner (Appeals)"), ("rev", "Revision by a Commissioner that raised my tax"),
                   ("pen", "Penalty by a Commissioner or higher officer"), ("reg", "Registration or approval of a non-profit refused or cancelled"),
                   ("drp", "Assessment after the Dispute Resolution Panel’s directions"), ("gaar", "Assessment approved under the tax avoidance rules"),
                   ("ton", "Shipping company put out of the tonnage tax scheme"), ("ao", "Any other order of an Assessing Officer"), ("ns", "Something else, or not sure")],
                   "If the department has appealed, this is always the first appeal order")
               + date("od", "Date the order reached you")
               + date("xd", "Date you got notice of the department’s appeal", "Only if the department has appealed")
               + date("when", "Check as on", "Blank is today"))
            + fs("Fee and demand",
                 seg("rel", "Is the appeal about your total income?", [("yes", "Yes"), ("no", "No")], "No for most penalty, TDS and registration cases")
                 + fld("inc", "Total income worked out by the Assessing Officer", "From the assessment order, not your return", neg=True)
                 + seg("stay", "Ask the Tribunal to hold the demand?", [("no", "No"), ("yes", "Yes")])
                 + fld("dem", "Demand in dispute", "Tax, interest, fee and penalty. Only if you want it held"))
            + fs("What you have ready", chk("k_ord", "The order, with proof of the date it reached me") + chk("k_first", "The assessment order and my first appeal papers")
                 + chk("k_grd", "My grounds, one for each point") + chk("k_fee", "Fee paid, challan saved") + chk("k_sign", "The right person to sign")))
    return [dict(
        slug=SLUG, group="filing", order=59, who=["salaried", "biz", "inv", "senior"],
        name="Tribunal appeal readiness",
        title="Income tax Tribunal (ITAT) appeal: date, fee",
        blurb="Lost your first tax appeal? See if the order can go to the Tribunal, the last date, the fee and the cross-objection window.",
        keywords=["itat appeal", "appeal to income tax tribunal", "itat appeal time limit", "itat fee", "cross objection itat", "form 115", "form 116", "form 36", "form 36a",
                  "cit appeals order against me", "section 253", "section 362", "stay of demand itat", "department appeal itat"],
        h1="Are you ready to appeal to the Tribunal?",
        desc="Lost your first tax appeal? See if the order can go to the Appellate Tribunal (ITAT), the last date, the fee, cross-objections and what to keep ready.",
        lede="The Appellate Tribunal is the next stop after a first appeal. Enter the order and its date to see if you can go there, by when, and what it "
             "costs. If the department has appealed, see how long you have to object too. Nothing leaves your browser.",
        form=form, script="t/itat-ready.js", scripts=["t/eq-common.js", "t/appeal-deadline.js"], css=CSS, layout="stack", data={"fees": FEES, "stay": STAY},
        example={"side": "me", "ty": "old", "ot": "cita", "od": f"{y0}-12-10", "when": f"{y0}-12-27", "rel": "yes", "inc": "850000", "stay": "yes", "dem": "240000",
                 "k_ord": True, "k_first": True},
        empty="Enter the date the order reached you.",
        out_title="Your Tribunal appeal",
        next=[("appeal-deadline-and-fee-calculator", "First appeal instead? Its date and fee"),
              ("pay-demand-or-stay-planner", "Plan the demand while you appeal", "en"),
              ("wrong-order-remedy-chooser", "Compare rectification, appeal and revision", "en"),
              ("ca-handoff-pack", "Pack your papers for a chartered accountant")],
        assume="Leaves out the day a paper reached you and does not move a last day that falls on a holiday.",
        small="Information, not advice. Not the Income Tax Department or the Tribunal.",
        sections=[
            ("Orders that can go to the Tribunal", ui.table(["Order", "Straight to the Tribunal?"], [
                ["Your first appeal, decided by the Commissioner (Appeals) or Joint Commissioner (Appeals)", "Yes"],
                ["Revision that raises your tax, or a penalty, by a Commissioner or higher officer", "Yes, for the penalties section 362(1) lists"],
                ["Refusal or cancellation of a non-profit’s registration or approval", "Yes"],
                ["Assessment made on the Dispute Resolution Panel’s directions", "Yes"],
                ["Assessment approved under the tax avoidance rules", "Yes"],
                ["Any other assessment, or a penalty by an Assessing Officer", "No. File a first appeal"],
            ]) + "<p>A rectification of one of these orders can also be appealed.</p>"),
            ("The fee", ui.table(["Total income worked out by the officer", "Fee"], [
                ["Up to ₹1,00,000", "₹500"], ["Over ₹1,00,000, up to ₹2,00,000", "₹1,500"], ["Over ₹2,00,000", "1% of that income, at most ₹10,000"],
                ["Appeal not about total income", "₹500"], ["Cross-objections", "No fee"], ["Asking to hold the demand", "₹500 more"]])),
            ("If the department appeals", "<p>You can file cross-objections within thirty days of getting notice of its appeal. This works even if you did not appeal yourself, "
             "or missed your own date. The Tribunal decides them like an appeal. Use them for the points you lost in the first appeal.</p>"),
            ("Holding the demand", "<p>The Tribunal may hold recovery for up to 180 days if you deposit at least 20% of the amount, or give security for as much (section 363(6)). It can extend this, "
             "up to 365 days in all, if the delay is not your fault. After that the hold ends even if the appeal is still open.</p>"),
            ("Cases for 2025-26 and earlier", "<p>Appeals for these years stay under the Income-tax Act, 1961 (section 253, now section 362). As we understand it, that Act has the same two months, "
             "thirty days and fees, on Form 36 and Form 36A. We have not re-read its text, so confirm on the Tribunal’s website before you file.</p>"),
            ("Questions", ui.faq([
                ("I missed the last date. Is it over?", "Not always. The Tribunal can admit a late appeal or cross-objection if you show sufficient cause. File soon and explain the whole delay."),
                ("How many copies do I need?", "The Tribunal’s own rules decide copies, paper books and online filing. We have not checked them, so look at its website or ask your representative."),
                ("Do I need a lawyer or chartered accountant?", "It is wise. The Tribunal is normally the last place where facts are decided."),
                ("Is anything I type saved?", "Your entries stay in this browser, and Start again clears them."),
            ])),
        ],
        sources=[ACT, RULES], verified=VERIFIED,
    )]
