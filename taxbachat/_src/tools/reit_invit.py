"""REIT and InvIT distribution calculator: a business trust's payout split into what is taxed in the unit holder's
hands, what is exempt, and what is not income now but cuts the cost of the units. Script: static/t/reit-invit.js.
See _src/TOOLS.md.

Read on 2026-12-26 in the Gazette text of the Income-tax Act, 2025 (Gazette of India, 21 August 2025):
- section 223(1), Gazette page 254: income distributed by a business trust "shall be deemed to be of the same nature
  and in the same proportion in the hands of the unit holder as it had been received by, or accrued to, the business
  trust"; 223(3): distributed income "of the nature as referred to in Schedule V (Table: Sl. No. 3) or (Table: Sl.
  No. 4)" is "deemed to be income of such unit holder"; 223(4): 223(1) does not apply to a sum in section 92(2)(k);
  223(5): the trust gives the unit holder a statement of the nature of the income paid;
- Schedule V, Gazette pages 520 to 521: Sl. 3, the business trust's own "interest received or receivable from a
  special purpose vehicle" and "dividend received or receivable from a special purpose vehicle" are Nil (exempt) in
  the trust; Sl. 4, a real estate investment trust's income "by way of renting or leasing or letting out any real
  estate asset owned directly by such business trust" is Nil in the trust; Sl. 5, the unit holder's distributed
  income is exempt, but "Exemption shall not be allowed on that proportion of the income which is of the same nature
  as" (a) that interest, (b) that dividend "(in a case where the special purpose vehicle has exercised the option
  under section 200)", or (c) that rent;
- section 92(2)(k), Gazette pages 138 to 139: income from other sources includes "any specified sum received by a
  unit holder from a business trust", specified sum = A-B-C ("deemed to be zero, if the sum of B and C is greater than
  A"): A, the sums distributed on the unit (to any holder, this year and earlier) not of the nature of Schedule V Sl.
  3 or 4 and not chargeable under section 223(2); B, "amount at which such unit was issued by the business trust";
  C, the amount charged to tax under this clause in earlier tax years;
- section 72(4), Gazette page 117: an amount received from a business trust "that is not in the nature of income
  under Schedule V (Table: Sl. No. 3 or 4) and is not chargeable to tax under section 92(2)(k) or 223(2)" "shall be
  reduced from the cost of acquisition of such unit";
- section 200, Gazette page 224: the option of a domestic company to pay tax at the lower rate (old 115BAA);
- section 393(1), Table Sl. 4(ii), Gazette page 400: on "distributed income referred to in section 223, being of the
  nature referred to in Schedule V (Table: Sl. Nos. 3 and 4), payable to a unitholder of a Business Trust", rate 10%,
  threshold nil; section 393(4), Table Sl. 5, Gazette page 411: no deduction on the dividend "if the special purpose
  vehicle ... has not exercised the option under section 200".
Income-tax Rules, 2026, rule 145: the trust gives the unit holder the statement in Form No. 77.
The Finance Act, 2026 (Gazette of India, 30 March 2026) was read for amendments: its section 84 amends section 393
(sub-sections (1) Note 3 of Sl. 3, (4) Sl. 7, (6) and (7)), not Sl. 4(ii) of sub-section (1) or Sl. 5 of
sub-section (4); it does not amend sections 72, 92, 200 or 223 or Schedule V.
The TDS rate (10%) is the Act's table rate, not a Budget figure; it reaches the script as page data (RULES). Tax on the
taxable part comes from static/tax.js (TB.tax.compute).
"""

VERIFIED = "2026-12-26"

# The TDS rate in section 393(1), Table Sl. 4(ii), as a percentage (Gazette page 400).
RULES = dict(tds=10)

ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 223, income distributed by a business trust "
       "(Gazette page 254), Schedule V, Sl. 3 to 5 (pages 520 to 521), section 92(2)(k), the specified sum (pages 138 to "
       "139), section 72(4), cost reduced (page 117), and section 393(1), Table Sl. 4(ii), and 393(4), Table Sl. 5, TDS "
       "(pages 400 and 411)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA26 = ("Finance Act, 2026 (Gazette of India, 30 March 2026), read for amendments to the Income-tax Act, 2025: it does not "
        "amend sections 72, 92 and 223 or Schedule V, nor the business-trust rows of section 393",
        "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
RULES26 = ("Income-tax Rules, 2026, rule 145: the business trust's statement to unit holders in Form No. 77",
           "https://www.incometaxindia.gov.in/en/income-tax-rule-2026")


def tools(ui):
    fld, seg, fs = ui.fld, ui.seg, ui.fs
    form = (
        fs("This year’s payouts, for all your units",
           fld("int", "Interest", "From the trust’s statement (Form 77) or your AIS", "0")
           + fld("div", "Dividend", "", "0")
           + seg("spv", "Did the company paying the dividend choose the lower tax rate of section 200?",
                 [("yes", "Yes"), ("no", "No")], "The trust’s statement says whether the dividend is taxable or exempt", pick=1)
           + fld("rent", "Rent", "REIT only: rent from property the trust owns directly", "0")
           + fld("oth", "Other income, exempt", "Income the trust has already paid tax on", "0")
           + fld("rep", "Repayment of debt or capital", "Also called return of capital or capital reduction", "0"))
        + fs("Your units",
             fld("units", "Number of units", "", "1,000")
             + fld("issue", "Issue price per unit", "The price at which the trust first issued the unit (in the offer document)", "100", dec=True)
             + fld("prev", "Repaid per unit in earlier years", "Repayments of debt or capital on each unit since it was issued, to you or earlier holders", "0", dec=True)
             + fld("taxed", "Taxed per unit in earlier years", "Specified sum on each unit already taxed in an earlier year", "0", dec=True)
             + fld("cost", "Your cost per unit now", "What you paid, less repayments already taken off it", "100", dec=True))
        + fs("Your other income",
             fld("inc", "Other income for the year, after deductions", "Salary after the standard deduction, interest and the rest", "10,00,000")
             + fld("age", "Your age on 31 March", "60 and 80 change the old regime", "40", p="age"))
    )
    return [dict(
        slug="reit-invit-distribution-calculator",
        group="invest", also=["money"], order=62,
        name="REIT and InvIT payout tax calculator",
        title="REIT and InvIT payout tax calculator: taxable, exempt and new cost",
        desc="REIT and InvIT payout tax calculator: split a payout into interest, dividend, rent and repayment; what "
             "is taxed or exempt, the TDS and your new cost per unit.",
        blurb="Split a REIT or InvIT payout: the taxable part, the exempt part, TDS and your new cost per unit.",
        keywords=["reit tax", "invit tax", "reit distribution tax", "invit distribution taxable", "business trust unit holder",
                  "repayment of debt reit tax", "specified sum 92(2)(k)", "56(2)(xii)", "115ua", "10(23fd)", "reit tds",
                  "reit cost of acquisition"],
        h1="REIT and InvIT payouts: what is taxed and what is not",
        lede="A REIT or InvIT pays you in parts: interest, dividend, rent and repayment of debt. Each part keeps the nature it "
             "had in the trust, so some are taxed and some are not. Enter the parts from the trust’s statement and see the "
             "taxable and exempt amounts, the TDS, the extra tax and your new cost per unit.",
        form=form,
        script="t/reit-invit.js", data=dict(r=RULES),
        example={"int": "6000", "div": "2000", "spv": "no", "rent": "0", "oth": "0", "rep": "4000", "units": "1000",
                 "issue": "100", "prev": "20", "cost": "95", "inc": "1500000"},
        empty="Enter the parts of your payout from the trust’s statement.",
        out_title="Your payout, part by part",
        related=["expenses-against-interest-and-dividend-income", "long-term-holding-periods", "check-ais-and-form-26as"],
        next=[("dividend-tax-calculator", "Tax on dividends from companies"),
              ("capital-gain-type-finder", "Short-term or long-term gain when you sell"),
              ("business-trust-unit-cost-tracker", "Several years of repayments? Track your cost and the sale gain", "en")],  # round-78 business-trust-unit-cost-tracker
        assume="Each part keeps the nature it had in the trust (section 223(1) of the Income-tax Act, 2025). The taxable "
               "parts are income from other sources, taxed at your slab rate; the extra tax is your tax for the year with "
               "and without them, cess included. Worked for a resident, at 2026-27 rates.",
        sections=[
            ("Which part is taxed", ui.table(["Part of the payout", "In your hands", "TDS by the trust"], [
                ["Interest the trust got from its project companies", "Taxed at your slab rate", "Yes, 10%"],
                ["Dividend, where the company chose the lower tax rate (section 200)", "Taxed at your slab rate", "Yes, 10%"],
                ["Dividend, where it did not", "Exempt", "No"],
                ["Rent (REIT, property it owns directly)", "Taxed at your slab rate", "Yes, 10%"],
                ["Other income the trust has paid tax on", "Exempt", "No"],
                ["Repayment of debt or capital", "Not income, but it cuts your cost; taxed only once repayments pass the issue price", "None in the Act’s table"],
            ])),
            ("How it is worked out", ui.steps([
                ("Same nature", "Each part of the payout keeps the nature it had in the trust (section 223(1)). Schedule V, "
                 "Sl. 5, exempts it all except interest, rent and the dividend from a company that chose section 200."),
                ("The specified sum", "Repayments are taxed only once their total on a unit, since it was issued, is more "
                 "than its issue price: A − B − C in section 92(2)(k), where A is the repayments, B the issue price and C "
                 "what was taxed in earlier years."),
                ("Your cost", "The part of a repayment that is not taxed comes off your cost per unit (section 72(4)), so "
                 "your gain is larger when you sell."),
            ])),
            ("What to check", ui.bullets([
                "Use the split in the trust’s statement (Form 77, rule 145 of the Income-tax Rules, 2026) or in your AIS. The "
                "trust works out the split; this page only applies the rules to it.",
                "A repayment received in a year with no other repayment history is counted from the figures you enter. Ask "
                "the trust for the repayments per unit since issue if you do not have them.",
                "If repayments not taxed would take your cost below nil, this page shows nil; how the rest is treated is not "
                "settled on this site.",
                "A non-resident is taxed and has TDS at other rates; this page is for residents.",
                f"Selling the units: see the {ui.tool('capital-gain-type-finder', 'capital gain type finder')}.",
            ])),
        ],
        sources=[ACT, FA26, RULES26],
        verified=VERIFIED,
    )]
