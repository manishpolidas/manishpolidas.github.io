"""Tonnage tax calculator (round 72, English only): a shipping company's tonnage income under sections 225 to 235 of
the Income-tax Act, 2025, ship by ship from net tonnage and days, and the tax on it against normal company tax on
the actual shipping profit. Company rates from TB.tax.ENTITY (static/tax.js). Script: static/t/tonnage-tax.js.
Tests: tests/tonnage_tax.json. CSS prefix: tt-.

Read on 27 December 2026 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - Section 225 (page 256): for a company, income from operating qualifying ships "may, at its option, be computed as
    per provisions of this Part" and is deemed business profits.
  - Section 226(7) (page 256): tonnage income computed under section 227 is deemed the profits, and "the relevant
    shipping income referred to in section 228(1) shall not be chargeable to tax".
  - Section 227(2) (page 257): "TI= DTI x N", N "the number of days in the tax year or in part of the tax year in case
    the ship is operated by the company as a qualifying ship for only part of the tax year". 227(3) Table: up to 1000
    net tonnage "₹ 70 for each 100 tons"; 1000 to 10000 "₹ 700 plus ₹ 53 for each 100 tons exceeding 1000 tons";
    10,000 to 25,000 "₹ 5470 plus ₹ 42 for each 100 tons exceeding 10000 tons"; over 25,000 "₹ 11770 plus ₹ 29 for
    each 100 tons exceeding 25,000 tons" (figures quoted, commas added). 227(5) (pages 257 to 258): tonnage rounded to the nearest hundred, kilograms
    ignored, fifty tons or more up, less than fifty down. 227(6): no deduction or set off. 227(7) (page 258): joint
    operation, income in proportion to the company's share. The Finance Act, 2026, section 61, amends 227(4)(a)
    ("valid certificate") and 227(9)(b)(iii) only, not the Table.
  - Section 228(1)-(2) (pages 258 to 259): relevant shipping income is profit from core and incidental activities;
    incidental income over "0.25% of the turnover from core activities" is taxed under the other provisions.
    228(16) (page 260): the tonnage business's book profit is left out of book profit for section 206(1)(c) (MAT).
  - Section 231(8) (page 263): the option "shall remain in force for ten years".
  - Section 232(1) (page 264): credit to a Tonnage Tax Reserve Account "20% or more of the book profit" from those
    activities each year.
  - Section 235(h) and (i) (page 268): qualifying company (Indian, effective management in India, owns a qualifying
    ship, main object operating ships); qualifying ship "of fifteen net tonnage or more", registered and with a valid
    tonnage certificate, not fishing vessels, factory ships, pleasure crafts, harbour and river ferries or offshore
    installations. The Finance Act, 2026 (sections 61 to 64) adds inland vessels to sections 228, 232 and 235.
Not in the text, so hedged on the page: the number of days used when a ship is operated for the whole year (taken
as the days in the tax year); how the surcharge band is worked out on tonnage income with other income (added
together here); whether a company under section 200 can use the scheme (offered with a note)."""

SLUG = "tonnage-tax-calculator"
VERIFIED = "2026-12-27"

# Section 227(3) Table: [net tonnage up to, base ₹ a day, ₹ for each 100 tons over the previous edge]; 227(5)
# rounding to 100 tons; 228(2) incidental limit (% of core turnover); 231(8) years; 232(1) reserve %; 235(i) the
# smallest qualifying ship (net tonnage).
RULE = dict(slabs=[[1000, 0, 70], [10000, 700, 53], [25000, 5470, 42], [None, 11770, 29]],
            round=100, incPct=0.25, lockYears=10, reservePct=20, minTons=15)

ACT = ("Income-tax Act, 2025 (Gazette of India, Extraordinary, Part II, Section 1): sections 225 and 226 (page 256), "
       "section 227 and its Table (pages 257 to 258), section 228 (pages 258 to 260), section 231(8) (page 263), "
       "section 232(1) (page 264), section 235 (page 268) (e-Gazette)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026 (Gazette of India, 30 March 2026): sections 61 to 64, amending sections 227, 228, 232 and 235 "
      "(inland vessels, valid certificate); section 3(4)(b) and First Schedule, Part I-B, Paragraph E, a domestic "
      "company's rates and surcharge (e-Gazette)", "https://egazette.gov.in/WriteReadData/2026/271439.pdf")

CSS = ".tt-l{margin:6px 0 0;padding-inline-start:20px}.tt-l li{margin:4px 0}"


def tools(ui):
    fs, fld, seg, opt = ui.fs, ui.fld, ui.seg, ui.opt
    R = RULE
    row = (fld("nt_{i}", "Net tonnage on the ship's certificate", "In tons; kilograms are ignored", "12,345", dec=True)
           + fld("days_{i}", "Days operated as a qualifying ship this year", "Blank counts as the whole tax year", "365")
           + fld("pct_{i}", "Your share of the ship, %", "For a ship run jointly; blank counts as 100", "100", dec=True))
    form = (
        ui.rep("sh", "Your qualifying ships", row, label="Ship", add="Add another ship", most=40, least=1)
        + fs("The company",
             seg("rt", "Normal tax rate", [("s", "Turnover within the 25% limit"), ("b", "Larger company"),
                                           ("c200", "Section 200 (22%)")])
             + fld("prof", "Shipping profit under the normal rules", "Taxable profit from these ships without the scheme, after depreciation", "4,00,00,000")
             + fld("other", "Other taxable income of the company", "Not from the tonnage business"))
        + opt("Incidental income and the reserve",
              fld("turn", "Turnover from core shipping activities", "To check the incidental income limit")
              + fld("inc", "Profit from incidental activities", "Taxed under the scheme only up to the limit")
              + fld("bp", "Book profit from the shipping activities", "For the reserve; blank uses the shipping profit"),
              small="Optional"))
    return [dict(
        slug=SLUG,
        group="business", order=64, who=["biz"],
        name="Tonnage tax calculator for shipping companies",
        title=f"Tonnage tax calculator for shipping companies, FY {ui.TAX_YEAR}",
        blurb="For a shipping company: tonnage income from each ship's net tonnage and days, and tonnage tax against "
              "normal company tax.",
        keywords=["tonnage tax", "tonnage tax scheme", "tonnage income", "daily tonnage income", "net tonnage",
                  "shipping company tax", "section 227", "section 225", "qualifying ship", "tonnage tax reserve",
                  "inland vessel tonnage tax", "shipping tax india"],
        h1="Tonnage tax calculator for shipping companies",
        desc=f"Tonnage tax calculator for shipping companies for FY {ui.TAX_YEAR}: tonnage income under section 227 "
             "from net tonnage and days, against normal company tax.",
        lede="A shipping company can opt to be taxed on a notional income worked out from the net tonnage of its "
             "ships and the days it runs them, whatever it actually earns. Enter each ship to see the tonnage income, "
             "the tax on it and the tax on your actual shipping profit instead. Nothing leaves your browser.",
        form=form, script="t/tonnage-tax.js", css=CSS, layout="stack",
        data=dict(rule=R),
        example={"nt_1": "12345", "nt_2": "30000", "days_2": "200", "rt": "s", "prof": "40000000"},
        empty="Enter the net tonnage of a ship to see its tonnage income.",
        out_title="Your tonnage tax",
        next=[("company-mat-calculator", "Minimum alternate tax on the company's other book profit", "en"),
              ("development-deposit-deduction-calculator", "Oil and gas site restoration or plantation deposits", "en"),
              ("advance-tax-calculator", "Work out the company's advance tax")],
        assume=f"Tax year {ui.TAX_YEAR}, a qualifying company whose tonnage tax option is approved. Tonnage income is "
               "taxed as business profit at the company's rate with surcharge (on tonnage income and other income "
               "together) and cess. The comparison taxes the shipping profit you enter at the same rate.",
        sections=[
            ("How it works", ui.steps([
                ("Round the tonnage", f"The net tonnage on each ship's certificate is rounded to the nearest "
                 f"{R['round']} tons: 50 or more up, less than 50 down (section 227(5))."),
                ("Daily tonnage income", "Up to 1,000 tons: ₹70 for each 100 tons. Then ₹700 plus ₹53 for each 100 "
                 "tons over 1,000, up to 10,000; ₹5,470 plus ₹42 for each 100 tons over 10,000, up to 25,000; and "
                 "₹11,770 plus ₹29 for each 100 tons over 25,000 (the Table in section 227(3))."),
                ("Tonnage income", "The daily figure times the days the ship ran as a qualifying ship in the year, "
                 "times your share for a ship run jointly, added up over the ships (section 227(1), (2) and (7)). "
                 "No deduction or set off comes off it (section 227(6))."),
                ("The tax", "Tonnage income is taxed as business profit; the actual profit from core and incidental "
                 f"shipping activities is not (section 226(7)). Incidental income over {R['incPct']}% of core "
                 "turnover is taxed normally (section 228(2))."),
            ])),
            ("Who can opt", ui.bullets([
                "An Indian company with its place of effective management in India, owning at least one qualifying "
                "ship, whose main object is operating ships (section 235(h)).",
                f"A qualifying ship is a seagoing ship or inland vessel of {R['minTons']} net tonnage or more, "
                "registered and with a valid tonnage certificate; fishing vessels, factory ships, pleasure crafts, "
                "harbour and river ferries and offshore installations are left out (section 235(i)).",
                f"The option lasts {R['lockYears']} years once approved (section 231(8)).",
                f"Each year at least {R['reservePct']}% of the book profit from these activities goes to a Tonnage "
                "Tax Reserve Account (section 232(1)), and the minimum training conditions apply.",
            ])),
            ("Questions", ui.faq([
                ("Does minimum alternate tax apply to the tonnage business?", "The book profit or loss of the tonnage "
                 "tax activities is left out of the book profit for minimum alternate tax (section 228(16)). The "
                 "company's other book profit is still counted."),
                ("What about depreciation on the ships?", "None is deducted from tonnage income. Sections 229 and "
                 "230 set how the written down value moves while the company is in the scheme."),
                ("Is anything I type saved?", "Only in this browser, so the page remembers your figures; Start again "
                 "clears them."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body. Whether to opt, and "
              "for which ships, is a ten-year decision: take a chartered accountant's advice.",
        sources=[ACT, FA], verified=VERIFIED,
    )]
