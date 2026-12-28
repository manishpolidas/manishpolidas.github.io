"""Return filed: verify it by when, and what a late verification does (round 104 H8, English only).
Script: static/t/itr-verify.js, after static/t/eq-common.js (TB.eq dates). Tests: tests/itr_verify.json. CSS prefix: iv-.
Near it: after-filing-second-look (checks a return somebody else filed), late-filing-fee-calculator (the fee and interest).

Read on incometax.gov.in on 28 December 2026:
  A. ITR-V FAQs, "30 Days' Timeline for E-verification of Returns" (TIMELINE), which cites Notification 2/2024 of 31 March 2024, from 1 April 2024:
     Q1 "The time-limit for e-verification or submission of ITR-V shall be 30 days from the date of filing the return of income."
     Q2 in time: "the date of uploading the return of income shall be considered as the date of furnishing the return of income."
     Q3 late: "the date of e-verification/ITR-V submission shall be treated as the date of furnishing the return of income and all consequences of late filing of
        return under the act shall follow"; "where the return of income is not verified after uploading, such return shall be treated as invalid, although a
        condonation request can be submitted for genuine delays." Its example: uploaded 5 July 2025, verified 10 August 2025, counts as 10 August 2025.
     Q4 post to Centralized Processing Centre, Income Tax Department, Bengaluru - 560500, Karnataka. Q5 the day it "is received at CPC" counts.
  B. How to e-Verify FAQs (FAQ): Q2 the routes; Q3, Q9, Q14 late: a condonation request first, "the return will be treated valid only once the condonation request has
     been approved"; Q6 "Notification No. 5/2022 ... w.e.f. 01/08/2022 ... 30 days", "where the return is filed on or before 31.07.2022 the earlier time limit of 120
     days would continue to apply"; Q10 a code (EVC) lasts 72 hours; Q15 before login: PAN, assessment year and acknowledgement number; Q16 DSC only right after filing.
  C. Income-tax Rules, 2026 as first notified, rule 164(12): who may use which route (companies and audit cases cannot post ITR-V).
Not known, said on the page: both portal pages are written for the 1961 Act; no notification for returns of tax year 2026-27 was found. A and B differ on whether a late
verification needs approval: the page gives both. Neither says what happens when the later date falls after the last day for a late return."""

from tools import tax_calendar as TC

SLUG = "itr-e-verification-checker"
VERIFIED = "2026-12-28"

# ---- the time limits, from A Q1 and B Q6. `from` is the first filing date of the 30-day rule.
RULE = dict(days=30, old=120, frm="2022-08-01")
_D = {i["id"]: i["iso"] for i in TC.items()}
DATES = {"2025": {"sal": _D["itr12-ay2627"], "biz": _D["itr34-ay2627"], "aud": _D["itr-audit-ay2627"], "late": _D["belated-ay2627"], "open": "2026-04-01"},
         "2026": {"sal": _D["itr12-ty2627"], "biz": _D["itr34-ty2627"], "aud": _D["itr-audit-ty2627"], "late": _D["belated-ty2627"], "open": "2027-04-01"}}

TIMELINE = ("Income Tax Department: ITR-V questions, 30 days’ timeline for e-verification (Notification 2/2024)",
            "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/itr-v-faqs30-days-timeline-e-verification-returns")
FAQ = ("Income Tax Department: How to e-Verify, questions and answers (routes, late requests, the older 120 days)",
       "https://www.incometax.gov.in/iec/foportal/help/e-filing-e-verify-your-return-faq")
RULES = ("Income-tax Rules, 2026, as first notified on 20 March 2026: rule 164(12), ways to furnish a return",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")
CSS = ".iv-l{margin:6px 0 0;padding-inline-start:20px}.iv-l li{margin:4px 0}"


def tools(ui):
    fs, sel, date, tool = ui.fs, ui.sel, ui.date, ui.tool
    N = RULE["days"]
    form = (
        fs("Your return",
           date("fd", "Date you filed it", "The day you uploaded it. It is on the acknowledgement")
           + sel("st", "Is it verified?", [("no", "No, or I am not sure"), ("yes", "Yes")], pick="no")
           + '<div id="iv-done" hidden>' + date("vd", "Date it was verified", "If you posted the ITR-V, the day it reached the Bengaluru office") + "</div>")
        + ui.opt("See what a late verification changes",
                 sel("yr", "Income of which year?", [("2025", "2025-26"), ("2026", "2026-27"), ("old", "An earlier year")], pick="2025")
                 + sel("typ", "What kind of return?", [
                     ("", "Not sure"), ("sal", "No business income"), ("biz", "Business or profession, no audit"), ("aud", "Business that needs a tax audit"),
                     ("fix", "A revised or updated return")], pick="")))
    return [dict(
        slug=SLUG, group="filing", order=48, who=["salaried", "biz", "senior"],
        name="ITR e-verification: last date checker",
        title="ITR e-verify last date: check yours",
        blurb="Filed your return? See the last day to verify it, the ways to do it, and what happens if you are late.",
        desc="Filed your income tax return? Enter the date to see the last day to e-verify it, the ways to do it, and what happens if you verify late.",
        keywords=["itr e-verify last date", "e verify itr", "itr verification time limit", "itr v 30 days", "itr not verified", "late e verification", "condonation of delay itr",
                  "itr-v post bengaluru", "itr verify nahi kiya", "e verify kab tak"],
        h1="When is the last day to verify my return?",
        lede="Filing is not the end. You must also verify the return, or it does not count. Enter the day you filed. You see the last day, how many days are left, "
             "and what to do if it has passed.",
        form=form, script="t/itr-verify.js", scripts=("t/eq-common.js",), css=CSS, data=dict(RULE, years=DATES), layout="stack",
        example={"fd": "2026-12-20", "st": "no", "yr": "2025", "typ": "sal"},
        empty="Enter the date you filed your return.",
        out_title="Your last day to verify",
        next=[("late-filing-fee-calculator", "Counts as a late return? See the fee and interest"),
              ("efiling-login-recovery", "Can’t log in to the portal? Ways back in", "en"),  # round-113
              ("after-filing-second-look", "Someone filed it for you? Check what was filed", "en"),
              ("refund-estimator", "Waiting for a refund? See where it is"),
              ("refund-not-received", "Refund late? The next step and a note to send", "en"),  # round-110
              ("defective-return-checker", "Got a “defective return” notice?")],
        assume=f"The day you filed is left out and the next {N} days are counted, holidays too. The portal does not say how a day is counted, so do not wait for the last one.",
        small="Information, not advice. Not connected with the Income Tax Department.",
        sections=[
            ("A worked example", "<p>This is the department’s own example. Ravi uploads his return on 5 July 2025. Thirty days later is 4 August 2025.</p>"
             + ui.table(["He verifies on", "His return counts as filed on"], [
                 ["10 July 2025, in time", "<b>5 July 2025</b>, the day he uploaded it"],
                 ["10 August 2025, late", "<b>10 August 2025</b>, the day he verified it"]])
             + "<p>So a return uploaded on time can turn into a late one.</p>"),
            ("Ways to verify", ui.table(["Way", "What you need"], [
                ["Aadhaar OTP", "Your mobile number linked to Aadhaar"],
                ["Bank or demat account code", "An active account, already validated and switched on for codes on the portal"],
                ["Net banking", "A bank that offers it on the portal"],
                ["Bank ATM code", "A bank that offers it. You get the code at the ATM and type it on the portal"],
                ["Digital signature", "Only right after you file, not if you chose to verify later"],
                ["Post the signed ITR-V", "It must <b>reach</b> the office within the time. Not for companies or businesses that need a tax audit"],
            ]) + "<p>A code from your bank, demat account or ATM lasts 72 hours. You can verify without logging in, with your PAN, the assessment year and the acknowledgement number.</p>"
             "<p>The only address for the post is: Centralized Processing Centre, Income Tax Department, Bengaluru - 560500, Karnataka.</p>"),
            ("If the time has passed", ui.steps([
                ("Log in and start the e-verification", "The portal asks why you are late. This is called a condonation request: you ask the department to accept the delay."),
                ("Give a true, short reason", "Illness, no access to your phone, or a posted ITR-V that did not arrive, for example. Keep proof."),
                ("Verify, then check the status", "One portal page says the return is valid only once the request is approved. Another says a late return simply counts from the day you verify. "
                 "Do not treat it as settled until the portal shows it is."),
            ])),
            ("Which years this covers", ui.bullets([
                f"<b>Filed from 1 August 2022:</b> {N} days. The department’s page on it now rests on a notification in force from 1 April 2024.",
                f"<b>Filed on or before 31 July 2022:</b> {RULE['old']} days.",
                "<b>Returns for 2026-27, filed from April 2027:</b> they come under the new Income-tax Act, 2025. The pages we read were written for the old Act. We found no new time limit, "
                f"so this page uses {N} days and says so. Check the portal when you file.",
            ])),
            ("Questions", ui.faq([
                ("How do I know it worked?", "The portal shows a success message with a transaction ID and sends you an email. Keep both."),
                ("Can I file on the last day and verify later?", f"Yes. If you verify within the {N} days, the day you uploaded it is the day that counts."),
                ("I never verified it. Is it filed?", "No. The department treats it as invalid. Verify it now with a condonation request."),
                ("Will I lose the old regime if I am late?", "You can. The choice of the old regime depends on filing on time: see "
                 + ui.brk("file-on-time-to-keep-old-regime", "file on time to keep the old regime") + "."),
                ("Can someone verify it for me?", "An authorised signatory or a representative can, with their own Aadhaar OTP, net banking or bank or demat code. Never share your OTP with a caller: see the "
                 + tool("tax-message-scam-checker", "tax message checker") + "."),
            ])),
        ],
        sources=[TIMELINE, FAQ, RULES], verified=VERIFIED,
    )]
