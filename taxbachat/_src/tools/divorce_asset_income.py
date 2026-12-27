"""Income from assets moved to a spouse around a separation or divorce (round 74, English only): still the giver's, or
the receiver's, with the year split at the divorce date. whose-income-is-it-clubbing-checker answers the live-apart and
divorce cases yes or no; this adds the dates, the split year and both sides' tax. Script: static/t/divorce-asset-income.js.
Tests: tests/divorce_asset_income.json.

Read on 2026-12-27 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - section 99(1)(a)(ii) (page 143): income arising to the spouse "from assets transferred directly or indirectly to him
    or her by such individual otherwise than for adequate consideration or in connection with an agreement to live apart,
    subject to the provisions of section 25(a)".
  - section 25(a) (page 48): the owner of house property includes "an individual who transfers without adequate
    consideration, any property to the spouse (except under an agreement to live apart), or to a minor child (other than
    a married daughter)".
  - section 100 (page 145): the holder of the asset can be asked for the tax on the income included.
  Finance Act, 2026, section 45 amends section 99(2) only.
Our readings, hedged on the page: income after a divorce is not income "to the spouse"; the day of the divorce counts as
after it; the year is split by days unless the user types the amount; part payment is treated as clubbed in full; a
house after a divorce follows the same reading, less certain because section 25(a) looks at the transfer.
"""

import config as C

SLUG = "divorce-separation-asset-income-checker"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025: section 99(1)(a)(ii), income of a spouse from transferred assets (Gazette page 143); section 25(a), "
       "a house given to a spouse (page 48); section 100, tax asked of the holder (page 145)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026, section 45: amends section 99(2) only (assets put into a business)",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")


def tools(ui):
    fs, fld, sel, seg = ui.fs, ui.fld, ui.sel, ui.seg
    regs = [("new", "New"), ("old", "Old")]
    form = (fs("The asset you transferred",
               sel("asset", "What was it?", [("other", "Money, deposits, shares, gold or other assets"), ("house", "A house or other building")], pick="other")
               + sel("why", "On what terms?", [("gift", "For nothing"), ("part", "For less than it was worth"),
                                               ("full", "For its full worth (adequate consideration)"),
                                               ("agree", "Under an agreement to live apart")],
                     "Choose the agreement only if the transfer was made in connection with it", pick="gift")
               + ui.date("tdate", "Date of the transfer", "When it moved into the other person’s name")
               + fld("inc", "What it earned this tax year", "Taxed at slab rates; rent after the 30% deduction", "3,65,000"))
            + fs("The marriage",
                 sel("st", "Where things stand", [("married", "Married, living together"), ("apart", "Living apart, not divorced"),
                                                  ("divorced", "Divorced")], "A pending case is not yet a divorce", pick="married")
                 + ui.date("ddate", "Date of the divorce", "The date it took effect; leave blank if not divorced"))
            + ui.opt("If you know what it earned before the divorce",
                     ui.chk("exact", "Use my amount, not a split by days", "Only for a divorce during this tax year")
                     + fld("preinc", "Earned before the divorce date", "This tax year", "0"))
            + fs("Both incomes",
                 fld("g_inc", "Your total income", "Taxable, without this income", "20,00,000") + seg("g_reg", "Your regime", regs)
                 + fld("r_inc", "The receiver’s total income", "Taxable, without this income", "0") + seg("r_reg", "The receiver’s regime", regs)))
    return [dict(
        slug=SLUG,
        group="family", order=26, who=["highearner", "home"],
        name="Divorce and separation asset income checker",
        blurb="Moved money or a house to your spouse before or during a separation? See whose income it earns now, split at the divorce date.",
        keywords=["divorce clubbing of income", "agreement to live apart", "separation asset transfer tax", "64(1)(iv)", "section 99",
                  "ex wife income tax", "judicial separation tax", "27(i)"],
        h1="Divorce or separation: who pays tax on the assets’ income?",
        title=f"Divorce and separation: who is taxed on assets? FY {C.TAX_YEAR}",
        desc=f"FY {C.TAX_YEAR}: assets moved to a spouse on separation or divorce. See whether their income is still taxed as yours, "
             "how the year splits, and the tax.",
        lede="Income from assets you gave your wife or husband is normally taxed as yours. An agreement to live apart, full payment or a "
             "divorce can change that. Enter the dates, the terms and the income to see who is taxed on how much.",
        form=form, script="t/divorce-asset-income.js", layout="stack",
        example={"asset": "other", "why": "gift", "tdate": "2022-06-15", "inc": "365000", "st": "divorced", "ddate": "2026-10-01",
                 "g_inc": "2000000", "g_reg": "new", "r_inc": "0", "r_reg": "new"},
        empty="Enter the transfer date and what the asset earned to see who is taxed.",
        out_title="Who is taxed",
        next=[("minor-disabled-or-talent-income-checker", "Children’s income: which parent after a separation?", "en"),
              ("whose-income-is-it-clubbing-checker", "Business capital, an HUF or a son’s wife: the full clubbing checker"),
              ("inherited-gifted-asset-cost-finder", "Selling the asset later: whose cost and date count?")],
        related=["avoid-clubbing-with-your-spouse", "gifts-from-relatives"],
        assume=f"Information, not advice. Tax year {C.TAX_YEAR}. The asset was given after the wedding, and one asset is checked at a time. Both people are taken as "
               "resident and under 60, and the income as taxed at slab rates. A gain on selling the asset is not worked out.",
        sections=[
            ("Who is taxed", ui.table(["The situation", "Whose income"], [
                ["Still married, given for nothing or for less than its worth", "The giver’s"],
                ["Living apart, but not under an agreement", "The giver’s"],
                ["Transferred in connection with an agreement to live apart", "The receiver’s"],
                ["Transferred for its full worth", "The receiver’s"],
                ["Divorced during the year", "The giver’s before the divorce, the receiver’s after it (our reading)"],
                ["Transferred on or after the divorce", "The receiver’s"],
            ])),
            ("What the Act says", ui.bullets([
                "<b>Section 99(1)(a)(ii), old 64(1)(iv):</b> your income includes income arising to your spouse from assets you transferred “otherwise than for "
                "adequate consideration or in connection with an agreement to live apart”.",
                "<b>Section 25(a), old 27(i):</b> for a house, you are still treated as the owner if you gave it to your spouse without adequate consideration, "
                "“except under an agreement to live apart”.",
                "<b>Section 100:</b> the person holding the asset can be asked to pay the part of your tax that comes from its income."])),
            ("Not settled in the Act’s words", ui.bullets([
                "<b>After a divorce.</b> The rule speaks of income “to the spouse”. An ex-spouse is not a spouse, so the page stops adding the income from the divorce "
                "date. The Act does not say this in words, and for a house it is less certain.",
                "<b>What counts as an agreement.</b> The Act does not define “an agreement to live apart” or say it must be written or registered. A signed agreement that lists the "
                "assets is easier to show.",
                "<b>A court’s order while still married.</b> Whether a transfer ordered in a maintenance or judicial separation case is “in connection with an agreement to live apart” "
                "is not stated. Ask a chartered accountant or your lawyer."])),
            ("Questions", ui.faq([
                ("We live apart but signed nothing. Does the rule still apply?", "Yes. Until a divorce you are still spouses, and living apart alone is not the exception. "
                 "The exception is for assets transferred in connection with an agreement to live apart."),
                ("Can an agreement signed now cover an old gift?", "The exception looks at whether the transfer was made in connection with the agreement. A gift made years "
                 "earlier, for other reasons, may not qualify. Take advice before relying on it."),
                ("Is the settlement money itself taxed?", "This page covers only what the assets earn afterwards. Whether alimony or a settlement is taxed when received is a "
                 "separate question that it does not answer."),
            ])),
        ],
        sources=[ACT, FA], verified=VERIFIED,
    )]
