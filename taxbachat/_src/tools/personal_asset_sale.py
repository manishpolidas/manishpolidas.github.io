"""Personal asset sale checker: is tax due on selling a car, furniture, a gadget, jewellery, art or household goods?
It first decides whether the item is a capital asset at all; if it is, it works out the gain, whether it is short-term
or long-term, and the extra tax through TB.tax (static/t/prop-lib.js). English only (owner, 26 Dec 2026).
Script: static/t/personal-asset.js. Tests: tests/personal_asset_sale.json.

Read on 2026-12-26 in the Gazette text of the Income-tax Act, 2025 (egazette 265620, local copy):
  - section 2(22) (Gazette pages 5 to 6): "capital asset" means "(a) property of any kind held by an assessee, whether
    or not connected with his business or profession" ... "but does not include— (i) any stock-in-trade ... consumable
    stores or raw materials held for business or profession; (ii) personal effects;" and, in the Explanation,
    "(B) 'personal effects' means any movable property (including wearing apparel and furniture) held for personal use
    by the assessee or any family member dependent on him, but excludes— (I) jewellery, which includes— (a) ornaments
    made of gold, silver, platinum, or any other precious metal or any alloy of such precious metals, with or without
    precious or semi-precious stones, and whether or not worked or sewn into any wearing apparel; or (b) precious or
    semi-precious stones, whether or not set in any furniture, utensil or other article or worked or sewn into any
    wearing apparel; or (II) archaeological collections; or (III) drawings; or (IV) paintings; or (V) sculptures; or
    (VI) any work of art".
  - section 2(101)(a) (the Gazette page that starts clause (98)): "'short-term capital asset' means a capital asset held by an assessee for not
    more than twenty-four months immediately preceding the date of its transfer"; 2(101)(c)(B)(I): the period for which
    the asset was held by the previous owner referred to in section 73(1) (Table: Sl. No. 1) is included.
  - section 73(1) Table Sl. No. 1 (Gazette pages 118 to 119): an asset received under a gift or will, or by succession,
    inheritance or devolution: "The cost for which the previous owner of the property acquired it, as increased by the
    cost of any improvement incurred or borne by the previous owner or the assessee." Sl. No. 17 (page 121): property
    whose value was taxed under section 92(2)(m): "The value taken into account under section 92(2)(m)."
  - section 90(9)(a) and (b) (Gazette page 136): an asset held (by the assessee or, for Sl. No. 1, the previous owner)
    before 1 April 2001: its cost "or its fair market value on the 1st April, 2001, at the option of the assessee";
    90(11) (page 137): previous owner's cost not ascertainable: fair market value on the day the previous owner got it;
    90(1)(b)(i): for such assets, only improvement spending on or after 1 April 2001 counts.
  - section 92(2)(m)(iii) (Gazette page 139) and 92(3) (pages 139 to 140): movable property received without
    consideration from someone other than a relative, not on marriage or by will or inheritance, is income.
  - section 197(1) (Gazette page 221): long-term gains taxed "at the rate of 12.5%" (the page reads the rate and the tax
    from static/tax.js, SPECIAL ltcg112).
  - Finance Act, 2026 (egazette 271439): section 35 amends only clauses (32) and (40) of section 2; sections 73, 90, 92
    and 197 are not amended.
Not confirmed, hedged on the page: whether a given item is "held for personal use" is a question of fact (a car also
used for work, silver utensils, coins and bars); the page treats coins and bars as capital assets and silver articles
that are not ornaments as personal effects when used at home, and says so. The block-of-assets rules for a depreciated
business asset are left to the business asset sale calculator. Old numbers 2(14), 2(42A), 49(1), 49(4), 55(2)(b),
56(2)(x) and 112 are the site's usual mapping; the 1961 text was not re-read.
"""

VERIFIED = "2026-12-26"
SLUG = "personal-asset-sale-checker"

# id, label, class: "pe" a personal effect when held for personal use; "jw" excluded from personal effects by the Act's
# list (jewellery, stones, art, archaeological collections); "bul" coins and bars (treated as a capital asset, hedged).
ITEMS = [
    ("car", "Car, scooter or motorcycle", "pe"),
    ("home", "Furniture, appliances or other household goods", "pe"),
    ("gadget", "Phone, laptop, camera or other gadget", "pe"),
    ("clothes", "Clothes, shoes, watches or bags", "pe"),
    ("silver", "Silver utensils, idols or other articles that are not ornaments", "pe"),
    ("jewel", "Jewellery: gold, silver or platinum ornaments", "jw"),
    ("stone", "Diamonds or other precious or semi-precious stones", "jw"),
    ("art", "A painting, drawing, sculpture or other work of art", "jw"),
    ("arch", "Antiques that are an archaeological collection", "jw"),
    ("bullion", "Gold or silver coins or bars", "bul"),
    ("other", "Something else you can move (not land, a house or shares)", "pe"),
]

ACT = ("Income-tax Act, 2025: sections 2(22) and its Explanation (B) personal effects, Gazette pages 5 to 6; 2(101), page "
       "20; 73(1) Table Sl. Nos. 1 and 17, pages 118 to 121; 90(9), page 136, and 90(11), page 137; 92(2)(m), page 139; 197(1), page 221",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026, section 35: amends clauses (32) and (40) of section 2 only, not 2(22) or 2(101)",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")

CSS = ".pas .seg button{white-space:normal;height:auto;min-height:40px;padding:6px 8px;line-height:1.25}"


def tools(ui):
    from tools.property import _person
    fs, seg, sel, fld, chk, date, opt = ui.fs, ui.seg, ui.sel, ui.fld, ui.chk, ui.date, ui.opt
    form = ('<div class="pas">'
            + fs("What you sold",
                 sel("item", "The item", [(i, t) for i, t, _ in ITEMS], pick="car")
                 + seg("use", "How you held it",
                       [("personal", "Used by me or my family"), ("invest", "Kept as an investment or collection"),
                        ("biz", "Used in my business or profession"), ("stock", "Stock: I deal in these")],
                       "Family means a family member who depends on you")
                 + chk("dep", "I claimed depreciation on it", "Only for something used in your business or profession"))
            + fs("How you got it and what it cost",
                 seg("acq", "How you got it",
                     [("buy", "Bought it"), ("gift", "Gift, will or inheritance"), ("taxed", "A gift taxed as my income")],
                     "A gift from someone who is not a relative, taxed in the year you got it, is the third choice")
                 + date("bdate", "Date it was bought", "Bought: your purchase date. Gift, will or inheritance: the date the "
                        "previous owner got it. A gift taxed as your income: the date you received it")
                 + fld("cost", "What it cost", "The price with GST and making charges. Gift, will or inheritance: what the "
                       "previous owner paid. A gift taxed as your income: the value that was taxed", "3,00,000")
                 + fld("imp", "Improvements", "Spending that added to it, such as resetting stones or restoring a painting. "
                       "Not repairs or upkeep")
                 + opt("Owned before 1 April 2001",
                       fld("fmv01", "Fair market value on 1 April 2001", "From a registered valuer. It replaces the cost if "
                           "higher"), "Optional"))
            + fs("The sale",
                 date("sdate", "Date you sold it", "Or swapped it: trading old jewellery for new is a sale")
                 + fld("price", "What you got", "The price, or the value the jeweller or dealer gave you", "5,00,000")
                 + fld("scost", "Costs of selling", "Valuation, auction house fees, brokerage"))
            + _person(ui)
            + "</div>")
    return [dict(
        slug=SLUG,
        group="invest", also=["money"], order=39,
        who=["inv", "home", "senior"],
        name="Is tax due on selling my car, jewellery or other things?",
        blurb="Selling a car, furniture, a phone, jewellery or a painting? See if it is a capital asset and, if it is, "
              "the gain, short or long term, and the tax.",
        keywords=["personal effects", "sale of car tax", "selling old car income tax", "sale of jewellery tax",
                  "sale of painting tax", "work of art capital gain", "household goods sale tax", "used phone sale tax",
                  "2(14)", "2(22)", "is car a capital asset", "old jewellery exchange tax", "antique sale tax",
                  "silver utensils sale tax"],
        h1="Is tax due on selling my car, jewellery or other things?",
        title="Tax on selling a car, jewellery, art or household goods: personal effects",
        desc="Selling your car, furniture, gadgets, jewellery or a painting? See if it is a personal effect or a "
             "capital asset, and the gain and tax if taxed.",
        lede="Most things you use at home are personal effects, and selling them is not taxed. Jewellery, paintings, "
             "sculptures and other art are not personal effects, so the gain on selling them is taxed. Pick the item and "
             "how you held it to see which it is; for a taxable item, add the dates and amounts to see the gain, whether "
             "it is short-term or long-term, and the tax.",
        form=form,
        script="t/personal-asset.js",
        scripts=["t/cii.js", "t/prop-lib.js"],
        layout="stack",
        data=dict(items=[dict(id=i, name=t, cls=c) for i, t, c in ITEMS]),
        css=CSS,
        example={"item": "jewel", "use": "personal", "acq": "buy", "bdate": "2019-05-10", "cost": "300000",
                 "sdate": "2026-09-15", "price": "500000", "salary": "1500000", "res": "res", "regime": "new"},
        empty="Pick the item and how you held it.",
        out_title="Taxed or not, tax year 2026-27",
        related=["long-term-holding-periods", "carry-forward-losses", "gifts-from-relatives"],
        next=[("gold-tax-calculator", "Gold, gold ETFs and Sovereign Gold Bonds"),
              ("sovereign-gold-bond-exit-route", "Gold bond: redeem with the RBI or sell on the exchange?", "en"),  # round-79 sovereign-gold-bond-exit-route
              ("gold-egr-conversion-cost", "Turned gold into an electronic receipt? Cost and date", "en"),  # round-79 gold-egr-conversion-cost
              ("capital-gain-type-finder", "Is my gain short-term or long-term?"),
              ("crypto-tax-calculator", "Crypto, NFTs and other virtual digital assets"),
              ("capital-gains-exemption-calculator", "Save the tax on a long-term gain by buying a house"),
              ("business-asset-sale-calculator", "Sold a business asset you depreciated?"),
              ("damaged-property-insurance-gain-calculator", "Insurance money for a damaged or destroyed asset")],  # round-65 damaged-property-insurance-gain-calculator
        assume="Information, not advice. For a resident or non-resident individual selling in tax year 2026-27 (1 April "
               "2026 to 31 March 2027). Whether you held an item for personal use is a question of fact that this page "
               "takes from your answer. Tax is the extra tax the gain adds to your other income, with cess, from this "
               "site's tax tables; there is no indexation. A loss is shown, not set off.",
        sections=[
            ("The rule", ui.bullets([
                "A capital asset is property of any kind you hold, but not personal effects and not stock in trade "
                "(section 2(22) of the Income-tax Act, 2025, the old 2(14)). Selling something that is not a capital "
                "asset gives no capital gain, and no capital loss either.",
                "Personal effects are movable things, including clothes and furniture, held for personal use by you or "
                "a family member who depends on you.",
                "Jewellery is never a personal effect: ornaments of gold, silver, platinum or another precious metal, "
                "with or without stones, and precious or semi-precious stones even when set in furniture, utensils or "
                "clothes. Nor are archaeological collections, drawings, paintings, sculptures or any work of art.",
                "A taxable item is long-term if held for more than 24 months before the sale, short-term otherwise "
                "(section 2(101)). Long-term gains are taxed at the rate in section 197 with no indexation; short-term "
                "gains are added to your income at your slab rates.",
                "Something received as a gift, by will or by inheritance keeps the previous owner’s cost and date "
                "(section 73(1), Table item 1, and section 2(101)(c)).",
            ])),
            ("What it means for common items", ui.table(["Item", "Used at home", "Kept as an investment"], [
                ["Car, two-wheeler, furniture, appliances, phone, laptop, clothes", "Personal effect: not taxed",
                 "A capital asset, if not held for personal use"],
                ["Gold, silver or platinum jewellery, diamonds and other stones", "Capital asset: taxed",
                 "Capital asset: taxed"],
                ["Paintings, drawings, sculptures, other works of art, archaeological collections", "Capital asset: taxed",
                 "Capital asset: taxed"],
                ["Gold or silver coins and bars", "Treated here as a capital asset (see below)", "Capital asset: taxed"],
                ["Silver utensils or idols that are not ornaments", "Personal effect on the Act’s words (see below)",
                 "A capital asset"],
            ]) + "<p>Something used in your business is a capital asset; if you claimed depreciation on it, the "
                 "block-of-assets rules decide the gain. Something you deal in is stock in trade, and its profit is "
                 "business income.</p>"),
            ("Grey areas", ui.bullets([
                "<b>Coins and bars.</b> The Act’s jewellery list names ornaments, not coins or bars. They escape only if "
                "held for personal use, which is hard to show for bullion, so this page treats them as a capital asset. "
                "Ask a chartered accountant if you see it differently.",
                "<b>Silver utensils and idols.</b> They are not ornaments, so on the Act’s words they are personal "
                "effects if used at home. The tax department may question whether a large collection was held for use. "
                "Any precious stones set in them are jewellery.",
                "<b>A car also used for work.</b> If you claimed depreciation on it in your business, it is a business "
                "asset, not a personal effect.",
            ])),
            ("A worked example", "<p>Meena bought a gold necklace on 10 May 2019 for ₹3,00,000 and sold it to a jeweller "
             "on 15 September 2026 for ₹5,00,000. Jewellery is not a personal effect, so the ₹2,00,000 gain is a capital "
             "gain. She held it for more than 24 months, so it is long-term. With a salary of ₹15 lakh in the new regime, "
             "the extra tax is the long-term rate on that gain plus cess. Enter her figures to see it.</p>"),
            ("Questions", ui.faq([
                ("I sold my old car at a loss. Can I set the loss off?", "No. A car you used yourself is a personal effect, "
                 "not a capital asset, so there is no capital loss to set off or carry forward."),
                ("Is exchanging old jewellery for new a sale?", "Yes. The value the jeweller credits is your sale price, "
                 "and the gain on the old jewellery is taxable. For gold bonds, ETFs and funds use the "
                 + ui.tool("gold-tax-calculator", "gold tax calculator") + "."),
                ("I inherited my mother’s jewellery. What is my cost?", "What she paid for it, and her holding period counts "
                 "as yours. If she held it before 1 April 2001, its value on that date can be used instead. If her cost "
                 "cannot be found, the value on the day she got it is used (section 90(11))."),
                ("A friend gave me a painting. Is that taxed?", "Receiving jewellery, art or other such property as a gift "
                 "from someone who is not a relative can be taxed as your income when you get it; see the "
                 + ui.brk("gifts-from-relatives") + " guide. If it was taxed, that value is your cost when you sell."),
                ("Can I save the tax on a long-term gain?", "Investing the sale money in a house can save it under section "
                 "86 (the old 54F), if you meet its conditions: see the "
                 + ui.tool("capital-gains-exemption-calculator", "capital gains exemption calculator") + "."),
                ("What about NFTs or crypto art?", "Those are virtual digital assets with their own rules: use the "
                 + ui.tool("crypto-tax-calculator", "crypto tax calculator") + "."),
                ("Is my data sent anywhere?", "No. The sum runs in your browser; nothing is uploaded."),
            ])),
        ],
        sources=[ACT, FA],
        verified=VERIFIED,
    )]
