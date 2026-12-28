"""Rent-free accommodation: the taxable value of a house, flat or hotel room your employer gives you, for tax year 2026-27.

Law checked on 2026-12-25 against the local text of the Income-tax Rules, 2026 (Notification No. 22/2026, 20 March
2026): rule 15(2)(a) Table I serials (1) to (3), 15(2)(b) to (g), and the meaning of "salary" in rule 15(8)(k); and the
Income-tax Act, 2025 as published in the Gazette (21 August 2025), section 17(1)(a) and (b) on page 38. The Finance
Act, 2026 does not amend section 17(1)(a) or (b). Script: static/t/allow-house.js, with the Cost Inflation Index from
static/t/cii.js."""
from tools.allowances import ACT, CSS, R15, RULES, RULES_TEXT, _if, _wide
from tools.property import S_CII
import taxjs

VERIFIED = "2026-12-25"


def tools(ui):
    return [_house(ui)]


def _house(ui):
    ci = dict(taxjs.cii())
    fld, seg, sel, chk = ui.fld, ui.seg, ui.sel, ui.chk
    form = (
        ui.fs("The house",
              _wide(seg("emp", "Your employer", [("other", "Company, bank, PSU or any other"),
                                                 ("govt", "Central or state government")],
                        "Government staff on deputation to a PSU or body under the government: pick the first")
                    + seg("kind", "The house", [("own", "Owned by the employer"), ("lease", "Leased or rented by the employer"),
                                                ("hotel", "A hotel, guest house or service apartment")]))
              + _if("emp=other", _if("kind=own", _wide(seg("pop", "City population in the 2011 census",
                                                          [("40", "Over 40 lakh"), ("15", "15 to 40 lakh"), ("oth", "Under 15 lakh, or elsewhere")],
                                                          "The rule uses the 2011 census figure, not today’s population"))))
              + fld("months", "Months you lived in it this year", "", "12", dec=True))
        + ui.fs("Your pay and what you pay back",
                fld("sal", "Salary a year, as rule 15 counts it", "Basic, allowances, bonus, commission. Leave out DA that "
                    "doesn’t count for retirement, employer PF, tax-free allowances and perks", "24,00,000")
                + _if("emp=govt", _if("kind=own|lease", fld("lic", "Licence fee for the house this year",
                                                            "Set under your government’s rules; your office can tell you")))
                + _if("emp=other", _if("kind=lease", fld("lease", "Rent your employer pays for it",
                                                         "For the months you lived there")))
                + _if("kind=hotel", fld("hotel", "Hotel charges your employer pays", "For the months you stayed")
                      + chk("t15", "A stay of 15 days or less on a transfer", "In total, when you moved to a new posting"))
                + fld("rent", "Rent you pay, or your employer recovers from pay", "For the year"))
        + _if("kind=own|lease", ui.fs("Furniture",
              _wide(seg("fhow", "Furniture, appliances and AC", [("own", "Bought by the employer"), ("hire", "Hired from someone else")]))
              + _if("fhow=own", fld("fcost", "Their cost", "Furniture, TV, fridge, AC and other appliances; blank if unfurnished"))
              + _if("fhow=hire", fld("fhire", "Hire charges this year"))
              + fld("fpaid", "What you pay for the furniture this year")))
        + _if("emp=other", _if("kind=own|lease", ui.fs("Since when",
              sel("fy", "First year you had this house", [("2026", "2026-27"), ("2025", "2025-26"), ("2024", "2024-25"),
                                                         ("2023", "2023-24 or earlier")], pick="2026")
              + _if("fy!=2026", fld("v1", "Its taxable value in the first year",
                                    "The house alone, from Form 123 (Form 12BA before April 2026) or your payslip for that year (2023-24 if you had it "
                                    "earlier); to apply the cap")))))
        + ui.opt("Your tax",
                 fld("gross", "Gross salary a year, without the house", "Blank: the salary above", p="salary")
                 + fld("ded", "Deductions in the old regime", "80C, 80D (now sections 123 and 126) and the like")
                 + fld("other", "Other income a year")
                 + fld("age", "Your age on 31 March 2027", "", "40", p="age"))
    )
    table = ui.table(["Who gives the house", "Unfurnished value"], [
        ["Central or state government", "The licence fee, less the rent you pay"],
        ["Any other employer, house it owns", "10% of salary (city over 40 lakh), 7.5% (15 to 40 lakh), 5% elsewhere, less the rent you pay"],
        ["Any other employer, house it leases", "The lease rent or 10% of salary, whichever is lower, less the rent you pay"],
        ["Any employer, a hotel", "The hotel charges or 24% of salary, whichever is lower, less the rent you pay"],
        ["Furniture (not for a hotel)", "Add 10% a year of its cost, or the hire charges, less what you pay for it"],
    ])
    return dict(
        slug="rent-free-accommodation-perquisite-calculator",
        group="salary",
        name="Rent-free accommodation perquisite calculator",
        blurb="What a house, flat or hotel from your employer adds to your taxable salary under rule 15, and the tax it costs in each regime.",
        keywords=["rent free accommodation", "rfa", "company accommodation", "company quarter", "company lease",
                  "perquisite", "perk", "rule 15", "furniture", "licence fee", "hotel accommodation", "psu", "bank"],
        h1="Rent-free accommodation perquisite calculator",
        lede="A house from your employer is taxed on a set value, not on its rent. For a company, bank or PSU that is "
             "10%, 7.5% or 5% of salary by city size if it owns the house, or the lower of the lease rent and 10% of salary if it rents it; for the government, the licence fee. "
             "See what yours adds to your taxable salary in 2026-27, the tax it costs in each regime and the working.",
        title="Rent-free accommodation perquisite calculator 2026-27",
        desc="Work out the taxable value of a house, flat or hotel from your employer under rule 15 for 2026-27, and the extra tax in each regime.",
        form=form,
        script="t/allow-house.js",
        scripts=["t/allow-common.js", "t/cii.js"],
        css=CSS,
        example={"emp": "other", "kind": "own", "pop": "40", "sal": "2400000", "rent": "60000"},
        assume="Assumes one house for the whole period, a resident, and that the salary you enter is the salary rule 15 "
               "counts for the months you lived there.",
        related=["housing-from-your-employer"],
        next=[("transfer-double-accommodation-perk-calculator", "Transferred and holding two company homes?", "en"),  # round-76
              ("form-123-perquisite-statement-checker", "Check the perquisite statement from your employer (Form 123)", "en")],  # round-76
        who=["salaried", "govt"],
        sections=[
            ("The values for 2026-27", table + "<p>From Table I in rule 15(2) of the Income-tax Rules, 2026. The city "
             "bands use the population in the 2011 census. The percentages are of salary for the months you lived "
             "there. The value is the same in both regimes; only the tax on it differs.</p>"),
            ("What counts as salary", "<p>Rule 15(8)(k): pay, allowances, bonus, commission and any other money "
             "payment from one or more employers. It leaves out:</p>" + ui.bullets([
                 "dearness allowance or pay, unless it counts for your retirement benefits;",
                 "your employer’s contribution to your provident fund;",
                 "allowances that are tax-free;",
                 "perks, such as the car or the house itself;",
                 "gratuity, leave encashment, severance pay, commuted pension and other lump sums when you leave.",
             ])),
            ("The cap for a house you have had for years", "<p>If a company or other non-government employer gives "
             "you the same house, owned or leased, for more than one year, its value can’t rise faster than the Cost "
             "Inflation Index: it is capped at the first year’s value × this year’s index ÷ the index for the first "
             "year (rule 15(2)(d)). The first year is 2023-24, or the year you got the house if later (rule "
             f"15(2)(g)). With 2023-24 as the first year, the cap is that year’s value × {ci['2026-27']} ÷ {ci['2023-24']}. Furniture is "
             "added after the cap. The rule doesn’t say whether a part first year is scaled to a full year; this "
             "page uses the value you enter as it is.</p>"),
            ("A worked example", "<p>A private bank gives you a flat it owns in Mumbai, all year, unfurnished. "
             "Salary as rule 15 counts it: ₹24 lakh. You pay ₹5,000 a month rent.</p>" + ui.bullets([
                 "10% of ₹24,00,000 = ₹2,40,000.",
                 "Less the ₹60,000 rent you pay: ₹1,80,000 is added to your taxable salary.",
                 "With furniture costing ₹3 lakh, add 10%, ₹30,000: ₹2,10,000.",
             ])),
            ("Other cases", ui.bullets([
                "<b>A hotel for 15 days or less on a transfer</b> isn’t valued at all (Table I, serial 3).",
                "<b>Two houses after a transfer.</b> For up to 90 days only the one with the lower value is taxed; "
                "after that, both (rule 15(2)(c)).",
                "<b>Mining, oil, dam, power and project sites.</b> Temporary housing there isn’t valued if it is "
                "1,000 square feet or less and at least 8 km from a town’s limits, or in a remote area (rule 15(2)(b)).",
                "<b>Government staff on deputation</b> to a body or undertaking under the government are valued as if "
                "that body owned the house: 10%, 7.5% or 5% of salary (rule 15(2)(f)).",
            ])),
            ("Common mistakes", ui.bullets([
                "Using today’s city population: the rule uses the 2011 census.",
                "Using 10%, 7.5% or 5% for a leased house: a leased house uses 10% everywhere, or the rent if lower.",
                "Counting non-retirement DA, employer PF or HRA you get tax-free in the salary.",
                "Forgetting furniture: 10% a year of its cost is added unless you pay that much for it.",
            ])),
            ("Questions", ui.faq([
                ("Is rent-free accommodation taxed in the new regime?", "Yes, the same way in both regimes. The value "
                 "is often less than the rent the house would cost you, so it can cost less tax than the same money as salary."),
                ("Does the rent the company pays matter?", "Only for a house it leases, where the value is that rent "
                 "or 10% of salary, whichever is lower. For a house it owns, its market rent doesn’t matter."),
                ("Is HRA taxed as well?", "If you live in a house your employer gives you, you can’t also claim HRA "
                 "exemption for rent you aren’t paying; see the " + ui.tool("hra-calculator", "HRA calculator") + "."),
                ("Where will I see it?", "In Form 123, the statement of perks your employer gives you when your salary is over "
                 "₹1.5 lakh (rule 204(2); it was Form 12BA), and in the perks line of your salary in the return."),
            ])),
        ],
        sources=[RULES, R15, RULES_TEXT, ACT, S_CII],
        verified=VERIFIED,
    )
