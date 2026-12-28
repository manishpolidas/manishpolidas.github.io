"""GST for registered businesses: input tax credit and cash to pay, the return calendar, e-invoice and e-way bill
checks, and exports. GST is a separate tax from income tax. Scripts: static/t/gstb-lib.js (shared), gstx-itc.js,
gstx-due.js, gstx-einv.js, gstx-export.js. See _src/TOOLS.md."""

VERIFIED = "2026-12-09"

S_16 = ("CGST Act, 2017, section 16: eligibility and conditions for input tax credit (CBIC)",
        "https://taxinformation.cbic.gov.in/content/html/tax_repository/gst/acts/2017_CGST_act/active/chapter5/section16_v1.00.html")
S_17 = ("CGST Act, 2017, section 17: apportionment of credit and blocked credits (CBIC)",
        "https://taxinformation.cbic.gov.in/content/html/tax_repository/gst/acts/2017_CGST_act/active/chapter5/section17_v1.00.html")
S_49 = ("CGST Act, 2017, section 49: payment of tax and utilisation of input tax credit (CBIC)",
        "https://taxinformation.cbic.gov.in/content/html/tax_repository/gst/acts/2017_CGST_act/active/chapter10/section49_v1.00.html")
S_R42 = ("CGST Rules, 2017, rules 42 and 43: reversal of credit for exempt supplies (CBIC)", "https://www.cbic.gov.in/")
S_R88A = ("CGST Rules, 2017, rule 88A: order of utilisation of input tax credit (CBIC)", "https://www.cbic.gov.in/")
S_PORTAL = ("GST portal: returns, due dates and advisories", "https://www.gst.gov.in/")
S_NEWS = ("GST portal: news and updates (advisories on return filing and time limits)", "https://www.gst.gov.in/newsandupdates")
S_EINV = ("E-invoice portal: thresholds, exemptions and the 30-day reporting limit", "https://einvoice1.gst.gov.in/")
S_EWB = ("E-way bill portal: rules, validity and state notices", "https://ewaybillgst.gov.in/")
S_IGST = ("IGST Act, 2017, section 2(6): export of services, and section 16: zero-rated supply (CBIC)", "https://www.cbic.gov.in/")
S_LUT = ("GST portal user manual: furnishing a Letter of Undertaking",
         "https://tutorial.gst.gov.in/userguide/refund/Furnishing_of_Letter_of_Undertaking_for_Export_of_Goods_or_Services.htm")

RATES = [("18", "18%"), ("5", "5%"), ("40", "40%"), ("3", "3% (gold, silver)"), ("1.5", "1.5% (cut and polished diamonds)"),
         ("0.25", "0.25% (rough diamonds)"), ("0", "0% (nil rated)"), ("12", "12% (before 22 Sep 2025)"), ("28", "28% (before 22 Sep 2025)")]


def tools(ui):
    E, fld, seg, sel, chk, fs, opt = ui.E, ui.fld, ui.seg, ui.sel, ui.chk, ui.fs, ui.opt
    L = lambda s, t: ui.tool(s, t)
    notgst = "GST is a separate tax from income tax, paid and filed on the GST portal."

    # ------------------------------------------------------------------ input tax credit
    cats = [("veh", "Motor vehicles (not for resale, transport or driving training)"), ("food", "Food, drink, outdoor catering"),
            ("club", "Club membership, health or fitness"), ("cosm", "Beauty treatment, cosmetic or plastic surgery"),
            ("cab", "Rent-a-cab, life or health insurance (where blocked)"), ("works", "Works contract or building construction"),
            ("pers", "Personal use or consumption"), ("gift", "Free gifts, samples, lost or written-off goods"),
            ("trav", "Employee holiday or home-travel benefits"), ("dem", "Tax paid on a demand for fraud"), ("oth", "Other blocked credit")]
    itc_form = (
        ui.rep("out", "Your sales in the month (output tax)",
               fld("val_{i}", "Value of sales", "Before GST", "10,00,000")
               + sel("rate_{i}", "GST rate", RATES, pick="18")
               + sel("typ_{i}", "Sold to", [("intra", "A buyer in your state (CGST and SGST)"), ("inter", "Another state or an export with IGST (IGST)")], pick="intra"),
               label="Rate", add="Add another rate", least=1, most=8,
               note="One row for each rate and each kind of sale. Add reverse-charge tax and cess separately; this tool leaves them out.")
        + fs("Credit shown in your GSTR-2B", fld("i2b", "IGST", "From the ITC available part of the statement", "0")
             + fld("c2b", "CGST", "", "0") + fld("s2b", "SGST", "", "0"))
        + ui.rep("blk", "Blocked credit in that statement (section 17(5))",
                 sel("cat_{i}", "What it was for", cats, pick="food") + fld("amt_{i}", "GST on it", "The total tax on those bills", "0")
                 + sel("bt_{i}", "Kind of tax", [("cs", "CGST and SGST"), ("igst", "IGST")], pick="cs"),
                 label="Blocked item", add="Add another blocked item", least=1, most=8,
                 note="Credit the Act does not allow, even though it shows in GSTR-2B.")
        + opt("Sales that are exempt: rules 42 and 43",
              fld("exempt", "Exempt and non-taxable sales this month", "Such as interest, residential rent, exempt goods", "0")
              + fld("total", "All sales this month, taxable and exempt", "Total turnover, the figure the rule calls F", "0")
              + fld("xi", "Credit on inputs used only for exempt sales: IGST", "All of this is reversed", "0")
              + fld("xc", "CGST", "", "0") + fld("xs", "SGST", "", "0")
              + fld("ci", "Credit on inputs used for both taxable and exempt sales: IGST", "Reversed in the proportion exempt ÷ total", "0")
              + fld("cc", "CGST", "", "0") + fld("cs", "SGST", "", "0")
              + fld("cap", "Tax paid on capital goods used for both", "Spread over 60 months under rule 43", "0"))
        + opt("Bills you have not paid for 180 days",
              fld("unp", "GST on bills unpaid beyond 180 days", "Credit taken, supplier still not paid", "0")
              + fld("udays", "Days since the 180th day", "For the interest at 18% a year", "0", dec=True))
        + opt("Credit brought forward",
              fld("oi", "IGST", "Balance in your electronic credit ledger", "0") + fld("oc", "CGST", "", "0") + fld("os", "SGST", "", "0")))
    itc = dict(
        slug="gst-itc-calculator", group="business", order=40,
        next=[("gst-due-dates", "When to file and pay"), ("e-invoice-e-way-bill-checker", "E-invoice and e-way bill"),
              ("gst-late-fee-interest-calculator", "Return filed late? The fee and interest", "en")],  # round-87 gst-late-fee-interest-calculator
        name="GST input tax credit and cash to pay calculator",
        blurb="For one month: output tax, credit from GSTR-2B, blocked credit, reversals, the set-off order and the cash left to pay under each head.",
        desc="GST input tax credit and cash to pay calculator for a month: output tax, GSTR-2B credit, blocked "
             "credit, reversals, set-off order and cash left per head.",
        keywords=["itc", "input tax credit", "gstr-3b", "set off", "17(5)", "blocked credit", "rule 42", "rule 43", "180 days", "gstr-2b", "cash ledger"],
        h1="GST input tax credit calculator",
        lede="Enter your sales for the month and the credit in your GSTR-2B. It takes off the credit the law blocks, reverses what you can’t keep, "
             "sets the rest off in the order GST requires, and shows the cash to pay under IGST, CGST and SGST. " + notgst,
        form=itc_form, script="t/gstx-itc.js", scripts=("t/gstb-lib.js",),
        example={"val_1": "1000000", "rate_1": "18", "typ_1": "intra", "i2b": "20000", "c2b": "30000", "s2b": "30000",
                 "cat_1": "food", "amt_1": "6000", "bt_1": "cs"},
        related=["gst-input-tax-credit", "gst-composition-scheme"], layout="stack", out_title="This month’s GST",
        empty="Enter your sales for the month and the credit in your GSTR-2B.",
        assume="Reverse charge, cess, tax deducted at source and interest on late payment of tax are left out. Rule 42 is worked for one month and rule 43 as a simple monthly share; the yearly true-up is for you and your CA.",
        sections=[
            ("How it works", ui.steps([
                ("Output tax", "Value of each sale × its rate. Sales in your own state carry CGST and SGST, half each; sales to another state carry IGST."),
                ("Credit you can take", "The credit in GSTR-2B, plus any brought forward, less blocked credit under section 17(5)."),
                ("Reversals", "Credit used only for exempt sales is reversed in full. Credit used for both taxable and exempt sales is reversed in the proportion exempt ÷ total turnover (rule 42). Credit on capital goods used for both is reversed monthly over 60 months (rule 43). Credit on a bill unpaid after 180 days is reversed, with interest at 18% a year."),
                ("Set-off order", "IGST credit pays IGST first, then CGST and SGST in any order. CGST credit pays CGST, then IGST. SGST credit pays SGST, then IGST. CGST credit never pays SGST, nor the reverse."),
                ("Cash", "What the credit can’t cover goes in cash, per head, with GSTR-3B."),
            ])),
            ("Worked example", f"<p>You sell ₹10,00,000 of goods in your state at 18%: output tax ₹90,000 CGST and ₹90,000 SGST. GSTR-2B shows IGST ₹20,000, CGST ₹30,000 and SGST ₹30,000, of which ₹6,000 (₹3,000 CGST and ₹3,000 SGST) is for a staff lunch. That ₹6,000 is blocked, so you can use ₹20,000 IGST, ₹27,000 CGST and ₹27,000 SGST. The IGST credit has no IGST to pay, so it goes against CGST and SGST. Credit used is ₹74,000 against ₹1,80,000 of tax: cash to pay ₹1,06,000.</p>"),
            ("Credit the law blocks, section 17(5)", ui.bullets([
                "<b>Motor vehicles</b> for up to 13 people, unless you sell them, use them to carry passengers or goods for hire, or train drivers.",
                "<b>Food, drink and outdoor catering</b>, beauty treatment, health services, cosmetic surgery, club membership and health or fitness, rent-a-cab and life or health insurance, and employee travel benefits: blocked, except where you give the same kind of service onward or the law forces you to provide it.",
                "<b>Building work</b>: works contracts and construction of a building you keep, other than plant and machinery.",
                "<b>Personal use</b>, free gifts and samples, goods lost, stolen or written off.",
                "Tax paid under the composition scheme, and tax paid on a demand for fraud or wilful misstatement."])),
            ("Common mistakes", ui.bullets([
                "Taking all of GSTR-2B as credit. Credit that is blocked or not yours still shows up there.",
                "Forgetting the 180-day rule: paying the supplier late means giving the credit back with interest.",
                "Using CGST credit to pay SGST. The Act doesn’t allow it.",
                "Using only the month’s ratio for rule 42 and never doing the yearly adjustment.",
                f"Ignoring the cash rule. With taxable sales above ₹50 lakh in a month, a minimum 1% of output tax usually has to be paid in cash (rule 86B). Check the exceptions. See {L('gst-due-dates', 'GST due dates')}."])),
            ("Questions", ui.faq([
                ("Can I use IGST credit to pay CGST and SGST?", "Yes, but only after it has been used on the IGST you owe. The remaining IGST credit may then go against CGST and SGST in any order you choose. This calculator tries both orders and shows the one that leaves less cash."),
                ("What is the 180-day rule?", "If you haven’t paid a supplier within 180 days of the invoice date, you add back the credit you took, with interest at 18% a year. You may take it again when you pay."),
                ("Is credit lost if I forget to claim it?", "Credit for a financial year must be claimed by 30 November after the year ends, or the date of the annual return if earlier. Beyond that it is lost."),
                ("Do I need a CA for rules 42 and 43?", "If you have exempt sales alongside taxable ones, yes. The yearly working, interest and the exact credit on capital goods need your books."),
            ])),
        ],
        sources=[S_16, S_17, S_49, S_R42, S_R88A, S_PORTAL], verified=VERIFIED)

    # ------------------------------------------------------------------ due dates
    states = [("", "Pick your state")] + sorted(ui.C.STATES.items(), key=lambda x: x[1])
    # round-96 F38: turnover, scheme and (quarterly filers only) state; gstx-due.js shows each box to the kinds that need
    # it. Job work and "Count from" keep their names in a fold, which tools.js opens when a link or saved figures use them.
    due_form = fs("Your GST registration",
                  '<div data-gst-for="reg qrmp">'
                  + seg("size", "Turnover last year", [("small", "Up to ₹5 crore"), ("big", "Above ₹5 crore")])
                  + "</div>"
                  + sel("kind", "Which kind of taxpayer", [("reg", "Regular, files every month"), ("qrmp", "Regular, files quarterly (QRMP)"),
                                                          ("comp", "Composition taxpayer"), ("tds", "Deducts tax at source (GSTR-7)"),
                                                          ("ecom", "E-commerce operator (GSTR-8)"), ("isd", "Input service distributor (GSTR-6)"),
                                                          ("nonres", "Non-resident taxable person (GSTR-5)")], pick="reg")
                  + '<div data-gst-for="qrmp" hidden>'
                  + sel("state", "Your state", states, "Decides the quarterly GSTR-3B date", p="state") + "</div>")
    due_form += ui.opt("Job work, or another day",
                       '<div data-gst-for="reg qrmp">' + chk("jw", "I send goods for job work", "Adds Form ITC-04") + "</div>"
                       + ui.date("asof", "Count from", "Leave blank to use today"))
    late = ui.table(
        ["Return", "Late fee a day", "No tax to pay", "Most you pay"],
        [["GSTR-1 and GSTR-3B", "₹50 (₹25 CGST + ₹25 SGST)", "₹20 a day", "₹2,000 up to ₹1.5 crore turnover; ₹5,000 above that to ₹5 crore; ₹10,000 above ₹5 crore. Nil returns: ₹500"],
         ["GSTR-4 (composition)", "₹50", "₹20 a day", "₹2,000"],
         ["GSTR-9 annual return", "₹50 up to ₹5 crore; ₹100 for ₹5 to ₹20 crore; ₹200 above", "", "0.04% of turnover for the first two; 0.5% above ₹20 crore"],
         ["Tax paid late", "Interest at 18% a year", "", "24% a year on credit wrongly claimed and used"]])
    due = dict(
        slug="gst-due-dates", group="business", order=45,
        next=[("gst-itc-calculator", "Work out input tax credit"), ("advance-tax-calculator", "Advance tax on your income"),
              ("gst-late-fee-interest-calculator", "Filed late? The fee and interest", "en")],  # round-87 gst-late-fee-interest-calculator
        name="GST due dates 2026-27",
        blurb="Your GST return calendar for tax year 2026-27 by taxpayer type and state, the next due date, late fees and a calendar file.",
        keywords=["gstr-1", "gstr-3b", "qrmp", "iff", "cmp-08", "gstr-4", "gstr-9", "gstr-9c", "itc-04", "gstr-7", "gstr-8", "late fee", "due date"],
        h1="GST due dates 2026-27",
        lede="See your next three GST dates, and save the rest of the year to your phone’s calendar. " + notgst,
        form=due_form, script="t/gstx-due.js", scripts=("t/gstb-lib.js",),
        example={"kind": "reg", "size": "small", "asof": "2026-12-09"},
        related=["gst-input-tax-credit", "gst-composition-scheme", "gst-registration-threshold"], layout="stack", out_title="Your GST calendar",
        empty="Pick your kind of taxpayer to see the calendar.",
        assume="The dates in the CGST Rules, with no extension for any month. Weekends and holidays don’t move a due date. ITC-04 is shown quarterly above ₹5 crore and half-yearly below; check it on the portal.",
        sections=[
            ("The dates in short", ui.table(["Return", "Who", "Due"],
                [["GSTR-1", "Monthly filers", "11th of the next month"], ["IFF and GSTR-1", "Quarterly filers (QRMP)", "13th of the month after the month or quarter"],
                 ["GSTR-3B", "Monthly filers", "20th of the next month"],
                 ["GSTR-3B", "QRMP, group 1 states", "22nd of the month after the quarter"], ["GSTR-3B", "QRMP, group 2 states", "24th of the month after the quarter"],
                 ["PMT-06", "QRMP, first two months of a quarter", "25th of the next month"], ["CMP-08", "Composition", "18th after each quarter"],
                 ["GSTR-4", "Composition", "30 June after the year (30 April up to 2023-24)"], ["GSTR-7, GSTR-8", "Tax deducted or collected at source", "10th of the next month"],
                 ["GSTR-9, GSTR-9C", "Regular taxpayers", "31 December after the year; 9C needs turnover above ₹5 crore"],
                 ["ITC-04", "Job work", "25th after the quarter or half-year"]])
             + "<p>Group 1 states and union territories for QRMP: Chhattisgarh, Madhya Pradesh, Gujarat, Maharashtra, Karnataka, Goa, Kerala, Tamil Nadu, Telangana, Andhra Pradesh, Dadra and Nagar Haveli and Daman and Diu, Puducherry, Andaman and Nicobar Islands and Lakshadweep. Every other state is group 2.</p>"),
            ("Late fees and interest", late + "<p>Interest runs from the day after the due date on the tax you pay in cash. A late fee is charged for each day until you file. Amnesty schemes have waived fees for some years; check the portal.</p>"),
            ("What changed in 2025-26", ui.bullets([
                "<b>Three-year limit.</b> GSTR-1, GSTR-3B, GSTR-9 and some other returns can’t be filed on the portal after three years from the due date. The portal enforces this from 2025; the law dates from the Finance Act, 2023. A return beyond three years needs the officer’s approval.",
                "<b>Locked values.</b> In GSTR-3B the tax and credit figures drawn from GSTR-1 and GSTR-2B are no longer editable. To change a figure, amend it in GSTR-1A or the source return.",
                "<b>Reporting e-invoices.</b> From 1 April 2025, taxpayers with turnover of ₹10 crore or more can’t report invoices older than 30 days. See "
                + L("e-invoice-e-way-bill-checker", "the e-invoice and e-way bill checker") + "."])),
            ("Common mistakes", ui.bullets([
                "Paying the tax late, and filing on time. Interest is charged on the tax unpaid, not the return.",
                "Missing the quarterly date because you pay monthly under QRMP. The PMT-06 is due on the 25th.",
                "Not filing a nil return. A fee still applies.",
                "Skipping GSTR-9 when turnover is above ₹2 crore. It is optional only up to ₹2 crore."])),
            ("Questions", ui.faq([
                ("Can I change from monthly to quarterly filing?", "If turnover was up to ₹5 crore in the last year you may choose quarterly filing (QRMP) on the portal. You still pay tax every month."),
                ("What if a due date falls on a Sunday?", "The date does not move automatically. File on or before the previous working day."),
            ])),
        ],
        sources=[S_PORTAL, S_NEWS, ("CBIC: notifications on late fee and due dates", "https://cbic-gst.gov.in/")], verified=VERIFIED)

    # ------------------------------------------------------------------ e-invoice and e-way bill
    ei_form = (
        fs("E-invoicing", fld("aato", "Highest yearly turnover since 2017-18", "All your GSTINs under one PAN together, in any year", "6,00,00,000")
           + sel("cat", "Are you in an exempt category?", [("none", "No"), ("bank", "Insurer, bank or financial institution (including NBFC)"),
                                                           ("gta", "Goods transport agency"), ("pax", "Passenger transport service"),
                                                           ("cine", "Multiplex cinema (admission)"), ("sez", "SEZ unit"),
                                                           ("govt", "Government department or local authority"), ("comp", "Composition taxpayer")], pick="none")
           + sel("sup", "The sale", [("b2b", "To a registered business"), ("exp", "An export"), ("sezs", "To an SEZ unit or developer"),
                                     ("b2c", "To a consumer or unregistered buyer")], pick="b2b"))
        + fs("E-way bill", fld("val", "Value of the goods being moved", "Invoice value including GST", "75,000")
             + seg("mv", "Moving", [("inter", "To another state"), ("intra", "Within your state")])
             + fld("dist", "Distance in km", "Between the place of supply and delivery", "450", dec=True)
             + chk("odc", "Over-dimensional cargo", "Too big for a normal truck")
             + chk("exg", "On the exempt goods list", "Such as some fresh produce, or goods moved in hand carts")))
    ei = dict(
        slug="e-invoice-e-way-bill-checker", group="business", order=50,
        next=[("gst-due-dates", "GST due dates"), ("gst-itc-calculator", "Work out input tax credit")],
        name="E-invoice and e-way bill checker",
        blurb="Do you need e-invoices (turnover above ₹5 crore), an e-way bill (consignment above ₹50,000) and how many days the bill stays valid.",
        desc="E-invoice and e-way bill checker: do you need e-invoices (turnover above ₹5 crore) or an e-way bill "
             "(consignment above ₹50,000), and how long it is valid.",
        keywords=["e-invoice", "irn", "e-way bill", "ewb", "50000", "5 crore", "30 days", "validity", "200 km"],
        h1="E-invoice and e-way bill checker",
        lede="Check whether e-invoicing applies to you, whether a consignment needs an e-way bill, and how long the bill is valid for the distance. Fill either part. " + notgst,
        form=ei_form, script="t/gstx-einv.js", scripts=("t/gstb-lib.js",),
        example={"aato": "60000000", "cat": "none", "sup": "b2b", "val": "75000", "mv": "inter", "dist": "450"},
        related=["gst-registration-threshold", "gst-input-tax-credit"], out_title="Your answer",
        empty="Enter your yearly turnover, or the value of the goods, to start.",
        assume="The ₹5 crore e-invoice limit from 1 August 2023, the ₹50,000 e-way bill value and validity of 200 km a day (20 km for over-dimensional cargo). State rules for movement within a state vary.",
        sections=[
            ("E-invoicing in short", ui.bullets([
                "It applies if your turnover went above ₹5 crore in any year from 2017-18 onwards. It stays on even if turnover falls.",
                "It covers sales to registered businesses, exports, supplies to SEZs, and credit and debit notes for them. Sales to consumers don’t need it.",
                "Exempt: insurers, banks and financial institutions including NBFCs, goods transport agencies, passenger transport services, multiplex cinema admission, SEZ units, government departments and local authorities. Composition taxpayers do not issue e-invoices.",
                "You report each invoice on the invoice registration portal and get an invoice reference number (IRN) and a QR code. With turnover of ₹10 crore or more, an invoice can’t be reported more than 30 days after its date."])),
            ("E-way bill in short", ui.bullets([
                "Needed when goods worth more than ₹50,000 move by road, rail, air or ship, by you, the buyer or a transporter.",
                "Valid for one day for every 200 km or part of it. Over-dimensional cargo gets one day for every 20 km or part. It runs to midnight of the last day.",
                "Inside a state, each state decides: some use ₹1 lakh, some exempt more goods. Check yours.",
                "No bill for goods on the exempt list or moved by hand or animal cart."])),
            ("Worked example", "<p>A manufacturer with turnover of ₹6 crore sells to a registered dealer in another state: it must issue an e-invoice. The invoice value is ₹75,000, above ₹50,000, so an e-way bill is needed. The distance is 450 km: 450 ÷ 200 is 2.25, rounded up to 3 days. For over-dimensional cargo, 450 ÷ 20 is 22.5, rounded up to 23 days.</p>"),
            ("Common mistakes", ui.bullets([
                "Counting only this year’s turnover. The limit looks at every year from 2017-18.",
                "Issuing a paper invoice when e-invoicing applies: the invoice is not valid for your buyer’s credit without an IRN.",
                "Reporting an invoice late once turnover is ₹10 crore or more.",
                "Moving goods without a bill because each invoice is under ₹50,000 when one vehicle carries several."])),
            ("Questions", ui.faq([
                ("Does the ₹50,000 include GST?", "Yes, the value of the consignment is the invoice value including tax."),
                ("Can the bill be extended?", "Yes, the person in charge of the goods can extend validity close to expiry if the goods are delayed. Check the portal for the time window."),
            ])),
        ],
        sources=[S_EINV, S_EWB, ("CBIC: e-invoice and e-way bill notifications", "https://cbic-gst.gov.in/")], verified=VERIFIED)

    # ------------------------------------------------------------------ export
    ex_form = (
        seg("kind", "What you sell abroad", [("services", "Services"), ("goods", "Goods")])
        + fs("Section 2(6): the five tests for an export of services",
             chk("c1", "You are located in India", on=True) + chk("c2", "Your client is located outside India", on=True)
             + chk("c3", "The place of supply is outside India", "For most services it is where the client is", on=True)
             + chk("c4", "Payment comes in convertible foreign exchange", "Or in rupees where the RBI allows it", on=True)
             + chk("c5", "You and the client are not just two establishments of the same person", on=True))
        + fs("For goods", chk("gleft", "The goods are taken out of India", on=True))
        + fs("Your GST position", chk("reg", "I am registered for GST", on=True) + chk("lut", "I have filed a LUT for this year")
             + fld("val", "Value of the invoice", "In rupees, at the rate of exchange on the day", "5,00,000")
             + fld("rate", "IGST rate", "", "18", dec=True, val="18")))
    ex = dict(
        slug="gst-export-checker", group="business", order=55,
        next=[("gst-itc-calculator", "Work out input tax credit"), ("gst-due-dates", "GST due dates"),
              ("gst-lut-renewal-checker", "Need a new LUT this April? Check", "en")],
        name="GST export checker",
        blurb="Is your service an export under the IGST Act, LUT or IGST with a refund, the papers to keep, and a note on goods.",
        keywords=["export of services", "lut", "rfd-11", "zero rated", "firc", "freelancer", "igst refund", "foreign client"],
        h1="GST export checker",
        lede="Check the five tests that make a service an export, then see whether to bill under a LUT or pay IGST and claim a refund. " + notgst,
        form=ex_form, script="t/gstx-export.js", scripts=("t/gstb-lib.js",),
        example={"kind": "services", "val": "500000", "rate": "18"},
        related=["export-services-under-lut", "gst-registration-threshold", "gst-input-tax-credit"], out_title="Your answer",
        empty="Choose the tests that apply to you.",
        assume="That the place of supply follows your client. Services with their own place-of-supply rule, such as work on goods in India or property in India, need a closer look.",
        sections=[
            ("The five tests", ui.steps([
                ("1. You are in India", "Your place of business is in India."),
                ("2. The client is outside India", "Where the client is established, not where they pay from."),
                ("3. The place of supply is outside India", "For most services it is the client’s location; some have their own rule."),
                ("4. Payment in foreign exchange", "In convertible foreign exchange, or in Indian rupees where the RBI allows it."),
                ("5. Not the same person", "You and the client are not merely establishments of one person, such as a branch and its head office."),
            ])),
            ("LUT or pay IGST", ui.bullets([
                "<b>LUT.</b> File Form RFD-11 on the GST portal once a financial year, before your first export invoice. You invoice with no IGST. Your credit builds up and you can claim a refund of it.",
                "<b>Pay IGST.</b> You charge IGST at the usual rate, pay it, and claim a refund after the money arrives. Cash is tied up until the refund.",
                "If foreign payment doesn’t arrive within the time the rules allow, IGST becomes payable with interest."])),
            ("Papers to keep", ui.bullets(["The export invoice, with the LUT mention.", "The bank’s foreign inward remittance certificate (FIRC) or advice for every payment.",
                                          "The LUT acknowledgement.", "The contract or email that shows the client and the service."])),
            ("Freelancers with foreign clients", f"<p>Register once your turnover passes the limit, or earlier if you want to claim credit. File the LUT, issue invoices without GST, file GSTR-1 and GSTR-3B (or the quarterly versions), and keep the bank advices. For income tax on the same income see the {L('freelancer-tax-calculator', 'freelancer tax calculator')}.</p>"),
            ("Exports of goods in outline", ui.bullets(["The goods must leave India. The shipping bill is your proof.", "Ship under a LUT with no IGST, or pay IGST and have it refunded automatically from the shipping bill data.",
                                                      "Keep the bill of lading or airway bill and the bank realisation certificate."])),
            ("Common mistakes", ui.bullets(["Starting to bill before filing the LUT: IGST is then due.", "Missing the LUT for the new year on 1 April.",
                                           "Treating a supply as an export when the place of supply is in India.", "Mixing the client’s sister company in India into the invoice."])),
            ("Questions", ui.faq([
                ("Do I need GST registration to export services?", "Usually yes: a service exported is an inter-state supply. Services up to ₹20 lakh yearly (₹10 lakh in some states) are exempt from registration."),
                ("Are intermediary services an export now?", "Since the Finance Act, 2026 the old intermediary rule is gone from the IGST Act, so such services may qualify. Check the current text for your case."),
            ])),
        ],
        sources=[S_IGST, S_LUT, S_PORTAL], verified=VERIFIED)
    return [itc, due, ei, ex]
