"""Online fraud: will the bank give the money back? (round 85 D16, English only). Script: static/t/fraud-refund.js. Tests: tests/fraud_refund.json.

Read on www.rbi.org.in on 27 December 2026:
  OLD, transactions before 1 January 2027. Commercial Banks - Responsible Business Conduct Directions, 2025, as updated on 1 October 2026
  (BS_ViewMasDirections.aspx?id=13140), paragraphs 64 to 76, the same rule as the circular of 6 July 2017 (NotificationUser.aspx?Id=11040):
    67 zero liability for bank fault "irrespective of whether the transaction is reported", or for a third party breach told to the bank
       "within three working days of receiving the communication from the bank"; 68(1) customer negligence: "the customer will bear the entire
       loss until she / he reports"; 68(2) and Table 1: four to seven working days, "the per transaction liability of the customer shall be
       limited to the transaction value or the amount mentioned in Table 1, whichever is lower" (5,000 / 10,000 / 25,000); 69 beyond seven
       days, the bank's policy; 71 counted "as per the working schedule of the home branch of the customer excluding the date of receiving the
       communication"; 72 shadow credit "within 10 working days"; 73 "not exceeding 90 days"; 75 burden of proof on the bank.
  NEW, "electronic banking transactions undertaken by customers of a bank on or after January 1, 2027". Third Amendment Directions, 2026,
  RBI/2026-27/167, 24 June 2026 (NotificationUser.aspx?Id=13543), inserting paragraphs 76A to 76V:
    4(15A) a fraudulent transaction is one "executed by a third-party using the credentials obtained from the customer through fraudulent means
       or executed by the customer by granting approval under coercion or duress", or an unauthorised one; 76G and 76J name the "National Cyber
       Crime Reporting Portal or National Cyber Crime Helpline (1930)"; 76K burden on the bank; 76L bank fault; 76M third-party breach "within
       five calendar days from the date of its occurrence", later the bank's policy; 76N negligence, the customer's loss "until he / she
       reports"; 76O later loss is the bank's; 76Q 45 calendar days, 60 if cross-border; 76R card shadow reversal within five calendar days;
       76T(1) loss "up to 50,000", "85 per cent of the net loss amount ... or 25,000, whichever is less, once during her / his lifetime", both
       reports "within five calendar days from its occurrence", individuals and sole proprietors; 76U for fraud "up to one year from the
       effective date". The sister texts for small finance, payments, local area, regional rural, urban and rural co-operative banks
       (Ids 13544 to 13549) carry the same day counts and amounts; payments banks have no card reversal rule.
  Bank holidays on second and fourth Saturdays: RBI press release of 28 August 2015 (prid=34844).
  Ombudsman: RBI FAQ on the Integrated Ombudsman Scheme, 2026 (FAQDisplay.aspx?Id=153): after 30 days or the time RBI sets, whichever is
  higher; within 90 days from then or from the last reply; https://cms.rbi.org.in.
  1930 and cybercrime.gov.in: also PIB release 2295889 (August 2026).
Not read: the old rule for co-operative banks, the rules for non-bank wallets and card companies, any bank's own policy."""

SLUG = "online-fraud-money-back-checker"
VERIFIED = "2026-12-27"

# ---- RBI figures, each with its paragraph in the docstring. VERIFY.md has the row.
RBI = dict(
    newFrom="2027-01-01", compEnd="2027-12-31",                                   # commencement 3(2); 76U
    report=5, compLoss=50000, compPct=85, compMax=25000, cardCredit=5,            # 76M, 76T(1), 76R
    reply=45, replyAbroad=60,                                                     # 76Q
    oldFree=3, oldCap=7, oldCredit=10, oldReply=90, ombud=90,                     # 67, 68, 72, 73; Ombudsman FAQ
    caps={"bsbd": 5000, "sb": 10000, "c1": 10000, "ca1": 10000, "c2": 25000, "ca2": 25000},  # Table 1
)

NEW = ("Reserve Bank of India: Commercial Banks – Responsible Business Conduct, Third Amendment Directions, 2026 (RBI/2026-27/167, 24 June 2026)",
       "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13543&Mode=0")
OLD = ("Reserve Bank of India: Commercial Banks – Responsible Business Conduct Directions, 2025, updated on 1 October 2026, paragraphs 64 to 76",
       "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13140")
OMB = ("Reserve Bank of India: questions on the Integrated Ombudsman Scheme, 2026", "https://www.rbi.org.in/Scripts/FAQDisplay.aspx?Id=153")
PIB = ("Press Information Bureau: report cyber fraud on helpline 1930 or cybercrime.gov.in", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2295889")

CSS = (".fr-now{border:2px solid var(--red);padding:12px 14px;margin:0 0 16px;color:var(--ink)}.fr-now ol{margin:6px 0;padding-inline-start:22px}"
       ".fr-now li{margin:6px 0}.fr-now p{margin:0}"
       ".fr-s{border:1px solid var(--rule);padding:14px;margin:12px 0;background:var(--paper);color:var(--ink);white-space:pre-wrap;"
       "overflow-wrap:anywhere;text-align:start}"
       "@media screen{:root[data-skin=editorial] .out .fr-s{--ink:var(--e-ink);--rule:var(--e-ink);background:var(--e-face);color:var(--e-ink)}}"
       ".tt.fr-t th,.tt.fr-t td{text-align:start;white-space:normal}"
       ".fr-l{margin:6px 0 0;padding-inline-start:20px}.fr-l li{margin:4px 0}")

NOW = ('<div class="fr-now"><p><b>Just happened? Do these three things first</b></p><ol>'
       "<li><b>Call your bank.</b> Use the number printed on your card or in the bank’s own app, never one from a search or a message. Ask it to block "
       "further payments.</li>"
       '<li><b>Call <a href="tel:1930">1930</a></b>, the National Cyber Crime Helpline.</li>'
       '<li><b>Report it at <a href="https://cybercrime.gov.in/" rel="noopener">cybercrime.gov.in</a></b>, the national portal, and save the complaint number.</li></ol>'
       "<p>This page never asks for an account or card number, OTP, PIN or password. Do not type one here, or tell one to anyone who calls.</p></div>")


def tools(ui):
    fs, fld, sel, seg, date = ui.fs, ui.fld, ui.sel, ui.seg, ui.date
    R, inr = RBI, lambda n: "₹" + (f"{n:,}" if n < 100000 else str(n))
    form = (NOW
            + fs("What happened",
                 date("td", "Date the money was taken")
                 + fld("amt", "Amount taken", "Before you told the bank", "40,000")
                 + sel("how", "How did it happen?", [("none", "Money just went. I shared nothing"), ("cred", "I shared an OTP, PIN or details, or opened a link or app"),
                                                     ("duress", "I approved it under threat or pressure"), ("paid", "I paid it myself, then found it was a scam"),
                                                     ("bank", "The bank was at fault")])
                 + sel("ch", "How was it paid?", [("upi", "UPI"), ("card", "Card"), ("net", "Net or mobile banking"), ("atm", "Cash machine"), ("oth", "Other")]))
            + fs("What you have done so far",
                 date("rd", "Date you told the bank", "Leave blank if not yet")
                 + date("cd", "Date you told 1930 or the portal", "Leave blank if not yet")
                 + fld("rec", "Money already back with you", "If any"))
            + ui.opt("More details",
                     fld("aft", "Taken after you told the bank", "If any more went")
                     + sel("acct", "Which account or card?", [("sb", "Savings account or wallet from a bank"), ("bsbd", "Basic savings account (no minimum balance)"),
                                                              ("c1", "Credit card, limit up to ₹5 lakh"), ("c2", "Credit card, limit above ₹5 lakh"),
                                                              ("ca1", "Current account: small business, or individual up to ₹25 lakh"), ("ca2", "Any other current account")])
                     + date("ad", "Date of the bank’s message about it", "Used for payments before 2027")
                     + ui.fld("hol", "Other bank holidays in between", "Not Sundays, or second and fourth Saturdays", "0").replace('<input type="text"', '<input type="text" data-nowords', 1)
                     + seg("abroad", "Did the money go abroad?", [("no", "No"), ("yes", "Yes")])
                     + seg("who", "Whose money was it?", [("ind", "A person’s or sole owner’s"), ("co", "A company’s or firm’s")])
                     + seg("prev", "Had this small-loss payment before?", [("no", "No"), ("yes", "Yes")])))
    return [dict(
        slug=SLUG, group="money", order=48, who=["salaried", "biz", "senior"],
        name="Online fraud: will the bank pay me back?",
        title="Online fraud: will the bank refund me?",
        blurb="Money taken by fraud? See what to do first, what the bank may have to return, the dates that matter and a draft complaint.",
        keywords=["online fraud refund", "upi fraud money back", "money cut by fraud", "bank fraud complaint", "1930", "cyber crime complaint", "otp fraud refund",
                  "unauthorised transaction", "zero liability", "rbi fraud compensation 25000", "digital arrest", "account se paise kat gaye"],
        h1="Money taken by online fraud: will the bank return it?",
        desc="Money taken by online fraud? See who to call first, what the bank may have to return under RBI rules old and new, key dates, and a draft complaint.",
        lede="First stop the loss: call your bank and 1930. Then enter the date, the amount and how it happened, to see what the Reserve Bank’s rules say the "
             "bank should return. The rules change for payments from 1 January 2027, and this page picks the right one.",
        form=form, script="t/fraud-refund.js", scripts=["t/eq-common.js"], css=CSS, data=RBI,
        example={"td": "2027-01-04", "amt": "40000", "how": "cred", "ch": "upi", "rd": "2027-01-05", "cd": "2027-01-05", "rec": "15000"},
        empty="Enter the date the money was taken, and how much.",
        out_title="What the rules say",
        next=[("bank-debit-hold-helper", "Your own account frozen? What to do", "en"),  # round-99
              ("upi-wrong-transfer-help", "Sent money to the wrong person? What to do", "en"),  # round-95
              ("failed-transaction-compensation-calculator", "Payment failed but money was cut? What you are owed", "en"),
              ("tax-message-scam-checker", "Got a suspicious message? Check it", "en"),
              ("strange-entry-on-my-pan", "Someone used your PAN? What to do", "en"),
              ("bank-debit-decoder", "A debit you can’t place? Find the likely reason", "en"),  # round-92
              ("cheque-bounce-timeline", "Given a cheque that bounced? The dates", "en"),
              ("autopay-mandate-checker", "Autopay took money without an OTP? Check it", "en"),  # round-91
              ("atm-and-balance-charge-checker", "Bank cut ATM or low balance charges? Check them", "en"),  # round-91
              ("bank-mis-selling-refund", "Insurance forced on you with a loan? Check for a refund", "en"),  # round-93
              ("bank-complaint-escalation", "Bank said no, or no reply? When to go to the RBI Ombudsman", "en"),  # round-89 bank-complaint-escalation
              ("credit-report-error-compensation", "A loan you never took in your credit report? Get it fixed", "en"),  # round-89
              ("kyc-update-due-checker", "A message about KYC? See if yours is really due", "en")],  # round-91 kyc-update-due-checker
        assume="Counts leave out the first day. The bank decides which kind of case yours is, so treat the amount as what the rule points to, not a promise.",
        small="Information, not advice. Not the Reserve Bank, a bank or the police. For a large loss, see a lawyer as well.",
        sections=[
            ("A worked example", f"<p>On 4 January 2027 Ravi tells a caller his OTP and loses ₹40,000. Next day he tells his bank and 1930. The bank gets ₹15,000 back "
             f"for him, so ₹25,000 is still lost. The small-loss payment is {R['compPct']}% of that: <b>₹21,250</b>. In all he has ₹36,250 back and has lost ₹3,750.</p>"),
            ("Payments from 1 January 2027", ui.table(["What happened", "Who bears the loss"], [
                ["The bank was at fault", "The bank, whether or not you reported it"],
                ["Neither you nor the bank was at fault", f"The bank, if you tell it within {R['report']} calendar days. After that, its own policy decides"],
                ["You shared a code or were careless", "You, until you tell the bank. After that, the bank"],
                [f"Same, and the loss is up to {inr(R['compLoss'])}", f"You may get {R['compPct']}% of what is still lost, up to {inr(R['compMax'])}, once in your life. "
                 f"Tell both the bank and 1930 or the portal within {R['report']} calendar days. For fraud up to one year from the start date"],
            ], "fr-t")),
            ("Payments before 1 January 2027", ui.table(["When you told the bank", "Your share, if nobody at your side or the bank was at fault"], [
                [f"Within {R['oldFree']} working days of its message", "Nothing"],
                ["In 4 to 7 working days", f"Up to {inr(R['caps']['bsbd'])} for a basic savings account, {inr(R['caps']['sb'])} for most others, {inr(R['caps']['c2'])} for larger credit cards and current accounts"],
                ["Later", "As the bank’s own policy says"],
            ], "fr-t") + "<p>If you shared a code, the loss was yours until you told the bank. There was no small-loss payment.</p>"),
            ("If the bank says no", ui.bullets([
                "Ask for its reasons and proof in writing. The rules put the burden of proof on the bank.",
                f"It must answer within {R['reply']} days, or {R['replyAbroad']} if the money went abroad. For payments before 2027 the limit is {R['oldReply']} days.",
                f'No answer, or a bad one? Complain free to the RBI Ombudsman at <a href="https://cms.rbi.org.in" rel="noopener">cms.rbi.org.in</a>, within {R["ombud"]} days '
                "of that date or of the bank’s last reply.",
            ])),
            ("Questions", ui.faq([
                ("I paid a fake shop or investment site myself. Am I covered?", "It is not clear. The new rule speaks of payments made by others with your details, or approved under pressure. Report it anyway, and ask the bank to say in writing how it treats your case."),
                ("Does this cover every bank?", "The new rule was issued for commercial, small finance, payments, regional rural and co-operative banks alike. The old rule here is the one for commercial banks. We have not checked the old one for co-operative banks, or the rules for wallets and cards from companies that are not banks."),
                ("Someone offers to recover my money for a fee.", "Be very careful. This is often a second fraud. Reporting to the bank, 1930 and the portal does not need an agent."),
                ("Is anything I type sent or saved?", "Nothing is sent. Your entries stay in this browser until you press Start again."),
            ])),
        ],
        sources=[NEW, OLD, OMB, PIB], verified=VERIFIED,
    )]
