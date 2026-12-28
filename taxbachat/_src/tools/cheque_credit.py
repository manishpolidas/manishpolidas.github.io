"""Cheque put in but not credited: when should the money come? (round 95 F30, English only). Script: static/t/cheque-credit.js. Tests: tests/cheque_credit.json.

Read on www.rbi.org.in on 27 and 28 December 2026:
  A. Circular of 13 August 2025, RBI/2025-26/73 (NotificationUser.aspx?Id=12891), Annex. In force from 4 October 2025 (Phase 1). Single presentation session,
     10 am to 4 pm; cheques "shall be scanned and sent to the clearing house by the banks immediately and continuously"; confirmation session to 7 pm;
     paying banks confirm "latest by end of confirmation session (i.e. 7:00 PM) else those will be deemed to have been approved and included for
     settlement"; settlement "every hour till the end of confirmation session"; the presenting bank releases the payment "immediately, but not later than
     1 hour from successful settlement, subject to usual safeguards".
  B. Circular of 24 December 2025, RBI/2025-26/156 (Id=13232): "Implementation of Phase 2 is being postponed, until further notice"; "presentation session is
     modified to 09:00 AM to 03:00 PM and ... confirmation session is modified to 09:00 AM to 07:00 PM". No starting date is given, so its own date is used.
     Phase 2 was the three-hour limit for the paying bank. Every notification from Id 13233 to 13808 (24 December 2026) was looked through by its title: none
     on cheque clearing. The site shows a red "Withdrawn with effect from November 16, 2021 ..." line over both circulars (and over unrelated ones); its dates
     are older than the circulars, so it is read as a fault of the site. RBI's own FAQ (C) still points to circular A.
  C. FAQ on Cheque Clearing, 7 January 2026 (FAQView.aspx?Id=175): 3 deemed approved; 5 non-CTS cheques cannot be cleared this way; 11 banks present "as soon as
     possible", payment "within one hour of the successful settlement, subject to usual safeguard", and expiry time may be extended "in extraordinary
     circumstances"; 12 a lost cheque: the bank "should immediately bring the same to the notice" of the customer; 13 "up to and including ₹1,00,000/-, there is
     no service charge for savings account customers"; 15 no branch can refuse an acknowledgement.
  D. Commercial Banks - Responsible Business Conduct Directions, 2025, updated on 1 October 2026 (BS_ViewMasDirections.aspx?id=13140): 10(2), (3) the bank's cheque
     collection policy covers time frame and "Interest payment for delayed collection"; 132 liability "by way of interest payments due to delays for
     non-compliance with the standards set by the bank itself"; 133 "without any claim from the customer"; 139 acknowledgement. The same two interest
     paragraphs were read for small finance (13108), regional rural (13039), urban (13013) and rural (12987) co-operative banks.
  E. Second and fourth Saturday holidays: RBI press release of 28 August 2015 (prid=34844), as on online-fraud-money-back-checker.
  Ombudsman: FAQ on the Integrated Ombudsman Scheme, 2026 (FAQDisplay.aspx?Id=153): 30 days or a longer set time.
Not found: a day or hour by which the branch must send the cheque on, an RBI interest rate, a rule for a cheque on the same bank, clearing holidays by place."""

SLUG = "cheque-credit-time-checker"
VERIFIED = "2026-12-28"

# RBI figures, each with its source letter above. VERIFY.md has the row.
RBI = dict(start="2025-10-04", newHours="2025-12-24",   # A, B
           inBy="3 pm", inByOld="4 pm", answerBy="7 pm", creditBy="8 pm", wait=30)   # B; A; A and B; 7 pm + 1 hour; Ombudsman FAQ
FREE = "₹1 lakh"   # C 13

PH1 = ("Reserve Bank of India: continuous clearing of cheques, 13 August 2025 (RBI/2025-26/73)", "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12891&Mode=0")
PH2 = ("Reserve Bank of India: new clearing hours, and Phase 2 put off, 24 December 2025 (RBI/2025-26/156)", "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13232&Mode=0")
FAQ = ("Reserve Bank of India: questions on cheque clearing, 7 January 2026", "https://www.rbi.org.in/Scripts/FAQView.aspx?Id=175")
RBC = ("Reserve Bank of India: Commercial Banks – Responsible Business Conduct Directions, 2025, updated on 1 October 2026, paragraphs 10 and 131 to 141",
       "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13140")
OMB = ("Reserve Bank of India: questions on the Integrated Ombudsman Scheme, 2026", "https://www.rbi.org.in/Scripts/FAQDisplay.aspx?Id=153")

CSS = (".cq-m{width:100%;font:inherit;min-height:15em}.tt.cq-t th,.tt.cq-t td{text-align:start;white-space:normal}"
       ".cq-l{margin:6px 0 0;padding-inline-start:20px}.cq-l li{margin:4px 0}")


def tools(ui):
    fs, fld, sel, date, R = ui.fs, ui.fld, ui.sel, ui.date, RBI
    form = (fs("The cheque",
               date("dd", "Date you gave it to the bank")
               + sel("tm", "What time?", [("early", f"At the counter, before {R['inBy']}"), ("late", f"After {R['inBy']}, or after the bank’s own closing time for cheques"),
                                          ("box", "In a drop box"), ("dk", "Not sure")])
               + sel("own", "Which bank is the cheque from?", [("other", "A different bank from mine"), ("same", "The same bank as mine")])
               + sel("st", "What has happened?", [("no", "Not credited yet"), ("yes", "It has been credited"), ("ret", "It was returned unpaid")])
               + '<div id="cq-cr">' + date("cr", "Date it was credited") + "</div>")
            + ui.opt("Amount, interest and holidays",
                     fld("amt", "Cheque amount", "For the letter and the interest", "")
                     + fld("rate", "Interest for delay, % a year", "From your bank’s cheque collection policy", "", dec=True)
                     + fld("hol", "Other bank holidays in between", "Not Sundays, or second and fourth Saturdays", "0").replace('<input type="text"', '<input type="text" data-nowords', 1)))
    return [dict(
        slug=SLUG, group="money", order=49, who=["salaried", "biz", "senior"],
        name="Cheque put in but not credited?",
        title="Cheque deposited but not credited: when?",
        blurb="Put a cheque in the bank and no money yet? See the day and time it should come, and a letter to send if it is late.",
        keywords=["cheque deposited not credited", "cheque clearing time", "how long does a cheque take to clear", "cheque clearance same day", "cheque not cleared", "check deposited not credited",
                  "cheque collection delay interest", "cts clearing time", "continuous clearing", "cheque kab clear hoga", "cheque jama kiya paisa nahi aaya"],
        h1="Cheque put in: when should the money come?",
        desc="Cheque deposited but not credited? Enter the date and time to see when the money should come under RBI’s same-day clearing hours, and a letter to send.",
        lede="Most cheques can now clear the same day. Enter when you gave yours to the bank. You see the day and hour the money should come, and what to ask for if it is late.",
        form=form, script="t/cheque-credit.js", scripts=["t/eq-common.js"], css=CSS, data=RBI,
        example={"dd": "2026-12-07", "tm": "early", "own": "other", "st": "yes", "cr": "2026-12-10", "amt": "100000", "rate": "4"},
        empty="Enter the date you gave the cheque to the bank.",
        out_title="When the money should come",
        next=[("cheque-bounce-timeline", "Cheque returned unpaid? The dates that matter", "en"),
              ("paid-by-31-march-checker", "Cheque near 31 March? See if it counts for tax", "en"),
              ("bank-complaint-escalation", "Bank not replying? When to go to the RBI Ombudsman", "en"),
              ("failed-transaction-compensation-calculator", "Online payment failed instead? What you are owed", "en"),
              ("upi-wrong-transfer-help", "Sent money to the wrong person? What to do", "en")],
        assume=f"Your bank sends the cheque for clearing on the day it takes it, or the next working day if it came after {R['inBy']}. Sundays, and second and fourth Saturdays, are left out.",
        small="Information, not advice. Not connected with the RBI or any bank. Your bank’s records decide when it sent the cheque.",
        sections=[
            ("How a cheque clears now", ui.table(["Step", "Time on a working day"], [
                ["Your bank scans the cheque and sends the picture", f"9 am to {R['inBy']}, as soon as possible"],
                ["The other bank says yes or no", f"By {R['answerBy']}. If it says nothing, the cheque counts as approved"],
                ["The banks settle", "Every hour"],
                ["Your bank pays you", f"Within 1 hour of that, so by {R['creditBy']} at the latest"],
            ], "cq-t") + "<p>Your bank may hold the money for its usual safety checks. RBI can also allow more time on an unusual day.</p>"),
            ("A worked example", "<p>Asha gives a ₹1,00,000 cheque at the counter at 11 am on Monday, 7 December 2026. The money should come by 8 pm that day. It comes on 10 December, "
             "<b>3 days late</b>. Say her bank’s own policy gives 4% a year for delay: ₹1,00,000 × 4% × 3 ÷ 365 = about <b>₹33</b>.</p>"),
            ("If it is late", ui.bullets([
                "Ask the branch two things: when it sent the cheque for clearing, and what the other bank answered.",
                "Read the bank’s cheque collection policy on its website. RBI makes each bank set its own time limits and pay interest when it misses them. It should pay without being asked.",
                "RBI sets no single interest rate for this. So the page uses only the rate you enter.",
                "Lost on the way? The bank should tell you at once, so the person who wrote it can stop payment and give you another.",
            ])),
            ("When you hand in a cheque", ui.bullets([
                "Use the counter and ask for a stamped slip. No branch can refuse one. A drop box gives you no proof of the time.",
                f"A savings account pays no collection charge on a cheque of up to {FREE}.",
                "A cheque with a changed name or amount is not accepted for this kind of clearing. Ask for a fresh one.",
            ])),
            ("Questions", ui.faq([
                ("I heard cheques clear in three hours. Is that so?", "Not as a rule yet. RBI had planned a three-hour limit for the other bank from 3 January 2026, but put it off until further notice. We found no later notice up to 24 December 2026."),
                (f"Is {R['inBy']} my bank’s closing time for cheques?", f"No. {R['inBy']} is when the clearing house stops taking cheques. Your branch may stop earlier. RBI’s texts give no exact time by which it must send yours, only “as soon as possible”."),
                ("The cheque is from my own bank.", "It need not go through the clearing house, so these hours do not cover it. Ask the bank what its own policy says."),
                ("Does this cover a foreign or an old-style cheque?", "No. A cheque without the standard security features (CTS-2010) cannot go through this system. Ask your bank how it will collect it."),
                ("Which banks did you check?", "The clearing rules are for every bank in the cheque system. We read the interest rule for commercial, small finance, regional rural and co-operative banks."),
            ])),
        ],
        sources=[PH1, PH2, FAQ, RBC, OMB], verified=VERIFIED,
    )]
