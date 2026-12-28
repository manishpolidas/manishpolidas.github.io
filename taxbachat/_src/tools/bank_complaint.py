"""Bank not solving a complaint: can it go to the RBI Ombudsman, and by when? (round 89 E13, English only; the hub of the bank-problem pages.)
Script: static/t/bank-complaint.js, after static/t/eq-common.js (TB.eq dates). Tests: tests/bank_complaint.json.

Read on www.rbi.org.in on 27 December 2026: RBI's questions on the Reserve Bank - Integrated Ombudsman Scheme, 2026, in force from 1 July 2026
(commonman/Upload/English/FAQs/PDFs/RBIOS01072026.pdf; the same text at Scripts/FAQDisplay.aspx?Id=153, updated as on 1 July 2026):
  Q17 "within 30 days or within the time specified by RBI, NPCI or Card Network guidelines, if any, whichever is higher, after the Regulated
      Entity received the complaint; or if the complainant is not satisfied with the reply"; "within 90 days from the date on which the above
      timeline expires or the date of the last communication from the concerned Regulated Entity, whichever is later."
  Q13 who is covered: "all Commercial Banks, Regional Rural Banks, State Co-operative Banks, Central Co-operative Banks, Scheduled Primary (Urban)
      Co-operative Banks", other urban ones "with deposit size of Rs 50 crore and above"; NBFCs "excluding Housing Finance Companies" and others,
      that take deposits or have customers and "asset size of Rs 100 crore and above"; non-bank wallet issuers; credit information companies.
  Q16 and Q26 what is turned away; Q20 no advocate; Q21 free; Q22 "no limit on the amount involved"; consequential loss "up to Rs 30 lakh"; "up to
      Rs 3 lakh for loss of the complainant's time, expenses incurred, harassment / mental anguish"; Q9, Q10 the portal, post and 14448;
  Q29, Q31, Q32 the award: accept in 30 days, or appeal in 30 days.
Not read: the Scheme itself (its PDF is on a host we could not open), so clause numbers are not cited. RBI says the FAQ is guidance only."""

from tools.fraud_refund import RBI as FRAUD

SLUG = "bank-complaint-escalation"
VERIFIED = "2026-12-27"

# ---- RBI figures, each with its question in the docstring. VERIFY.md has the row.
OMB = dict(
    wait=30, window=90, other=3000000, stress=300000, accept=30,
    fraud={"fold": FRAUD["oldReply"], "fnew": FRAUD["reply"], "fabr": FRAUD["replyAbroad"]},   # RBI's own reply times for fraud complaints
)

FAQ = ("Reserve Bank of India: questions on the Integrated Ombudsman Scheme, 2026 (PDF)",
       "https://www.rbi.org.in/commonman/Upload/English/FAQs/PDFs/RBIOS01072026.pdf")
FAQ_WEB = ("Reserve Bank of India: the same questions as a web page, updated as on 1 July 2026", "https://www.rbi.org.in/Scripts/FAQDisplay.aspx?Id=153")

CSS = (".bc-m{width:100%;font:inherit;min-height:18em}.bc-l{margin:6px 0 0;padding-inline-start:20px}.bc-l li{margin:4px 0}"
       ".tt.bc-t th,.tt.bc-t td{text-align:start;white-space:normal}")


def tools(ui):
    fs, fld, sel, date, t = ui.fs, ui.fld, ui.sel, ui.date, ui.tool
    W, D = OMB["wait"], OMB["window"]
    form = (
        fs("Your complaint so far",
           sel("co", "Who is it against?", [
               ("bank", "A bank"), ("coop", "Regional rural, state or central co-operative bank"), ("ucb", "Urban co-operative bank"),
               ("nbfc", "Loan or card company that is not a bank"), ("wal", "Wallet or prepaid card company"), ("cic", "Credit score company"),
               ("hfc", "Housing finance company"), ("oth", "Insurance, shares, mutual fund or something else")])
           + sel("st", "What did they say?", [
               ("none", "No reply yet"), ("rep", "They replied, but it does not solve it"), ("ack", "Only that they are looking into it"),
               ("not", "I have not complained in writing yet")])
           + '<div id="bc-dates">' + date("cd", "Date they got your complaint", "The day you sent it online, or it reached them")
           + date("rd", "Date of their last message", "Leave blank if none") + "</div>")
        + fs("What it is about",
             sel("about", "The problem", [
                 ("oth", "Something else"), ("fail", "Payment failed but money was cut"), ("fold", "Online fraud, before 1 January 2027"),
                 ("fnew", "Online fraud, from 1 January 2027"), ("fabr", "Online fraud from 1 January 2027, money went abroad"),
                 ("card", "Credit card not closed"), ("chg", "Wrong charge or interest"), ("loan", "Loan or its papers"), ("score", "Wrong credit report")])
             + fld("loss", "Money you want back", "Blank if none", "10,000"))
        + ui.opt("More details",
                 fld("con", "Other loss this caused you", "Such as a penalty you had to pay elsewhere")
                 + fld("dis", "For your time, costs and distress", "If you want to ask for this")
                 + sel("bar", "Is any of this true?", [
                     ("none", "None of these"), ("court", "A court, tribunal or arbitrator has this same matter, or decided it"),
                     ("omb", "The Ombudsman has this same matter, or closed it"), ("biz", "It is about a business decision, such as refusing a loan"),
                     ("staff", "It is about my job there, or against its managers"), ("order", "They acted on an order of a court, police or other authority"),
                     ("adv", "A lawyer will file it for me")])
                 + fld("days", "Days they get to reply, if more than " + str(W), "If RBI, NPCI or the card network sets a longer time", str(W))))
    return [dict(
        slug=SLUG, group="money", order=51, who=["salaried", "biz", "senior"],
        name="Bank complaint: when can I go to the RBI Ombudsman?",
        title="Bank not solving a complaint? What next",
        blurb="Bank ignoring your complaint, or said no? See if the RBI Ombudsman can take it, from which day, the last date, and a summary to copy.",
        desc="Bank not solving your complaint? See if the RBI Ombudsman can take it, the first and last day to file it free, and a summary you can copy.",
        keywords=["bank not solving my complaint", "rbi ombudsman", "banking ombudsman complaint", "bank complaint no reply", "cms rbi complaint", "14448",
                  "complaint against bank", "ombudsman time limit", "bank ki shikayat kaha kare", "rbi complaint kaise kare", "nbfc complaint"],
        h1="Bank not solving your complaint?",
        lede="You can take it to the RBI Ombudsman, free. But not too early, and not too late. Enter the date you complained and what they said. You see your next "
             "step, the two dates that matter, and a summary you can copy.",
        form=form, script="t/bank-complaint.js", scripts=("t/eq-common.js",), css=CSS, data=OMB, layout="stack",
        example={"co": "bank", "st": "none", "cd": "2026-11-10", "about": "chg", "loss": "10000"},
        empty="Enter the date they got your complaint.",
        out_title="Your next step",
        next=[("consumer-complaint-route", "Complaint about a shop or service, not a bank?", "en"),  # round-111
              ("bank-debit-hold-helper", "Account frozen or on hold? Who can lift it", "en"),  # round-99
              ("upi-wrong-transfer-help", "Sent money to the wrong person? What to do", "en"),  # round-95
              ("cheque-credit-time-checker", "Cheque put in but not credited? When it should come", "en"),  # round-95
              ("senior-doorstep-banking", "Can’t go to the bank? Ask for services at home", "en"),  # round-98
              ("inoperative-account-reactivation", "Old account blocked because it was not used?", "en"),  # round-93
              ("failed-transaction-compensation-calculator", "Payment failed but money was cut? What you are owed", "en"),
              ("online-fraud-money-back-checker", "Lost money to online fraud? What the bank must return", "en"),
              ("autopay-mandate-checker", "Autopay took money without an OTP? Check it", "en"),  # round-91
              ("atm-and-balance-charge-checker", "Bank cut ATM or low balance charges? Check them", "en"),  # round-91
              ("credit-card-closure-compensation", "Credit card not closed? The money due for delay", "en"),
              ("loan-closure-document-delay", "Loan paid but papers not returned? The money due", "en"),
              ("credit-report-error-compensation", "Mistake in your credit report not fixed?", "en"),
              ("loan-prepayment-charge-checker", "Charged for closing a loan early? Check it", "en"),
              ("gold-loan-release-checker", "Gold loan paid but the gold is not back? The money due", "en"),  # round-95
              ("loan-penal-charge-checker", "Penalty on a late EMI? Check it", "en"),
              ("bank-locker-loss-compensation", "Loss from a bank locker? What the bank pays", "en"),  # round-91
              ("tax-message-scam-checker", "Got a message offering to help? Check it first", "en"),
              ("kyc-update-due-checker", "Account stopped for KYC? See when it is due", "en"),  # round-91
              ("loan-recovery-agent-checker", "Recovery agent calling at night or using threats? Check the rule", "en"),  # round-93
              ("loan-rate-reset-checker", "Rate changed but the EMI is the same? Check the months left", "en"),  # round-93
              ("digital-loan-app-checker", "Loan from an app? Cancel it in the cooling-off time, or check it", "en"),  # round-93
              ("bank-mis-selling-refund", "Insurance forced on you with a loan? Check for a refund", "en"),  # round-93
              ("investment-complaint-route", "Broker or mutual fund not replying? Go to SEBI", "en"),  # round-95
              ("torn-note-exchange-checker", "Bank refused a torn note? See the rule", "en")],  # round-91
        assume="Counts leave out the first day and include every day after it, holidays too. RBI’s questions page does not say how a day is counted, so do not wait for the last day.",
        small="Information, not advice. Not connected with the RBI or any bank. The Ombudsman decides what it will take up.",
        sections=[
            ("A worked example", "<p>Meena’s bank takes a wrong charge of ₹10,000. It gets her written complaint on 10 November 2026 and never replies.</p>"
             + ui.table(["Step", "Date"], [
                 [f"The bank’s {W} days end", "10 December 2026"], ["She can go to the Ombudsman from", "<b>11 December 2026</b>"],
                 [f"Last day: {D} days after 10 December", "<b>10 March 2027</b>"]], "bc-t")
             + "<p>If the bank had said no on 20 November, she could have gone the same day.</p>"),
            ("The three steps", ui.steps([
                ("Complain to the bank first, in writing", "Use its website, app, email or branch. Keep the complaint number, the date and a copy. The Ombudsman asks for these."),
                (f"Wait {W} days, or until it says no", "Some matters have a longer time set by RBI, NPCI or the card network. For online fraud this page uses RBI’s longer times."),
                ("File with the RBI Ombudsman, free", 'Online at <a href="https://cms.rbi.org.in" rel="noopener">cms.rbi.org.in</a>, or by email to crpc@rbi.org.in. By post: Centralised Receipt and '
                 "Processing Centre, Reserve Bank of India, Central Vista, Sector 17, Chandigarh 160017. For help, call 14448. You cannot file by phone."),
            ])),
            ("Who the Ombudsman covers", ui.table(["Company", "Covered?"], [
                ["Commercial, regional rural, state and central co-operative banks", "Yes"],
                ["Urban co-operative banks", "Yes if “scheduled”. Others only with deposits of ₹50 crore or more"],
                ["Loan and card companies that are not banks", "If they take deposits, or deal with customers and have assets of ₹100 crore or more. Some types are left out"],
                ["Wallet and prepaid card companies, credit score companies", "Yes"],
                ["Housing finance companies", "No"],
            ], "bc-t") + "<p>Not covered? RBI has separate Consumer Education and Protection Cells for some of these. Call 14448 and ask.</p>"),
            ("How much can you ask for?", ui.bullets([
                "<b>The money in dispute:</b> no limit.",
                "<b>Other loss it caused you:</b> up to ₹30 lakh. Asking for more can get the complaint turned away.",
                "<b>Your time, expenses and distress:</b> up to ₹3 lakh more.",
            ])),
            ("Why complaints get turned away", ui.bullets([
                "You did not complain to the bank first, or have no proof of it.",
                f"You filed before the bank’s time was up, or after the {D} days.",
                "The same matter is before a court or the Ombudsman, or was decided there. A police case does not count for this.",
                "A lawyer filed it for you. A family member or friend can, if you authorise them in writing.",
                "You only marked a copy to RBI, or left out details.",
                "It is about a business decision, such as refusing a loan.",
            ])),
            ("Questions", ui.faq([
                ("What does it cost?", "Nothing. RBI says you do not need to go through any agency or pay any fee. Be careful of anyone who asks for money, an OTP or a PIN to “file” it."),
                ("What happens after I file?", "The Ombudsman asks the bank for its side and tries to settle it. If that fails and the bank was at fault, it can pass an award: an order to put things right or pay."),
                ("What if I do not like the result?", f"You can appeal only against an award, within {OMB['accept']} days of getting it. If you are happy with the award, send the bank your written acceptance in the same {OMB['accept']} days."),
                ("The bank replied after its time was up. Does my last date move?", f"Yes. The {D} days run from the later of two dates: the end of the bank’s time, or its last message."),
                ("My complaint is about a failed payment or a card. Is money due for the delay?", "Often, yes. See the " + t("failed-transaction-compensation-calculator", "failed payment calculator")
                 + " and the " + t("credit-card-closure-compensation", "card closure calculator") + "."),
                ("Is anything I type sent?", "No. Your entries stay in this browser until you press Start again."),
            ])),
        ],
        sources=[FAQ, FAQ_WEB], verified=VERIFIED,
    )]
