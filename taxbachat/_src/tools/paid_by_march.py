"""Paid by 31 March: does it count? (round 98 G30, English only). Cheque, card, UPI, transfer or auto-debit into a tax-saving product or a tax
challan close to 31 March: which day is known to decide the year, and which is not confirmed. Script: static/t/paid-by-march.js.
Tests: tests/paid_by_march.json. march-tax-saver works out how much to put in; this page is only about the date.

Read on 28 December 2026:
  A. RBI circular of 29 March 2010, RBI/2009-10/365 (www.rbi.org.in, NotificationUser.aspx?Id=5551), on the PPF Scheme, 1968: "when a deposit is made in
     the PPF account by means of a local cheque or demand draft by the subscriber, the date of realization of the amount will be the date of deposit";
     for "all other Small Savings Schemes ... the date of encashment of the cheque is treated as the date of deposit". The 1968 scheme has since been
     replaced (PPF Scheme, 2019). The scheme and the Government Savings Promotion General Rules, 2018 could NOT be opened (nsiindia.gov.in and dea.gov.in
     blocked, indiapost.gov.in refused), so the page says "told banks in 2010, for the older scheme". The red "Withdrawn with effect from ..." line that
     tops many old RBI pages is there too (see tools/cheque_credit.py).
  B. Income Tax Department, e-Pay Tax FAQs, question 41: "In case of tax payment through Cheque/Demand Draft via Pay at Bank mode, the date of
     presentation of the instrument at the bank branch will be considered as the date of tax payment." Question 15: the challan receipt has the "Date of Payment".
     Questions 17, 24: RTGS/NEFT shows as not started until the RBI receives it; a dishonoured cheque is shown as such.
  C. SEBI Master Circular for Mutual Funds as on 20 March 2026, paragraphs 9.4.2 and 9.4.3 (pages 163 to 165): for schemes other than liquid and
     overnight funds "Closing NAV of the day on which the funds are available for utilization shall be applicable irrespective of the size and time of
     receipt of such application"; "the cut-off time for credit of funds to bank account of respective scheme shall be 3:00 pm".
  D. PFRDA circular PFRDA/2026/42/REG-PF/08 of 4 August 2026: NPS money "received by the Trustee Bank up to 1:30 PM on a Business Settlement Day, which
     are subsequently matched and booked successfully shall be considered for investment on the same day"; all channels, UPI and D-Remit included.
  E. RBI holiday list for March and April 2027 (HolidayMatrixDisplay.aspx, all offices): March 2027 has 5, 6, 10, 22, 23, 24, 25 and 26; 31 March is not
     there. 1 April 2027 is "Banks' Closing of Accounts" at most offices. 26 March is listed at 26 of them. Weekdays by the calendar: 26 March 2027 is a
     Friday, 27 March the fourth Saturday, 31 March a Wednesday. Fourth Saturdays: RBI press release of 28 August 2015, as in cheque_credit.py.
  F. Income-tax Act, 2025, Gazette text: section 123 (page 159) and section 124(3) (page 160), the amount "paid or deposited in the tax year"; section 126(1),
     (9) (pages 161, 162), health premium paid by any mode "other than cash"; section 133(1) (page 167), sums "paid by the assessee, in the tax year".
     None of these says which day counts when the money leaves on one day and lands on another. No amendment on this in the Finance Act, 2026.
C and D decide the price of the units. Neither says which day counts for the tax deduction, and the page says so. NO "latest safe day" is given: no
official source read sets one. Not read: IRDAI and NPCI texts, insurers', banks' and funds' own terms."""
import config as C

SLUG = "paid-by-31-march-checker"
VERIFIED = "2026-12-28"
END = C.DEADLINES["mar31"]["iso"]

RBI10 = ("Reserve Bank of India: PPF, reckoning the date of deposit by cheque, 29 March 2010 (RBI/2009-10/365)", "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=5551&Mode=0")
EPAY = ("Income Tax Department: e-Pay Tax FAQs, questions 15, 17, 24 and 41", "https://www.incometax.gov.in/iec/foportal/help/e-PayTax-faqs")
SEBI = ("SEBI: Master Circular for Mutual Funds as on 20 March 2026, paragraphs 9.4.2 and 9.4.3",
        "https://www.sebi.gov.in/legal/master-circulars/mar-2026/master-circular-for-mutual-funds_100491.html")
PFRDA = ("PFRDA: same-day investment of NPS contributions up to 1:30 pm, 4 August 2026", "https://www.pfrda.org.in/w/same-day-investment-of-nps-contributions-received-by-trustee-bank-up-to-1-30-pm")
HOL = ("Reserve Bank of India: bank holidays, March and April 2027", "https://www.rbi.org.in/Scripts/HolidayMatrixDisplay.aspx")
ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): sections 123, 124, 126 and 133", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")

# SEBI's and PFRDA's cut-off times (C, D). VERIFY.md has the row.
DATA = dict(mf="3 pm", nps="1:30 pm", end=END)
CSS = ".pm-l{margin:6px 0 0;padding-inline-start:20px}.pm-l li{margin:4px 0}.tt.pm-t th,.tt.pm-t td{text-align:start;white-space:normal}"


def tools(ui):
    fs, sel, date, tool = ui.fs, ui.sel, ui.date, ui.tool
    form = (fs("The payment",
               sel("what", "What are you paying into?", [("ppf", "PPF, Sukanya or another post office scheme"), ("elss", "ELSS tax-saving mutual fund"), ("nps", "NPS"),
                                                         ("fd", "Tax-saver fixed deposit"), ("life", "Life insurance premium"), ("health", "Health insurance premium"),
                                                         ("don", "Donation to a charity"), ("tax", "Income tax itself")])
               + sel("how", "How are you paying?", [("chq", "Cheque or demand draft"), ("upi", "UPI"), ("card", "Debit or credit card"), ("net", "Net banking, NEFT or RTGS"),
                                                    ("auto", "Auto-debit or SIP")]))
            + fs("The dates",
                 date("pd", "Date you pay", "For a cheque, the day you hand it in")
                 + date("got", "Date it reached them", "From the passbook, statement or receipt. Leave blank if you don’t know yet")))
    return [dict(
        slug=SLUG, group="tax", also=["invest", "money"], order=73, who=["salaried", "inv", "senior", "biz"],
        name="Does my payment count by 31 March?",
        title="PPF cheque on 31 March: does it count?",
        blurb="Paying close to 31 March by cheque, card, UPI or a fund order? See which day matters, what is not certain, and what proof to keep.",
        keywords=["ppf cheque 31 march counts", "ppf deposit last date cheque clearing", "elss units allotted in april", "nps contribution 31 march", "80c payment date 31 march",
                  "insurance premium paid 31 march", "upi payment 31 march tax", "sip 31 march 80c", "credit card premium 31 march", "tax challan cheque date"],
        h1="Paid near 31 March: does it count for this year?",
        desc="Cheque, card, UPI or fund order near 31 March? See which date counts for PPF, ELSS, NPS, insurance or tax, and what is not certain.",
        lede="The day you pay and the day the money lands can be on two sides of 31 March. Pick what you are paying into, how, and the dates. You see what is known, and what to do about the rest.",
        form=form, script="t/paid-by-march.js", scripts=["t/eq-common.js"], css=CSS, data=DATA,
        example={"what": "ppf", "how": "chq", "pd": "2027-03-31", "got": "2027-04-02"},
        empty="Choose what you are paying into and enter the date you pay.",
        out_title="Does it count?",
        assume="The payment goes through and is not returned. The product is one that gives you a deduction. Most of these deductions count only in the old regime.",
        small="Information, not advice. Not connected with any bank, fund, insurer or government office.",
        next=[("march-tax-saver", "How much room is left to save tax?"),
              ("cheque-credit-time-checker", "When will my cheque clear?", "en"),
              ("year-end-31-march-planner", "All your dates before 31 March", "en"),
              ("tax-year-of-this-money", "Money coming in, not going out? Which year", "en")],
        sections=[
            ("What we could confirm", ui.table(["Payment", "The day that matters", "How sure?"], [
                ["PPF or post office scheme, by cheque", "The day the cheque clears", "RBI told banks this in 2010, for the older PPF scheme. We could not open today’s rules"],
                ["Income tax, by cheque at the bank", "The day you hand the cheque to the bank", "The Income Tax Department’s FAQ says so"],
                ["ELSS fund", "Units get the price of the day the fund has your money, by " + DATA["mf"], "SEBI sets this for the price. It does not say which day counts for tax"],
                ["NPS", "Invested the same day if its bank has your money by " + DATA["nps"] + " on a working day", "PFRDA sets this for investing. It does not say which day counts for tax"],
                ["Insurance, fixed deposit, donation", "Not confirmed", "The Act says only “paid” or “deposited” in the tax year"],
                ["Card, UPI, transfer, auto-debit", "Not confirmed", "We found no official line for a payment that lands after 31 March"],
            ], "pm-t") + "<p>So the careful rule is simple. Have the money <b>reach</b> them by 31 March, not just leave you.</p>"),
            ("Why we give no “last safe day”", "<p>No official page we could read sets one. Each bank, fund and insurer has its own closing time, and a payment can fail. Pay as early in March as you can. "
             "Then there is time to pay again if something goes wrong.</p>"),
            ("The last week of March 2027", ui.bullets([
                "31 March 2027 is a Wednesday. It is not on RBI’s list of bank holidays for that month, as we read it on 28 December 2026.",
                "Friday 26 March is a bank holiday in many places. Banks also close on Saturday 27 March, a fourth Saturday, and on Sunday.",
                "1 April 2027 is the banks’ yearly closing day in most places. So money that misses 31 March may not move until 2 April.",
                "Holidays differ by city. Check your own bank’s list.",
            ])),
            ("A worked example", "<p>Say Meena gave a ₹50,000 cheque for her PPF account on Wednesday, 31 March 2027, and it was cleared on Friday, 2 April. By the rule RBI told banks in 2010, the deposit is dated 2 April. "
             "So it likely counts for <b>2027-28</b>, not 2026-27. Had she given the cheque on 10 March and had it clear on 11 March, both days would be in 2026-27.</p>"),
            ("Questions", ui.faq([
                ("Money left my account on 31 March. The fund shows 2 April. Can I claim it?", "We found no official line that settles this. The Act says “paid or deposited in the tax year”. Your proof of payment helps you, but the statement shows April. "
                 "Ask the fund which year its tax statement will show, and ask an adviser before you claim."),
                ("I paid the premium by credit card. Is the card bill date what matters?", "We found no official line on it. The usual proof is the insurer’s receipt, so make sure its date is on or before 31 March."),
                ("Can I pay in cash on the last day?", "Not for health insurance: a premium paid in cash gives no deduction (section 126). A preventive check-up is the exception. For the others, ask first."),
                ("My cheque bounced in April.", "Then nothing was paid. Pay again; it counts from the new payment."),
                ("I missed it. What now?", "It can still count for the new tax year. Do not change dates on any paper. The " + tool("march-tax-saver", "March tax saver") + " shows what the gap costs."),
            ])),
        ],
        sources=[RBI10, EPAY, SEBI, PFRDA, HOL, ACT], verified=VERIFIED,
    )]
