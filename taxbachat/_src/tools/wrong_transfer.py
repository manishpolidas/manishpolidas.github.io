"""Sent money to the wrong person: what to do, in order (round 95 F17, English only). Script: static/t/wrong-transfer.js. Tests: tests/wrong_transfer.json.
Promises nothing: no official text read here makes a bank take back a payment that went through as the sender entered it.

Read on 27 and 28 December 2026:
  RBI Digital Payments - Customer Protection Directions, 2026, 24 December 2026 (NotificationUser.aspx?Id=13807), for "payment system providers and system participants
    (banks and non-banks)": 3.2 a failed transaction is one "not ... fully completed due to any reason not attributable to the customer", and "shall also include the credits which
    could not be effected to the beneficiary account on account of lack of full information or lack of proper information"; so a number or ID nobody holds goes to the
    failed payment page, a completed payment to the wrong person does not. 5.4(a), (c) the online dispute system is for failed transactions; RBI "may extend" it. 5.5(b) UPI apps
    "shall also provide customers with a facility to lodge disputes and grievances through the same mobile app"; 5.5(d) a reference number.
  RBI FAQ on NEFT, 20 November 2026 (FAQView.aspx?Id=60): 18 "Credit to beneficiary account is released solely based on account number. It is the responsibility of
    remitting customer to write correct account number."; 20 free name look-up "helps to prevent fraud and wrong-account routing".
  Indian Contract Act, 1872, section 72 (indiacode.gov.in/handle/123456789/531446): "A person to whom money has been paid, or anything delivered, by mistake or under
    coercion, must repay or return it."
  Ombudsman: FAQ on the Integrated Ombudsman Scheme, 2026 (FAQDisplay.aspx?Id=153): 30 days or a longer set time, then 90 days.
  1930 and cybercrime.gov.in: as on online-fraud-money-back-checker (RBI Id=13543, PIB 2295889).
Not read: NPCI's site (blocked here), so no UPI rule on taking back a wrong payment, NPCI's complaint form or helpline is stated; time limits for a court claim."""

SLUG = "upi-wrong-transfer-help"
VERIFIED = "2026-12-28"
RULE = dict(wait=30, window=90)   # Ombudsman FAQ. VERIFY.md has the row.

DP = ("Reserve Bank of India: Digital Payments – Customer Protection Directions, 2026 (24 December 2026), paragraphs 3.2 and 5", "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13807&Mode=0")
NEFT = ("Reserve Bank of India: questions on NEFT, 20 November 2026, questions 18 and 20", "https://www.rbi.org.in/Scripts/FAQView.aspx?Id=60")
ICA = ("Indian Contract Act, 1872 (India Code): section 72, money paid by mistake", "https://indiacode.gov.in/handle/123456789/531446")
OMB = ("Reserve Bank of India: questions on the Integrated Ombudsman Scheme, 2026", "https://www.rbi.org.in/Scripts/FAQDisplay.aspx?Id=153")
PIB = ("Press Information Bureau: report cyber fraud on helpline 1930 or cybercrime.gov.in", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2295889")

CSS = (".wt-m{width:100%;font:inherit;min-height:13em}.wt-m.wt-s{min-height:7em}.tt.wt-t th,.tt.wt-t td{text-align:start;white-space:normal}"
       ".wt-l{margin:6px 0 0;padding-inline-start:22px}.wt-l li{margin:5px 0}"
       ".wt-n{border:1px solid var(--rule);padding:10px 14px;margin:0 0 16px;color:var(--ink)}")


def tools(ui):
    fs, fld, sel, date, t = ui.fs, ui.fld, ui.sel, ui.date, ui.tool
    form = ('<p class="wt-n"><b>This page never asks for a UPI ID, account number or PIN.</b> Do not type one here, or tell one to anyone who offers to get your money back.</p>'
            + fs("What happened",
                 sel("what", "Which is closest?", [("wrong", "I sent it to the wrong person by mistake"), ("extra", "Right person, but I sent too much or paid twice"),
                                                   ("fail", "Money was cut, but nobody got it"), ("trick", "Someone tricked or pushed me into paying"), ("notme", "I did not make this payment")])
                 + date("pd", "Date you paid")
                 + fld("amt", "Amount sent by mistake", "Too much? Enter only the extra", "")
                 + sel("how", "How did you pay?", [("upi", "UPI"), ("imps", "IMPS"), ("neft", "NEFT or RTGS"), ("oth", "Wallet or other")])
                 + sel("know", "Do you know who got it?", [("no", "No"), ("yes", "Yes, I can contact them"), ("shop", "A shop or company")]))
            + fs("What you have done so far",
                 sel("st", "Have you told your bank or app?", [("not", "Not yet"), ("none", "Yes, no answer yet"), ("said", "Yes, it said it cannot help")])
                 + '<div id="wt-td">' + date("td", "Date you told them") + "</div>"
                 + fld("back", "Money already returned", "If any", "0")))
    return [dict(
        slug=SLUG, group="money", order=48, who=["salaried", "biz", "senior"],
        name="Sent money to the wrong person?",
        title="Sent money to a wrong UPI ID? What to do",
        blurb="Paid the wrong UPI ID or account by mistake? See what to do in order, with a message and a complaint you can copy.",
        keywords=["sent money to wrong upi id", "wrong upi transfer", "wrong account transfer", "money sent to wrong person", "upi wrong payment refund", "money transferred to wrong account number",
                  "paid twice by upi", "reverse upi payment", "galat upi pe paisa bhej diya", "galat account me paisa chala gaya"],
        h1="Sent money to the wrong person by UPI or bank?",
        desc="Sent money to the wrong UPI ID or account? See what to do first, what the law says, and copy a message and a bank complaint. No false promise of a refund.",
        lede="Act today: the sooner you ask, the better the chance the money is still there. Nobody can promise you will get it back. This page gives the steps in order and the words to use.",
        form=form, script="t/wrong-transfer.js", scripts=["t/eq-common.js"], css=CSS, data=RULE,
        example={"what": "wrong", "pd": "2026-12-20", "amt": "5000", "how": "upi", "know": "no", "st": "not"},
        empty="Enter the date you paid.",
        out_title="What to do now",
        next=[("failed-transaction-compensation-calculator", "Money cut but nobody got it? What you are owed", "en"),
              ("online-fraud-money-back-checker", "Tricked into paying? See what the bank may return", "en"),
              ("bank-complaint-escalation", "Bank not helping? When to go to the RBI Ombudsman", "en"),
              ("tax-message-scam-checker", "Got a message offering a refund? Check it first", "en"),
              ("cheque-credit-time-checker", "Cheque put in but not credited? When it should come", "en")],
        assume="The payment went through just as you entered it. Whether it comes back depends on the person who got it, the banks and, at the end, a court.",
        small="Information, not advice. Not connected with the RBI, NPCI or any bank or app. For a large sum, see a lawyer early.",
        sections=[
            ("Mistake, failed payment or fraud?", ui.table(["What happened", "Where to go"], [
                ["You chose or typed the wrong person, and they got it", "This page"],
                ["Your money was cut, but it reached nobody. This includes an ID or number that nobody has", t("failed-transaction-compensation-calculator", "Failed payment") + ": the bank has a set day to return it"],
                ["Someone lied, scared or pushed you into paying, or paid without you", "Call 1930 and your bank now, then see " + t("online-fraud-money-back-checker", "online fraud")],
            ], "wt-t") + "<p>Tell the bank the truth about which it was. Calling a mistake a fraud can slow you down and harm someone who did nothing wrong.</p>"),
            ("A worked example", "<p>On 20 December Ravi means to pay his brother ₹5,000 by UPI and picks another person with the same name. He raises it in the app that evening and gives his bank a written "
             "complaint on 21 December. The bank asks the other bank to contact the person, who sends back ₹3,000. <b>₹2,000 is still out.</b> If his bank has not answered by 20 January, he can "
             "go to the RBI Ombudsman from 21 January. That still does not mean he will get the ₹2,000.</p>"),
            ("What the law and the rules say", ui.bullets([
                "<b>The person should return it.</b> The Indian Contract Act says a person paid by mistake “must repay or return it” (section 72). If they refuse, it may take a lawyer or a court.",
                "<b>We found no RBI rule that makes the bank take it back.</b> RBI’s ₹100 a day for delay is for failed payments, not for one that went through.",
                "<b>For NEFT</b>, RBI says the money goes by the account number alone, and getting the number right is the sender’s job.",
                "<b>UPI apps must let you raise a dispute</b> in the app about a failed payment. Many help pages take other problems too, so use the same place.",
                "We could not open the website of NPCI, which runs UPI. It may have a complaint form of its own. Your app or bank can tell you.",
            ])),
            ("Next time", ui.bullets([
                "Read the name on the screen before you enter your PIN. If it is not the person you mean, stop.",
                "For NEFT, banks offer a free check of the account holder’s name before you pay.",
                "For a new person, send ₹1 first and ask if it came.",
            ])),
            ("Questions", ui.faq([
                ("Can my bank pull the money back?", "Do not count on it. Ask the bank to contact the other bank and request a return, and to give you its answer in writing."),
                ("The bank will not tell me who got it.", "It may refuse to share another person’s details. Ask it to pass on your message instead."),
                ("Someone sent me money by mistake. What should I do?", "Do not spend it. Be careful if a stranger calls and asks you to send it somewhere, as this can be a trick. Ask your own bank to help return it to the account it came from."),
                ("A company says it can recover it for a fee.", "Be very careful. You never need to share a PIN or an OTP, or approve a payment, to get money back."),
                ("Can I go to the RBI Ombudsman?", f"Yes, if your bank has not answered in {RULE['wait']} days or its answer does not satisfy you. It looks at how the bank acted. If the bank did nothing wrong, the complaint may not succeed."),
            ])),
        ],
        sources=[DP, NEFT, ICA, OMB, PIB], verified=VERIFIED,
    )]
