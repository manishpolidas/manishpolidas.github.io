"""Damaged property insurance gain calculator: tax on insurance money received when a capital asset is damaged or
destroyed by a flood, an earthquake, a riot, a fire or an explosion, or enemy action. It decides whether section 67(2)
applies, then works out the gain or loss, whether it is short-term or long-term, the tax year it is taxed in and the
extra tax through TB.tax (static/t/prop-lib.js). English only (owner, 26 Dec 2026).
Script: static/t/insurance-gain.js. Tests: tests/insurance_gain.json.

Read on 2026-12-26 in the Gazette text of the Income-tax Act, 2025 (egazette 265620, local copy):
  - section 67(2) (Gazette pages 104 to 105): "Irrespective of anything contained in sub-section (1), if a person
    receives during any tax year any money or other assets under an insurance from an insurer on account of damage to,
    or destruction of, any capital asset, as a result of circumstances mentioned in sub-section (3), then,-- (a) any
    profits or gains arising from receipt of such money or other assets shall be chargeable to income-tax under the head
    'Capital gains' and shall be deemed to be the income of such person of the tax year in which such money or other
    asset was received; and (b) for the purposes of section 72, the value of any money or the fair market value of other
    assets on the date of such receipt shall be deemed to be the full value of the consideration received or accruing as
    a result of the transfer of such capital asset."
  - section 67(3) (page 105): "(a) flood, typhoon, hurricane, cyclone, earthquake or any other convulsion of nature; or
    (b) riot or civil disturbance; or (c) accidental fire or explosion; or (d) action by an enemy or action taken in
    combating an enemy (whether with or without a declaration of war)." 67(4): "insurer" as in section 2(9) of the
    Insurance Act, 1938.
  - section 72(1) (page 117): full value of the consideration less "(a) expenditure incurred wholly and exclusively in
    connection with such transfer; and (b) the cost of acquisition of the asset and the cost of any improvement thereto."
  - section 66(13)(a) (page 101): "moneys payable" for a depreciated tangible asset include "any insurance, salvage or
    compensation moneys payable in respect thereof" (the block rules, left to the business asset sale calculator).
  - section 2(22) (pages 5 to 6): a capital asset does not include stock in trade or personal effects; personal effects
    are movable property held for personal use, excluding jewellery, drawings, paintings, sculptures and any work of art.
  - section 2(101)(a) (the Gazette page that starts clause (98)): short-term if held "for not more than twenty-four months immediately preceding the date
    of its transfer".
  - section 197(1) and (3) (pages 221 to 222): long-term gains "at the rate of 12.5%"; for a resident individual's land
    or building acquired before 23 July 2024 the excess over tax at 20% with indexed cost is ignored. Rates are read
    from static/tax.js (SPECIAL ltcg112, ltcg112idx), the index from static/t/cii.js.
  - section 90(9) (page 136): an asset held before 1 April 2001, cost or the fair market value on that date at option.
  - Finance Act, 2026 (egazette 271439): amends section 66 only in clause (4); sections 67, 72, 90 and 197 and clauses
    (22) and (101) of section 2 are not amended (section 35 amends only clauses (32) and (40) of section 2).
Not confirmed, hedged on the page: the day the holding period ends for a section 67(2) receipt (the page counts to the
day of the damage and flags when the day of receipt would give the other answer); the cost to set against the money
when an asset is only damaged; whether a loss by theft, a road accident or another cause outside 67(3), or money from
someone other than an insurer, is taxed in some other way; whether the reinvestment exemptions (sections 82, 86) can be
claimed on a 67(2) gain; indexation to the year of receipt with improvements not indexed. Old number 45(1A) for 67(2)
is the usual mapping; the 1961 text was not re-read.
"""

from taxjs import F

VERIFIED = "2026-12-26"
LTR = f"{F.special['ltcg112'] * 100:g}%"
IDXR = f"{F.special['ltcg112idx'] * 100:g}%"
SLUG = "damaged-property-insurance-gain-calculator"

# id, label, class: "bld" a building (immovable, never a personal effect); "pe" a personal effect when held for
# personal use; "jw" never a personal effect (jewellery, art).
ITEMS = [
    ("house", "A house, flat, shop or other building", "bld"),
    ("car", "Car, scooter or motorcycle", "pe"),
    ("home", "Furniture, appliances or other household goods", "pe"),
    ("gadget", "Phone, laptop, camera or other gadget", "pe"),
    ("jewel", "Jewellery: gold, silver or platinum ornaments, precious stones", "jw"),
    ("art", "A painting, drawing, sculpture or other work of art", "jw"),
    ("machine", "Machinery, equipment or a vehicle used in a business", "pe"),
    ("other", "Something else you can move", "pe"),
]

# id, label, short name used in a sentence, listed in section 67(3)
CAUSES = [
    ("nature", "Flood, cyclone, earthquake or other natural calamity", "a natural calamity", True),
    ("riot", "Riot or civil disturbance", "a riot or civil disturbance", True),
    ("fire", "Accidental fire or explosion", "an accidental fire or explosion", True),
    ("enemy", "Enemy action, or action against an enemy", "enemy action", True),
    ("theft", "Theft or burglary", "theft", False),
    ("accident", "Road accident or other collision", "an accident", False),
    ("othercause", "Something else", "another cause", False),
]

ACT = ("Income-tax Act, 2025: section 67(2) to (4), Gazette pages 104 to 105; 72(1), page 117; 66(13), page 101; 2(22), "
       "pages 5 to 6; 2(101), the page that starts clause (98); 90(9), page 136; 197(1) and (3), pages 221 to 222",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026: section 41 amends only clause (4) of section 66; sections 67, 72 and 197 are not amended",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")

CSS = ".dpi .seg button{white-space:normal;height:auto;min-height:40px;padding:6px 8px;line-height:1.25}"


def tools(ui):
    from tools.property import _person
    fs, seg, sel, fld, chk, date, opt = ui.fs, ui.seg, ui.sel, ui.fld, ui.chk, ui.date, ui.opt
    form = ('<div class="dpi">'
            + fs("What was damaged",
                 sel("item", "The asset", [(i, t) for i, t, _ in ITEMS], pick="house")
                 + seg("use", "How you held it",
                       [("personal", "Used by me or my family"), ("invest", "Kept as an investment"),
                        ("biz", "Used in my business or profession"), ("stock", "Stock: I deal in these")],
                       "A house you live in or let out is still a capital asset")
                 + chk("dep", "I claimed depreciation on it", "Only for something used in your business or profession")
                 + seg("extent", "Damaged or destroyed", [("full", "Destroyed"), ("part", "Damaged")]))
            + fs("What happened and who paid",
                 sel("cause", "The cause", [(i, t) for i, t, _, _ in CAUSES], pick="fire")
                 + seg("payer", "Who paid", [("insurer", "An insurance company"), ("other", "Someone else")],
                       "Government relief or compensation from the person who caused it is someone else")
                 + date("ddate", "Date of the damage", "The day of the fire, flood or other event")
                 + date("rdate", "Date you received the money", "Decides the tax year it is taxed in")
                 + fld("pay", "Insurance money received", "Add the market value of anything the insurer gave instead "
                       "of money, on the day you got it", "25,00,000"))
            + fs("How you got it and what it cost",
                 seg("acq", "How you got it", [("buy", "Bought or built it"), ("gift", "Gift, will or inheritance")])
                 + date("bdate", "Date you bought it", "Gift, will or inheritance: the date the previous owner got it")
                 + fld("cost", "What it cost", "For a building, the cost of the building alone, not the land. Gift, will "
                       "or inheritance: what the previous owner paid", "15,00,000")
                 + fld("imp", "Improvements", "Spending that added to it, such as an extra floor. Not repairs or upkeep")
                 + opt("Owned before 1 April 2001",
                       fld("fmv01", "Fair market value on 1 April 2001", "From a registered valuer. It replaces the cost if "
                           "higher"), "Optional"))
            + _person(ui)
            + "</div>")
    return [dict(
        slug=SLUG,
        group="invest", also=["money"], order=40,
        who=["inv", "home", "senior"],
        name="Is the insurance money for my damaged house or asset taxed?",
        blurb="A fire, flood, earthquake or riot damaged your house, jewellery or other asset and the insurer paid? See if "
              "section 67(2) taxes it, the gain or loss and the year.",
        keywords=["insurance claim capital gain", "fire insurance claim tax", "flood insurance claim tax",
                  "insurance money destroyed asset", "section 67(2)", "45(1A)", "insurance claim taxable",
                  "house damaged insurance tax", "earthquake insurance claim tax", "riot damage insurance tax",
                  "jewellery insurance claim tax", "car insurance claim taxable"],
        h1="Is the insurance money for my damaged house or asset taxed?",
        title="Insurance money for a damaged or destroyed asset: capital gain, section 67(2)",
        desc="A fire, flood, earthquake or riot damaged your house, jewellery or other asset? See if the insurance money is "
             "a capital gain, the tax and the year it is taxed.",
        lede="When an insurer pays for a capital asset damaged or destroyed by a flood, cyclone or earthquake, a riot, an "
             "accidental fire or explosion, or enemy action, the money can be a capital gain, taxed in the year you "
             "receive it. Pick the asset, the cause and who paid to see whether that rule applies; then add the dates "
             "and amounts to see the gain or loss and the tax.",
        form=form,
        script="t/insurance-gain.js",
        scripts=["t/cii.js", "t/prop-lib.js"],
        layout="stack",
        data=dict(items=[dict(id=i, name=t, cls=c) for i, t, c in ITEMS],
                  causes=[dict(id=i, name=t, short=s, listed=l) for i, t, s, l in CAUSES]),
        css=CSS,
        example={"item": "house", "use": "personal", "extent": "full", "cause": "fire", "payer": "insurer",
                 "ddate": "2026-05-20", "rdate": "2026-11-10", "pay": "2500000", "acq": "buy", "bdate": "2018-06-15",
                 "cost": "1500000", "salary": "1500000", "res": "res", "regime": "new"},
        empty="Pick the asset, the cause and who paid.",
        out_title="Insurance money: taxed or not",
        related=["long-term-holding-periods", "carry-forward-losses"],
        next=[("property-capital-gains-calculator", "Work out the gain and tax on a property sale"),
              ("personal-asset-sale-checker", "Is my car, jewellery or art a capital asset?"),
              ("capital-gain-type-finder", "Is my gain short-term or long-term?"),
              ("loss-carry-forward-register", "Keep track of a capital loss"),
              ("inherited-gifted-asset-cost-finder", "Cost and date of an inherited or gifted asset"),
              ("business-asset-sale-calculator", "A depreciated business asset")],
        assume="Information, not advice. For a resident or non-resident individual who receives the insurance money in tax "
               "year 2026-27 (1 April 2026 to 31 March 2027). Whether an item was held for personal use is a question of "
               "fact that this page takes from your answer. The holding period is counted to the day of the damage. Tax "
               "is the extra tax the gain adds to your other income, with cess, from this site’s tax tables. A loss is "
               "shown, not set off.",
        sections=[
            ("The rule", ui.bullets([
                "If you receive money or other assets “under an insurance from an insurer on account of damage to, or "
                "destruction of, any capital asset”, the gain is a capital gain (section 67(2) of the Income-tax Act, "
                "2025, the old 45(1A)).",
                "Only these causes count (section 67(3)): flood, typhoon, hurricane, cyclone, earthquake or any other "
                "convulsion of nature; riot or civil disturbance; accidental fire or explosion; action by an enemy or "
                "action taken in combating an enemy.",
                "It is taxed in the tax year the money or asset is received, not the year of the damage (section "
                "67(2)(a)).",
                "The money, plus the market value of anything given instead on the day received, is the sale price; the "
                "cost and improvements are deducted as on a sale (sections 67(2)(b) and 72(1)).",
                "Held more than 24 months: long-term, taxed at the rate in section 197. Otherwise short-term, at your "
                "slab rates (section 2(101)).",
            ])),
            ("When it does not apply", ui.bullets([
                "<b>Your own car, furniture, appliances or phone.</b> Things you use at home are personal effects, not "
                "capital assets (section 2(22)), so the claim is not a capital gain. Jewellery and art are never "
                "personal effects. The " + ui.tool("personal-asset-sale-checker", "personal asset sale checker")
                + " explains the same line for a sale.",
                "<b>Theft, a road accident or another cause</b> not in the list above. Section 67(2) does not cover it; "
                "whether it is taxed some other way is not settled by the text this page read.",
                "<b>Money from someone other than an insurer</b>, such as government relief or compensation from the "
                "person who caused the damage.",
                "<b>A business asset you depreciated.</b> The insurance money is part of the “moneys payable” for the "
                "block of assets (section 66(13)(a)): use the "
                + ui.tool("business-asset-sale-calculator", "business asset sale calculator") + ".",
                "<b>Stock in trade.</b> The claim is business income.",
            ])),
            ("Not settled, so check", ui.bullets([
                "<b>The holding period.</b> The Act counts it to the date of transfer and does not say which day that "
                "is for an insurance receipt. This page counts to the day of the damage and tells you when the day of "
                "receipt would give the other answer.",
                "<b>Part damage.</b> The Act does not say how much of the cost to set against the money when an asset is "
                "only damaged. This page deducts the cost you enter.",
                "<b>Indexation for a building.</b> For a resident’s building acquired before 23 July 2024 the page also "
                "works out " + IDXR + " with indexation, indexed to the year the money is received, and shows the lower tax.",
                "<b>Reinvestment.</b> Whether buying a new house or bonds with the money can save the tax is not worked "
                "out here.",
            ])),
            ("A worked example", "<p>Ravi built a shop for ₹15,00,000 in June 2018. An accidental fire destroyed it on "
             "20 May 2026, and the insurer paid ₹25,00,000 on 10 November 2026. Section 67(2) applies: the gain of "
             "₹10,00,000 is taxed in tax year 2026-27. He held it more than 24 months, so it is long-term. As a resident "
             "with a building acquired before 23 July 2024, he pays the lower of " + LTR + " without indexation and " + IDXR + " with "
             "indexation. Enter his figures to see it.</p>"),
            ("Questions", ui.faq([
                ("My car was damaged in a flood and the insurer paid. Is it taxed?", "Not if you used the car yourself: it "
                 "is a personal effect, not a capital asset, so section 67(2) does not apply and there is no capital "
                 "gain."),
                ("The damage was in one year and the money came the next. Which year is it taxed?", "The year the money "
                 "was received (section 67(2)(a))."),
                ("The insurer paid less than my cost. Is that a loss?", "If section 67(2) applies, yes: a capital loss. A "
                 "long-term loss can be set off only against long-term gains; a short-term loss against any capital gain. "
                 "Track it in the " + ui.tool("loss-carry-forward-register", "loss carry-forward register") + "."),
                ("My inherited jewellery was destroyed in a fire. What is my cost?", "The previous owner’s cost, and their "
                 "holding period counts as yours: the "
                 + ui.tool("inherited-gifted-asset-cost-finder", "inherited or gifted asset cost finder") + " works it out."),
                ("Is a health or life insurance claim covered here?", "No. This page is for insurance on property; health "
                 "and life insurance money have their own rules."),
                ("Is my data sent anywhere?", "No. The sum runs in your browser; nothing is uploaded."),
            ])),
        ],
        sources=[ACT, FA],
        verified=VERIFIED,
    )]
