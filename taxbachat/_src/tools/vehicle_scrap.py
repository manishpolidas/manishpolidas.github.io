"""Vehicle scrappage benefit: scrap an old vehicle at a registered centre, or sell it? (round 115 I39, English only.)
Script: static/t/vehicle-scrap.js with t/gstb-lib.js. Tests: tests/vehicle_scrap.json. Prices, road tax and the state's concession are typed by the visitor.

Read on 28 December 2026.
Motor Vehicles (Registration and Functions of Vehicle Scrapping Facility) Rules, 2021, GSR 653(E) of 23 September 2021, on India Code (Gazette pages 23 to 26):
  2(c) Certificate of Deposit recognises "the transfer of ownership of the vehicle"; 8(ix) "Any other vehicle voluntarily offered"; 10(1)(v)(e) "no pending criminal record or
  litigation and there are no pending dues"; (vi) loan discharged; (vii) PAN copy, cancelled cheque, identity and address proof, photograph; (viii) certificate issued;
  (ix) a centre may take a vehicle registered in any state; (xii) "a necessary and sufficient document for the owner to avail incentives"; (xiii) "tradeable";
  (xvi) paid digitally or by account payee cheque. Amended in 2022 and 2024 (GSR 695(E), GSR 212(E)): not read.
PIB 2078845: GSR 720(E) of 5 October 2021, tax concession "upto twenty five per cent, in case of non-transport vehicles and upto fifteen per cent, in case of transport vehicles",
  "available upto eight years, in case of transport vehicles, and upto fifteen years, in case of non-transport vehicles".
PIB 2042966 (8 August 2024): GSR 714(E), "the fee for issue of certificate of registration shall not be levied".
PIB 2209837 (30 December 2025): 27 states and UTs have announced the tax concession; PIB 2036674 (25 July 2024): 18 announced a waiver of pending liabilities.
PIB 2223331 (4 February 2026): 129 centres in 21 states and UTs; an "additional Motor Vehicle tax concession as per Notification no. GSR 200(E) dated 26.03.2025" (text not read).
PIB 1705811 (18 March 2021): scrap value "approximately 4-6% of ex-showroom price of a new vehicle" (a proposal's estimate). PIB 2049367 (28 August 2024): makers' discounts, 1.5% or
  Rs 20,000 for cars, "for a limited period of two years and one year". Chandigarh, 18 April 2023 (India Code): 25% and 15%, only for the same category and class.
PIB 2291176: PARIVARTAN for old trucks and buses in Delhi-NCR, approved 3 June 2026.
NOT read: any other state's order, city age limits for old vehicles, whether makers' discounts still run."""
SLUG = "vehicle-scrappage-benefit-checker"
VERIFIED = "2026-12-28"
RULE = dict(nt=25, t=15, ntYears=15, tYears=8)
PIB = "https://www.pib.gov.in/PressReleasePage.aspx?PRID=%s&reg=3&lang=1"
SRC = [("Vehicle Scrapping Facility Rules, 2021 (GSR 653(E)), rules 8 and 10, on India Code", "https://indiacode.gov.in/items/7796b9fb-2bd8-4f26-b5d9-2389baaec8d0"),
       ("PIB: road tax concession of up to 25% and 15% against a Certificate of Deposit (GSR 720(E))", PIB % "2078845"),
       ("PIB, 8 August 2024: no registration certificate fee against a Certificate of Deposit (GSR 714(E))", PIB % "2042966"),
       ("PIB, 30 December 2025: 27 states and union territories have announced the concession", PIB % "2209837"),
       ("PIB, 4 February 2026: 129 registered scrapping centres in 21 states and union territories", PIB % "2223331"),
       ("PIB, 28 August 2024: vehicle makers’ discounts for a limited period", PIB % "2049367"),
       ("PIB: the PARIVARTAN scheme for old trucks and buses in Delhi-NCR", PIB % "2291176")]
CSS = ".vsb-l{margin:6px 0 0;padding-inline-start:20px}.vsb-l li{margin:4px 0}"


def tools(ui):
    fs, fld, seg, opt, t = ui.fs, ui.fld, ui.seg, ui.opt, ui.tool
    form = (
        fs("The old vehicle",
           seg("kind", "What is it?", [("nt", "Own car, scooter or bike"), ("t", "Taxi, truck or bus")])
           + fld("vyrs", "How old is it, in years?", "From the registration date", "16")
           + fld("scrap", "Scrap centre’s offer, ₹", "From a registered centre", "25,000", dec=True)
           + fld("sell", "Price if you sell it as it is, ₹", "What a buyer would really pay", "40,000", dec=True))
        + fs("The new vehicle",
             seg("buy", "Will you buy one in its place?", [("yes", "Yes"), ("no", "No")])
             + fld("tax", "Road tax on the new one, ₹", "Before any cut. The dealer’s quote shows it", "90,000", dec=True)
             + fld("conc", "Your state’s cut in that tax for scrapping, %", "Ask the transport office. Blank counts as 0", "25", dec=True)
             + fld("fee", "Registration fee on the new one, ₹", "Not charged when you give the scrapping certificate", "600", dec=True)
             + fld("disc", "Maker’s discount for scrapping, ₹", "Ask the dealer. It may have ended", "0", dec=True))
        + opt("More that can change the answer",
              fld("exch", "Exchange bonus if you sell to the dealer, ₹", "Often you can’t have this and the scrapping discount together", "0", dec=True)
              + fld("fix", "Cost to make it fit to sell, ₹", "Repairs, renewal of registration, fitness test", "0", dec=True)
              + fld("dues", "Old tax or fines your state will waive, ₹", "Only if the state says so in writing", "0", dec=True)
              + fld("cert", "Price for your certificate if you buy nothing, ₹", "The certificate can be sold", "0", dec=True)))
    return [dict(
        slug=SLUG, group="money", order=76, who=["salaried", "home"],
        name="Vehicle scrappage benefit check",
        title="Old car: scrap it or sell it? Compare",
        blurb="Old car, bike or truck? Compare the scrap offer and the road tax cut on a new vehicle with what a buyer would pay you.",
        desc="Old car or bike? Compare the scrap offer, the road tax cut and the free registration on a new vehicle with the resale price, and see the papers you need.",
        keywords=["old car scrappage benefit", "vehicle scrapping policy", "scrap value of car", "certificate of deposit vehicle", "road tax rebate scrapping", "15 year old car scrap",
                  "scrap or sell old car", "rvsf near me", "vehicle scrap certificate", "purani gaadi scrap", "bike scrap value"],
        h1="Should you scrap your old vehicle or sell it?",
        lede="Scrap an old vehicle at a registered centre and you get cash and a certificate. The certificate can cut the road tax on a new vehicle. Enter the offers you have to see which way leaves you with more.",
        form=form, script="t/vehicle-scrap.js", scripts=("t/gstb-lib.js",), css=CSS, data=RULE, layout="stack",
        example={"kind": "nt", "vyrs": "16", "scrap": "25000", "sell": "40000", "buy": "yes", "tax": "90000", "conc": "25", "fee": "600"},
        empty="Enter the scrap centre’s offer.",
        out_title="Scrap or sell",
        next=[("vehicle-total-cost-of-ownership", "See what the new vehicle will cost you in all", "en"),
              ("vehicle-loan-emi-calculator", "Work out the loan EMI"),
              ("ev-vs-petrol-cost-calculator", "Electric or petrol: which costs less?", "en"),
              ("motor-insurance-renewal-check", "Keeping it? Check the insurance renewal", "en")],
        assume="Both offers are firm and you would buy the same new vehicle either way. If your state takes road tax each year, enter one year. Any tax on a business vehicle’s sale is left out.",
        small="Information, not advice. Not connected with any transport office, scrap centre or dealer. Every price and concession here is the one you typed.",
        sections=[
            ("A worked example", "<p>Anil has a 16-year-old car. A registered centre offers ₹25,000. A buyer offers ₹40,000. He is buying a new car with ₹90,000 of road tax. His state gives a 25% cut for scrapping.</p>"
             + ui.table(["", "Scrap", "Sell"], [["Cash for the old car", "₹25,000", "₹40,000"], ["Road tax saved: 25% of ₹90,000", "₹22,500", "₹0"], ["Registration fee saved", "₹600", "₹0"], ["In all", "₹48,100", "₹40,000"]])
             + "<p>Scrapping leaves him ₹8,100 better off. A buyer would have to pay more than ₹48,100 to beat it.</p>"),
            ("What the rules give you", ui.table(["Benefit", "What we read"], [
                ["Road tax cut", "Central rules let a state give up to 25% for a private vehicle and up to 15% for a transport vehicle. By December 2025, 27 states and union territories had announced one"],
                ["How long", "Up to 15 years for a private vehicle, up to 8 years for a transport vehicle"],
                ["Registration certificate fee", "Not charged on the new vehicle"],
                ["Old tax and fines", "In July 2024, 18 states and union territories had announced a waiver. Ask if yours has"],
                ["Maker’s discount", "Offered in 2024 for one to two years. Ask if it still runs"]])
             + "<p>A 2025 central notice allows a bigger tax cut in some cases. We could not read it. If your state promises more than 25%, ask for the order.</p>"),
            ("Check your state’s conditions", "<p>We read one order in full: Chandigarh, April 2023. It gives 25% and 15%. The new vehicle must be of the same kind: a two-wheeler for a two-wheeler, a car for a car. "
             "Your state may ask the same, or set a last date. Ask before you hand over the vehicle.</p>"),
            ("Papers to take", ui.bullets([
                "Registration certificate of the vehicle.", "Copy of your PAN card.", "A cancelled cheque. Payment must come by bank or account payee cheque.", "Identity and address proof.",
                "Proof that any loan on the vehicle is closed.", "A signed form saying there is no court case and no dues."])
             + "<p>You get a Certificate of Deposit. Keep it safe: it is the paper that gets you the benefits. A centre can take a vehicle from any state.</p>"),
            ("Truck or bus in Delhi-NCR?", "<p>A central scheme called PARIVARTAN was approved in June 2026 for old trucks and buses there. It offers a full road tax waiver, help with loan interest and more. Check it before you decide.</p>"),
            ("Questions", ui.faq([
                ("Must I scrap a car at 15 years?", "The central policy looks at fitness, not only age. Some cities have stricter limits for old vehicles. Check with your transport office."),
                ("What is a fair scrap price?", "It depends on weight and metal prices. In 2021 the government spoke of about 4% to 6% of the price of a new vehicle. Get two offers."),
                ("Can I give the vehicle to a local scrap dealer?", "You may get cash, but not the certificate. Only a registered centre can issue it. The vehicle could also stay in your name."),
                ("I am not buying a new vehicle. Is the certificate of use?", "The rules say it can be traded. Ask the centre how, and at what price."),
                ("Is anything I type sent?", "No. It stays in this browser until you press Start again."),
            ])),
        ],
        sources=SRC, verified=VERIFIED,
    )]
