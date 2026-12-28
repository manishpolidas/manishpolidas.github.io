"""Is the FASTag Annual Pass worth it for me? (round 92 E33, English only). Script: static/t/fastag-pass.js. Tests: tests/fastag_pass.json.

Read on 27 December 2026, all Press Information Bureau (www.pib.gov.in/PressReleasePage.aspx?PRID=...):
  2240305, 15 March 2026: "from the current Rs. 3,000 to Rs. 3,075 for the Financial Year 2026-27", "applicable from 1st April 2026"; "about 1,150 fee plazas on National
    Highways and National Expressways"; "one-year validity or 200 toll plaza crossings"; activated "within two hours" on the existing FASTag through the Rajmarg Yatra App
    or the NHAI website.
  2287760, 22 July 2026: "non-commercial cars, jeeps, and vans"; "Rs. 3,075/- for the year 2026-27"; "one year or up to 200 fee plaza crossings, whichever is earlier"; helpline 1033.
  2316062, 28 September 2026: still Rs. 3,075 (the latest release found that gives the price).
  2159700, 22 August 2025: G.S.R. 388(E) of 17 June 2025; "In a closed user fee collection system, entry and exit of a vehicle through a fee plaza shall be considered as a
    single crossing"; "presently does not apply to State Highways & Expressways".
NOT read: the gazette notification and the pass FAQ on ihmcl.co.in / nhai.gov.in (not reachable), so what happens after the 200th crossing, transfer to another car and refunds
are given on the page as things to check. The fee from 1 April 2027 is not known."""

SLUG = "fastag-annual-pass-calculator"
VERIFIED = "2026-12-27"

# Pass price in rupees for 2026-27 (PIB 2240305), crossings in one pass, and the last day of that price
PASS = dict(price=3075, cross=200, till="31 March 2027")
DATA = dict(PASS)

_P = "https://www.pib.gov.in/PressReleasePage.aspx?PRID="
FEE = ("Press Information Bureau, 15 March 2026: the pass costs ₹3,075 from 1 April 2026", _P + "2240305")
JUL = ("Press Information Bureau, 22 July 2026: who can use the pass, one year or 200 crossings, helpline 1033", _P + "2287760")
SEP = ("Press Information Bureau, 28 September 2026: the price and the plazas covered", _P + "2316062")
AUG = ("Press Information Bureau, 22 August 2025: entry and exit count as one crossing; state roads are not covered", _P + "2159700")

CSS = (".fp-l{margin:6px 0 0;padding-inline-start:20px}.fp-l li{margin:4px 0}.tt.fp-t th,.tt.fp-t td{text-align:start;white-space:normal}")


def tools(ui):
    fld, sel, seg = ui.fld, ui.sel, ui.seg
    P, N = ui.inr(PASS["price"]), PASS["cross"]
    be100, be50 = -(-PASS["price"] // 100), -(-PASS["price"] // 50)
    form = (ui.fs("Your vehicle",
                  seg("veh", "What do you drive?", [("car", "Own car, jeep or van"), ("oth", "Taxi, bus, truck or other")], "The pass is only for vehicles not used for business hire"))
            + ui.rep("tl", "Tolls you pay",
                     fld("nm_{i}", "Toll plaza or route", "Optional", "Office route", kind="text")
                     + fld("toll_{i}", "Toll each time you cross", "What is cut from your FASTag for one crossing", "100", dec=True)
                     + fld("times_{i}", "How many times you cross", "Going and coming back is 2", "8", dec=True)
                     + sel("per_{i}", "In each", [("m", "Month"), ("w", "Week"), ("y", "Year")])
                     + sel("road_{i}", "Whose road is it?", [("nh", "National Highway or National Expressway"), ("st", "State highway, state expressway or city toll")],
                           "The pass does not work on state roads"),
                     label="Toll", add="Add another toll", least=1, most=30,
                     note="One row for each toll. If a road takes one toll for entry and exit, count the whole trip as 1.")
            + ui.opt("Pass price",
                     fld("price", "Price of the pass", f"{P} up to {PASS['till']}. Change it if the price is new", "3,075", val="3075")))
    return [dict(
        slug=SLUG, group="money", order=50, who=["salaried", "biz"],
        name="FASTag annual pass: is it worth it?",
        title="FASTag annual pass: is it worth it for you?",
        blurb="Type your tolls to see if the FASTag annual pass saves money, how much in a year, and after how many crossings it pays for itself.",
        keywords=["fastag annual pass", "fastag yearly pass", "annual toll pass", "fastag 3000 pass", "fastag 3075", "200 trips fastag", "toll pass worth it", "fastag pass kitne ka hai",
                  "national highway toll pass"],
        h1="Is the FASTag annual pass worth it?",
        desc=f"Type the tolls you pay to see if the {P} FASTag annual pass saves you money, how much in a year, and how many crossings it takes to pay for itself.",
        lede=f"The pass costs {P} and covers {N} crossings or one year, whichever ends first. It works only on National Highways and National Expressways. "
             "Type your tolls to see if it pays for itself.",
        form=form, script="t/fastag-pass.js", css=CSS, data=DATA,
        example={"veh": "car", "toll_1": "100", "times_1": "8", "per_1": "m", "road_1": "nh", "toll_2": "60", "times_2": "2", "per_2": "m", "road_2": "st", "price": "3075"},
        empty="Enter the toll and how many times you cross.",
        out_title="Pass or pay each time",
        next=[("train-ticket-refund-calculator", "Going by train and cancelled? Your refund", "en"),  # round-111
              ("vehicle-total-cost-of-ownership", "What your car costs you in all", "en"),
              ("vehicle-scrappage-benefit-checker", "Old vehicle? Scrap it or sell it", "en"),  # round-115
              ("ev-vs-petrol-cost-calculator", "Electric or petrol: which costs less?", "en"),
              ("restaurant-bill-gst-checker", "Eating on the way? Check the restaurant bill", "en"),
              ("household-budget-planner", "Plan your monthly spending", "en")],
        assume="Your trips stay the same all year and are spread evenly. Tolls do not change. If you cross more than one pass covers, we compare buying another pass with paying each time.",
        small="Information, not advice. Not connected with NHAI, FASTag or any bank.",
        sections=[
            ("A worked example", "<p>Ravi crosses a National Highway toll of ₹100 eight times a month. He also pays ₹60 twice a month on a state road.</p>"
             + ui.table(["In one year", "Pay each time", "With the pass"], [
                 ["National Highway: 96 crossings", "₹9,600", P], ["State road: 24 crossings", "₹1,440", "₹1,440"],
                 ["<b>Total</b>", "<b>₹11,040</b>", "<b>₹4,515</b>"]], "fp-t")
             + f"<p>The pass saves him ₹6,525. At ₹100 a crossing it pays for itself on crossing number {be100}.</p>"),
            ("The quick rule", f"<p>Divide {P} by your toll. That is how many crossings you need in a year.</p>" + ui.table(["Toll each time", "Crossings to pay for itself"], [
                ["₹50", str(be50)], ["₹100", str(be100)], ["₹150", str(-(-PASS["price"] // 150))]], "fp-t")
             + f"<p>If you use all {N} crossings, each one costs about ₹{PASS['price'] / N:.0f}.</p>"),
            ("What the pass covers", ui.table(["Question", "What the official notes say"], [
                ["Which vehicles?", "Cars, jeeps and vans that are not commercial, with a working FASTag"],
                ["Which roads?", "About 1,150 toll plazas on National Highways and National Expressways"],
                ["What is left out?", "State highways and state expressways. You pay there as usual"],
                ["How long?", f"One year or {N} crossings, whichever comes first"],
                ["What is one crossing?", "Each time you pass a toll plaza. Where you pay by distance, with an entry and an exit plaza, both together are one"],
                ["Where to buy?", "The Rajmargyatra app or the NHAI website. It is added to the FASTag you already have"]], "fp-t")),
            ("Check before you buy", ui.bullets([
                f"The price of {P} is for 2026-27. We have not seen a price for the year from 1 April 2027. It may change.",
                "Look at your FASTag statement for the last few months. It shows the real toll and how often you cross.",
                "Do you live near one toll or use only that one? Ask there if it has a monthly or local pass. We do not compare those here.",
                "We could not open the official question list on the pass. Before you pay, check in the app what happens when the crossings run out, if you sell the car, or if you want a refund.",
                "Not sure if a road is a National Highway road? Ask the highway helpline on 1033."])),
            ("Questions", ui.faq([
                ("Is a return trip one crossing or two?", "Two, if you pass the same toll plaza both ways. Only an entry and exit on a pay-by-distance road count as one."),
                ("I pay less for coming back the same day. What do I type?", "Add the two tolls and divide by 2. Type that as the toll each time."),
                ("Do I need to keep money in my FASTag?", "Yes, if you use state roads or other tolls that the pass does not cover."),
                ("Can a taxi use the pass?", "No. The official notes say it is for non-commercial vehicles."),
                ("Is anything I type sent anywhere?", "No. The sum is done in your browser."),
            ])),
        ],
        sources=[FEE, JUL, SEP, AUG], verified=VERIFIED,
    )]
