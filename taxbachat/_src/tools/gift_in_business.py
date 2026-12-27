"""Gift to a son's wife or a spouse that was put into a business or firm (round 75). English only.
Script: static/t/gift-in-business.js. Tests: tests/gift_in_business.json.

whose-income-is-it-clubbing-checker decides whether a gift is clubbed at all and has one line for business income. This
page works the business share itself: money put in after 1 April, a partner's taxed interest against her tax-free share of
profit, pay left out, a loss, gift money kept outside the business, and the tax of both people.

Read on 2026-12-27 in the Income-tax Act, 2025, Gazette of India, 21 August 2025:
  - section 99(1)(b) (page 143): "to the son's wife of such individual from assets transferred directly or indirectly on or
    after the 1st June, 1973, to her by such individual, otherwise than for adequate consideration"; 99(1)(a)(ii), spouse.
  - section 99(2) (page 144): A = B x (C / D); B "Income and interest or both, arising to the spouse or son's wife from the
    business or the firm"; C "Value of such assets invested, or contributed as capital ... as on the first day of the tax
    year"; D "Total investment or total capital contribution ... as on the first day of the tax year".
  - section 99(5)(d) (page 145): "income" includes loss. Section 26(2)(g) (page 49): partner's interest is business income.
  - Schedule III, Sl. No. 2 (page 504): a partner's share in the firm's income.
  Finance Act, 2026, section 45: 99(2) now refers to "sub-section (1)(a)(ii) or (b)", not "(1)(a)(i) or (b)".
Our readings, hedged on the page: money put in after 1 April gives C = 0 for it this year; the clubbed part of an exempt
profit share stays exempt; a partner's pay for work is left out of B; C is the money put in, capped at D."""

import config as C

SLUG = "daughter-in-law-and-reinvested-gift-checker"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025: section 99(1), spouse and son’s wife (Gazette page 143); section 99(2), capital in a business "
       "or firm (page 144); section 99(5)(d), loss (page 145); section 26(2)(g), partner’s interest (page 49); Schedule III, "
       "Sl. No. 2, partner’s share of profit (page 504)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026, section 45: corrects the reference in section 99(2) to “sub-section (1)(a)(ii) or (b)”",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")

CSS = (".gib .fld.sg{grid-template-columns:minmax(0,1fr)}"
       ".gib .seg button{white-space:normal;height:auto;min-height:40px;padding:6px 8px;line-height:1.25}")


def tools(ui):
    fs, seg, fld = ui.fs, ui.seg, ui.fld
    reg = [("new", "New"), ("old", "Old")]
    form = ('<div class="gib">'
            + fs("The gift",
                 seg("to", "Who did you give it to?", [("dil", "Your son’s wife"), ("sp", "Your wife or husband")])
                 + seg("cons", "On what terms?", [("gift", "A gift, or for less than its value"), ("full", "For its full value"),
                                                  ("apart", "Under an agreement to live apart")])
                 + fld("gift", "Gift money put into the business or firm", "All of it so far, at the value put in", "10,00,000")
                 + fld("late", "Of that, put in after 1 April 2026", "Leave blank if it was all there on 1 April", "0"))
            + fs("The business",
                 seg("kind", "Where did the money go?", [("own", "A business the receiver owns"), ("firm", "Capital in a firm or LLP, as a partner")])
                 + fld("tot", "The receiver’s total capital in it on 1 April 2026", "Gift money and the receiver’s own, together", "25,00,000")
                 + fld("prof", "Own business: profit for the year", "A loss with a minus sign", "5,00,000", neg=True)
                 + fld("fint", "Firm: interest on capital", "The taxed part, as the firm’s deduction allows", "0")
                 + fld("fshare", "Firm: share of the firm’s profit", "Tax-free for a partner", "0"))
            + fs("The two incomes",
                 fld("me", "Your total income", "Without anything above", "20,00,000")
                 + seg("merg", "Your tax regime", reg, p="regime")
                 + fld("sp", "The receiver’s other total income", "Without the business or firm income above, but with any pay from the firm", "10,00,000")
                 + seg("sprg", "The receiver’s tax regime", reg))
            + ui.opt("Gift money kept outside the business",
                     fld("fd", "Income it earned this year", "Such as interest on a deposit made with the rest of the gift", "0"))
            + "</div>")
    return [dict(
        slug=SLUG,
        group="family", also=["business"], order=37, who=["biz", "highearner"],
        name="Gift to daughter-in-law or spouse put into a business",
        blurb="Gave money to your son’s wife or your spouse, and it went into a business or firm? Work out the share of the income taxed as yours.",
        keywords=["gift to daughter in law", "clubbing daughter in law", "son's wife gift business", "section 99(2)", "64(1)(vi)",
                  "gift invested in partnership firm", "clubbing capital proportion", "wife business from husband's money",
                  "first day of previous year capital"],
        h1="Gift to your daughter-in-law or spouse, put into a business: how much is taxed as yours?",
        title=f"Gift to daughter-in-law put in business: clubbing, FY {C.TAX_YEAR}",
        desc=f"Gave money to your son’s wife or spouse who put it into a business or firm? Work out the share of the FY {C.TAX_YEAR} "
             "income clubbed with yours, and the tax.",
        lede="When a gift to your son’s wife, or to your wife or husband, becomes capital in a business or firm, only a share of the income "
             "is added to yours: income × gift capital ÷ total capital, both on 1 April. Enter the capital and the income to see it.",
        form=form,
        script="t/gift-in-business.js",
        css=CSS,
        layout="stack",
        example={"to": "dil", "cons": "gift", "gift": "1000000", "kind": "own", "tot": "2500000", "prof": "500000", "me": "2000000",
                 "merg": "new", "sp": "1000000", "sprg": "new"},
        empty="Enter the gift, the total capital on 1 April and the income to see the share that is yours.",
        out_title="How much is taxed as yours?",
        next=[("whose-income-is-it-clubbing-checker", "Gift in a deposit, shares or a house? Clubbing checker", "en"),
              ("spouse-salary-from-family-business-checker", "Business pays your spouse? Whose income is that salary", "en"),
              ("gift-tax-calculator", "Is the gift itself taxed?")],
        related=["avoid-clubbing-with-your-spouse", "partners-share-of-firm-profit", "gifts-from-relatives"],
        assume=f"Information, not advice. Tax year {C.TAX_YEAR}, both of you resident and under 60, incomes taxed at slab rates, one business "
               "or firm. Tax includes surcharge and cess. The marriage lasts all year.",
        sections=[
            ("The formula", "<p>A = B × (C ÷ D) (section 99(2)).</p>" + ui.table(["Letter", "What the Act says", "On this page"], [
                ["A", "“Income to be included in the hands of individual for the tax year”", "The share added to your income"],
                ["B", "“Income and interest or both, arising to the spouse or son’s wife from the business or the firm”",
                 "Business profit, or interest and share of profit from the firm"],
                ["C", "“Value of such assets invested, or contributed as capital” on the first day of the tax year", "Gift money in it on 1 April"],
                ["D", "“Total investment or total capital contribution” on the first day of the tax year", "All the receiver’s capital in it on 1 April"],
            ]) + "<p>For a son’s wife the base rule is section 99(1)(b), old 64(1)(vi); for a wife or husband, section 99(1)(a)(ii), old "
                 "64(1)(iv).</p>"),
            ("A worked example", "<p>Ramesh gives his son’s wife ₹10,00,000. She adds ₹15,00,000 of her own and runs a shop with ₹25,00,000 of capital on "
             "1 April. The shop makes ₹5,00,000. Ramesh’s share is ₹5,00,000 × 10 ÷ 25 = ₹2,00,000; the other ₹3,00,000 is hers.</p>"),
            ("Points people miss", ui.bullets([
                "The date is 1 April, not the average for the year. The share is worked out afresh each year.",
                "Profit she leaves in the business is commonly treated as her own capital, so the share falls as it builds up. The Act does not say so in words.",
                "The live-apart exception is for a wife or husband only. Section 99(1)(b) has none for a son’s wife.",
                "A loss counts too: “income” includes loss (section 99(5)(d)).",
                "Gift money not put into the business is outside the formula. All its income is yours.",
            ])),
            ("Where the reading is not settled", ui.bullets([
                "<b>Money put in after 1 April.</b> On the words of the formula, C is nil for it this year, so this page adds nothing for it. "
                "From next 1 April it counts. An officer may argue that the general rule still applies; ask a chartered accountant if the sum is large.",
                "<b>Share of a firm’s profit.</b> It is exempt for a partner (Schedule III, old 10(2A)). This page treats the part added to "
                "your income as exempt for you too, and shows it apart.",
                "<b>Pay for work in the firm.</b> This page leaves a partner’s salary out of the formula, as it comes from work and not from capital.",
                "<b>Losses or drawings.</b> If total capital has fallen below the gift, this page caps the share at 100%.",
            ])),
            ("Questions", ui.faq([
                ("Is a gift to my son clubbed too?", "Not if he is an adult. The rule names your son’s wife, not your son."),
                ("Can I give the money to my son, who gives it to her?", "The Act covers assets transferred “directly or indirectly”, so an arranged "
                 "chain can still be clubbed with you."),
                ("What papers should we keep?", "The gift deed or bank entry, and the capital account on 1 April each year, with gift money and own money shown apart."),
                ("Is my data sent anywhere?", "No. The working runs in your browser; Start again clears what you typed."),
            ])),
        ],
        sources=[ACT, FA],
        verified=VERIFIED,
    )]
