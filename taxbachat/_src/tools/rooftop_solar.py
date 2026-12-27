"""Rooftop solar payback (round 86, D18): cost after the subsidy, saving a month, years to get the money back, a loan.

The central subsidy is stated only from the PIB releases in SUBSIDY and STATUS, read on 27 December 2026 (quotes in
VERIFY.md, round-86 block). New applications were PAUSED on that day, so the page starts by counting no subsidy.
System cost, tariff, upkeep, loan and state help are the visitor's. 100 units a month for each kW is an example worked
from PIB's "3 kW ... more than 300 units a month". Script: static/t/rooftop-solar.js. Tests: tests/rooftop_solar.json.
"""

VERIFIED = "2026-12-27"
SLUG = "rooftop-solar-payback-calculator"
PIB = "https://www.pib.gov.in/PressReleasePage.aspx?PRID="
PORTAL = "https://www.pmsuryaghar.gov.in"

# PM Surya Ghar: Muft Bijli Yojana, one home. Rupees for each kW: the first 2 kW, then the third kW, nothing beyond.
# PRID 2042620 (7 August 2024), Annexure I; the 2010133 release (29 February 2024) gives 30,000, 60,000 and 78,000.
SUBSIDY = {"first": 30000, "next": 18000, "first_sp": 33000, "next_sp": 19800, "firstKw": 2, "maxKw": 3,
           "src": PIB + "2042620", "read": "2026-12-27"}
# PRID 2351419 (18 December 2026): no new applications; PRID 2349929 (15 December 2026): ends on 31 March 2027.
STATUS = {"paused": "18 December 2026", "ends": "31 March 2027", "src": PIB + "2351419", "read": "2026-12-27"}
LIFE = 25  # years: "the 25-year lifetime of rooftop systems", PRID 2010133


def tools(ui):
    fld, seg, fs, t = ui.fld, ui.seg, ui.fs, ui.tool
    S = SUBSIDY
    inr = ui.inr
    cap, cap_sp = 2 * S["first"] + S["next"], 2 * S["first_sp"] + S["next_sp"]
    form = (
        fs("The solar system",
           fld("s_kw", "Size, kW", "From the seller’s quote", "3", dec=True).replace("<input ", "<input data-nowords ", 1)
           + fld("s_cost", "Price for each kW", "Full price before any subsidy ÷ size. Ask two or three sellers", "60,000")
           + fld("s_gen", "Units made a month, for each kW", "Example you can change. It is less with shade, dust or a poor roof angle", "100", dec=True, val="100"))
        + fs("Your electricity",
             fld("s_use", "Units you use a month", "Average of your last 12 bills", "300", dec=True)
             + fld("s_rate", "What a unit costs you, ₹", "Use the rate of your highest slab, with duty. It is on your bill", "7", dec=True))
        + fs("Subsidy",
             seg("s_sub", "Central subsidy (PM Surya Ghar)", [("no", "Don’t count it"), ("yes", "Count it"), ("own", "My own figure")],
                 f"New applications were paused as of {STATUS['paused']}. Count it only if yours is already in, or to see what a slot would be worth")
             + ui.chk("s_hill", "My state gets the higher “special category” rate", "Ask your electricity company if you are not sure")
             + fld("s_own", "Your own figure for the central subsidy", "Used only if you chose My own figure", "0")
             + fld("s_state", "State subsidy", "Only if your state has confirmed it. Blank means none", "0"))
        + ui.opt("A loan for it",
                 fld("s_loan", "Loan amount", "Blank means no loan", "1,00,000")
                 + fld("s_lrate", "Interest rate, % a year", "From your bank", "8", dec=True)
                 + fld("s_lyrs", "Years to repay", "", "5", dec=True))
        + ui.opt("Extra units, upkeep and price changes",
                 fld("s_exp", "What you get for each extra unit, ₹", "For units you make but don’t use. Your electricity company sets it. Blank means nothing", "0", dec=True)
                 + fld("s_up", "Upkeep a year", "Cleaning, repairs, a share of a new inverter", "1,200")
                 + fld("s_fall", "Solar output falls each year by, %", "Blank means no fall", "0", dec=True)
                 + fld("s_rise", "Electricity price rises each year by, %", "Blank means no rise", "0", dec=True))
    )
    rates = ui.table(["Size", "Most states", "Special category states"], [
        ["1 kW", inr(S["first"]), inr(S["first_sp"])],
        ["2 kW", inr(2 * S["first"]), inr(2 * S["first_sp"])],
        ["3 kW or more", inr(cap), inr(cap_sp)]])
    example = ui.table(["3 kW at ₹60,000 a kW", "No subsidy", f"With {inr(cap)}"], [
        ["Price", "₹1,80,000", "₹1,80,000"],
        ["You pay", "₹1,80,000", "₹1,02,000"],
        ["Saving a month: 300 units × ₹7, less ₹100 upkeep", "₹2,000", "₹2,000"],
        ["Money back in", "7 years 6 months", "4 years 3 months"]])
    return [dict(
        slug=SLUG, group="money", also=["family"], order=34,
        name="Rooftop solar payback calculator",
        blurb="What rooftop solar costs after any subsidy, what it cuts from your bill, and how long to get your money back.",
        desc="Rooftop solar payback calculator: enter the size, price and your electricity rate to see your cost, monthly saving "
             "and the years to get your money back.",
        keywords=["solar", "rooftop solar", "solar panel", "solar subsidy", "pm surya ghar", "muft bijli yojana", "solar payback",
                  "solar lagane ka kharcha", "solar loan", "net metering"],
        h1="Rooftop solar payback calculator",
        lede="Thinking of solar panels on your roof? Enter the size, the price and what a unit of electricity costs you. See what you "
             "pay, what you save each month, and when you get your money back.",
        form=form, script="t/rooftop-solar.js", scripts=("t/loan-lib.js",),
        data={"sub": {k: S[k] for k in ("first", "next", "first_sp", "next_sp", "firstKw", "maxKw")}, "life": LIFE,
              "paused": STATUS["paused"], "ends": STATUS["ends"]},
        example={"s_kw": "3", "s_cost": "60000", "s_gen": "100", "s_use": "300", "s_rate": "7", "s_up": "1200"},
        empty="Enter the size, the price and your electricity rate.",
        out_title="Your solar payback",
        small="Information, not advice. A seller’s quote and your electricity company’s rules decide the real figures.",
        next=[("electricity-bill-calculator", "See which appliance uses the most units", "en"),
              ("emi-calculator", "Check the loan EMI"),
              ("ev-vs-petrol-cost-calculator", "Charging a car at home? EV against petrol"),
              ("household-budget-planner", "Fit the cost into your monthly budget", "en")],
        assume="One home on the grid. Solar units first replace the units you use in the same month. Interest you could earn on "
               "your own money is not counted.",
        sections=[
            ("Is the central subsidy open now?", ui.bullets([
                f"<b>Not for new applications, when we checked on {ui.date_words(VERIFIED)}.</b> "
                f"The government said on {STATUS['paused']} that applications had reached the target of one crore homes, so it had stopped taking new ones.",
                "It is removing applications that have not moved, and will announce new slots, with a date and time, on the national portal. Slots may "
                f"have opened since: check <a href=\"{PORTAL}\" rel=\"noopener\">pmsuryaghar.gov.in</a>. The government asks people to rely only on that portal.",
                f"The scheme itself is due to end on {STATUS['ends']}.",
                "So don’t sign for a system only because a seller promises the subsidy. See if it is worth it to you without it.",
            ])),
            ("How much is the subsidy?", rates
             + "<p>That is for one home’s own system, worked out from rates the government gave Parliament in August 2024. We found no later change "
               "in the releases we read. For a size in between, such as 2.5 kW, we count the part of a kW in proportion.</p>"
               "<p>The release does not list the special category states for homes. For farm solar pumps it gives more help to the North Eastern "
               "states, Sikkim, Jammu and Kashmir, Ladakh, Himachal Pradesh, Uttarakhand, Lakshadweep and the Andaman and Nicobar Islands. "
               "Ask your electricity company whether the higher home rate applies to you.</p>"),
            ("How it works", ui.steps([
                ("What you pay", "Size × price for each kW, less the subsidy you chose to count."),
                ("Units made", "Size × units a month for each kW. We start at 100, because the government says a 3 kW system can make more than 300 units a "
                 "month on average. Your roof may make less."),
                ("Saving", "Units you no longer buy × what a unit costs you. Extra units count only at the rate you enter. Upkeep comes off."),
                ("Money back", "We add the savings month by month until they cover what you paid, with any loan interest."),
            ])),
            ("A worked example", "<p>Ravi uses 300 units a month and pays ₹7 for each. The prices are made up.</p>" + example
             + "<p>If his system runs for 25 years at the same saving, he is ahead by ₹4,20,000 without the subsidy.</p>"),
            ("Before you sign", ui.bullets([
                "Fixed charges on your bill usually stay, even if you buy no units. This page does not count them as saved.",
                "Ask your electricity company how it counts units you send to the grid, and what it pays for extra ones. Rules differ by state.",
                "The subsidy is paid to your bank account after the system is in, so you may need the full price first.",
                "Bigger is not always better. The central subsidy stops growing at 3 kW, and units you can’t use may earn little.",
            ])),
            ("Questions", ui.faq([
                ("Is there a cheap loan for rooftop solar?", "The government said on 28 July 2026 that nationalised banks offer a loan without security for this scheme at "
                 "5.75% a year for the present, over 10 years. The rate moves with the RBI’s repo rate. Ask your bank what it charges today, and enter that."),
                ("Which electricity rate should I enter?", "The rate of the highest slab you reach, plus duty. Solar removes your costliest units first. If it covers "
                 f"most of your use, enter a lower, average rate. The {t('electricity-bill-calculator', 'electricity bill calculator')} shows both."),
                ("Can a housing society get it?", "There is a separate rate for shared areas of a society. This page is for one home."),
                ("Will my bill be zero?", "Sometimes the unit charges are. It depends on your use, the season and your electricity company’s fixed charges."),
            ])),
        ],
        sources=[
            ("Press Information Bureau, 18 December 2026: new applications paused, watch the national portal for slots", STATUS["src"]),
            ("Press Information Bureau, 15 December 2026: the scheme ends on 31 March 2027", PIB + "2349929"),
            ("Press Information Bureau, 7 August 2024: subsidy for each kW, with the special category rates", S["src"]),
            ("Press Information Bureau, 29 February 2024: Cabinet approval, amounts by size, units from 3 kW, 25-year life", PIB + "2010133"),
            ("Press Information Bureau, 28 July 2026: loan at 5.75% for the present, over 10 years", PIB + "2290407"),
            ("Press Information Bureau, 24 March 2026: subsidy paid to the bank account through the national portal", PIB + "2244670"),
        ],
        verified=VERIFIED, who=["home", "salaried"],
    )]
