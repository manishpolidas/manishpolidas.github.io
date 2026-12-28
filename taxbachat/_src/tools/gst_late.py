"""GST late fee and interest for one late return (round 87 D28, English only). Script: static/t/gst-late.js. Tests: tests/gst_late.json.

Read on 27 December 2026:
  CGST Act, 2017, section 47(1) (India Code, handle 539220): "shall pay a late fee of one hundred rupees for every day during which such failure
    continues subject to a maximum amount of five thousand rupees". Section 50 (handle 539253): (1) "interest at such rate, not exceeding eighteen
    per cent., as may be notified"; proviso, for a return furnished after the due date, interest "shall be payable on that portion of the tax which
    is paid by debiting the electronic cash ledger", "except where such return is furnished after commencement of any proceedings under section 73
    or section 74 or section 74A"; (2) "from the day succeeding the day on which such tax was due to be paid".
  Notification 13/2017-Central Tax (India Code, handle 501325): sub-section (1) of section 50, 18 per cent.
  cbic-gst.gov.in, Notifications 19/2021 (GSTR-3B), 20/2021 (GSTR-1), 21/2021 (GSTR-4), Central Tax: fee waived above 250 (nil), 1,000 (turnover to
    1.5 crore), 2,500 (to 5 crore) for tax periods from June 2021; GSTR-4 250 (nil) and 1,000 from 2021-22. Each is the CGST half.
  PIB PRID 1722578 (43rd Council): the combined caps, with 10,000 above 5 crore. PIB relid 188255: 25 a day, 10 if no tax, for GSTR-1, 3B and 4
    "under CGST and an equal amount under SGST".
  PIB PRID 2320934 (57th Council, 8 October 2026), item 15: "waiver of late fee on delayed filing of return under section 39(1) ... turnover up to
    Rs. 5 crore ... if the said delayed return is filed by the end of the month in which it was due". Notifications "alone shall have the force of law".
  PIB PRID 2027982 (53rd Council), item 9: money in the cash ledger on the due date left out of the interest (rule 88B).
Not read: the notification for the October 2026 waiver, if any; the amended rule 88B; the 365-day year is an assumption."""

SLUG = "gst-late-fee-interest-calculator"
VERIFIED = "2026-12-27"

# Rupees, CGST half only; the SGST half is equal. Sources in the docstring; VERIFY.md has the row.
LAW = dict(day=25, dayNil=10, capNil=250, caps={"s": 1000, "m": 2500, "b": 5000}, cap4=1000, rate=18, year=365,
           start="2021-07-01", start4="2022-04-01", waiver="2026-10-08")

ACT = ("CGST Act, 2017 (India Code): section 47, late fee", "https://indiacode.gov.in/handle/123456789/539220")
ACT50 = ("CGST Act, 2017 (India Code): section 50, interest on tax paid late", "https://indiacode.gov.in/handle/123456789/539253")
N13 = ("Notification 13/2017-Central Tax (India Code): interest at 18%", "https://indiacode.gov.in/handle/123456789/501325")
N19 = ("Notification 19/2021-Central Tax (CBIC): most you pay for GSTR-3B", "https://cbic-gst.gov.in/pdf/central-tax/notfctn-19-central-tax-english-2021.pdf")
N20 = ("Notification 20/2021-Central Tax (CBIC): most you pay for GSTR-1", "https://cbic-gst.gov.in/pdf/central-tax/notfctn-20-central-tax-english-2021.pdf")
N21 = ("Notification 21/2021-Central Tax (CBIC): most you pay for GSTR-4", "https://cbic-gst.gov.in/pdf/central-tax/notfctn-21-central-tax-english-2021.pdf")
DAILY = ("Press Information Bureau: the late fee for each day", "https://www.pib.gov.in/newsite/PrintRelease.aspx?relid=188255")
C43 = ("Press Information Bureau: 43rd GST Council meeting, late fee limits", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=1722578")
C57 = ("Press Information Bureau: 57th GST Council meeting, October 2026", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2320934")
C53 = ("Press Information Bureau: 53rd GST Council meeting, money already in the cash ledger", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2027982")


def tools(ui):
    fs, fld, sel, seg, date, chk = ui.fs, ui.fld, ui.sel, ui.seg, ui.date, ui.chk
    form = (
        fs("The late return",
           sel("ret", "Which return?", [("3b", "GSTR-3B (summary and tax)"), ("1", "GSTR-1 (sales details)"), ("4", "GSTR-4 (composition, yearly)")])
           + seg("nil", "Is it a nil return?", [("no", "No"), ("yes", "Yes")], "GSTR-1: no sales. GSTR-3B or GSTR-4: no tax due at all, even from credit")
           + sel("band", "Your turnover in the year before", [("s", "Up to ₹1.5 crore"), ("m", "Above ₹1.5 crore, up to ₹5 crore"), ("b", "Above ₹5 crore")],
                 "All your GST numbers under one PAN. Not used for GSTR-4")
           + date("due", "Due date", "Use the extended date if there was one")
           + date("filed", "Date you filed it", "Leave blank if not yet: we count to today"))
        + fs("The tax", fld("tax", "Tax paid in cash with this GSTR-3B", "The part credit did not cover. All heads together", ""))
        + ui.opt("More details",
                 fld("led", "Money already in your cash ledger on the due date", "And used to pay this return", "")
                 + chk("waived", "The late fee for this return has been waived", "Only if you have seen it on the GST portal or in a notification")
                 + chk("proc", "The tax officer had already started a case for this period", "Interest then runs on tax paid from credit too")
                 + fld("itc", "Tax paid from input credit", "Needed only if you ticked the box above", "")))
    return [dict(
        slug=SLUG, group="business", order=46, who=["biz"],
        name="GST late fee and interest calculator",
        title="GST late fee and interest calculator",
        blurb="Filed GSTR-3B, GSTR-1 or GSTR-4 late? See the late fee with its upper limit, and the interest on tax paid late.",
        desc="GSTR-3B, GSTR-1 or GSTR-4 filed late? Enter the dates, turnover and cash tax to see the late fee with its upper limit and the 18% interest.",
        keywords=["gst late fee", "gstr-3b late fee", "gstr 3b penalty", "gst interest calculator", "gstr-1 late fee", "gstr-4 late fee", "nil return late fee",
                  "gst return late filing", "18% interest gst", "gst late fee kitni lagegi"],
        h1="GST return filed late: what will it cost?",
        lede="A late GST return can cost two things: a fee for every day, up to a limit, and interest on the tax you paid late. Enter the dates to see both.",
        form=form, script="t/gst-late.js", scripts=("t/eq-common.js",), data=LAW,
        example={"ret": "3b", "nil": "no", "band": "s", "due": "2026-07-20", "filed": "2026-08-19", "tax": "100000"},
        empty="Enter the due date of the late return.",
        out_title="What the delay costs",
        next=[("gst-due-dates", "Every GST due date this year"),
              ("gst-itc-calculator", "How much credit you can use, and the cash left to pay"),
              ("business-cash-flow-planner", "Plan the cash for your next GST payment", "en"),
              ("gst-year-end-checklist", "GST jobs before 1 April", "en"),
              ("gst-notice-explainer", "Got a GST notice? See what it means", "en")],   # round-91
        assume="One return at a time. The day after the due date is day one, and the day you file is counted. Interest is simple, on a year of 365 days.",
        small="Information, not advice. Not connected with the GST department. The GST portal works out the final amount.",
        sections=[
            ("The late fee", ui.table(["Return", "Each day", "Most you pay"], [
                ["GSTR-3B or GSTR-1, turnover up to ₹1.5 crore", "₹50", "₹2,000"],
                ["The same, above ₹1.5 crore up to ₹5 crore", "₹50", "₹5,000"],
                ["The same, above ₹5 crore", "₹50", "₹10,000"],
                ["GSTR-4", "₹50", "₹2,000"],
                ["Any of these, nil return", "₹20", "₹500"],
            ]) + "<p>Half is central (CGST) and half is state (SGST). Section 47 of the CGST Act allows more. These lower amounts come from government notifications. "
             "They apply to periods from June 2021, and to GSTR-4 from the year 2021-22.</p>"),
            ("The interest", "<p>Section 50 of the CGST Act and its notification set 18% a year on tax paid late. In a late return it runs only on the part paid from your cash ledger, "
             "not the part paid from credit. If the officer had already started a case for that period, it runs on both.</p>"
             "<p>A nil return has a fee but no interest.</p>"),
            ("A worked example", "<p>Asha’s shop has a turnover of ₹80 lakh. Her GSTR-3B was due on 20 July. She files on 19 August, 30 days late, and pays ₹1,00,000 in cash.</p>"
             + ui.table(["", "Working", "Amount"], [
                 ["Late fee", "30 days × ₹50", "₹1,500"],
                 ["Interest", "₹1,00,000 × 18% × 30 ÷ 365", "₹1,479"],
                 ["Total", "", "<b>₹2,979</b>"]])),
            ("A waiver that may be on its way", "<p>In October 2026 the GST Council recommended no late fee for a business with turnover up to ₹5 crore if the late return is filed by "
             "the end of the month in which it was due. It becomes law only by a notification. We had not found one by 27 December 2026, so the fee is still counted here. "
             "Check the GST portal. If it has started, tick the waiver box.</p>"),
            ("What to do now", ui.bullets([
                "<b>File soon.</b> The fee stops growing at its limit, but interest does not.",
                "<b>Nothing to report?</b> File the nil return anyway. The fee runs on it too.",
                "<b>Several months pending?</b> Each return has its own fee. Work them out one by one, oldest first.",
                "<b>Check the portal’s figure</b> before you pay, and keep a copy.",
            ])),
            ("Questions", ui.faq([
                ("Is there a penalty too?", "The late fee and interest are what this page works out. A notice for unpaid tax can bring a penalty as well. See a GST adviser if you get one."),
                ("I put the money in my cash ledger on time but filed late.", "In June 2024 the GST Council recommended leaving that money out of the interest. We have not read the final rule. "
                 "Enter it under More details to leave it out, and check the portal."),
                ("Do GSTR-9 or GSTR-7 work the same way?", "No. They have their own fees, so they are not included here."),
                ("What about late tax under the composition scheme?", "That tax is paid each quarter with CMP-08, not with GSTR-4. So only the fee is shown for GSTR-4. Late quarterly tax can carry interest too."),
                ("Can I claim credit for the late fee?", "We have not checked that here. Ask your accountant."),
            ])),
        ],
        sources=[ACT, ACT50, N13, N19, N20, N21, DAILY, C43, C57, C53], verified=VERIFIED,
    )]
