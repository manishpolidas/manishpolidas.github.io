"""Torn, dirty or burnt note: where to change it and for how much (round 91 E39, English only). Script: static/t/torn-note.js. Tests: tests/torn_note.json.

Read on www.rbi.org.in on 27 December 2026:
  MD, Master Direction - Facility for Exchange of Notes and Coins, 1 April 2026, updated on 16 October 2026 (BS_ViewMasDirections.aspx?id=13362):
    1.3 "not only to their customers but also others. Small Finance Banks (up to two years from the commencement of their banking business) and Payment
        Banks may exchange mutilated and imperfect notes at their option"; 2.1 "as a matter of grace";
    3 a soiled note is dirty from wear, "and also includes a two-piece note pasted together wherein both the pieces presented belong to the same note and
        form the entire note"; 4.1 mutilated: "a portion is missing or ... composed of more than two pieces"; 4.2 imperfect: washed, shrunk, altered;
    5 "extremely brittle, charred or inseparably stuck up together": not at bank branches, but the RBI Issue Office, also by insured post or registered parcel;
    6.1.1 soiled: "up to 20 pieces with a maximum value of 5,000 per day ... over the counter, free of charge"; 6.1.2 more: against receipt, "shall not
        exceed 7 days", charges allowed; 6.2.2 mutilated and imperfect: "up to 10 pieces ... over the counter"; 6.2.3 more than "10 pieces or 5,000 in value
        per day": against receipt; 6.2.4 sent on for a decision: "shall not exceed 30 calendar days"; 6.3 above 50,000 "the usual precautions";
    10.1.2 PAY / PAID / REJECT stamps; 10.2.4 political or religious message: rejected; 10.2.5 scribbling and stains: legal tender, deposit or exchange;
    10.3 deliberately cut: rejected. The scout's "mutilated 5" is an older limit: it is 10 now.
  NRR, Note Refund Rules, 2009, as amended in 2018 (PublicationsView.aspx?id=18770), rule 8 with Tables 1 and 2: below 50 rupees, largest piece "more than 50
    percent" full value, else rejected; from 50 rupees, "more than 80 percent" full, 40 to 80 half, less than 40 nothing; 8(2)(iv) two pieces of the same
    note, each 40 percent or more, "may be refunded for full value"; 7 imperfect notes, the same tables if still readable; 6(1) lost or wholly destroyed: none;
    rule 3 disputes go to the RBI, whose decision binds.
  FAQ, Indian Currency (FAQDisplay.aspx?Id=136): old 500 and 1000 notes issued up to 8 November 2016 are not legal tender; a missing number does not decide.
  FAQ, 2000 notes (FAQDisplay.aspx?Id=157, dated 30 September 2023): at the 19 RBI Issue Offices "until further advice", 20,000 at a time, or by India Post."""

SLUG = "torn-note-exchange-checker"
VERIFIED = "2026-12-27"

# ---- RBI figures, each with its paragraph in the docstring. VERIFY.md has the row.
NOTE = dict(
    soiledPcs=20, tornPcs=10, dayValue=5000, soiledDays=7, tornDays=30, careAbove=50000,     # MD 6
    smallFull=50, full=80, half=40,                                                         # NRR 8, per cent of the note
    # NRR Tables 1 and 2: least area in sq cm of the largest piece, [full, half]; "n" the newer, smaller series
    cm={"1": [31], "2": [34], "5": [37], "10": [44], "10n": [39], "20": [47], "20n": [41], "50": [86, 43], "50n": [72, 36],
        "100": [92, 46], "100n": [75, 38], "200": [78, 39], "500": [80, 40], "2000": [88, 44]},
    size={"1": [9.7, 6.3], "2": [10.7, 6.3], "5": [11.7, 6.3], "10": [13.7, 6.3], "10n": [12.3, 6.3], "20": [14.7, 6.3], "20n": [12.9, 6.3], "50": [14.7, 7.3],
          "50n": [13.5, 6.6], "100": [15.7, 7.3], "100n": [14.2, 6.6], "200": [14.6, 6.6], "500": [15.0, 6.6], "2000": [16.6, 6.6]},
)

MD = ("Reserve Bank of India: Master Direction – Facility for Exchange of Notes and Coins, updated on 16 October 2026",
      "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13362")
NRR = ("Reserve Bank of India: Note Refund Rules, 2009, as amended in 2018", "https://www.rbi.org.in/Scripts/PublicationsView.aspx?id=18770")
FAQ = ("Reserve Bank of India: questions on Indian currency", "https://www.rbi.org.in/Scripts/FAQDisplay.aspx?Id=136")
FAQ2 = ("Reserve Bank of India: questions on ₹2000 notes, 30 September 2023", "https://www.rbi.org.in/Scripts/FAQDisplay.aspx?Id=157")

OFFICES = ("Ahmedabad, Bengaluru, Belapur (Navi Mumbai), Bhopal, Bhubaneswar, Chandigarh, Chennai, Guwahati, Hyderabad, Jaipur, Jammu, Kanpur, Kolkata, Lucknow, "
           "Mumbai, Nagpur, New Delhi, Patna and Thiruvananthapuram")

CSS = (".tt.tn-t th,.tt.tn-t td{text-align:start;white-space:normal}.tn-l{margin:6px 0 0;padding-inline-start:20px}.tn-l li{margin:4px 0}")


def tools(ui):
    N = NOTE
    form = (ui.fs("Your note",
                  ui.sel("val", "Which note?", [("500", "₹500"), ("200", "₹200"), ("100n", "₹100, newer: 14.2 cm long"), ("100", "₹100, older: 15.7 cm long"), ("50n", "₹50, newer: 13.5 cm long"),
                                                ("50", "₹50, older: 14.7 cm long"), ("20n", "₹20, newer: 12.9 cm long"), ("20", "₹20, older: 14.7 cm long"), ("10n", "₹10, newer: 12.3 cm long"),
                                                ("10", "₹10, older: 13.7 cm long"), ("5", "₹5"), ("2", "₹2"), ("1", "₹1"), ("2000", "₹2000"), ("old", "Old ₹500 or ₹1000, stopped in 2016")])
                  + ui.sel("dmg", "What is wrong with it?", [("", "Choose one"), ("two", "Torn in two, and I have both full halves"), ("part", "A part is missing"), ("many", "In three or more pieces"),
                                                            ("dirty", "Dirty, limp or worn out"), ("mark", "Written on or stained"), ("wash", "Washed, faded or shrunk"),
                                                            ("burnt", "Burnt, crumbling, or stuck to other notes"), ("msg", "Has a political or religious message on it")])
                  + ui.fld("pct", "How much of the note is your biggest piece?", "As a %. A whole note is 100. Tape does not join pieces for this", "70")
                  + ui.fld("cnt", "How many such notes?", "All the same, on one day", "1"))
            + ui.opt("Measure it for a better answer",
                     ui.fld("len", "Biggest piece: length in cm", "Used in place of the % above", "10.5", dec=True)
                     + ui.fld("wid", "Biggest piece: height in cm", "", "6.6", dec=True)
                     + ui.fld("pct2", "Second piece of the same note, as a %", "Only if a part is missing and just two pieces are left", "0")))
    return [dict(
        slug=SLUG, group="money", order=55, who=["salaried", "biz", "senior"],
        name="Torn or damaged note: where to change it",
        title="Torn or burnt note: where to change it",
        blurb="Torn, dirty or burnt note? See if you may get full value, half or nothing, where to take it, and how many a bank changes in a day.",
        desc="Torn, dirty or burnt note? See if you may get full value, half or nothing under RBI rules, where to take it, and how many are changed in a day.",
        keywords=["torn note exchange", "torn 500 note", "damaged note exchange", "burnt note", "phata hua note", "kata phata note kaha badle", "mutilated note", "soiled note",
                  "bank refusing torn note", "half value note", "2000 note exchange", "rbi office note exchange"],
        h1="Torn, dirty or burnt note: can I change it?",
        lede="Most damaged notes can be changed at any bank branch, even if you have no account there. Say what is wrong with yours to see where to go and how much you may get.",
        form=form, script="t/torn-note.js", css=CSS, data=N, layout="stack",
        example={"val": "500", "dmg": "part", "pct": "70", "cnt": "2"},
        empty="Choose what is wrong with the note.",
        out_title="What you may get",
        next=[("bank-complaint-escalation", "Bank refused your note? Your next step", "en"),
              ("high-value-transaction-report-checker", "Putting a lot of cash in the bank? See what is reported", "en"),
              ("kyc-update-due-checker", "Is your bank KYC update due?", "en")],
        assume="A guide, not a promise. The law says nobody has a right to money for a damaged note. RBI pays “as a matter of grace”, and the officer at the counter measures it and decides. "
               "A % is only a rough guess: near 40, 50 or 80, measure the piece.",
        small="Information, not advice. Not connected with the RBI or any bank.",
        sections=[
            ("A worked example", f"<p>Ramesh has two ₹500 notes. Each has a corner missing, and about 70% is left in one piece. That is between {N['half']}% and {N['full']}%, so half value: ₹250 each, "
             "<b>₹500</b> in all. He can go to any bank branch. If 85% were left, he could get the full ₹1,000.</p>"),
            ("How much you may get", ui.table(["Biggest single piece", "₹1 to ₹20 notes", "₹50 and above"], [
                [f"More than {N['full']}%", "Full value", "Full value"], [f"More than {N['smallFull']}%, up to {N['full']}%", "Full value", "Half value"],
                [f"{N['half']}% to {N['smallFull']}%", "Nothing", "Half value"], [f"Less than {N['half']}%", "Nothing", "Nothing"]], "tn-t")
             + f"<p>For ₹50 and above, two pieces of the same note may get full value if each is {N['half']}% or more. A note torn in two with nothing missing counts as only dirty: full value.</p>"),
            ("How many in a day", ui.table(["Kind of note", "Paid at the counter", "More than that"], [
                ["Dirty, or torn in two with nothing missing", f"Up to {N['soiledPcs']} notes and ₹5,000 a day, free", f"Taken with a receipt. Paid to your account within {N['soiledDays']} days. The bank may charge"],
                ["Part missing, many pieces, washed or faded", f"Normally up to {N['tornPcs']} notes and ₹5,000 a day", "Taken with a receipt and paid to your account later"]], "tn-t")
             + f"<p>If the branch cannot decide on a badly torn note, it sends it to a bigger branch. That must take no more than {N['tornDays']} calendar days.</p>"),
            ("RBI offices", f"<p>Burnt, crumbling or stuck notes go to an RBI Issue Office, not a bank branch. You can also send them by insured post or registered parcel. The offices are in {OFFICES}.</p>"),
            ("Questions", ui.faq([
                ("The bank refused my torn note. Can it?", "RBI says all bank branches must offer this, and also to people who are not customers. Payments banks, and small finance banks in their first two years, can choose. "
                 "Ask why in writing, then complain to the bank. After 30 days you can go to the RBI Ombudsman."),
                ("The number is missing. Is the note useless?", "No. RBI says a missing number does not decide it. The size of the biggest piece does."),
                ("What will surely be refused?", "A note cut on purpose, one stamped PAY, PAID or REJECT, one with a political or religious message, or a fake. A bank will not give a fake note back."),
                ("What about ₹2000 notes?", "They are still legal money, but bank branches stopped changing them in October 2023. The RBI page we read, dated 30 September 2023, says the 19 RBI Issue Offices take them “until further advice”, "
                 "up to ₹20,000 at a time, or by India Post for credit to your account. Take ID, and check with the office first."),
                ("Is anything I type sent or saved?", "Nothing is sent. Your entries stay in this browser until you press Start again."),
            ])),
        ],
        sources=[MD, NRR, FAQ, FAQ2], verified=VERIFIED,
    )]
