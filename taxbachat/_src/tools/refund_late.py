"""Income tax refund not received: what the status means, how long to wait, and a grievance note (round 110 I20, English only).
Script: static/t/refund-late.js, after ret-core.js (interest) and eq-common.js (dates). Tests: tests/refund_late.json.
refund-estimator works out the refund and lists the statuses; this page takes the dates and the status and gives one answer and a note.

Read on 28 December 2026 on www.incometax.gov.in (the pages carry no date of their own):
  Refund Status User Manual: "Refund processing by the tax department starts only after the return is e-verified"; "Usually, it takes 4-5 weeks for
    the refund to be credited"; statuses issued, partially adjusted, full refund adjusted, failed; failure reasons: account not pre-validated, name
    does not match PAN, invalid IFSC, account closed, PAN inoperative; e-File tab > Income Tax Returns > View Filed Returns.
  My Bank Account FAQs: "Only a validated bank account can be nominated to receive Income Tax refund"; "The validation status is updated ... within
    10 - 12 working days"; no loan or PPF account.
  Refund Reissue User Manual: Services > Refund Reissue > Create Refund Reissue Request; only validated accounts are listed; Transaction ID.
  Submit Grievances User Manual (e-Nivaran): Grievances Menu > Submit Grievance; department CPC-ITR has the category REFUND, department AO has "Refund
    not received"; "Applicable Act (Income tax Act,2025 or Income Tax Act,1961)"; description "In at least 100 characters"; acknowledgement number.
    Grievance FAQs: no e-verification needed.
Read on www.pib.gov.in: release 1571730 (PIB Chennai, 8 May 2019): emails and SMS asking taxpayers "to submit a refund request by following the link ...
  are fake and not sent by the Income Tax Department"; the department "NEVER asks for PIN, OTP, Password ... by way of email, SMS or phone".
Income-tax Act, 2025: section 270(4), Gazette p. 305: "No intimation under sub-section (1) shall be sent after the expiry of nine months from the end of the
  financial year in which the return is made" (old 143(1), second proviso, the same nine months); section 437, p. 451, interest (in ret-core.js);
  section 536(2)(c), p. 491: years up to 2025-26 stay under the 1961 Act.
Not found: what the department must do for a refund once the nine months pass, so the page only says to ask."""
from tools.refund_setoff import SLUG as SETOFF

SLUG = "refund-not-received"
VERIFIED = "2026-12-28"

# weeks: the upper end of the portal's "4-5 weeks".
RULE = dict(weeks=5, verify=30, chars=100)

H = "https://www.incometax.gov.in/iec/foportal/help/"
SRC = [("Income Tax Department: Refund Status user manual (4 to 5 weeks, statuses, why a refund fails)", H + "refund_status_user_manual"),
       ("Income Tax Department: My Bank Account FAQs (validated account, 10 to 12 working days)", H + "my-bank-account-faq"),
       ("Income Tax Department: Refund Reissue user manual", H + "all-topics/e-filing-services/refund-reissue-UM"),
       ("Income Tax Department: Submit Grievances user manual", H + "all-topics/e-filing-services/submit-grievance-UM"),
       ("Press Information Bureau, Chennai: fake refund emails and SMS, 8 May 2019", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=1571730")]

CSS = (".rl-m{width:100%;font:inherit;min-height:15em}.rl-l{margin:6px 0 0;padding-inline-start:20px}.rl-l li{margin:4px 0}"
       ".tt.rl-t th,.tt.rl-t td{text-align:start;white-space:normal}")


def tools(ui):
    t = ui.tool
    form = (ui.fs("Your refund",
                  ui.sel("st", "What does the portal say?", [
                      ("proc", "Not processed yet, or I am not sure"), ("nov", "Return not e-verified"), ("fail", "Refund failed"), ("iss", "Refund issued, but it is not in my bank"),
                      ("less", "Processed, but the refund is less or nil"), ("adj", "Refund adjusted, in full or in part")], "Log in, then e-File, Income Tax Returns, View Filed Returns")
                  + ui.date("fd", "Date you filed the return")
                  + ui.date("ev", "Date you e-verified it", "Leave blank if it was the same day"))
            + ui.opt("Add the amount, to see the interest",
                     ui.fld("amt", "Refund you claimed", "From your return", "25,000")
                     + ui.sel("yr", "Income of which year?", [("2025-26", "2025-26 (assessment year 2026-27)"), ("2026-27", "2026-27"), ("old", "An earlier year")])
                     + ui.sel("filed", "Did you file by the due date?", [("on", "Yes"), ("late", "No, later")])
                     + ui.chk("again", "I have already asked for the refund again (Refund Reissue)")))
    return [dict(
        slug=SLUG, group="filing", order=41, who=["salaried", "biz", "senior", "student", "nri"],
        name="Income tax refund not received",
        title="Income tax refund not received? What to do",
        blurb="Refund still not in your bank? Pick what the portal says and your dates: see if it is late yet, the next step, and a grievance note to copy.",
        desc="Income tax refund not received? Pick the status and your dates to see if it is late yet, the next step, the interest and a grievance note to copy.",
        keywords=["income tax refund not received", "refund not credited", "itr refund delay", "refund failed", "refund reissue", "refund issued but not received", "itr processed refund not received",
                  "refund grievance", "e-nivaran", "refund kab aayega", "itr refund nahi aaya", "bank validation refund"],
        h1="Income tax refund not received?",
        lede="Most refunds come in about five weeks from the day you e-verify. Pick what the portal says and enter your dates. You see if yours is late, what to do next, and a note you can send.",
        form=form, script="t/refund-late.js", scripts=("t/itax-lib.js", "t/ret-core.js", "t/eq-common.js"), css=CSS, data=RULE, layout="stack",
        example={"st": "proc", "fd": "2026-07-20", "ev": "2026-07-22", "amt": "25000", "yr": "2025-26", "filed": "on"},
        empty="Enter the date you filed the return.", out_title="Your next step",
        next=[("refund-estimator", "How much should the refund be?"),
              (SETOFF, "Set against an old demand? Check it and reply", "en"),
              ("intimation-143-1-checker", "Refund cut? Find the line that differs"),
              ("itr-e-verification-checker", "Not e-verified? See your last day", "en"),
              ("tax-message-scam-checker", "Got a refund message? Check if it is a scam", "en"),
              ("pan-aadhaar-link-guide", "PAN inoperative? Link Aadhaar")],
        assume="Five weeks is what the portal calls usual, not a promise. The interest is an estimate: the department works out the final sum.",
        small="Information, not advice. Not connected with the Income Tax Department. This page cannot see your refund.",
        sections=[
            ("Refund messages: stay safe", "<p><b>There is nothing to click to get a refund.</b> It goes to the bank account you validated on the portal.</p>" + ui.bullets([
                "The department has said that emails and SMS asking you to claim a refund through a link are fake, and that it never asks for a PIN, OTP or password by email, SMS or phone.",
                "Do not approve a payment request or scan a code to “receive” a refund. That sends money out.",
                "Type incometax.gov.in yourself. Do not use a link from a message, or a “helpline” number from a search.",
                f"Not sure about a message? {t('tax-message-scam-checker', 'Check it here')}. Lost money? Call your bank and 1930, the cyber crime helpline, at once."])),
            ("A worked example", "<p>Meera e-verified her return on 22 July 2026. Five weeks end on 26 August 2026. Until then, waiting is normal.</p>"
             "<p>By 28 December the portal still says “not processed”. It is late, so she sends a grievance. She claimed ₹25,000. Interest is 0.5% a month from 1 April 2026: "
             "nine months, ₹1,125.</p>"),
            ("What each status means", ui.table(["Portal says", "Meaning", "What to do"], [
                ["Not e-verified", "The department has not started", "E-verify now"],
                ["Not processed", "In the queue", "Wait five weeks from e-verifying, then ask"],
                ["Issued", "Sent to your bank", "Look in the account you chose for refunds"],
                ["Failed", "The bank could not take it", "Fix the account or PAN, then ask again"],
                ["Adjusted", "Used for an old tax demand", "Check that demand"],
                ["Processed, less or nil", "The department’s sum differs", "Compare it with your return"]], "rl-t")),
            ("Refund failed? Fix it in this order", ui.steps([
                ("Find the reason", "The portal’s manual lists these: the account is not validated, the name does not match your PAN, the IFSC is wrong, the account is closed, or your PAN is inoperative."),
                ("Validate the account", "My Profile, then My Bank Account. Use a savings, current, cash credit, overdraft or NRO account, not a loan or PPF account. The portal says it takes 10 to 12 working days."),
                ("Turn on “Nominate for Refund”", "Only a validated account can get the refund."),
                ("Ask again", "Services, then Refund Reissue, then Create Refund Reissue Request. Pick the year and account, and e-verify. Keep the Transaction ID.")])),
            ("How to send a grievance", ui.steps([
                ("Open it", "Log in, then Grievances, then Submit Grievance."),
                ("Pick CPC-ITR and the category Refund", "CPC-ITR is the office that processes returns. If your case is with your own Assessing Officer, pick AO and “Refund not received”."),
                ("Pick the Act", "The Income-tax Act, 1961 for income up to 2025-26. The Income-tax Act, 2025 from 2026-27."),
                ("Paste your note", f"It needs at least {RULE['chars']} characters. Papers are optional. Save the acknowledgement number.")])),
            ("Questions", ui.faq([
                ("Is there a last date for the department?", "It can send the processing notice for up to nine months after the end of the financial year in which you filed (section 270(4) of the 2025 Act; "
                 "143(1) of the 1961 Act before that). For a return filed in July 2026 that is 31 December 2027. We found no rule on what happens to a refund after that, so ask well before."),
                ("Does a late refund earn interest?", f"Often, yes: 0.5% a month. Not if the refund is under 10% of your tax. Any delay you caused can be left out. It is taxable. {t('refund-estimator', 'Work it out')}."),
                ("Do I have to e-verify a grievance?", "No. The portal says it is not needed."),
                ("Why does this page not ask for my PAN?", "It does not need it. The portal knows it when you log in. Your dates stay in this browser."),
            ])),
        ],
        sources=SRC, verified=VERIFIED,
    )]
