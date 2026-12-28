"""Flat price comparer (round 84, D22): up to three flats by their real cost per carpet square foot.

Every price, charge and GST rate is the visitor's input; no market price or tax rate is stated as a fact. Script:
static/t/flat-compare.js, with static/t/label-swap.js. Tests: tests/flat_compare.json. English only.
"""

VERIFIED = "2026-12-27"
ACT = ("Income-tax Act, 2025: Schedule XV, paragraph 3(a)(iv), stamp duty and registration fee on buying a home (Gazette page 564)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")

BASIS = [("sup", "Super built-up"), ("blt", "Built-up"), ("cpt", "Carpet")]


def tools(ui):
    fld, seg, fs = ui.fld, ui.seg, ui.fs

    def one(p):
        return (fld(f"{p}_name", "Name (optional)", "Your own label, such as the tower or the area", "", kind="text")
                + seg(f"{p}_pm", "The price is", [("tot", "For the whole flat"), ("sqft", "Per sq ft")])
                + fld(f"{p}_price", "Price, before GST", "The total, or the rate per sq ft if you chose that", "60,00,000")
                + seg(f"{p}_bas", "The quoted area is", BASIS, "Ask if the advert does not say")
                + fld(f"{p}_area", "Quoted area, sq ft", "The area in the advert or price list", "1,200", dec=True)
                + fld(f"{p}_cpt", "Carpet area, sq ft", "The floor space inside, from the agreement or floor plan", "800", dec=True)
                + fld(f"{p}_load", "Or the loading, %", "Only if you don't know the carpet area: how much bigger the quoted area is than the carpet area", "", dec=True)
                + fld(f"{p}_gst", "GST on the price, %", "From the seller's cost sheet. Blank if none is charged", "", dec=True)
                + fld(f"{p}_chg", "Extra charges", "Parking, club, floor rise, legal and the like, in rupees", "0")
                + fld(f"{p}_cgst", "GST on the extra charges, %", "From the cost sheet. Blank if none", "", dec=True)
                + fld(f"{p}_reg", "Stamp duty, registration, other costs", "In rupees, with brokerage if you pay it", "0"))

    form = fs("Flat 1", one("a")) + fs("Flat 2", one("b")) + ui.opt("Flat 3", one("c"), "Optional")
    return [dict(
        slug="flat-area-price-comparer", group="money", order=16, who=["home"],
        name="Flat price comparer by carpet area",
        blurb="Two or three flats side by side: the real price per carpet square foot, with GST, charges and stamp duty counted.",
        desc="Flat price comparer by carpet area: enter price, GST, parking and other charges for up to three flats and see "
             "the real price per usable square foot.",
        keywords=["carpet area", "super built-up area", "built-up area", "loading", "price per sq ft", "compare flats",
                  "which flat is cheaper", "apartment price", "flat cost sheet"],
        h1="Flat price comparer by carpet area",
        lede="One flat is quoted on super built-up area, another on carpet area. Which is cheaper? Enter each price and its "
             "extra costs. See what you really pay for each square foot you can use.",
        form=form, script="t/flat-compare.js", scripts=("t/label-swap.js",), rbar=True,
        example={"a_pm": "sqft", "a_price": "6000", "a_area": "1200", "a_cpt": "800", "a_gst": "5", "a_chg": "400000",
                 "a_cgst": "10", "a_reg": "400000",
                 "b_price": "6600000", "b_bas": "cpt", "b_area": "750", "b_chg": "200000", "b_reg": "400000"},
        empty="Enter the price and area of two flats to compare them.",
        out_title="Your flats compared",
        next=[("home-purchase-path", "Buying a home: the cash you need and the steps in order", "en"),  # round-90
              ("rent-vs-buy-calculator", "Rent or buy?"), ("home-loan-eligibility-calculator", "How big a home loan you can get"),
              ("property-buyer-checklist", "Tax checks before you buy"), ("emi-calculator", "Work out the EMI"),
              ("rent-split-and-shared-expense-calculator", "Still sharing a rented flat? Split the rent and bills"),
              ("builder-delay-interest-calculator", "Builder late with the flat? The interest due", "en"),  # round-86 builder-delay-interest-calculator
              ("stamp-duty-registration-calculator", "Registry charges and the total cash you need", "en"),  # round-87 stamp-duty-registration-calculator
              ("society-maintenance-gst-checker", "Is GST due on the society maintenance?", "en"),  # round-94 society-maintenance-gst-checker
              ("flat-gst-checker", "Is the builder charging the right GST?", "en")],  # round-95 flat-gst-checker
        assume="It counts only the costs you enter and treats every carpet square foot as equal.",
        small="Information, not advice. Check areas and charges in the agreement before you pay.",
        sections=[
            ("The three areas", ui.table(["Area", "What it usually means"], [
                ["Carpet area", "The floor space inside the flat: what you can put a carpet on. The smallest figure."],
                ["Built-up area", "Carpet area plus the walls, and often the balcony."],
                ["Super built-up area", "Built-up area plus a share of the lobby, stairs, lifts and other common space. The largest figure."],
            ]) + "<p>Sellers do not all measure the same way. Go by the definition and the figure in the agreement for sale. "
                 "Area in square metres? Multiply by 10.764 to get square feet.</p>"),
            ("A worked example", "<p>These prices and GST rates are made up to show the sum.</p>" + ui.steps([
                ("Flat 1 looks cheaper", "It is quoted at ₹6,000 a sq ft on 1,200 sq ft super built-up: ₹72,00,000. GST at an "
                 "example 5% adds ₹3,60,000. Charges of ₹4,00,000 with 10% GST add ₹4,40,000. Stamp duty and registration "
                 "are ₹4,00,000. In all, ₹84,00,000."),
                ("Flat 2 looks dearer", "It is ₹66,00,000 for 750 sq ft carpet: ₹8,800 a sq ft. No GST is charged. Charges are "
                 "₹2,00,000 and stamp duty and registration ₹4,00,000. In all, ₹72,00,000."),
                ("Divide by carpet area", "Flat 1 has 800 sq ft of carpet area: ₹84,00,000 ÷ 800 = ₹10,500. Flat 2: ₹72,00,000 ÷ "
                 "750 = ₹9,600. Flat 2 is cheaper by ₹900 for every square foot you can use."),
            ])),
            ("Things to check", ui.bullets([
                "<b>Same costs for each flat.</b> If one cost sheet has parking and the other does not, ask, or the comparison is unfair.",
                "<b>GST.</b> Whether it is charged, and at what rate, depends on the flat and the seller. Use the figure on the "
                "written cost sheet and ask what it is charged on.",
                "<b>Loading.</b> Here it is the extra over carpet area: 1,200 quoted on 800 carpet is 50%. Some sellers work it out "
                "on the larger area, which gives a smaller figure. Ask for the carpet area instead.",
                "<b>A ready flat and one being built are not the same.</b> Waiting can mean rent and loan interest together. Add "
                "those to the other costs if you want them counted.",
                "<b>Tax on the purchase.</b> Stamp duty and registration on a home may count as a deduction in the old regime: see "
                + ui.tool("home-loan-tax-calculator", "the home loan tax calculator") + ". A buyer may also have to deduct TDS: see "
                + ui.tool("property-purchase-tds-calculator", "TDS on buying property") + ".",
            ])),
            ("Questions", ui.faq([
                ("Is the cheapest per square foot the best buy?", "Not always. Location, floor, light, the builder's record and the "
                 "total you can afford matter too. This answers one question: which flat gives more usable space for the money."),
                ("I only know the super built-up area. What can I do?", "Enter the loading if the seller tells you. The carpet area is "
                 "then an estimate. Ask for the exact carpet area in writing before you decide."),
                ("Are my figures sent anywhere?", "No. The sums run in your browser and figures are saved only there. Start again "
                 "clears them."),
            ])),
        ],
        sources=[ACT], verified=VERIFIED,
    )]
