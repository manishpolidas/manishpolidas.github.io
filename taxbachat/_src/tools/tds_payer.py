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
MONTHS = ["April", "May", "June", "July", "August", "September", "October", "November", "December", "January", "February", "March"]
SMALL = ("A guide, not advice: check the rules and with a chartered accountant before you deduct. Your numbers stay in this browser.")
CSS = ".fld select{max-width:100%;min-width:0}"


def _rent(ui):
    fld, seg, sel, fs = ui.fld, ui.seg, ui.sel, ui.fs
    per = ui.rep("per", "If the rent changed (optional)", (
        fld("pm_{i}", "Months", "Months at this rent", "6", dec=True) + fld("pr_{i}", "Rent a month")),
        label="Period", add="Add a period", least=1, most=12,
        note="Fill this only if the rent changed during the year, one row per stretch, in order. It replaces the single rent above.")
    form = (
        fs("Who pays",
           seg("payer", "Who pays the rent?", [("ind", "An individual or HUF, not under tax audit"), ("biz", "A company, firm or a person under tax audit")])
           + seg("res", "Is the landlord a resident?", [("res", "Resident in India"), ("nri", "Non-resident (NRI)")]))
        + fs("The rent",
             fld("rent", "Rent a month", "Leave blank if you fill the rent-changes table below", "60,000")
             + fld("months", "Months of rent in this tax year", "From the first month below to the end of the tenancy or 31 March", "12", dec=True)
             + sel("start", "First month of rent in the tax year", [(str(i), m) for i, m in enumerate(MONTHS)], "April if the tenancy runs the whole year", pick="0")
             + fld("owners", "Landlords sharing the rent", "Co-owners who each get a share", "1", dec=True)
             + seg("pan", "Landlord’s PAN", [("y", "Valid PAN given"), ("n", "No PAN, or inoperative")]))
        + per)
    return dict(
        slug="rent-tds-calculator", group="money", also=["filing", "family"], order=62,
        name="Rent TDS calculator for tenants",
        blurb="Paying rent above ₹50,000 a month as an individual? See if you must deduct 2% TDS, how much, in which month and by when to deposit it.",
        keywords=["rent tds", "194ib", "tds on rent", "tenant", "form 141", "393", "2% tds", "landlord pan", "deduct tds on rent"],
        h1="Rent TDS calculator: do you have to deduct tax from your rent?",
        lede="An individual or HUF who pays rent above ₹50,000 a month must deduct 2% TDS from it. Enter the rent to see if it applies, the amount, "
             "the month it comes off, the net rent to pay that month and the deposit date.",
        form=form, script="t/tdsp-rent.js", scripts=("t/tdsp-common.js",),
        example={"rent": "60000", "months": "12"},
        empty="Enter the monthly rent to see whether you must deduct TDS.",
        out_title="Rent TDS, tax year 2026-27", css=CSS, small=SMALL,
        related=["claim-a-tds-refund", "check-ais-and-form-26as", "lower-tds-when-an-nri-sells-property"],
        sections=[
            ("How this is worked out", ui.steps([
                ("Test the rent", "TDS applies when the rent is above ₹50,000 a month. The rule is section 393(1), table item 2(i) of the Income-tax Act, 2025 (old section 194IB), "
                 "for an individual or HUF who is not under tax audit."),
                ("Work out the amount", "2% of the rent for the year, or 20% if the landlord gave no PAN or the PAN is inoperative (section 397)."),
                ("Pick the month", "One deduction a year: in the last month of the tenancy, or in March if the tenancy runs on. It comes out of that month’s rent. "
                 "This is how the TDS rate finder describes it; check the current rule before relying on it."),
                ("Deposit", "Within 30 days from the end of the month of deduction, by the Form 141 challan-cum-statement on the e-filing portal. No TAN is needed. "
                 "The landlord can download the TDS certificate from the TRACES portal (Form 141 FAQs 11 and 22)."),
            ])),
            ("Worked example", "<p>Rent ₹60,000 a month for all 12 months is ₹7,20,000 for the year. At 2%, the TDS is ₹14,400, deducted from March’s rent: "
             "the tenant pays the landlord ₹45,600 for March and deposits ₹14,400 by 30 April. With no PAN, 20% would be ₹1,44,000.</p>"),
            ("Edge cases", ui.bullets([
                "<b>Rent of exactly ₹50,000 a month</b> is not above the limit, so this tool shows no TDS. Check the wording in the current Act if you are on the line.",
                "<b>Rent changes in the year.</b> The table above takes each stretch. This tool tests whether any month is above ₹50,000; the rate finder states the same limit as ₹6 lakh a year. "
                "If your months straddle ₹50,000, check.",
                "<b>Tenancy ends mid-year.</b> The deduction is made in the last month of the tenancy, on the rent for the months so far.",
                "<b>Co-owners.</b> This tool tests each landlord’s share separately. Whether that is the right reading is not confirmed here: check before you rely on it.",
                "<b>NRI landlord.</b> Different rule, usually at higher rates: see the " + ui.tool("nri-property-tds-calculator", "NRI property TDS calculator") + " and the " + ui.tool("tds-rate-finder", "TDS rate finder") + ".",
                "<b>Company, firm or a person under tax audit.</b> The business rule is 10% once the rent is above ₹6 lakh a year, with a TAN, quarterly statements and a certificate. See the " + ui.tool("tds-rate-finder", "TDS rate finder") + ".",
            ])),
            ("Not confirmed on this page", ui.bullets([
                "Under the old law the 20% no-PAN deduction was limited to the last month’s rent. The tool shows that figure beside the 20% one; check the current rule.",
                "Interest for late deduction and late deposit, and any late fee for the statement. The old rates were 1% and 1.5% a month: check the current rules.",
                "Whether the deduction can be made earlier than the last month. Check the rules.",
            ])),
            ("Related calculators", ui.bullets([ui.tool("tds-rate-finder", "TDS rate finder"), ui.tool("rent-to-parents-calculator", "Rent to parents calculator"),
                ui.tool("nri-property-tds-calculator", "NRI property TDS calculator"), ui.tool("property-purchase-tds-calculator", "Property purchase TDS calculator")])),
            ("Questions", ui.faq([
                ("Do I need a TAN?", "No. An individual or HUF paying rent uses the Form 141 challan-cum-statement on the e-filing portal with their PAN."),
                ("Is TDS an extra cost for the landlord?", "No. It is the landlord’s tax paid in advance. It shows in their Form 26AS and AIS and they claim it in their return."),
                ("What if I forget?", "Deduct and deposit as soon as you can and ask a chartered accountant about interest. Unpaid TDS can also lead to the rent being disallowed as a business expense where it is a business cost."),
            ])),
        ],
        assume="Tax year 2026-27, rent paid by an individual or HUF not under tax audit to a resident landlord.",
        sources=SRC_TDS + [F141_FAQ, F141_UM], verified=VERIFIED)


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
    form = (
        fs("The property",
           fld("price", "Price you pay, in all", "As in the agreement", "75,00,000")
           + fld("sdv", "Stamp duty value", "The state’s value, from the registration papers. Optional", "0")
           + seg("land", "What is it?", [("bld", "House, flat, shop or plot"), ("agri", "Agricultural land in a rural area")])
           + seg("res", "Is the seller a resident?", [("res", "Resident in India"), ("nri", "Non-resident (NRI)")])
           + seg("basis", "Work TDS on", [("price", "The price"), ("high", "The higher of price and stamp duty value")],
                 "Cautious reading: pick the higher if you want to see that case"))
        + sellers + buyers + insts)
    return dict(
        slug="property-purchase-tds-calculator", group="money", also=["filing", "invest"], order=63,
        name="Property purchase TDS calculator for buyers",
        blurb="Buying property from a resident? See the 1% TDS on each instalment, each buyer’s share, what the seller gets and the Form 141 due dates.",
        keywords=["194ia", "tds on property", "1% tds", "buyer", "form 141", "393", "property purchase", "instalment", "stamp duty value"],
        h1="Property purchase TDS calculator: 1% TDS for buyers",
        lede="If you buy a house, flat or plot from a resident for ₹50 lakh or more, you deduct 1% of the price before you pay the seller. "
             "Enter the price, the buyers, the sellers and each payment to see the TDS, the net to the seller and the deposit date.",
        form=form, script="t/tdsp-prop.js", scripts=("t/tdsp-common.js",),
        example={"price": "7500000", "am_1": "2500000", "am_2": "2500000", "am_3": "2500000", "dt_1": "2026-12-10", "dt_2": "2027-02-10", "dt_3": "2027-04-10"},
        empty="Enter the price to see the TDS.",
        out_title="Property TDS, tax year 2026-27", css=CSS, small=SMALL,
        related=["sell-within-10-percent-of-circle-rate", "claim-a-tds-refund", "check-ais-and-form-26as", "lower-tds-when-an-nri-sells-property"],
        sections=[
            ("How this is worked out", ui.steps([
                ("Test the price", "TDS applies when the price is ₹50 lakh or more, and it is on the whole price, not just the part above ₹50 lakh. "
                 "Section 393(1), table item 3(i) of the Income-tax Act, 2025 (old section 194IA). Not for agricultural land in a rural area; not when the seller is a non-resident."),
                ("Apply the rate to each payment", "1% of each instalment, including the token and advances. If a seller has no PAN or an inoperative one, 20% on that seller’s share (section 397)."),
                ("Split it", "Each buyer deducts on their share; each seller’s share of the price is tested for PAN separately."),
                ("Deposit", "Within 30 days from the end of the month of deduction, through the Form 141 challan-cum-statement on the e-filing portal. No TAN is needed. The seller can download the TDS certificate from the TRACES portal (Form 141 FAQs 11 and 22)."),
            ])),
            ("Worked example", "<p>₹75 lakh paid in three instalments of ₹25 lakh. The price is above ₹50 lakh, so each instalment carries 1%: ₹25,000 deducted and ₹24,75,000 paid to the seller, "
             "₹75,000 in all. Two equal buyers each deduct ₹12,500 from each instalment.</p>"),
            ("Edge cases", ui.bullets([
                "<b>Price ₹49 lakh, stamp duty value ₹52 lakh.</b> The rate finder states the limit on the price. Some readings count the higher of the two; this tool defaults to the price and has a switch to show the other. "
                "Check with a chartered accountant.",
                "<b>Each buyer’s share is under ₹50 lakh, the total is above.</b> The rate finder says TDS is on the whole price, so this tool tests the whole price for every buyer. "
                "Whether the test applies per buyer is not confirmed here.",
                "<b>Non-resident seller.</b> A different rule at the capital gains rate: see the " + ui.tool("nri-property-tds-calculator", "NRI property TDS calculator") + ".",
                "<b>Agricultural land in a rural area</b> is not covered by this TDS.",
            ])),
            ("Not confirmed on this page", ui.bullets([
                "Whether the stamp duty value or the price decides the limit: see above.",
                "Whether the ₹50 lakh limit is read as ‘at least’ or ‘more than’. The rate finder reads it as ₹50 lakh or more.",
                "Interest and late fee for late deduction or deposit. The old rates were 1% and 1.5% a month: check the current rules.",
            ])),
            ("Related calculators", ui.bullets([ui.tool("tds-rate-finder", "TDS rate finder"), ui.tool("property-capital-gains-calculator", "Property capital gains calculator"),
                ui.tool("nri-property-tds-calculator", "NRI property TDS calculator"), ui.tool("rent-tds-calculator", "Rent TDS calculator")])),
            ("Questions", ui.faq([
                ("Do I need a TAN?", "No. Individuals use the Form 141 challan-cum-statement on the e-filing portal."),
                ("Who bears the TDS?", "The seller. You pay them the price less TDS, and they claim the TDS in their return."),
                ("Is it on the stamp duty value or the price?", "See the edge cases above: this tool shows both so you can compare."),
            ])),
        ],
        assume="Tax year 2026-27, buying house, flat or non-agricultural land from a resident seller.",
        sources=SRC_TDS + [F141_FAQ, F141_UM], verified=VERIFIED)


def tools(ui):
    return [_rent(ui), _prop(ui)]
