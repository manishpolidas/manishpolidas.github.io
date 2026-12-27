"""Employer asset perquisite calculator (round 71, English only): the taxable perquisite when your employer sells or
gives you a movable asset it used (laptop or other electronic item, car, furniture and the rest), and when you use
one of its movable assets at home. Extra tax through TB.tax.compute, as the employer perks tax checker does.
Script: static/t/emp-asset.js. Tests: tests/emp_asset.json. CSS prefix: ea-.

Read on 27 December 2026:
  - Income-tax Act, 2025, Gazette text (egazette 265620), section 17(1) (page 38): "perquisite" includes "(e) the
    value of any other benefit or amenity, as may be prescribed". Finance Act 2026 does not amend section 17
    (searched fa26/fact_plain.txt).
  - Income-tax Rules, 2026 (G.S.R. 198(E)), rule 15(5)(a), Table IV ("In terms of provisions contained in section
    17(1)(e)"):
      Sl. 7: use of "any movable asset (other than assets already specified in this rule and other than laptops,
      computers, tablets and mobile phones) belonging to the employer or hired by him": "10 % per annum of the actual
      cost of such asset or the amount of rent or charge paid or payable by the employer, as the case may be, as
      reduced by the amount, if any, paid or recovered from the employee for such use."
      Sl. 8: transfer of "any movable asset belonging to the employer": "actual cost of such assets to the employer as
      reduced by the cost of normal wear and tear and as further reduced by the amount, if any, paid or recovered
      from the employee being the consideration for such transfer". Wear and tear: "50% in case of computers and
      electronic items, by reducing balance method; 20% in the case of motor cars, by reducing balance method; and
      10% in case of other assets, of the cost of the asset for each completed year during which such asset was put
      to use by the employer."
  - Rule 15(3), Table II: use of a motor car is valued there (the company car perquisite calculator covers it).
Not in the rule, so hedged on the page: spreading the 10% a year over the months you had the asset; how a part year
of the employer's use is counted (only completed years count here); the perquisite never going below nil."""

SLUG = "employer-asset-perquisite-calculator"
VERIFIED = "2026-12-27"

# Rule 15(5)(a), Table IV, Sl. 7 and 8: wear and tear a year, % (computers and electronics and cars on the reducing
# balance, other assets on cost), and the 10% a year for use.
RULE = dict(wtElec=50, wtCar=20, wtOther=10, usePct=10)

ACT = ("Income-tax Act, 2025 (Gazette of India, Extraordinary, Part II, Section 1): section 17(1)(e), other "
       "benefits or amenities as prescribed (Gazette page 38) (e-Gazette)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026 (G.S.R. 198(E), 20 March 2026): rule 15(5)(a), Table IV, serial 7 (use of movable "
         "assets) and serial 8 (transfer of movable assets); rule 15(3), Table II (motor car) (Income Tax Department)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")

CSS = ".ea-l{margin:6px 0 0;padding-inline-start:20px}.ea-l li{margin:4px 0}"


def tools(ui):
    fs, fld, seg, sel = ui.fs, ui.fld, ui.seg, ui.sel
    R = RULE
    row = (sel("kd_{i}", "The asset", [("elec", "Laptop, computer, tablet, phone or other electronic item"),
                                       ("car", "Motor car"), ("oth", "Furniture, appliance or other movable asset")], pick="elec")
           + sel("how_{i}", "What happened", [("buy", "My employer sold or gave it to me"),
                                              ("use", "I use it at home; my employer still owns or hires it")], pick="buy")
           + fld("cost_{i}", "Your employer's actual cost of it", "What the employer paid for it, not today's price", "80,000")
           + fld("yrs_{i}", "Completed years your employer used it", "For a sale: whole years before it came to you", "2")
           + fld("rent_{i}", "Or the hire charge your employer pays, a year", "For an asset your employer hires, used at home")
           + fld("mo_{i}", "Months you had the use of it in the year", "Up to 12; blank counts as 12", "12")
           + fld("paid_{i}", "What you paid, or was cut from your pay, for it", "The price you paid, or the charge for using it"))
    form = (
        fs("Your tax",
           seg("regime", "Your regime", [("new", "New"), ("old", "Old")], p="regime")
           + fld("salary", "Gross salary a year, without this perk", "To work out the extra tax", "15,00,000", p="salary"))
        + ui.rep("as", "Assets from your employer", row, label="Asset", add="Add another asset", most=10, least=1))
    return [dict(
        slug=SLUG,
        group="salary", order=31,
        name="Employer asset perquisite calculator",
        title=f"Employer asset perquisite calculator: laptop, car, furniture, FY {ui.TAX_YEAR}",
        blurb="Bought your office laptop, car or furniture from your employer, or use its asset at home? See the "
              "taxable perquisite under rule 15 and the extra tax.",
        keywords=["buy laptop from employer", "employer asset transfer", "perquisite on sale of asset", "company car "
                  "bought from employer", "furniture from employer", "wear and tear", "rule 15", "table iv",
                  "section 17(1)(e)", "movable asset perquisite"],
        h1="Employer asset perquisite calculator",
        desc=f"Employer asset perquisite calculator for FY {ui.TAX_YEAR}: a laptop, car or furniture bought from your employer "
             "or used at home, under rule 15, and the extra tax.",
        lede="Buying your work laptop or the company car when you leave, or using your employer's furniture at home, "
             "is a perk taxed as salary. Enter each asset and see its value after wear and tear, the taxable "
             "perquisite and the extra tax. Nothing leaves your browser.",
        form=form, script="t/emp-asset.js", css=CSS, layout="stack",
        data=dict(rule=R),
        example={"regime": "new", "salary": "1500000", "kd_1": "elec", "how_1": "buy", "cost_1": "120000", "yrs_1": "2",
                 "paid_1": "10000", "kd_2": "car", "how_2": "buy", "cost_2": "1000000", "yrs_2": "3", "paid_2": "300000"},
        empty="Enter the asset's cost to your employer to see the perquisite.",
        out_title="Your asset perquisite",
        related=["laptop-from-your-employer", "car-from-your-employer"],
        next=[("household-perks-perquisite-calculator", "Staff, utilities, club or credit card paid by your employer", "en"),
              ("employer-perks-tax-checker", "Gifts, loans, meals and phone bills from your employer"),
              ("company-car-perquisite-calculator", "Use a company car? Its monthly perquisite"),
              ("holiday-and-tour-perk-calculator", "Employer paid for a holiday or family on tour", "en"),  # round-75
              ("employer-paid-perk-tax-checker", "Employer pays the tax on a perk? What is exempt", "en"),  # round-76
              ("form-123-perquisite-statement-checker", "Check the perquisite statement from your employer (Form 123)", "en")],  # round-76
        assume=f"Tax year {ui.TAX_YEAR}, a resident employee. Each asset's cost is what your employer paid for it. The "
               "extra tax is your tax with and without the perquisite, from the site's tax engine, with the "
               "standard deduction and cess; your employer's payroll values the perk on Form 16.",
        sections=[
            ("How it works", ui.steps([
                ("Bought from your employer", f"The perquisite is your employer's cost, less wear and tear for each "
                 f"completed year it used the asset, less what you paid. Wear and tear is {R['wtElec']}% a year on the "
                 f"reducing balance for computers and electronic items, {R['wtCar']}% a year on the reducing balance "
                 f"for a motor car, and {R['wtOther']}% of cost a year for anything else (rule 15(5)(a), Table IV, "
                 "serial 8)."),
                ("Used at home", f"For an asset your employer owns, {R['usePct']}% of its cost a year; for one it "
                 "hires, the hire charge; less what you pay for the use (serial 7). Laptops, computers, tablets and "
                 "mobile phones are left out of this, so their use is no perk here."),
                ("A car you use", "A car is valued separately, by the month, under rule 15(3). Use the company car "
                 "perquisite calculator for it."),
                ("The extra tax", "Your tax for the year is worked out with and without the perquisite, in the "
                 "regime you pick. The perquisite is taxed as salary in both regimes."),
            ])),
            ("What to ask payroll", ui.bullets([
                "The asset's actual cost and the date it was first put to use, for the completed years.",
                "Whether a part year counts: the rule speaks of each completed year, so this page counts only whole years.",
                "For use spread over part of the year: whether they count 10% a year by the month, as this page does.",
                "That the perquisite shows on your Form 16 and payslip, and that TDS was cut on it.",
            ])),
            ("Questions", ui.faq([
                ("I paid more than the value after wear and tear. Is that a loss I can claim?", "No. The perquisite "
                 "is nil; there is nothing to set off."),
                ("Is a phone or a tablet I use at home a perk?", "Not under serial 7, which leaves out laptops, "
                 "computers, tablets and mobile phones. If you buy one, the sale is valued like any electronic item."),
                ("Is anything I type saved?", "Only in this browser, so the page remembers your figures; Start again "
                 "clears them."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body.",
        sources=[ACT, RULES], verified=VERIFIED,
    )]
