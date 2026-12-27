"""Dispute Resolution Committee checker: does a small dispute over a draft or final order fit section 379, and how does it compare
with a first appeal? English only. Script: static/t/drc-check.js. The last date and fee of the appeal come from the appeal
calculator's own script (appeal-deadline.js), so nothing about appeals is worked out twice.

Read in the Gazette text of the Income-tax Act, 2025 (21 August 2025): section 379 (old 245MA), pages 392 to 393: (4)(i) "the
aggregate sum of variations proposed or made in such order does not exceed ten lakh rupees"; (ii) not based on a search,
requisition, survey "or information received under an agreement referred to in section 159(1) or (2)"; (iii) "where the assessee
has filed a return for the tax year relevant to such order, total income as per such return does not exceed fifty lakh rupees".
Section 275(2), page 312: 30 days to accept a draft or object. Finance Act, 2026, section 83: in 379(2) "waive any penalty
imposable" became "waive any penalty imposed or imposable". Income-tax Rules, 2026 as first notified: rules 196 to 199 (Form No.
119, fee of 1000 rupees, relief conditions, "specified order", "specified conditions").
E-filing portal, Form 34BC FAQ (the old Act's form), read 27 December 2026: one month to apply (question 21), a rejected
application's time left out of the appeal period (27), no return to the Commissioner (Appeals) once accepted (38), six months for
the order (32), no appeal or revision against the order giving effect (37).
Not confirmed, hedged on the page: that the FAQ's points carry over to Form 119; a taxpayer who filed no return (Act and FAQ
differ); an application after one month; an appeal already pending; how a draft order's 30 days fit with an application."""

VERIFIED = "2026-12-27"
SLUG = "dispute-resolution-committee-checker"
CSS = ".tt.dc-t th,.tt.dc-t td{text-align:start;white-space:normal}"
LIMITS = dict(variation=1000000, income=5000000, fee=1000)   # section 379(4)(i) and (iii); rule 197(2)

ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 379, Dispute Resolution Committee (old 245MA, Gazette pages "
       "392 to 393); section 275(2), draft orders (page 312); section 358, first appeals (page 380)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026, section 83: the Committee can also waive a penalty already imposed (Gazette of India, 30 March 2026)",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
RULES = ("Income-tax Rules, 2026, rules 196 to 199 (the Committee, Form No. 119, relief from penalty, and the orders covered), as "
         "first notified on 20 March 2026 (PDF, e-filing portal)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")
FAQ = ("Form 34BC FAQ (e-filing portal), written for the earlier Act’s form: time to apply, withdrawal of an appeal, and what "
       "happens after the Committee decides", "https://www.incometax.gov.in/iec/foportal/newformpage/forms/form34bc-FAQ")


def tools(ui):
    from tools.appeal_deadline import FEES
    fld, seg, sel, date, chk = ui.fld, ui.seg, ui.sel, ui.date, ui.chk
    form = (
        ui.fs("The order",
              sel("ot", "What did you get?", [
                  ("intim", "Intimation that changed my return"), ("asmt", "Assessment or reassessment order"),
                  ("draft", "Draft assessment order"), ("rect", "Rectification order that raised my income or cut a loss"),
                  ("tdsint", "TDS or TCS intimation"), ("tds", "Order for TDS or TCS not deducted or paid"),
                  ("drp", "Order after Dispute Resolution Panel directions"), ("pen", "Penalty order only"),
                  ("other", "Any other order")], pick="intim")
              + fld("var", "Total changes in the order", "Add up every addition and disallowance. For a TDS order: the amount on "
                    "which tax was not deducted", "4,50,000")
              + date("sd", "Date you received it", "Leave blank to test the other conditions only"))
        + ui.fs("Your return for that year",
                seg("filed", "Did you file a return?", [("yes", "Yes"), ("no", "No")])
                + fld("ri", "Total income in your return", "After deductions, as you filed it", "11,00,000", neg=True)
                + seg("paid", "Have you paid the tax due on that return in full?", [("yes", "Yes"), ("no", "No")]))
        + ui.fs("Tick any that apply",
                chk("srch", "The order rests on a search, a survey or information from another country")
                + chk("pros", "The tax department has started a prosecution against me, or I was convicted of an offence",
                      "Under the tax law, the penal code, or the money laundering, corruption, narcotics or benami laws")
                + chk("det", "Another bar may apply to me", "A smuggling-law detention order, a notice under the 1992 securities "
                      "court law, or black money proceedings for that year"))
        + ui.opt("Appeal status and check date",
                 seg("ap", "Appeal to the Commissioner (Appeals)", [("no", "Not filed"), ("pend", "Pending"), ("done", "Decided")])
                 + fld("ai", "Total income in the order", "Used only for the appeal fee")
                 + date("when", "Check as on", "Blank is today"), "Optional")
    )
    t = dict(
        slug=SLUG, group="filing", order=59, who=["salaried", "biz", "inv", "senior"],
        name="Dispute Resolution Committee checker",
        title="Dispute Resolution Committee: can your small tax dispute go there?",
        desc="Small income tax dispute? Check if your draft or final order fits the Dispute Resolution Committee, the fee, the last "
             "date, and how it compares with an appeal.",
        blurb="Small dispute over a tax order? See if it can go to the Dispute Resolution Committee instead of an appeal.",
        keywords=["dispute resolution committee", "drc", "e-drs", "e-dispute resolution scheme", "form 119", "form 34bc", "245ma",
                  "section 379", "small taxpayer dispute", "alternative to appeal", "waive penalty immunity"],
        h1="Dispute Resolution Committee checker",
        lede="Do you disagree with a small change the tax department made, or plans to make? Enter the order and your return. You see "
             "whether the dispute looks fit for the Dispute Resolution Committee, what to do next, and how that route compares "
             "with a first appeal. Nothing leaves your browser.",
        form=form, script="t/drc-check.js", scripts=["t/appeal-deadline.js"], layout="stack", css=CSS,
        data=dict(lim=LIMITS, fees=FEES),
        example={"ot": "asmt", "var": "450000", "sd": "2026-12-10", "filed": "yes", "ri": "1100000", "paid": "yes", "ap": "no",
                 "ai": "1550000", "when": "2026-12-27"},
        empty="Enter the total changes in the order and the income in your return.",
        out_title="Can this go to the Committee?",
        assume="Section 379 and rules 196 to 199 as first notified. The Board can also specify which people and orders are covered, "
               "so the Committee has the last word. Information, not advice.",
        next=[("wrong-order-remedy-chooser", "Compare rectification, appeal and revision"),
              ("appeal-deadline-and-fee-calculator", "Appeal deadline and fee in detail"),
              ("tribunal-appeal-readiness", "Lost the first appeal? Get ready for the Tribunal", "en"),  # round-81 tribunal-appeal-readiness
              ("pay-demand-or-stay-planner", "Is there a demand to pay meanwhile?"),
              ("pay-demand-or-stay-planner", "Is there a demand to pay meanwhile?"),
              ("appeal-grounds-organiser", "Appealing instead? Set out your grounds")],  # round-81
        sections=[
            ("Who can use it", ui.table(["Condition", "Limit", "Where"], [
                ["Changes in the order, added up", "Up to ₹10 lakh", "Section 379(4)(i)"],
                ["Income in your return", "Up to ₹50 lakh", "Section 379(4)(iii)"],
                ["Basis of the order", "Not a search, a survey or information under a tax treaty", "Section 379(4)(ii)"],
                ["Kind of order", "Draft, intimation, assessment, reassessment, some rectifications, TDS and TCS orders", "Rule 199(a)"],
                ["You", "No prosecution, conviction or other listed bar", "Rule 199(b)"],
            ])),
            ("How it goes", ui.steps([
                ("Apply", "File Form 34BC for a year up to 2025-26, or Form 119 from tax year 2026-27, with a fee of ₹1,000 (rule 197). The portal’s FAQ on the earlier form gives one month from the "
                          "day you received the order."),
                ("Wait for admission", "The Committee can accept the application, ask you to fix it, or ask why it should not be "
                                       "rejected. If it is accepted, you withdraw any pending appeal."),
                ("The Committee decides", "Under the earlier form’s FAQ it has six months from the end of the month it admitted the case. "
                                          "It works online, and you can ask for a video hearing."),
                ("The order is changed", "The Assessing Officer passes or changes the order within one month from the end of the month "
                                         "the Committee’s order is received (section 379(3)).")])),
            ("What it can do for you", ui.bullets([
                "<b>Change the additions.</b> It may modify the changes in the order. It may also leave them as they are.",
                "<b>Cut or waive a penalty.</b> Since the Finance Act, 2026, that covers a penalty already imposed as well as one that "
                "could be.",
                "<b>Give immunity from prosecution.</b> Not if the prosecution began before your application (rule 198(2)).",
                "<b>The price of relief.</b> You must have paid the tax on your returned income in full and cooperated (rule 198(1)).",
            ])),
            ("A worked example", "<p>An assessment order received on 10 December 2026 adds ₹4,50,000 to a return showing ₹11,00,000. "
             "There was no search or survey, and no appeal is filed. Both amounts are under the limits, so the dispute looks "
             "eligible. The month to apply ends on 10 January 2027. The 30 days to appeal end a day earlier, on 9 January 2027.</p>"),
            ("Questions", ui.faq([
                ("Can I do both, the Committee and an appeal?", "Not to the end. An accepted application means withdrawing the appeal, "
                 "and the portal says you can’t go back to it. A rejected one leaves the appeal open."),
                ("The order adds up to more than ₹10 lakh. Can I dispute only part?", "No. The limit is on the total of the changes in "
                 "the order, not on the part you dispute."),
                ("I did not file a return that year. Am I out?", "It is not clear. The Act’s income limit applies where a return was "
                 "filed, but the portal’s FAQ lists a filed return as a condition. Ask before you pay the fee."),
                ("Is Form 34BC still used?", "It was the form under the 1961 Act’s section 245MA (now section 379). The Income-tax "
                 "Rules, 2026 name Form 119. For a year up to 2025-26 the old procedure continues (section 536(2)(c)), so use Form 34BC. If the portal shows only Form 119, follow the portal."),
            ])),
        ],
        sources=[ACT, FA, RULES, FAQ], verified=VERIFIED,
    )
    return [t]
