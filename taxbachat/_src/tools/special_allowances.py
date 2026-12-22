"""Special allowances: how much is tax-free. The remote-area, field-area, high-altitude, island, Siachen, running,
underground, helper and research allowances of rule 280 of the Income-tax Rules, 2026 (Schedule III, Table Sl. Nos. 12
and 13, of the Income-tax Act, 2025). Script: static/t/sallow.js.

Every limit below was read on 2026-12-22 from the notified Rules on the e-filing portal (PDF, Gazette pages 1777 to
1783): rule 280(1)(e) and (f) (helper, research: what is actually spent, Schedule III Sl. No. 12), rule 280(2) Table
Sl. Nos. 1 to 6, 9 and 11 to 15, and rule 280(3) (an employee in the new regime keeps only 280(1)(a) to (d) and
Sl. No. 10, so none of these)."""

VERIFIED = "2026-12-22"

RULES_PDF = ("Income-tax Rules, 2026, rule 280(1), (2) Table and (3), as notified on 20 March 2026 (PDF, e-filing portal)",
             "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")
R280 = ("Rule 280: allowances that are exempt", "https://www.incometaxindia.gov.in/w/rule-280-1")

# (key, label, kind, figure, Table Sl. No. or sub-rule, break slug). kind: "cap" ₹ a month, "pct" of basic pay a month,
# "run" 70% up to a ₹ cap a month, "spent" what is actually spent. Field rows (Sl. Nos. 4, 5, 9) bar the remote rows.
TYPES = [
    ("r1", "Remote area band I: ₹7,000 a month (Sl. No. 1)", "cap", 7000, "Sl. No. 1", "remote-area-allowance"),
    ("r2", "Remote area band II: ₹4,500 a month (Sl. No. 2)", "cap", 4500, "Sl. No. 2", "remote-area-allowance"),
    ("r3", "Remote area band III: ₹1,500 a month (Sl. No. 3)", "cap", 1500, "Sl. No. 3", "remote-area-allowance"),
    ("cfa", "Compensatory field area: ₹13,500 a month (Sl. No. 4)", "cap", 13500, "Sl. No. 4",
     "armed-forces-field-and-high-altitude-allowances"),
    ("mfa", "Compensatory modified field area: ₹8,000 a month (Sl. No. 5)", "cap", 8000, "Sl. No. 5",
     "armed-forces-field-and-high-altitude-allowances"),
    ("ci", "Counter-insurgency: ₹22,000 a month (Sl. No. 9)", "cap", 22000, "Sl. No. 9",
     "armed-forces-field-and-high-altitude-allowances"),
    ("haf", "Highly active field area: ₹22,000 a month (Sl. No. 13)", "cap", 22000, "Sl. No. 13",
     "armed-forces-field-and-high-altitude-allowances"),
    ("ha1", "High altitude, 9,000 to 15,000 feet (or lower, uncongenial climate): ₹4,500 a month (Sl. No. 11(a))",
     "cap", 4500, "Sl. No. 11(a)", "armed-forces-field-and-high-altitude-allowances"),
    ("ha2", "High altitude, above 15,000 feet: ₹7,000 a month (Sl. No. 11(b))", "cap", 7000, "Sl. No. 11(b)",
     "armed-forces-field-and-high-altitude-allowances"),
    ("ha3", "High altitude, anywhere in J&K, Ladakh, Sikkim or Uttarakhand: ₹30,000 a month (Sl. No. 11(c))", "cap",
     30000, "Sl. No. 11(c)", "armed-forces-field-and-high-altitude-allowances"),
    ("is1", "Island duty, around Port Blair, Kavaratti and Agatti: 10% of basic pay (Sl. No. 14(a))", "pct", 10,
     "Sl. No. 14(a)", "armed-forces-field-and-high-altitude-allowances"),
    ("is2", "Island duty, difficult areas: 16% of basic pay (Sl. No. 14(b))", "pct", 16, "Sl. No. 14(b)",
     "armed-forces-field-and-high-altitude-allowances"),
    ("is3", "Island duty, more difficult areas: 20% of basic pay (Sl. No. 14(c))", "pct", 20, "Sl. No. 14(c)",
     "armed-forces-field-and-high-altitude-allowances"),
    ("sia", "Siachen: ₹42,500 a month (Sl. No. 15)", "cap", 42500, "Sl. No. 15",
     "armed-forces-field-and-high-altitude-allowances"),
    ("run", "Running allowance, transport staff: 70%, up to ₹25,000 a month (Sl. No. 6)", "run", 25000, "Sl. No. 6",
     "running-allowance-for-transport-staff"),
    ("ug", "Underground allowance, miners: 15% of basic pay (Sl. No. 12)", "pct", 15, "Sl. No. 12",
     "underground-allowance-for-miners"),
    ("hlp", "Helper allowance: what you spend on the helper (rule 280(1)(e))", "spent", 0, "rule 280(1)(e)",
     "helper-allowance"),
    ("acd", "Academic and research allowance: what you spend (rule 280(1)(f))", "spent", 0, "rule 280(1)(f)",
     "academic-and-research-allowance"),
]
FIELD = ["cfa", "mfa", "ci"]       # Sl. Nos. 4, 5 and 9: claiming one of these bars Sl. Nos. 1 to 3
REMOTE = ["r1", "r2", "r3"]
RUN_SHARE = 70                     # Sl. No. 6: 70% of the allowance

# The result table sits on the orange result panel in the editorial look, where its accent focus ring is under 3:1;
# ring it in the panel's own ink, as editorial.css does for the panel's other controls (tests/a11y_new2.js).
CSS = (":root[data-skin=editorial] .out #ttable .tscroll:focus-visible{outline-color:var(--onAcc)}"
       ".sa-row .fld:first-child{grid-template-columns:minmax(0,1fr)}.sa-row .fld select{width:100%}"
       ".sa-if[hidden]{display:none}")


def _if(kinds, inner):
    """Shown in a row only for these kinds of allowance (static/t/sallow.js toggles them)."""
    return f'<div class="sa-if" data-kinds="{kinds}">{inner}</div>'


def tools(ui):
    fld, seg = ui.fld, ui.seg
    rows = ui.rep("al", "Each allowance", (
        '<div class="sa-row">'
        + ui.sel("ty_{i}", "Which allowance", [(k, lab) for k, lab, *_ in TYPES],
                 "Find the name on your payslip; the place decides the band")
        + fld("am_{i}", "Amount a month", "What you get each month", "7,000")
        + fld("mo_{i}", "Months", "Months you got it this year; blank is 12", "12", dec=True)
        + _if("run", ui.chk("da_{i}", "I also get a daily allowance for these journeys",
                            "Then none of the running allowance is tax-free"))
        + _if("spent", fld("sp_{i}", "What you spent on it this year", "On the helper, or on books, journals, "
                           "courses and research, with bills", "40,000"))
        + '</div>'),
        label="Allowance", add="Add another allowance", least=1, most=10,
        note="One row for each allowance, or for each posting if the place changed during the year.")
    form = (
        ui.fs("Your regime", seg("regime", "Regime you use for tax year 2026-27",
                                 [("old", "Old regime"), ("new", "New regime")],
                                 "In the new regime none of these allowances is tax-free (rule 280(3))", p="regime"))
        + rows
        + ui.fs("Your pay",
                fld("basic", "Basic pay a month", "Needed for island duty (10% to 20%) and underground (15%)",
                    "80,000")
                + fld("salary", "Gross salary a year", "Including these allowances; to work out the tax. Blank to skip",
                      "18,00,000", p="salary"))
        + ui.opt("Other income and old-regime deductions",
                 fld("ded", "Other deductions in the old regime", "80C, 80D, NPS, HRA, home-loan interest and the like")
                 + fld("other", "Other income a year", "Interest and other income taxed at slab rates")
                 + fld("age", "Your age on 31 March 2027", "", "30", p="age"))
    )
    table = ui.table(["Sl. No.", "Allowance", "Tax-free part (old regime)"], [
        ["1", "Special compensatory (remote locality), tough location I: Andaman and Nicobar, Arunachal Pradesh, "
              "Lakshadweep, Nagaland, Sikkim and named parts of Himachal Pradesh, J&K and Ladakh, Mizoram, Tripura "
              "and Uttarakhand", "₹7,000 a month"],
        ["2", "Tough location II: named parts of Himachal Pradesh, Poonch and Rajouri and within 8 km of the line of "
              "actual control, Manipur, Aizawl, the rest of Tripura", "₹4,500 a month"],
        ["3", "Tough location III: the rest of Himachal Pradesh, Meghalaya, Assam, the Sundarbans, scheduled tribal "
              "and bad-climate areas", "₹1,500 a month"],
        ["4", "Compensatory field area allowance", "₹13,500 a month"],
        ["5", "Compensatory modified field area allowance", "₹8,000 a month"],
        ["6", "Running allowance for transport staff who get no daily allowance", "70%, up to ₹25,000 a month"],
        ["9", "Counter-insurgency allowance, armed forces", "₹22,000 a month"],
        ["11", "High altitude allowance, armed forces: 9,000 to 15,000 feet (or lower with uncongenial climate); "
               "above 15,000 feet; anywhere in J&K, Ladakh, Sikkim and Uttarakhand", "₹4,500; ₹7,000; ₹30,000 a month"],
        ["12", "Underground allowance in mines", "15% of basic pay"],
        ["13", "Special compensatory highly active field area allowance, armed forces", "₹22,000 a month"],
        ["14", "Island (duty) allowance, armed forces: around the capital towns; difficult areas; more difficult "
               "areas", "10%; 16%; 20% of basic pay"],
        ["15", "Siachen allowance, armed forces", "₹42,500 a month"],
        ["280(1)(e)", "Helper allowance, for a helper engaged for your official duties", "What you actually spend"],
        ["280(1)(f)", "Academic, research and training allowance in an educational or research institution",
         "What you actually spend"],
    ])
    return [dict(
        slug="special-allowances-calculator", rbar=True,
        group="salary", order=14,
        name="Special allowances: how much is tax-free",
        blurb="Remote-area, field-area, high-altitude, island, Siachen, running, underground, helper and research "
              "allowances: the tax-free part and the tax it saves.",
        keywords=["special allowance", "remote area allowance", "tough location allowance", "field area allowance",
                  "high altitude allowance", "siachen allowance", "island allowance", "counter insurgency",
                  "running allowance", "underground allowance", "helper allowance", "research allowance",
                  "rule 2bb", "10(14)", "rule 280", "armed forces", "defence"],
        who=["salaried", "govt", "armed"],
        h1="Special allowances: how much is tax-free",
        lede="Pick each allowance on your payslip and type what you get a month. You’ll see how much is tax-free "
             "under rule 280 of the Income-tax Rules, 2026, how much is taxed, and what that does to your tax. These "
             "exemptions are for the old regime only.",
        form=form,
        script="t/sallow.js",
        data={"types": [dict(k=k, label=lab, kind=kind, fig=fig, sl=sl, br=br) for k, lab, kind, fig, sl, br in TYPES],
              "field": FIELD, "remote": REMOTE, "runShare": RUN_SHARE},
        css=CSS,
        example={"regime": "old", "ty_1": "ha3", "am_1": "35000", "mo_1": "12", "basic": "80000", "salary": "1800000"},
        empty="Pick an allowance and type what you get a month.",
        assume="Assumes each allowance is the same every month you give and that your posting is in the place the "
               "band names. The place lists in rule 280 are long: check yours in the table there.",
        related=["remote-area-allowance", "armed-forces-field-and-high-altitude-allowances",
                 "running-allowance-for-transport-staff", "underground-allowance-for-miners", "helper-allowance",
                 "academic-and-research-allowance"],
        next=[("old-vs-new", "Old regime or new?"), ("salary-slip-decoder", "Decode the rest of your payslip"),
              ("hra-calculator", "House rent allowance: what is exempt")],
        sections=[
            ("How it is worked out", ui.steps([
                ("Find the allowance in rule 280", "Rule 280(2) of the Income-tax Rules, 2026 lists each allowance, "
                 "the places it covers and the most that is tax-free. The name on your payslip may differ: the rule "
                 "covers an allowance “by whatever name called”."),
                ("Apply the limit month by month", "A fixed limit (₹7,000, ₹13,500, ₹42,500 and so on) is compared "
                 "with what you get each month. Island duty and underground allowances are capped at a share of "
                 "your basic pay for the month. The running allowance is 70% of what you get, up to ₹25,000 a month."),
                ("Helper and research allowances", "These are tax-free only up to what you actually spend on the "
                 "helper or on the academic and research work, and never more than the allowance."),
                ("The rest is salary", "Anything above the limit is taxed with the rest of your salary."),
                ("Old regime only", "Rule 280(3): if you are in the new regime, only the travel, transfer, daily "
                 "and conveyance allowances of rule 280(1)(a) to (d) and the transport allowance for disabled "
                 "employees stay tax-free. None of the allowances here does."),
            ])),
            ("The limits for 2026-27", "<p>From rule 280(2), the Table, and rule 280(1)(e) and (f):</p>" + table),
            ("A worked example", "<p>Major Rao is posted in Ladakh and gets a high altitude allowance of ₹35,000 a "
             "month all year. His gross salary is ₹18 lakh.</p>" + ui.bullets([
                 "<b>Tax-free:</b> ₹30,000 a month (Sl. No. 11(c), all of Ladakh), ₹3,60,000 a year.",
                 "<b>Taxed:</b> the other ₹5,000 a month, ₹60,000 a year.",
                 "<b>Old regime:</b> taxable salary falls from ₹17,50,000 to ₹13,90,000 and the tax from ₹3,51,000 "
                 "to ₹2,38,680, a saving of ₹1,12,320.",
                 "<b>New regime:</b> the allowance is taxed in full, but the tax is ₹1,50,800, still less. With more "
                 "old-regime deductions the answer can flip: the calculator compares both."])),
            ("Rules to watch", ui.bullets([
                "<b>Remote area or field area, not both.</b> The remote-area limits (Sl. Nos. 1 to 3) apply only "
                "when you don’t claim the field area, modified field area or counter-insurgency exemption (Sl. "
                "Nos. 4, 5 or 9). If you list both, the calculator keeps whichever gives more.",
                "<b>Running allowance.</b> Only for staff of a transport system who get no daily allowance for "
                "the journeys.",
                "<b>Only the months you are posted there count.</b> Use a row for each posting if you moved.",
                "<b>Choose the old regime in your return</b> if your employer used the new one and the old works "
                "out cheaper; the extra tax deducted comes back as a refund.",
            ])),
            ("Questions", ui.faq([
                ("My payslip says “special allowance”. Is it tax-free?", "Not because of its name. A general "
                 "special allowance is salary. Only the allowances named in rule 280, paid for the purpose and "
                 "place it gives, are tax-free, and only up to the limit."),
                ("Are these the same limits as before 2026?", "They were in rule 2BB of the 1961 Rules. Rule 280 "
                 "of the Income-tax Rules, 2026 now holds them, under Schedule III of the Income-tax Act, 2025, for "
                 "tax year 2026-27 onwards."),
                ("Is anything here tax-free in the new regime?", "No. Rule 280(3) keeps only travel, transfer, "
                 "daily and conveyance allowances for official duty, and the transport allowance for disabled "
                 "employees, in the new regime."),
                ("Does the pay office apply this for me?", "Usually, in the old regime, before working out TDS. "
                 "Check Form 130 (it replaced Form 16): the exempt part should be shown separately. If it was "
                 "taxed, claim it in your return."),
            ])),
        ],
        sources=[RULES_PDF, R280],
        verified=VERIFIED,
    )]
