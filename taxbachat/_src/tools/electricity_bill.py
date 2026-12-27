"""Electricity bill by appliance (round 86, D19): units and cost of each appliance, the bill from the visitor's own slabs,
and whether a lower-watt replacement pays for itself.

No tariff is shipped: slab limits, rates, fixed charge, other charges and duty are typed from the visitor's bill, and
every watt figure in grey is an example. Appliances are picked from a list, so no free text is read. Script:
static/t/electricity-bill.js. Tests: tests/electricity_bill.json. English only.
"""

VERIFIED = "2026-12-27"
SLUG = "electricity-bill-calculator"
KINDS = [("ac", "AC"), ("fridge", "Fridge"), ("fan", "Fan"), ("light", "Light"), ("geyser", "Geyser"), ("cooler", "Air cooler"),
         ("tv", "TV"), ("wash", "Washing machine"), ("pump", "Water pump"), ("iron", "Iron"), ("cook", "Induction cooktop"),
         ("oven", "Microwave or oven"), ("pc", "Computer"), ("ev", "Electric vehicle charging"), ("other", "Something else")]
MOST = 15


def tools(ui):
    fld, seg, sel, fs, t = ui.fld, ui.seg, ui.sel, ui.fs, ui.tool

    def num(*a, **k):  # a count or a watt figure, not rupees: no "in words" readout
        return fld(*a, **k).replace("<input ", "<input data-nowords ", 1)

    row = (sel("k_{i}", "Appliance", KINDS)
           + num("w_{i}", "Watts, each", "On its label or manual. 1 kW is 1,000 watts", "1,500", dec=True)
           + num("q_{i}", "How many", "Blank means 1", "1")
           + num("h_{i}", "Hours a day", "Half an hour is 0.5", "8", dec=True)
           + num("d_{i}", "Days a month", "Blank means 30", "30", dec=True)
           + num("y_{i}", "Or units a year, each", "From its star label. Good for a fridge. Used instead of watts and hours", "", dec=True))
    slab = (num("up_{i}", "Up to this many units a month", "Leave blank in the last row: it means all units above", "100", dec=True)
            + fld("rt_{i}", "Rate for a unit, ₹", "", "3", dec=True))
    form = (
        ui.rep("ap", "What runs at home", row, label="Appliance", add="Add an appliance", least=1, most=MOST,
               note="Start with the big ones: AC, geyser, fridge, pump.")
        + ui.rep("sl", "Rates from your bill", slab, label="Slab", add="Add a slab", least=1, most=8,
                 note="Copy the slabs from your own bill. One rate for all units? Fill one row and leave the limit blank. If your bill covers two "
                      "months, halve the unit limits.")
        + fs("Other charges on the bill",
             fld("e_fix", "Fixed charge a month", "Paid even if you use nothing", "100")
             + fld("e_oth", "Extra charge on each unit, ₹", "Such as a fuel or wheeling charge. Blank means none", "0", dec=True)
             + fld("e_duty", "Electricity duty, %", "Added here on unit charges, not on the fixed charge. Blank means none", "0", dec=True))
        + ui.opt("How your slabs work, and your last bill",
                 seg("e_how", "How the slabs work", [("step", "Each slab at its own rate"), ("all", "All units at the rate of the slab I reach")],
                     "Your bill shows which. If it lists several rates, choose the first")
                 + num("e_mtr", "Units on your last monthly bill", "To check your list against the meter", "", dec=True))
        + ui.opt("Thinking of replacing one?",
                 sel("x_row", "Which one", [("", "Choose")] + [(str(i), f"Appliance {i}") for i in range(1, MOST + 1)],
                     "Its number in your list above")
                 + num("x_w", "Watts of the new one", "Same number of pieces, same hours", "1,000", dec=True)
                 + num("x_y", "Or units a year of the new one", "From its star label, if you used the label for the old one", "", dec=True)
                 + fld("x_p", "Price of the new one", "For all the pieces you replace, less any exchange money", "36,000")
                 + num("x_m", "Months a year you use it", "An AC may run for 5. Blank means 12", "5", dec=True))
    )
    example = ui.table(["Appliance", "Units a month", "Share of the ₹3,000 bill"], [
        ["AC: 1,500 watts × 8 hours × 30 days", "360", "₹2,088"],
        ["Four fans: 75 watts × 10 hours × 30 days", "90", "₹522"],
        ["Fridge: 360 units a year on its label", "30", "₹174"],
        ["Geyser: 2,000 watts × half an hour × 20 days", "20", "₹116"],
        ["Fixed charge", "", "₹100"]])
    return [dict(
        slug=SLUG, group="money", also=["family"], order=35,
        name="Electricity bill calculator by appliance",
        blurb="Find which appliance is raising your electricity bill, what each one costs, and if a new AC would pay for itself.",
        desc="Electricity bill calculator by appliance: list what you run and the slab rates from your bill to see the cost of each "
             "and if a new one pays off.",
        keywords=["electricity bill", "bijli ka bill", "light bill", "ac electricity cost", "units calculator", "appliance power use",
                  "watts to units", "slab rate", "high electricity bill", "inverter ac saving", "geyser cost"],
        h1="Electricity bill calculator: which appliance costs you most",
        lede="Bill gone up? List what runs at home and copy the rates from your bill. See the units and the cost of each appliance, and what "
             "you save by using one less or replacing it.",
        form=form, script="t/electricity-bill.js", rbar=True,
        css=".eb-t td:not(:first-child),.eb-t th:not(:first-child){text-align:end}",
        example={"k_1": "ac", "w_1": "1500", "h_1": "8", "k_2": "fan", "w_2": "75", "q_2": "4", "h_2": "10", "k_3": "fridge", "y_3": "360",
                 "k_4": "geyser", "w_4": "2000", "h_4": "0.5", "d_4": "20",
                 "up_1": "100", "rt_1": "3", "up_2": "300", "rt_2": "5", "rt_3": "8", "e_fix": "100",
                 "x_row": "1", "x_w": "1000", "x_p": "36000", "x_m": "5"},
        empty="Add an appliance with its watts and hours, then the rates from your bill.",
        out_title="Your electricity month",
        small="An estimate, not a bill. Your meter and your electricity company’s rates decide the real amount.",
        next=[("rooftop-solar-payback-calculator", "Would rooftop solar pay for itself?", "en"),
              ("rent-split-and-shared-expense-calculator", "Share the bill with flatmates", "en"),
              ("household-budget-planner", "Put the bill into your monthly budget", "en"),
              ("ev-vs-petrol-cost-calculator", "Electric vehicle or petrol?")],
        assume="Each appliance draws its full watts for all the hours you enter. ACs, fridges and geysers switch on and off, so they often use less.",
        sections=[
            ("A worked example", "<p>The Rao family’s slabs are ₹3 a unit up to 100 units, ₹5 up to 300, and ₹8 above that. The rates are made up.</p>" + example
             + "<p>They use 500 units: 100 × ₹3, 200 × ₹5 and 200 × ₹8, which is ₹2,900, plus ₹100 fixed. Without the AC the bill would fall by ₹2,400. "
               "A new AC of 1,000 watts would use 120 units less a month. All 120 are in the ₹8 slab, so it saves ₹960 a month. Used 5 months a year, "
               "that is ₹4,800, and a price of ₹36,000 comes back in 7 years 6 months.</p>"),
            ("How it works", ui.steps([
                ("Units", "Watts × number × hours × days ÷ 1,000. One unit is 1,000 watts running for one hour."),
                ("Bill", "Your units go through your slabs. Extra unit charges and duty are added, then the fixed charge."),
                ("Cost of each", "We share the unit charges by units used, so the parts add up to the bill."),
                ("If you stopped using it", "This is the bill now less the bill without it. It can differ from its share, because the last units you use are "
                 "often the costliest."),
            ])),
            ("If your list and the meter don’t match", ui.bullets([
                "Listed units higher than the meter? An AC or fridge rests once the room or food is cool. Lower its hours.",
                "Listed units lower? Look for what you left out: a pump, an iron, a set-top box, chargers left on.",
                "Still far apart? Switch everything off at the plugs and see if the meter keeps moving. If it does, ask an electrician or your electricity company.",
            ])),
            ("Small changes that count", ui.bullets([
                "Cut hours on the biggest item first. One hour less of a 1,500-watt AC is 1.5 units a day, or 45 a month.",
                "Look at the slab you end in. Dropping below its limit saves at the highest rate you pay.",
                "Compare star labels by units a year for the same size and use, not only by the number of stars.",
            ])),
            ("Questions", ui.faq([
                ("Why don’t you fill in my state’s rates?", "Each state’s electricity regulator decides them, and they change. Your own bill has the right "
                 "ones, so we ask you to copy them."),
                ("Where do I find the watts?", "On the sticker at the back or bottom, in the manual, or on the maker’s site. If it shows kW, multiply by 1,000."),
                ("Does the replacement answer include interest or repairs?", "No. It compares the price with the electricity saved. If the old one is about to "
                 "fail, you need a new one anyway, so compare only the extra price of the efficient model."),
                ("Is my list sent anywhere?", "No. The sums run in your browser. “Copy link” puts your entries in the link, so share it only if you want to."),
            ])),
        ],
        # PRID 2297228 (10 August 2026): "State Electricity Regulatory Commissions determine the retail tariff considering power
        # procurement, transmission, wheeling and supply costs."
        sources=[("Press Information Bureau, 10 August 2026: State Electricity Regulatory Commissions decide the retail tariff. No rate from it "
                  "is used here: every rate, limit and watt figure is yours", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2297228")],
        verified=VERIFIED, who=["home", "tenant"],
    )]
