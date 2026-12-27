"""Joint development agreement calculator (round 70, English only): an individual or HUF lets a builder develop a
project on their land or building for flats (a share in the project), with or without some cash. Enter the land's
cost, the agreement and the completion certificate, the stamp duty value of your share and the cash; see the year the
gain is taxed, the deemed sale price, the gain and tax, the builder's TDS on the cash and the cost of your flats for a
later sale. A share sold before the certificate is flagged. Script: static/t/jda-gain.js; the gain and tax come from
the property capital gains calculator (t/prop-sale.js, TB.calc["property-capital-gains-calculator"]), loaded here.
Tests: tests/jda_gain.json. CSS: none of its own.

Read on 2026-12-27 in the local Gazette text of the Income-tax Act, 2025 (Gazette of India, 21 August 2025); the
Finance Act, 2026 (Gazette of India, 30 March 2026) amends none of section 67(14) to (16), section 73(1) Table
serial 20 or section 393(1) Table serial 3(ii) (checked in the local copy):
  - section 67(14), Gazette page 108 (old 45(5A)): where the gain arises to "an individual or a Hindu undivided family"
    from the transfer of land or building under a specified agreement, "(a) such capital gains shall be chargeable to
    income-tax for the tax year in which the certificate of completion for the whole or part of the project is issued
    by the competent authority; and (b) ... the stamp duty value, on the date of issue of the said certificate, of the
    share of such person ... in the project, as increased by any consideration received in cash or by a cheque or draft
    or by any other mode shall be deemed to be the full value of the consideration".
  - section 67(15)(b), page 108: "specified agreement" means "a registered agreement in which a person owning land or
    building, or both, agrees to allow another person to develop a real estate project ... in consideration of a share,
    being land or building or both, in such project, whether with or without payment of part of the consideration in
    cash".
  - section 67(16), page 108: sub-section (14) "shall not apply, if the person transfers his share in the project on or
    before the date of issue of the certificate of completion"; the gain is then income of the tax year of that
    transfer, with the normal full value of consideration.
  - section 73(1) Table serial 20, page 122 (old 49(7)): the cost of the "share in the project, in the form of land or
    building, or both, as under section 67(14)" is "The amount deemed full value of consideration under section 67(14)".
  - section 393(1) Table serial 3(ii), page 399 (old 194-IC): "Any consideration, not being consideration in kind, under
    the agreement referred to in section 67(14)", "Any person", "Rate: 10%", "Threshold limit: Nil".
Not in the Act text read: whether the holding period runs to the agreement or to the certificate (the gain's year is
the certificate's; the page counts the holding to the certificate, as the property calculator does, and warns when
the land was held 24 months or less at the agreement); which year's return claims TDS deducted years before the
certificate. Both are hedged on the page."""
import config as C

VERIFIED = "2026-12-27"
SLUG = "joint-development-agreement-calculator"
ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 67(14) to (16), capital gains under a specified "
       "agreement (old 45(5A), Gazette page 108); section 73(1), Table serial 20, cost of the share in the project "
       "(old 49(7), page 122); section 393(1), Table serial 3(ii), TDS on cash under the agreement (old 194-IC, page 399)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
PORTAL = ("Income-tax e-filing portal: income tax returns",
          "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/income-tax-returns")


def tools(ui):
    fld, seg, date = ui.fld, ui.seg, ui.date
    form = (
        ui.fs("You and the land",
              seg("who", "Who owns the land", [("ind", "An individual or HUF"), ("other", "A firm, LLP or company")],
                  "The completion-certificate timing is only for individuals and HUFs")
              + date("pdate", "Date you bought the land", "Of the registered deed")
              + fld("pcost", "What you paid for it", "The price plus stamp duty, registration and brokerage", "40,00,000")
              + ui.opt("Bought before 1 April 2001",
                       fld("fmv01", "Fair market value on 1 April 2001", "From a registered valuer")
                       + fld("stamp01", "Stamp duty value on 1 April 2001", "The 2001 value can’t be more than this"),
                       "Optional"))
        + ui.fs("The agreement and the project",
                date("adate", "Date the agreement was registered", "The joint development agreement with the builder")
                + seg("early", "Did you sell your share before the completion certificate?",
                      [("no", "No, I still hold it"), ("yes", "Yes, I sold it")],
                      "A sale on or before the certificate date takes you out of this rule")
                + date("cdate", "Date of the completion certificate", "From the authority that approves building plans. "
                       "Blank if not issued yet")
                + fld("sdv", "Stamp duty value of your share on that date", "Your flats or built-up area, at the circle "
                      "rate on the certificate date", "1,20,00,000")
                + fld("cash", "Money the builder paid you under the agreement", "Cash, cheque or transfer. Not the flats", "10,00,000")
                + fld("tcost", "Your legal and other costs of the deal", "Optional"))
        + ui.fs("Your other income",
                seg("res", "Where you live for tax", [("res", "Resident"), ("nr", "Non-resident")])
                + seg("regime", "Regime", [("new", "New"), ("old", "Old")])
                + fld("salary", "Salary a year", "Gross, before the standard deduction. Blank if none")
                + fld("other", "Other income at slab rates", "Interest, rent after the 30% deduction, business profit"))
    )
    t = dict(
        slug=SLUG, group="invest", also=["money"], order=72,
        who=["home", "landlord", "inv"],
        name="Joint development agreement calculator",
        title="Joint development agreement: capital gains tax on land given to a builder",
        h1="Joint development agreement calculator",
        blurb="Land given to a builder for flats: the year the gain is taxed, the deemed sale price, your tax, the "
              "builder’s TDS on the cash and your flats’ cost.",
        keywords=["joint development agreement", "jda", "45(5a)", "67(14)", "land to builder for flats",
                  "collaboration agreement tax", "development agreement capital gains", "194ic", "completion certificate",
                  "builder flats in exchange for land"],
        desc=f"FY {C.TAX_YEAR} joint development agreement calculator: land given to a builder for flats, the gain taxed "
             "in the completion certificate year, tax and TDS.",
        lede="Gave your land to a builder for a share of the flats? For an individual or HUF the gain is taxed in the "
             "year the completion certificate is issued, on the stamp duty value of your share plus any cash. Enter "
             "the land, the agreement and the certificate to see the gain, the tax, the builder’s TDS on the cash and "
             "the cost of your flats when you sell them later.",
        form=form,
        script="t/jda-gain.js",
        scripts=["t/cii.js", "t/prop-lib.js", "t/prop-sale.js"],
        layout="stack",
        example={"who": "ind", "pdate": "2008-06-10", "pcost": "4000000", "adate": "2022-05-20", "early": "no",
                 "cdate": "2026-11-30", "sdv": "12000000", "cash": "1000000", "res": "res", "regime": "new",
                 "salary": "1500000"},
        empty="Enter the land’s cost, the agreement date and the value of your share to see the tax.",
        out_title="Your joint development agreement, worked out",
        assume="For land or a building held as an investment, not as stock in trade, given to a builder under a "
               "registered agreement for a share of the project. The gain and tax are the property capital gains "
               "calculator’s, with the stamp duty value of your share on the certificate date plus the cash as the sale "
               "price. Tax is for tax year 2026-27 at this year’s rates, with cess; no exemption is applied.",
        small="Information, not advice. For a large project, several certificates or a disputed value, talk to a "
              "chartered accountant.",
        sections=[
            ("How it works", ui.steps([
                ("The rule", "Section 67(14) of the Income-tax Act, 2025 (old 45(5A)): an individual or HUF who lets a "
                             "builder develop a project on their land under a registered agreement, for a share of the "
                             "project, is taxed in the tax year the completion certificate for the whole or part of the "
                             "project is issued, not the year of signing."),
                ("The sale price", "The stamp duty value of your share in the project on the certificate date, plus "
                                   "any money received under the agreement. Your cost of the land comes off as usual, "
                                   "with the 1 April 2001 value and the indexation choice where they apply."),
                ("The builder’s TDS", "The builder deducts 10% from the money it pays you under the agreement, with no "
                                      "threshold, but not on the flats (section 393(1), Table serial 3(ii), old "
                                      "194-IC). Check it in your AIS and claim it in your return."),
                ("Your flats’ cost", "When you later sell the flats, their cost is the same deemed sale price "
                                     "(section 73(1), Table serial 20, old 49(7)), so the value isn’t taxed twice."),
            ])),
            ("If you sell your share early", ui.bullets([
                "Sell your share in the project on or before the date of the completion certificate and section 67(14) "
                "doesn’t apply (section 67(16)): the gain is taxed in the year you sell, on the normal sale price.",
                "Use the " + ui.tool("property-capital-gains-calculator", "property capital gains calculator") + " for that "
                "sale, with the land’s cost and the price you got.",
            ])),
            ("Questions", ui.faq([
                ("The certificate isn’t issued yet. Do I pay anything now?", "Not on the gain: it is taxed in the year "
                 "of the certificate. The builder still deducts TDS from any cash it pays you now. The calculator shows "
                 "an estimate at this year’s rates; the rates in the certificate year may differ."),
                ("Is the gain long-term?", "For land and buildings the line is 24 months. The calculator counts to the "
                 "certificate date, as the property calculator does. If you had held the land 24 months or less when "
                 "you signed, ask a chartered accountant which date counts."),
                ("A firm or company owns the land.", "Section 67(14) is only for individuals and HUFs. For others the "
                 "gain is generally taxed in the year of the transfer under the agreement: see a chartered accountant."),
                ("Is my data sent anywhere?", "No. The sum runs in your browser; nothing is uploaded."),
            ])),
        ],
        related=["joint-development-agreement", "long-term-holding-periods"],
        next=[("property-capital-gains-calculator", "Property capital gains, step by step"),
              ("capital-gains-exemption-calculator", "Capital gains exemption: a new house or bonds"),
              ("co-owned-property-sale-splitter", "Land owned jointly: each owner’s share of a sale")],
        sources=[ACT, PORTAL], verified=VERIFIED,
    )
    return [t]
