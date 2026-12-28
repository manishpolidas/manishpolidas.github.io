"""Cheque bounce timeline: notice, payment and complaint dates (round 85 D30, English only). Script: static/t/cheque-clock.js. Tests: tests/cheque_bounce.json.

Read on India Code (indiacode.gov.in) on 27 December 2026, Negotiable Instruments Act, 1881, PDF pages 28 to 30:
  138: returned unpaid "either because of the amount of money standing to the credit of that account is insufficient ... or that it exceeds the
    amount arranged to be paid"; up to two years, or a fine up to "twice the amount of the cheque, or with both"; only if (a) presented "within a
    period of six months from the date on which it is drawn or within the period of its validity, whichever is earlier", (b) a notice in writing
    "within thirty days of the receipt of information by him from the bank", and (c) the drawer fails to pay "within fifteen days of the receipt of
    the said notice". Explanation: a legally enforceable debt or other liability.
  139 presumption for the holder; 141 companies; 142(1)(a) complaint in writing by the payee or holder, (b) "within one month of the date on which
    the cause of action arises under clause (c)", with a proviso for "sufficient cause", (c) Magistrate; 142(2) court of the payee's branch when
    the cheque was put in an account; 143A(2) interim compensation, not over twenty per cent; 146 bank's slip; 147 compoundable.
  General Clauses Act, 1897, section 9: the word "from" leaves out the first day, for Central Acts made after 3 January 1868 (138(b), (c) and 142(1)(b)
    say "of", so the page also shows a safer date one day earlier). Section 10 (closed court: next open day) covers Acts from 14 January 1887;
    the page does not rely on it. Section 27: registered post, delivery "in the ordinary course of post" unless the contrary is proved.
  RBI circular RBI/2011-12/251 (NotificationUser.aspx?Id=6805): cheques dated on or after 1 April 2012 are paid only within three months; the same
    rule stands in paragraph 66 of the Rural Co-operative Banks - KYC Directions, 2025 (id=12988), updated in September 2026.
Not read: any court judgment (day counting, closed accounts, stopped payment, refused notices, presenting again), and the limitation law."""

SLUG = "cheque-bounce-timeline"
VERIFIED = "2026-12-27"

LAW = dict(notice=30, pay=15, file=1, valid=3)   # days: 138(b), 138(c); months: 142(1)(b), RBI/2011-12/251

ACT = ("Negotiable Instruments Act, 1881 (India Code): sections 138 to 147, pages 28 to 30", "https://indiacode.gov.in/handle/123456789/496318")
GCA = ("General Clauses Act, 1897 (India Code): section 9, counting days; section 27, service by post", "https://indiacode.gov.in/handle/123456789/496429")
RBI = ("Reserve Bank of India: cheques are paid within three months of their date (RBI/2011-12/251)", "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=6805&Mode=0")

CSS = ".tt.cb-t th,.tt.cb-t td{text-align:start;white-space:normal}.cb-l{margin:6px 0 0;padding-inline-start:20px}.cb-l li{margin:4px 0}"


def tools(ui):
    fs, sel, seg, date = ui.fs, ui.sel, ui.seg, ui.date
    y0 = int(ui.TAX_YEAR[:4])
    form = (fs("The cheque",
               seg("side", "Which side are you on?", [("got", "I was given the cheque"), ("give", "I wrote the cheque")])
               + date("md", "Date the bank told you it bounced", "The day you got the return slip or message. Wrote the cheque? The day the other side was told")
               + date("cd", "Date written on the cheque")
               + sel("why", "Reason on the return slip", [("ins", "Not enough money"), ("exc", "More than the agreed limit"), ("oth", "Something else")]))
            + fs("The notice",
                 date("ns", "Date the written notice was sent", "Leave blank if not yet")
                 + date("nr", "Date it was received", "From the postal tracking page")
                 + sel("del", "What happened to it?", [("ok", "Delivered"), ("ret", "Refused or came back")]))
            + ui.opt("More details",
                     date("pd", "Date the cheque was given to the bank")
                     + date("fp", "Date it was paid in full", "If it was")
                     + seg("debt", "Was the cheque for money owed?", [("yes", "Yes"), ("no", "No, a gift or donation")])))
    return [dict(
        slug=SLUG, group="money", order=49, who=["biz", "salaried", "senior"],
        name="Cheque bounce: what to do by when",
        title="Cheque bounce time limits: the dates",
        blurb="Cheque bounced? See the last date for the notice, the days allowed to pay and the last date for a complaint.",
        keywords=["cheque bounce", "check bounce", "cheque bounce notice time limit", "section 138", "138 notice", "dishonoured cheque", "15 days notice", "cheque return memo",
                  "cheque bounce case last date", "cheque bounce ho gaya", "insufficient funds cheque"],
        h1="Cheque bounced: what to do, and by when",
        desc="Cheque bounced? Enter the dates to see the last day for the written notice, the 15 days to pay, and the last day for a complaint under section 138.",
        lede="The law on bounced cheques runs on short, strict dates. Enter what has happened so far to see the next one, whether you were given the cheque or wrote it. "
             "See a lawyer early: a missed date can end the case.",
        form=form, script="t/cheque-clock.js", scripts=["t/eq-common.js"], css=CSS, data=LAW,
        example={"side": "got", "md": f"{y0 + 1}-06-10", "cd": f"{y0 + 1}-06-01", "why": "ins", "ns": f"{y0 + 1}-06-15", "nr": f"{y0 + 1}-06-18", "del": "ok"},
        empty="Enter the date the bank told you the cheque was returned.",
        out_title="Your dates",
        next=[("cheque-credit-time-checker", "Cheque put in but not credited? When it should come", "en"),  # round-95
              ("family-loan-note-generator", "Lending to family? Write a loan note", "en"),
              ("notice-served-date-and-reply-clock", "Got a tax notice instead? Its reply date", "en"),
              ("online-fraud-money-back-checker", "Cheated online? What the bank may return", "en")],
        assume="Leaves out the first day of each count and includes weekends and holidays. The safer dates are one day earlier.",
        small="Information, not advice. Courts decide how days are counted and when a notice counts as received. Show your dates to a lawyer early.",
        sections=[
            ("The dates in order", ui.table(["Step", "Time allowed", "Counted from"], [
                ["Cheque goes to the bank", f"{LAW['valid']} months", "The date on the cheque. The Act says six months or its validity, whichever ends first, and banks pay a cheque for only three"],
                ["Written notice asking for the money", f"{LAW['notice']} days", "The day the bank tells you it bounced"],
                ["The other person pays in full", f"{LAW['pay']} days", "The day they receive the notice"],
                ["Written complaint to a Magistrate", "One month", f"The day after those {LAW['pay']} days end"],
            ], "cb-t")),
            ("A worked example", "<p>The bank tells Meena on 10 June that a cheque bounced. Leave out 10 June and count 30 days: the notice is due by <b>10 July</b>. "
             "Hers arrives on 18 June. Leave out that day and count 15: the other person can pay until <b>3 July</b>. If they do not, she can complain from 4 July. "
             "One month from then is <b>4 August</b>, and 3 August is safer.</p>"),
            ("Keep and prepare", ui.bullets([
                "The cheque and the bank’s return slip. A court takes the slip as proof of the bounce unless someone disproves it (section 146).",
                "Papers that show the money was owed: a bill, a loan note, bank transfers, messages.",
                "A copy of the notice, the postal receipt and the tracking page.",
                "If you put the cheque in your own account, the case goes to the court for the area of your branch (section 142(2)).",
            ])),
            ("If you wrote the cheque", ui.bullets([
                f"Paying the full amount within {LAW['pay']} days of getting the notice keeps you out of section 138.",
                "If you do not, the punishment can be up to two years in jail, a fine of up to twice the cheque amount, or both.",
                "The two sides can settle at any stage (section 147). Put it in writing.",
                "Did a company or firm write it? The people in charge can be held responsible too (section 141).",
            ])),
            ("Questions", ui.faq([
                ("Is sending the notice within 30 days enough?", "The Act says the demand is made “by giving a notice”. Do not leave it to an argument: send it early, so that it also arrives in time."),
                ("The notice came back or was refused.", "A letter sent properly by registered post is taken as delivered in the usual time, unless someone proves otherwise. A court decides. Keep the envelope unopened and see a lawyer."),
                ("Can I put the same cheque in again?", "It may be possible while the cheque is still valid. We have not checked the court rulings on this, so ask a lawyer before you do."),
                ("I missed the complaint date.", "The court may accept it late if you show a good enough reason. There is no such line for a late notice. See a lawyer at once."),
                ("Can I get the money without this case?", "A civil claim is a separate route with its own time limit, which this page does not cover. A lawyer can tell you which suits you."),
            ])),
        ],
        sources=[ACT, GCA, RBI], verified=VERIFIED,
    )]
