"""Vehicle loans, ownership and the tax angle: cash, loan or lease; EV against petrol, diesel and CNG; the total cost of
owning a vehicle.

The sums live in static/t/veh-o-lib.js (discounting, depreciation, the ring chart) on top of loan-lib.js (EMI and
amortisation), with one script per page. Every rate, price and efficiency in the grey hints is an example, not a quote.
"""

VERIFIED = "2026-12-14"

CSS = (
    ".vo-h{font-size:15px;margin:16px 0 6px}"
    ".vo-split{display:flex;flex-wrap:wrap;gap:12px 24px;align-items:center;margin:6px 0 10px}"
    ".vo-ring{display:block;max-width:100%;height:auto}"
    ".vo-lg{list-style:none;margin:0;padding:0;font-size:14px;flex:1;min-width:220px}"
    ".vo-lg li{display:flex;align-items:center;gap:8px;padding:3px 0;flex-wrap:wrap}"
    ".vo-lg i{display:inline-block;width:12px;height:12px;border-radius:var(--r);flex:none}"
    ".vo-lg span{color:var(--muted)}"
    ".vo-bars{margin-top:8px}"
    "#evb_e[hidden],#evb_p[hidden],#evb_d[hidden],#evb_c[hidden]{display:none}"
)

RULES_SRC = ("Income-tax Rules, 2026 (Gazette notification of 20 March 2026): rule 15 (perquisites), rule 25 and Appendix I "
             "(depreciation)",
             "https://www.incometaxindia.gov.in/documents/d/guest/en-notified-it-rules-2026-20-03-2026-pdf")
ACT_SRC = ("Income-tax Act, 2025 (Gazette of India): sections 32, 33, 132 and 202",
           "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
EEB_SRC = ("Income Tax Department: the electric vehicle interest deduction, section 132 of the Income-tax Act, 2025",
           "https://www.incometaxindia.gov.in/w/section-132-94")
GST_SRC = ("CBIC: GST rates on goods, including cars and electric vehicles",
           "https://cbic-gst.gov.in/gst-goods-services-rates.html")

TYPES = [("car", "Car"), ("two", "Two-wheeler"), ("comm", "Commercial"), ("used", "Used")]
from tools import _veh_nav
HUB = "calculators/vehicle-loans/"


def _near(ui, here):
    """The vehicle loans hub and every sibling tool, as one line."""
    return _veh_nav.line(ui, here)


def _type(ui):
    return ui.seg("type", "The vehicle is a", TYPES,
                  "It changes the example tenure, rate and fall in value shown in grey; type your own to override them")


def _fall(ui):
    fld = ui.fld
    return ui.opt("Fall in value each year, % of what is left",
                  fld("d1", "Year 1", "Blank: the example for this kind of vehicle", "15", dec=True)
                  + fld("d2", "Year 2", "", "12", dec=True) + fld("d3", "Year 3 and later", "", "10", dec=True),
                  "Optional; examples, not forecasts")


def _buy(ui):
    fld, seg, fs, opt, chk = ui.fld, ui.seg, ui.fs, ui.opt, ui.chk
    form = (
        fs("The vehicle",
           _type(ui)
           + fld("price", "On-road price", "GST, road tax and registration included: what you pay in all", "12,00,000")
           + fld("yrs", "Compare over, years", "Blank means 5; up to 10", "5")
           + fld("ret", "Return on your spare money after tax, % a year", "What cash would earn if you did not spend it. "
                 "Blank means the example, 6", "6", dec=True)
           + fld("ins", "Insurance, a year", "Counted the same in every option unless a lease covers it", "35,000")
           + fld("maint", "Servicing and upkeep, a year", "", "15,000")
           + fld("resale", "Resale value at the end, % of the price", "Blank: worked from the yearly fall in value below",
                 "", dec=True))
        + _fall(ui)
        + fs("If you borrow",
             fld("down", "Down payment", "The rest is the loan. Leave the rate blank to leave the loan out", "2,40,000")
             + fld("rate", "Interest rate, % a year", "Your lender’s rate; the grey example is not a quote", "9.5", dec=True)
             + fld("ten", "Tenure in years", "Blank: the example for this kind of vehicle", "5", dec=True)
             + fld("fee", "Processing fee, % of the loan", "Check your loan agreement; blank means none", "", dec=True)
             + fld("fore", "Closing charge if you repay early, % of the balance",
                   "Applies only if the loan runs past the years you compare. Check your loan agreement", "", dec=True))
        + fs("If you lease",
             fld("lease", "Lease rental, a month", "Leave blank to leave the lease out", "28,000")
             + seg("lk", "The lease is", [("per", "Personal"), ("emp", "Through my employer")],
                   "An employer lease is in the employer’s name and comes out of your pay")
             + fld("lsec", "Refundable deposit", "Personal lease only", "50,000")
             + chk("linc", "The rental covers insurance and upkeep", "Tick it if it does; then we don’t add them again"))
        + opt("If the lease is through your employer",
              fld("salary", "Your salary a year", "Gross, before the standard deduction", "24,00,000", p="salary")
              + seg("regime", "Your tax regime", [("new", "New"), ("old", "Old")], p="regime")
              + fld("oded", "Your other old-regime deductions", "Used only in the old regime", "1,50,000")
              + seg("lpay", "Running costs for private trips are paid by", [("emp", "Your employer"), ("you", "You")])
              + seg("cc", "The car", [("small", "Up to 1.6 litres, or electric"), ("big", "Over 1.6 litres")])
              + chk("drv", "The employer also provides a chauffeur"),
              "Optional"))
    worked = ui.table(
        ["Pay cash, loan or lease", "Sum", "Amount"],
        [["Loan", "₹12,00,000 − ₹2,40,000 down payment", "₹9,60,000"],
         ["EMI", "9.5% a year, 60 months, monthly reducing balance", "₹20,162"],
         ["Interest in 5 years", "60 EMIs less the ₹9,60,000 borrowed", "₹2,49,707"],
         ["Resale after 5 years", "₹12,00,000 × 0.85 × 0.88 × 0.90 × 0.90 × 0.90", "₹6,54,350"],
         ["Cash: plain total", "₹12,00,000 + ₹1,75,000 insurance + ₹75,000 upkeep − ₹6,54,350", "₹7,95,650"],
         ["Cash: today’s rupees at 6%", "Each payment shrunk to today’s value, month by month", "₹9,32,215"],
         ["Loan: today’s rupees at 6%", "Down payment, EMIs, insurance, upkeep, less resale, all at today’s value", "₹10,19,092"]])
    return dict(
        slug="car-buy-lease-or-cash-calculator",
        group="vehicle",
        order=20,
        name="Buy, lease or pay cash for a vehicle",
        title="Buy, lease or pay cash for a vehicle | TaxBachat",
        blurb="The same car or two-wheeler three ways: pay cash, take a loan, or lease, with resale value and, for a salaried "
              "employee, the tax on an employer lease.",
        desc="Buy, lease or pay cash for a vehicle: the same car or two-wheeler three ways, with resale value and, "
             "for a salaried employee, the tax on an employer lease.",
        keywords=["car lease or buy", "lease vs loan", "cash vs car loan", "buy or lease car", "opportunity cost car",
                  "employer car lease", "company car lease tax", "two wheeler loan or cash", "residual value",
                  "vehicle loan vs cash"],
        h1="Buy, lease or pay cash for a vehicle",
        lede="Enter one vehicle and see what it costs three ways over the same years: paid in cash, bought with a loan, or "
             "leased. Everything is brought to today’s rupees at the return your spare money could earn, with the plain "
             "totals beside it.",
        form=form,
        script="t/veh-o-buy.js",
        scripts=("t/loan-lib.js", "t/veh-o-lib.js"),
        layout="stack",
        example={"type": "car", "price": "1200000", "yrs": "5", "ret": "6", "ins": "35000", "maint": "15000", "down": "240000",
                 "rate": "9.5", "ten": "5", "lease": "28000", "lsec": "50000"},
        css=CSS,
        who=["salaried", "biz"],
        related=["electric-vehicle-loan-interest-80eeb", "car-from-your-employer", "depreciation-and-the-180-day-rule",
                 "choose-the-cheaper-regime"],
        assume="Interest is worked monthly on the reducing balance. Fuel and tolls are the same in every option, so they are "
               "left out. Resale value is an estimate. An employer lease is taxed at today’s slabs.",
        sections=[
            ("How it works", ui.steps([
                ("Pay cash", "You pay the price now, pay insurance and upkeep as you go, and get the resale value back at the end."),
                ("Take a loan", "You pay a down payment, then EMIs worked on the reducing balance. If you sell before the loan "
                 "ends, the balance (and any closing charge you enter) is paid off then."),
                ("Lease", "You pay a rental each month and hand the vehicle back: no resale value, but a refundable deposit "
                 "comes back. A lease through your employer comes out of your pay before tax and you are taxed on a flat "
                 "perquisite instead."),
                ("Today’s rupees", "₹1 paid in five years is worth less than ₹1 now if your spare money could earn a "
                 "return. We shrink every payment to its value today at the return you enter, so the three ways can be "
                 "compared fairly. The plain total adds the payments up with no shrinking."),
            ])),
            ("A worked example", "<p>A ₹12 lakh car for 5 years, ₹2.4 lakh down at 9.5% on the loan, insurance ₹35,000 and "
             "upkeep ₹15,000 a year, spare money earning 6% after tax, and the example fall in value for a car (15% in "
             "year 1, 12% in year 2, 10% after):</p>" + worked +
             "<p>Cash comes out cheapest here because the loan costs 9.5% and the money would earn 6%. A higher return, or "
             "a cheaper loan, can reverse that: the result shows the return at which cash and the loan cost the same.</p>"),
            ("What each option means", ui.bullets([
                "<b>Cash.</b> The cost is the price less what you sell it for, plus running costs, plus what the money "
                "could have earned in the meantime.",
                "<b>Loan.</b> You pay interest, and perhaps a processing fee and a closing charge. Your money stays free for "
                "other uses, which is worth something only if you would really earn a return on it above the loan’s "
                "cost. Check your loan agreement for the fees.",
                "<b>Personal lease.</b> There is no tax break for a vehicle used for yourself. The rental often covers "
                "insurance and upkeep, so tick the box if yours does.",
                "<b>Employer lease.</b> A salaried employee’s car lease through the employer: the rental comes out of "
                "pay before tax and the car is taxed as a flat monthly perquisite under rule 15(3) of the Income-tax Rules, "
                "2026: ₹5,000 for an engine up to 1.6 litres or an electric car and ₹7,000 above that when the employer pays "
                "the running costs, ₹2,000 and ₹3,000 when you pay for private running, plus ₹3,000 for a chauffeur. We show "
                "the tax saved in both regimes with today’s slabs. Whether and how it is offered is for your employer to say.",
                "<b>Business or profession.</b> A vehicle used for work has a deductible share of interest, depreciation and "
                "running costs. None of that is counted here: use the " + ui.tool("car-loan-tax-calculator", "car loan tax calculator") + ".",
            ])),
            ("Things that change the answer", ui.bullets([
                "The return you could really earn on the money, after tax. A guaranteed 6% is not the same as a hoped-for 12%.",
                "The resale value. Cars from some makers and some conditions hold their value better. Type your own percentage if you know it.",
                "Fees and closing charges on the loan, and how much of the price a lender will finance: these depend on the lender.",
                "How long you keep the vehicle. A lease ends; a bought vehicle keeps its value until you sell it.",
            ])),
            ("Questions", ui.faq([
                ("Is a loan ever cheaper than paying cash?", "It is, when the money you keep would earn more after tax than the "
                 "loan costs. The result shows the return at which the two cost the same, so you can judge whether that is "
                 "realistic for you."),
                ("Does a lease save tax?", "A personal lease does not. An employer lease can lower your tax because the "
                 "perquisite is a small flat figure, but you pay the rental out of your pay and give the car back."),
                ("Why is there no fuel in the sums?", "Fuel is about the same whichever way you pay, so it would not change which "
                 "option is cheaper. See the " + ui.tool("vehicle-total-cost-of-ownership", "total cost of ownership calculator") + " for all costs."),
                ("What about an electric vehicle?", "An EV loan sanctioned from 1 April 2019 to 31 March 2023 has its own interest "
                 "deduction in the old regime; a new loan does not. See the " + ui.tool("ev-tax-benefit-calculator", "EV tax benefit calculator") + "."),
                ("Can I trust the resale value?", "No: it is an estimate, and the answer depends on it. Try a few values."),
            ])),
            ("More vehicle tools", _near(ui, "car-buy-lease-or-cash-calculator")),
        ],
        sources=[RULES_SRC, ACT_SRC, EEB_SRC],
        verified=VERIFIED,
    )


def _ev(ui):
    fld, seg, fs, chk = ui.fld, ui.seg, ui.fs, ui.chk
    pick = fs("Compare these (two to four)",
              chk("on_e", "Electric", on=True) + chk("on_p", "Petrol", on=True) + chk("on_d", "Diesel")
              + chk("on_c", "CNG"))
    common = fs("How you drive and pay",
                seg("type", "The vehicle is a", [("car", "Car"), ("two", "Two-wheeler"), ("comm", "Commercial")],
                    "It changes the example values shown in grey; type your own")
                + fld("km", "Kilometres a month", "", "1,000")
                + fld("lpct", "Loan, % of the price", "Blank means no loan. Lenders’ limits differ: check your loan agreement", "80", dec=True)
                + fld("rate", "Interest rate, % a year", "The grey example is not a quote", "9.5", dec=True)
                + fld("ten", "Tenure in years", "Blank: the example for this kind of vehicle", "5", dec=True))

    def block(k, title, extra):
        return f'<div id="evb_{k}">' + fs(
            title,
            fld(f"{k}_price", "Price on the road", "GST, road tax and registration included", "12,00,000")
            + extra
            + fld(f"{k}_maint", "Servicing and upkeep, a year", "", "15,000")
            + fld(f"{k}_ins", "Insurance, a year", "", "35,000")
            + fld(f"{k}_res", "Value left after 5 years, % of the price", "Blank: the example fall in value for this kind of vehicle", "50", dec=True)) + "</div>"
    ev_extra = (fld("e_sub", "Subsidy or road-tax waiver you will get", "Varies by state and vehicle; enter only what you expect. It lowers the price", "")
                + fld("e_eff", "Efficiency, km per kWh", "From the maker’s claim or your own use; real figures are lower", "6", dec=True)
                + fld("e_home", "Home electricity, ₹ a kWh", "From your bill", "8", dec=True)
                + fld("e_pub", "Public charger, ₹ a kWh", "Only needed if you charge away from home", "18", dec=True)
                + fld("e_share", "Share of charging done at home, %", "Blank means all at home", "80", dec=True)
                + fld("e_batt", "Battery replacement reserve, a year", "Your own estimate; warranty terms vary. Blank means none", "15,000"))

    def fuel(k, unit, per):
        return (fld(f"{k}_eff", f"Efficiency, {unit}", "From the maker’s claim or your own use; real figures are lower", "15", dec=True)
                + fld(f"{k}_fuel", f"Fuel price, ₹ a {per}", "Today’s price near you; it will change", "100", dec=True))
    form = (pick + common
            + block("e", "Electric", ev_extra) + block("p", "Petrol", fuel("p", "km per litre", "litre"))
            + block("d", "Diesel", fuel("d", "km per litre", "litre")) + block("c", "CNG", fuel("c", "km per kg", "kg")))
    worked = ui.table(
        ["Car, 1,000 km a month, 80% loan", "Electric", "Petrol"],
        [["Price", "₹15,00,000", "₹12,00,000"],
         ["Fuel or electricity a km", "₹10 a kWh ÷ 6 = ₹1.67", "₹100 ÷ 15 = ₹6.67"],
         ["Running cost a year", "₹20,000 + ₹8,000 + ₹40,000 + ₹15,000 = ₹83,000", "₹80,000 + ₹15,000 + ₹35,000 = ₹1,30,000"],
         ["EMI, 9.5%, 5 years", "₹25,202", "₹20,162"],
         ["Total cost, 5 years", "₹15,52,134", "₹14,99,707"],
         ["Total cost, 8 years", "₹20,58,081", "₹20,93,855"],
         ["Total cost, 10 years", "₹23,38,384", "₹24,49,707"]])
    return dict(
        slug="ev-vs-petrol-cost-calculator",
        group="vehicle",
        order=21,
        name="EV against petrol, diesel and CNG cost",
        title="EV vs petrol, diesel and CNG running cost | TaxBachat",
        blurb="Pick two to four fuels and compare cost per km, monthly running cost, break-even and the 5, 8 and 10-year "
              "total, with the loan EMI worked in.",
        keywords=["ev vs petrol", "electric vs petrol cost", "ev running cost", "cng vs petrol", "diesel vs petrol",
                  "cost per km", "ev break even", "electric car vs petrol car", "electric scooter vs petrol scooter",
                  "battery replacement cost", "ev loan"],
        h1="EV against petrol, diesel and CNG: what each costs to own",
        lede="Tick the fuels you are weighing, enter a price and an efficiency for each, and see the cost per km, the monthly "
             "running cost, when an EV’s higher price is earned back, and the total over 5, 8 and 10 years.",
        form=form,
        script="t/veh-o-ev.js",
        scripts=("t/loan-lib.js", "t/veh-o-lib.js"),
        layout="stack",
        example={"on_e": True, "on_p": True, "type": "car", "km": "1000", "lpct": "80", "rate": "9.5", "ten": "5",
                 "e_price": "1500000", "e_eff": "6", "e_home": "8", "e_pub": "18", "e_share": "80", "e_maint": "8000",
                 "e_ins": "40000", "e_res": "45", "e_batt": "15000", "p_price": "1200000", "p_eff": "15", "p_fuel": "100",
                 "p_maint": "15000", "p_ins": "35000", "p_res": "50"},
        css=CSS,
        who=["salaried", "biz"],
        next=[("fastag-annual-pass-calculator", "Pay highway tolls? See if the FASTag annual pass saves money", "en")],  # round-92
        related=["electric-vehicle-loan-interest-80eeb", "depreciation-and-the-180-day-rule", "gst-input-tax-credit",
                 "car-from-your-employer"],
        assume="Total cost is the fall in value plus loan interest plus running costs. Every price, efficiency and resale "
               "figure is yours; the grey examples are not quotes or forecasts.",
        sections=[
            ("How it works", ui.steps([
                ("Pick the fuels", "Tick two to four. Each has its own price, efficiency, upkeep, insurance and resale value."),
                ("Running cost", "Fuel or electricity per km is the price divided by the efficiency. For an EV we blend home and "
                 "public charging by the share you set. Add upkeep, insurance and any battery reserve."),
                ("Total cost", "The fall in value, plus the loan interest, plus the running costs, over 5, 8 and 10 years. The "
                 "down payment is not added again: the fall in value already counts the money tied up in the vehicle."),
                ("Break-even", "The first month when the EV has cost no more than each other fuel in total, kilometres included."),
            ])),
            ("A worked example", "<p>A car driven 1,000 km a month, bought with an 80% loan at 9.5% for 5 years, with the EV "
             "keeping 45% of its price after 5 years and the petrol car 50%:</p>" + worked +
             "<p>The EV costs more over 5 years, because the price and the loan are bigger, then less from about month 83. "
             "Change the km, the fuel price or the resale values and the answer moves.</p>"),
            ("What is, and is not, counted", ui.bullets([
                "<b>Counted:</b> the fall in value, loan interest, fuel or electricity, servicing, insurance, and any "
                "battery reserve you enter.",
                "<b>Not counted:</b> parking, tolls, tyres and fines, which are close to the same for every fuel. The "
                "<b>total cost of ownership calculator</b> adds them: " + ui.tool("vehicle-total-cost-of-ownership", "open it") + ".",
                "<b>Battery replacement.</b> Warranty terms and battery prices vary by maker and over time. The reserve is "
                "your own estimate: leave it blank to ignore it.",
                "<b>Subsidies and road-tax waivers.</b> They vary by state and vehicle and change often. Enter what you will "
                "actually get as the subsidy and it comes off the price.",
                "<b>Charging.</b> Home electricity is usually cheaper than a public charger. The home share sets the blend.",
            ])),
            ("The tax angle", ui.bullets([
                "<b>EV loan interest.</b> Section 80EEB (now 132 of the 2025 Act) allows up to ₹1.5 lakh a year, only on EV "
                "loans sanctioned from 1 April 2019 to 31 March 2023 and only in the old regime. A loan taken now does not "
                "qualify, so no tax saving is counted here. Check an older loan in the "
                + ui.tool("ev-tax-benefit-calculator", "EV tax benefit calculator") + ".",
                "<b>Business use.</b> A work vehicle’s depreciation (40% a year for an electric vehicle against 15% for a "
                "petrol or diesel car), interest and running costs can be a business expense. See the "
                + ui.tool("car-loan-tax-calculator", "car loan tax calculator") + ".",
                "<b>GST</b> on the vehicle is part of the price you enter and varies with the vehicle.",
            ])),
            _veh_nav.ev_tips(ui),
            ("Questions", ui.faq([
                ("Is an EV cheaper to run?", "Per km, usually: electricity costs less per km than petrol, especially at home. "
                 "Whether it is cheaper to own depends on the price gap, how far you drive and the resale values you assume."),
                ("What if I drive very little?", "Then the saving per year is small, and an EV’s higher price takes longer to earn "
                 "back. Try a lower figure for kilometres a month."),
                ("Why is the resale value a percentage?", "It is the most uncertain number here. Different makers and ages hold "
                 "value differently, so try a few."),
                ("Does the EV loan get a tax break?", "Only a loan sanctioned from 1 April 2019 to 31 March 2023, in the old regime. "
                 "A new loan does not."),
            ])),
            ("More vehicle tools", _near(ui, "ev-vs-petrol-cost-calculator")),
        ],
        sources=[EEB_SRC, ACT_SRC, RULES_SRC, GST_SRC],
        verified=VERIFIED,
    )


def _tco(ui):
    fld, seg, fs, chk = ui.fld, ui.seg, ui.fs, ui.chk
    form = (
        fs("The vehicle",
           _type(ui)
           + fld("price", "Price before taxes", "The price before GST, cess and road tax; ignored if you enter the on-road price", "10,00,000")
           + fld("gst", "GST, %", "Varies by vehicle; check the dealer’s quote. Blank means none", "18", dec=True)
           + fld("cess", "Cess, %", "Applies to some vehicles only. Blank means none", "", dec=True)
           + fld("road", "Road tax, % of the price", "Varies by state and vehicle, and some pay none. Blank means none", "10", dec=True)
           + fld("reg", "Registration and other charges", "", "15,000")
           + fld("onroad", "On-road price, if you know it", "From the dealer’s quote; it replaces the build-up above", "")
           + fld("yrs", "Years you will keep it", "Blank means 5; up to 15", "5"))
        + _fall(ui)
        + fs("If you borrow",
             fld("down", "Down payment", "Everything is the loan if blank, and the rate is typed", "3,00,000")
             + fld("rate", "Interest rate, % a year", "Leave blank for no loan. The grey example is not a quote", "9.5", dec=True)
             + fld("ten", "Tenure in years", "Blank: the example for this kind of vehicle", "5", dec=True)
             + fld("fee", "Processing fee, % of the loan", "Check your loan agreement; blank means none", "", dec=True))
        + fs("Running costs",
             fld("ins", "Insurance in year 1", "", "38,000")
             + fld("insdec", "Insurance falls by, % a year", "It usually falls as the vehicle ages. Blank means it stays the same", "8", dec=True)
             + fld("km", "Kilometres a month", "", "1,000")
             + fld("eff", "Efficiency, km per litre, kg or kWh", "Blank leaves fuel out", "15", dec=True)
             + fld("fuel", "Fuel or electricity price, ₹ a litre, kg or kWh", "Today’s price; it will change", "100", dec=True)
             + fld("fuelup", "Fuel price rises by, % a year", "Blank means flat", "3", dec=True)
             + fld("maint", "Servicing and upkeep in year 1", "", "15,000")
             + fld("maintup", "Upkeep rises by, % a year", "Blank means flat", "5", dec=True)
             + fld("tyre", "Cost of a set of tyres", "Blank leaves tyres out", "24,000")
             + fld("life", "Kilometres a set lasts", "", "40,000")
             + fld("park", "Parking and tolls, a month", "", "2,000")))
    worked = ui.table(
        ["Car, 5 years, ₹3 lakh down", "Sum", "Amount"],
        [["On-road price", "₹10,00,000 + 18% GST + 10% road tax + ₹15,000", "₹12,95,000"],
         ["Fall in value", "₹12,95,000 − resale ₹7,06,153 (15%, 12%, then 10% a year)", "₹5,88,847"],
         ["Loan interest and fee", "9.5% on ₹9,95,000 for 60 months, EMI ₹20,897, plus a 0.5% fee", "₹2,63,786"],
         ["Insurance", "₹38,000, falling 8% a year", "₹1,61,936"],
         ["Fuel", "12,000 km a year ÷ 15 × ₹100, rising 3% a year", "₹4,24,731"],
         ["Upkeep, tyres, parking and tolls", "₹82,884 + ₹36,000 + ₹1,20,000", "₹2,38,884"],
         ["Total over 5 years", "About ₹27,970 a month, ₹27.97 a km", "₹16,78,185"]])
    return dict(
        slug="vehicle-total-cost-of-ownership",
        group="vehicle",
        order=22,
        name="Vehicle total cost of ownership",
        title="Vehicle total cost of ownership calculator | TaxBachat",
        desc="Vehicle total cost of ownership of a car or two-wheeler for N years: price, loan interest, insurance, "
             "fuel, upkeep, tyres, tolls and the fall in value.",
        blurb="Every cost of owning a car or two-wheeler for N years: price, loan interest, insurance, fuel, upkeep, tyres, "
              "tolls and the fall in value, with the resale value left.",
        keywords=["total cost of ownership", "tco car", "cost of owning a car", "car running cost", "cost per km car",
                  "monthly cost of a car", "depreciation car", "two wheeler running cost", "car loan true cost"],
        h1="Vehicle total cost of ownership calculator",
        lede="Add every cost of keeping a car, two-wheeler or commercial vehicle for the years you plan to: the price and "
             "taxes, loan interest, insurance, fuel, upkeep, tyres, parking and the fall in value. See the cost a month and "
             "a km, and what you can sell it for at the end.",
        form=form,
        script="t/veh-o-tco.js",
        scripts=("t/loan-lib.js", "t/veh-o-lib.js"),
        layout="stack",
        example={"type": "car", "price": "1000000", "gst": "18", "road": "10", "reg": "15000", "yrs": "5", "down": "300000",
                 "rate": "9.5", "ten": "5", "fee": "0.5", "ins": "38000", "insdec": "8", "km": "1000", "eff": "15",
                 "fuel": "100", "fuelup": "3", "maint": "15000", "maintup": "5", "tyre": "24000", "life": "40000", "park": "2000"},
        css=CSS,
        who=["salaried", "biz"],
        next=[("fastag-annual-pass-calculator", "Pay highway tolls? See if the FASTag annual pass saves money", "en"),  # round-92
              ("motor-insurance-renewal-check", "Insurance due? Claim, or keep the bonus", "en"),  # round-115
              ("vehicle-scrappage-benefit-checker", "Old vehicle? Scrap it or sell it", "en")],
        related=["depreciation-and-the-180-day-rule", "gst-input-tax-credit", "car-from-your-employer",
                 "electric-vehicle-loan-interest-80eeb"],
        assume="Total cost is the fall in value plus interest and fee plus running costs. Depreciation rates, tax rates, "
               "prices and the end value are examples or estimates; enter your own.",
        sections=[
            ("How it works", ui.steps([
                ("The price", "From the price before taxes we add GST, cess, road tax and registration to get the on-road price. "
                 "If you have the dealer’s on-road price, type it instead."),
                ("The fall in value", "Each year the vehicle is worth a share less than the year before: you set the rates for "
                 "year 1, year 2 and later years, or use the examples. What is left after your years is the resale value."),
                ("The loan", "From the down payment, rate and tenure we work the EMI and the interest each year on the "
                 "reducing balance, plus any processing fee."),
                ("Running costs", "Insurance (falling a set share each year), fuel (rising), upkeep (rising), tyres and "
                 "parking and tolls, year by year."),
                ("The total", "The fall in value, interest and fee, and running costs, divided into a cost a month and a km."),
            ])),
            ("A worked example", "<p>A ₹10 lakh car (before taxes), driven 1,000 km a month for 5 years, with ₹3 lakh down on a "
             "9.5% loan:</p>" + worked +
             "<p>It costs about ₹16.8 lakh over 5 years, and you could still sell it for roughly ₹7.1 lakh. You would have paid "
             "out about ₹23.8 lakh in cash over the same time; less the ₹7.1 lakh resale value, that is the ₹16.8 lakh.</p>"),
            ("Why the fall in value is a cost", ui.bullets([
                "Buying a vehicle is not itself a cost: you swap cash for something you can sell. The cost is the fall in "
                "what it is worth. We count that, not the price, so nothing is counted twice.",
                "Cash paid out, less the resale value, plus any loan still owed, equals the total cost shown.",
                "A newer vehicle falls the most in its first years: that is why year 1 is its own rate.",
                "The rates are examples for each kind of vehicle, not forecasts. A used vehicle usually falls less in rupees.",
            ])),
            ("Taxes on the vehicle itself", ui.bullets([
                "<b>GST and cess</b> differ by vehicle type, engine size and length, and the rules have changed. Use the rate on "
                "your dealer’s quote. Electric vehicles carry a lower GST rate than petrol and diesel cars.",
                "<b>Road tax and registration</b> are state matters, and many states cut or waive them for electric vehicles for "
                "a limited time. Enter yours, or the on-road price.",
                "<b>No GST credit</b> is available to most buyers on a car for carrying people, so GST is part of the cost.",
            ])),
            ("Used for business or a profession?", "<p>The work share of the loan interest, the depreciation and the running "
             "costs can be a business expense, which brings down the cost after tax. This page counts none of that: the "
             + ui.tool("car-loan-tax-calculator", "car loan tax calculator") + " works out the deductible share. A vehicle for "
             "your own use gets no tax break in either regime.</p>"),
            ("Questions", ui.faq([
                ("Why is the total less than what I pay out?", "Because you keep a vehicle worth something. Cash out minus the "
                 "resale value is the cost; so is the fall in value plus interest and running costs."),
                ("Can I leave things out?", "Yes. Blank fields count as zero, and a blank efficiency or fuel price leaves fuel out."),
                ("How do I compare fuels?", "Use the " + ui.tool("ev-vs-petrol-cost-calculator", "EV against petrol, diesel and CNG calculator") + "."),
                ("What about the choice to pay cash or lease?", "Use the " + ui.tool("car-buy-lease-or-cash-calculator", "buy, lease or pay cash calculator") + "."),
            ])),
            ("More vehicle tools", _near(ui, "vehicle-total-cost-of-ownership")),
        ],
        sources=[RULES_SRC, ACT_SRC, GST_SRC],
        verified=VERIFIED,
    )


def tools(ui):
    return [_buy(ui), _ev(ui), _tco(ui)]
