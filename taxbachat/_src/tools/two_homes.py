"""Two employer homes after a transfer (round 76, English only): the old company home kept while a new home or a hotel is
given at the new place. Rule 15(2) of the Income-tax Rules, 2026; month-wise value; extra tax through TB.tax.compute.
Script: static/t/two-homes.js. Tests: tests/two_homes.json. CSS prefix: th-.

Read on 27 December 2026 in the Income-tax Rules, 2026 (G.S.R. 198(E)):
  - rule 15(2)(c): "Where on account of his transfer from one place to another, the employee is provided with
    accommodation at the new place of posting while retaining the accommodation at the other place, the value of
    perquisite shall be determined with reference to only one such accommodation which has the lower value with reference
    to Table I for a period not exceeding ninety days and thereafter the value of perquisite shall be charged for both
    such accommodations as provided in the said Table I."
  - rule 15(2)(a), Table I: serial 1 (licence fee less rent), serial 2(a) (10%, 7.5% or 5% of salary), 2(b) (lease rent
    or 10% of salary), serial 3 (hotel: charges or 24% of salary; "except where the employee is provided such
    accommodation for a period not exceeding in aggregate fifteen days on his transfer from one place to another").
  - rule 15(2)(d) and (g): the Cost Inflation Index cap (not applied here); 15(2)(e): furniture; 15(8)(k): salary.
Income-tax Act, 2025, Gazette text: section 17(1)(a) and (b) (page 38). Finance Act 2026 does not amend them.
Not settled by the text, hedged on the page: (a) whether an exempt hotel stay uses up part of the 90 days (this page: no,
the other figure in a note); (b) a hotel stay over 15 days valued for every day; (c) the split by days (the rule says "in
respect of the period"); (d) furniture counted when picking the lower home."""

from tools.allowances import CSS as ACSS, _if, _wide

SLUG = "transfer-double-accommodation-perk-calculator"
VERIFIED = "2026-12-27"

RULE = dict(days=90, hotelDays=15, own={"40": 0.10, "15": 0.075, "oth": 0.05}, lease=0.10, hotel=0.24, furn=0.10)

ACT = ("Income-tax Act, 2025 (Gazette of India, Extraordinary, Part II, Section 1): section 17(1)(a) and (b), a home from "
       "your employer (Gazette page 38) (e-Gazette)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026 (G.S.R. 198(E), 20 March 2026): rule 15(2), Table I, and clauses (c), (d) and (e); rule "
         "15(8)(k), salary (Income Tax Department)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")

CSS = ACSS + ".th-l{margin:6px 0 0;padding-inline-start:20px}.th-l li{margin:4px 0}"


def tools(ui):
    fs, fld, seg, sel, date = ui.fs, ui.fld, ui.seg, ui.sel, ui.date
    y0 = int(ui.TAX_YEAR[:4])

    def home(p, title, d1, d2, h1, h2):
        return fs(title,
                  date(p + "from", d1, h1) + date(p + "to", d2, h2)
                  + _if("emp=other",
                        _wide(seg(p + "kind", "The house", [("own", "Owned by the employer"), ("lease", "Leased by the employer")]))
                        + _if(p + "kind=own", sel(p + "pop", "City population in the 2011 census", [
                            ("40", "Over 40 lakh"), ("15", "15 to 40 lakh"), ("oth", "Under 15 lakh, or elsewhere")]))
                        + _if(p + "kind=lease", fld(p + "lease", "Rent your employer pays a month", "", "50,000")))
                  + _if("emp=govt", fld(p + "lic", "Licence fee a month", "Set under your government's rules", "4,000"))
                  + fld(p + "rent", "Rent you pay your employer a month", "0 if rent-free")
                  + fld(p + "furn", "Cost of furniture and appliances", "Bought by your employer; blank if unfurnished"))

    form = (
        fs("You",
           _wide(seg("why", "Why you have two homes", [("transfer", "Transferred to a new place"), ("other", "Another reason")])
                 + seg("emp", "Your employer", [("other", "Company, bank, PSU or any other"), ("govt", "Central or state government")],
                       "Government staff on deputation to a PSU or body: pick the first"))
           + fld("salary", "Salary a year, as rule 15 counts it", "Basic, allowances, bonus, commission. Leave out DA that "
                 "doesn't count for retirement, employer PF, tax-free allowances and perks", "24,00,000")
           + seg("regime", "Your regime", [("new", "New"), ("old", "Old")], p="regime")
           + fld("gross", "Gross salary a year, without the homes", "For the extra tax. Blank: the salary above", p="salary"))
        + home("o", "The old home", "Got it on", "Gave it back on", f"Blank: before 1 April {y0}",
               f"Your last day. Blank: still have it on 31 March {y0 + 1}")
        + home("w", "The new home", "Got it on", "Gave it back on", "The first day it was yours, even if you moved in later",
               f"Blank: still have it on 31 March {y0 + 1}")
        + ui.opt("Hotel or guest house at the new place",
                 date("hfrom", "First day") + date("hto", "Last day", "A day you already have the new home counts as the new home")
                 + fld("hcost", "Hotel charges your employer pays", "For the whole stay. Blank: 24% of salary")
                 + fld("hrent", "What you pay towards it", "For the whole stay")
                 + fld("hmore", "Other hotel days on this transfer", "The 15 days are counted in all", "0"))
    )
    return [dict(
        slug=SLUG,
        group="salary", order=37, who=["salaried", "govt"],
        name="Two company homes after a transfer: perk calculator",
        title=f"Two company homes on transfer: perk tax, FY {ui.TAX_YEAR}",
        blurb="Transferred and holding two employer homes or a hotel room? The lower one counts for 90 days, then both. See it "
              "month by month.",
        keywords=["two company accommodation", "transfer accommodation 90 days", "retain quarter on transfer",
                  "double accommodation perquisite", "hotel 15 days transfer", "rule 15(2)(c)", "company quarter transfer",
                  "rent free accommodation two houses"],
        h1="Two company homes after a transfer",
        desc=f"Two company homes after a transfer: perk calculator for FY {ui.TAX_YEAR}. The lower value for 90 days, then both, the "
             "15-day hotel exception and the extra tax.",
        lede="If you are transferred and keep the old company home while you get a new one, only the home with the lower value is "
             "taxed for up to 90 days. After that both are. Enter the dates and each home to see the value month by month "
             "and the extra tax. Nothing leaves your browser.",
        form=form, script="t/two-homes.js", scripts=["t/allow-common.js"], css=CSS, layout="stack",
        data=dict(rule=RULE, y0=y0),
        example={"why": "transfer", "emp": "other", "salary": "2400000", "regime": "new", "okind": "own", "opop": "15",
                 "oto": f"{y0}-11-30", "wfrom": f"{y0}-07-01", "wkind": "own", "wpop": "40"},
        empty="Enter your salary, the day you got the new home and each home's details.",
        out_title="Your two homes, tax year " + ui.TAX_YEAR,
        related=["housing-from-your-employer"],
        next=[("rent-free-accommodation-perquisite-calculator", "One home all year: the full accommodation calculator", "en"),
              ("form-123-perquisite-statement-checker", "Check the perquisite statement your employer gives you", "en"),
              ("relocation-allowance-calculator", "Relocation allowance: the tax-free part")],
        assume=f"Tax year {ui.TAX_YEAR}, a resident employee, the same salary all year and one value a day for each home: a "
               "year's value divided by the days in the year. Furniture your employer hires, remote-site housing and the "
               "Cost Inflation Index cap are left out. The extra tax comes from the site's tax engine, with the standard "
               "deduction and cess.",
        sections=[
            ("How it is worked out", ui.steps([
                ("Value each home", "A home the employer owns: 10%, 7.5% or 5% of salary by city size. One it leases: the rent "
                 "or 10% of salary, whichever is lower. A government home: the licence fee. Each less the rent you pay, "
                 "plus 10% a year of the cost of furniture."),
                ("Find the first shared day", "The day you hold both the old home and one at the new place."),
                ("Count 90 days", "Up to then only the home with the lower value counts (rule 15(2)(c)). The 90 days run on from "
                 "one tax year to the next."),
                ("Then add both", "From day 91 both count for every day you hold both."),
                ("Leave out a short hotel stay", "A hotel, guest house or service apartment for 15 days or less in all on a "
                 "transfer is not valued. A longer stay is valued at the charges or 24% of salary, whichever is lower."),
            ])),
            ("Where the rule leaves a gap", ui.bullets([
                "It does not say whether a tax-free hotel stay uses up some of the 90 days. This page starts them with the new home "
                "and shows the other figure in a note.",
                "It does not say how to split a month. This page counts days; payroll may count months, so small differences are "
                "normal.",
                "It compares the homes by Table I, which covers furnished homes too. This page adds the furniture before "
                "picking the lower one.",
            ])),
            ("Questions", ui.faq([
                ("My family stayed in the old home for the school year. Does the reason matter?", "No. The rule looks at whether you "
                 "were transferred and kept the old home, not at why you kept it."),
                ("I pay rent for my own flat at the new place. Is that a second home here?", "No. Only homes your employer gives you "
                 "count. For rent you pay yourself, see the " + ui.tool("hra-calculator", "HRA calculator") + "."),
                ("Is this the same in both regimes?", "The value is. Only the tax on it differs."),
                ("Is anything I type saved?", "Only in this browser, so the page remembers your figures; Start again clears them."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body.",
        sources=[ACT, RULES], verified=VERIFIED,
    )]
