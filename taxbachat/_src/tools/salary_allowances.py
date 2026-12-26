"""Salary allowances: how much is tax-free. Leave travel allowance (LTA), children's education and hostel allowances,
transport allowance for employees with a disability, uniform allowance, and the travel, transfer, daily and conveyance
allowances for official duty. Script: static/t/salallow.js.

Every limit below was read on 2026-12-22 from the notified Income-tax Rules, 2026 (PDF on the e-filing portal) and the
Income-tax Act, 2025 as printed in the Gazette:
  - Act, Schedule III, Table Sl. No. 8 (travel concession on leave, "shall in no case exceed the amount of expenses
    actually incurred"), Sl. No. 12 (allowances "to the extent to which such expenses are actually incurred"),
    Sl. No. 13, Note 2 ("family" for Sl. No. 8), and section 202(2)(a)(i) and (ii) (the new regime drops Sl. Nos. 8,
    12 and 13 other than what the Rules prescribe);
  - Rules, rule 278(1) to (6) (LTA: fare limits by mode, ₹30 a km, two journeys in a block of four calendar years
    from 2022, the carry-over, two children);
  - Rules, rule 280(1)(a) to (d) and (g), rule 280(2) Table Sl. Nos. 7, 8 and 10, and rule 280(3) (what the new
    regime keeps: 280(1)(a) to (d) and Sl. No. 10)."""

VERIFIED = "2026-12-22"

RULES_PDF = ("Income-tax Rules, 2026, rules 278 and 280, as notified on 20 March 2026 (PDF, e-filing portal)",
             "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")
R278 = ("Rule 278: travel concession (LTA)", "https://www.incometaxindia.gov.in/w/rule-278-1")
R280 = ("Rule 280: allowances that are exempt", "https://www.incometaxindia.gov.in/w/rule-280-1")
ACT = ("Income-tax Act, 2025, Schedule III Table Sl. Nos. 8, 12 and 13 and section 202(2) (PDF)",
       "https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf")

# The figures, each with where it is in the text.
LIM = {
    "cea": 3000,        # rule 280(2) Table Sl. No. 7: ₹3000 per month per child, up to two children
    "hostel": 9000,     # Sl. No. 8: ₹9000 per month per child, up to two children
    "kids": 2,          # Sl. Nos. 7 and 8: "up to a maximum of two children"
    "taMetro": 15000,   # Sl. No. 10(i): metro cities, ₹15000 plus dearness allowance thereon per month
    "taOther": 8000,    # Sl. No. 10(ii): other cities, ₹8000 (plus dearness allowance) per month
    "km": 30,           # rule 278(1)(iii)(B): ₹30 per kilometre, no rail and no recognised public transport
    "journeys": 2,      # rule 278(2): two journeys in a block of four calendar years
    "blockFrom": 2022,  # rule 278(2): blocks commence from the calendar year 2022, so 2022-25 and 2026-29
    "blockLen": 4,
}

# LTA journey modes, rule 278(1).
MODES = [
    ("air", "By air: up to the fare for the class you are entitled to, shortest route (278(1)(i))"),
    ("rail", "Places linked by rail, any mode but air: up to the AC first-class rail fare (278(1)(ii))"),
    ("pub", "No rail, but recognised public transport: up to its first-class or deluxe fare (278(1)(iii)(A))"),
    ("road", "No rail and no recognised public transport: ₹30 a km, shortest route (278(1)(iii)(B))"),
]

CSS = (".slw-row .fld:first-child{grid-template-columns:minmax(0,1fr)}.slw-row .fld select{width:100%}"
       ".slw-if[hidden]{display:none}")


def _if(modes, inner):
    """Shown in a journey row only for these modes (static/t/salallow.js toggles them)."""
    return f'<div class="slw-if" data-modes="{modes}">{inner}</div>'


def tools(ui):
    fld, seg, sel, chk = ui.fld, ui.seg, ui.sel, ui.chk
    kids = [("0", "None"), ("1", "One"), ("2", "Two or more")]
    trips = ui.rep("tr", "LTA journeys in tax year 2026-27", (
        '<div class="slw-row">'
        + sel("md_{i}", "How you travelled", MODES, "The rule sets the most that counts by mode")
        + sel("wh_{i}", "When the journey started", [("y26", "April to December 2026"), ("y27", "January to March 2027")],
              "Decides whether a journey carried over from 2022-2025 can be used")
        + fld("co_{i}", "Fare you paid", "Tickets only, for you and family who count; not hotels, food or taxis there",
              "60,000")
        + _if("air rail pub", fld("li_{i}", "The most the rule allows",
                                  "The fare above, but for the class the rule names, by the shortest route. Blank: "
                                  "what you paid is within it", "55,000"))
        + _if("road", fld("km_{i}", "Distance by the shortest route, km", "₹30 a km", "400", dec=True))
        + chk("ab_{i}", "Part of the trip was outside India", "Then the rule does not cover it")
        + '</div>'),
        label="Journey", add="Add another journey", least=1, most=6,
        note="One row for each journey you claim this year. Only travel within India on leave counts.")
    form = (
        ui.fs("Your regime", seg("regime", "Regime you use for tax year 2026-27",
                                 [("old", "Old regime"), ("new", "New regime")],
                                 "The new regime keeps only work travel, daily, conveyance and the disability transport "
                                 "allowance (rule 280(3))", p="regime"))
        + ui.fs("Leave travel allowance (LTA)",
                fld("lta", "LTA in your salary this year", "What your employer pays or reimburses as LTA", "50,000")
                + sel("prev", "Journeys you got exempt in 2022 to 2025",
                      [("2", "Two"), ("1", "One"), ("0", "None")],
                      "If fewer than two, one journey can move into 2026 (rule 278(3))")
                + sel("done", "Journeys already exempt in January to March 2026", [("0", "None"), ("1", "One"),
                                                                                    ("2", "Two")],
                      "From your previous tax year’s pay; they count in the 2026 to 2029 block"))
        + trips
        + ui.opt("Children’s education and hostel allowances",
                 fld("cea_m", "Children’s education allowance a month", "", "6,000")
                 + sel("cea_k", "Children it is for", kids)
                 + fld("cea_mo", "Months you got it", "Blank is 12", "12", dec=True)
                 + fld("hs_m", "Hostel allowance a month", "For a child living in a hostel", "9,000")
                 + sel("hs_k", "Children in a hostel", kids)
                 + fld("hs_mo", "Months you got it", "Blank is 12", "12", dec=True), small="Old regime only")
        + ui.opt("Transport allowance for an employee with a disability",
                 chk("ta_ok", "I am blind, deaf and dumb, or orthopaedically handicapped with a disability of the "
                     "lower or upper limbs", "The disabilities rule 280(2) Table Sl. No. 10 names")
                 + fld("ta_m", "Transport allowance a month", "To commute between home and work", "15,000")
                 + fld("ta_da", "Dearness allowance paid on it, a month", "If any; the rule adds it to the limit")
                 + seg("ta_city", "Where you work", [("metro", "Metro city"), ("other", "Elsewhere")],
                       "The rule doesn’t list the metro cities: ask your employer which rate it uses")
                 + fld("ta_mo", "Months you got it", "Blank is 12", "12", dec=True), small="Both regimes")
        + ui.opt("Uniform allowance",
                 fld("un_got", "Uniform allowance this year", "For a uniform worn on duty", "24,000")
                 + fld("un_sp", "What you spent on the uniform", "Buying, tailoring, washing and repairing it, with bills",
                       "18,000"), small="Old regime only")
        + ui.opt("Travel, daily and conveyance allowances for official duty",
                 fld("tt_got", "Tour and transfer allowance this year", "Travel on tour or transfer, and packing and "
                     "moving your things on a transfer", "")
                 + fld("tt_sp", "What you spent on that travel", "Tickets, cabs, movers, with bills")
                 + fld("dl_got", "Daily allowance this year", "For daily costs while away from your normal place of duty")
                 + fld("dl_sp", "What you spent while away", "Food, stay and local costs on duty")
                 + fld("cv_got", "Conveyance allowance this year", "For travel in doing your job, not your commute")
                 + fld("cv_sp", "What you spent on that travel")
                 + chk("cv_free", "My employer also gives me free conveyance for the work",
                       "Then the conveyance allowance is not tax-free (rule 280(1)(d))"), small="Both regimes")
        + ui.fs("Your pay",
                fld("salary", "Gross salary a year", "Including these allowances; to work out the tax. Blank to skip",
                    "15,00,000", p="salary"))
        + ui.opt("Other income and old-regime deductions",
                 fld("ded", "Other deductions in the old regime", "80C, 80D, NPS (now sections 123 to 126), HRA, home-loan interest and the like")
                 + fld("other", "Other income a year", "Interest and other income taxed at slab rates")
                 + fld("age", "Your age on 31 March 2027", "", "30", p="age"))
    )
    table = ui.table(["Allowance", "Where in the law", "Tax-free part", "New regime"], [
        ["Leave travel allowance", "Schedule III Sl. No. 8; rule 278",
         "Fare actually paid for travel in India on leave, up to the limit for the mode; two journeys in 2026 to 2029",
         "Taxed"],
        ["Children’s education allowance", "Rule 280(2) Table Sl. No. 7", "₹3,000 a month a child, two children",
         "Taxed"],
        ["Hostel allowance", "Rule 280(2) Table Sl. No. 8", "₹9,000 a month a child, two children", "Taxed"],
        ["Transport allowance, employee with a disability", "Rule 280(2) Table Sl. No. 10",
         "₹15,000 a month in a metro city, ₹8,000 elsewhere, plus the dearness allowance on it", "Tax-free"],
        ["Uniform allowance", "Rule 280(1)(g)", "What you spend on buying and keeping the uniform", "Taxed"],
        ["Tour and transfer allowances", "Rule 280(1)(a) and (b)", "What you spend", "Tax-free"],
        ["Daily allowance on tour or transfer", "Rule 280(1)(c)", "What you spend", "Tax-free"],
        ["Conveyance allowance for official work", "Rule 280(1)(d)",
         "What you spend, if the employer gives no free conveyance", "Tax-free"],
    ])
    lta_table = ui.table(["How you travel", "Most that counts (rule 278(1))"], [
        ["By air", "“the fare admissible for the class of travel to which the employee is entitled, by the shortest "
                   "route to the place of destination”"],
        ["Places connected by rail, by any mode other than air", "“the air-conditioned first-class rail fare by the "
                                                                 "shortest route to the place of destination”"],
        ["Not connected by rail, a recognised public transport system exists", "“the 1st class or deluxe class "
                                                                               "fare ... on such transport by the "
                                                                               "shortest route”"],
        ["Not connected by rail and no recognised public transport", "“₹ 30 per kilometre, for the distance of the "
                                                                     "journey by the shortest route”"],
    ])
    return [dict(
        slug="salary-allowances-tax-free-calculator", rbar=True,
        group="salary", order=15,
        name="LTA and salary allowances: how much is tax-free",
        blurb="Leave travel, children’s education, hostel, uniform, disability transport, tour, daily and conveyance "
              "allowances: the tax-free part and the tax it saves.",
        desc="LTA and salary allowances: how much is tax-free and the tax saved, with children’s education, hostel, "
             "uniform, disability transport, tour, daily and conveyance.",
        keywords=["lta", "leave travel allowance", "leave travel concession", "ltc", "lta calculator", "block year",
                  "children education allowance", "hostel allowance", "uniform allowance", "transport allowance",
                  "conveyance allowance", "daily allowance", "tour allowance", "rule 278", "rule 280", "rule 2b",
                  "rule 2bb", "10(5)", "10(14)"],
        who=["salaried", "govt", "parent", "disability"],
        h1="LTA and salary allowances: how much is tax-free",
        lede="Type the leave travel allowance and the other allowances on your payslip, with what you spent. You’ll "
             "see how much is tax-free under rules 278 and 280 of the Income-tax Rules, 2026, how much is taxed, and "
             "what that does to your tax in each regime.",
        form=form,
        script="t/salallow.js",
        data={"lim": LIM, "modes": [k for k, _ in MODES]},
        css=CSS,
        example={"regime": "old", "lta": "50000", "prev": "2", "done": "0", "md_1": "air", "wh_1": "y26",
                 "co_1": "48000", "li_1": "42000", "cea_m": "6000", "cea_k": "2", "salary": "1500000"},
        empty="Enter your LTA and a journey, or open another allowance.",
        assume="Assumes each monthly allowance is the same every month you give, and that the fares you type are for "
               "you and family members who count. It does not check your employer’s own LTA rules.",
        related=["leave-travel-allowance", "childrens-education-allowance", "hostel-allowance",
                 "transport-allowance-for-employees-with-a-disability", "uniform-allowance",
                 "travel-and-daily-allowances-for-work"],
        next=[("special-allowances-calculator", "Remote, field and other special allowances"),
              ("lta-block-tracker", "LTA journeys left in 2026 to 2029"),
              ("old-vs-new", "Old regime or new?")],
        sections=[
            ("How it is worked out", ui.steps([
                ("LTA: the fare, within the limit", "For each journey, the tax-free part is the fare you actually "
                 "paid, but no more than the limit for how you travelled (rule 278(1)). Only the travel counts: "
                 "Schedule III Sl. No. 8 says the exempt sum “shall in no case exceed the amount of expenses actually "
                 "incurred for the purpose of such travel”. Hotels, food and sightseeing are not travel. The total "
                 "can’t be more than the LTA you were paid."),
                ("LTA: two journeys in a block", "Rule 278(2): the exemption is “in respect of two journeys performed "
                 "in a block of four calendar years commencing from the calendar year 2022”. So the blocks are 2022 "
                 "to 2025 and 2026 to 2029. A third journey in the block gets nothing."),
                ("LTA: the carry-over", "Rule 278(3) and (4): if you did not use it in a block, the first journey in "
                 "the first calendar year of the next block (2026) is exempt too, and it does not count toward that "
                 "block’s two. The calculator gives this to your first 2026 journey when you got fewer than two "
                 "journeys exempt in 2022 to 2025. To count the journeys you have left in 2026 to 2029, use the "
                 + ui.tool("lta-block-tracker", "LTA block tracker") + "."),
                ("Education and hostel", "₹3,000 and ₹9,000 a month for each child, for at most two children (rule "
                 "280(2) Table Sl. Nos. 7 and 8), compared with what you get each month."),
                ("Disability transport", "₹15,000 a month in a metro city and ₹8,000 elsewhere, plus the dearness "
                 "allowance on it (Sl. No. 10), for an employee who is blind, deaf and dumb, or orthopaedically "
                 "handicapped with a disability of the lower or upper limbs."),
                ("Uniform, tour, daily and conveyance", "Tax-free up to what you actually spend on the purpose "
                 "(Schedule III Sl. No. 12 and rule 280(1)), never more than the allowance."),
                ("Regime", "Section 202(2)(a) of the Act takes LTA (Sl. No. 8) out of the new regime, and rule 280(3) "
                 "keeps only the allowances in rule 280(1)(a) to (d) and Table Sl. No. 10. So in the new regime "
                 "only the tour, transfer, daily and conveyance allowances and the disability transport allowance "
                 "stay tax-free."),
            ])),
            ("The limits for 2026-27", table),
            ("LTA fare limits by mode", lta_table
             + "<p>If part of the route has no rail, work out the limit for each part and add them up in the "
               "“most the rule allows” box.</p>"),
            ("Who counts as family", ui.bullets([
                "<b>Family</b> (Schedule III, Note 2): your spouse and children, and your parents, brothers and "
                "sisters if they are wholly or mainly dependent on you.",
                "<b>Two children.</b> Rule 278(5): not “more than two surviving children”. Rule 278(6): this limit "
                "does not apply to children born before 1 October 1998, or to a multiple birth after the first "
                "child. Leave out the fare of a child who doesn’t count.",
                "<b>Within India.</b> Sl. No. 8 covers going “on leave to any place in India”, or to any place in "
                "India after retiring or leaving the job.",
            ])),
            ("A worked example", "<p>Asha is in the old regime with a gross salary of ₹15 lakh, including ₹50,000 "
             "of LTA and a children’s education allowance of ₹6,000 a month for two children. She got two journeys "
             "exempt in 2022 to 2025. In October 2026 the family flies to Kochi: the tickets cost ₹48,000, and the "
             "same trip in the class she is entitled to, by the shortest route, would cost ₹42,000.</p>"
             + ui.bullets([
                 "<b>LTA:</b> the lower of ₹48,000 and ₹42,000 is ₹42,000; it is within the ₹50,000 paid. "
                 "₹8,000 of the LTA is taxed. One of the two journeys for 2026 to 2029 is used.",
                 "<b>Education allowance:</b> ₹3,000 × 2 = ₹6,000 a month, all tax-free: ₹72,000 a year.",
                 "<b>Old regime:</b> ₹1,14,000 tax-free. Taxable salary falls from ₹14,50,000 to ₹13,36,000 and the "
                 "tax from ₹2,57,400 to ₹2,21,832, a saving of ₹35,568.",
                 "<b>New regime:</b> both allowances are taxed; the tax is ₹97,500. Without other deductions the "
                 "new regime is still cheaper here."])),
            ("Questions", ui.faq([
                ("Is LTA tax-free in the new regime?", "No. Section 202(2)(a)(i) of the Income-tax Act, 2025 "
                 "computes income in the new regime without the exemption at Schedule III Sl. No. 8, which is LTA."),
                ("Which years make up the current LTA block?", "2026 to 2029. Rule 278(2) counts blocks of four "
                 "calendar years from 2022, so the last one was 2022 to 2025."),
                ("I didn’t use my LTA in 2022 to 2025. Is it lost?", "Not all of it. Rule 278(3) lets the first "
                 "journey you take in calendar year 2026 be exempt, on top of the two for 2026 to 2029. Only one "
                 "journey moves across."),
                ("Are hotel bills covered?", "No. Only the cost of travel: the Act caps the exemption at the expenses "
                 "actually incurred for the travel, and rule 278(1) measures it by fare."),
                ("My payslip has a transport allowance but I have no disability. Is it tax-free?", "No. Only the "
                 "transport allowance for the employees Sl. No. 10 names is tax-free; for others it is salary, "
                 "covered by the standard deduction."),
                ("Does my employer apply this?", "Usually, before working out TDS, if you give it the bills and Form "
                 "124 (it replaced Form 12BB). Check Form 130 (it replaced Form 16). If it was taxed, claim it in your "
                 "return under the old regime."),
            ])),
        ],
        sources=[RULES_PDF, R278, R280, ACT],
        verified=VERIFIED,
    )]
