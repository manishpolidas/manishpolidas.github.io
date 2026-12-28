"""Train ticket cancelled: what the railway keeps and what comes back (round 111 I28, English only).
Script: static/t/train-refund.js, after eq-common.js (dates). Tests: tests/train_refund.json. CSS prefix: tr-.

Read on www.pib.gov.in on 28 December 2026:
  2244597 (24 March 2026), the newest: "the earlier cancellation time windows of 48, 12, and 4 hours before departure have been revised to 72, 24, and 8 hours";
    "the requirement of filing a Ticket Deposit Receipt (TDR) for e-tickets has been removed, and refunds will now be processed automatically upon cancellation";
    "soon counter tickets can now be cancelled from any railway station"; charts now 9 to 18 hours before departure. It gives no start date for each change, and does not repeat the
    charges, so the shares and flat charges below are from the 2015 rules, with the 2026 hours put in place of the old ones.
  relid 130303 (6 November 2015), Refund Rules 2015 from 12.11.2015: flat charge per passenger on confirmed tickets 240 / 200 / 180 / 120 / 60; 25% and then 50%
    "subject to minimum charge"; clerkage 60 for reserved second class and other classes; RAC and waitlisted "upto half an hour before the scheduled departure".
  relid 133163 (14 December 2015): "Refund on confirmed ticket is granted only upto 4 hours before" (now 8); partially confirmed: fare minus clerkage up to 30 minutes;
    train late by more than three hours: full fare, no charge, if "the ticket is surrendered prior to the actual departure of the train".
  relid 148657 (10 August 2016): train cancelled: e-ticket refunded by itself; counter ticket "within three days excluding the scheduled day of departure"; e-ticket with
    everyone waitlisted after charting is refunded by itself. 1945094 (2 August 2023): the same, bank days 3 to 7.
  relid 96752 (25 June 2013): "No refund of fare shall be admissible on confirmed Tatkal ticket"; a Tatkal ticket on the waiting list follows the waiting list rule. Not repeated since in what we read.
  2210517 (1 January 2026): Vande Bharat Sleeper is "a different category", with no RAC.
NOT found: GST on the charge, whether booking fees come back, separate rules for Vande Bharat Sleeper or Amrit Bharat trains, the 2026 gazette text. The page says so."""

SLUG = "train-ticket-refund-calculator"
VERIFIED = "2026-12-28"

# flat: rupees per passenger by class. h: hours before departure (2026). p: share kept between them. clerk: per passenger, RAC or waiting list. wl: minutes. late: hours.
RULE = dict(flat={"a1": 240, "a2": 200, "a3": 180, "sl": 120, "s2": 60}, h=[72, 24, 8], p=[25, 50], clerk=60, wl=30, late=3, counter=3)

P, R0 = "https://www.pib.gov.in/PressReleasePage.aspx?PRID=", "https://www.pib.gov.in/newsite/PrintRelease.aspx?relid="
SRC = [("Press Information Bureau: Ministry of Railways, new cancellation hours of 72, 24 and 8, 24 March 2026", P + "2244597"),
       ("Press Information Bureau: Ministry of Railways, refund rules and charges, 6 November 2015", R0 + "130303"),
       ("Press Information Bureau: reply in Parliament on refunds, RAC, waiting list and late trains, 14 December 2015", R0 + "133163"),
       ("Press Information Bureau: refunds for counter tickets and e-tickets, 10 August 2016", R0 + "148657"),
       ("Press Information Bureau: refund of cancelled tickets, 2 August 2023", P + "1945094"),
       ("Press Information Bureau: refund rules of 2013, for Tatkal tickets, 25 June 2013", R0 + "96752")]

CSS = (".tr-l{margin:6px 0 0;padding-inline-start:20px}.tr-l li{margin:4px 0}.tt.tr-t th,.tt.tr-t td{text-align:start;white-space:normal}")


def clock(i):
    h, m = divmod(i * 30, 60)
    return f"{h % 12 or 12}:{m:02d} {'am' if h < 12 else 'pm'}"


def tools(ui):
    fs, sel, fld, t, R = ui.fs, ui.sel, ui.fld, ui.tool, RULE
    F, (A, B, C), (p1, p2) = R["flat"], R["h"], R["p"]
    form = (fs("Your ticket",
               sel("why", "What happened?", [("me", "I want to cancel"), ("late", f"Train is more than {R['late']} hours late, and I won’t go"), ("off", "The railway cancelled the train")])
               + sel("st", "Ticket status", [("conf", "Confirmed"), ("rac", "RAC"), ("wl", "Waiting list"), ("mix", "Some confirmed, some waiting")])
               + sel("cls", "Class", [("a1", "AC First or Executive"), ("a2", "AC 2-tier or First Class"), ("a3", "AC 3-tier, 3 Economy or AC Chair Car"), ("sl", "Sleeper"), ("s2", "Second class, reserved")], pick="a3")
               + fld("fare", "Total fare on the ticket", "For everyone, without the website’s booking fee", "3,000")
               + fld("pax", "Passengers to cancel", "All of them on this fare", "1")
               + sel("band", "When will you cancel?", [("pick", "Choose"), ("b72", f"{A} hours or more before it leaves"), ("b24", f"{B} to {A} hours before"), ("b8", f"{C} to {B} hours before"),
                                                       ("b0", f"Less than {C} hours before"), ("gone", "After it has left")], "Leave this if you fill the date and time below"))
            + ui.opt("Add the train’s date and time, to see your last times",
                     ui.date("dep", "Date it leaves your station")
                     + sel("tm", "Time it leaves", [("x", "Choose")] + [(str(i), clock(i)) for i in range(48)], "Pick the half hour just before"))
            + ui.opt("Ticket type", ui.sel("tk", "How did you book?", [("e", "Online (e-ticket)"), ("c", "At a railway counter")]) + ui.chk("tat", "It is a Tatkal ticket")))
    return [dict(
        slug=SLUG, group="money", also=["family"], order=56, who=["salaried", "student", "senior"],
        name="Train ticket refund calculator",
        title="Train ticket cancellation charges and refund",
        blurb="Cancelling a train ticket? See the charge, what comes back, and the last time to cancel before you lose more.",
        desc="Cancelling a train ticket? Enter the class, fare and hours left to see the charge, your refund, and the last time to cancel under the 2026 hours.",
        keywords=["train ticket cancellation charges", "railway refund rules", "irctc refund calculator", "train ticket refund", "waiting list ticket refund", "rac ticket cancellation", "tatkal ticket refund",
                  "train late refund", "tdr refund", "train cancelled refund", "72 hours cancellation railway", "ticket cancel karne par kitna paisa"],
        h1="Train ticket cancelled: how much comes back?",
        lede="The sooner you cancel, the more you get back. Enter the class, the fare and when you will cancel. You see the charge, your refund, and the last time before it gets worse.",
        form=form, script="t/train-refund.js", scripts=("t/eq-common.js",), css=CSS, data=R, layout="stack",
        example={"why": "me", "st": "conf", "cls": "a3", "fare": "3000", "pax": "2", "band": "b24", "tk": "e"},
        empty="Enter the total fare on the ticket.", out_title="Your refund",
        next=[("failed-transaction-compensation-calculator", "Money cut but no ticket? When it must come back", "en"),
              ("consumer-complaint-route", "Hotel, bus or travel site not refunding? What to do", "en"),
              ("tax-message-scam-checker", "Got a refund message? Check it first", "en"),
              ("household-budget-planner", "Plan your monthly spending", "en"),
              ("travel-cash-limit-checker", "Flying abroad? How much cash you can carry", "en")],
        assume=f"Uses the {A}, {B} and {C} hour limits announced on 24 March 2026, with the shares and flat charges of the 2015 rules. We found no official note that changes those charges. "
               "Everyone on the ticket is taken to pay the same fare.",
        small="Information, not advice. Not connected with Indian Railways or IRCTC. The amount shown when you cancel is final.",
        sections=[
            ("Charges on a confirmed ticket", ui.table(["You cancel", "The railway keeps"], [
                [f"{A} hours or more before", "The flat charge below"],
                [f"{B} to {A} hours before", f"{p1}% of the fare, or the flat charge if that is more"],
                [f"{C} to {B} hours before", f"{p2}% of the fare, or the flat charge if that is more"],
                [f"Less than {C} hours before", "All of it. No refund"]], "tr-t")
             + ui.table(["Class", "Flat charge for each passenger"], [
                 ["AC First, Executive", f"₹{F['a1']}"], ["AC 2-tier, First Class", f"₹{F['a2']}"], ["AC 3-tier, 3 Economy, AC Chair Car", f"₹{F['a3']}"],
                 ["Sleeper", f"₹{F['sl']}"], ["Second class", f"₹{F['s2']}"]], "tr-t")
             + "<p>GST may be added to the charge in AC classes. We could not confirm it, so it is not in the sum.</p>"),
            ("A worked example", "<p>Farah has a confirmed AC 3-tier ticket for two. The fare is ₹3,000, so ₹1,500 each.</p>" + ui.table(["She cancels", "Charge", "She gets"], [
                ["4 days before", f"2 × ₹{F['a3']} = ₹360", "₹2,640"], ["2 days before", f"{p1}% = ₹750", "₹2,250"], ["12 hours before", f"{p2}% = ₹1,500", "₹1,500"], ["5 hours before", "₹3,000", "Nothing"]], "tr-t")),
            ("RAC and waiting list", ui.bullets([
                f"The charge is ₹{R['clerk']} for each passenger. The rest comes back.",
                f"Cancel at least {R['wl']} minutes before the train is due to leave.",
                "An e-ticket on which everyone is still waiting after the chart is made is cancelled by itself. You need not do anything.",
                f"Some confirmed and some waiting? Cancel the whole ticket up to {R['wl']} minutes before, and only ₹{R['clerk']} each is cut. This is the 2015 rule. The 2026 note does not say if it changed."])),
            ("Train late or cancelled", ui.bullets([
                f"<b>More than {R['late']} hours late:</b> the full fare comes back, with no charge, if you do not travel. You must cancel before the train actually leaves.",
                "<b>Railway cancelled the train, e-ticket:</b> the full fare comes back by itself.",
                f"<b>Railway cancelled the train, counter ticket:</b> take the ticket to a counter within {R['counter']} days, not counting the day it was to leave.",
                "<b>TDR:</b> this was the online form to claim a refund. The March 2026 note says e-tickets no longer need it, and refunds follow on their own once you cancel. If the site still asks for one, file it before the train leaves."])),
            ("What we could not confirm", ui.bullets([
                "Tatkal: a 2013 note says a confirmed Tatkal ticket gets no refund. The later notes we read do not repeat or change it.",
                "Vande Bharat Sleeper and other new trains may have their own rules. Check before you book.",
                "The website’s booking fee and travel insurance may not come back.",
                "The government note does not give the exact day the new hours began."])),
            ("Questions", ui.faq([
                ("Are the hours counted from my own station?", "The rule speaks of the train’s scheduled departure. For a late train it names the station where your journey starts. If your train starts a day earlier somewhere else, cancel well before."),
                ("How long does the money take?", "In 2023 the ministry said banks usually take 3 to 4 working days for net banking and wallets, and 6 to 7 for cards."),
                ("Can only one of us cancel?", "Yes for a confirmed ticket. Enter only that person’s share of the fare, and 1 passenger."),
                ("Can I cancel a counter ticket at any station?", "The March 2026 note says this is coming “soon”. Ask at your station first."),
                ("I missed the last time because of an emergency. Is anything possible?", "A 2018 reply in Parliament said the zonal railway’s refund office can look at special cases. Write to it with proof. It is not a right."),
                ("Someone called offering my refund. Is it real?", f"A refund goes back to the way you paid. Nobody needs your OTP, card number or a UPI approval. {t('tax-message-scam-checker', 'Check the message')}."),
                ("Do you need my PNR?", "No. Do not type it here."),
            ])),
        ],
        sources=SRC + [("Press Information Bureau: refund avenues and special cases, 4 April 2018", R0 + "178379")], verified=VERIFIED,
    )]
