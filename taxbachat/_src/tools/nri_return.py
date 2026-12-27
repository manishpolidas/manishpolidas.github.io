"""Moving back to India (group "nri"): a year-by-year planner for a returning NRI. The residence tests are not
repeated here: static/t/nri-return.js calls TB.nri.classify (nri-core.js) once per tax year."""

NRFAQ = "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/non%20resident%20-faq"
SCRIPTS = ("t/nri-core.js", "t/nri-status.js")
CSS = (
    ".nri-sub{margin:18px 0 8px;font-size:15px;font-weight:600}"
    ".nri-cl{margin:0;padding-left:20px}.nri-cl li{margin:0 0 8px}"
    # the Schedule FA note under a cell: a span, not <small> (a look colours "small" in the result for the orange plate,
    # unreadable on the table's dark panel)
    ".nri-fa{display:block;font-size:.85em;margin-top:2px}"
)
KIND = [("citizen", "Indian citizen"), ("pio", "Person of Indian origin (foreign passport)")]
HOLD = [("nre", "NRE account"), ("fcnr", "FCNR deposit"), ("nro", "NRO account"), ("fbank", "Foreign bank accounts"),
        ("fshares", "Foreign shares or funds"), ("fprop", "Foreign property"),
        ("fpen", "Foreign pension or retirement account"), ("fsal", "Foreign salary continuing")]


def tools(ui):
    fld, chk = ui.fld, ui.chk
    yrs = "".join(fld(f"d{k}", f"Days in India, {k} year{'s' if k > 1 else ''} before your return year",
                      "Count the day you arrive and the day you leave", "0", dec=False, val="0") for k in range(1, 11))
    form = (
        ui.fs("Your move", ui.date("ret", "Date you return, or returned, to live in India")
              + ui.sel("kind", "Who you are", KIND, "A person of Indian origin, or a parent or grandparent born in undivided India, "
                       "counts with citizens for the visitor rules", pick="citizen")
              + fld("inc", "Indian income a year, not counting foreign sources", "Salary for work in India, Indian rent, interest and "
                    "gains. Over ₹15 lakh changes the rules for citizens", "0")
              + chk("notax", "The country you lived in charged you no income tax", "UAE, Qatar and the like. It matters only if your Indian income is over ₹15 lakh"))
        + ui.fs("Days in India in the ten tax years before your return year",
                chk("allabroad", "I was abroad the whole time", "Counts every year below as 0 days, whatever the table says") + yrs)
        + ui.fs("Days in India from your return",
                fld("e0", "Days in the tax year you return", "Blank means every day from your return date to 31 March", "all")
                + fld("e1", "Days in the next tax year", "Blank means the whole year", "all")
                + fld("e2", "Days in the year after that", "Blank means the whole year", "all"))
        + ui.fs("What you hold", "".join(chk(i, t) for i, t in HOLD))
    )
    return [dict(
        slug="returning-nri-planner", group="nri", order=8, who=["nri"],
        next=[("foreign-retirement-account-relief", "401(k), IRA or pension abroad? Section 158 relief", "en"),  # round-72 foreign-retirement-account-relief
              ("returning-nri-continue-concession", "Moving back? See if the NRI rate can continue", "en")],  # round-78 returning-nri-continue-concession
        name="Moving back to India: tax planner",
        blurb="Your status each year after you return, what changes for your NRE, FCNR and foreign holdings, and a dated checklist.",
        keywords=["returning nri", "moving back to india", "return to india", "rnor", "nre", "fcnr", "schedule fa", "residential status", "plan"],
        h1="Moving back to India: tax planner",
        lede="Enter the date you return and your days in India for the last ten tax years. We work out your status for the year you "
             "return and the next two, show what changes for what you hold, and list what to do and when.",
        form=form, script="t/nri-return.js", scripts=SCRIPTS, css=CSS,
        example={"ret": "2026-10-01", "kind": "citizen", "allabroad": True, "inc": "0", "nre": True, "fcnr": True, "nro": True,
                 "fshares": True, "fbank": True},
        empty="Enter the date you return to see your plan.", out_title="Your first three years back",
        assume="Assumes the days you enter, that years before your ten were full years in India, and that years after the third are like the third. "
               "Status depends on your actual days and is worked out afresh each year. Indian rules only.",
        related=["rnor-status-on-return", "nre-and-fcnr-interest", "dtaa-relief-and-foreign-tax-credit"],
        sections=[
            ("How this is worked out", ui.steps([
                ("One test per year", "For each tax year, from April to March, your days in India and your earlier years go through the same "
                 "residence tests as the residential status calculator: 182 days, or 60 days plus 365 in the four years before, with the "
                 "citizen and person of Indian origin rules for visits."),
                ("Ordinarily resident or not", "A resident is RNOR if they were non-resident in 9 of the 10 previous years, or spent 729 days or "
                 "fewer in India in the 7 previous years. Otherwise, ordinarily resident."),
                ("What each status means for what you hold", "Foreign interest, dividends, rent, pension, salary for work abroad and gains on "
                 "foreign assets are taxed in India only while you are ordinarily resident. NRE interest is tax-free only while you are a "
                 "person resident outside India under FEMA, so it is taxable from your return for good (Schedule IV, serial 1); FCNR deposits stay tax-free to maturity while you are RNOR (Schedule IV, serial 14, old 10(15)(iv)(fa))."),
                ("Schedule FA", "The site’s guides say foreign assets are listed in Schedule FA by someone who is ordinarily resident, so this "
                 "planner flags it only for those years. Check the form’s instructions for your year."),
            ])),
            ("What this planner does not cover", ui.bullets([
                "How long an FCNR deposit can stay tax-free, when a bank must redesignate an NRE account, and how a particular foreign "
                "retirement account is taxed are not in this site’s checked data, so ask your bank or a chartered accountant.",
                "Tax in the country you lived in, and treaty relief: see the page on treaty relief and credit for foreign tax.",
                "A business controlled from India, or a profession set up in India, is taxed even when you are RNOR.",
            ])),
            ("Questions", ui.faq([
                ("Is this my residential status?", "No. It is a plan from the days you enter. Your status is decided on the days you actually spend in India each year."),
                ("Does my data leave my device?", "No. Everything is worked out in your browser, and nothing is sent anywhere."),
            ])),
        ],
        sources=[("Income Tax Department: non-resident FAQs (section 6 tests)", NRFAQ),
                 ("Income Tax Department: non-resident help page FAQs 5, 9, 10 (729 days; status worked out per tax year)", "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/non-resident"),
                 ("Income-tax Act, 2025: section 6 (residence) and Schedule IV, serials 1 (NRE) and 14 (FCNR) (Gazette pages 516 and 519)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")],
        verified="2026-12-18",
    )]
