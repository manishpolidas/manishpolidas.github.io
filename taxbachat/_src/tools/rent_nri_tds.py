"""TDS on rent paid to an NRI landlord (round 71, English only). Enter the rent, how often you pay it and the
landlord's details; see the TDS on each payment, the rent in hand, the year's total, what a lower deduction certificate
would change and the tenant's deadlines.
Script: static/t/rent-nri-tds.js (TB.calc["rent-to-nri-landlord-tds-calculator"]). Tests: tests/rent_nri_tds.json.
CSS prefix: rn-. The rate, surcharge lines, no-PAN floor and the house property deduction are read from TB.tax.NR_TDS
(static/tax.js, round-71 block, which quotes the Finance Act and the Act); cess from TB.tax.L.cess.

Read on 2026-12-27 from the Gazette text of the Income-tax Act, 2025 (Gazette of India, 21 August 2025), local copy:
  - section 393(2), Table Sl. No. 17, Gazette page 407 (old 195): "Any interest (not being interest referred to
    against serial numbers 2, 3, 4 and 5) or any other sum chargeable under the provisions of this Act, not being
    income chargeable under the head "Salaries"", paid to "Any non-resident (not being a company) or a foreign
    company", by "Any person", at "Rates in force". No threshold in the row.
  - section 395(1), Gazette page 419 (old 197): the payee "may make an application before the Assessing Officer for
    deduction of income-tax at a lower rate or no deduction"; (c) the payer "shall deduct the tax at the rate specified
    in such certificate". Finance Act, 2026, section 86 substitutes (c) (adding certificates under a new (6) issued on
    electronic verification); the duty to deduct at the certificate rate is unchanged.
  - section 397(1)(a), Gazette page 420 (old 203A): "Every person deducting or collecting tax shall apply for allotment
    of a tax deduction and collection account number". Finance Act, 2026, section 87 (from 1 October 2026) excuses a
    resident individual or HUF only for "the transfer of any immovable property under section 393(2) [Table: Sl. No.
    17]": not for rent, so a tenant needs a TAN.
  - section 397(2)(b)(i), Gazette page 420 (old 206AA): without a PAN, "the higher of" the rate in the Act, "the rate or
    rates in force" or "20% in any other case".
  - section 22(1)(a), Gazette page 47 (old 24(a)): "30% of the annual value" (used only for the landlord's estimate).
Finance Act, 2026 (Gazette, 30 March 2026, egazette 2026/271439), First Schedule, Part II: item 1(b)(i)(O), non-resident
Indian, "on the whole of the other income 30%"; surcharge Table Sl. No. 1 and 2 (10%, 15%, 25%, 37%; 25% the top for
income under section 202); section 2 Table Sl. No. 1 links 393(2) Sl. No. 17 to Part II.
Income-tax Rules, 2026 (rules2026.txt): rule 216(1)(b), TAN in Form 135; rule 218(2), deposit "on or before 30th April"
for March, else "seven days from the end of the month"; rule 219, quarterly statement in Form 144 for a non-resident
deductee, due 31 July, 31 October, 31 January, 31 May; rule 219(5), the challan-cum-statement Form 141 covers only
393(1) items (not this one); rule 215, certificate in Form 131 "Within fifteen days from the due date for furnishing
statement"; rule 213, Form 128 for a lower deduction certificate; rule 217, the no-PAN relief for non-residents covers
interest, royalty, fees for technical services, dividend and capital asset transfers, not rent; rule 220, Form 145
(Part A up to ₹5 lakh in the year, Part B with an order, Part C with Form 146) for a payment to a non-resident.
Not sourced, so hedged on the page: whether a certificate's rate already includes surcharge and cess (the page applies
it as given); whether paying into the landlord's NRO account needs Form 145 (banks differ); tax treaties (not applied);
the landlord's own tax is a rough estimate (new or old regime, interest on a loan for the house, no loss set-off)."""
from tools.nri_tax import R26

VERIFIED = "2026-12-27"
SLUG = "rent-to-nri-landlord-tds-calculator"
ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 393(2) Table Sl. No. 17, payments to a "
       "non-resident (Gazette page 407); section 395(1), lower deduction certificate (page 419); section 397(1)(a) and "
       "(2)(b), TAN and no PAN (page 420); section 22(1)(a), house property deduction (page 47)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026 (Gazette, 30 March 2026): First Schedule, Part II, item 1(b)(i)(O) (30% on other income of a "
      "non-resident Indian) and its surcharge Table; sections 86 and 87 (amending sections 395 and 397)",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
RULES = ("Income-tax Rules, 2026: rules 213 (Form 128), 215 (Form 131), 216 (TAN, Form 135), 217, 218 (deposit), "
         "219 (Form 144 statement) and 220 (Form 145)", R26)

# Rule 220(1)(a): Form 145 Part A while the payments in the year do not exceed this sum (Rules, not a Budget figure).
DATA = {"f145": 500000}

CSS = (".rn-n{margin:6px 0 0;padding-inline-start:20px}.rn-d{margin:6px 0 0;padding-inline-start:20px}")


def tools(ui):
    fld, seg, chk = ui.fld, ui.seg, ui.chk
    form = (
        ui.fs("The rent",
              fld("rent", "Rent for each payment", "What the lease says, before any TDS", "50,000")
              + seg("freq", "You pay it", [("m", "Every month"), ("q", "Every quarter"), ("y", "Once a year")])
              + fld("n", "Payments this tax year", "Blank: a full year (12 monthly, 4 quarterly or 1)", "12")
              + ui.date("pd", "Date of one payment", "Optional: for that payment's deposit and statement dates"))
        + ui.fs("The landlord",
                seg("reg", "Landlord’s tax regime", [("new", "New (the default)"), ("old", "Old")],
                    "Changes the surcharge only above ₹2 crore of rent a year")
                + chk("nopan", "The landlord has not given a PAN")
                + chk("cert", "The landlord has a lower deduction certificate naming you")
                + fld("crate", "Rate on the certificate, %", "As written on the certificate", "5", dec=True)
                + seg("acct", "You pay into", [("nro", "An account in India (NRO)"), ("abroad", "An account abroad")]))
        + ui.opt("The landlord’s own tax (an estimate)",
                 fld("mtax", "Municipal tax the landlord pays this year", "Property tax on this house")
                 + fld("hint", "Interest on a loan for this house", "This year's interest the landlord pays")
                 + fld("oinc", "Landlord’s other Indian income", "NRO interest, other rent and the like"))
    )
    t = dict(
        slug=SLUG, group="nri", also=["money", "family"], order=41, who=["nri", "tenant", "landlord"],
        name="TDS on rent paid to an NRI landlord",
        title="TDS on rent paid to an NRI landlord: rate, net rent and deadlines",
        blurb="Paying rent to an NRI? See the TDS on each payment at the non-resident rate, the rent in hand, the "
              "year's total and your TAN and deposit dates.",
        desc="TDS on rent paid to an NRI landlord in 2026-27: the non-resident rate on each payment, net rent, "
             "year's total, lower deduction certificate and deadlines.",
        keywords=["tds on rent to nri", "nri landlord tds", "section 195 rent", "393(2) rent", "rent paid to nri",
                  "nri landlord 31.2%", "form 27q rent", "form 144", "tan for rent to nri", "form 128 nri landlord",
                  "lower tds certificate landlord"],
        h1="TDS on rent paid to an NRI landlord",
        lede="When your landlord is a non-resident, the 2% rent TDS for resident landlords does not apply. You deduct "
             "at the non-resident rate from every payment, whatever the amount. Enter the rent and see the TDS, the rent "
             "in hand and your deadlines.",
        form=form, script="t/rent-nri-tds.js", css=CSS, layout="stack", data=DATA,
        example={"rent": "50000", "freq": "m"},
        empty="Enter the rent for each payment to see the TDS.",
        out_title="TDS on your rent",
        assume="Assumes the landlord is an individual (or HUF) who is non-resident for the tax year, and one landlord: "
               "with joint owners, work out each owner's share separately. Surcharge is worked out on the year's rent "
               "from you. No tax treaty is applied.",
        small="Information, not advice. If the rent is large or the landlord's status is unclear, ask a chartered "
              "accountant.",
        sections=[
            ("How it works", ui.steps([
                ("Check the landlord's status", "If the landlord is non-resident for tax in the year, you deduct under "
                 "section 393(2), Table Sl. No. 17 of the Income-tax Act, 2025 (old 195), not at the 2% for resident "
                 "landlords. There is no threshold: every payment."),
                ("Apply the rate in force", "The Finance Act, 2026 sets 30% on such income of a non-resident individual, "
                 "plus surcharge if the year's rent passes ₹50 lakh, plus 4% cess: 31.2% in most cases."),
                ("Get a TAN", "Section 397(1)(a) (old 203A): anyone who deducts needs a tax deduction account number "
                 "(Form 135). The PAN-only route from 1 October 2026 is for buying property from an NRI, not for rent."),
                ("Deposit, report, certify", "Deposit by the 7th of the next month (30 April for March), file the "
                 "quarterly statement in Form 144 (old 27Q) and give the landlord Form 131 (old 16A)."),
            ])),
            ("Lower deduction certificate", ui.bullets([
                "The landlord's real tax is usually much less than 31.2% of the rent: 30% of the rent goes as the "
                "standard deduction (section 22, old 24), and the new regime's slabs apply to the rest.",
                "The landlord can apply in Form 128 (section 395, old 197). The certificate names the payer and the "
                "rate; you then deduct at that rate until it expires.",
                "Without one, the extra comes back to the landlord as a refund after the return is filed.",
            ])),
            ("Questions", ui.faq([
                ("The landlord has no PAN. What rate?", "Section 397(2) (old 206AA) asks for the higher of the rate in "
                 "force or 20%. The rate in force (30% plus cess) is already higher, so the TDS is the same; the landlord "
                 "will struggle to claim the credit without a PAN."),
                ("Can I use Form 141 like for property?", "No. The challan-cum-statement in Form 141 covers only the "
                 "resident items listed in rule 219(5). Rent to a non-resident goes in Form 144 with your TAN."),
                ("Rent goes into the landlord's NRO account. Do I need Form 145?", "Rule 220 asks for Form 145 for a "
                 "payment to a non-resident; banks differ on whether a credit to an NRO account counts. Ask your bank."),
                ("Does a tax treaty cut the rate?", "This page applies no treaty. Treaties usually let India tax rent "
                 "from property in India; check the treaty with a chartered accountant before you deduct less."),
            ])),
        ],
        related=["lower-tds-when-an-nri-sells-property"],
        next=[("tds-rate-finder", "TDS rates on other payments"),
              ("nri-sportsperson-entertainer-tax", "Foreign artist or athlete paid in India? The tax", "en"),  # round-79 nri-sportsperson-entertainer-tax
              ("nri-property-tds-calculator", "Buying the house from the NRI instead?"),
              ("lower-tds-certificate-calculator", "Is a lower TDS certificate worth it?", "en")],
        sources=[ACT, FA, RULES], verified=VERIFIED,
    )
    return [t]
