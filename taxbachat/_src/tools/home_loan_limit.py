"""Rs 2,00,000 or Rs 30,000: which home loan interest limit applies (round 77, English only). Loan by loan: purpose, five-year
completion, lender certificate, refinance; then one combined cap for up to two self-occupied homes. What the loan saves in
tax is home-loan-tax-calculator. Script: static/t/home-loan-limit.js. Tests: tests/home_loan_limit.json. CSS prefix: hl-.

Read on 27 December 2026 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - Section 21(6), (7) (page 47): nil value for a house the owner occupies "or cannot actually occupy it due to any reason";
    "only in respect of two of such houses"; not if let at any time in the year.
  - Section 22(1)(b), (c) (page 47): interest on capital borrowed to acquire, construct, repair, renew or reconstruct;
    interest of the period before the tax year of acquisition or construction in five equal instalments.
  - Section 22(2) (pages 47 to 48): "the aggregate amount of deduction ... shall not exceed (a) Rs 200000, subject to":
    "acquired or constructed with borrowed capital and such acquisition or construction is completed within five years from
    the end of tax year in which capital was borrowed", and "the assessee furnishes a certificate from the person to whom
    interest is payable"; "(b) Rs 30000 in any other case".
  - Section 22(4) (page 48): the certificate gives the interest, and "the interest payable on any new loan" taken to repay.
  - Section 22(5) (page 48): the aggregate for all such properties "shall not exceed Rs 200000".
  - Section 202(2)(a)(v) (page 227): no section 22(1)(b) deduction for such a home in the new regime.
  Finance Act 2026 (egazette 271439), section 38: section 22(2) now covers "sub-section (1)(b) and (c)".
Not settled by the text, hedged on the page: (a) a loan drawn in parts (the first drawdown is used); (b) a refinanced loan
(the first loan's date is used); (c) several loans at the lower limit sharing one Rs 30,000; (d) what proves completion;
(e) section 202 names 22(1)(b) only, not the five-part interest."""

SLUG = "home-loan-2-lakh-eligibility"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025: section 21(6) and (7), homes you live in (Gazette page 47); section 22(1), (2), (4) and (5), interest "
       "and its limits (pages 47 to 48); section 202(2), the new regime (page 227)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA26 = ("Finance Act, 2026: section 38, the limit also covers interest from before completion",
        "https://egazette.gov.in/WriteReadData/2026/271439.pdf")

CSS = ".hl-l{margin:6px 0 0;padding-inline-start:20px}.hl-l li{margin:4px 0}"


def tools(ui):
    fs, seg, fld, sel = ui.fs, ui.seg, ui.fld, ui.sel
    y0 = int(ui.TAX_YEAR[:4])
    row = (sel("lnh_{i}", "Which home", [("a", "Home 1, not let out"), ("b", "Home 2, not let out"), ("let", "A home I let out")], pick="a")
           + sel("lnp_{i}", "What the loan was for", [("buy", "Buying the home"), ("build", "Building it"),
                                                      ("fix", "Repairs, renovation or rebuilding")], pick="buy")
           + ui.date("lnb_{i}", "Date you borrowed", "The first payout by the lender. If you moved the loan, the first loan’s date")
           + ui.date("lnc_{i}", "Date bought or completed", "Or the date you expect. Blank if you don’t know yet. Not needed for repairs")
           + sel("lnq_{i}", "Interest certificate from the lender?", [("yes", "Yes, or I can get it"), ("no", "No")], pick="yes")
           + sel("lnr_{i}", "Moved to another lender?", [("no", "No"), ("yes", "Yes, a new loan repaid the old one")], pick="no")
           + fld("lni_{i}", "Interest for this tax year", "Your share only, if the loan is joint", "2,40,000")
           + fld("lnx_{i}", "Interest from before completion", "The total up to 31 March before the year it was completed; your share", "0"))
    form = (fs("You", seg("regime", "Your regime", [("old", "Old"), ("new", "New")],
                          "The limit matters only in the old regime", p="regime"))
            + ui.rep("ln", "Your loans", row, label="Loan", add="Add another loan", most=8, least=1,
                     note="One entry for each loan. Enter a top-up for repairs as its own loan."))
    return [dict(
        slug=SLUG,
        group="money", also=["salary"], order=36, who=["home", "salaried"],
        name="Home loan interest: ₹2 lakh or ₹30,000 limit?",
        title=f"Home loan interest limit: ₹2 lakh or ₹30,000? FY {ui.TAX_YEAR}",
        blurb="Which limit your home loan interest gets, why, and the date the home must be finished by to keep the higher one.",
        keywords=["2 lakh interest limit", "30000 limit home loan", "section 24b five years", "home loan completion 5 years",
                  "home renovation loan interest", "two self occupied houses interest", "home loan interest certificate",
                  "under construction delay tax", "balance transfer home loan tax"],
        h1="Will I get the ₹2,00,000 interest limit or only ₹30,000?",
        desc=f"Check if your home loan interest gets the ₹2 lakh limit or only ₹30,000 in FY {ui.TAX_YEAR}: loan purpose, the "
             "five-year completion date and two homes together.",
        lede="For a home you don’t let out, the limit depends on what you borrowed for, when the home was finished and the "
             "lender’s certificate. Enter each loan to see its limit, the reason and the date to finish by. Nothing leaves "
             "your browser.",
        form=form, script="t/home-loan-limit.js", css=CSS, layout="stack",
        example={"regime": "old", "lnh_1": "a", "lnp_1": "build", "lnb_1": f"{y0 - 5}-06-10", "lnc_1": f"{y0}-12-15", "lnq_1": "yes",
                 "lnr_1": "no", "lni_1": "180000", "lnx_1": "500000"},
        empty="Enter what you borrowed for, the date and this year’s interest.",
        out_title="Your interest limit, tax year " + ui.TAX_YEAR,
        next=[("home-loan-tax-calculator", "What the loan saves you in tax"),
              ("home-loan-certificate-reader", "Got the certificate? See what to claim where", "en"),  # round-100
              ("multiple-properties-tax-calculator", "Tax on more than one home"),
              ("loan-interest-double-claim-checker", "Selling the home? Which interest can’t go into its cost", "en"),  # round-79 loan-interest-double-claim-checker
              ("builder-delay-interest-calculator", "Builder late? The interest due to you", "en"),  # round-86 builder-delay-interest-calculator
              ("old-vs-new", "Old regime or new?")],
        related=["two-self-occupied-homes"],
        assume=f"Tax year {ui.TAX_YEAR}. Each person has their own limit, so enter only your share of a joint loan. You own "
               "the home, and no more than two homes are treated as lived in. Extra deductions for older first-home loans are "
               "left out.",
        sections=[
            ("The tests for the higher limit", ui.steps([
                ("You borrowed to buy or build", "A loan for repairs, renewal or rebuilding gets the ₹30,000 limit."),
                ("It was finished in time", "Within five years from the end of the tax year in which you borrowed. Borrowed in June "
                 "2021? That year ended on 31 March 2022, so the last day is 31 March 2027."),
                ("You have the certificate", "From whoever you pay the interest to, showing the interest for the year. If a new loan "
                 "repaid the old one, it must show the interest on the new loan too."),
            ]) + "<p>Miss any one and the limit is ₹30,000 (section 22(2), old section 24(b)).</p>"),
            ("Two homes, one limit", "<p>You can treat up to two homes as lived in, but ₹2,00,000 is the most for both together. Loans at "
             "the lower limit add at most ₹30,000, inside that same total. The Act caps the combined amount, so this page gives "
             "several such loans one ₹30,000 between them.</p>"),
            ("Interest from before completion", "<p>It comes off in five equal parts, starting with the year the home is bought or "
             "completed. The Finance Act, 2026 put these parts inside the same limit.</p>"),
            ("Where the Act leaves a gap", ui.bullets([
                "It does not say which date counts when a loan is paid out in parts. This page uses the first payout, the "
                "careful choice.",
                "It does not say which date counts after a move to another lender. This page uses the first loan’s date.",
                "It does not say what proves completion. Keep the completion or occupancy certificate and the possession letter.",
            ])),
            ("Questions", ui.faq([
                ("The builder is late. Is it my fault?", "The Act makes no exception for a builder’s delay. If the last day passes, the "
                 "limit for that loan is ₹30,000."),
                ("Does the limit apply to a home I let out?", "No. This limit is only for a home with nil value because you live in it or "
                 "can’t. See the " + ui.tool("rental-income-tax-calculator", "rental income calculator") + "."),
                ("I borrowed from family. Can I get ₹2,00,000?", "The Act asks for a certificate from the person you pay interest to. It "
                 "does not say that must be a bank."),
                ("Is anything I type saved?", "Only in this browser, so the page remembers your figures; Start again clears them."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any lender.",
        sources=[ACT, FA26], verified=VERIFIED,
    )]
