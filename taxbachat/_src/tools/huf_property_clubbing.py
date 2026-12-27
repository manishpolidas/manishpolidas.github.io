"""Property into an HUF, clubbing checker (round 79, B31): a member's own property put into the family pot. The income stays the
member's (section 99(3)(i)), and after a partition the spouse's share does too (99(3)(ii)). English only.
huf-tax-calculator works out the HUF's own tax and huf-partition-checker whether a partition counts; this page is only whose
income it is. Script: static/t/huf-property-clubbing.js. Tests: tests/huf_property_clubbing.json.

Read in the Gazette text of the Income-tax Act, 2025 (21 August 2025): section 99(3), (4) (page 144), 99(5)(c), (d) and 100
(page 145), 99(1)(c) (page 143), 315(1), (8) (pages 347 to 348). The Finance Act, 2026 changes only 99(2) in section 99. Not
confirmed, hedged on the page: part payment; how section 315(8) (partial partition ignored) fits with 99(3)(ii) (partial or
total): other members' shares are counted as the individual's; a son's wife's share."""
import config as C

VERIFIED = "2026-12-27"
SLUG = "property-into-huf-clubbing-checker"
Y0 = int(C.TAX_YEAR[:4])

ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 99(3) to (5), property put into an HUF, Gazette pages 144 to "
       "145; section 315(1) and (8), partition of an HUF, pages 347 to 348",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")


def tools(ui):
    fld, sel, seg, date = ui.fld, ui.sel, ui.seg, ui.date
    tool = ui.tool
    form = (
        ui.fs("The property",
              sel("src", "Whose was it before?", [("own", "Mine: I bought, built, inherited or earned it as my own"),
                                                  ("huf", "The family’s: ancestral, or bought with HUF money")], pick="own")
              + sel("how", "How it went into the HUF", [("declare", "I declared it to be family property"),
                                                        ("pool", "I put it in the family’s common stock"),
                                                        ("transfer", "I gifted or transferred it to the HUF")],
                    "All three are treated the same way", pick="declare")
              + date("cdate", "Date it went in", "Optional")
              + fld("val", "What it was worth then", "Market value", "80,00,000")
              + fld("paid", "What the HUF paid you for it", "Blank if nothing"))
        + ui.fs("Income while the HUF held it, this tax year",
                fld("inc", "Rent, interest and dividends", "Rent after municipal tax and its 30% deduction. A loss with a minus sign", "4,20,000", neg=True)
                + ui.opt("If it was sold this year",
                         fld("st", "Short-term gain on listed shares or equity funds")
                         + fld("lt", "Long-term gain on listed shares or equity funds", "Before the yearly exempt amount")
                         + fld("lt2", "Long-term gain on land, a house, gold or other assets", "Without indexation")))
        + ui.fs("Has the HUF been divided?",
                sel("part", "Partition", [("none", "No"), ("total", "Yes, fully: the HUF has ended"),
                                          ("partial", "Yes, partly: some members or some property")], pick="none")
                + date("pdate", "Date of the partition", "Optional")
                + ui.opt("This year’s income after the partition, by who got the share",
                         fld("h_sp", "Your wife or husband")
                         + fld("h_me", "You")
                         + fld("h_min", "Your children under 18")
                         + fld("h_oth", "Adult children and other members"), "Only if divided"))
        + ui.fs("Your own income",
                fld("g_inc", "Your taxable income", "Without the income above", "20,00,000")
                + seg("g_reg", "Your regime", [("new", "New"), ("old", "Old")], p="regime")))
    return [dict(
        slug=SLUG, group="family", also=["invest"], order=42, who=["home", "inv", "highearner"],
        name="Property into your HUF: who is taxed",
        title=f"Own property put into an HUF: who is taxed, FY {C.TAX_YEAR}",
        desc="Putting your own flat, shares or money into your HUF? See how much of the income is still taxed as yours, the extra tax, and "
             "what changes after a partition.",
        blurb="Putting your own flat or money into the HUF pot? See what is still taxed as yours, now and after a partition.",
        keywords=["huf clubbing", "property into huf", "transfer flat to huf", "common hotchpot", "throw into common stock", "blending huf",
                  "section 99(3)", "64(2)", "huf partition spouse share", "convert property to huf"],
        h1="Putting your own property into your HUF: who is taxed?",
        lede="Moving your own flat, shares or money into your Hindu undivided family (HUF) usually does not move the tax. Enter what "
             "went in and what it earned to see whose income it is, before and after a partition. Nothing leaves your browser.",
        form=form, script="t/huf-property-clubbing.js", scripts=["t/cii.js", "t/prop-lib.js"],
        data=dict(year=C.TAX_YEAR, start=f"{Y0}-04-01", end=f"{Y0 + 1}-03-31"),
        example={"src": "own", "how": "declare", "cdate": "2024-05-20", "val": "8000000", "inc": "210000", "part": "total",
                 "pdate": "2026-10-01", "h_sp": "105000", "h_oth": "105000", "g_inc": "2000000", "g_reg": "new"},
        empty="Enter what the property earned this year.",
        out_title="Whose income it is",
        assume=f"Information, not advice. Tax year {C.TAX_YEAR}, resident under 60. The extra tax is your tax with this income less your tax "
               "without it. A minor child’s share is shown but left out of the tax.",
        related=["huf-as-a-separate-taxpayer", "money-from-your-huf"],
        next=[("huf-partition-checker", "Does the partition count for income-tax?", "en"),
              ("huf-tax-calculator", "The HUF’s tax on income that is its own"),
              ("family-trust-or-take-back-transfer-checker", "Moved it to a trust or relative instead?", "en"),
              ("child-income-clubbing-calculator", "A minor child’s share")],
        sections=[
            ("How the rule works", ui.steps([
                ("While the HUF holds it", "If you turn your own property into family property without adequate consideration, the income “shall be deemed "
                 "to be income of the individual” (section 99(3)(i), old 64(2)). It is then left out of the HUF’s income, so it is not taxed twice."),
                ("If it is sold", "“Property” includes the sale proceeds and whatever they are put into (section 99(5)(c)). The "
                 "gain, and income from the new investment, follow the same rule."),
                ("After a partition", "Income from the share your wife or husband gets is still yours (section 99(3)(ii)). The rule names only the "
                 "spouse, so an adult child’s share is normally the child’s own."),
                ("The old exception", "Property put in on or before 31 December 1969 is outside the rule (section 99(4))."),
            ])),
            ("Who is taxed on each share", ui.table(["Income from", "Taxed on"], [
                ["Property still with the HUF", "You"],
                ["Your spouse’s share after a full partition", "You"],
                ["Your own share", "You, as its owner"],
                ["A minor child’s share", "Normally the parent with the higher income (section 99(1)(c))"],
                ["An adult child’s or other member’s share", "That member"],
                ["Property that was always the family’s", "The HUF"]])),
            ("A worked example", "<p>Arun put his own flat into his HUF in 2024 for nothing. On 1 October 2026 the HUF is fully divided, and his wife and adult "
             "son get half each. His other income is ₹20,00,000, in the new regime.</p>"
             + ui.table(["Net rent", "Amount", "Taxed on"], [
                 ["April to September, held by the HUF", "₹2,10,000", "Arun"],
                 ["October to March, his wife’s half", "₹1,05,000", "Arun"],
                 ["October to March, his son’s half", "₹1,05,000", "His son"]])
             + "<p>Arun adds ₹3,15,000 to his income. At 25% plus cess, that is ₹81,900 more tax.</p>"),
            ("What is not settled", ui.bullets([
                "<b>The HUF paid something, but less than the value.</b> “Adequate” is not defined. This page counts all the income as yours.",
                "<b>A partial partition.</b> One made after 31 December 1978 is ignored when the family is assessed (section 315(8)), yet section 99(3) "
                "speaks of a partition “whether partial or total”. This page counts the other members’ shares as yours too, which gives the higher tax.",
                "<b>A partition not yet accepted.</b> A family already assessed as an HUF is treated as undivided until the Assessing Officer records a "
                "finding (section 315(1)). Until then, all the income may stay yours.",
                "<b>Your son’s wife.</b> If she gets a share, ask whether the separate rule for her applies (section 99(1)(b)).",
            ])),
            ("Questions", ui.faq([
                ("Does the HUF show this income in its return?", "No. Income included in yours is left out of the family’s."),
                ("What if the property makes a loss?", "“Income” includes a loss (section 99(5)(d)), so it comes to you too. How far you can use it "
                 "depends on your other income and regime."),
                ("Can the HUF sell my flat and invest the money to avoid this?", "No. The proceeds, and what they are turned into, count as the same property."),
                ("Can an HUF save tax at all?", "Yes, on income that is truly its own, such as from ancestral property. See the "
                 + tool("huf-tax-calculator", "HUF tax calculator") + "."),
                ("Can the HUF be asked to pay my tax?", "Yes. Whoever holds the property can be sent a demand for the part of your tax that comes from it "
                 "(section 100)."),
            ])),
        ],
        sources=[ACT], verified=VERIFIED,
    )]
