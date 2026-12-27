"""Two bank-rights pages (round 91, English only): autopay taken without an OTP or notice (E36, static/t/autopay-check.js,
tests/autopay_mandate.json) and ATM and minimum balance charges (E40, static/t/atm-charge.js, tests/atm_charge.json).

Read on www.rbi.org.in on 27 December 2026.
AUTOPAY. Digital Payments - E-mandate Framework, 2026, RBI/DPSS/2026-27/396, 21 April 2026, "effective immediately"
  (BS_ViewMasDirections.aspx?id=13374): 2 "recurring transactions, domestic or cross-border, using cards / PPI / UPI"; 4(b) "withdraw the
  e-mandate at any point of time"; 4(c) variable amounts: "specify the maximum value"; 4(e) withdrawal needs AFA; 5(a) "The first
  transaction under an e-mandate shall require AFA validation", may be combined with registration; 5(b) not subject to other customer
  limits; 6(a) notice "at least 24 hours prior to the actual charge / debit"; 6(b) merchant, amount, date / time, reference, reason;
  6(c) opt-out of "any particular transaction or the e-mandate"; 6(d) no notice for FASTag and NCMC top-ups; 8(a) "without AFA up to
  15,000/- per transaction"; 8(b) insurance premiums, mutual funds, card bills "up to 1,00,000/-"; 9(b) limited-liability rules apply;
  10(a) "No charges shall be levied to the customer". It names no compensation.
  Earlier circulars it repeals: 15,000 from 16 June 2022 (NotificationUser.aspx?Id=12341); 1,00,000 for the three from 12 December 2023
  (12570); FASTag and NCMC from 22 August 2024 (12722); 21 August 2019 (11668), paragraph 8 (24 hours) and 15: a payment whose notice had
  already gone out when the mandate was withdrawn is "the exception". The 2026 text does not repeat that exception.
  Bank account mandates (NACH): Digital Payments - Customer Protection Directions, 2026 (13807), Table 1 row 7b, and the 2019 circular
  (11693) before it: "Account debited despite revocation of debit mandate with the bank by the customer", bank responsible, "T + 1 day",
  100 a day after. No RBI text on advance notice for NACH was read.
ATM. Cash Withdrawal Transactions through ATMs and PoS Terminals Directions, 2026, RBI/DPSS/2026-27/478, 27 November 2026, effective
  immediately (BS_ViewMasDirections.aspx?id=13761), to commercial banks "including Regional Rural Banks / Urban Co-operative Banks / State
  Co-operative Banks / District Central Co-operative Banks": 3.1 own ATMs "Five free transactions (inclusive of financial and
  non-financial transactions) every month"; 3.2 other banks' "Three ... at metro centres and five ... at non-metro centres. If ... across
  both ... capped at five"; 4(a) failed tries are not counted; 4(b) banks may give more; 5(a) "maximum of 23 per transaction plus
  applicable taxes"; footnote 2, six metros. Before that date: RBI's ATM questions of 4 July 2025 (FAQDisplay.aspx?Id=75), 11, 14 and 16:
  same counts and 23, but balance checks at the bank's own ATM did not use up the free ones.
MINIMUM BALANCE. Commercial Banks - Responsible Business Conduct Directions, 2025, updated 1 October 2026 (id=13140): 86 basic (BSBD)
  account "without any requirement of minimum balance", 86(8) "Minimum of four free withdrawals, including transfers and ATM transactions",
  UPI, card and NEFT payments not counted; 82(2) 30 days' notice of new charges; 160(1), (2) a month from the notice before a charge;
  160(4) "a fixed percentage levied on the amount of difference"; 160(6) no negative balance "solely on account of" it; 161 scholarship
  accounts; 209 inoperative accounts. Same words for small finance (13108), payments (13089), regional rural (13039) and rural co-operative
  (12987) banks; urban co-operative (13013) the same except that no scholarship line was found; local area banks (13063): only the basic account
  and inoperative lines found."""

VERIFIED = "2026-12-27"
AUTO, ATM = "autopay-mandate-checker", "atm-and-balance-charge-checker"

E_RULE = dict(hours=24, limit=15000, high=100000, **{"from": "2022-06-16"}, highFrom="2023-12-12", tagFrom="2024-08-22", now="2026-04-21", perDay=100)
A_RULE = dict(own=5, metro=3, non=5, most=5, cap=23, basic=4)

_U = "https://www.rbi.org.in/Scripts/"
FRAME = ("Reserve Bank of India: Digital Payments – E-mandate Framework, 2026 (21 April 2026)", _U + "BS_ViewMasDirections.aspx?id=13374")
OLD_LIM = ("Reserve Bank of India: circular of 12 December 2023 on the higher limit, for earlier payments", _U + "NotificationUser.aspx?Id=12570&Mode=0")
PROTECT = ("Reserve Bank of India: Digital Payments – Customer Protection Directions, 2026 (24 December 2026), Table 1", _U + "NotificationUser.aspx?Id=13807&Mode=0")
CASH = ("Reserve Bank of India: Cash Withdrawal Transactions through ATMs and Point of Sale Terminals Directions, 2026 (27 November 2026)", _U + "BS_ViewMasDirections.aspx?id=13761")
CASH_OLD = ("Reserve Bank of India: questions on ATMs, 4 July 2025, for earlier months", _U + "FAQDisplay.aspx?Id=75")
CONDUCT = ("Reserve Bank of India: Commercial Banks – Responsible Business Conduct Directions, 2025, updated on 1 October 2026", _U + "BS_ViewMasDirections.aspx?id=13140")

CSS = (".bd-m{width:100%;font:inherit;min-height:17em}.bd-l{margin:6px 0 0;padding-inline-start:20px}.bd-l li{margin:4px 0}"
       ".tt.bd-t th,.tt.bd-t td{text-align:start;white-space:normal}")


def tools(ui):
    fs, fld, sel, seg, date, opt, t = ui.fs, ui.fld, ui.sel, ui.seg, ui.date, ui.opt, ui.tool
    E, A = E_RULE, A_RULE
    lim, high = "₹15,000", "₹1 lakh"
    auto_form = (
        fs("The payment",
           date("dt", "Date the money went")
           + fld("amt", "Amount taken", "", "18,000")
           + sel("via", "How is this autopay set up?", [
               ("card", "On a card, UPI or a wallet"), ("nach", "On my bank account (NACH, ECS or a signed form)")],
                 "Your bank can tell you if you are not sure")
           + sel("kind", "What was it for?", [
               ("ord", "App, bill, rent, loan or anything else"), ("ins", "Insurance premium"), ("mf", "Mutual fund (SIP)"), ("cc", "Credit card bill"),
               ("tag", "FASTag or metro card top-up")]))
        + fs("What happened",
             sel("set", "Did you set it up?", [
                 ("yes", "Yes, and it was still running"), ("bank", "Yes, but I had cancelled it with my bank, card or UPI app"),
                 ("co", "Yes, but I had only told the company to stop"), ("skip", "Yes, but I had opted out of this one payment"), ("no", "No, I never set it up")])
             + sel("note", "Did your bank, card or app warn you before it?", [
                 ("", "Choose one"), ("ok", "Yes, 24 hours or more before"), ("late", "Yes, but less than 24 hours before"), ("none", "No warning at all"), ("ns", "I am not sure")])
             + seg("otp", "Did you approve this payment with an OTP or PIN?", [("no", "No"), ("yes", "Yes")]))
        + opt("More checks",
              seg("first", "Was it the first payment under this autopay?", [("no", "No"), ("yes", "Yes")], "If you approved it while setting it up, choose Yes for the OTP too")
              + fld("said", "Amount shown in the warning", "Leave blank if it was the same", "")
              + fld("max", "The most you allowed per payment", "If the amount can change", "")
              + date("end", "Last date you gave the autopay", "If you know it")
              + fld("fee", "Fee taken for using autopay", "If any", "")))
    atm_form = (
        fs("Your account",
           sel("acct", "What kind of account?", [("sb", "Savings account"), ("bsbd", "Basic savings account (BSBD, zero balance)"), ("oth", "Current or other account")])
           + seg("when", "When was the charge?", [("new", "From 27 November 2026"), ("old", "July 2025 to 26 November 2026")]))
        + fs("ATM use in one month",
             fld("own", "Cash taken out at your own bank’s ATM", "Number of times", "")
             + fld("ownq", "Other uses at your own bank’s ATM", "Balance check, mini statement, PIN change", "")
             + fld("met", "Uses of other banks’ ATMs in a metro", "Mumbai, New Delhi, Chennai, Kolkata, Bengaluru, Hyderabad", "")
             + fld("non", "Uses of other banks’ ATMs elsewhere", "Cash, balance checks and the rest", "")
             + fld("atmc", "ATM charges cut for that month", "", "", dec=True),
             "Leave out tries that failed. They do not count.")
        + fs("Minimum balance charge",
             fld("minc", "Low balance charge cut", "", "", dec=True)
             + fld("need", "Balance you had to keep", "", "")
             + fld("had", "Balance you did keep", "The average, if your bank uses one. Type 0 if nil", "")
             + sel("warn", "Did the bank warn you first?", [
                 ("ns", "I am not sure"), ("ok", "Yes, a month or more before"), ("late", "Yes, but less than a month before"), ("none", "No warning at all")]),
             "Skip this part if there was no such charge.")
        + opt("More details",
              fld("gst", "GST rate inside these charges (%)", "Blank if the charges you typed leave GST out", "", dec=True)
              + fld("pct", "Your bank’s low balance rate (%)", "Percent of the shortfall, from its list of charges", "", dec=True)
              + seg("fixed", "Did you top it up within a month of the warning?", [("no", "No"), ("yes", "Yes")])
              + fld("left", "Money in the account just before the low balance charge", "", "", dec=True)
              + sel("spec", "Is it one of these?", [("no", "No"), ("inop", "The bank calls the account inoperative"), ("schol", "A student’s account for a government scholarship")])
              + fld("other", "Branch withdrawals and transfers out that month", "Basic account only. Leave out UPI, card, NEFT and IMPS", "")))
    return [dict(
        slug=AUTO, group="money", order=52, who=["salaried", "biz", "senior"],
        name="Autopay money cut without OTP: is it allowed?",
        title="Autopay money cut without OTP? Check it",
        blurb="Money auto-debited without an OTP or a warning? See which RBI rules may have been broken, how to stop it, and a letter to copy.",
        desc="Money auto-debited without OTP or warning? Check it against RBI’s autopay rules on limits and notice, see how to cancel, and copy a letter.",
        keywords=["autopay without otp", "money auto deducted", "auto debit without permission", "cancel upi autopay", "e-mandate rules", "stop auto debit",
                  "subscription money cut", "nach cancel", "autopay 15000 limit", "autopay kaise band kare", "apne aap paise kat gaye"],
        h1="Money taken by autopay without an OTP?",
        lede=f"That is often allowed: up to {lim}, or {high} for a few things. But you should get a warning a day before, and you can cancel at any time. "
             "Enter what happened to see what looks wrong, and a letter you can send.",
        form=auto_form, script="t/autopay-check.js", scripts=("t/eq-common.js",), css=CSS, data=E, layout="stack",
        example={"dt": "2026-12-10", "amt": "18000", "via": "card", "kind": "ord", "set": "yes", "note": "none"},
        empty="Enter the date and the amount taken.", out_title="What the rules say",
        next=[(ATM, "Bank cut ATM or low balance charges? Check them", "en"),
              ("bank-debit-decoder", "Not sure what a debit was for? Find the likely reason", "en"),  # round-92
              ("online-fraud-money-back-checker", "Never agreed to it? What the bank must return", "en"),
              ("failed-transaction-compensation-calculator", "Payment failed but money was cut? What you are owed", "en"),
              ("bank-complaint-escalation", "Bank not replying? When to go to the RBI Ombudsman", "en"),
              ("loan-penal-charge-checker", "EMI got late and a penalty was added? Check it", "en")],
        assume="This goes only by what you typed. The bank’s record of the autopay and of its messages decides what really happened.",
        small="Information, not advice. Not connected with the RBI or any bank.",
        sections=[
            ("A worked example", f"<p>An app takes ₹18,000 from Asha’s card on 10 December 2026. She got no message before it and gave no OTP. Two things look wrong. "
             f"The amount is above {lim}, so it needed her OTP. And she should have been told {E['hours']} hours before. She cancels the autopay and sends the letter.</p>"
             f"<p>Had it been a ₹18,000 insurance premium, no OTP was needed, because the limit there is {high}. The missing warning would still be wrong.</p>"),
            ("The rules in short", ui.table(["What", "Rule for cards, UPI and wallets"], [
                ["Setting it up, and the first payment", "Needs your OTP, PIN or other extra check. One check can cover both"],
                ["Later payments", f"No OTP needed up to {lim} each"],
                ["Insurance, mutual funds, credit card bills", f"No OTP needed up to {high} each"],
                ["Warning before each payment", f"At least {E['hours']} hours before, with the seller’s name, amount, date and reason. Not needed for FASTag and metro card (NCMC) top-ups"],
                ["Stopping", "You can cancel the autopay, or skip one payment, at any time. It needs your OTP or PIN"],
                ["Fee for using autopay", "None allowed"]], "bd-t")),
            ("How to stop an autopay", ui.steps([
                ("Find it", "Open the app or website where the money leaves from: your UPI app, card company or bank. Look for “Autopay”, “Mandates” or “Standing instructions”."),
                ("Cancel it there", "Approve with your PIN or OTP. This is only to cancel. Never share the code with anyone."),
                ("Save the proof", "Take a screenshot with the date. If you can’t find the option, write to the bank and ask it to cancel."),
                ("Tell the company too", "Stopping the payment does not end a loan, policy or plan. You may still owe the money, so end or pay it another way."),
            ])),
            ("Autopay on your bank account (NACH)", f"<p>Loan EMIs are often set up this way. The rules above are only for cards, UPI and wallets. For NACH we have checked one rule: if you "
             f"cancelled with your bank and money still went, your bank is responsible. It must settle it by the next day, or ₹{E['perDay']} is due for each day after that. "
             "We have not found an RBI rule on advance warning for NACH, so ask your bank.</p>"),
            ("Questions", ui.faq([
                ("Will I get the money back?", "It depends. The autopay rules do not promise a refund or a fixed sum for a missed warning. If you did not authorise the payment, RBI’s rules on "
                 "unauthorised payments apply, and time matters: tell the bank today. See the " + t("online-fraud-money-back-checker", "fraud refund checker") + "."),
                ("I had switched off online payments on my card. Why did it still go?", "Autopay payments are not held back by other limits you set. You have to cancel the autopay itself."),
                ("I got a new card. Does autopay move to it?", "It can. The rules allow a bank to link old autopays to the new card. Check the list."),
                ("Which dates does this cover?", "Payments from 16 June 2022. RBI put its rules into one text on 21 April 2026, and the page uses the limits in force on your date."),
                ("Is anything I type sent?", "No. Your entries stay in this browser until you press Start again."),
            ])),
        ],
        sources=[FRAME, OLD_LIM, PROTECT], verified=VERIFIED,
    ), dict(
        slug=ATM, group="money", order=52, who=["salaried", "biz", "senior"],
        name="ATM and minimum balance charges: did the bank cut too much?",
        title="ATM or low balance charge cut? Check it",
        blurb="Bank cut money for ATM use or a low balance? Count your free ATM uses, see the most it may charge, and copy a letter if it took more.",
        desc="Bank cut ATM or minimum balance charges? Count your free ATM uses, see the most RBI lets it charge, and copy a letter if it took too much.",
        keywords=["atm charges", "minimum balance charges", "free atm transactions", "bank cut charges", "low balance penalty", "atm charge 23 rupees",
                  "average monthly balance penalty", "zero balance account charges", "minimum balance penalty refund", "atm se paise nikalne ka charge", "bank ne charge kaat liya"],
        h1="Did the bank cut too much for ATM use or a low balance?",
        lede=f"A savings account gets some free ATM uses each month. After that a bank may charge up to ₹{A['cap']} each, plus tax. For a low balance it must warn you a month before. "
             "Enter what happened to see what to question.",
        form=atm_form, script="t/atm-charge.js", css=CSS, data=A, layout="stack",
        example={"acct": "sb", "own": "4", "ownq": "0", "met": "5", "non": "0", "atmc": "115", "minc": "300", "need": "5000", "had": "3000", "warn": "none"},
        empty="Enter how often you used ATMs, or the low balance charge.", out_title="What to question",
        next=[(AUTO, "Autopay took money without an OTP? Check it", "en"),
              ("bank-debit-decoder", "Some other odd debit? Find the likely reason", "en"),  # round-92
              ("failed-transaction-compensation-calculator", "ATM gave no cash but money was cut? What you are owed", "en"),
              ("bank-complaint-escalation", "Bank not replying? When to go to the RBI Ombudsman", "en"),
              ("online-fraud-money-back-checker", "Money taken by fraud? What the bank must return", "en"),
              ("household-budget-planner", "Keep enough in the bank: plan the month", "en")],
        assume="This uses the fewest free ATM uses a bank must give. Yours may give more, so check its list of charges too.",
        small="Information, not advice. Not connected with the RBI or any bank.",
        sections=[
            ("A worked example", f"<p>In December 2026 Ravi uses other banks’ ATMs in Mumbai 5 times. {A['metro']} are free, so the bank may charge for 2: 2 × ₹{A['cap']} = <b>₹46</b>. "
             "It cut ₹115, which is <b>₹69</b> too much.</p><p>It also cut ₹300 for a low balance, with no warning. He can question all of that, so <b>₹369</b> in all.</p>"),
            ("Free ATM uses in a month", ui.table(["Account and ATM", "Free at least"], [
                ["Savings account, your own bank’s ATM", f"{A['own']} uses. From 27 November 2026 balance checks count too"],
                ["Savings account, other banks’ ATMs in the six metros", f"{A['metro']} uses"],
                ["Savings account, other banks’ ATMs elsewhere", f"{A['non']} uses"],
                ["Both metro and elsewhere", f"{A['most']} uses in all"],
                ["Basic savings account", f"{A['basic']} withdrawals in all, at any ATM, with branch withdrawals and transfers counted. UPI and card payments are not"],
                ], "bd-t") + "<p>The six metros are Mumbai, New Delhi, Chennai, Kolkata, Bengaluru and Hyderabad. The ATM should show if it is in a metro.</p>"),
            ("Rules for a low balance charge", ui.bullets([
                "RBI does not fix the balance or the charge. Each bank does, and must list them.",
                "The bank must warn you by SMS, email or letter. It can charge only if you have not topped up within a month of that.",
                "The charge must be a fixed percent of the shortfall, not the same sum for everyone. Banks may use slabs.",
                "The charge alone must not take your balance below zero.",
                "No such charge on a basic savings account or an inoperative account, or on a student’s account for a government scholarship.",
            ])),
            ("Want no minimum balance at all?", "<p>Ask your bank to change your savings account to a <b>basic savings account</b>. It must do so within seven days of your written request. "
             "You can have only one such account across all banks. It comes with an ATM card with no yearly fee, and at least 25 cheque leaves a year if you want them.</p>"),
            ("Questions", ui.faq([
                ("The ATM gave no cash. Does it count?", "No. Tries that fail for a technical reason, for lack of cash or for a wrong PIN are not counted and can’t be charged. If your account was debited, see "
                 + t("failed-transaction-compensation-calculator", "what you are owed") + "."),
                ("Can the bank raise its charges?", "Yes, but it must tell you at least 30 days before. If you do not agree, you can leave within that time at no cost."),
                ("What about credit cards and ATMs abroad?", "Banks set those charges themselves. This page does not cover them."),
                ("Which banks is this for?", "The ATM rules are for all of them. The low balance rules read the same for commercial, small finance, payments, regional rural and co-operative banks. "
                 "We did not find the scholarship line for urban co-operative banks, nor the warning rule for local area banks."),
                ("Is anything I type sent?", "No. Your entries stay in this browser until you press Start again."),
            ])),
        ],
        sources=[CASH, CASH_OLD, CONDUCT], verified=VERIFIED,
    )]
