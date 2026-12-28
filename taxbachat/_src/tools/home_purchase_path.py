"""Buying a home: the money you need of your own, and the steps in order (round 90 E8, English only). Layout and script:
tools/life_path.py, static/t/life-path.js; hook static/t/home-purchase-path.js. Tests: tests/home_purchase_path.json.

No rate is shipped: the state's charge and the GST rate are typed by the visitor. The buyer's TDS is the property purchase TDS
calculator's own sum (static/t/tdsp-prop.js). The tax checks are property-buyer-checklist, which this page links to and does not repeat.
Read on cbic-gst.gov.in on 27 December 2026 (CGST Act, updated 30 September 2020, PDF page 199), Schedule II, para 5(b): construction of a
  building intended for sale is a supply of services, "except where the entire consideration has been received after issuance of completion
  certificate, where required, by the competent authority or after its first occupation, whichever is earlier".
The GST rates on flats were read later (round 95, tools/flat_gst.py); this page still asks for the rate. NOT confirmed: any state's stamp duty or registration rate, so the page asks for it."""
from tools.life_path import path, step
from tools.stamp_duty import STAMP, ACT

VERIFIED = "2026-12-27"
SLUG = "home-purchase-path"
CGST = ("Central Goods and Services Tax Act, 2017, Schedule II, paragraph 5(b): homes sold before and after completion (CBIC copy updated to September 2020)",
        "https://cbic-gst.gov.in/pdf/CGST-Act-Updated-30092020.pdf")

STEPS = [
    step("elig", "Find out how big a loan you can get", "Do this before you fix a price.",
         ("home-loan-eligibility-calculator", "Check the loan for your income"), when={"loan": "given"}, days=-30),
    step("compare", "Compare the homes on your list by usable space", "Two flats at the same price can give very different room.",
         ("flat-area-price-comparer", "Compare flats by carpet area"), q={"a_price": "$price"}, days=-30),
    step("rera", "Look the project up on your state’s RERA website", "Check that it is listed, and note the finish date the builder gave.",
         ("builder-delay-interest-calculator", "What a late builder can owe you"), when={"bld": True}, days=-21),
    step("lawyer", "Ask a lawyer to read the papers", "They should check who owns it, old loans on it, the approvals and unpaid bills.", days=-14),
    step("rates", "Copy the duty and fee from your state’s website", "Check the lower rates too, if a woman is buying.",
         ("stamp-duty-registration-calculator", "Work out the registry charges line by line"), q={"price": "$price", "loan": "$loan"}, days=-14),
    step("value", "Compare the price with the government’s value", "A big gap can mean extra tax for you.",
         ("property-deal-value-gap-checker", "Check the gap"), q={"side": "buyer", "price": "$price"}, days=-7),
    step("own", "Keep {ownW} ready as your part of the price", "Pay it through the bank and keep every receipt.",
         ("cash-rules-checker", "Why not to pay in cash"), when={"own": "given"}, days=0),
    step("tds", "Hold back the TDS from what you pay the seller", "You pay this part to the tax office instead. It is not an extra cost.",
         ("property-purchase-tds-calculator", "The amount and last date for each payment"), q={"price": "$price"}, when={"tds": "given"}, days=0, say="With each payment"),
    step("tdsnri", "Work out the TDS before you pay a seller who lives abroad", "The rules are different and the amount can be much bigger.",
         ("nri-property-tds-calculator", "TDS when the seller is an NRI"), q={"price": "$price"}, when={"nri": True}, days=0, say="Before the first payment"),
    step("emi", "Check the EMI against your monthly money", "Try a higher interest rate too, as rates can go up.",
         ("emi-calculator", "Work out the EMI"), q={"amt": "$loan"}, when={"loan": "given"}, days=7),
    step("gst", "Keep about {gstW} for GST, and ask for a bill each time", "It is charged on each payment to the builder, so it is spread out like the price.", when={"gstAmt": "given"}, days=14, say="With each builder payment"),
    step("reg", "Keep {chgW} ready for stamp duty and registration", "Ask the registrar’s office when each one is due. Ask your bank whether the loan covers any of it; do not count on it.", when={"chg": "given"}, days=45),
    step("tax", "Go through the buyer’s tax list", "It gives the tax forms and their last dates.",
         ("property-buyer-checklist", "The buyer’s tax checklist"), q={"price": "$price", "sres": "$sres"}, days=45),
    step("proof", "Keep every bill in one file", "You will need them to lower the tax if you sell one day.",
         ("future-sale-proof-file", "Make a proof file"), q={"price": "$price"}, days=60),
    step("loantax", "See if the loan can lower your tax", "It depends on your tax regime and on when the home is ready.",
         ("home-loan-tax-calculator", "Tax benefit on a home loan"), when={"loan": "given"}, days=60),
    step("save", "Build your emergency money back up", "Buying a home can empty your savings.",
         ("emergency-fund-calculator", "How much to keep aside"), days=90),
]
for _s in STEPS:
    _p = {"own": "Keep your part of the price ready", "gst": "Keep money for GST, and ask for a bill each time", "reg": "Keep money ready for stamp duty and registration"}.get(_s["id"])
    if _p:
        _s["plain"] = _p


def tools(ui):
    fs, fld, date, chk = ui.fs, ui.fld, ui.date, ui.chk
    form = (fs("The home",
               date("sign", "When do you plan to book or sign?", "A rough date is fine")
               + fld("price", "Price of the home", "With parking and club charges, before GST", "80,00,000")
               + fld("state", "Stamp duty and registration together, %", "Add the two rates on your state’s website", "0", dec=True)
               + fld("gst", "GST, %", "From the builder’s cost sheet. Blank if none is charged", "0", dec=True))
            + fs("Your money",
                 fld("sav", "Savings you can use for this", "Leave out your emergency money", "25,00,000")
                 + fld("loan", "Home loan you expect", "Blank if none", "60,00,000"))
            + fs("Tick what applies", chk("bld", "I am buying from a builder") + chk("nri", "The seller lives abroad (NRI)")))
    r = path(
        ui, slug=SLUG, steps=STEPS, base="sign", hook="t/home-purchase-path.js", group="money", order=15, who=["home"],
        ask="Enter the date you plan to book or sign.",
        bands=[(-1, "Before you book"), (14, "When you book or sign"), (59, "By registration day"), (None, "After you buy")],
        now="Now, if it is not done",
        sub="", share="The money of my own I need to buy a home, and what to do in order.",
        name="Buying a home: cash you need and steps in order",
        title="Buying a flat? Total cost, cash needed and steps",
        blurb="The full cost of a home with stamp duty and GST, how much must come from your own pocket, and what to do in order.",
        desc="Buying a flat or house? See the total cost with stamp duty and GST, the cash you need of your own, and a dated list: loan, TDS, papers and tax.",
        keywords=["buying a flat", "buying a house checklist", "total cost of buying a flat", "home buying steps", "down payment needed", "first home buyer india", "flat kharidne ka kharcha",
                  "ghar kharidna", "hidden cost of buying a house", "cash needed to buy a house"],
        h1="Buying a home: the cash you need, and what to do in order",
        lede="A home costs more than its price. Enter a few figures to see how much must come from your own pocket, then take the steps one at a time.",
        form=form,
        example={"sign": "2027-01-15", "price": "8000000", "state": "7", "gst": "5", "sav": "2500000", "loan": "6000000", "bld": "true"},
        out_title="What you need",
        assume="Total cost is the price plus the state charge and GST, each worked on the price at the rates you enter. Brokerage, lawyer, interiors, moving and loan fees are left out.",
        small="Information, not advice. The registrar, the lender and the builder’s papers decide the final amounts.",
        next=[("rent-vs-buy-calculator", "Not sure yet? Rent or buy"),
              ("pmay-interest-subsidy-checker", "First home? See if the PM Awas subsidy may fit", "en"),  # round-109
              ("home-loan-2-lakh-eligibility", "Which home loan interest limit applies to you", "en"),
              ("flat-gst-checker", "Is the builder charging the right GST?", "en")],  # round-95 flat-gst-checker
        sections=[
            ("A worked example", "<p>Meena books a flat for ₹80,00,000 with a ₹60,00,000 loan. She has ₹25,00,000 saved. The rates here are made up: 7% to the state and 5% GST.</p>" + ui.bullets([
                "Stamp duty and registration: 7% of ₹80,00,000 = ₹5,60,000.",
                "GST: 5% of ₹80,00,000 = ₹4,00,000.",
                "Total: ₹80,00,000 + ₹5,60,000 + ₹4,00,000 = ₹89,60,000.",
                "From her own pocket: ₹89,60,000 − ₹60,00,000 = <b>₹29,60,000</b>.",
                "She is ₹29,60,000 − ₹25,00,000 = ₹4,60,000 short, so she can wait, borrow less or pick a cheaper flat."])),
            ("Costs people forget", ui.bullets([
                "The agent’s fee, the lawyer and the lender’s own charges.",
                "Fans, lights, kitchen, curtains and moving.",
                "Society deposit and the first months of upkeep.",
                "Rent and part of the EMI at the same time, if the home is not ready."])),
            ("Questions", ui.faq([
                ("Why don’t you fill in the stamp duty and GST rates?", "We could not check every state’s rate, and GST depends on the flat’s size, price, city and completion date. Use the rate on your state’s website and on the builder’s cost sheet. Check the GST with the " + ui.tool("flat-gst-checker", "flat GST checker") + "."),
                ("Is there GST on a ready flat?", "The GST law leaves out a sale where the whole price is paid after the completion certificate, or after the home is first lived in, whichever is earlier. If you pay any part before that, ask the builder for the GST in writing."),
                ("Does the TDS add to my cost?", "No. It is a part of the price that you send to the tax office instead of the seller. The seller gets credit for it."),
                ("Can I borrow the stamp duty too?", "Do not count on it. Ask your bank before you book, and plan to pay it yourself unless it says yes in writing."),
                ("Is anything I enter sent or saved?", "Nothing is sent. Your answers and ticks stay in this browser until you press Start again or clear them."),
            ])),
        ],
        sources=[STAMP, CGST, ACT], verified=VERIFIED)
    r["scripts"] = ["t/tdsp-common.js", "t/tdsp-prop.js"] + r["scripts"]   # path() takes only the hook
    return [r]
