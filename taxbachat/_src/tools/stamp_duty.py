"""Stamp duty and registration calculator (round 87 D21, English only). Script: static/t/stamp-duty.js. Tests: tests/stamp_duty.json.

No state rate, cap or concession is shipped: state sites could not be reached, so each one is a field the visitor fills in. The TDS
line calls TB.calc["property-purchase-tds-calculator"] (static/t/tdsp-prop.js); no TDS rate or limit is typed here.

Read on India Code (indiacode.gov.in) on 27 December 2026:
  Indian Stamp Act, 1899 (central text), section 17 (PDF page 13): "All instruments chargeable with duty and executed by any person in
    India shall be stamped before or at the time of execution"; section 29(c) (page 17): "in the case of a conveyance ... by the grantee",
    which applies "in the absence of an agreement to the contrary". States amend this Act or have their own.
  Registration Act, 1908, section 23 (PDF page 9): "no document other than a will shall be accepted for registration unless presented for
    that purpose to the proper officer within four months from the date of its execution", subject to sections 24, 25 and 26.
Gazette text of the Income-tax Act, 2025: section 402(9) (page 426) "consideration for transfer of any immovable property" includes club
  membership, car parking, electricity or water facility, maintenance and advance fees and similar charges; Schedule XV (page 564): "stamp
  duty, registration fee and other expenses for the purpose of transfer of such house property to the assessee"."""

SLUG = "stamp-duty-registration-calculator"
VERIFIED = "2026-12-27"

STAMP = ("Indian Stamp Act, 1899 (India Code): section 17, when to stamp; section 29, who pays. States have their own changes",
         "https://indiacode.gov.in/handle/123456789/492365")
REG = ("Registration Act, 1908 (India Code): section 23, four months to register", "https://indiacode.gov.in/handle/123456789/492356")
ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 393(1) Table serial number 3(i) on page 399; section 402(9) on page 426; "
       "Schedule XV on page 564", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")


def tools(ui):
    fs, fld, sel, seg, chk = ui.fs, ui.fld, ui.sel, ui.seg, ui.chk
    form = (fs("The home",
               fld("price", "Price agreed", "", "80,00,000")
               + fld("sdv", "Circle value", "Also called ready reckoner, guideline or stamp duty value. From your state’s website", "0"))
            + fs("Your state’s rates",
                 seg("who", "Who is buying?", [("m", "Man"), ("w", "Woman"), ("j", "Joint")], "Some states charge women less")
                 + fld("duty", "Stamp duty, %", "The normal rate, with any city or metro duty your state lists as a percentage", "0", dec=True)
                 + fld("dutyw", "Stamp duty for a woman, %", "Blank if your state has no lower rate", "0", dec=True)
                 + fld("dutyj", "Stamp duty for joint buyers, %", "Blank if it is the normal rate", "0", dec=True)
                 + fld("regp", "Registration, %", "Blank if it is a fixed fee", "0", dec=True)
                 + fld("regcap", "Highest registration fee", "Blank if your state has no upper limit", "0"),
                 "We do not list state rates, because we could not check them. Copy them from your state’s registration department website.")
            + ui.opt("More costs, loan and TDS",
                     sel("base", "Duty is charged on", [("high", "The higher of price and circle value"), ("price", "The price"), ("sdv", "The circle value")])
                     + fld("sur", "Surcharge or cess, %", "If your state adds one", "0", dec=True)
                     + seg("surb", "That surcharge is a percentage of", [("duty", "The duty"), ("val", "The value")])
                     + fld("regf", "Fixed registration or scanning fees", "In rupees", "0")
                     + fld("oth", "Lawyer, papers, agent", "In rupees", "0")
                     + fld("chg", "Parking, club, maintenance paid to the seller", "If not in the price already", "0")
                     + fld("gst", "GST to the builder", "In rupees, from the builder’s bill", "0")
                     + fld("loan", "Home loan amount", "", "0")
                     + seg("res", "The seller is", [("res", "Resident in India"), ("nri", "Non-resident (NRI)")])
                     + chk("nopan", "The seller has not given a PAN")))
    return [dict(
        slug=SLUG, group="money", order=17, who=["home"],
        name="Stamp duty and registration calculator",
        title="Stamp duty and registration charges calculator",
        blurb="Registry charges for a flat, house or plot at your state’s rates, the TDS to hold back, and the total cash you need.",
        desc="Stamp duty and registration calculator: enter your state’s rates to see the registry charges on a flat, the TDS to hold back and the total cash needed.",
        keywords=["stamp duty", "stamp duty calculator", "registration charges", "registry charges", "registry charges for flat", "flat registration cost", "circle rate",
                  "ready reckoner", "stamp duty for women", "registry ka kharcha", "sale deed charges", "house registration fees"],
        h1="Stamp duty and registration charges",
        lede="Buying a flat, house or plot? Copy the rates from your state’s website and see the registry charges, and the total cash you need to have ready.",
        form=form, script="t/stamp-duty.js", scripts=["t/tdsp-common.js", "t/tdsp-prop.js"],
        example={"price": "8000000", "sdv": "7500000", "who": "m", "duty": "6", "dutyw": "4", "regp": "1", "regcap": "50000", "oth": "20000", "loan": "6000000"},
        empty="Enter the price and your state’s rates.",
        out_title="What you pay",
        next=[("home-purchase-path", "Buying a home: the cash you need and the steps in order", "en"),  # round-90
              ("property-purchase-tds-calculator", "The TDS on each payment, and when to deposit it"),
              ("property-buyer-checklist", "The buyer’s full tax checklist"),
              ("flat-area-price-comparer", "Compare two flats at their full cost", "en"),
              ("emi-calculator", "The EMI on your loan")],
        assume="Every state rate, limit and fee is what you enter. The TDS is this site’s property purchase TDS sum for a resident seller.",
        small="Information, not advice. The sub-registrar’s office decides the final amount.",
        sections=[
            ("A worked example", "<p>Ravi buys a flat for ₹80 lakh. Its circle value is ₹75 lakh. The rates here are made up: 6% duty, and 1% registration up to ₹50,000.</p>"
             + ui.table(["Step", "Sum", "Amount"], [
                 ["Duty", "6% of ₹80,00,000, the higher value", "₹4,80,000"],
                 ["Registration", "1% is ₹80,000, held to the highest fee", "₹50,000"],
                 ["Lawyer and papers", "", "₹20,000"],
                 ["Charges on top", "", "₹5,50,000"],
                 ["Total cash", "₹80,00,000 + ₹5,50,000", "₹85,50,000"]])
             + "<p>With a ₹60 lakh loan he needs ₹25,50,000 of his own. He holds back ₹80,000 of the price as TDS and pays it to the government, so the seller gets "
             "₹79,20,000. The total does not change.</p>"),
            ("Where to find the rates", ui.bullets([
                "Your state’s registration department (often named IGR, or registration and stamps) lists the duty, the fee and the circle values. Many have their own calculator.",
                "Look for the rate for your city or village, your type of home and your kind of deed. These can differ within a state.",
                "Lower rates for women or joint buyers may come with conditions, such as a limit on the value or on selling soon. Read them first.",
                "The papers for a flat from a builder and for a resale may be charged at different times. Ask which are due on the day."])),
            ("Rules that help", ui.bullets([
                "<b>Who pays:</b> under the central Stamp Act the buyer does, unless you and the seller agree otherwise (section 29).",
                "<b>When:</b> the deed is to be stamped before or when it is signed (section 17), then presented for registration within four months of signing (section 23, "
                "Registration Act). Late cases have their own rules. Your state may have changed these, so check.",
                "<b>TDS:</b> the parking, club and maintenance charges you pay the seller count with the price (section 402(9), Income-tax Act, 2025)."])),
            ("Questions", ui.faq([
                ("Why don’t you fill in my state’s rate?", "We could not check the state websites, and a wrong rate can leave you short on the day. The rate on your state’s own page is the one to use."),
                ("Can I save tax on the stamp duty?", "In the old regime, stamp duty and registration for a house can count towards the yearly limit in section 123 (old 80C), in the year you pay. The "
                 + ui.tool("home-loan-tax-calculator", "home loan tax calculator") + " covers it. The new regime does not allow it."),
                ("Will the bank’s loan cover these charges?", "Usually not. Banks normally leave stamp duty and registration out of the cost they lend against. Ask yours, and plan to pay them from your savings."),
                ("What if the price is below the circle value?", "The duty is often charged on the higher one, which is how this page starts. A large gap can also mean income tax for you and the seller."),
                ("Are my figures sent anywhere?", "No. The sums run in your browser.")])),
        ],
        sources=[STAMP, REG, ACT], verified=VERIFIED,
    )]
