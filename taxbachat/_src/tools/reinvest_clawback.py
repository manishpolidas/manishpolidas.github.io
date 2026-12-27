"""Reinvestment clawback checker (round 76, English only): what happens to a gain kept out of tax when the new house,
farmland or bonds are sold early, bonds are pledged, or another house is bought or built, against waiting until the
period ends. lock-in-break-tax-checker (tools/lock_in_break.py) covers the new house in brief, with the home-loan
deductions; bonds, farmland, loans and a second house are only here. Script: static/t/reinvest-clawback.js.
Tests: tests/reinvest_clawback.json.

Read on 27 December 2026 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - Section 82(1)(i), (ii) (pages 126 to 127) and 83(1)(i), (ii) (page 128): on a transfer of the new asset "within
    three years of its purchase or construction, the cost shall be nil", or "reduced by the amount of the capital gains".
  - Section 85(3) (page 129): bonds "transferred or converted (otherwise than by transfer) into money within five years
    of its acquisition ... deemed to be income chargeable as long-term capital gains in the tax year of its transfer or
    conversion"; 85(4) (page 130): "Any loan or advance taken on the security of the new asset".
  - Section 86(5) to (7) (page 131): another house within two years (bought) or three (built), and the new house
    transferred within three years: gains "charged as long-term capital gains of the tax year in which" it happens.
  - Section 2(101)(a) (Gazette page 20): "held by an assessee for not more than twenty-four months".
  - Section 197(1)(b), (3) (page 221): 12.5%; the 20% comparison for land or building acquired before 23 July 2024.
  - Section 536(2)(h) (page 492), as substituted by the Finance Act, 2026, section 122: 1961 Act relief carried over.
Finance Act, 2026: no amendment of sections 82, 83, 85, 86 or 197 found.
Hedged on the page: a part sale of bonds; a home loan or mortgage on the new house; 86(5) against 86(6); the
anniversary day itself; the date a built house is held from."""

SLUG = "reinvestment-clawback-checker"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025 (Gazette of India, Extraordinary, Part II, Section 1): sections 82, 83, 85 and 86, new asset "
       "sold early or another house bought (Gazette pages 126 to 131); section 197, rate on long-term gains (pages 221 to "
       "222); section 536(2)(h), relief given under the 1961 Act (page 492) (e-Gazette)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026, section 122: section 536(2)(h) of the 2025 Act substituted (e-Gazette)",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")


def tools(ui):
    fs, fld, seg, sel, datef = ui.fs, ui.fld, ui.seg, ui.sel, ui.date
    form = (
        fs("The relief you took",
           sel("kind", "How you kept the gain out of tax", [
               ("house", "Sold a house, got a new house"), ("other", "Sold shares, land or another asset, got a house"),
               ("bonds", "Sold land or a building, bought capital gain bonds"),
               ("farm", "Sold farmland, bought more farmland")], pick="house")
           + fld("ex", "Gain kept out of tax", "The exemption claimed in that return", "40,00,000")
           + datef("adate", "Date you got the new asset", "Bought, or the day building finished"))
        + fs("What happens now",
             sel("ev", "The event", [
                 ("sell", "Sell the new house, land or bonds"), ("loan", "Take a loan on their security"),
                 ("buy2", "Buy another house"), ("build2", "Build another house")], pick="sell")
             + datef("edate", "Date of the event", "Leave blank for today")
             + fld("cost", "Cost of the new house or land", "With stamp duty. Not needed for bonds", "60,00,000")
             + fld("price", "Its sale price", "After selling costs. Only if you sell it", "75,00,000")
             + datef("sdate", "Date of the first sale", "Only if you buy or build another house"))
        + ui.opt("The tax on it",
                 fld("ti", "Other taxable income that year", "After deductions, without these gains", "10,00,000")
                 + seg("rg", "Your regime", [("new", "New"), ("old", "Old")], p="regime")
                 + fld("age", "Your age", "Matters only in the old regime", "45", p="age")
                 + seg("res", "Resident in India?", [("res", "Yes"), ("nri", "No")],
                       "Only a resident can use the basic exemption against the gain")))
    return [dict(
        slug=SLUG,
        group="invest", also=["money"], order=35, who=["home", "landlord", "inv", "farmer"],
        name="Reinvestment clawback checker",
        title=f"Selling the new house or bonds early: tax, FY {ui.TAX_YEAR}",
        blurb="Saved capital gains tax with a new house or bonds? See what comes back into tax if you sell, pledge or buy "
              "another house too soon, and the safe date.",
        keywords=["sell new house within 3 years", "54 exemption reversed", "54f exemption withdrawn", "54ec bonds loan",
                  "54ec bonds sold before 5 years", "54f second house", "capital gain exemption withdrawn", "clawback",
                  "82", "85", "86"],
        h1="Reinvestment clawback checker",
        desc=f"Selling a new house or capital gain bonds early? The reinvestment clawback checker shows the gain taxed back, "
             f"the tax and the safe date, FY {ui.TAX_YEAR}.",
        lede="A gain you kept out of tax by buying a house, farmland or bonds can come back if you sell too soon, borrow "
             "against the bonds or buy another house. Enter the dates and amounts to see the tax now, and after the safe "
             "date. Nothing leaves your browser.",
        form=form, script="t/reinvest-clawback.js", layout="stack",
        example={"kind": "house", "ex": "4000000", "adate": "2025-06-01", "ev": "sell", "edate": "2027-01-15",
                 "cost": "6000000", "price": "7500000", "ti": "1000000", "rg": "new", "res": "res"},
        empty="Enter the gain you kept out of tax and the dates to see whether it comes back.",
        out_title="Does the gain come back?",
        related=["section-54-new-house", "section-54f-house-from-any-asset", "section-54ec-bonds",
                 "section-54b-agricultural-land"],
        next=[("cgas-unused-balance-tax", "Money left in a Capital Gains Account? The tax on it", "en"),
              ("lock-in-break-tax-checker", "Other lock-ins: home loan principal, policies, deposits"),
              ("reinvestment-deadline-tracker", "All the last dates, with a calendar file"),
              ("capital-gains-exemption-calculator", "Plan a house or bonds for a new gain")],
        assume=f"Information, not advice. For an individual or HUF. Tax is the extra tax these gains add to your other income, "
               f"with surcharge and cess, at {ui.TAX_YEAR} rates. Property held 24 months or less is taxed at slab rates; "
               "a long-term gain at 12.5%. A built house is counted from the day it was finished. Losses are shown, not set off.",
        sections=[
            ("What brings the gain back", ui.table(["Relief", "Event", "Period", "What is taxed"], [
                ["House for a house (82, old 54)", "New house sold", "Three years from getting it", "The sale, with its cost cut by the old gain"],
                ["Farmland (83, old 54B)", "New land sold", "Three years from buying it", "The sale, with its cost cut by the old gain"],
                ["Bonds (85, old 54EC)", "Sold, turned into money or pledged for a loan", "Five years from buying them", "The old gain, as long-term"],
                ["House for another asset (86, old 54F)", "New house sold", "Three years from getting it", "The old gain, as long-term, plus the gain on this sale"],
                ["House for another asset (86, old 54F)", "Another house bought or built", "Two years (bought) or three (built) from the first sale", "The old gain, as long-term"],
            ])),
            ("Why the date matters twice", ui.bullets([
                "Under section 82 or 83 the old gain comes back through the cost of the new property. If you have held it for "
                "24 months or less, the whole of that is a short-term gain at your slab rate.",
                "Between 24 months and three years the cost is still cut, but the gain is long-term.",
                "After the period, the full cost counts and only the new property's own gain is taxed.",
            ])),
            ("Questions", ui.faq([
                ("Can I take a loan against 54EC bonds?", "Not in the first five years without tax. Section 85 (old 54EC) treats "
                 "the bonds as turned into money on the date of the loan."),
                ("Does buying a second house matter if I sold a house?", "No. That bar is only for relief on another asset, "
                 "such as shares or land."),
                ("Does gifting the new house count?", "The sections speak of a transfer, not only a sale. A gift is not worked "
                 "out here; ask your adviser first."),
                ("Is anything I type saved?", "Only in this browser, so the page remembers your figures; Start again "
                 "clears them."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body.",
        sources=[ACT, FA], verified=VERIFIED,
    )]
