"""Residence and NRI accounts (group "nri"): residential status, a days-in-India tracker, RNOR after returning, and
NRE vs NRO vs FCNR. The sums are in static/t/nri-*.js; nri-core.js holds the residence tests. The residential status
page loads all five scripts so tests/nri_status.json can reach each calculator as TB.calc[slug] from one page; the other
pages skip nri-status.js, which only registers its own calculator (the returning-NRI planner keeps it: its tests check
status there too)."""

CHECKED = "2026-12-09"
ACT = "https://www.indiacode.nic.in/"
NRFAQ = "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/non%20resident%20-faq"
RULES = "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf"
RBI = "https://rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=10197"
ALL = ("t/nri-core.js", "t/nri-status.js", "t/nri-days.js", "t/nri-rnor.js", "t/nri-acct.js")

CSS = (
    ".nri-sub{margin:18px 0 8px;font-size:15px;font-weight:600}"
    ".nri-g .reprow{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:0 16px;align-items:end}"
    ".nri-g .reprow .repn{grid-column:1/-1}"
    "@media (max-width:560px){.nri-g .reprow{grid-template-columns:minmax(0,1fr)}}"
)


def _scripts(own):
    return tuple(s for s in ALL if s != own and (own == "t/nri-status.js" or s != "t/nri-status.js"))


KIND = [("citizen", "Indian citizen"), ("pio", "Person of Indian origin (foreign passport)"), ("foreign", "Foreign national")]
SIT = [("home", "Living in India as usual"), ("leave", "Left India this year for a job abroad, or as crew of an Indian ship"),
       ("visit", "Living abroad, visiting India")]


def tools(ui):
    return [_status(ui), _days(ui), _rnor(ui), _acct(ui)]


def _status(ui):
    fld, seg, sel = ui.fld, ui.seg, ui.sel
    form = (
        ui.fs("You", sel("kind", "Who you are", KIND, "A person of Indian origin, or a parent or grandparent born in undivided India, "
                         "counts with citizens for the visitor rules", pick="citizen")
              + sel("sit", "Your situation this tax year", SIT, "The 182-day relief for work abroad is for citizens", pick="home")
              + fld("inc", "Indian income this year, not counting foreign sources", "Your income in India, other than from foreign sources: "
                    "salary for work in India, Indian rent, interest and gains. Over ₹15 lakh changes the rules for citizens", "0")
              + seg("else", "Are you liable to tax in another country?", [("yes", "Yes"), ("no", "No")],
                    "Because you live there or are domiciled there. A country with no income tax counts as No"))
        + ui.fs("Days in India",
                fld("days", "Days in India, 1 April 2026 to 31 March 2027", "Days you were in India in this tax year (1 April to 31 March). Count the day you arrive and the day you leave", "0", dec=False)
                + fld("prev4", "Days in India in the four tax years before", "Days in India in the 4 tax years before this one, added together: 2022-23 to 2025-26. At most 1,461", "0")
                + fld("prev7", "Days in India in the seven tax years before", "Days in India in the 7 tax years before this one, added together: 2019-20 to 2025-26, including those four. Only for ordinarily resident or not", "0")
                + fld("nr10", "Years as a non-resident in the ten tax years before", "How many of the tax years 2016-17 to 2025-26 you were a non-resident. Only for ordinarily resident or not", "0", dec=True))
    )
    return dict(
        slug="residential-status-calculator", group="nri", order=5, who=["nri"],
        next=[("nri-income-tax-calculator", "Non-resident? Work out your tax for the year", "en")],  # round-72 nri-income-tax-calculator
        name="Residential status calculator",
        blurb="Resident, resident but not ordinarily resident, non-resident or deemed resident: each test shown, and what income India taxes.",
        keywords=["nri", "rnor", "182 days", "60 days", "120 days", "deemed resident", "15 lakh", "section 6", "non resident", "residence"],
        h1="Residential status calculator",
        lede="Your residential status decides which income India taxes. Enter your days in India and your earlier years to see "
             "whether you are resident, resident but not ordinarily resident, non-resident or deemed resident, test by test.",
        form=form, script="t/nri-status.js", scripts=_scripts("t/nri-status.js"), css=CSS,
        example={"kind": "citizen", "sit": "visit", "inc": "2000000", "else": "yes", "days": "130", "prev4": "400", "prev7": "700", "nr10": "6"},
        empty="Enter your days in India to see your status.", out_title="Tax year 2026-27",
        assume="Assumes the tax year 2026-27 and that your day counts include both arrival and departure days. Foreign-source income "
               "means income that arises outside India, other than from a business controlled in India or a profession set up in India.",
        related=["rnor-status-on-return", "nre-and-fcnr-interest", "dtaa-relief-and-foreign-tax-credit", "seafarer-residency-rule",
                 "short-stay-foreign-employees"],
        sections=[
            ("The tests, in order", ui.steps([
                ("182 days", "If you spend 182 days or more in India in the tax year (1 April to 31 March), you are resident."),
                ("60 days and 365", "Otherwise, 60 days or more this year plus 365 days or more in the four years before also makes you resident."),
                ("The exceptions", "A citizen who leaves India for work abroad, or as crew of an Indian ship, is resident only on 182 days. "
                 "A citizen or person of Indian origin who lives abroad and visits India needs 182 days, or 120 days (with the 365) if "
                 "Indian income other than from foreign sources is over ₹15 lakh."),
                ("Deemed resident", "A citizen with Indian income over ₹15 lakh who is not liable to tax in any other country is deemed resident, "
                 "whatever their days. A deemed resident is always RNOR."),
                ("Ordinarily resident or not", "A resident is ordinarily resident only if resident in at least 2 of the last 10 years and in India "
                 "730 days or more in the last 7. Otherwise, RNOR."),
            ])),
            ("What India taxes in each status", ui.table(["Income", "Resident, ordinarily", "RNOR", "Non-resident"],
                                                           [[r[0], r[1], r[2], r[3]] for r in _TAXED])),
            ("A worked example", "<p>Anil is an Indian citizen working in Dubai, with ₹20 lakh of Indian rent, and the UAE taxes him on nothing. "
             "He spends 100 days in India. He does not reach 182 days, and 120 days does not apply because he had only 100. But he is a citizen "
             "with Indian income over ₹15 lakh and no other country taxes him, so he is <b>deemed resident</b> and therefore RNOR: India "
             "taxes his Indian income and income received in India, but not his Dubai salary.</p>"),
            ("Common mistakes", ui.bullets([
                "Treating 182 days as the only test. The 60-day test catches people who visit often after a long stay.",
                "Missing the ₹15 lakh rule for citizens living in a country with no income tax.",
                "Confusing tax status with FEMA status, which decides your bank accounts and remittances. They can differ.",
                "Forgetting that income received in India is taxed even for a non-resident.",
            ])),
            ("Questions", ui.faq([
                ("Do the arrival and departure days count?", "The Act does not say. The cautious count includes both. Some tribunals have excluded the arrival day. The "
                 "tracker lets you try both."),
                ("Which law applies?", "Tax year 2026-27 falls under the Income-tax Act, 2025, whose section 6 keeps the 1961 tests. Earlier years "
                 "count under the 1961 Act, which had the same tests."),
                ("I am a seafarer. Do my days at sea count?", "For eligible voyages the period from joining to signing off on the Continuous Discharge "
                 "Certificate is left out of the India days, under Rule 8 of the Income-tax Rules, 2026 (old Rule 126). Enter your days with that "
                 "adjustment, and see a chartered accountant."),
            ])),
        ],
        sources=[("Income Tax Department: non-resident FAQs (section 6 tests)", NRFAQ),
                 ("Income Tax Department: non-resident help page FAQs 1, 3, 4, 5 (182, 60/120 and 365 days; ₹15 lakh; deemed resident; 729 days)", "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/non-resident"),
                 ("Income-tax Act, 2025, section 6, on India Code", ACT),
                 ("Income-tax Rules, 2026 (Rule 8, ship crew)", RULES)],
        verified=CHECKED,
    )


_TAXED = [
    ["Salary for work done in India, rent from Indian property, business in India, gains on Indian shares or property", "Yes", "Yes", "Yes"],
    ["Interest on an NRO account or Indian fixed deposit", "Yes", "Yes", "Yes"],
    ["Interest on NRE and FCNR(B) deposits", "Yes", "FCNR(B), RFC: no. NRE: no while a non-resident under FEMA", "No"],
    ["Income first received in India", "Yes", "Yes", "Yes"],
    ["Business controlled from India, or profession set up in India, earned abroad", "Yes", "Yes", "No, unless received in India"],
    ["Foreign interest, dividends, rent, pension, salary for work abroad, gains on foreign assets", "Yes", "No", "No"],
]


def _days(ui):
    fld, seg, sel = ui.fld, ui.seg, ui.sel
    row = ui.date("arr_{i}", "Arrived in India") + ui.date("dep_{i}", "Left India", "Leave blank if you are still here")
    years = [(str(y), f"{y}-{(y + 1) % 100:02d}") for y in (2026, 2025, 2024, 2023, 2022, 2021, 2020)]
    form = (
        ui.fs("You", sel("kind", "Who you are", KIND, pick="citizen")
              + sel("sit", "Your situation", SIT, pick="home")
              + fld("inc", "Indian income, not counting foreign sources", "Over ₹15 lakh changes the day tests for citizens", "0")
              + seg("else", "Liable to tax in another country?", [("yes", "Yes"), ("no", "No")]))
        + '<div class="nri-g">' + ui.rep("trip", "Your trips to India", row, label="Trip", add="Add a trip", most=40,
                                         note="One row for each stay. Trips can run across tax years.") + "</div>"
        + ui.fs("Show", sel("year", "Tax year to check", years, "The year the running totals and the days left are for", pick="2026")
                + ui.date("asof", "Count up to", "For a trip with no departure date: today’s date")
                + seg("count", "How to count days", [("both", "Arrival and departure days"), ("noarr", "Not the arrival day")],
                      "No rule settles this. Counting both is the cautious choice"))
    )
    return dict(
        slug="india-days-tracker", group="nri", order=6, who=["nri"],
        next=[("residential-status-calculator", "Check your residential status"), ("rnor-calculator", "Will you be RNOR?"),
              ("leaving-india-tax-clearance-checker", "Leaving India? Tax clearance certificate or only information", "en")],  # round-65 leaving-india-tax-clearance-checker
        name="India days tracker",
        blurb="Your trips to India turned into days for each tax year, with running totals against 182, 120 and 60 days and the days you have left.",
        keywords=["days in india", "182 days", "120 days", "60 days", "travel", "trips", "nri days", "passport stamps"],
        h1="India days tracker",
        lede="Add each trip to India. The tracker counts your days in every tax year, keeps a running total against the 182, 120 and 60-day "
             "tests, and shows how many more days you can spend this year before your status changes.",
        form=form, script="t/nri-days.js", scripts=_scripts("t/nri-days.js"), css=CSS, layout="stack",
        example={"kind": "citizen", "sit": "visit", "inc": "0", "else": "yes", "year": "2026", "arr_1": "2026-04-10", "dep_1": "2026-05-09",
                 "arr_2": "2026-10-01", "dep_2": "2026-12-15"},
        empty="Add your trips to see your days.",
        assume="Counts calendar days between your dates, both ends included unless you choose otherwise. Years before your first trip count as 0 days. "
               "Your passport stamps are the best record, and nothing you enter leaves your browser.",
        related=["rnor-status-on-return", "nre-and-fcnr-interest", "seafarer-residency-rule", "short-stay-foreign-employees"],
        sections=[
            ("How days are counted", "<p>A tax year runs from 1 April to 31 March. A trip that crosses 31 March is split between the two years. The "
             "tracker counts every day from arrival to departure. The Income-tax Act gives no rule for the day you land or the day you leave. "
             "Counting both is the cautious choice; some tribunals have excluded the arrival day. Use the switch to see the difference, and "
             "keep the margin if you are close to a line.</p>"),
            ("The lines", ui.bullets([
                "<b>182 days</b> in a tax year makes anyone resident.",
                "<b>120 days</b> with Indian income over ₹15 lakh, and 365 days in the four years before, makes a citizen or person of Indian origin resident, but RNOR.",
                "<b>60 days</b> with 365 days in the four years before makes most people resident, but not citizens or persons of Indian origin who live abroad and visit.",
            ])),
            ("Questions", ui.faq([
                ("Can I use it for several years?", "Yes. Add trips from any years, and each tax year gets a row. Only the last ten years matter."),
                ("What if I am still in India?", "Leave the departure blank and enter today’s date in “Count up to”."),
            ])),
        ],
        sources=[("Income Tax Department: non-resident FAQs", NRFAQ), ("Income-tax Act, 2025, section 6, on India Code", ACT)],
        verified=CHECKED,
    )


def _rnor(ui):
    fld, seg, sel, chk = ui.fld, ui.seg, ui.sel, ui.chk
    form = (
        ui.fs("Your move", sel("kind", "Who you are", [("citizen", "Indian citizen"), ("pio", "Person of Indian origin")], pick="citizen")
                + ui.date("arr", "Date you arrive to settle in India")
                + fld("yrs", "Tax years you have lived abroad as a non-resident", "Just before returning. Only the last ten matter", "8", dec=True)
                + fld("vis", "Days a year you spent in India while abroad", "An average. Under 182, and under 120 if your Indian income is over ₹15 lakh", "30")
                + chk("hi", "Your Indian income was over ₹15 lakh a year while abroad", "Rent, interest or business, not foreign sources")
                + chk("notax", "The country you lived in charged you no income tax", "UAE, Qatar and the like")
                + fld("after", "Days a year you expect to spend in India after returning", "Blank means the whole year", "365"))
        + ui.opt("Value of the RNOR years", fld("inc", "Your Indian income a year after returning", "Taxable, after deductions")
                 + fld("fin", "Foreign income a year you will keep earning", "Interest, dividends, rent abroad, in rupees"))
    )
    return dict(
        slug="rnor-calculator", group="nri", order=7, who=["nri"],
        next=[("returning-nri-planner", "Plan your return to India"), ("nre-nro-calculator", "NRE, NRO or FCNR?"), ("foreign-shares-tax-calculator", "Tax on foreign shares"),
              ("overseas-property-sale-calculator", "Selling a house abroad in an RNOR year?", "en"),  # round-65 overseas-property-sale-calculator
              ("foreign-retirement-account-relief", "401(k) or pension abroad? Tax on its growth", "en")],  # round-72 foreign-retirement-account-relief
        name="RNOR calculator",
        blurb="Coming back to India: how many years you will be RNOR, when you become ordinarily resident, and what stays untaxed meanwhile.",
        keywords=["rnor", "returning nri", "moving back", "resident but not ordinarily resident", "foreign income", "fcnr", "rfc"],
        h1="RNOR calculator for returning NRIs",
        lede="Tell us when you return and how long you have been away. We run your years through the two tests for being ordinarily "
             "resident and show how many years you will be RNOR, and when foreign income starts to be taxed.",
        form=form, script="t/nri-rnor.js", scripts=_scripts("t/nri-rnor.js"), css=CSS,
        example={"kind": "citizen", "arr": "2026-10-01", "yrs": "8", "vis": "30", "after": "365", "inc": "3000000", "fin": "500000"},
        empty="Enter your arrival date and years abroad to see your RNOR years.",
        assume="Assumes each year abroad had the same days in India, the years before you left were full resident years, and you spend the "
               "days you enter every year after returning.",
        related=["rnor-status-on-return", "nre-and-fcnr-interest", "dtaa-relief-and-foreign-tax-credit"],
        sections=[
            ("How the years work out", "<p>A resident is RNOR if they were a non-resident in 9 of the 10 years before, or spent 729 days or fewer in "
             "India in the 7 years before. Ordinarily resident means neither of those applies, so it starts once you have been in India "
             "730 days or more across the 7 years before, and that count includes the days from the years you were abroad. Someone who spends "
             "a full year here after ten years abroad is usually RNOR for two years, but it can be three or more if you arrive part-way "
             "through a tax year or spend fewer than 365 days a year here, because the 730 days take longer to build up. This calculator "
             "shows the year-by-year result for your dates.</p><p>Arrive late in the tax year with few days "
             "and you may be a non-resident that year, which pushes everything later.</p>"),
            ("What stays untaxed while you are RNOR", ui.bullets([
                "Foreign interest, dividends, rent and capital gains on foreign assets, and salary for work abroad.",
                "Interest on FCNR(B) and RFC deposits: Schedule IV, serial 14 of the 2025 Act, which carries over old section 10(15)(iv)(fa) with its conditions (foreign-currency deposits with a scheduled bank, allowed by the Reserve Bank).",
                "Not: a business controlled from India or a profession set up in India, and money first received in India.",
            ])),
            ("Planning points", ui.bullets([
                "<b>Time the move.</b> Arriving after 1 April with under 182 days keeps you non-resident that year if your earlier years are short of 365 days.",
                "<b>Foreign accounts.</b> RNOR taxpayers generally do not fill Schedule FA; ordinarily resident ones must. Check the form’s instructions.",
                "<b>FCNR(B) deposits</b> can run to maturity after you return, and their interest stays untaxed while RNOR.",
                "<b>RFC account.</b> A returning NRI can keep foreign currency in an RFC account. Confirm the rules with your bank.",
                "<b>Sell foreign assets</b> during RNOR years if you plan to sell: the gains escape Indian tax, though the country abroad may tax them.",
                "<b>NRE accounts</b> become resident accounts when you return, and their interest is taxed after that.",
            ])),
            ("Questions", ui.faq([
                ("Is RNOR automatic?", "Yes. It is a status that follows from your days, and you pick it in your return."),
                ("Does it apply to foreign nationals?", "Yes, to anyone who meets the tests, but the visitor rules for citizens do not apply to them."),
            ])),
        ],
        sources=[("Income Tax Department: non-resident FAQs", NRFAQ), ("Income-tax Act, 2025, section 6, on India Code", ACT),
                 ("Income-tax Act, 2025: Schedule IV, serial 14, FCNR(B) and RFC interest (old 10(15)(iv)(fa)) (Gazette page 519)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")],
        verified=CHECKED,
    )


def _acct(ui):
    fld, seg, sel = ui.fld, ui.seg, ui.sel
    ctry = [("us", "United States"), ("uk", "United Kingdom"), ("ae", "UAE"), ("sg", "Singapore"), ("ca", "Canada"), ("au", "Australia"),
            ("other", "Another country")]
    form = (
        ui.fs("The deposit", fld("amt", "Amount in rupees", "What you would keep in the account", "10,00,000")
              + fld("rnre", "NRE interest rate, %", "From your bank", "", dec=True)
              + fld("rnro", "NRO interest rate, %", "", "", dec=True)
              + fld("rfcnr", "FCNR(B) interest rate, %", "In the foreign currency", "", dec=True)
              + fld("fx", "Rupee fall against your currency each year, %", "Your guess. FCNR(B) has no rupee risk. Blank means none", "", dec=True, neg=True))
        + ui.fs("Where you live", sel("country", "Country you live in", ctry, pick="us")
                + fld("hrate", "Your tax rate on interest there, %", "UAE: 0. Enter your marginal rate", "0", dec=True)
                + seg("trc", "Treaty rate on NRO interest", [("y", "Claim it"), ("n", "Don’t claim")], "Needs a tax residency certificate and Form 10F")
                + fld("trate", "Treaty rate, %", "Blank uses the table for your country", "", dec=True))
        + ui.fs("Your Indian income", fld("other", "Other Indian income this year", "Rent and the like, for the tax on NRO interest at slab rates", "0")
                + seg("regime", "Regime", [("new", "New"), ("old", "Old")]))
    )
    return dict(
        slug="nre-nro-calculator", group="nri", also=["money"], order=8, who=["nri"],
        next=[("repatriation-calculator", "Move money abroad"), ("residential-status-calculator", "Check your residential status")],
        name="NRE vs NRO vs FCNR calculator",
        blurb="Which NRI account leaves you the most after tax in India and where you live, with repatriation limits and what to do when you move back.",
        desc="NRE vs NRO vs FCNR calculator: which account leaves you most after tax in India and where you live, "
             "repatriation limits and what to do on moving back.",
        keywords=["nre", "nro", "fcnr", "nri account", "interest tds", "dtaa", "form 10f", "repatriation", "tax residency certificate"],
        h1="NRE vs NRO vs FCNR calculator",
        lede="NRE and FCNR(B) interest is tax-free in India while you are a non-resident. NRO interest is taxed. Enter the rates your bank offers "
             "to see what each leaves you after tax in India and in the country you live in.",
        form=form, script="t/nri-acct.js", scripts=_scripts("t/nri-acct.js"), css=CSS,
        example={"amt": "1000000", "rnre": "6.5", "rnro": "6.5", "rfcnr": "4", "fx": "2", "country": "us", "hrate": "24", "trc": "y", "other": "2000000"},
        empty="Enter an amount and at least one interest rate.",
        assume="One year of interest on the amount, in a deposit. India’s tax is credited against tax on the same interest at home. Treaty rates "
               "are the Article 11 ceilings for bank interest: United States, United Kingdom, Singapore, Canada and Australia 15%, UAE 12.5%. "
               "These come from secondary sources and need checking against the treaty.",
        related=["nre-and-fcnr-interest", "dtaa-relief-and-foreign-tax-credit", "rnor-status-on-return",
                 "nri-special-20-percent-regime", "nri-no-return-if-only-investment-income"],
        sections=[
            ("The three accounts", ui.bullets([
                "<b>NRE</b> (rupees; foreign earnings in). Interest is tax-free in India while you are a person resident outside India under FEMA (Schedule IV, serial 1 of the 2025 Act). Money and interest go abroad freely.",
                "<b>NRO</b> (rupees; Indian income and foreign money in). Interest is taxed: TDS at 30% plus cess, about 31.2%. You can send up to US$1 million a year abroad, with Form 145 and, above ₹5 lakh, a CA’s Form 146.",
                "<b>FCNR(B)</b> (foreign currency deposit). Interest is tax-free in India while you are a non-resident or RNOR (Schedule IV, serial 14, which carries over old section 10(15)(iv)(fa)), there is no rupee risk, and money goes abroad freely.",
            ])),
            ("Treaty rate or 31.2%", "<p>NRO interest is taxed at slab rates, but the bank withholds 30% plus 4% cess unless you give it a tax residency "
             "certificate from your country and Form 10F; then it can withhold the treaty rate. Where your slab tax is lower than the withholding, "
             "filing a return brings back the difference. The calculator shows both.</p>"),
            ("When you move back", ui.bullets([
                "Tell the bank. NRE accounts become resident accounts and their interest is taxed from then.",
                "FCNR(B) deposits can run to maturity, and their interest stays tax-free while you are RNOR.",
                "NRO accounts carry on as resident accounts. An RFC account can hold foreign currency.",
            ])),
            ("Questions", ui.faq([
                ("Is NRE interest taxed where I live?", "Often yes: the US, UK, Canada and Australia tax worldwide income. UAE does not tax it. "
                 "Enter your own rate to see the effect."),
                ("Why use FCNR(B)?", "It has no rupee risk. NRE pays rupees, so a falling rupee eats into the return in your currency."),
            ])),
        ],
        sources=[("RBI Master Direction on Remittance of Assets (US$1 million from NRO)", RBI), ("Income-tax Rules, 2026 (Forms 145 and 146)", RULES),
                 ("Income-tax Act, 2025, on India Code", ACT),
                 # Round 62: the Gazette text for the NRE and FCNR(B) exemptions
                 ("Income-tax Act, 2025: section 11 and Schedule IV, serials 1 (NRE interest) and 14 (FCNR(B) interest, old 10(15)(iv)(fa)) (Gazette pages 516 and 519)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")],
        verified=CHECKED,
    )
