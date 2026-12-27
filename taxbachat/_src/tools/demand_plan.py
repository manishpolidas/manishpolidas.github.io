"""Pay a demand or ask for time: a notice of demand has come and an appeal may follow. Shows the last date, what follows if it is
missed, the interest on a plan (instalments, more time, or a stay on the disputed part) and a plain letter in the person's own
name. English only. Script: static/t/demand-plan.js. Every interest figure is the demand interest calculator's own
(demand-interest.js) and the appeal date is appeal-deadline.js's: no rate or day count is kept here.

Read in the Gazette text of the Income-tax Act, 2025 (21 August 2025), pages 435 to 440: section 411(1), (5), (10), (11) and (12)
(old 220): 411(5) "where an application is made by the assessee before the expiry of the due date under sub-section (1), to extend
the time for payment or allow payment by instalments"; 411(12) "Where an assessee has presented an appeal under section 356 or
357, the Assessing Officer may, in his discretion ... treat the assessee as not being in default in respect of the amount in
dispute in the appeal, even though the time for payment has expired"; section 412 (penalty up to the tax in arrears, after a
hearing); 413 (certificate); 415(1) (the Tax Recovery Officer may grant time); 416 (salary, bank and debtors).
Finance Act, 2026: section 91 replaced 411(3) (no interest on a section 439 penalty demand up to the appeal order); section 92
replaced 413(1)(c) and (d) with "appointing a receiver", so arrest and detention are no longer a mode of recovery. Notification
120/2026 (fourth amendment to the Rules) is reported to have omitted the matching sub-rules (75) to (83) and (91) of rule 225; its
text was not read here, so the page rests on the Act. Rule 225(2) and (3): fifteen days after the certificate notice.
Not confirmed, hedged on the page: that interest runs on through an extension or a stay (reading of 411(3) and (5)); the share of a
disputed demand officers ask for (the Act fixes none; departmental instructions not read)."""

VERIFIED = "2026-12-27"
SLUG = "pay-demand-or-stay-planner"

ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): sections 411 to 416, payment, default and recovery (old 220 to 226, "
       "Gazette pages 435 to 440)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026, sections 91 and 92: interest on penalty demands, and arrest and detention removed from the ways to recover "
      "tax (Gazette of India, 30 March 2026)", "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
RULES = ("Income-tax Rules, 2026, rule 225(2) and (3): fifteen days after a recovery certificate notice, as first notified on 20 March "
         "2026 (PDF, e-filing portal)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")

CSS = (".ps-m{width:100%;min-height:24em;font:inherit;font-size:.92em;padding:8px;box-sizing:border-box}"
       ".tt.ps-t th,.tt.ps-t td{text-align:start;white-space:normal}")


def tools(ui):
    from tools.appeal_deadline import FEES
    from tools.demand_interest import RATES
    fld, seg, sel, date = ui.fld, ui.seg, ui.sel, ui.date
    form = (
        ui.fs("The notice of demand",
              fld("amt", "Amount in the notice", "The full sum it asks you to pay", "3,00,000")
              + date("served", "Date the notice was served on you", "The day it reached you, not the date printed on it")
              + seg("kind", "What is it for?", [("tax", "Tax or interest"), ("pen", "Section 439 penalty")])
              + fld("paid", "Already paid", "Only what you paid by the last date. Blank if nothing"))
        + ui.fs("Your appeal",
                seg("ap", "Are you appealing?", [("no", "No"), ("plan", "I plan to"), ("filed", "Filed")])
                + fld("disp", "Amount in dispute", "The part of the unpaid demand your appeal is about. Blank: all of it"))
        + ui.fs("What you want to do",
                sel("ask", "Your plan", [("inst", "Pay by instalments"), ("time", "Pay later, in one go"),
                                         ("stay", "Hold the disputed part until the appeal is decided"), ("pay", "Pay in full")], pick="inst")
                + fld("now", "What you can pay now", "For instalments or more time. Blank if nothing")
                + fld("n", "Number of monthly instalments", "Blank: 6. From 2 to 24", "6")
                + date("first", "First instalment, or the date you can pay", "Blank: we suggest one")
                + sel("why", "Main reason you can’t pay now", [("cash", "Not enough cash at once"), ("drop", "Income has fallen"),
                                                               ("ill", "Medical costs"), ("other", "Another reason")], pick="cash"))
        + ui.opt("Shorter notice, or another check date",
                 fld("days", "Days allowed to pay", "Blank: 30. Enter fewer only if the notice does", "30")
                 + date("when", "Check as on", "Blank is today"), "Optional")
    )
    t = dict(
        slug=SLUG, group="filing", also=["business"], order=43, who=["salaried", "biz", "inv", "senior"],
        name="Pay a tax demand or ask for time",
        title="Tax demand you can’t pay now: instalments, more time or a stay",
        desc="Tax demand but an appeal is planned, or money is short? See the last date, what follows, the interest on your plan, and "
             "a letter to edit.",
        blurb="Can’t pay a tax demand now, or appealing it? Plan instalments or a stay, see the interest, and draft your letter.",
        keywords=["stay of demand", "stay petition", "demand instalments", "pay demand in instalments", "220(6)", "411(12)", "220(3)",
                  "assessee in default", "recovery of tax demand", "bank attachment income tax", "demand while appeal pending",
                  "extension to pay tax demand"],
        h1="Pay a tax demand or ask for time",
        lede="A notice of demand has come, and you may appeal or can’t pay it all at once. Enter the notice and your plan. You see the "
             "dates that matter, the interest your plan costs, and a plain letter in your own words to edit. Nothing leaves "
             "your browser.",
        form=form, script="t/demand-plan.js", scripts=["t/demand-interest.js", "t/appeal-deadline.js"], layout="stack", css=CSS,
        data=dict(r=RATES, fees=FEES),
        example={"amt": "300000", "served": "2026-12-10", "kind": "tax", "ap": "no", "ask": "inst", "now": "60000", "n": "4",
                 "first": "2027-01-31", "why": "cash", "when": "2026-12-27"},
        empty="Enter the amount in the notice and the date it was served.",
        out_title="Your plan for this demand",
        assume="For a notice served from 1 April 2026. Interest is the tax demand interest calculator’s, counted in months from the day "
               "after the last date to pay. The letter is your own draft, not an official form. Information, not advice.",
        next=[("tax-demand-interest-calculator", "Interest with payments already made late"),
              ("wrong-order-remedy-chooser", "Is the demand wrong? Pick the remedy"),
              ("tribunal-appeal-readiness", "Going to the Tribunal? Dates, fee and stay", "en"),  # round-81 tribunal-appeal-readiness
              ("dispute-resolution-committee-checker", "Small dispute? Try the Committee instead of an appeal"),
              ("refund-adjusted-against-demand", "Refund cut for this demand? Your reply"),
              ("appeal-grounds-organiser", "Appealing? Set out your grounds and papers")],  # round-81
        sections=[
            ("Three ways to get time", ui.table(["Way", "When you can ask", "What it covers"], [
                ["Instalments or more time, section 411(5)", "Before the last date to pay is over", "Any demand, on the officer’s conditions"],
                ["Not in default while you appeal, section 411(12)", "Once your first appeal is filed, even after the last date",
                 "Only the amount in dispute in the appeal"],
                ["Time from the Tax Recovery Officer, section 415(1)", "After the case reaches that officer", "Recovery is stayed until the time given"],
            ]) + "<p>Each one is the officer’s decision. A letter alone does not stop the last date.</p>"),
            ("If you do nothing", ui.bullets([
                "<b>You are in default</b> from the day after the last date (section 411(10), old 220(4)), and interest starts.",
                "<b>A penalty may follow.</b> It can’t be more than the tax in arrears, and you must be heard first. None is due if you "
                "show good and sufficient reasons (section 412).",
                "<b>Your employer, bank or customers may be told to pay the department.</b> You get a copy of the notice sent to a bank or "
                "debtor (section 416).",
                "<b>A recovery certificate may be drawn up.</b> It allows attachment and sale of property, or a receiver (section 413). "
                "The rules give fifteen days after its notice, unless the officer thinks you may hide or move property.",
                "<b>Arrest is no longer on the list.</b> The Finance Act, 2026 took arrest and detention out of section 413. Treat a call "
                "that threatens arrest for a tax demand as a likely scam.",
            ])),
            ("A worked example", ui.steps([
                ("The facts", "A demand of ₹3,00,000 is served on 10 December 2026. You can pay ₹60,000 now and the rest in four monthly "
                              "instalments from 31 January 2027."),
                ("Last date", "30 days on: 9 January 2027. The request must go in before that day is over."),
                ("The four payments", "₹60,000 each on 31 January, 28 February, 31 March and 30 April 2027."),
                ("The interest", "1, 2, 3 and 4 months at 1% on ₹60,000: ₹600 + ₹1,200 + ₹1,800 + ₹2,400 = ₹6,000."),
            ])),
            ("Before you send the letter", ui.bullets([
                "<b>Make it true.</b> Every line is yours to change. Take out any reason that does not fit and attach proof of the rest.",
                "<b>Send it where it counts.</b> The demand itself is answered on the e-filing portal. Ask your Assessing Officer’s "
                "office how it takes a request for time, and keep the acknowledgement.",
                "<b>Offer something.</b> The Act lets the officer set conditions but fixes no share to pay. Paying the part you agree "
                "with, on time, is the simplest start.",
            ])),
            ("Questions", ui.faq([
                ("Does filing an appeal stop recovery?", "Not by itself. You must ask, and the Assessing Officer may then treat you as "
                 "not in default on the amount in dispute."),
                ("Does a stay stop the interest?", "As we read the Act, no. If the appeal cuts the demand, the interest falls with it. A "
                 "section 439 penalty demand is different: no interest runs up to the date of the appeal order."),
                ("What if the officer says no?", "You can take the request to a senior officer or the appeal authority. How that works is "
                 "not set out in these sections, so take advice from a chartered accountant."),
                ("What if I miss an instalment?", "The whole amount left is treated as in default from that date (section 411(11))."),
            ])),
        ],
        sources=[ACT, FA, RULES], verified=VERIFIED,
    )
    return [t]
