"""Slump sale calculator (round 70, English only): a whole business, or a unit or division of it, sold as a going
concern for one lump sum. Enter the dates, the price, the net worth parts from the books and, optionally, the rule 53
values; see the net worth (the cost), the deemed sale price, the gain (short-term or long-term), the tax for a
proprietor, a firm or a company, and the accountant's report. Script: static/t/slump-sale.js (uses TB.tax.compute
through TB.prop.extra from t/prop-lib.js, TB.tax.SPECIAL and TB.tax.ENTITY). Tests: tests/slump_sale.json.

Read on 2026-12-27 in the local Gazette text of the Income-tax Act, 2025 (Gazette of India, 21 August 2025); the
Finance Act, 2026 (Gazette of India, 30 March 2026) amends neither section 77 nor section 2(103) (checked in the
local copy):
  - section 2(103)(a), Gazette page 22: "slump sale" means "the transfer of one or more undertaking, by any means, for
    a lump sum consideration without values being assigned to the individual assets and liabilities"; (b)(ii): values
    fixed only for stamp duty or registration "shall not be regarded as assignment of values".
  - section 77(1), page 124 (old 50B): gains from a slump sale are "chargeable to income-tax as long-term capital gains
    ... subject to the provisions of sub-section (2)"; (2): an undertaking "owned and held by an assessee for
    thirty-six months or less, immediately before the date of its transfer, shall be treated as short-term capital
    gains"; (3)(a): the "net worth" is deemed the cost of acquisition and improvement; (3)(b): "the fair market value
    of the capital assets on the date of transfer, calculated in such manner, as may be prescribed, shall be deemed to
    be the full value of the consideration"; (4): a report of an accountant in the prescribed form, before the
    specified date in section 63, with the computation of net worth.
  - section 77(5), page 125: net worth is the "aggregate value of total assets" less liabilities in the books, with
    revaluation ignored; depreciable assets at the written down value of the block (section 41(1)(c)); self-generated
    goodwill nil; assets fully deducted under section 46 nil; other assets at book value.
  - section 63(5)(a), page 97: "specified date" is "the date one month prior to the due date for furnishing the return".
Income-tax Rules, 2026 (local copy): rule 53(1): the fair market value is "FMV1 ... or FMV2 ..., whichever is higher";
FMV1 = A+B+C+D-L (book value of assets other than jewellery, artistic work, shares, securities and immovable
property; jewellery and art at open-market value; shares and securities under rule 57; immovable property at stamp
duty value; less book liabilities, leaving out capital, reserves and some provisions); FMV2 = E+F+G+H, the monetary
consideration plus the value of any non-monetary consideration. Rule 54: the report is in Form No. 28.
Rates: 12.5% on long-term gains (TB.tax.SPECIAL ltcg112); entities TB.tax.ENTITY (firm 30%, company 25% or 22%
under section 200). A negative net worth is taken as nil cost, hedged on the page (courts have differed)."""
import config as C

VERIFIED = "2026-12-27"
SLUG = "slump-sale-calculator"
ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 77, slump sale (old 50B, Gazette pages 124 to "
       "125); section 2(103), meaning of slump sale (page 22); section 63(5)(a), the specified date (page 97)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income Tax Department: Income-tax Rules, 2026 (rule 53, fair market value in a slump sale; rule 54, "
         "accountant's report in Form No. 28)",
         "https://www.incometaxindia.gov.in/en/income-tax-rule-2026")
FA = ("Finance Act, 2026, First Schedule, Part I-B: rates for firms and domestic companies (Gazette of India, 30 March "
      "2026)", "https://egazette.gov.in/WriteReadData/2026/271439.pdf")


def tools(ui):
    fld, seg, date = ui.fld, ui.seg, ui.date
    form = (
        ui.fs("The seller and the sale",
              seg("ent", "Who sells the business", [("ind", "A proprietor or HUF"), ("firm", "A firm or LLP"),
                                                    ("co", "A company")])
              + date("bdate", "Date the business was started or bought", "When you first owned the undertaking")
              + date("sdate", "Date of the sale", "Of the business transfer agreement")
              + fld("price", "Lump sum price in money", "What the buyer pays", "1,50,00,000")
              + fld("nonmon", "Value of anything else you get", "Shares or property the buyer gives instead of money. Optional")
              + fld("exp", "Costs of the sale", "Legal, valuation and broker fees. Optional"))
        + ui.fs("Net worth from the books on the date of sale",
                fld("wdv", "Written-down value of the depreciable assets", "The block values in the tax depreciation "
                    "schedule, not the books’ depreciation", "40,00,000")
                + fld("book", "Book value of all other assets", "Stock, debtors, cash, land. Leave out any revaluation, "
                      "goodwill you built yourself and anything fully written off for tax", "60,00,000")
                + fld("liab", "Liabilities in the books", "Creditors, loans and other dues taken over. Not capital or "
                      "reserves", "30,00,000"))
        + ui.opt("Rule 53 value of the assets",
                 fld("fa", "Book value of assets other than jewellery, art, shares and property", "After taking out tax "
                     "paid and deferred costs that aren’t assets")
                 + fld("fb", "Open-market value of jewellery and art", "From a registered valuer")
                 + fld("fc", "Fair market value of shares and securities", "As rule 57 values them")
                 + fld("fd", "Stamp duty value of land and buildings", "The circle rate value on the date of sale"),
                 "Optional: the deemed price is the higher of this and the price")
        + ui.fs("Your other income (proprietor or HUF)",
                seg("regime", "Regime", [("new", "New"), ("old", "Old")])
                + fld("salary", "Salary a year", "Blank if none")
                + fld("other", "Other income at slab rates", "Interest, rent, other business profit"))
        + ui.fs("Company only",
                seg("corate", "Company tax rate", [("normal", "Normal rate"), ("s200", "Section 200, 22%")],
                    "Section 200 (old 115BAA): 22% with no exemptions"))
    )
    t = dict(
        slug=SLUG, group="business", order=56,
        who=["biz"],
        name="Slump sale calculator",
        title="Slump sale calculator: capital gains on selling a whole business",
        h1="Slump sale calculator",
        blurb="Selling your whole business for a lump sum: net worth, the deemed price, the short or long-term gain, "
              "tax for a proprietor, firm or company, and Form 28.",
        keywords=["slump sale", "50b", "section 77", "sell business going concern", "sale of undertaking",
                  "net worth slump sale", "form 3cea", "form 28", "business transfer agreement", "sell proprietorship"],
        desc=f"FY {C.TAX_YEAR} slump sale calculator: sell a whole business for a lump sum and see the net worth, the "
             "gain, the tax and the accountant’s report.",
        lede="Selling a business, or a unit of it, as a going concern for one price with no values put on single "
             "assets? The gain is a capital gain under section 77 (old 50B): the net worth from the books is the cost, "
             "and the higher of the price and the rule 53 value is the sale price. Enter the dates, the price and the "
             "net worth to see the gain, the tax for a proprietor, firm or company, and the accountant’s report due.",
        form=form,
        script="t/slump-sale.js",
        scripts=["t/cii.js", "t/prop-lib.js"],
        layout="stack",
        example={"ent": "ind", "bdate": "2018-04-01", "sdate": "2026-10-15", "price": "15000000", "wdv": "4000000",
                 "book": "6000000", "liab": "3000000", "regime": "new"},
        empty="Enter the dates, the price and the net worth to see the gain.",
        out_title="Your slump sale, worked out",
        assume="One undertaking or division sold as a going concern for a lump sum in tax year 2026-27. The net worth is "
               "what you enter from the books; the rule 53 value only if you enter it. A proprietor’s tax is the extra tax "
               "on their other income; a firm’s or company’s is on the gain alone, as if it had no other income, with "
               "surcharge and cess.",
        small="Information, not advice. A slump sale needs a chartered accountant’s report: use this to check the "
              "figures, not to replace it.",
        sections=[
            ("How it works", ui.steps([
                ("Is it a slump sale?", "Section 2(103): one or more undertakings transferred for a lump sum without "
                                        "values put on the single assets and liabilities. Values fixed only for stamp "
                                        "duty don’t count."),
                ("Short or long-term", "Section 77(1) and (2) of the Income-tax Act, 2025 (old 50B): held for more than "
                                       "36 months, a long-term gain at 12.5%; 36 months or less, a short-term gain at "
                                       "the normal rates. There is no indexation."),
                ("The cost is the net worth", "Section 77(5): written-down value of the depreciable blocks, plus the "
                                              "book value of other assets, less the liabilities in the books. "
                                              "Revaluation is ignored; goodwill you built yourself is nil."),
                ("The sale price", "Section 77(3)(b) and rule 53: the higher of the rule 53 value of the assets "
                                   "(FMV1) and the value of what you receive (FMV2), so selling cheap doesn’t cut the tax."),
                ("The report", "A chartered accountant certifies the net worth in Form No. 28 (rule 54), by the "
                               "specified date: one month before your return is due (section 63)."),
            ])),
            ("Questions", ui.faq([
                ("The net worth is negative. Is the gain bigger?", "This calculator takes the cost as nil. Courts have "
                 "differed on whether a negative net worth is added to the price: ask a chartered accountant."),
                ("I sell the assets one by one instead.", "That isn’t a slump sale. Stock is business income and each "
                 "depreciable asset goes through its block: see the "
                 + ui.tool("business-asset-sale-calculator", "business asset sale calculator") + "."),
                ("Which structure pays less?", "The result compares a proprietor, a firm and a company on the same "
                 "gain. For the running profit, see the "
                 + ui.tool("business-structure-tax-comparison", "business structure comparison") + "."),
                ("Is my data sent anywhere?", "No. The sum runs in your browser; nothing is uploaded."),
            ])),
        ],
        related=["sell-your-business-as-a-going-concern"],
        next=[("business-structure-tax-comparison", "Proprietor, firm or company: tax on the running profit"),
              ("business-asset-sale-calculator", "Selling assets one by one: depreciation and gain"),
              ("advance-tax-calculator", "Advance tax on the gain"),
              ("unlisted-share-fmv-calculator", "Unlisted shares the business holds: fair market value by rule 57", "en")],  # round-71 unlisted-share-fmv-calculator
        sources=[ACT, RULES, FA], verified=VERIFIED,
    )
    return [t]
