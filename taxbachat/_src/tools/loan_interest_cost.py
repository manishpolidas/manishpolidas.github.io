"""Home loan interest in the cost of a flat being sold (round 79, English only). Which interest is barred from the cost because it
was claimed as a deduction, which was not claimed, and the cost without any of it. Nothing here is worked out as tax: the
property capital gains calculator does that. Script: static/t/loan-interest-cost.js. Tests: tests/loan_interest_cost.json.

Read on 27 December 2026 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - Section 72(3) (page 117): "the following amounts shall not be allowed as a deduction:-- (a) the interest claimed as deduction
    under section 22(1)(b) or under Chapter VIII; (b) any sum paid as securities transaction tax".
  - Section 90(2) (page 134): the cost of improvement "does not include any expenditure which is deductible in computing the income
    chargeable under the head Income from house property". The word is deductible, not claimed.
  - Section 22(1)(b), (c) and 22(2) (pages 47 to 48): the interest, five instalments for the earlier period, and the limits.
  - Section 202(2)(a)(v) (page 227): no section 22(1)(b) deduction for a lived-in home in the new regime.
  The Finance Act, 2026 does not amend sections 72 or 90 (searched in the local copy); section 38 extends 22(2) to 22(1)(c).
Not settled by the text, hedged on the page: (a) whether interest that was not claimed is part of the cost of acquisition at all
(the Act does not say); (b) interest claimed under section 24(b) of the 1961 Act, and instalments under 22(1)(c), which 72(3)(a)
does not name (both treated as barred); (c) years before 2014-15, when the limit was lower (all unclaimed interest is put in the
could-have-been-claimed group)."""
from tools.property import S_FA

VERIFIED = "2026-12-27"
SLUG = "loan-interest-double-claim-checker"
ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 72(3), what cannot be deducted from a gain (Gazette page "
       "117); section 90(2), cost of improvement (page 134); section 22, home loan interest (pages 47 to 48); section 202(2), the "
       "new regime (page 227)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")


def tools(ui):
    fld, sel, seg, tool = ui.fld, ui.sel, ui.seg, ui.tool
    last = int(ui.TAX_YEAR[:4])
    years = [(str(y), f"{y}-{(y + 1) % 100:02d}") for y in range(last, 2013, -1)] + [("0", "Before 2014-15")]
    form = (
        ui.rep("iy", "Loan interest, year by year",
               sel("iyy_{i}", "Tax year", years, pick=str(last))
               + fld("iyp_{i}", "Interest for the year", "From the lender’s interest certificate. Not the principal", "3,00,000")
               + fld("iyc_{i}", "Interest you claimed", "What your return took off, under house property or as an extra home loan deduction", "0")
               + sel("iyr_{i}", "Regime that year", [("new", "New regime"), ("old", "Old regime")], pick="new")
               + sel("iyu_{i}", "The home that year", [("self", "I lived in it, or it was vacant"), ("let", "It was let out"),
                                                       ("uc", "It was not ready yet")], pick="self"),
               label="Year", add="Add another year", least=1, most=30,
               note="Joint loan? Enter only your share. For earlier interest claimed in instalments, enter it as claimed in the year you claimed it.")
        + ui.fs("The cost you plan to use",
                fld("pcost", "Your total cost", "Price, stamp duty, registration and anything else you added", "60,00,000")
                + fld("inc", "Loan interest included in that cost", "Zero if you have not added any")
                + fld("stt", "Securities transaction tax included in it", "Only for listed shares or units. A flat has none")))
    return [dict(
        slug=SLUG, group="invest", also=["money"], order=32, who=["home", "landlord", "inv"],
        name="Loan interest double-claim checker",
        title=f"Add home loan interest to your flat’s cost? FY {ui.TAX_YEAR}",
        desc=f"Selling a flat in FY {ui.TAX_YEAR}? See which home loan interest can’t be added to its cost because you already claimed it, and "
             "what is still open.",
        blurb="Selling a flat bought on a loan? Take out the interest you already claimed, and see what is left to argue for.",
        keywords=["home loan interest cost of acquisition", "add interest to cost of flat", "section 72(3)", "section 48 interest",
                  "double deduction home loan interest", "24(b)", "interest capital gains", "stt capital gains cost", "unclaimed interest"],
        h1="Can I add home loan interest to my flat’s cost when selling?",
        lede="Not the interest you already claimed as a deduction. Enter the interest for each year and what you claimed. You see "
             "the part that is barred, the part you never claimed, and your cost without any of it. Nothing leaves your browser.",
        form=form, script="t/loan-interest-cost.js", scripts=["t/cii.js", "t/prop-lib.js"], layout="stack",
        example={"iyy_1": "2023", "iyp_1": "320000", "iyc_1": "200000", "iyr_1": "old", "iyu_1": "self",
                 "iyy_2": "2024", "iyp_2": "300000", "iyc_2": "0", "iyr_2": "new", "iyu_2": "self",
                 "iyy_3": "2025", "iyp_3": "280000", "iyc_3": "280000", "iyr_3": "new", "iyu_3": "let",
                 "pcost": "6900000", "inc": "900000"},
        empty="Enter the interest for at least one year.",
        out_title="What can go into your cost",
        assume="For an individual selling on or after 1 April 2026 a home held as an investment or to live in, not as stock in a "
               "business. Interest claimed in years before that, under the 1961 Act, is treated as barred too. Information, not advice.",
        next=[("property-capital-gains-calculator", "Work out the gain with this cost"),
              ("home-loan-2-lakh-eligibility", "Which yearly interest limit applied to you?", "en"),
              ("future-sale-proof-file", "Keep the cost and its proofs in one file", "en"),
              ("home-loan-certificate-reader", "Split the lender’s certificate between borrowers", "en")],
        sections=[
            ("The three groups", ui.table(["Interest", "In the cost?", "Why"], [
                ["Claimed as a deduction", "No", "Section 72(3)(a) bars it, so the same rupee is not used twice"],
                ["Could have been claimed, but was not", "Weak case", "Not barred by those words, but section 90(2) keeps any “deductible” "
                 "house property expense out of the cost of improvement"],
                ["No deduction was allowed", "Open question", "For example a home you live in under the new regime, or interest above the "
                 "yearly limit. The Act does not say that it is part of the cost"]])),
            ("Is unclaimed interest part of the cost?", "<p>This is not settled by the Act. Section 72(3) says which interest is left out. It "
             "does not say that all other interest is let in. Interest up to the day you got the home is usually the easier part to argue, "
             "because it is closer to the cost of buying. Later interest looks more like the cost of keeping a loan. If the amount is large, "
             "ask a chartered accountant before you add it, and keep the working.</p>"),
            ("Papers to keep", ui.bullets([
                "The lender’s interest certificate for every year of the loan.",
                "Your returns and computations, showing what you claimed and what you did not.",
                "The regime you used each year.",
                "The loan sanction letter and disbursement statement, showing the money went into this home.",
                "The possession letter or completion certificate, to split interest before and after that day."])),
            ("Questions", ui.faq([
                ("I claimed interest, but the loss gave me no benefit. Can I add it?", "The section speaks of interest “claimed”, not of tax "
                 "saved. This page treats it as barred."),
                ("Can I add the principal I repaid?", "The price you paid is already in your cost, whether from savings or a loan. Adding the "
                 "principal again would count it twice."),
                ("Can I still claim a year I missed?", "Perhaps, if the time for a revised return is still open. See the "
                 + tool("return-routes-2026-27", "return routes checker") + "."),
                ("What about securities transaction tax?", "It can never be deducted from a capital gain (section 72(3)(b)). It applies to "
                 "listed shares and units, not to a flat."),
            ])),
        ],
        sources=[ACT, S_FA], verified=VERIFIED)]
