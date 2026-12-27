"""Whose income is it? Clubbing checker (round 63): income from money or property given to a spouse, a son's wife or
an HUF, and whose return each piece of it goes in.

Law read on 2026-12-25 in the Income-tax Act, 2025 as published in the Gazette of India, 21 August 2025, Chapter V
(pages 143 to 145): section 96 (income transferred without the asset), 97 and 98 (revocable transfers), 99(1)(a)(ii)
(spouse), 99(1)(b) (son's wife), 99(1)(d) (through a trust or other person), 99(2) (capital in a business), 99(3)
and (4) (property put into an HUF), 99(5)(d) (income includes loss) and 100 (who can be asked to pay); section 25(a)
(page 48, the giver is the deemed owner of a house given to a spouse). The Finance Act, 2026 (No. 4 of 2026),
section 45, corrected the reference in 99(2) from "sub-section (1)(a)(i) or (b)" to "sub-section (1)(a)(ii) or (b)";
the page uses the amended text. A minor child's income (99(1)(c)) is left to child-income-clubbing-calculator.
Script: static/t/clubbing-check.js."""

VERIFIED = "2026-12-25"

ACT_EG = ("Income-tax Act, 2025, sections 96 to 100, Gazette of India, 21 August 2025, Gazette pages 143 to 145",
          "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA26 = ("Finance Act, 2026 (No. 4 of 2026), section 45: amends section 99(2) of the Income-tax Act, 2025 (Gazette)",
        "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
EFILE = ("e-Filing portal: which return form applies, HUF included",
         "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-2")

SLUG = "whose-income-is-it-clubbing-checker"

CSS = (".clb-w .fld.sg{grid-template-columns:minmax(0,1fr)}"
       ".clb-w .seg button{white-space:normal;height:auto;min-height:40px;padding:6px 8px;line-height:1.25}")


def tools(ui):
    fld, seg, sel, chk = ui.fld, ui.seg, ui.sel, ui.chk
    form = (
        '<div class="clb-w">'
        + ui.fs("What you gave, and to whom",
                sel("to", "Who received it", [("spouse", "Your wife or husband"), ("sonwife", "Your son’s wife"),
                                              ("huf", "Your Hindu undivided family (HUF)"),
                                              ("minor", "Your child under 18"),
                                              ("other", "Someone else: an adult child, a parent, a brother or sister, a friend")],
                    "The person or family the money or property now stands in the name of", pick="spouse")
                + sel("cons", "What you got back for it", [("gift", "Nothing: it was a gift"),
                                                          ("part", "Some money, but less than it was worth"),
                                                          ("full", "Its full value (adequate consideration)"),
                                                          ("loan", "It was a loan, at a fair interest that is actually paid"),
                                                          ("freeloan", "It was a loan with no interest, or very little")],
                      "A gift in cash, in shares, a house, gold: all count", pick="gift")
                + sel("when", "When you gave it (spouse or son’s wife)", [("married", "During the marriage, including on the wedding day"),
                                                                       ("before", "Before the marriage"),
                                                                       ("apart", "Under an agreement to live apart (spouse only)"),
                                                                       ("ended", "During the marriage, which has since ended in divorce")],
                      "Ignored for an HUF and for anyone else", pick="married")
                + chk("rev", "You can take the asset or its income back", "The deed or arrangement lets you re-transfer or re-take it (a revocable transfer)")
                + chk("inconly", "You gave only the income, and kept the asset", "For example, the rent from a flat that stays in your name"))
        + ui.fs("What it earned this tax year",
                fld("inc", "Interest, rent and other income taxed at slab rates", "Rent after its 30% deduction", "70,000")
                + fld("div", "Dividends", "", "0")
                + fld("st", "Short-term gains on shares and equity funds", "If the asset was sold", "0")
                + fld("lt", "Long-term gains on shares and equity funds", "Before the ₹1.25 lakh exemption", "0")
                + fld("reinv", "Income from income reinvested earlier", "Interest on last year’s interest, put back in", "0"))
        + ui.opt("If it went into a business or a firm",
                 fld("b_inc", "Business profit, or interest and profit from the firm, this year", "A loss with a minus sign", "0", neg=True)
                 + fld("b_cap", "Capital from your gift, on 1 April", "The value of what you gave, invested in the business or put in as capital", "0")
                 + fld("b_tot", "Total capital or investment in it, on 1 April", "Including the receiver’s own money", "0"),
                 "Spouse or son’s wife")
        + ui.opt("If it is property you put into an HUF",
                 chk("pre69", "You put it in on or before 31 December 1969", "Then section 99(3) doesn’t apply")
                 + fld("h_sp", "After a partition: income from the share your spouse got", "This year", "0")
                 + fld("h_oth", "After a partition: income from the shares other members got", "This year", "0"),
                 "HUF only")
        + ui.fs("Your own income",
                fld("g_inc", "Your income taxed at slab rates", "Taxable income, without the income above", "15,00,000")
                + seg("g_reg", "Your regime", [("new", "New"), ("old", "Old")], p="regime"))
        + "</div>")
    return [dict(
        slug=SLUG,
        group="family",
        order=25,
        name="Whose income is it? Clubbing checker",
        blurb="Gave money to your spouse, son’s wife or HUF? See whose return each piece of income goes in, and the extra tax.",
        desc="Whose income is it? Clubbing checker for money or property given to a spouse, son’s wife or HUF: whose "
             "return it goes in, the business share, the extra tax.",
        keywords=["clubbing", "section 99", "64(1)(iv)", "64(1)(vi)", "64(2)", "spouse gift", "wife name investment", "daughter in law",
                  "huf", "adequate consideration", "spouse business capital"],
        h1="Whose income is it? Clubbing checker",
        lede="Income from money or property you give your wife or husband, your son’s wife or your HUF can still be taxed as yours. "
             "Say what you gave, to whom and on what terms, and what it earned: the result shows whose return each piece goes in, with the rule.",
        form=form, script="t/clubbing-check.js", css=CSS,
        example={"to": "spouse", "cons": "gift", "when": "married", "inc": "70000", "g_inc": "2000000", "g_reg": "new"},
        who=["highearner", "inv", "salaried"],
        related=["avoid-clubbing-with-your-spouse", "huf-as-a-separate-taxpayer", "gifts-from-relatives", "minor-child-income-1500"],
        next=[("child-income-clubbing-calculator", "Money in a minor child’s name"), ("gift-tax-calculator", "Is the gift itself taxed?"),
              ("huf-tax-calculator", "The HUF’s own tax"),
              ("huf-partition-checker", "HUF partition: is it recognised, and who is liable?", "en"),  # round-65 huf-partition-checker
              ("couple-tax-split-optimiser", "Couple tax split optimiser: who should claim what", "en"),  # round-66 couple-tax-split-optimiser
              ("tds-credit-in-other-name-helper", "TDS cut on the receiver’s PAN? Move the credit to the person taxed", "en"),  # round-71 tds-credit-in-other-name-helper
              ("spouse-salary-from-family-business-checker", "Business pays your spouse? Whose income is that salary", "en"),  # round-74 spouse-salary-from-family-business-checker
              ("daughter-in-law-and-reinvested-gift-checker", "Gift put into a business or firm? The share that is yours", "en")],  # round-75 daughter-in-law-and-reinvested-gift-checker
        empty="Enter what the money or property earned to see whose return it goes in.",
        assume="It takes one gift at a time, treats each line of income as earned all year on that gift alone, and works out your extra tax "
               "as a resident under 60 with no other capital gains. A business loss is shown but not taxed.",
        rbar=True,
        sections=[
            ("How it decides", ui.steps([
                ("Was the income itself given away?", "If you kept the asset and gave only its income, the income is still yours (section 96). "
                 "If you can take the asset or income back, the transfer is revocable and the income is yours (sections 97(1) and 98)."),
                ("To your wife or husband", "Income “from assets transferred directly or indirectly to him or her by such individual otherwise than "
                 "for adequate consideration or in connection with an agreement to live apart” is added to yours (section 99(1)(a)(ii), old 64(1)(iv))."),
                ("To your son’s wife", "The same, for assets given on or after 1 June 1973 “otherwise than for adequate consideration” (section 99(1)(b), "
                 "old 64(1)(vi)). There is no live-apart exception for her."),
                ("Into a business", "If the spouse or son’s wife puts the gift into a business or a firm, only a share of the business income is yours: "
                 "income × capital from the gift ÷ total capital, both on the first day of the tax year (section 99(2))."),
                ("Into an HUF", "If you put your own property into your HUF, by impressing it with the family’s character, throwing it into the common stock "
                 "or transferring it, without adequate consideration, its income is yours (section 99(3)(i)), unless you did it on or before 31 December 1969 (section 99(4)).")])),
            ("What the Act says", ui.bullets([
                "<b>Section 96:</b> income arising from a transfer “where there is no transfer of assets from which such income arises, shall be chargeable "
                "to income-tax as the income of the transferor” (Gazette page 143).",
                "<b>Section 97(1):</b> “All income arising to any person by virtue of a revocable transfer of assets shall be chargeable to income-tax as income "
                "of the transferor”. Section 98 deems a transfer revocable if it provides for re-transfer, or gives you “a right to re-assume power” over the "
                "income or assets (page 143).",
                "<b>Section 99(2), as amended:</b> A = B × (C ÷ D), where B is the income and interest from the business or firm, C the assets invested or "
                "contributed as capital “as on the first day of the tax year”, and D the total investment or capital on that day (page 144). "
                "The Gazette text referred to “sub-section (1)(a)(i) or (b)”; section 45 of the Finance Act, 2026 changed it to “(1)(a)(ii) or (b)”.",
                "<b>Section 99(3)(ii):</b> after a partition, income from converted property “as is received by the spouse of the individual on partition” "
                "is treated as income from assets transferred indirectly to the spouse, and so is yours (page 144).",
                "<b>Section 99(5)(d):</b> “income” includes loss (page 145). A loss from the business share is clubbed too.",
                "<b>Section 100:</b> the person in whose name the asset stands can be asked by the Assessing Officer to pay the part of your tax that comes from "
                "the income clubbed with yours (page 145).",
                "<b>A house:</b> if you give a house to your spouse without adequate consideration (except under an agreement to live apart), you are treated "
                "as its owner for house property income (section 25(a), page 48)."])),
            ("Not settled in the Act’s words", ui.bullets([
                "<b>Before the marriage.</b> The Act clubs income “to the spouse” from assets given to “him or her”. A gift made before you married was not "
                "made to a spouse, and it is commonly read as not clubbed. The Act does not say so in words; the tool follows that reading.",
                "<b>After a divorce.</b> Once the marriage ends, the person is no longer your spouse, so the tool does not club income after the divorce. Check "
                "this, and the year of the divorce, with a chartered accountant.",
                "<b>Income on income.</b> Interest earned on interest that was reinvested is commonly treated as the receiver’s own, because it does not arise "
                "from the asset you gave. The Act does not say so in words.",
                "<b>Loans.</b> A genuine loan at a fair interest, actually paid and repaid, is commonly treated as not a transfer of the asset, so its income "
                "is the borrower’s. An interest-free loan is less safe: the tool treats it as clubbed.",
                "<b>Part payment.</b> “Adequate” is not defined. If you were paid less than the asset was worth, the tool clubs all its income; whether only a "
                "part should be clubbed is not settled."])),
            ("A worked example", "<p>You earn ₹20 lakh, all taxed at slab rates in the new regime, and you gift your wife ₹10 lakh. She puts it in a fixed deposit "
                                 "that earns ₹70,000 of interest this year. That ₹70,000 goes in your return, at your top rate: ₹17,500 at 25%, plus 4% cess, "
                                 "₹18,200 of extra tax. The interest it earns next year on this year’s ₹70,000, if she reinvests it, is hers.</p>"
                                 "<p>If she instead puts ₹5 lakh of your gift into a shop that has ₹20 lakh of capital in all on 1 April, and the shop makes "
                                 "₹4 lakh of profit, then ₹4 lakh × 5 ÷ 20 = ₹1 lakh is yours and ₹3 lakh is hers.</p>"),
            ("Common mistakes", ui.bullets([
                "Showing interest on an FD bought with your gift in your spouse’s return. It goes in yours.",
                "Thinking a wedding-day gift is safe. The day you marry, the receiver is your spouse.",
                "Confusing two different rules: a gift from a spouse is not taxed when it is received (see the " + ui.tool("gift-tax-calculator", "gift tax calculator")
                + "), but the income it earns is clubbed with the giver.",
                "Moving your own flat into your HUF to save tax. Its rent stays yours.",
                "Using this page for a child under 18. A minor’s income has its own rule: use the " + ui.tool("child-income-clubbing-calculator", "child income clubbing calculator") + "."])),
            ("Questions", ui.faq([
                ("Is income from a gift to my adult son or my parents clubbed?", "No. The clubbing rules name a spouse, a son’s wife, a minor child and an HUF. "
                 "Income from a gift to an adult child, a parent or a brother or sister is theirs, unless you can take it back or gave only the income."),
                ("Who files what?", "You show the clubbed income in your own return. The receiver leaves it out of theirs and shows the rest. Keep the gift or loan "
                 "papers and bank records in case either return is questioned."),
                ("What if I gave through a trust?", "Income from assets given to a trust or another person, to the extent it benefits your spouse or son’s wife, "
                 "is clubbed too (section 99(1)(d)). This tool doesn’t work that out; ask a chartered accountant."),
                ("Is a salary from my company to my spouse clubbed?", "It can be, if you have a substantial interest (20% or more) in the concern and the pay is not "
                 "for your spouse’s own technical or professional qualification (section 99(1)(a)(i)). This tool covers gifts, not that rule."),
            ])),
        ],
        sources=[ACT_EG, FA26, EFILE],
        verified=VERIFIED,
    )]
