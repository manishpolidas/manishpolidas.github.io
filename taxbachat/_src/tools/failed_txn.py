"""Failed payment compensation: the day money should be back after a failed UPI, ATM, IMPS, card, Aadhaar, NACH or wallet
payment, the compensation for each day after it, a complaint in the visitor's own words, and calendar dates.
Script: static/t/failed-txn.js, after static/t/eq-common.js (TB.eq dates). Names typed are not saved, linked or shared.

TAT below is read from RBI (Digital Payments – Customer Protection) Directions, 2026, RBI/DPSS/2026-27/484, dated and in
force from 24 December 2026, Table 1 and paragraph 4, at www.rbi.org.in on 27 December 2026:
  "₹100/- per day of delay beyond T + 5 days, to the credit of the account holder." (ATM); UPI transfer "latest on T + 1 day"
  4.5 "T is the day of transaction and refers to the calendar date."; 4.8 "suo moto, without waiting for a complaint or claim"
Paragraph 8 repeals circular DPSS.CO.PD No.629/02.01.014/2019-20 of 20 September 2019 (in effect from 15 October 2019), whose
table has the same days and the same ₹100; 8.2 treats it as in force until then. So one table serves both.
Ombudsman times: RBI's FAQ on the Reserve Bank - Integrated Ombudsman Scheme, 2026 (from 1 July 2026), question 17."""

import re

VERIFIED = "2026-12-27"
SLUG = "failed-transaction-compensation-calculator"
RULE = "https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13807&Mode=0"
OLD = "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=11693"
OMB = "https://www.rbi.org.in/commonman/Upload/English/FAQs/PDFs/RBIOS01072026.pdf"

# id, what happened (form), days after the payment date, a transfer to another person (paragraph 4.4), words in the letter
KINDS = [
    ("upi", "UPI: sent to a person, they did not get it", 1, 1, "UPI transfer"),
    ("upim", "UPI: paid a shop or website, it did not go through", 5, 0, "UPI payment to a merchant"),
    ("atm", "ATM: account debited, no cash came out", 5, 0, "ATM withdrawal"),
    ("imps", "IMPS: sent, but not credited", 1, 1, "IMPS transfer"),
    ("pos", "Card swiped or tapped at a shop, no slip came", 5, 0, "card payment at a shop"),
    ("ecom", "Card used online, the seller got no confirmation", 5, 0, "online card payment"),
    ("c2c", "Card to card transfer, not credited", 1, 1, "card to card transfer"),
    ("aeps", "Aadhaar payment (AePS or Aadhaar Pay)", 5, 0, "Aadhaar based payment"),
    ("apbs", "Aadhaar Payment Bridge credit that came late", 1, 0, "Aadhaar Payment Bridge credit"),
    ("nach", "NACH credit that came late, or was not reversed", 1, 0, "NACH credit"),
    ("mand", "Auto-debit (NACH) taken after you cancelled it", 1, 0, "NACH debit after I had cancelled the mandate"),
    ("ppi", "Wallet or prepaid card, both sides with the same company", 1, 0, "wallet payment"),
    ("neft", "NEFT, RTGS or something else", 0, 0, ""),
]
TAT = dict(perDay=100, start="2019-10-15", now="2026-12-24", wait=30, window=90, kinds={k[0]: [k[2], k[3], k[4]] for k in KINDS})


def tools(ui):
    fld, sel, datef, fs, opt, t = ui.fld, ui.sel, ui.date, ui.fs, ui.opt, ui.tool
    priv = lambda h: re.sub(r"<input\b", "<input data-nosave data-noshare", h)
    form = (
        fs("The payment",
           sel("kind", "What failed?", [(k[0], k[1]) for k in KINDS], pick="upi")
           + datef("paid", "Date of the payment", "The day your account was debited")
           + datef("back", "Date the money came back", "Or the day it reached the other person. Blank: not yet")
           + fld("amt", "Amount", "Only for the letter. It does not change the compensation", ""))
        + opt("If you have already complained",
              datef("cd", "Date you complained to the bank", "To see when you can go to the RBI Ombudsman")
              + fld("got", "Compensation already paid to you", "", "0"))
        + opt("Details for your letter",
              priv(fld("bank", "Bank or app", "", "", kind="text") + fld("ref", "Transaction number", "UTR or reference number", "", kind="text")
                   + fld("me", "Your name", "", "", kind="text"))
              + '<p class="small">These three stay on this page only. They are not saved.</p>')
    )
    tab = ui.table(["What failed", "Money due back by"], [
        [k[1], "Next day" if k[2] == 1 else f"{k[2]} days after"] for k in KINDS if k[2]])
    return [dict(
        slug=SLUG, group="money", order=50,
        name="Failed UPI or ATM payment compensation calculator",
        blurb="Money debited but the payment failed? See when it must come back and the ₹100 a day due after that, with a letter to send.",
        desc="Money cut but UPI, ATM or card payment failed? See the day it must come back, the ₹100 a day due to you after that, and a "
             "complaint you can copy.",
        keywords=["failed transaction", "upi failed money debited", "atm cash not dispensed", "money debited not credited", "100 rupees per day compensation",
                  "tat rbi", "imps failed", "upi refund kab aayega", "atm se paisa nahi nikla", "paisa kat gaya"],
        h1="Payment failed but money was cut?",
        lede="RBI sets a day by which the money must come back, and ₹100 for each day after it. Enter what failed and when. You see the day, the "
             "amount due so far, and a complaint you can copy.",
        form=form, script="t/failed-txn.js", scripts=("t/eq-common.js",), data=TAT, layout="stack",
        css=".fx-m{width:100%;font:inherit;min-height:15em}",
        example={"kind": "upim", "paid": "2026-12-10", "back": "2026-12-20", "amt": "2000"},
        empty="Enter the date of the payment that failed.",
        out_title="What is due to you",
        small="Information, not advice. Not connected with the RBI, NPCI or any bank. Your bank’s records decide the dates.",
        next=[("upi-wrong-transfer-help", "Sent money to the wrong person? What to do", "en"),  # round-95
              ("cheque-credit-time-checker", "Cheque put in but not credited? When it should come", "en"),  # round-95
              ("household-budget-planner", "Money stuck this month? Rework your budget"),
              ("tax-message-scam-checker", "Got a message offering a refund? Check it first"),
              ("unclaimed-money-checklist", "Look for other money lying unclaimed"),
              ("autopay-mandate-checker", "Autopay took money without an OTP? Check it", "en"),  # round-91
              ("atm-and-balance-charge-checker", "Bank cut ATM or low balance charges? Check them", "en"),  # round-91
              ("bank-complaint-escalation", "Bank not replying? When to go to the RBI Ombudsman", "en"),  # round-89 bank-complaint-escalation
              ("loan-penal-charge-checker", "EMI got late and a penalty was added? Check it", "en"),  # round-89 loan-penal-charge-checker
              ("loan-closure-document-delay", "Loan paid but papers not returned? What is due"),  # round-89
              ("credit-report-error-compensation", "Wrong entry in your credit report? What is due")],  # round-89
        assume="Every day of the calendar is counted, holidays included, because RBI counts from the calendar date of the payment. Both sides are in "
               "India. The payment failed through no fault of yours.",
        sections=[
            ("When the money must come back", tab + "<p>After that day, ₹100 is due for each day of delay. It is the same for a ₹50 payment and a "
             "₹50,000 one. The bank must pay it on its own, without waiting for you to ask.</p>"),
            ("A worked example", "<p>You pay a shop ₹2,000 by UPI on 10 December. Your account is debited but the shop gets no confirmation. The money comes back on 20 December.</p>"
             + ui.table(["Step", "Result"], [["Due back: 10 December + 5 days", "15 December"], ["Came back", "20 December"],
                                             ["Days late", "5"], ["Compensation: 5 × ₹100", "<b>₹500</b>"]])),
            ("What to do", ui.steps([
                ("Save the proof", "Keep the SMS, the app screen or ATM slip, and the transaction number."),
                ("Complain to your bank or app", "Use the app’s help or dispute option, or write to the bank. Keep the complaint number and its date."),
                ("Go to the RBI Ombudsman if that fails", "You can do this free of cost if the bank has not replied in 30 days, or if its answer does not satisfy you. "
                 "Do it within 90 days after that. Some payments may have a longer time set for the bank’s reply. The portal is cms.rbi.org.in and the helpline is 14448."),
            ])),
            ("What this does not cover", ui.bullets([
                "<b>Fraud or a wrong account number.</b> A payment that went through as you entered it is not a failed one. Report fraud to your bank at once.",
                "<b>A refund from a seller.</b> If the payment succeeded and you returned the goods, the seller’s refund terms apply.",
                "<b>NEFT and RTGS.</b> They are not in this RBI table. We have not checked their rules, so ask your bank.",
                "<b>Payments to or from another country.</b>",
                "<b>A wallet used through UPI or a card network.</b> Choose the UPI or card line instead.",
            ])),
            ("Questions", ui.faq([
                ("Who gets the ₹100 a day?", "For an ATM, the account holder. For a transfer, RBI’s rule names the person who should have received the money when their credit is late, "
                 "and the sender when the sender’s bank was slow to start. If yours is a transfer, ask the bank whose account it will credit."),
                ("Do Sundays and bank holidays count?", "The rule counts from the calendar date and mentions no holidays, so this page counts every day. Your bank may see it differently."),
                ("Has the rule changed?", "RBI put it into new Directions on 24 December 2026. The days and the ₹100 are the same as in its circular of 20 September 2019, which they replace."),
                ("Someone called to help with my refund. Is it real?", f"Be careful. You never need to share a PIN or OTP, or approve a payment, to get money back. See the {t('tax-message-scam-checker', 'scam message checker')}."),
            ])),
        ],
        sources=[("RBI: Digital Payments – Customer Protection Directions, 2026 (24 December 2026), paragraph 4 and Table 1", RULE),
                 ("RBI: circular of 20 September 2019 on turn around time, for earlier payments", OLD),
                 ("RBI: questions on the Integrated Ombudsman Scheme, 2026 (PDF), questions 9 and 17", OMB)],
        verified=VERIFIED, who=["salaried", "biz", "senior"],
    )]
