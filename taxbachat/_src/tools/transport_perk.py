"""Transport employer free travel perk (round 75, English only): staff of a bus, shipping, goods or other transport
business whose family travels, or sends goods, free or cheaply in the employer's vehicles. The perquisite under rule
15(4), Table III, serial 4 of the Income-tax Rules, 2026; the total and the extra tax through TB.tax.compute.
Script: static/t/transport-perk.js. Tests: tests/transport_perk.json. CSS prefix: tf-.

Read on 27 December 2026:
  - Income-tax Rules, 2026 (G.S.R. 198(E)): rule 15(4), Table III, serial 4: "Provision by an employer who is engaged in
    the carriage of passengers or goods, to any employee (not being an employee of an airline or the railways) or to any
    member of his household, for personal or private journey free of cost or at concessional fare, in any conveyance
    owned, leased or made available by any other arrangement by such employer for the purpose of transport of passengers
    or goods"; value: "Value at which such benefit or amenity is offered by such employer to the public as reduced by the
    amount, if any, paid by or recovered from the employee". Rule 15(5), Table IV, serial 9: any other benefit, at "cost
    to the employer under an arm's length transaction as reduced by the employee's contribution". Rule 15(8)(f): member
    of household. Rule 17: the section 17(1)(c)(ii) salary amount (imported from tools/household_perks.py).
  - Income-tax Act, 2025, Gazette text (egazette 265620), section 17(1)(c) (page 38), 17(2)(e) (page 39): not a
    perquisite: "any expenditure incurred by the employer for the use of any vehicle for journey by the assessee from
    his residence to his office or other place of work, or from such office or place to his residence". Section 2(79)
    (page 18). Finance Act 2026 does not amend section 17.
Not settled by the text, so hedged on the page: (a) rule 15(4) does not name the clause of section 17(1) it values; taken
as 17(1)(c), as in household_perks and employer_school; (b) serial 4 leaves out airline and railway staff but does not
say their free travel is exempt, and Table IV serial 9 is a catch-all: shown as "not valued by this rule", not as tax-free."""

from tools.household_perks import RULE as HP_RULE

SLUG = "transport-employer-free-travel-perk"
VERIFIED = "2026-12-27"

RULE = dict(specSal=HP_RULE["specSal"])

ACT = ("Income-tax Act, 2025 (Gazette of India, Extraordinary, Part II, Section 1): section 17(1)(c), benefits (Gazette "
       "page 38); section 17(2)(e), travel between home and work (page 39); section 2(79), substantial interest (page 18) "
       "(e-Gazette)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026 (G.S.R. 198(E), 20 March 2026): rule 15(4), Table III, serial 4, free or concessional "
         "travel; rule 15(5), Table IV, serial 9; rule 15(8)(f); rule 17 (Income Tax Department)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")

CSS = ".tf-l{margin:6px 0 0;padding-inline-start:20px}.tf-l li{margin:4px 0}"


def tools(ui):
    fs, fld, seg, sel, chk = ui.fs, ui.fld, ui.seg, ui.sel, ui.chk
    trip = (fld("fare_{i}", "Fare or freight your employer charges the public, one way for one person or load",
                "The price on the day for the same seat, cabin or load", "1,200")
            + fld("num_{i}", "How many of these in the year", "Family of 4, there and back: 8. Blank counts as 1", "1")
            + fld("paid_{i}", "What you pay for each one", "0 if free; or the staff fare"))
    form = (
        fs("You",
           seg("regime", "Your regime", [("new", "New"), ("old", "Old")], p="regime")
           + fld("salary", "Gross salary in money a year, without this perk", "To work out the extra tax, and the "
                 "₹4 lakh test", "15,00,000", p="salary")
           + chk("dir", "I am a director of my employer company, or hold shares with 20% or more of its votes")
           + sel("biz", "Your employer's business", [
               ("bus", "Buses, coaches or taxis"),
               ("ship", "Ships, ferries or cruises"),
               ("goods", "Trucks, couriers or other transport of people or goods"),
               ("air", "An airline"),
               ("rail", "The railways"),
               ("none", "Not a transport business")]))
        + ui.rep("jr", "Private journeys, free or at a staff fare", trip, label="Journey", add="Add another journey",
                 most=12, least=1, note="By you or your household. Leave out work trips and travel between home and work."))
    return [dict(
        slug=SLUG,
        group="salary", order=36,
        name="Transport employer free travel perk",
        title=f"Free travel perk for bus, shipping and transport staff, FY {ui.TAX_YEAR}",
        blurb="Work for a bus, shipping or transport business and your family travels free? See the taxable perk at the "
              "public fare and the extra tax.",
        keywords=["free travel perquisite", "bus company staff free travel", "shipping staff free ticket",
                  "concessional fare employee", "airline staff free ticket tax", "railway pass taxable", "staff fare",
                  "transport employee perk", "rule 15 table iii"],
        h1="Free travel perk for transport staff",
        desc=f"Transport employer free travel perk for FY {ui.TAX_YEAR}: private journeys at the public fare less what "
             "you pay, the airline and railway exclusion, and the tax.",
        lede="Free or cheaper private journeys in your transport employer's vehicles can be taxed as salary, at the fare "
             "the public pays less what you pay. Airline and railway staff are left out of this rule. Enter the journeys to "
             "see the taxable value and the extra tax. Nothing leaves your browser.",
        form=form, script="t/transport-perk.js", css=CSS, layout="stack",
        data=dict(rule=RULE),
        example={"regime": "new", "salary": "1500000", "biz": "bus", "fare_1": "1200", "num_1": "8", "paid_1": "200",
                 "fare_2": "2500", "num_2": "4", "paid_2": "0"},
        empty="Enter the public fare for a journey you or your family took.",
        out_title="Your free travel perk",
        next=[("holiday-and-tour-perk-calculator", "Employer paid for a holiday or family on tour", "en"),
              ("employer-school-perk-calculator", "Your child at your employer's school? The perk", "en"),
              ("household-perks-perquisite-calculator", "Staff, utilities, club or card your employer pays", "en")],
        assume=f"Tax year {ui.TAX_YEAR}, a resident employee, journeys within the year. The extra tax is your tax with and "
               "without the perk, from the site's tax engine, with the standard deduction and cess. Your employer's "
               "payroll values the perk on Form 16.",
        sections=[
            ("How it is valued", ui.steps([
                ("The public fare, less what you pay", "The value at which your employer offers the same journey to the "
                 "public, less what you pay or is cut from your pay (rule 15(4), Table III, serial 4)."),
                ("Which employers", "One in the business of carrying passengers or goods. The vehicle can be owned, "
                 "leased or arranged in another way."),
                ("Airline and railway staff", "The rule leaves them out, so their free or staff-fare travel is not valued "
                 "this way. The rule does not say in words that it is tax-free."),
                ("Which journeys", "Personal or private ones, by you or your household: spouse, children and their "
                 "spouses, parents, servants and dependants (rule 15(8)(f)). Your travel between home and work in your "
                 "employer's vehicle is not a perk (section 17(2)(e))."),
                ("Who is taxed", "This page treats it as a benefit under section 17(1)(c): taxed if you are a director, "
                 "hold 20% or more of the votes (section 2(79)), or your salary in money is over ₹4 lakh (rule 17)."),
                ("The extra tax", "Your tax for the year with and without the perk, in the regime you pick. The perk is "
                 "taxed as salary in both regimes."),
            ])),
            ("What to keep and ask", ui.bullets([
                "Each ticket or pass, with the date, route and who travelled.",
                "The public fare on that day, from your employer's fare list or booking page.",
                "Proof of the staff fare you paid.",
                "That the perk shows on your Form 16 and that TDS was cut on it.",
            ])),
            ("Questions", ui.faq([
                ("My employer is not a transport business but paid for our tickets.", "Then this rule does not apply. A "
                 "holiday your employer pays for is valued at its cost: use the "
                 + ui.tool("holiday-and-tour-perk-calculator", "holiday and tour perk calculator") + "."),
                ("Fares change by the day. Which one counts?", "The rule says the value offered to the public and does "
                 "not say on which date. This page asks for the fare on the day of the journey; check with payroll."),
                ("Is anything I type saved?", "Only in this browser, so the page remembers your figures; Start again "
                 "clears them."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body.",
        sources=[ACT, RULES], verified=VERIFIED,
    )]
