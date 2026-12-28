"""GST before 1 April: what a registered business does at the year end (round 91 E18, English only). Layout and script:
tools/life_path.py, static/t/life-path.js; hook static/t/gst-year-end.js. Tests: tests/gst_year_end.json.

Read on 27 December 2026. RULE below holds every figure of this page.
  CGST Act as on 1 November 2026 (India Code item 1f98f6d0-ec9d-42f0-bd50-dc34d25998e1): section 10(1) proviso, limit "not exceeding one crore
    and fifty lakh rupees"; 10(2)(c) no "inter-State outward supplies of goods or services"; 10(3) the option "shall lapse with effect from the
    day on which his aggregate turnover during a financial year exceeds the limit"; 16(2) second proviso "within a period of one hundred and
    eighty days from the date of issue of invoice", credit "paid by him along with interest payable under section 50", not for reverse charge;
    16(4) "after the thirtieth day of November following the end of financial year ... or furnishing of the relevant annual return, whichever is earlier".
  CGST Rules, CBIC copy "As on 24.09.2021": rule 3(3) CMP-02 "prior to the commencement of the financial year", ITC-03 "within a period of sixty days
    from the commencement"; 5(2) no "fresh intimation every year"; 6(2) CMP-04 "within seven days"; 46(b) and 49 "a consecutive serial number not
    exceeding sixteen characters ... unique for a financial year"; 61A(1) "from the 1st day of the second month of the preceding quarter till the
    last day of the first month of the quarter"; 61A(2) above 5 crore, monthly from the next quarter; 96A(1) a bond or LUT "prior to export".
  Later text: Maharashtra GST Rules as on 25 February 2025 (India Code handle 570520), the state's matching rules: 3(3), 46(b), 61A the same; 37(1)
    now "pay or reverse ... proportionate to the amount not paid ... while furnishing the return in FORM GSTR-3B for the tax period immediately
    following the period of one hundred and eighty days"; 37(2) credit can be taken again once paid.
  Circular 8/8/2017-GST (handle 497013): "The LUT shall be valid for the whole financial year in which it is tendered"; Notification 37/2017-CT.
  PIB PRID 2320934 (8 October 2026), 57th GST Council: no change to these dates among its recommendations; new amendment steps from the April 2027 return.
NOT read: the CGST Rules after September 2021 as a Central copy, the central notification on who may file quarterly (a UP circular of
17 November 2020, handle 601896, gives "up to 5 crore rupees in the preceding financial year"), and when the portal opens the new year's LUT."""
from tools.life_path import path, step

VERIFIED = "2026-12-27"
SLUG = "gst-year-end-checklist"
RULE = dict(comp=15000000, quarterly=50000000, payDays=180)

ACT = ("CGST Act, 2017, as on 1 November 2026 (India Code): sections 10 and 16", "https://indiacode.gov.in/items/1f98f6d0-ec9d-42f0-bd50-dc34d25998e1")
RULES = ("CGST Rules, 2017 (CBIC copy as on 24 September 2021): rules 3 to 6, 46, 49, 61A and 96A", "https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf")
MH = ("Maharashtra GST Rules as on 25 February 2025 (India Code): the state’s matching rules, with rule 37 as changed in 2022", "https://indiacode.gov.in/handle/123456789/570520")
LUT = ("Circular 8/8/2017-GST (India Code): a letter of undertaking lasts one financial year", "https://indiacode.gov.in/handle/123456789/497013")
UP = ("Uttar Pradesh circular of 17 November 2020 (India Code): who can file quarterly", "https://indiacode.gov.in/handle/123456789/601896")
C57 = ("Press Information Bureau, 8 October 2026: 57th GST Council meeting", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2320934")

STEPS = [
    step("sum", "Add up your sales for the year", "Count all sales in India under your PAN, taxed or not, without the GST. The other answers depend on it.",
         ("business-limits-meter", "See how close you are to each limit"), days=7),
    step("leave", "Tell the GST portal you have left composition", "Normal GST starts from the day your sales crossed the limit. File Form CMP-04 within seven days of it.",
         ("gst-composition-calculator", "Check the limit for your trade"), when={"out": True}, days=0),
    step("bill", "Pay the supplier, or give back the credit", "If the bill is still unpaid after this date, pay back {crW} with interest in your next GSTR-3B. Once you pay the supplier, you can take the credit again.",
         ("gst-itc-calculator", "Work out the credit and interest"), q={"unp": "$bcr"}, when={"bill": True}, val="billIso", law=True),
    step("opt", "Opt for the composition scheme", "File Form CMP-02 before {nyW}. Miss it, and an existing business usually waits a full year.",
         ("gst-composition-calculator", "Is it cheaper for you, and do you qualify?"), q={"turn": "$turn"}, when={"opt": True}, val="yeIso", law=True),
    step("stay", "Check you still fit the composition scheme", "You do not file a fresh form each year. But the limit is lower in some states and for services, and you cannot sell to other states.",
         ("gst-composition-calculator", "Check the conditions"), q={"turn": "$turn"}, when={"stay": True}, val="yeIso"),
    step("lut", "File a new letter of undertaking (LUT)", "The one you have ends with {fy}. File the new one before your first export on or after {nyW}.",
         ("gst-export-checker", "Does your sale count as an export?"), when={"lut": True}, val="yeIso"),
    step("month", "Move to monthly returns", "Once the year’s sales pass ₹5 crore, quarterly filing ends from the next quarter.",
         ("gst-due-dates", "See the monthly dates"), when={"month": True}, val="nyIso"),
    step("series", "Start a new set of bill numbers", "A number must not repeat within a financial year. Use up to 16 letters, digits, dashes or slashes, such as {eg}.",
         ("freelancer-invoice-maker", "Make a bill"), val="nyIso"),
    step("einv", "Check if you now need e-invoices", "It depends on your highest yearly sales so far.",
         ("e-invoice-e-way-bill-checker", "Check your turnover"), q={"aato": "$turn"}, when={"reg": True}, val="nyIso"),
    step("due", "File the last return of {fy} on time", "Match it with your sales book and bank before you send it.",
         ("gst-due-dates", "Find your due date"), q={"kind": "$kind"}, say="In April"),
    step("freq", "Choose monthly or quarterly returns", "For April to June you can switch from {febW} up to this date, if your last return is filed. To stay as you are, do nothing.",
         ("gst-due-dates", "Compare the dates"), when={"freq": True}, val="aprIso", law=True),
    step("itc03", "Give back credit on your stock (Form ITC-03)", "Due within 60 days of the new year starting. We count {nyW} as day one, to be safe.",
         when={"opt": True}, val="itcIso", law=True),
    step("claim", "Take any credit you missed in {fy}", "After this date it is lost. It ends sooner if you file the annual return first.",
         ("gst-itc-calculator", "What credit can you take?"), when={"reg": True}, val="novIso", law=True),
]
STEPS[9]["plain"] = "File the last return of the year on time"
STEPS[12]["plain"] = "Take any credit you missed in the year"


def tools(ui):
    fs, fld, sel, date, chk = ui.fs, ui.fld, ui.sel, ui.date, ui.chk
    form = (fs("Your business",
               date("start", "Plan from this day", "Today is fine. We use the 31 March that comes next")
               + sel("scheme", "How do you pay GST now?", [("monthly", "Normal GST, monthly returns"), ("quarterly", "Normal GST, quarterly returns"), ("comp", "Composition scheme")], pick="monthly")
               + fld("turn", "Your sales for this financial year", "April to March, all of India, without GST. A guess is fine", "90,00,000"))
            + fs("A supplier you have not paid (optional)",
                 date("bdate", "Date on the oldest unpaid bill", "Leave blank if all are paid")
                 + fld("bcr", "GST credit you took on the unpaid part", "If half the bill is unpaid, enter half the credit", "18,000"))
            + fs("Tick what applies",
                 chk("exp", "I sell abroad or to an SEZ without charging GST") + chk("want", "I want the composition scheme next year")))
    return [path(
        ui, slug=SLUG, steps=STEPS, base="start", hook="t/gst-year-end.js", data=dict(rule=RULE), group="business", order=46, who=["biz"],
        ask="Enter the day you are planning from.",
        bands=[(14, "In the next two weeks"), (None, "After that, in date order")],
        now="Now, if it is not done",
        sub="", share="What to do in GST before the new financial year.",
        name="GST year-end checklist",
        title="GST year-end checklist: what to do before 1 April",
        blurb="Answer a few questions and get a dated GST list for the year end: LUT, composition, monthly or quarterly returns, new bill numbers and unpaid suppliers.",
        desc="GST year-end checklist: a dated list of what to do before 1 April, from LUT and composition to bill numbers and unpaid suppliers.",
        keywords=["gst year end checklist", "what to do in gst before 31 march", "lut renewal", "composition scheme opt in date", "cmp-02 last date", "qrmp opt in", "new invoice series april",
                  "180 days supplier payment itc", "itc-03", "gst new financial year", "rfd-11"],
        h1="What to do in GST before 1 April",
        lede="A few GST choices can be made only around the end of the year. Tell us how you pay GST now, and get a short list with dates.",
        form=form,
        example={"start": "2027-01-10", "scheme": "monthly", "turn": "9000000", "bdate": "2026-09-15", "bcr": "18000", "exp": "true"},
        out_title="Your year-end list",
        assume="For a business already registered for GST. One unpaid bill at a time. The 180 days are counted from the day after the bill date.",
        small="Information, not advice. Not connected with the GST department. Dates can be extended: check the GST portal before you rely on one.",
        next=[("april-new-tax-year-checklist", "Income tax: what to do on 1 April", "en"),  # round-93
              ("gst-lut-renewal-checker", "You export? See if you need a new LUT", "en"),  # round-113
              ("gst-late-fee-interest-calculator", "Already late? See the late fee and interest", "en"),
              ("year-end-31-march-planner", "Income tax: plan before 31 March"),
              ("shop-start-path", "Opening another shop? Start here", "en"),
              ("gst-notice-explainer", "Got a GST notice? See what it means", "en"),  # round-105
              ("shop-rent-gst-checker", "GST on shop or office rent: who pays", "en")],  # round-94 shop-rent-gst-checker
        sections=[
            ("A worked example", "<p>Ravi makes bags and exports some. He pays normal GST and files each month. On 10 January 2027 he has one unpaid supplier bill, dated 15 September 2026, with ₹18,000 of credit taken.</p>" + ui.bullets([
                "15 September 2026 + 180 days = <b>14 March 2027</b>. If he has not paid by then, he gives back ₹18,000 with interest in the next GSTR-3B.",
                "His LUT ends on 31 March 2027. He files a new one before his first export in April.",
                "His sales are ₹90,00,000, below ₹5 crore, so he may choose quarterly filing if he likes. The last day for that choice is in his list.",
                "From 1 April 2027 his bills start at 27-28/001."])),
            ("Why these dates matter", ui.bullets([
                "<b>LUT.</b> It lets you export without paying GST first. Without one, you give a bond, or pay the tax and claim it back.",
                "<b>Composition.</b> You pay a small share of sales, but charge no GST and take no credit.",
                "<b>Quarterly returns.</b> Four sets of returns a year, but the tax is still paid each month.",
                "<b>Unpaid suppliers.</b> Credit belongs to buyers who pay. The clock is 180 days from the bill, not from 31 March."])),
            ("Questions", ui.faq([
                ("Must my bill numbers start from 1 in April?", "The rule asks for numbers in order that do not repeat within a financial year. It does not say you must restart. Starting afresh each April is the easy way to be sure."),
                ("Do I give back credit if I paid part of the bill?", "Only for the part you have not paid. This rule does not cover purchases where you pay the GST yourself (reverse charge)."),
                ("When does the portal open the LUT form for the new year?", "We could not confirm a date. Look on the GST portal in March, and keep the receipt."),
                ("Has anything changed lately?", "The GST Council’s October 2026 meeting asked for new ways to correct returns, from the April 2027 return. Its press note does not change the dates here. "
                 "The central rules we could open are a 2021 copy, so we also read a state’s matching rules of February 2025. A later change is possible."),
                ("Is anything I enter sent or saved?", "Nothing is sent. Your answers and ticks stay in this browser until you press Start again or clear them."),
            ])),
        ],
        sources=[ACT, RULES, MH, LUT, UP, C57], verified=VERIFIED)]
