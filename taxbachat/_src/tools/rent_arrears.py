"""Rent arrears calculator: arrears of rent, or unpaid rent recovered later, taxed as income from house property in the
tax year it is received, less a flat 30%, and the extra tax it brings in each regime (TB.tax.compute with and without it).
Script: static/t/rent-arrears.js. See _src/TOOLS.md.

Read on 2026-12-25 in the Gazette text of the Income-tax Act, 2025 (Gazette of India, 21 August 2025):
- section 23(1), Gazette page 48: "The amount of arrears of rent received by an assessee from a tenant, or the
  unrealised rent realised subsequently from a tenant, shall be deemed to be the income from house property in respect
  of the tax year in which such rent is received or realised";
- section 23(2), page 48: it is included under "Income from house property" "whether the assessee is the owner of the
  property or not in that tax year";
- section 23(3), page 48: "A sum equal to 30% of the arrears of rent or the unrealised rent referred to in sub-section
  (1) shall be allowed as deduction";
- section 21(4), page 47: rent which cannot be realised is left out of the actual rent, "subject to the rules";
  rule 21 of the Income-tax Rules, 2026 (G.S.R. 198(E), 20 March 2026) sets the conditions (bona fide tenancy, tenant
  vacated or steps taken to make him vacate, not in another property of the assessee, legal steps taken or futile);
- section 202(2), Gazette pages 227 to 228: the new regime's list of deductions not allowed does not name section 23,
  so the 30% comes off in both regimes.
The Finance Act, 2026 amends sections 21(5) and 22(2) (its sections 37 and 38), not section 23 or 21(4).
The 1961 Act's rule for tax years before 2026-27 (section 25A) is named, not quoted: the site's break
arrears-and-unrealised-rent gives the same pair (old 25A, new 23).
The 30% (section 23(3)) is a rule of the Act, not a Budget figure; it reaches the script as page data (RATES).
"""

from tools.rental import EFILE

VERIFIED = "2026-12-25"

RATES = dict(ded=0.3)   # section 23(3): "A sum equal to 30% ... shall be allowed as deduction"

ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 23, arrears of rent and unrealised rent received "
       "later (Gazette page 48), section 21(4), rent that cannot be realised (page 47), and section 202(2), the new regime "
       "(pages 227 to 228)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA26 = ("Finance Act, 2026 (Gazette of India, 30 March 2026), read for amendments to the Income-tax Act, 2025: it amends "
        "sections 21(5) and 22(2), not section 23", "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
RULES = ("Income-tax Rules, 2026, rule 21: when rent is unrealised, as notified on 20 March 2026 (PDF, e-filing portal)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")


def tools(ui):
    fld, seg, sel, fs = ui.fld, ui.seg, ui.sel, ui.fs
    years = [("2026-27", "2026-27"), ("2025-26", "2025-26"), ("2024-25", "2024-25"), ("2023-24", "2023-24")]
    form = (
        fs("The rent you got late",
           fld("arr", "Arrears of rent received", "Rent for an earlier period that the tenant paid you late, such as back rent after a rent rise", "1,20,000")
           + fld("unr", "Unpaid rent recovered", "Rent you left out of an earlier year’s income as lost, and have now got back", "0")
           + sel("year", "Tax year", years, "1 April to 31 March. Tax year 2026-27 is filed in 2027.", pick="2026-27")
           + seg("own", "Do you still own the property?", [("yes", "Yes"), ("no", "No")], "Sold or gifted it? The amount is still taxed in your hands."))
        + fs("Your other income",
             fld("salary", "Gross salary for the year", "", "12,00,000", p="salary")
             + fld("other", "Other income taxed at slab rates", "Interest, rent after its 30% deduction, business profit", "0")
             + fld("ded", "Deductions in the old regime", "80C, 80D and the rest (now sections 123 to 154); ignored in the new regime", "0"))
        + fs("About you",
             fld("age", "Your age on 31 March", "60 and 80 change the old regime", "40", p="age")
             + seg("res", "Where you live for tax", [("res", "Resident"), ("nr", "Non-resident")], p="res"))
    )
    rental = ui.tool("rental-income-tax-calculator", "rental income tax calculator")
    return [dict(
        slug="rent-arrears-calculator",
        group="money", also=["tax"], order=32,
        name="Rent arrears tax calculator",
        title="Rent arrears tax calculator (section 23, old 25A)",
        desc="Got old rent arrears or unpaid rent back from a tenant? See the 70% taxed after the flat 30% deduction and the "
             "extra tax in both regimes.",
        blurb="Got old rent arrears or unpaid rent back? See the part that is taxed after the flat 30% and the extra tax in each regime.",
        keywords=["rent arrears", "arrears of rent", "unrealised rent", "unpaid rent recovered", "back rent", "old rent received",
                  "25a", "section 23", "rent received late", "landlord arrears", "kiraya baqaya"],
        h1="Rent arrears tax calculator",
        lede="For landlords who get old rent late: arrears after a rent rise or a dispute, or unpaid rent you had written off and "
             "then recovered. Enter the amount and your other income to see what is taxed and the extra tax in each regime.",
        form=form,
        script="t/rent-arrears.js", data=dict(r=RATES),
        example={"arr": "120000", "unr": "60000", "year": "2026-27", "salary": "1500000"},
        empty="Enter the arrears or the unpaid rent you got to see the tax.",
        out_title="Tax on rent received late",
        related=["arrears-and-unrealised-rent"],
        next=[("rental-income-tax-calculator", "Tax on this year’s rent"), ("multiple-properties-tax-calculator", "Tax on more than one house")],
        assume="The amount is taxed in the tax year you get it, as income from house property, less a flat 30% (section 23). "
               "The extra tax is your tax with and without it, rebate, surcharge and cess included.",
        sections=[
            ("How it is worked out", ui.steps([
                ("The year", "Arrears of rent, or unpaid rent you recover later, are income of the tax year you get the money, "
                 "not the year the rent was for (section 23(1) of the Income-tax Act, 2025)."),
                ("A flat 30% off", "30% of the amount comes off, with no bills (section 23(3)). Nothing else comes off it: "
                 "not loan interest, not municipal tax. The other 70% is taxed."),
                ("Even after a sale", "It is taxed in your hands even if you no longer own the property that year (section 23(2))."),
                ("The extra tax", "Your tax for the year is worked out with and without the 70%, in each regime. The 30% "
                 "comes off in the new regime too: section 202(2) does not take it away."),
            ])),
            ("What to check", ui.bullets([
                "Unpaid rent is left out of the year it was due only if the conditions of rule 21 of the Income-tax Rules, 2026 "
                "are met: a genuine tenancy, the tenant has left or steps were taken to make them leave, and legal steps were "
                "taken or would be futile. If it was not left out then, do not count it again now.",
                "For a tax year before 2026-27, the same rule was in section 25A of the Income-tax Act, 1961.",
                f"Rent for this year that is paid on time is not arrears: use the {rental}.",
                "Show the amount in Schedule HP of your return, and keep the tenant’s payment records and any court or settlement papers.",
            ])),
            ("Questions", ui.faq([
                ("Is the 30% deduction allowed in the new regime?", "Yes. Section 202(2) takes away some house property "
                 "deductions in the new regime, but not section 23(3)."),
                ("I sold the flat last year. Is the arrears still taxed?", "Yes, in the year you get it (section 23(2))."),
                ("Is my data sent anywhere?", "No. The sums run in your browser; nothing is uploaded."),
            ])),
        ],
        sources=[ACT, FA26, RULES, EFILE],
        verified=VERIFIED,
    )]
