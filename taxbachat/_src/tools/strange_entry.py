"""Strange entry on my PAN: an entry in the AIS (or Form 26AS) that does not look like yours. You type the entry, or
paste its line from the AIS (as read with the AIS matcher), and answer a few questions; the page sorts it into a
duplicate, a wrong year, a joint holder's entry, a value mismatch or possible PAN misuse, and gives the evidence to
gather, draft feedback wording to adapt and the follow-up steps.
Script: static/t/strange-entry.js. Tests: tests/strange_entry.json. CSS prefix: se-. English only (round 68).

What is read, and where:
  - e-filing portal, AIS FAQs (read 27 December 2026), Q-10: feedback is given on "active information displayed under
    TDS/TCS Information, SFT Information or Other information": "Click on Optional button mentioned in the Feedback
    column", then "Choose the relevant feedback option and enter the feedback details (dependent on feedback option)".
    Q-11/Q-12: the modified value is shown beside the reported value, the activity history is updated, an
    acknowledgement receipt can be downloaded and email and SMS confirmations are sent. Q-13 names one option,
    "Information is correct". Q-14: "no limit on the number of times you can modify previously given feedbacks".
  Not confirmed: the full list and exact names of the other feedback options (the FAQ text read does not list them),
  so the page describes each case in plain words and tells the user to pick the closest option the portal shows. No
  section of the Act is cited. The misuse steps (reporter, bank, credit report, cybercrime portal, police) are
  ordinary prudence, not a procedure from the department.
"""
import re

VERIFIED = "2026-12-27"
SRC = [("e-filing portal: AIS FAQs (how to give feedback, acknowledgement, consolidated feedback file), read 27 "
        "December 2026", "https://www.incometax.gov.in/iec/foportal/ais-faq"),
       ("e-filing portal: AIS (Annual Information Statement) help",
        "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/ais-annual-information-statement"),
       ("e-filing portal: Submit Grievances user manual (offices and categories), read 28 December 2026",
        "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/submit-grievance-UM")]

KIND = [("int", "Interest (savings, deposit)"), ("div", "Dividend"), ("sal", "Salary"), ("rent", "Rent received"),
        ("sec", "Sale or purchase of shares or mutual funds"), ("prop", "Sale or purchase of property"),
        ("cash", "Cash deposit or withdrawal"), ("card", "Credit card payments"),
        ("fx", "Money sent abroad or foreign currency"), ("tds", "TDS or TCS entry"), ("oth", "Something else")]

CSS = (".se-l{margin:8px 0 0;padding-inline-start:20px}.se-l li{margin:4px 0}.se-m{width:100%;font:inherit;min-height:11em}"
       ".se-k{margin:6px 0 12px}")


def tools(ui):
    fs, sel, fld, chk, tool = ui.fs, ui.sel, ui.fld, ui.chk, ui.tool
    form = (
        fs("The entry",
           ui.area("line", "Paste the AIS line (optional)", "From the AIS, or from the AIS matcher. The page picks out the "
                   "amount and any TAN; a PAN in it is masked. Nothing is saved", "e.g. Interest from deposit | XYZ Bank | "
                   "MUMX01234C | 84,500", rows=3)
           + sel("kind", "What kind of entry is it?", KIND, pick="int")
           + fld("src", "Who reported it (optional)", "The name in the AIS: a bank, company, registrar or buyer",
                 "e.g. XYZ Bank", kind="text")
           + fld("val", "Amount the AIS shows", "Blank picks the amount from the pasted line"))
        + fs("What you know about it",
             sel("rel", "Do you deal with this reporter at all?", [
                 ("yes", "Yes: I have an account, holding or deal with them"),
                 ("no", "No: I have never dealt with them"), ("ns", "Not sure")], pick="yes")
             + fld("realamt", "What you really had from it (optional)", "From your passbook, statement or contract. Blank "
                   "if you do not know")
             + sel("yr", "When did it really happen?", [("same", "In the tax year the AIS shows"),
                                                         ("other", "In an earlier or later tax year"),
                                                         ("ns", "Not sure")], pick="same")
             + sel("joint", "Is the account or asset held jointly?", [("no", "No, only me"),
                                                                     ("first", "Yes, and I am the first holder"),
                                                                     ("second", "Yes, and someone else is the first holder")],
                   pick="no")
             + chk("dup", "The same entry shows twice (same reporter, amount and date)"))
        + fs("Warning signs (tick any)",
             chk("w_more", "Other entries I do not recognise")
             + chk("w_otp", "Loan, card or account messages or OTPs I did not ask for")
             + chk("w_copy", "I shared a copy of my PAN card recently (a form, an app, an agent)")))
    form = re.sub(r"<(input|select|textarea)\b", r"<\1 data-nosave", form)

    t = dict(
        slug="strange-entry-on-my-pan", group="filing", order=49,
        name="Strange entry on my PAN",
        blurb="An AIS entry that isn’t yours? See if it is a duplicate, a wrong year, a joint holder’s, a wrong value or "
              "possible PAN misuse, with the proof to gather and feedback wording.",
        keywords=["ais entry not mine", "wrong entry in ais", "ais feedback", "unknown transaction in ais",
                  "pan misuse", "someone using my pan", "duplicate entry in ais", "ais wrong year", "joint account ais",
                  "ais value wrong", "sft entry wrong", "form 26as wrong entry"],
        h1="Strange entry on my PAN: is this AIS entry yours?",
        lede="Your AIS shows interest, a sale, a cash deposit or a card payment you do not recognise. Type it or paste "
             "its line, answer a few questions, and see what it most likely is: a duplicate, the wrong year, a joint "
             "holder’s entry, a wrong value or possible misuse of your PAN. You get the proof to gather, feedback "
             "wording to adapt and the next steps. Nothing leaves your browser.",
        desc="An AIS entry that isn't yours? Sort it into duplicate, wrong year, joint holder, wrong value or possible "
             "PAN misuse, with proof to gather and feedback wording.",
        form=form, script="t/strange-entry.js", css=CSS, layout="stack",
        data=dict(kind=dict(KIND)),
        example={"line": "Interest from deposit | XYZ Bank | MUMX01234C | 84,500", "kind": "int", "src": "XYZ Bank",
                 "rel": "no", "yr": "same", "joint": "no", "w_more": "1"},
        empty="Enter the amount the AIS shows, or paste the AIS line.",
        out_title="What the entry most likely is, and what to do",
        assume="The sorting follows your answers, not a finding about the reporter. The page does not see your AIS, "
               "Form 26AS or the reporter’s records, and the portal’s feedback options may use other words than ours.",
        small="Information, not advice. Feedback in the AIS is checked with the source that reported it; this page "
              "cannot say what the department will accept.",
        sections=[
            ("How feedback works on the portal", ui.steps([
                ("Open the AIS", "Log in to the e-filing portal (type incometax.gov.in) and open the AIS from the e-File "
                 "menu. Find the entry under TDS/TCS information, SFT information or Other information."),
                ("Click Optional", "In the Feedback column of that entry click the Optional button. The Add Feedback "
                 "screen opens."),
                ("Pick the closest option", "Choose the feedback option that fits and fill in the details it asks for. "
                 "The portal’s list is the one that counts: the names there may differ from the plain words on this page."),
                ("Keep the receipt", "After you submit, the AIS shows your modified value beside the reported value, and "
                 "you can download an acknowledgement receipt. You can change feedback later; the portal sets no limit."),
            ]) + "<p class=\"small\">From the e-filing portal’s AIS FAQs (Q-10 to Q-14), read 27 December 2026. The FAQ "
                 "names one option, “Information is correct”; it does not list the others, so we do not name them.</p>"),
            ("The five usual reasons", ui.bullets([
                "Duplicate: the same transaction reported twice, for example by a bank and a registrar.",
                "Wrong year: a deposit renewed, a sale settled or interest credited in another year.",
                "Joint holder: a joint account or property reported in full under each holder’s PAN, or only under "
                "the first holder’s.",
                "Value mismatch: it is yours, but the amount is wrong (gross instead of net, cumulative instead of "
                "the year).",
                "Possible PAN misuse: a reporter you never dealt with. It can also be the reporter typing a wrong PAN, "
                "so ask them first before assuming fraud.",
            ])),
            ("Who has to correct it", ui.bullets([  # round-110
                "TDS or TCS entry: the person who cut or collected the tax, by correcting its TDS or TCS return.",
                "Interest, sale, cash or card entry: the bank, company, fund or registrar that reported it.",
                "You: give feedback, keep the receipt, and report the right figure in your return.",
                "No answer on a TDS entry? The portal’s grievance form has the office CPC-TDS, with “Inaccuracy of TDS/TCS in Form 26AS” on its list.",
                "Stuck on the AIS itself? The portal lists an AIS helpline: 1800 103 4215, Monday to Friday, 9:30 am to 6 pm.",
            ]) + "<p class=\"small\">The helpline and grievance office are from the e-filing portal, read 28 December 2026.</p>"),
            ("If someone may be using your PAN", ui.bullets([
                "Write to the reporter with your PAN masked except the last four characters, and ask what KYC "
                "documents they hold for the account.",
                "Check your credit report for loans or cards you did not take.",
                "If it looks like fraud, report it on the national cybercrime portal (type cybercrime.gov.in) or at a "
                "police station, and keep the acknowledgement with your AIS feedback.",
                f"Stop sharing PAN copies without a purpose written on them; see the {tool('pan-quoting-checker', 'PAN quoting checker')} "
                "for when a PAN is really needed.",
            ]) + "<p>These steps are ordinary care, not a procedure set by the Income Tax Department.</p>"),
            ("Questions", ui.faq([
                ("Will feedback remove the entry?", "Not by itself. The portal shows your modified value beside the "
                 "reported one and may confirm it with the source. Keep your proof in case a notice asks."),
                ("The entry is mine but small. Should I still report it?", "Yes: declare income that is yours. Use "
                 f"the {tool('ais-matcher', 'AIS matcher')} to match the rest of the AIS with your return."),
                ("Is anything I type here saved?", "No. The fields are not saved or put in a share link."),
            ])),
        ],
        next=[("ais-matcher", "Match the whole AIS with what you will declare"),
              ("missing-tds-chaser", "TDS cut but missing from Form 26AS? Chase it", "en"),
              ("name-mismatch-checker", "Name or date of birth differs across documents? Check it", "en"),
              ("online-fraud-money-back-checker", "Money taken from your bank too? What it may return", "en")],  # round-85 online-fraud-money-back-checker
        sources=SRC, verified=VERIFIED,
    )
    return [t]
