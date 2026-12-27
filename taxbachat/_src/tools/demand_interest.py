"""Tax demand interest calculator: the last date to pay a notice of demand, the 1% a month interest after it, and the
instalment, waiver and appeal routes. Script: static/t/demand-interest.js (TB.calc["tax-demand-interest-calculator"]).

Read on 2026-12-25 from the Gazette text of the Income-tax Act, 2025 (Gazette of India, 21 August 2025), the Finance
Act, 2026 and the Income-tax Rules, 2026 (G.S.R. 198(E), 20 March 2026):
  - section 411(1), Gazette page 435 (old 220(1)): an amount in a notice of demand under section 289 "shall be paid
    within— (a) thirty days of the service of the notice; or (b) such period being a period less than thirty days, as
    specified in the notice with the previous approval of the Joint Commissioner".
  - section 411(3), as substituted by section 91 of the Finance Act, 2026 (Gazette of India, 30 March 2026) from
    1 April 2026 (old 220(2)): "(a) ... (i) the assessee shall be liable to pay simple interest at 1% for every month or
    part of a month comprised in the period; and (ii) such period shall commence from the day immediately following the
    end of the period mentioned in sub-section (1) and end with the day on which the amount is paid. (b) No interest
    shall be charged under this sub-section in respect of any demand raised on account of penalty levied under section
    439,— (i) up to the date of passing of the order under section 359; (ii) up to the date of passing of the order
    under section 363, where the assessment or reassessment has been made in pursuance to directions issued by the
    Dispute Resolution Panel". The Act as enacted (Gazette page 435) had only the 1% rule; the Finance Act added (b).
  - section 411(4), page 435: no interest under (3) for a period on which interest under section 398(3) is charged on
    the same amount in a TDS intimation under section 399.
  - section 411(5), page 435: "where an application is made by the assessee before the expiry of the due date under
    sub-section (1)", the Assessing Officer may "extend the time for payment or allow payment by instalments".
  - section 411(6), page 436: interest is reduced, and any excess refunded, when an order in appeal or revision reduces
    the amount.
  - section 411(7) to (9), page 436: the Principal Chief Commissioner, Chief Commissioner, Principal Commissioner or
    Commissioner "may, on an application by the assessee, reduce or waive the amount of interest" if (a) "genuine
    hardship", (b) "circumstances beyond the control of the assessee" and (c) the assessee "has co-operated"; the order
    "within twelve months from the end of the month in which the application is received"; a hearing before rejection.
  - section 411(10) and (11), page 436: not paid in time, "the assessee shall be deemed to be in default"; a missed
    instalment makes the whole amount then outstanding in default.
  - section 411(12), page 436: where an appeal under section 356 or 357 is presented, the Assessing Officer "may, in
    his discretion ... treat the assessee as not being in default in respect of the amount in dispute in the appeal".
  - section 289(1), Gazette page 317: the notice of demand; rule 179(1) of the Rules: it is in Form No. 103.
  - section 536(2)(g) and (i), Gazette page 492: for a proceeding of a tax year beginning before 1 April 2026, where
    "default is made after such commencement", the new Act's interest for default applies "for the period after the
    commencement"; a sum payable under the 1961 Act "may be recovered under this Act". How a demand served under the
    1961 Act (section 220) is counted across 1 April 2026 is not worked out here: the page takes notices served from
    that date.
  - rule 269(b) and (c) of the Rules: "any fraction of a month shall be deemed to be a full month", and the amount on
    which interest is worked out is "rounded off to the nearest multiple of ₹ 100 ... any fraction of ₹ 100 shall be
    ignored". Neither says whether a month is a calendar month or a month from the start date; the page offers both
    (as the TDS late interest page does; VERIFY.md row 48).
Not confirmed here, and said so on the page: how the department sets a part payment against tax and interest (the page
sets each payment against the amount in the notice, oldest first).

The rate and the rounding step are kept in RATES below and reach the script as page data, not typed into it."""

VERIFIED = "2026-12-25"

RATES = dict(
    rate=0.01,          # 411(3)(a)(i): "1% for every month or part of a month comprised in the period"
    days=30,            # 411(1)(a): "thirty days of the service of the notice"
    round=100,          # rule 269(c): the amount rounded down to a multiple of ₹100
    start="2026-04-01",  # Income-tax Act, 2025 in force
)

ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 411, when tax is payable and when you are in default "
       "(Gazette pages 435 to 436), section 289, notice of demand (page 317), and section 536(2)(g) and (i) (page 492)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026, section 91: section 411(3) substituted from 1 April 2026, with no interest on a penalty demand under "
      "section 439 until the appeal order (Gazette of India, 30 March 2026)",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
RULES = ("Income-tax Rules, 2026, rule 179 (notice of demand in Form No. 103) and rule 269 (part of a month, and the amount "
         "rounded down to ₹100), as notified on 20 March 2026 (PDF, e-filing portal)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")


def tools(ui):
    fld, seg, datef, fs = ui.fld, ui.seg, ui.date, ui.fs
    pay = "".join(fld(f"p{i}", f"Payment {i}", "Blank if nothing more was paid" if i > 1 else "Blank if nothing is paid yet", "")
                  + datef(f"d{i}", "Paid on") for i in (1, 2, 3))
    form = (
        fs("The notice of demand",
           fld("amt", "Amount in the notice", "The tax, interest or penalty the notice of demand asks you to pay", "1,00,000")
           + datef("served", "Date the notice was served on you", "The day you received it, not the date printed on it")
           + fld("days", "Days allowed to pay", "Blank: 30. Enter a shorter period only if the notice gives one", "30"))
        + fs("What you have paid", pay
             + datef("upto", "Work out interest up to", "For any amount still unpaid: the day you plan to pay. Blank: today"))
        + ui.opt("Appeal, and counting months",
                 seg("appeal", "Have you filed an appeal against this demand?", [("no", "No"), ("yes", "Yes")])
                 + seg("mc", "Count part of a month as", [("date", "Months from the start date"), ("cal", "Each calendar month touched")],
                       "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more."),
                 "Optional")
    )
    sec_a = ui.table(["Step", "What the Act says", "Section"], [
        ["Last date to pay", "Within 30 days of the day the notice is served, or a shorter period written in the notice with a "
                             "Joint Commissioner’s approval", "411(1), old 220(1)"],
        ["Interest", "Simple interest at 1% for every month or part of a month, from the day after the last date to the day "
                     "you pay", "411(3), old 220(2)"],
        ["More time or instalments", "Ask the Assessing Officer before the last date; they may allow it on conditions",
         "411(5), old 220(3)"],
        ["Reduce or waive the interest", "Apply to the Principal Chief Commissioner, Chief Commissioner, Principal Commissioner "
                                         "or Commissioner", "411(7), old 220(2A)"],
        ["Appeal filed", "The Assessing Officer may treat you as not in default on the amount in dispute while the appeal is "
                         "pending", "411(12), old 220(6)"],
    ])
    return [dict(
        slug="tax-demand-interest-calculator",
        group="filing", also=["business"], order=42,
        name="Tax demand interest calculator",
        title="Tax demand interest calculator (section 411, old 220(2))",
        desc="Got a notice of demand? See the 30-day last date to pay, the 1% a month interest after it, and when to ask for "
             "instalments or a waiver.",
        blurb="Got a notice of demand? See the last date to pay, the 1% a month interest after it, and the instalment and waiver routes.",
        keywords=["220(2)", "411", "demand interest", "interest on tax demand", "notice of demand", "156 notice", "section 220",
                  "demand not paid", "outstanding demand interest", "demand instalments", "interest waiver", "220(2a)",
                  "stay of demand", "assessee in default", "form 103"],
        h1="Tax demand interest calculator",
        lede="For anyone who has a notice of demand from the Income Tax Department. Enter the amount, the day the notice reached you "
             "and anything you have paid. See the last date to pay, the interest for each month after it, and when you can ask "
             "for instalments, more time or a waiver.",
        form=form,
        script="t/demand-interest.js", data=dict(r=RATES),
        example={"amt": "100000", "served": "2026-06-10", "p1": "40000", "d1": "2026-07-05", "p2": "60000", "d2": "2026-10-20"},
        empty="Enter the amount in the notice and the date it was served to see the interest.",
        out_title="Interest on this demand",
        rbar=True,
        related=["reply-to-a-mismatch-notice"],
        next=[("notice-explainer", "Understand the notice"), ("intimation-143-1-checker", "Check a 143(1) intimation"),
              ("refund-adjusted-against-demand", "Refund adjusted against an old demand? Agree or disagree", "en")],  # round-69 refund-adjusted-against-demand   # "en": that page is English only
        assume="A notice of demand served from 1 April 2026, under the Income-tax Act, 2025. Each payment is set against the amount in "
               "the notice, oldest first. This is a worksheet: the demand shown on the e-filing portal is the figure to pay.",
        sections=[
            ("What the Act says", sec_a + "<p>The section numbers are those of the Income-tax Act, 2025; the 1961 Act’s are given as "
             "“old”. A notice of demand is issued under section 289 (old 156), in Form No. 103 (rule 179). For a year up to 2025-26 it still comes "
             "under section 156, in the older form (section 536(2)(c)). An intimation after "
             "processing your return is also treated as a notice of demand (section 289(2)).</p>"),
            ("How the interest is worked out", ui.bullets([
                "<b>The period.</b> It starts the day after the last date to pay and ends on the day you pay (section 411(3)(a)(ii)). "
                "Pay on or before the last date and there is no interest.",
                "<b>Part of a month is a whole month.</b> Section 411(3) says “every month or part of a month”, and rule 269(b) says "
                "“any fraction of a month shall be deemed to be a full month”.",
                "<b>Which kind of month is not settled by the text.</b> This page counts months from the start of the period unless you "
                "choose calendar months, and shows what the other reading gives.",
                "<b>Rounding.</b> Each amount is rounded down to a multiple of ₹100 before the interest is worked out (rule 269(c)).",
                "<b>Part payments.</b> The page sets each payment against the amount in the notice, oldest first, and charges interest on "
                "each part up to the day it was paid. How the department sets a payment against tax and interest is not confirmed here.",
                "<b>TDS intimations.</b> No interest under section 411(3) runs for a period on which interest under section 398(3) is "
                "charged on the same amount (section 411(4)).",
            ])),
            ("Instalments, waiver and appeals", ui.bullets([
                "<b>More time or instalments.</b> Apply to the Assessing Officer <em>before</em> the last date (section 411(5)). If you "
                "then miss an instalment, the whole amount still due is in default from that date (section 411(11)).",
                "<b>Waiver of interest.</b> The interest can be reduced or waived on your application only if all three hold: paying it "
                "causes genuine hardship, the delay was beyond your control, and you co-operated with the assessment and the recovery "
                "(section 411(7)). The order is due within 12 months from the end of the month the application is received (section "
                "411(8)), and it cannot be rejected without hearing you (section 411(9)).",
                "<b>Appeal filed.</b> The demand stays valid until the appeal is decided (section 411(2)). The Assessing Officer may treat "
                "you as not in default on the amount in dispute while the appeal is pending (section 411(12)), which holds off recovery "
                "but does not stop the interest. If the appeal reduces the demand, the interest is reduced and any excess refunded "
                "(section 411(6)).",
                "<b>Penalty demands.</b> Since 1 April 2026, no interest is charged on a demand for a penalty under section 439 up to the "
                "date of the appeal order (section 411(3)(b), inserted by the Finance Act, 2026).",
                "<b>In default.</b> Not paid in time, you are treated as in default (section 411(10)): a penalty up to the tax in arrears "
                "may follow (section 412) and recovery can start (section 413).",
            ])),
            ("A worked example", ui.steps([
                ("The facts", "A notice of demand for ₹1,00,000 reached you on 10 June 2026. You paid ₹40,000 on 5 July and ₹60,000 on "
                              "20 October."),
                ("Last date", "30 days from 10 June: 10 July 2026. Interest starts on 11 July."),
                ("First payment", "₹40,000 paid on 5 July, before the last date: no interest."),
                ("Second payment", "₹60,000 paid on 20 October: 11 July to 20 October is 4 months counted from the start date "
                                   "(3 months to 10 October, and part of a fourth). ₹60,000 × 1% × 4 = ₹2,400."),
                ("Calendar months", "Counting each calendar month touched (July to October), it is also 4 months: ₹2,400."),
            ])),
            ("Questions", ui.faq([
                ("The notice was served before April 2026. Can I use this?", "No. A demand under the 1961 Act carries interest under its "
                 "section 220(2) for the time before 1 April 2026. For a tax year before 2026-27 with a default after that date, the 2025 "
                 "Act’s interest applies for the period after it (section 536(2)(g)). How the two are joined is not worked out here."),
                ("The notice is recent, but for 2025-26 or an earlier year. Does this page fit?", "For the interest, yes: section 536(2)(g) applies "
                 "the 2025 Act’s interest to the time after 1 April 2026. For instalments, a waiver or a stay, quote the old section too, "
                 "since the 1961 Act’s procedure continues for those years: 220(3) (now 411(5)), 220(2A) (now 411(7)) and 220(6) (now 411(12))."),
                ("Does an appeal stop the interest?", "No. An appeal, or the Assessing Officer treating you as not in default, holds off "
                 "recovery; the interest keeps running on what is unpaid. If the appeal reduces the demand, the interest falls with it."),
                ("Is the date on the notice the start date?", "No. The 30 days run from the day the notice is served on you. For a notice "
                 "sent by email or on the portal, that is usually when it reached you; keep a record of it."),
                ("Where do I pay?", "On the e-filing portal: Pending Actions, then Response to Outstanding Demand, where you can also say "
                 "you disagree with it. Pay with the challan the portal gives for that demand."),
            ])),
        ],
        sources=[ACT, FA, RULES], verified=VERIFIED,
    )]
