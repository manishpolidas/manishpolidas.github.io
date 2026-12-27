"""Holiday and tour perk calculator (round 75, English only): a holiday your employer pays for, family on your official
tour, or an official tour extended into a vacation. The perquisite for each trip under rule 15(5), Table IV, serial 2 of
the Income-tax Rules, 2026; the total and the extra tax through TB.tax.compute. Script: static/t/holiday-perk.js.
Tests: tests/holiday_perk.json. CSS prefix: ht-.

Read on 27 December 2026:
  - Income-tax Act, 2025, Gazette text (egazette 265620), section 17(1)(e) (page 38): "the value of any other benefit or
    amenity, as may be prescribed": no salary or director test, unlike section 17(1)(c). Finance Act 2026 does not amend
    section 17.
  - Income-tax Rules, 2026 (G.S.R. 198(E)), rule 15(5)(a) ("In terms of provisions contained in section 17(1)(e)"),
    Table IV, serial 2: "The value of travelling, touring, accommodation and any other expenses paid for or borne or
    reimbursed by the employer for any holiday availed of by the employee or any member of his household, other than
    concession or assistance referred to in rule 277"; value: "the sum equal to the amount of the expenditure incurred
    by such employer in that behalf"; conditions: "(v) Where such facility is maintained by the employer, and is not
    available uniformly to all employees, the value of benefit shall be taken to be the value at which such facilities
    are offered by other agencies to the public; or (w) where the employee is on official tour and the expenses are
    incurred in respect of any member of his household accompanying him, the amount of expenditure so incurred shall be
    an amenity; or (x) where any official tour is extended as a vacation, the value of such fringe benefit shall be
    limited to the expenses incurred in relation to such extended period of stay or vacation as reduced by the amount,
    if any, paid or recovered from the employee". Rule 15(8)(f): "member of household" includes spouse, children and
    their spouses, parents, servants and dependants.
  - Rule 278: leave travel concession conditions (Schedule III, Table, Sl. No. 8).
Not settled by the text, so hedged on the page: (a) recovery is written only in condition (x); this page takes it off
every trip and gives the other figure in a note; (b) serial 2 leaves out the concession "referred to in rule 277", but
rule 277 is about provident fund interest and the leave travel rule is 278: read as leave travel concession; (c) an
employer's own facility open to all employees alike: condition (v) does not apply, so the employer's cost is taken."""

SLUG = "holiday-and-tour-perk-calculator"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025 (Gazette of India, Extraordinary, Part II, Section 1): section 17(1)(e), other prescribed "
       "benefits and amenities (Gazette page 38) (e-Gazette)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026 (G.S.R. 198(E), 20 March 2026): rule 15(5), Table IV, serial 2, holidays and tours; "
         "rule 15(8)(f), member of household; rule 278, leave travel concession (Income Tax Department)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")

CSS = ".ht-l{margin:6px 0 0;padding-inline-start:20px}.ht-l li{margin:4px 0}"


def tools(ui):
    fs, fld, seg, sel = ui.fs, ui.fld, ui.seg, ui.sel
    trip = (sel("kind_{i}", "What kind of trip", [
                ("hol", "A holiday for me or my household"),
                ("fam", "My official tour, with family along"),
                ("ext", "My official tour, extended into a vacation")])
            + fld("trav_{i}", "Travel your employer paid", "Family along: only their share. Extended tour: only the "
                  "extra days. The same for the costs below")
            + fld("stay_{i}", "Stay your employer paid", "Hotel or guest house, or its cost of its own holiday home")
            + fld("tour_{i}", "Touring and sightseeing")
            + fld("oth_{i}", "Meals and anything else")
            + fld("lta_{i}", "Of the travel, your leave travel concession", "For a holiday in India: it is worked out "
                  "separately, so it is left out here")
            + sel("fac_{i}", "Where you stayed", [
                ("out", "A hotel or place not run by my employer"),
                ("own", "My employer's own holiday home, not open to all employees alike"),
                ("all", "My employer's own holiday home, open to all employees alike")])
            + fld("pub_{i}", "What others charge the public for a similar stay", "Only for an employer's own holiday "
                  "home not open to all alike")
            + fld("pay_{i}", "What you paid, or was cut from your pay", "Towards the costs above"))
    form = (
        fs("You",
           seg("regime", "Your regime", [("new", "New"), ("old", "Old")], p="regime")
           + fld("salary", "Gross salary a year, without this perk", "To work out the extra tax", "15,00,000", p="salary"))
        + ui.rep("tr", "Your trips", trip, label="Trip", add="Add another trip", most=8, least=1))
    return [dict(
        slug=SLUG,
        group="salary", order=35,
        name="Holiday and tour perk calculator",
        title=f"Holiday and tour perk calculator: employer-paid trips, FY {ui.TAX_YEAR}",
        blurb="Employer paid for a holiday, your family on an official tour, or extra days after it? See the taxable "
              "perk for each trip and the extra tax.",
        keywords=["employer paid holiday tax", "holiday perquisite", "spouse on official tour", "tour extended vacation",
                  "company holiday home", "offsite with family", "incentive trip tax", "rule 15 table iv",
                  "travelling touring accommodation perquisite"],
        h1="Holiday and tour perk calculator",
        desc=f"Holiday and tour perk calculator for FY {ui.TAX_YEAR}: the taxable value of an employer-paid holiday, "
             "family on an official tour or extra days, and the tax.",
        lede="A holiday your employer pays for is taxed as salary, and so are your family's costs on an official tour and "
             "the extra days when a tour turns into a vacation. Enter each trip to see its taxable value and the extra "
             "tax. Nothing leaves your browser.",
        form=form, script="t/holiday-perk.js", css=CSS, layout="stack",
        example={"regime": "new", "salary": "1800000", "kind_1": "fam", "trav_1": "40000", "stay_1": "10000",
                 "oth_1": "6000", "pay_1": "6000", "kind_2": "hol", "trav_2": "30000", "stay_2": "8000",
                 "fac_2": "own", "pub_2": "24000", "pay_2": "4000"},
        empty="Enter what your employer paid for a trip.",
        out_title="Your holiday and tour perk",
        next=[("transport-employer-free-travel-perk", "Work for a bus, shipping or transport firm? Free family travel", "en"),
              ("lta-block-tracker", "Leave travel concession: journeys left in the block"),
              ("household-perks-perquisite-calculator", "Staff, utilities, club or card your employer pays", "en")],
        assume=f"Tax year {ui.TAX_YEAR}, a resident employee, trips within the year. The extra tax is your tax with and "
               "without the perk, from the site's tax engine, with the standard deduction and cess. Your employer's "
               "payroll values the perk on Form 16.",
        sections=[
            ("How each trip is valued", ui.steps([
                ("A holiday", "What your employer spends on travel, stay, touring and anything else for you or a member "
                 "of your household (rule 15(5), Table IV, serial 2)."),
                ("Your employer's own holiday home", "If it is not open to all employees alike, the stay is valued at "
                 "what others charge the public for a similar place. If it is open to all alike, the rule gives no "
                 "separate value, so this page takes your employer's cost."),
                ("Family on your official tour", "What your employer spends on the family members who come along. Your "
                 "own official travel is not counted here."),
                ("A tour extended into a vacation", "Only the costs of the extra days, less what you pay."),
                ("Who counts as household", "Your spouse, children and their spouses, parents, servants and dependants "
                 "(rule 15(8)(f))."),
                ("Any salary level", "This perk falls under section 17(1)(e), which has no salary or director test. It "
                 "is taxed as salary in both regimes."),
            ])),
            ("What to keep and ask", ui.bullets([
                "The tour approval, with its official dates, so the extra days are clear.",
                "Bills split between you and your family, and between official and extra days.",
                "Proof of anything you paid back.",
                "Whether payroll takes off what you paid, and that the perk shows on your Form 16.",
            ])),
            ("Questions", ui.faq([
                ("Is leave travel concession counted here?", "No. The rule leaves it out, and it has its own conditions "
                 "in rule 278. The rule's text points to rule 277, which is about provident fund interest; this page "
                 "reads that as the leave travel concession. Check it with the "
                 + ui.tool("salary-allowances-tax-free-calculator", "salary allowances calculator") + "."),
                ("I paid back part of the cost. Does it come off?", "For an extended tour the rule says so. For the "
                 "other trips it does not say it in words; this page takes it off, since your employer's net spending is "
                 "lower, and shows the figure without it in a note."),
                ("Is a team offsite a holiday?", "The rule is about holidays. A trip that is really for work is not one, "
                 "but the rule does not define the line. Ask payroll how it treats the offsite."),
                ("Is anything I type saved?", "Only in this browser, so the page remembers your figures; Start again "
                 "clears them."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body.",
        sources=[ACT, RULES], verified=VERIFIED,
    )]
