"""Inherited or gifted asset cost finder: the cost and the holding start date the Act gives an asset that came to you by
gift, will, inheritance, HUF partition or a transfer to a trust. It walks back through earlier owners to the last one who
bought (or otherwise acquired) it, and gives the deemed cost, when the holding period starts, when the asset turns
long-term and the papers to keep. It works out no tax: the property, gold, share and personal asset calculators do that.
English only (owner, 26 Dec 2026). Script: static/t/inherited-cost.js. Tests: tests/inherited_asset_cost.json.

Read on 2026-12-26 in the Gazette text of the Income-tax Act, 2025 (egazette 265620, local copy):
  - section 73(1) Table Sl. No. 1 (Gazette pages 118 to 119): if the capital asset became the property of the assessee
    "(a) under a gift or will; or (b) by succession, inheritance or devolution; or (c) on any distribution of assets on
    the liquidation of a company; or (d) under a transfer to a revocable or an irrevocable trust; or (e) being a Hindu
    undivided family, by the mode referred to in section 99(3) after the 31st December, 1969; or (f) under any such
    transfer as is referred to in section 70(1)(a), (c), ..." the cost is "The cost for which the previous owner of the
    property acquired it, as increased by the cost of any improvement incurred or borne by the previous owner or the
    assessee." Sl. No. 17 (page 121): property whose value was taxed under section 92(2)(m): "The value taken into
    account under section 92(2)(m)."
  - section 73(2)(a) (page 122): "'previous owner of the property' for any capital asset owned by an assessee, means the
    last previous owner of the capital asset who acquired it by a mode of acquisition other than that referred to in
    column B thereof".
  - section 70(1)(a) (page 109): no transfer "by way of distribution of capital assets on the total or partial partition
    of a Hindu undivided family"; 70(1)(b): "of a capital asset by an individual or a Hindu undivided family, under a
    will or a gift or an irrevocable trust". Section 99(3) (page 143): an individual's property converted into HUF
    property (impressing, throwing into the common stock, or transfer without adequate consideration).
  - section 2(101)(a) and (c)(B)(I) (the Gazette page that starts clause (98)): short-term if held "for not more than twenty-four months" (twelve for
    listed securities, UTI units, equity-oriented fund units and zero-coupon bonds, 2(101)(b)); "there shall be
    included the period for which-- (I) the asset was held by the previous owner referred to in section 73(1)(Table:
    Sl. No. 1)".
  - section 90(1)(b) (page 134): cost of improvement: if the asset "became the property of the previous owner or the
    assessee before the 1st April, 2001", only capital spending "incurred on or after the said date"; otherwise spending
    by the assessee and, for Table Sl. No. 1, by the previous owner. 90(2): not spending deductible under house property,
    business or other sources.
  - section 90(9)(b) (page 136): Table Sl. No. 1 asset that "became the property of the previous owner before the
    1st April, 2001": "the cost of the capital asset to the previous owner or its fair market value on the 1st April,
    2001, at the option of the assessee"; 90(10) (page 137): for land or building that value "shall not exceed the stamp
    duty value, wherever available, of such asset as on the 1st April, 2001"; 90(11) (page 137): previous owner's cost
    not ascertainable: "the fair market value on the date on which the capital asset became the property of the previous
    owner".
  - section 90(7) (page 135): equity shares and equity fund units acquired before 1 February 2018 (the page points to
    the share calculator, which works it out).
  - Finance Act, 2026 (egazette 271439): section 35 amends only clauses (32) and (40) of section 2; section 43 amends
    only 70(1)(x) (Sovereign Gold Bonds); section 45 amends only 99(2); sections 73 and 90 are not amended.
Reused, not repeated: the gain and tax on a personal item are the personal asset sale checker's
(tools/personal_asset_sale.py); the holding periods by asset type are the gain type finder's.
Not confirmed, hedged on the page: (a) improvements by owners between the previous owner and you (the Act names only the
previous owner and you; the page shows them but leaves them out); (b) the time the intermediate owners held it (the page
counts the whole chain from the previous owner's date, which is how 2(101)(c)(B)(I) is usually read); (c) a beneficiary
receiving an asset from a trust (not a mode named in Table Sl. No. 1); (d) a gift taxed under 92(2)(m): holding counted
from receipt; (e) the indexation year for inherited land bought before 23 July 2024 (left to the property calculator);
(f) the papers listed are the usual ones, not a list from the Act or Rules. Old numbers 49(1), 2(42A), 55(2)(b), 55(1)(b),
56(2)(x) and 64(2) are the site's usual mapping; the 1961 text was not re-read.
"""

VERIFIED = "2026-12-26"
SLUG = "inherited-gifted-asset-cost-finder"

# id, label, months for long-term (2(101)(a)/(b))
ASSETS = [
    ("land", "Land, a house or a flat", 24),
    ("gold", "Gold, silver or jewellery", 24),
    ("art", "A painting, sculpture or other work of art", 24),
    ("unl", "Unlisted shares", 24),
    ("list", "Listed shares or equity mutual fund units", 12),
    ("car", "A car, furniture or other things used at home", 24),
    ("oth", "Something else (bonds, a business share, other property)", 24),
]

ROUTES = [
    ("gift", "A gift"),
    ("will", "Under a will"),
    ("inh", "Inheritance, with no will"),
    ("part", "Partition of an HUF I was a member of"),
    ("huf", "A member put it into our HUF (section 99(3))"),
    ("trust", "Transferred to a trust I am trustee of"),
    ("ben", "Given to me by a trust, as a beneficiary"),
    ("taxed", "A gift from a non-relative, taxed as my income"),
]

HOW = [("buy", "Bought it"), ("built", "Built or made it"), ("chain", "Got it by gift, will, inheritance, partition or trust"),
       ("other", "Another way (allotment, exchange)")]

ACT = ("Income-tax Act, 2025: section 73(1) Table Sl. Nos. 1 and 17, Gazette pages 118 to 121, and 73(2)(a), page 122; "
       "2(101), page 20; 70(1)(a) and (b), page 109; 90(1)(b), page 134; 90(9) to 90(11), pages 136 to 137; 99(3), page 143",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026, sections 35, 43 and 45: amend only 2(32), 2(40), 70(1)(x) and 99(2), not 73, 90 or 2(101)",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")

CSS = (".iac .seg button{white-space:normal;height:auto;min-height:40px;padding:6px 8px;line-height:1.25}"
       ".iac-docs li{margin-block-end:4px}")


def _owner(ui, n, first=False):
    sel, fld, date = ui.sel, ui.fld, ui.date
    who = "The person who gave it to you" if first else "The owner before them"
    return (sel(f"h{n}", f"How {who.lower()} got it", HOW, pick="buy")
            + date(f"d{n}", "Date they got it", "Purchase date, the day a house was completed, or the day it came to them")
            + fld(f"c{n}", "What it cost them", "With stamp duty, registration or making charges. Leave blank if they "
                  "got it by gift, will or inheritance", "0")
            + fld(f"i{n}", "Improvements they paid for", "Additions or alterations, not repairs"))


def tools(ui):
    fs, sel, fld, date, opt = ui.fs, ui.sel, ui.fld, ui.date, ui.opt
    form = ('<div class="iac">'
            + fs("The asset and how it came to you",
                 sel("asset", "What is it?", [(i, t) for i, t, _ in ASSETS], pick="land")
                 + sel("route", "How did it come to you?", ROUTES, pick="inh")
                 + date("rdate", "Date it came to you", "The date of the gift, the death, the partition or the transfer")
                 + fld("tval", "Value that was taxed", "Only for a gift from a non-relative that was taxed as your income"))
            + fs("The previous owner", _owner(ui, 1, first=True),
                 "If they too got it by gift, will or inheritance, add the owner before them below")
            + opt("An earlier owner", _owner(ui, 2), "If the person before you did not buy it")
            + opt("One more earlier owner", _owner(ui, 3), "Optional")
            + opt("Cost not known, or held before 1 April 2001",
                  fld("fmvp", "Value on the day the previous owner got it", "Used when their cost can’t be found "
                      "(section 90(11)). From a registered valuer")
                  + fld("fmv01", "Fair market value on 1 April 2001", "If the previous owner got it before that date. "
                        "From a registered valuer")
                  + fld("sdv01", "Stamp duty value on 1 April 2001", "Land or a building only: the 2001 value can’t be "
                        "more than this"), "Optional")
            + fs("Your own spending and the sale",
                 fld("imp", "Improvements you paid for", "Additions or alterations since it came to you, not repairs")
                 + date("sdate", "Date you sold it or plan to", "Optional: to see how long it was held"))
            + "</div>")
    return [dict(
        slug=SLUG,
        group="invest", also=["family"], order=38,
        who=["inv", "home", "senior"],
        name="Inherited or gifted asset: what is my cost and holding date?",
        blurb="Got a house, gold or shares by gift, will or inheritance? Find the cost the Act gives you and the date your "
              "holding period starts.",
        keywords=["inherited property cost", "cost of inherited asset", "previous owner cost", "gifted property cost",
                  "holding period inherited property", "49(1)", "73(1)", "inherited gold cost", "inherited shares cost",
                  "fair market value 1 april 2001", "huf partition cost", "will property capital gain", "cost of acquisition gift"],
        h1="Inherited or gifted asset: what is my cost and holding date?",
        title="Cost and holding period of an inherited or gifted asset: section 73",
        desc="For a house, gold, art or shares you got by gift, will, inheritance or HUF partition: the deemed cost, "
             "holding start date and papers to keep.",
        lede="When you sell something you inherited or were given, the Act uses the cost paid by the last owner who bought "
             "it, and counts their years of holding as yours. Enter how it came to you and each earlier owner to see the "
             "cost, the date your holding period starts, when it turns long-term, and the papers to keep. This page "
             "works out no tax: it links to the calculator that does.",
        form=form,
        script="t/inherited-cost.js",
        scripts=["t/cii.js", "t/prop-lib.js"],
        layout="stack",
        data=dict(assets=[dict(id=i, name=t, lt=m) for i, t, m in ASSETS]),
        css=CSS,
        example={"asset": "land", "route": "inh", "rdate": "2022-08-10", "h1": "chain", "d1": "2009-03-01",
                 "h2": "buy", "d2": "1998-06-15", "c2": "400000", "fmv01": "650000", "sdv01": "600000",
                 "i1": "300000", "imp": "200000", "sdate": "2026-11-20"},
        empty="Pick the asset and how it came to you.",
        out_title="Your cost and holding period",
        related=["inherited-property", "long-term-holding-periods", "gifts-from-relatives"],
        next=[("property-capital-gains-calculator", "Work out the gain and tax on a property"),
              ("is-this-transfer-taxable", "Passing it on? Check if the transfer is taxed", "en"),  # round-77 is-this-transfer-taxable
              ("gold-egr-conversion-cost", "Turned gold into an electronic receipt? Cost and date", "en"),  # round-79 gold-egr-conversion-cost
              ("gift-tax-calculator", "Was the gift itself taxed?"),
              ("tax-after-a-death", "The final return of someone who died"),
              ("capital-gain-type-finder", "Is my gain short-term or long-term?"),
              ("personal-asset-sale-checker", "A car, jewellery or art: is the sale taxed?"),
              ("damaged-property-insurance-gain-calculator", "Insurance money for a destroyed asset"),  # round-65 damaged-property-insurance-gain-calculator
              ("tenancy-surrender-compensation-calculator", "Inherited a tenancy and giving it up? Tax on the money", "en"),  # round-65 tenancy-surrender-compensation-calculator
              ("huf-partition-checker", "Got it on an HUF partition? Is the partition recognised?", "en"),  # round-65 huf-partition-checker
              ("future-sale-proof-file", "Bought an asset instead? Build its sale proof file", "en"),  # round-67 future-sale-proof-file
              ("family-emergency-tax-file", "Write down where each family member’s papers are", "en")],  # round-66 family-emergency-tax-file
        assume="Information, not advice. For an individual, HUF or trust selling an asset that came to it by one of the "
               "routes listed. The cost and dates come from your answers; nothing is checked against records. It works "
               "out no gain or tax and applies no indexation.",
        sections=[
            ("The rule", ui.bullets([
                "If an asset came to you by gift, will, succession, inheritance or devolution, on the partition of an HUF, "
                "by transfer to a trust, or into an HUF from a member (section 99(3)), its cost is the cost for which the "
                "previous owner acquired it, plus improvements paid for by the previous owner or you (section 73(1) of the "
                "Income-tax Act, 2025, Table item 1; the old 49(1)).",
                "The previous owner is the last owner who acquired it in some other way, usually by buying or building it "
                "(section 73(2)(a)). If your father inherited a flat from his mother who bought it, the previous owner is "
                "your grandmother.",
                "The time the previous owner held it counts as yours (section 2(101)(c)(B)(I), the old 2(42A)). Land, "
                "houses, gold, art and unlisted shares are long-term after more than 24 months; listed shares and equity "
                "fund units after more than 12 months.",
                "If the previous owner got it before 1 April 2001, you can use its fair market value on that date instead "
                "of their cost (section 90(9)(b), the old 55(2)(b)); for land or a building that value is capped at the "
                "stamp duty value on that date, where there is one (section 90(10)). Only improvements from 1 April 2001 "
                "then count (section 90(1)(b)).",
                "If the previous owner’s cost can’t be found, the fair market value on the day they got it is used "
                "(section 90(11)).",
                "A gift from someone who is not a relative, taxed as your income when you got it, has as its cost the value "
                "that was taxed (section 73(1), Table item 17).",
            ])),
            ("Getting it is not taxed; selling it may be", "<p>Receiving an asset under a gift, will or partition is not a "
             "transfer (section 70(1)(a) and (b)), so no capital gain arises then. Gifts from relatives, and anything "
             "received under a will or by inheritance, are not taxed as income either; see the "
             + ui.tool("gift-tax-calculator", "gift tax calculator") + ". The gain arises when you sell, and the cost and "
             "dates on this page are the ones to use then.</p>"),
            ("Grey areas", ui.bullets([
                "<b>Owners in between.</b> When an asset passed through several hands by gift or inheritance, the Act names "
                "improvements by the previous owner and by you. Improvements paid for by owners in between are not named; "
                "this page shows them but leaves them out of the cost. Ask a chartered accountant if they are large.",
                "<b>The time in between.</b> This page counts the holding period from the day the previous owner got it, "
                "which is how section 2(101)(c) is usually read.",
                "<b>From a trust, as a beneficiary.</b> Receiving an asset from a trust is not one of the routes the Table "
                "names, so this page does not give a cost for it.",
                "<b>Indexation on inherited land.</b> For land or a building acquired before 23 July 2024, a resident may "
                "have a choice of rates with indexation. Which year indexation starts from has been argued; the "
                + ui.tool("property-capital-gains-calculator", "property capital gains calculator") + " shows it.",
                "<b>Listed shares bought before 1 February 2018.</b> Their cost can be stepped up to the 31 January 2018 "
                "price (section 90(7)); the "
                + ui.tool("share-capital-gains-calculator", "share capital gains calculator") + " works it out.",
            ])),
            ("A worked example", "<p>Ravi’s grandfather bought a flat on 15 June 1998 for ₹4,00,000. Ravi’s father "
             "inherited it on 1 March 2009 and spent ₹3,00,000 on an extra room; Ravi inherited it on 10 August 2022 and "
             "spent ₹2,00,000. The previous owner is the grandfather. He got it before 1 April 2001, so Ravi can use its "
             "value on that date, ₹6,50,000, capped at the stamp duty value of ₹6,00,000: ₹6,00,000 is higher than "
             "₹4,00,000. His father was an owner in between, so the page leaves out the ₹3,00,000 and flags it. Ravi’s "
             "cost is ₹6,00,000 + ₹2,00,000 = ₹8,00,000, and his holding runs from 15 June 1998: long-term. "
             "Enter his figures to see it.</p>"),
            ("Papers to keep", ui.bullets([
                "The previous owner’s purchase deed, invoice or contract note, and proof of payment.",
                "The gift deed, the will (with probate where it was needed), or a legal heir or succession certificate "
                "and the death certificate.",
                "For an HUF: the partition deed or memorandum, or the declaration putting the property into the family.",
                "For a trust: the trust deed and the transfer to it.",
                "Bills for improvements, with dates, by the previous owner and by you.",
                "A registered valuer’s report for the 1 April 2001 value, or for the value when the previous owner got "
                "it, and the stamp duty value on 1 April 2001 for land or a building.",
                "The record that moved it into your name: mutation of land records, society share certificate, or the "
                "transmission letter and demat statement for shares.",
            ])),
            ("Questions", ui.faq([
                ("Do I pay tax when I inherit something?", "No. Receiving it under a will or by inheritance is not a "
                 "transfer, and it is not taxed as income. Tax comes only when you sell it."),
                ("My mother gave me jewellery she inherited from her mother. Whose cost is it?", "Your grandmother’s, or "
                 "whoever last bought it, and their holding period counts as yours. If it was before 1 April 2001 you can "
                 "use its value on that date."),
                ("Nobody knows what my grandfather paid. What now?", "The value on the day he got it is used (section "
                 "90(11)). If he got it before 1 April 2001, the value on 1 April 2001 can be used instead; a registered "
                 "valuer can report either."),
                ("I am selling a car I inherited. Is it taxed?", "A car used at home is a personal effect and not a "
                 "capital asset: see the " + ui.tool("personal-asset-sale-checker", "personal asset sale checker") + "."),
                ("Is my data sent anywhere?", "No. Everything runs in your browser; nothing is uploaded."),
            ])),
        ],
        sources=[ACT, FA],
        verified=VERIFIED,
    )]
