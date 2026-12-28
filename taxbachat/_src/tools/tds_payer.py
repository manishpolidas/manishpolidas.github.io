"""TDS you deduct yourself as an individual: rent-tds-calculator (tenant) and property-purchase-tds-calculator (buyer of
property from a resident). Scripts: static/t/tdsp-*.js. See _src/TOOLS.md."""

from tools.tds_tcs import SRC_TDS

VERIFIED = "2026-12-17"
# Form 141 FAQs read 17 Dec 2026: deposit "within 30 days from the end of the month" (FAQ 11), Schedule E from
# 1 October 2026 (FAQ 1), "User can download TDS certificate by logging to TDS-TRACES portal" (FAQ 22).
F141_FAQ = ("e-Filing portal: Form 141 challan-cum-statement FAQs (deposit within 30 days from the end of the month, FAQ 11; "
            "certificate from TRACES, FAQ 22)",
            "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/form-141-challan-cum-statement-deduction-tax-us-3931")
F141_UM = ("e-Filing portal: Form 141 challan-cum-statement user manual",
           "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/form-141-challan-cum-statement-deduction-tax-us-3931-UM")
# Property TDS base, read 23 Dec 2026 in the Gazette text of the Act (page 399) and section 84(a) of the Finance Act, 2026:
# 1% of the consideration or the stamp duty value, whichever is higher; TDS where either is ₹50 lakh or more (Note 3).
ACT_393 = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 393(1) Table item 3(i) and Notes 1 and 3 "
           "(old 194IA), Gazette pages 399 to 400",
           "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA26_84 = ("Finance Act, 2026, section 84(a): Note 3 to section 393(1) Table item 3 to read “serial number 3(i)”, from 1 April 2026 (Gazette)",
           "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
# Rent, read 28 Dec 2026 (round-95 F26): Gazette pages 398, 399, 421 and 430; Rules 215(1), 218(3) and 219(5) as first notified.
ACT_RENT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 393(1) Table item 2(i) and Note 1 (pages 398 to 399), "
            "397(2)(e) (page 421), 402(37) (page 430)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf#page=398")
RULES_RENT = ("Income-tax Rules, 2026, as notified on 20 March 2026 (PDF): rules 215 (Form 132), 218 and 219 (Form 141)",
              "https://www.incometaxindia.gov.in/documents/d/guest/en-notified-it-rules-2026-20-03-2026-pdf")
MONTHS = ["April", "May", "June", "July", "August", "September", "October", "November", "December", "January", "February", "March"]
SMALL = ("A guide, not advice: check the rules and with a chartered accountant before you deduct. Your numbers stay in this browser.")
CSS = ".fld select{max-width:100%;min-width:0}.rt-m{width:100%;min-height:17em;font:inherit;padding:10px;margin-block-start:8px}"

PP_CSS = ".pp-f legend{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}"  # the fold's title says it already


def _rent(ui):
    fld, seg, sel, fs = ui.fld, ui.seg, ui.sel, ui.fs
    per = ui.rep("per", "If the rent changed (optional)", (
        fld("pm_{i}", "Months", "Months at this rent", "6", dec=True) + fld("pr_{i}", "Rent a month")),
        label="Period", add="Add a period", least=1, most=12,
        note="Fill this only if the rent changed during the year, one row per stretch, in order. It replaces the single rent above.")
    # round-95 F26: three boxes first (rent, first month, move-out date); the rest is folded with its old name and default.
    # A link or saved figure that uses a folded field opens the fold (tools.js). Blank months now means "to March".
    form = (
        fs("Your rent",
           fld("rent", "Rent a month", "", "60,000")
           + sel("start", "First month of rent in the tax year", [(str(i), m) for i, m in enumerate(MONTHS)], "April if you already lived there", pick="0")
           + ui.date("mout", "Move-out date", "Leave blank if you stay past 31 March"))
        + ui.opt("Landlord abroad, no PAN, or two owners",
                 seg("res", "Is the landlord a resident?", [("res", "Resident in India"), ("nri", "Non-resident (NRI)")])
                 + seg("pan", "Landlord’s PAN", [("y", "Valid PAN given"), ("n", "No PAN, or inoperative")])
                 + fld("owners", "Landlords sharing the rent", "Co-owners who each get a share", "1", dec=True), "Change only if true")
        + ui.opt("Business tenant, or rent that changed",
                 seg("payer", "Who pays the rent?", [("ind", "An individual or HUF, not under tax audit"), ("biz", "A company, firm or a person under tax audit")],
                     "Also choose the second if your sales were above ₹1 crore, or your professional fees above ₹50 lakh, last year")
                 + fld("months", "Months of rent in this tax year", "Blank: up to the move-out date or 31 March", "12", dec=True)
                 + per, "Change only if true"))
    return dict(
        slug="rent-tds-calculator", group="money", also=["filing", "family"], order=62,
        name="Rent TDS calculator for tenants",
        blurb="Paying rent above ₹50,000 a month as an individual? See if you must deduct 2% TDS, how much, in which month and by when to deposit it.",
        keywords=["rent tds", "194ib", "tds on rent", "tenant", "form 141", "393", "2% tds", "landlord pan", "deduct tds on rent"],
        h1="Rent TDS calculator: do you have to deduct tax from your rent?",
        lede="Rent above ₹50,000 a month? You must hold back 2% as tax, once: in March, or in the month you move out. "
             "Enter the rent to see how much and the last date to pay it.",
        form=form, script="t/tdsp-rent.js", scripts=("t/tdsp-common.js",),
        example={"rent": "60000"},
        empty="Enter the monthly rent to see whether you must deduct TDS.",
        out_title="Rent TDS, tax year 2026-27", css=CSS, small=SMALL,
        next=[("rent-receipt-generator", "Make rent receipts"),
              ("tds-late-interest-fee-calculator", "Missed the date? See the interest and fee")],
        related=["claim-a-tds-refund", "check-ais-and-form-26as", "lower-tds-when-an-nri-sells-property"],
        sections=[
            ("How this is worked out", ui.steps([
                ("Test the rent", "TDS applies when the rent is above ₹50,000 a month. The rule is section 393(1), table item 2(i) of the Income-tax Act, 2025 (old section 194IB), "
                 "for an individual or HUF. The business rule applies instead if last year’s sales were above ₹1 crore, or professional fees above ₹50 lakh (section 402(37))."),
                ("Work out the amount", "2% of the rent for the year, or 20% if the landlord gave no PAN or the PAN is inoperative, but never more than the last month’s rent (section 397(2))."),
                ("Pick the month", "One deduction a year: in the last month of the tenancy, or in March if the tenancy runs on. It comes off when you pay "
                 "that month’s rent or credit it to the landlord, whichever is earlier (Note 1 under serial number 2 of the table)."),
                ("Deposit", "Within 30 days from the end of the month of deduction, by the Form 141 challan-cum-statement on the e-filing portal (rule 218 of the Income-tax Rules, 2026). No TAN is needed. "
                 "The certificate for the landlord is Form 132, due within 15 days of the Form 141 due date (rule 215). The landlord can download the TDS certificate from the TRACES portal (Form 141 FAQs 11 and 22)."),
            ])),
            ("Worked example", "<p>Rent ₹60,000 a month for all 12 months is ₹7,20,000 for the year. At 2%, the TDS is ₹14,400, deducted from March’s rent: "
             "the tenant pays the landlord ₹45,600 for March and deposits ₹14,400 by 30 April. With no PAN, 20% would be ₹1,44,000, but the deduction is limited to March’s rent, ₹60,000.</p>"),
            ("Edge cases", ui.bullets([
                "<b>Rent of exactly ₹50,000 a month</b> is not above the limit, so no TDS. The Act asks for it only where the rent “exceeds” the limit.",
                "<b>Rent changes in the year.</b> The table above takes each stretch. TDS applies if the rent for any month, or part of a month, is above ₹50,000, even when the year’s total is below ₹6 lakh.",
                "<b>Tenancy ends mid-year.</b> The deduction is made in the last month of the tenancy, on the rent for the tax year up to then. Moving out in February: deduct in February, and pay it in by 30 March.",
                "<b>Co-owners.</b> This tool tests each landlord’s share separately. Whether that is the right reading is not confirmed here: check before you rely on it.",
                "<b>NRI landlord.</b> Different rule, usually at higher rates: see the " + ui.tool("rent-to-nri-landlord-tds-calculator", "rent to NRI landlord TDS calculator") + " and the " + ui.tool("tds-rate-finder", "TDS rate finder") + ".",
                "<b>Company, firm or a person under tax audit.</b> The business rule is 10% once the rent is above ₹50,000 for a month or part of a month, with a TAN, quarterly statements and a certificate. See the " + ui.tool("tds-rate-finder", "TDS rate finder") + ".",
            ])),
            ("Not confirmed on this page", ui.bullets([
                "Interest for late deduction and late deposit, and any late fee for the statement. The old rates were 1% and 1.5% a month: check the current rules.",
                "Whether the deduction can be made earlier than the last month. Check the rules.",
            ])),
            ("Related calculators", ui.bullets([ui.tool("tds-rate-finder", "TDS rate finder"), ui.tool("rent-to-parents-calculator", "Rent to parents calculator"),
                ui.tool("nri-property-tds-calculator", "NRI property TDS calculator"), ui.tool("property-purchase-tds-calculator", "Property purchase TDS calculator"),
                ui.tool("hra-proof-reconciler", "HRA proof reconciler")])),  # round-68 hra-proof-reconciler
            ("Questions", ui.faq([
                ("Do I need a TAN?", "No. An individual or HUF paying rent uses the Form 141 challan-cum-statement on the e-filing portal with their PAN."),
                ("Is TDS an extra cost for the landlord?", "No. It is the landlord’s tax paid in advance. It shows in their Form 26AS and AIS and they claim it in their return."),
                ("What if I forget?", "Deduct and deposit as soon as you can and ask a chartered accountant about interest. Unpaid TDS can also lead to the rent being disallowed as a business expense where it is a business cost."),
            ])),
        ],
        assume="Tax year 2026-27, rent paid by an individual or HUF not under tax audit to a resident landlord.",
        sources=SRC_TDS + [F141_FAQ, F141_UM, ACT_RENT, RULES_RENT], verified="2026-12-28")


def _prop(ui):
    fld, seg, sel, fs, datef = ui.fld, ui.seg, ui.sel, ui.fs, ui.date
    sellers = ui.rep("sell", "Sellers", (
        fld("ss_{i}", "Share of the price (%)", "Blank: shared equally", "100", dec=True)
        + seg("sp_{i}", "PAN", [("y", "Valid PAN"), ("n", "No PAN or inoperative")])),
        label="Seller", add="Add a seller", least=1, most=6)
    buyers = ui.rep("buy", "Buyers (you and co-buyers)", fld("bs_{i}", "Share of the price (%)", "Blank: shared equally", "100", dec=True),
                    label="Buyer", add="Add a buyer", least=1, most=6)
    insts = ui.rep("inst", "Payments (instalments)", (datef("dt_{i}", "Date") + fld("am_{i}", "Amount")),
                   label="Payment", add="Add a payment", least=1, most=10,
                   note="Token, advance and each instalment. Blank: the whole price is paid at once, with no date.")
    # round-108 H33: price, stamp duty value and seller first, the rest folded. Every box keeps its name, default and words. The fold
    # titles and hints are words the form already has, so every language has them. A fold with a figure in it opens by itself
    # (openFilled in static/tools.js); tdsp-prop.js opens one with a second seller, buyer or payment.
    form = (
        fs("The property",
           fld("price", "Price you pay, in all", "As in the agreement", "75,00,000")
           + fld("sdv", "Stamp duty value", "The state’s value, from the registration papers. TDS is on this if it is more than the price. Blank: same as the price", "0")
           + seg("res", "Is the seller a resident?", [("res", "Resident in India"), ("nri", "Non-resident (NRI)")]))
        + ui.opt("What is it?", seg("land", "What is it?", [("bld", "House, flat, shop or plot"), ("agri", "Agricultural land in a rural area")]),
                 "Agricultural land in a rural area")
        + '<div class="pp-f">' + ui.opt("Payments (instalments)", insts) + ui.opt("Buyers (you and co-buyers)", buyers)
        + ui.opt("Sellers", sellers, "No PAN or inoperative") + "</div>")
    return dict(
        slug="property-purchase-tds-calculator", group="money", also=["filing", "invest"], order=63,
        name="Property purchase TDS calculator for buyers",
        blurb="Buying property from a resident? See the 1% TDS on each instalment, each buyer’s share, what the seller gets and the Form 141 due dates.",
        keywords=["194ia", "tds on property", "1% tds", "buyer", "form 141", "393", "property purchase", "instalment", "stamp duty value"],
        h1="Property purchase TDS calculator: 1% TDS for buyers",
        lede="If you buy a house, flat or plot from a resident and the price or the stamp duty value is ₹50 lakh or more, you deduct 1% of the higher of the two before you pay the seller. "
             "Enter the price to see the TDS and what the seller gets. Add the payments, buyers and sellers for the deposit dates and each share.",
        form=form, script="t/tdsp-prop.js", scripts=("t/tdsp-common.js",),
        example={"price": "7500000", "am_1": "2500000", "am_2": "2500000", "am_3": "2500000", "dt_1": "2026-12-10", "dt_2": "2027-02-10", "dt_3": "2027-04-10"},
        empty="Enter the price to see the TDS.",
        out_title="Property TDS, tax year 2026-27", css=CSS + PP_CSS, small=SMALL,
        related=["sell-within-10-percent-of-circle-rate", "claim-a-tds-refund", "check-ais-and-form-26as", "lower-tds-when-an-nri-sells-property"],
        sections=[
            ("How this is worked out", ui.steps([
                ("Test the price and the stamp duty value", "TDS applies when the price or the stamp duty value is ₹50 lakh or more, and it is 1% of whichever is higher, "
                 "on the whole amount, not just the part above ₹50 lakh. Section 393(1), Table item 3(i) of the Income-tax Act, 2025 (old section 194IA): "
                 "“Rate: 1% of— (a) consideration for transfer of the immovable property; or (b) stamp duty value of such property, whichever is higher” "
                 "(Gazette page 399), and Note 3: “the income-tax shall be deducted where consideration for transfer of any immovable property or the "
                 "stamp duty value of such property, is equal to or greater than fifty lakh rupees” (page 400; section 84(a) of the Finance Act, 2026 "
                 "points this Note at item 3(i) from 1 April 2026). Not for agricultural land in a rural area; not when the seller is a non-resident."),
                ("Apply the rate to each payment", "1% of each instalment, including the token and advances. Where the stamp duty value is higher, each payment’s TDS is scaled up "
                 "to it: its share of the stamp duty value. If a seller has no PAN or an inoperative one, 20% on that seller’s share (section 397)."),
                ("Split it", "Each buyer deducts on their share; each seller’s share of the price is tested for PAN separately."),
                ("Deposit", "Within 30 days from the end of the month of deduction, through the Form 141 challan-cum-statement on the e-filing portal. No TAN is needed. The seller can download the TDS certificate from the TRACES portal (Form 141 FAQs 11 and 22)."),
            ])),
            ("Worked example", "<p>₹75 lakh paid in three instalments of ₹25 lakh. The price is above ₹50 lakh, so each instalment carries 1%: ₹25,000 deducted and ₹24,75,000 paid to the seller, "
             "₹75,000 in all. Two equal buyers each deduct ₹12,500 from each instalment.</p>"),
            ("Edge cases", ui.bullets([
                "<b>Price ₹49 lakh, stamp duty value ₹52 lakh.</b> The stamp duty value is ₹50 lakh or more, so TDS applies: 1% of ₹52 lakh, ₹52,000, "
                "though you pay the seller ₹49 lakh less ₹52,000.",
                "<b>Price ₹60 lakh, stamp duty value ₹55 lakh.</b> The price is higher, so TDS is 1% of ₹60 lakh, ₹60,000.",
                "<b>Each buyer’s share is under ₹50 lakh, the total is above.</b> The limit is tested on “the aggregate of the amounts paid or payable by all "
                "the transferees to the transferor or all the transferors” (Note 1, Gazette page 399), so every buyer deducts on their share.",
                "<b>Non-resident seller.</b> A different rule at the capital gains rate: see the " + ui.tool("nri-property-tds-calculator", "NRI property TDS calculator") + ".",
                "<b>Agricultural land in a rural area</b> is not covered by this TDS.",
            ])),
            ("Not confirmed on this page", ui.bullets([
                "Interest and late fee for late deduction or deposit. The old rates were 1% and 1.5% a month: check the current rules.",
            ])),
            ("Related calculators", ui.bullets([ui.tool("tds-rate-finder", "TDS rate finder"), ui.tool("property-capital-gains-calculator", "Property capital gains calculator"),
                ui.tool("nri-property-tds-calculator", "NRI property TDS calculator"), ui.tool("rent-tds-calculator", "Rent TDS calculator")])),
            ("Questions", ui.faq([
                ("Do I need a TAN?", "No. Individuals use the Form 141 challan-cum-statement on the e-filing portal."),
                ("Who bears the TDS?", "The seller. You pay them the price less TDS, and they claim the TDS in their return."),
                ("Is it on the stamp duty value or the price?", "On whichever is higher. The Act sets the rate at “1% of— (a) consideration for transfer "
                 "of the immovable property; or (b) stamp duty value of such property, whichever is higher”, and TDS applies when either is ₹50 lakh or more "
                 "(section 393(1) Table item 3(i) and Note 3). Enter the stamp duty value and this tool uses the higher figure."),
            ])),
        ],
        assume="Tax year 2026-27, buying house, flat or non-agricultural land from a resident seller.",
        sources=[s for s in SRC_TDS if s[1] != ACT_393[1]] + [ACT_393, FA26_84, F141_FAQ, F141_UM], verified="2026-12-23")


def tools(ui):
    return [_rent(ui), _prop(ui)]
