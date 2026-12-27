"""Credit card not closed: the seven working days and ₹500 a day (round 89 E21, English only). Script: static/t/card-closure.js, after
static/t/eq-common.js (TB.eq dates). Tests: tests/card_closure.json.

Read on www.rbi.org.in on 27 December 2026. Now: Credit Cards ... Issuance and Conduct Directions, 2025, all of 28 November 2025, paragraph 19 in
each: commercial banks (BS_ViewMasDirections.aspx?id=13155, updated on 1 October 2026), small finance banks (13123, same), regional rural banks
(13052), urban co-operative banks (13027), NBFCs (12956):
  19 "Any request for closure of a credit card shall be honoured within seven working days by the credit card-issuer, subject to payment of all
     dues by the cardholder." "Failure ... shall result in a penalty of ₹500 per calendar day of delay payable to the cardholder, till the closure of
     the account provided there is no outstanding in the account." "The card-issuer shall not insist on sending a closure request through post".
  19, Explanation: the issuer gives the dues "without waiting for completion of the billing cycle"; "the prescribed timeline of seven working days
     shall be calculated after excluding the number of days taken by the cardholder to clear the outstanding dues."
  20 a card unused for over a year; 21 any credit balance goes to the cardholder's bank account.
Before: Master Direction of 21 April 2022 (id=12300), effective 1 July 2022, paragraph 8(a), the same words; its RBI question 16: blocking a card is
not closing it. Neither text defines "working day": this page leaves out Sundays and the second and fourth Saturdays (RBI press release of
28 August 2015, read for tools/fraud_refund.py), and asks for other holidays."""

from tools.bank_complaint import OMB

SLUG = "credit-card-closure-compensation"
VERIFIED = "2026-12-27"

# ---- RBI figures, paragraph 19. VERIFY.md has the row.
CARD = dict(perDay=500, work=7, start="2022-07-01", now="2025-11-28", wait=OMB["wait"], window=OMB["window"])

MD = "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id="
SOURCES = [("Reserve Bank of India: Commercial Banks – Credit Cards and Debit Cards: Issuance and Conduct Directions, 2025, updated on 1 October 2026, paragraphs 19 to 21", MD + "13155"),
           ("Reserve Bank of India: the same rule for card companies that are not banks (NBFCs), paragraph 19", MD + "12956"),
           ("Reserve Bank of India: Master Direction on credit cards of 21 April 2022, for requests before 28 November 2025, paragraph 8", MD + "12300"),
           ("Reserve Bank of India: questions on the Integrated Ombudsman Scheme, 2026 (PDF)", "https://www.rbi.org.in/commonman/Upload/English/FAQs/PDFs/RBIOS01072026.pdf")]


def tools(ui):
    fs, fld, date, seg, t = ui.fs, ui.fld, ui.date, ui.seg, ui.tool
    form = (
        fs("Your request",
           date("rq", "Date you asked to close the card", "By app, email, phone or any other way")
           + seg("du", "Did you owe anything on it that day?", [("no", "No"), ("yes", "Yes")])
           + '<div id="cc-owed" hidden>' + date("pd", "Date you paid it all", "Leave blank if some is still unpaid")
           + date("told", "Date they told you the amount due", "If they took time to tell you. Else leave blank") + "</div>"
           + date("cl", "Date the card was closed", "Leave blank if it is still open"))
        + ui.opt("More details",
                 fld("hol", "Bank holidays in the first days", "Not Sundays, or second and fourth Saturdays", "0").replace('<input type="text"', '<input type="text" data-nowords', 1)
                 + fld("got", "Money already paid to you for the delay", "", "0")
                 + date("cp", "Date you complained about the delay", "To see when you can go to the RBI Ombudsman")))
    return [dict(
        slug=SLUG, group="money", order=52, who=["salaried", "biz", "senior"],
        name="Credit card not closed: compensation calculator",
        title="Credit card not closed? Money due to you",
        blurb="Asked to close your credit card and it is still open? See the last day they had, the ₹500 a day due after it, and a letter to send.",
        desc="Bank not closing your credit card? Count the seven working days, see the ₹500 a day due to you for the delay, and copy a letter to send.",
        keywords=["credit card not closed", "bank not closing my credit card", "credit card closure request", "500 per day credit card closure", "cancel credit card",
                  "credit card band kaise kare", "close credit card rbi rule", "credit card closure penalty", "7 working days credit card"],
        h1="Bank not closing your credit card?",
        lede="Once you ask and owe nothing, the card must be closed in seven working days. After that, ₹500 is due to you for each day of delay. Enter your dates to see "
             "the amount, and a letter you can copy.",
        form=form, script="t/card-closure.js", scripts=("t/eq-common.js",), data=CARD, layout="stack", css=".cc-m{width:100%;font:inherit;min-height:16em}",
        example={"rq": "2026-12-01", "du": "no", "cl": "2026-12-19"},
        empty="Enter the date you asked to close the card.",
        out_title="What is due to you",
        next=[("bank-complaint-escalation", "No answer from the bank? When to go to the RBI Ombudsman", "en"),
              ("credit-card-minimum-due-calculator", "Still owe on the card? See how to clear it", "en"),
              ("failed-transaction-compensation-calculator", "A payment failed but money was cut? What you are owed", "en")],
        assume="Working days leave out Sundays and the second and fourth Saturdays, and any holidays you add. RBI’s rule does not define a working day, so the bank may count a day or two "
               "differently. The delay itself is counted in calendar days.",
        small="Information, not advice. Not connected with the RBI or any bank. The card company’s records decide the dates.",
        sections=[
            ("A worked example", "<p>Asha owes nothing. She asks on Tuesday, 1 December 2026. Her card is closed on 19 December.</p>"
             + ui.table(["Step", "Result"], [["Seven working days: 2, 3, 4, 5, 7, 8 and 9 December", "Last day: 9 December"], ["Closed", "19 December"], ["Days late", "10"],
                                             ["10 × ₹500", "<b>₹5,000</b>"]])),
            ("If you owed something", "<p>They must tell you the amount when you ask, without waiting for the next bill. The days you take to pay it are not counted against them. "
             "The clock runs again once it is all paid. No ₹500 is due for a day when something is still owed.</p>"),
            ("How to ask", ui.bullets([
                "Use the helpline, email, website link, net banking or app. They can’t insist on a letter by post.",
                "Ask for the exact amount due, and pay all of it. Look for late fees and small charges.",
                "Move any automatic payments to another card.",
                "Save the request number and date.",
                "They must tell you at once when it is closed. Any extra money on the card goes to your bank account.",
                "Later, check that your credit report shows it as closed.",
            ])),
            ("Questions", ui.faq([
                ("The card is blocked. Is that the same as closed?", "No. RBI has said that blocking only stops payments for now. The account stays open until it is closed."),
                ("Which companies does this cover?", "We read the same rule for commercial, small finance, regional rural and urban co-operative banks, and for card companies that are not banks. It is for credit cards, not debit cards."),
                ("A small charge came up after I asked. Does it stop the ₹500?", "It may. The rule pays only when nothing is outstanding. If you think the charge is wrong, dispute it in writing at once."),
                ("They say no, or do not reply.", "Complain in writing. Then you may go to the RBI Ombudsman, free. See " + t("bank-complaint-escalation", "when you can go, and the last date") + "."),
                ("Is anything I type sent?", "No. This page never asks for your card number. Your entries stay in this browser until you press Start again."),
            ])),
        ],
        sources=SOURCES, verified=VERIFIED,
    )]
