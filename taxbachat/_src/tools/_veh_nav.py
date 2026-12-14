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
