"""Income-tax notices: a notice explainer and an intimation (section 143(1)) checker.

The catalogue of notices below is the explainer's `data`: edit it here and the page, the search and the tests follow.
Section numbers: "old" is the 1961 Act, "new" the Income-tax Act, 2025 (checked against a copy of the Department's
concordance). Notices about tax year 2025-26 (assessment year 2026-27) and earlier are still issued under the 1961 Act."""

VERIFIED = "2026-12-09"
PORTAL = "https://www.incometax.gov.in/iec/foportal/"
EPROC = "https://www.incometax.gov.in/iec/foportal/help/respond-to-e-proceedings"
EPROC_FAQ = "https://www.incometax.gov.in/iec/foportal/help/respond-to-e-proceedings-faq"
DEMAND_FAQ = "https://www.incometax.gov.in/iec/foportal/help/respond-to-outstanding-demand-faq"
RECT = "https://www.incometax.gov.in/iec/foportal/help/how-to-perform-rectification"
REASS = "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/reassessment-proceedings"
ACT = "https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf"

SOURCES = [
    ("e-Proceedings FAQs (e-filing portal): notices you can answer, 15 days for a defective return, no edits after you submit", EPROC_FAQ),
    ("e-Proceedings user manual (e-filing portal): View Notice, Seek/View Adjournment, remarks up to 4,000 characters, 5 MB per attachment", EPROC),
    ("Respond to Outstanding Demand FAQs (e-filing portal): disagree in full or part, pay the undisputed part, no response means the demand is confirmed", DEMAND_FAQ),
    ("Reassessment proceedings FAQs for the 2025 Act (e-filing portal): 148 is now 280, old-Act cases continue under the 1961 Act", REASS),
    ("Raise a rectification request (e-filing portal)", RECT),
    ("e-filing portal home page: Authenticate notice/order issued by ITD", PORTAL),
    ("Income-tax Act, 2025 (Income Tax Department, PDF)", ACT),
]

# Each notice: id, name, kw (search words), old / new section, what, serious (1 low, 2 act soon, 3 act now) and why,
# deadline, steps, docs, ca (when to get a CA), ignore (what happens), and optional links to tools and breaks.
NOTICES = [
    dict(id="int-nil", name="Intimation under 143(1): no demand, no refund", old="143(1)", new="270",
         kw="intimation processed return acknowledgement no tax due nil demand nil refund cpc",
         what="The Centralised Processing Centre has processed your return and its figures match yours. Nothing is due either way.",
         level=1, why="Information only.",
         deadline="No reply needed. If something in it is wrong, a rectification request can be made within four years from the end of the financial year in which the order was passed.",
         steps=["Compare its income, deductions, tax and taxes paid with your return.",
                "If they match, save the PDF with your return and acknowledgement.",
                "If a figure differs, use the intimation checker on this site to find why."],
         docs=["Your filed return and acknowledgement", "The intimation (PDF from the portal or your email)"],
         ca="Not needed unless the figures differ and you cannot see why.",
         ignore="Nothing happens. But a wrong figure you leave alone can come back as a demand later.",
         tools=[("intimation-143-1-checker", "Intimation checker")], brk=["rectification-request"]),
    dict(id="int-refund", name="Intimation under 143(1): refund", old="143(1)", new="270",
         kw="intimation refund processed return cpc refund determined interest 244a refund status",
         what="Your return is processed and a refund is due. The refund goes to the bank account you pre-validated in your return.",
         level=1, why="Good news, but check the amount.",
         deadline="No reply needed. The refund usually arrives within a few weeks. If the amount is lower than you expected, ask for rectification within four years.",
         steps=["Check the refund against your return. A lower refund means the department changed something.",
                "Check the bank account shown is pre-validated and the PAN is linked to it.",
                "Track it on the portal under refund status. If the refund is set off against an older demand you will get a separate notice under 245."],
         docs=["Your return", "Form 26AS and AIS", "Bank account details"],
         ca="Only if the refund is much lower than expected and you cannot find why.",
         ignore="You still get the refund, but any wrong reduction stays unless you ask for rectification.",
         tools=[("intimation-143-1-checker", "Intimation checker"), ("refund-estimator", "Refund estimator")], brk=["claim-a-tds-refund", "rectification-request"]),
    dict(id="int-demand", name="Intimation under 143(1): demand to pay", old="143(1), 156", new="270, 289",
         kw="intimation demand tax payable outstanding demand cpc processed more tax pay interest 234b 234c late fee",
         what="Processing found you owe more than you paid, or reduced your refund to a demand. The amount, with interest and fee, is shown on the intimation and as an outstanding demand on the portal.",
         level=2, why="A demand left unpaid earns 1% interest a month and can be set off against future refunds.",
         deadline="Pay within 30 days of the notice date, or respond on the portal under Outstanding Demand. A response is allowed even after the 30 days, but interest runs until it is cleared.",
         steps=["Find the cause: compare the intimation with your return, Form 26AS and AIS (the intimation checker on this site does this).",
                "If the demand is right, pay through e-Pay Tax and mark it paid.",
                "If it is wrong, go to Pending Actions, then Response to Outstanding Demand, and choose Disagree with demand (in full or in part). Pick reasons from the list, or Others and type your own.",
                "If you disagree with only part of it, pay the part you do not dispute.",
                "If you do not respond, the demand is treated as confirmed: it is adjusted against a refund due to you, or shown as payable against your PAN.",
                "If the cause is a processing mistake (missed TDS, an ignored challan), also file a rectification request under Services, then Rectification."],
         docs=["Return, intimation, Form 26AS, AIS", "Challans for tax you paid", "Form 16 / 130 and TDS certificates"],
         ca="If the demand is large, involves a disallowed claim you want to defend, or has been pending for months.",
         ignore="Interest of 1% a month grows, refunds for other years are set off against it, and the department may start recovery.",
         tools=[("intimation-143-1-checker", "Intimation checker"), ("interest-234-calculator", "Interest calculator")], brk=["rectification-request", "reply-to-a-mismatch-notice"]),
    dict(id="adj-143-1-a", name="Proposed adjustment under 143(1)(a)", old="143(1)(a)", new="270",
         kw="proposed adjustment prima facie 143(1)(a) mismatch 26as ais deduction disallowed arithmetical error incorrect claim notice before intimation cpc",
         what="Before processing, the Centralised Processing Centre tells you it plans to change your return: for example a deduction above its limit, income in AIS that you left out, or a mismatch with Form 26AS or Form 16 / 130. It is a warning, not a demand.",
         level=2, why="If you do nothing, the change is made and a demand follows.",
         deadline="30 days from the date the notice was issued. After that the adjustment is made. You cannot edit your response once submitted.",
         steps=["Log in and go to Pending Actions, then e-Proceedings.",
                "Open the notice and read each proposed change.",
                "For each, choose Agree or Disagree. If you disagree, write the reason and attach proof (files up to 5 MB each, up to 50 MB in total).",
                "Submit before the date. You need no e-verification for the response."],
         docs=["Form 26AS, AIS and TIS", "Form 16 / 130, TDS certificates, challans", "Papers behind the claim (rent receipts, premium receipts, donation receipts)"],
         ca="If you disagree on a deduction or a large income item, or the notice is about capital gains.",
         ignore="The adjustment is made without hearing you. The demand with interest follows and you must then rectify or appeal.",
         tools=[("intimation-143-1-checker", "Intimation checker")], brk=["reply-to-a-mismatch-notice", "check-ais-and-form-26as"]),
    dict(id="defective", name="Defective return notice under 139(9)", old="139(9)", new="263",
         kw="defective return 139(9) invalid return notice incomplete mismatch schedule balance sheet name pan",
         what="Your return has missing or inconsistent information, so the department says it is not a valid return yet. Common causes: TDS claimed but the income left out, gross income entered as nil while tax is paid, a name that does not match PAN, or no balance sheet for a business return.",
         level=3, why="Until fixed, the return may be treated as not filed: late fee, interest and loss of carry-forward can follow.",
         deadline="The time given in the notice. The portal\u2019s e-Proceedings FAQ says 15 days from receiving the notice, or the time the notice specifies; the e-Proceedings user guide gives no number. You can ask for an extension.",
         steps=["Log in and go to Pending Actions, then e-Proceedings, and open the 139(9) notice.",
                "Read the defect listed.",
                "On the portal: Pending Actions, then e-Proceedings, then View Notice. Choose Agree and upload the corrected return (JSON), or Disagree and write why the defect is wrong.",
                "Either correct the ITR online and submit, or, if the due date for filing has not passed, file a fresh or revised return.",
                "Keep the Transaction ID shown after you submit.",
                "Keep the acknowledgement of the corrected return and e-verify it."],
         docs=["Your return", "Form 26AS and AIS", "Form 16 / 130 or the books of account for a business return"],
         ca="If it concerns a business return, balance sheet or losses.",
         ignore="The return can be treated as invalid, as if you never filed: penalty, interest, and loss of carry-forward and some exemptions.",
         tools=[("revised-return-checker", "Revised return checker"), ("which-itr-form", "Which ITR form")], brk=["revised-return-2025-26", "belated-return-2025-26"]),
    dict(id="inquiry-142-1", name="Inquiry notice under 142(1)", old="142(1)", new="268(1)",
         kw="inquiry 142(1) questionnaire documents asked file return not filed information before assessment notice call for details",
         what="An officer asks you to file a missing return, or to give accounts and documents. It can come before or alongside a scrutiny, and sometimes asks why a high-value transaction is not in your return.",
         level=2, why="Not answering can lead to an assessment on the officer’s best judgment and a penalty.",
         deadline="The date given in the notice. Ask for more time on the portal if you need it.",
         steps=["Open it under Pending Actions, then e-Proceedings. Read what is asked.",
                "Gather exactly the documents listed. Answer each question; do not volunteer more.",
                "Upload the response and attachments before the date. Use Seek Adjournment if you need more time.",
                "Save the submission receipt."],
         docs=["Bank statements, contracts, invoices, ledgers as asked", "Return and computation", "Proof for each claim"],
         ca="If the questions are about unexplained money, cash deposits, capital gains or business accounts.",
         ignore="A best-judgment assessment under 144 (new section 271), a demand, and penalty for non-compliance.",
         tools=[], brk=["check-ais-and-form-26as"]),
    dict(id="scrutiny-143-2", name="Scrutiny notice under 143(2)", old="143(2)", new="270",
         kw="scrutiny assessment 143(2) selected for scrutiny faceless assessment cass limited scrutiny complete scrutiny notice assessment unit",
         what="Your return is picked for a detailed check, usually on a risk basis. Limited scrutiny covers named issues; complete scrutiny covers the whole return. Assessment is faceless: you deal with an assessment unit online, not an officer in person.",
         level=3, why="It can end in a higher assessed income, a demand and a penalty.",
         deadline="The notice must be issued within three months from the end of the financial year in which you filed the return. Your reply is due by the date in the notice and in each later query.",
         steps=["Open it under Pending Actions, then e-Proceedings. Note whether it is limited or complete scrutiny.",
                "Authorise a chartered accountant as your representative on the portal if you want one.",
                "Answer each query, with documents, by its date; ask for time before it lapses.",
                "Check the draft order, if you get one, and reply within the days given."],
         docs=["Full set of papers behind the return", "Bank statements, Form 16 / 130, TDS certificates", "Proof for the issues named"],
         ca="Yes. Hire a CA for any scrutiny, mainly complete scrutiny or one that involves capital gains, cash or business.",
         ignore="An assessment on the officer’s best judgment under section 144 (new section 271), with a demand and penalty.",
         tools=[], brk=[]),
    dict(id="reassess-148a", name="Show-cause notice under 148A(1) before reopening", old="148A(1)", new="281(1)",
         kw="148a show cause reassessment reopening income escaped assessment information risk management search survey notice before 148",
         what="The officer thinks income has escaped assessment and gives you the information. Before reopening they must hear you.",
         level=3, why="If you do not satisfy the officer, a notice under 148 follows and the case is reopened.",
         deadline="The notice gives the date. The 2025 Act sets no minimum or maximum, so go by the notice.",
         steps=["Open the notice under Pending Actions, then e-Proceedings, and read the information relied on.",
                "Check it against your return, AIS and Form 26AS.",
                "Reply with documents showing the income was reported, was not yours, or is not taxable.",
                "Ask for more time if the data is large."],
         docs=["The return for the year named", "Bank and transaction records", "AIS and Form 26AS for that year"],
         ca="Yes. This decides whether the case is reopened.",
         ignore="The officer decides on the material they have and can issue a 148 notice.",
         tools=[], brk=[]),
    dict(id="reassess-148", name="Reassessment notice under 148", old="148", new="280",
         kw="148 reassessment reopen income escaped assessment notice file return in response old year",
         what="The department has reopened an earlier year. You must file a return for that year in response to the notice. For years up to 2025-26 this is under the 1961 Act, so the notice says 148. For tax year 2026-27 onward it is section 280.",
         level=3, why="It reopens a closed year and can end in higher tax and penalty.",
         deadline="File the return within the time the notice states, which can be at most three months from the end of the month the notice was issued.",
         steps=["Check the notice carefully: year, date, and the officer’s approval and order under 148A(3).",
                "File the return for that year as the notice says, on the e-filing portal, in the form of that year.",
                "Then respond to the later notices about the reasons for reopening.",
                "Keep all papers; reopening can raise any item, not just the one cited."],
         docs=["Records for the year named", "AIS, 26AS, bank statements"],
         ca="Yes. Get a CA before you file.",
         ignore="The department assesses on its best judgment and levies penalty.",
         tools=[], brk=["updated-return"]),
    dict(id="demand-156", name="Notice of demand under 156", old="156", new="289",
         kw="demand 156 notice of demand outstanding tax payable pay recovery assessment order demand",
         what="The formal bill for tax, interest, fee or penalty, issued after an intimation, an assessment or a penalty order. It shows the amount and the reason.",
         level=2, why="Interest of 1% a month runs on the unpaid amount.",
         deadline="Pay within 30 days of the notice, or respond on the portal. Some cases allow a stay while an appeal is pending; ask a CA.",
         steps=["Log in and open the demand under Pending Actions, then Response to Outstanding Demand.",
                "Agree and pay, or choose Disagree with demand (in full or in part) and pick reasons from the list (Others if yours is not there), for example already paid.",
                "If you disagree with only part of it, pay the undisputed part.",
                "If you do not respond, the demand is treated as confirmed and may be adjusted against a refund or shown as payable against your PAN.",
                "To pay, use e-Pay Tax with the challan type the demand needs.",
                "If you think the order itself is wrong, appeal under 246A (new section 357) to the Commissioner (Appeals), usually within 30 days of the order."],
         docs=["The notice and the order behind it", "Challans of payments already made", "Form 26AS"],
         ca="If you want to appeal, ask for a stay, or the demand is big.",
         ignore="Interest grows, refunds are set off against it, and recovery can begin including attachment of bank accounts.",
         tools=[("interest-234-calculator", "Interest calculator")], brk=["rectification-request"]),
    dict(id="setoff-245", name="Refund set off against a demand under 245", old="245", new="438",
         kw="245 set off refund adjusted against demand intimation refund withheld outstanding demand previous year",
         what="The department intends to keep your refund, wholly or partly, against an old demand. You are told before it happens.",
         level=2, why="Your refund is held back and the demand shrinks by that amount.",
         deadline="Reply by the date printed in the intimation. The law gives no fixed number of days. After that the set-off can be made.",
         steps=["Open the intimation under Pending Actions, then e-Proceedings, and check which demand it names.",
                "If the demand is right, agree and the refund will be adjusted.",
                "If it is already paid or wrong, disagree, with challan or order details, and ask for rectification of that demand.",
                "Check the demand under Outstanding Demand; fix it there too."],
         docs=["Proof of past payment", "The old order or intimation behind the demand"],
         ca="If the old demand is disputed or old.",
         ignore="The refund is set off, even against a demand that is wrong, and you are left to claim it back.",
         tools=[], brk=["claim-a-tds-refund", "rectification-request"]),
    dict(id="penalty-270a", name="Penalty notice for under-reporting under 270A", old="270A", new="439",
         kw="penalty 270a under reporting misreporting 50% 200% show cause penalty notice 274 income under reported",
         what="After an assessment the officer says you under-reported income, or misreported it, and starts penalty proceedings.",
         level=3, why="Penalty is 50% of the tax on under-reported income, or 200% for misreporting.",
         deadline="The notice gives a date for your reply. Penalty can be avoided in some cases if you pay the tax and do not appeal (immunity under 270AA, new section 440), with an application within the time allowed.",
         steps=["Read the reason: under-reporting or misreporting.",
                "Reply by the date with grounds and documents.",
                "Ask a CA whether to apply for immunity under 270AA or to appeal the assessment.",
                "Keep proof of every submission."],
         docs=["The assessment order", "Your reply to the earlier proceedings", "Records for the income in question"],
         ca="Yes. Always.",
         ignore="The penalty order is passed on the officer’s view and a penalty demand follows.",
         tools=[], brk=[]),
    dict(id="info-133-6", name="Request for information under 133(6)", old="133(6)", new="252",
         kw="133(6) information request notice banks cash deposits high value transaction survey call for information third party",
         what="The department asks you, a bank or a company for information, often about a high-value transaction or a cash deposit, to cross-check someone else’s return. It is not an assessment.",
         level=2, why="It often leads to an inquiry if your answer is not clear.",
         deadline="The date in the notice.",
         steps=["Open it under Pending Actions, then e-Proceedings, or the email it came in.",
                "Give exactly the information asked with supporting proof.",
                "Check that the transaction is in your return; if not, consider a revised or updated return.",
                "Keep a copy."],
         docs=["Records of the transaction", "Bank statements"],
         ca="If it asks about large cash or property deals.",
         ignore="Penalty for non-compliance and an inquiry under 142(1).",
         tools=[("updated-return-calculator", "Updated return calculator")], brk=["updated-return"]),
    dict(id="ais-campaign", name="AIS mismatch e-campaign or significant transaction message", old="e-campaign", new="e-campaign",
         kw="ais mismatch e-campaign compliance portal significant transaction sft message sms email high value transaction information mismatch ais tis",
         what="A message (SMS or email) says information in your AIS differs from your return, or a large transaction shows in your AIS. You respond on the e-filing portal under Compliance Portal, then e-Campaign. It is not a legal notice.",
         level=1, why="Not a demand, but it is a chance to put things right before any notice.",
         deadline="There is no fixed date on the message. Respond promptly, and before a scrutiny starts.",
         steps=["Log in, open Compliance Portal and then e-Campaign, and view the campaign.",
                "Compare with AIS and your return. Mark the information correct, or give the reason it is wrong.",
                "If income was missed, file a revised return or an updated return, and pay the tax and interest.",
                "Submit a response."],
         docs=["AIS and TIS", "Your return", "Proof for each item"],
         ca="If large capital gains or cash deposits are flagged.",
         ignore="No penalty by itself, but the data can later lead to a notice.",
         tools=[("tds-reconciliation", "TDS reconciliation"), ("updated-return-calculator", "Updated return calculator")], brk=["check-ais-and-form-26as", "updated-return"]),
    dict(id="rect-154", name="Rectification notice under 154 from the department", old="154", new="287",
         kw="154 rectification mistake apparent from record suo moto notice order rectify correct",
         what="The department says it found a mistake in an earlier order and proposes to correct it, or acts on your own rectification request.",
         level=2, why="It can raise or lower your tax.",
         deadline="Reply by the date in the notice.",
         steps=["Open it under Pending Actions, then e-Proceedings.",
                "Check whether the mistake is real.",
                "Agree or disagree, with reasons and proof.",
                "Submit before the date."],
         docs=["The order and your return", "Proof for your view"],
         ca="If the correction raises tax by a large amount.",
         ignore="The correction is made as proposed.",
         tools=[("intimation-143-1-checker", "Intimation checker")], brk=["rectification-request"]),
    dict(id="best-judgment-144", name="Notice before an assessment on best judgment under 144", old="144", new="271",
         kw="144 best judgment ex parte assessment non compliance show cause no return filed no reply",
         what="You did not file, or did not answer a notice, so the officer says they will assess you on what they know.",
         level=3, why="The result is usually higher than your true tax.",
         deadline="The date in the show-cause notice.",
         steps=["File the missing return or answer the earlier notice now, before the date.",
                "Reply to the show-cause notice with your documents.",
                "Pay any tax due.",
                "Get a CA to help."],
         docs=["Return and accounts for the year", "Records the earlier notice asked for"],
         ca="Yes.",
         ignore="An assessment on estimates, with a demand and penalty.",
         tools=[], brk=["belated-return-2025-26"]),
]

FAKE = [
    ("Check the Document Identification Number (DIN)", "Every genuine notice, order or letter from the department carries a DIN. On the e-filing portal home page, open Authenticate notice/order issued by ITD and enter the DIN and the date and PAN as asked. If the portal does not find it, the notice is not genuine."),
    ("Look at the sender", "Genuine emails come from addresses ending in incometax.gov.in or incometaxindia.gov.in. Calls asking for OTPs, or a message asking you to install an app, are not from the department."),
    ("Never pay through a link in a message", "Pay only by logging in to the e-filing portal yourself (type the address, do not tap a link) and using e-Pay Tax. The department never asks for payment to a personal account, wallet or UPI ID."),
    ("Never share an OTP, password or card number", "No notice needs them. Genuine notices also show on the portal under Pending Actions when you log in."),
    ("Be wary of urgency", "Threats of arrest or account freeze within hours are a scam. A real demand gives 30 days or a stated date."),
]


def tools(ui):
    E, fld, seg, sel = ui.E, ui.fld, ui.seg, ui.sel
    A, B = ui.tool, ui.brk

    opts = [("", "Not sure: use the words below")] + [(n["id"], n["name"]) for n in NOTICES]
    form1 = (ui.fs("Which notice?",
                   # round-94 F12: the pick comes first, then the date (English on every language version; blank leaves the
                   # result as it was). The word search and the Act switch are folded; a link that uses them opens the fold.
                   # On the English page notice-explain.js puts the choices in plain words; the values stay the same.
                   sel("n", "Pick the notice", opts, pick="")
                   + '<div lang="en-IN">' + ui.date("nd", "Date on the message", "Gives your last date to reply") + "</div>"
                   + ui.opt('<span lang="en-IN">Search by words or section number</span>',
                            fld("q", "What does it say?", "Words or a section number from the notice, such as 143(2), demand, scrutiny, AIS",
                                "e.g. 139(9), demand, scrutiny", kind="text")
                            + seg("act", "Section numbers", [("both", "Both Acts"), ("old", "1961 Act only")], pick=0))))

    fake_html = ui.steps(FAKE)
    num_table = ui.table(["Notice", "1961 Act", "2025 Act"],
                         [[n["name"], n["old"], n["new"]] for n in NOTICES if n["old"] != "e-campaign"])

    explainer = dict(
        slug="notice-explainer", group="filing", order=40,
        name="Income tax notice explainer",
        blurb="Got a notice from the Income Tax Department? Find it by what it says or its section and see what it means, the deadline and what to do.",
        keywords=["notice", "143(1)", "143(2)", "139(9)", "142(1)", "148", "148a", "156", "245", "270a", "133(6)", "scrutiny",
                  "demand", "defective return", "reassessment", "fake notice", "ais mismatch", "e-campaign", "intimation"],
        h1="Income tax notice explainer",
        lede="Got a tax message? Pick what it says and add its date. You get the last date to reply and one next step. "
             "Most notices can be handled calmly.",
        form=form1,
        script="t/notice-explain.js",
        example={"n": "adj-143-1-a"},
        layout="stack",
        empty="Pick a notice or type a few words.",
        out_title="What this notice means",
        next=[("tax-demand-interest-calculator", "Work out interest on a demand"),
              ("unexplained-cash-tax-calculator", "Asked to explain money you have?", "en"),
              ("penalty-and-waiver-calculator", "Penalty order? See the waiver route"),
              ("appeal-deadline-and-fee-calculator", "Last date and fee to appeal"),  # round-64 tax-demand-interest-calculator
              ("tax-time-limits-checker", "Is the notice in time?"),  # round-64 tax-time-limits-checker
              ("defective-return-checker", "Defective return notice? Check the cause"),  # round-64 defective-return-checker
              ("tax-message-scam-checker", "A message that looks like a notice? Check it for scam signs", "en"),  # round-66 tax-message-scam-checker
              ("wrong-order-remedy-chooser", "Order or intimation wrong? Rectify, appeal or revise", "en")],  # round-70 wrong-order-remedy-chooser
        data={"notices": NOTICES},
        assume="Dates and rules are those under the 1961 Act for tax year 2025-26 and earlier, and the 2025 Act for later years. The notice itself decides your date.",
        css=".notice-card h3{margin:1rem 0 .3rem;font-size:1rem}.notice-card p,.notice-card li{line-height:1.5}"
            ".notice-lvl{display:inline-block;padding:.1rem .6rem;border-radius:1rem;border:1px solid var(--rule);font-size:.85rem}"
            ".notice-l3{color:var(--red)}.notice-l2{color:var(--accText)}.notice-l1{color:var(--green)}"
            ".notice-card ol,.notice-card ul{padding-left:1.2rem}"
            ".fld:has(>#n){grid-template-columns:1fr;gap:6px}.fld>#n{text-align:left}",
        sections=[
            ("Which Act’s numbers will you see?", "<p>The Income-tax Act, 2025 started on 1 April 2026 and renumbered the sections. But notices about tax year 2025-26 (assessment year 2026-27) and earlier are still issued under the 1961 Act, so those carry the old numbers such as 143(1) or 148. The new numbers appear for tax year 2026-27 onwards, for example 280 in place of 148.</p>" + num_table
             + "<p>The 2025 Act numbers here come from the Department’s old-to-new table; where a sub-section is not shown, only the main section is given.</p>"),
            ("How notices reach you", ui.bullets([
                "Notices appear on the e-filing portal under <b>Pending Actions, then e-Proceedings</b>, and are emailed and texted to your registered contacts. Check there first.",
                "You can answer online. You need not visit an office. You can also add a chartered accountant as your representative on the portal.",
                "To reply: Pending Actions, then e-Proceedings, then View Notice. For a notice from an Assessing Officer you can also choose Seek/View Adjournment.",
                "For a defective return notice under 139(9): Agree and upload the corrected return, or Disagree and give the reason.",
                "For other notices you can send a partial response (in more than one go) or a full response, with written remarks up to 4,000 characters and attachments of up to 5 MB each.",
                "Note the Transaction ID shown after you submit.",
                "You cannot edit a response after submitting it, so keep your documents ready before you start.",
                "Ask for more time under Seek Adjournment before the date, not after."])),
            ("Spotting a fake notice", fake_html + f'<p>Authenticate a notice on the <a href="{PORTAL}" rel="noopener">e-filing portal</a>, under Authenticate notice/order issued by ITD. Never pay through a link in a message.</p>'),
            ("Example", "<p>You receive an email saying a deduction of ₹1,80,000 under 80C (now section 123) will be restricted to the ₹1,50,000 limit, with 30 days to respond. This is a proposed adjustment under 143(1)(a), now section 270(1)(a). You check your receipts: you really paid ₹1,80,000, but the limit is ₹1.5 lakh, so you agree. The response takes five minutes, and the extra tax is the ₹30,000 at your slab rate plus cess.</p>"),
            ("Common mistakes", ui.bullets([
                "Ignoring an email notice because it looks like spam. Always check the portal.",
                "Paying a demand you could dispute, or disputing one that is right and letting interest grow.",
                "Replying with no documents. A reason without proof rarely works.",
                "Missing the date because the 30 days run from the notice date, not the day you read it.",
                "Filing a new return when the right step is to respond to the notice or ask for rectification."])),
            ("Questions", ui.faq([
                ("Do I need a CA?", "Not for an intimation, an adjustment you agree with or an e-campaign. Yes for scrutiny, reopening (148A or 148) and penalty."),
                ("I missed the date. What now?", "Respond anyway if the portal still lets you. If the button is inactive, ask for rectification or contact the helpdesk, and consult a CA."),
                ("What if the officer is wrong?", "Disagree on the portal with reasons and proof. You can also appeal to the Commissioner (Appeals), usually within 30 days of an order."),
                ("Where do I pay?", "On the e-filing portal under e-Pay Tax, and never through a link in a message."),
            ])),
        ],
        related=["rectification-request", "reply-to-a-mismatch-notice", "check-ais-and-form-26as", "updated-return"],
        sources=SOURCES, verified=VERIFIED)

    def row(i, label, small=""):
        return fld(f"{i}_r", label, small, "0")

    # round-107 H10: the demand or refund first, then a tick for each line that looks different; only ticked lines, and lines that
    # already hold a figure, show their boxes (static/t/notice-checker.js). Every old box keeps its name, default and words. New words
    # are in English on every language page.
    def en(text):
        return f'<span lang="en-IN">{text}</span>'

    def line(head, inner):
        return f'<div class="nc-line" data-line="{head}" hidden>{inner}</div>'

    form2 = (
        ui.fs(en("What the intimation asks for"),
              seg("res", "The intimation shows", [("demand", "A demand"), ("refund", "A refund"), ("nil", "Nothing")], pick=0)
              + fld("amt", "Amount of the demand or refund", "As printed, without any interest on refund", "0")
              + line("i244", fld("i244", "Interest on refund (244A)", "Leave at 0 if none", "0")))
        + ui.fs(en("Which lines look different?"),
                ui.chk("pk_paid", "Taxes paid", "TDS, TCS, advance tax and self-assessment tax")
                + ui.chk("pk_int", en("Interest or late fee"))
                + ui.chk("pk_ded", "Deductions")
                + ui.chk("pk_inc", en("Income"))
                + ui.chk("pk_tax", "Tax with surcharge and cess"),
                en("Compare the intimation with your return, line by line. Tick the ones that differ, and boxes for them open below."))
        + '<div class="nc-side" hidden>'
        + ui.fs("From your return", line("inc", fld("gi_r", "Gross total income", "", "0"))
                + line("ded", fld("ded_r", "Deductions (Chapter VI-A)", "80C, 80D and the rest (now sections 123 to 154)", "0"))
                + line("inc", fld("ti_r", "Total income", "", "0")) + line("tax", fld("tax_r", "Tax with surcharge and cess", "", "0"))
                + line("int", fld("int_r", "Interest 234A, 234B and 234C", "Total. Now sections 423, 424 and 425", "0")
                       + fld("fee_r", "Late fee 234F", "Now section 428", "0"))
                + line("paid", fld("paid_r", "Taxes paid", "TDS, TCS, advance tax and self-assessment tax", "0")))
        + ui.fs("From the intimation", line("inc", fld("gi_i", "Gross total income", "", "0")) + line("ded", fld("ded_i", "Deductions", "", "0"))
                + line("inc", fld("ti_i", "Total income", "", "0")) + line("tax", fld("tax_i", "Tax with surcharge and cess", "", "0"))
                + line("int", fld("int_i", "Interest 234A, 234B and 234C", "Total", "0") + fld("fee_i", "Late fee 234F", "", "0"))
                + line("paid", fld("paid_i", "Taxes paid credited", "TDS, TCS, advance tax and self-assessment tax", "0")))
        + "</div>"
        + ui.opt("What else you know", seg("rg", "Regime in the intimation", [("same", "Same as my return"), ("diff", "Different"), ("na", "Not sure")], pick=0)
                 + seg("late", "Was the return filed late?", [("n", "No"), ("y", "Yes"), ("na", "Not sure")], pick=2),
                 en("Regime, late return")))

    checker = dict(
        slug="intimation-143-1-checker", group="filing", order=41,
        name="Intimation 143(1) checker",
        blurb="Enter the figures from your return and from the intimation to see each difference, the likely reason and the fix.",
        keywords=["intimation", "143(1)", "refund lower", "demand", "tds not credited", "deduction disallowed", "rectification", "outstanding demand", "cpc"],
        h1="Intimation 143(1) checker",
        lede="Enter the demand or refund on your intimation (section 270(1) of the 2025 Act, old 143(1)), tick the lines that differ from your return and type both figures. The checker gives the usual reason for each difference and the step to take: "
             "rectification, a revised or updated return, a reply to a demand, or a grievance. Nothing leaves your browser.",
        form=form2,
        script="t/notice-checker.js",
        example={"gi_r": "1200000", "ded_r": "150000", "ti_r": "1050000", "tax_r": "0", "paid_r": "60000", "gi_i": "1200000", "ded_i": "100000",
                 "ti_i": "1100000", "tax_i": "54600", "paid_i": "40000", "res": "demand", "amt": "14600"},
        layout="stack",
        empty="Enter your figures to compare.",
        out_title="What differs",
        assume="Rounding to the nearest ₹10 is ignored. It does not recompute your tax; it compares your figures. A difference is a pointer, not a ruling.",
        css=".notice-find{border-left:3px solid var(--acc);padding:.2rem 0 .2rem .8rem;margin:.8rem 0}.notice-find h3{margin:0 0 .2rem;font-size:1rem}"
            ".notice-find p{margin:.2rem 0;line-height:1.5}",
        sections=[
            ("Where to find each figure", ui.bullets([
                "<b>On the intimation:</b> the computation of income and tax, shown after the heading Computation as per the intimation.",
                "<b>On your return:</b> the acknowledgement or the filed return, under Taxes paid and Total income.",
                "Compare the same line each side. Interest and fee appear as separate lines on both."])),
            ("The usual reasons for a difference", ui.table(["Difference", "Likely reason", "Fix"], [
                ["Taxes paid lower", "TDS not in Form 26AS or AIS; challan details mismatched", "Ask the deductor to correct their TDS return, then rectification"],
                ["Deductions lower", "Claim above its limit, claimed in the new regime, or late return", "Check the limit; rectification if the papers are good, else agree"],
                ["Income higher", "Interest, dividend or other income in AIS that you left out", "Agree and pay or, if wrong, disagree with proof"],
                ["Interest added", "Return late (234A) or short advance tax (234B, 234C)", "Check dates and payments, and use the interest calculator"],
                ["Fee added", "Return filed after the due date (234F)", "₹1,000 or ₹5,000; unavoidable if late"]])),
            ("What each fix means", ui.steps([
                ("Rectification", "Under Services, then Rectification on the portal, to fix a mistake that is clear from the record. The department has six months to decide. Time limit: four years from the end of the financial year of the order."),
                ("Revised return", "Used when you want to change figures yourself and the time to revise has not passed."),
                ("Updated return", "Used to add income you left out, with extra tax. It is not for claiming a refund."),
                ("Reply to an outstanding demand", "Pending Actions, then Response to Outstanding Demand: agree and pay, or disagree in full or in part with reasons from a list (Others allowed). Pay the undisputed part. With no response the demand is confirmed and may be adjusted against a refund or shown as payable against your PAN."),
                ("Grievance", "Use the portal’s grievance service if nothing moves."),
            ])),
            ("Example", "<p>Your return shows total income ₹10,50,000 and taxes paid ₹60,000. The intimation shows deductions ₹50,000 lower, total income ₹11,00,000 and taxes paid ₹40,000. The checker flags deductions down ₹50,000, income up ₹50,000 and credit down ₹20,000, which usually means the deduction was restricted and ₹20,000 of TDS is missing from Form 26AS.</p>"),
            ("Questions", ui.faq([
                ("Can I get an intimation changed?", "Yes, if it has a mistake clear from the record, ask for rectification. For anything arguable, respond to the demand or appeal."),
                ("The intimation says a refund but less than my return.", "Check the credit for TDS and any set-off under 245 against an older demand."),
                ("Should I pay first?", "If the demand is right, yes. If wrong, you can respond to it online without paying, but interest runs."),
            ])),
        ],
        related=["rectification-request", "reply-to-a-mismatch-notice", "check-ais-and-form-26as", "claim-a-tds-refund"],
        sources=SOURCES, verified=VERIFIED)
    return [explainer, checker]
