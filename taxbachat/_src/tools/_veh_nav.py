"""Vehicle loans: the sibling calculators, shared by vehicle_basic, vehicle_moves and vehicle_own (a helper, not a tool)."""

TOOLS = [
    ("vehicle-loan-emi-calculator", "vehicle loan EMI"), ("vehicle-loan-eligibility-calculator", "how much you can borrow"),
    ("flat-vs-reducing-rate-calculator", "flat vs reducing rate"), ("vehicle-down-payment-planner", "down payment planner"),
    ("vehicle-loan-prepayment-calculator", "prepaying or closing the loan"),
    ("vehicle-loan-balance-transfer-calculator", "balance transfer"), ("vehicle-loan-offer-comparison", "comparing loan offers"),
    ("car-buy-lease-or-cash-calculator", "buy, lease or pay cash"), ("ev-vs-petrol-cost-calculator", "EV against petrol, diesel and CNG"),
    ("vehicle-total-cost-of-ownership", "total cost of ownership"), ("car-loan-tax-calculator", "car loan tax (business use)"),
    ("ev-tax-benefit-calculator", "EV tax benefit (80EEB)"),
]


def line(ui, here):
    links = [ui.tool(s, n) for s, n in TOOLS if s != here]
    return (f'<p>Part of <a href="{ui.BASE}calculators/vehicle-loans/">Vehicle loans</a>. More: ' + " · ".join(links) + ".</p>")


def ev_tips(ui):
    """Tax-saving tips when choosing an electric vehicle. Every point rests on a rule this site already holds."""
    return ("Tax-saving tips when choosing an EV", ui.bullets([
        "<b>Count the lower GST in the price.</b> An electric vehicle carries 5% GST against 18% or 40% for a petrol or "
        "diesel car, so compare on-road prices, not ex-showroom ones. See the GST part of the "
        + ui.tool("ev-tax-benefit-calculator", "EV tax benefit calculator") + ".",
        "<b>Through your employer, an EV is taxed at a flat value.</b> A company car you also use privately is taxed at "
        "₹5,000 a month (cars up to 1.6 litres, electric cars included), plus ₹3,000 if a driver is provided, often far "
        "less than the car costs. This works in both regimes. See " + ui.brk("car-from-your-employer")
        + " and the " + ui.tool("car-buy-lease-or-cash-calculator", "buy, lease or pay cash calculator") + ". Ask HR whether a lease is offered.",
        "<b>Business or profession use: EVs depreciate faster.</b> An electrically operated vehicle is depreciated at 40% "
        "a year on the written-down value, against 15% for a petrol or diesel car. Only the work share counts, and GST on "
        "a car is not recoverable, so it is part of the cost. Bought and put to use for under 180 days before 31 March, "
        "the first year gets half, so buying earlier in the year gives a fuller first-year claim. See "
        + ui.brk("depreciation-and-the-180-day-rule") + ".",
        "<b>Don’t count on the EV loan deduction for a new loan.</b> Section 80EEB (up to ₹1.5 lakh of interest a year, "
        "old regime only) applies only to loans sanctioned from 1 April 2019 to 31 March 2023. A loan taken now gets "
        "nothing for personal use, so don’t stretch the tenure for tax. See " + ui.brk("electric-vehicle-loan-interest-80eeb") + ".",
        "<b>Check your state’s road tax and registration waiver.</b> Several states waive or cut road tax on electric "
        "vehicles, under policies with end dates and price caps. Look up "
        f'<a href="{ui.BASE}states/">your state</a> and confirm the rule in force on the day you register.',
        "<b>A personal EV saves mostly on running cost, not income tax.</b> For a vehicle you use yourself, the saving "
        "is electricity against fuel, lower GST and any road-tax waiver. The comparison above puts these in rupees.",
    ]) + "<p>Information, not advice. Rules and state policies change: check the current position before you buy.</p>")
