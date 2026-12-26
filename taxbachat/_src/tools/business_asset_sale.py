"""Depreciation and sale of a business asset: one block of assets through tax year 2026-27. Opening written-down
value, assets bought (with the date each was first put to use), the sale price and selling expenses give the year's
depreciation (section 33(3) and (4)), the closing written-down value (section 41(1)(c)) and any short-term capital gain
or loss on the block (section 74(2) and (3)) of the Income-tax Act, 2025. Rates as tools/business_capex.py (Appendix I
of the Income-tax Rules, 2026). Script: static/t/biz-asset-sale.js. See _src/TOOLS.md."""

from tools.business_capex import BLOCKS, RULE as CAPEX

SLUG = "business-asset-sale-calculator"
VERIFIED = "2026-12-25"

ACT = ("Income-tax Act, 2025 as published in the Gazette of India (Extraordinary, Part II, Section 1): section 33(3) and "
       "(4), depreciation, Gazette pages 55 to 56; section 41(1)(c), written down value of a block, Gazette pages 69 to "
       "70; section 72, Gazette page 117; section 74(2) and (3), capital gains on depreciable assets, Gazette page 123 "
       "(e-Gazette)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026 (G.S.R. 198(E), 20 March 2026): rule 25 and Appendix I, table of rates at which "
         "depreciation is admissible (Income Tax Department)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")

# The figures of the law the script uses, all from tools/business_capex.py (sections 33(4) and the tax year).
RULE = dict(halfDays=CAPEX["halfDays"], halfPct=CAPEX["halfPct"], yFrom=CAPEX["yFrom"], yTo=CAPEX["yTo"])
# The blocks with a set rate (Appendix I); a typed rate is left to the capital spending calculator.
SALE_BLOCKS = [dict(k=b["k"], rate=b["rate"]) for b in BLOCKS if b["rate"]]
NAMES = {b["k"]: b["name"] for b in BLOCKS}

CSS = (".bas-w .seg button{white-space:normal;height:auto;min-height:40px;padding:6px 8px;line-height:1.25}")


def tools(ui):
    fld, fs, seg, sel, date = ui.fld, ui.fs, ui.seg, ui.sel, ui.date
    R = RULE
    form = ('<div class="bas-w">'
            + fs("The block of assets",
                 sel("block", "Kind of asset (its depreciation rate)", [(b["k"], NAMES[b["k"]]) for b in SALE_BLOCKS],
                     "Rates from Appendix I of the Income-tax Rules, 2026")
                 + fld("open", "Written-down value on 1 April 2026",
                       "The block’s value at the start of the year: last year’s closing value, after its depreciation"))
            + fs("Bought during the year",
                 fld("a1", "First asset bought: cost", "What it cost, with freight and installation")
                 + date("d1", "Date it was first put to use", "Between 1 April 2026 and 31 March 2027")
                 + fld("a2", "Second asset bought: cost", "Leave blank if none")
                 + date("d2", "Date the second asset was first put to use"))
            + fs("Sold during the year",
                 fld("sale", "Sale price", "What you got for the assets of this block you sold, with any scrap value")
                 + fld("exp", "Selling expenses", "Brokerage, transport and other costs of the sale only")
                 + seg("left", "Is anything left in the block after the sale?",
                       [("some", "Yes, some assets remain"), ("none", "No, all were sold")]))
            + "</div>")
    return [dict(
        slug=SLUG,
        group="business", order=47, rbar=True, who=["biz"],
        name="Business asset sale and depreciation calculator",
        blurb="The year’s depreciation on a block of assets, its closing value, and the short-term gain when you sell "
              "machinery, a car or a computer used in business.",
        keywords=["depreciation", "sale of business asset", "sale of machinery", "sale of car used in business",
                  "block of assets", "written down value", "wdv", "short-term capital gain", "depreciable asset",
                  "section 50", "section 74", "section 41", "section 33", "180 days", "half rate", "block ceases"],
        h1="Business asset sale and depreciation calculator",
        title="Sale of a business asset: depreciation, closing value and short-term gain",
        desc="Depreciation, closing written-down value and short-term capital gain on a block of business assets you "
             "bought into or sold from in 2026-27, under section 74.",
        lede="Enter the block’s value at the start of the year, what you bought and when you started using it, and what "
             "you sold. See the year’s depreciation, the value carried to next year, and any short-term capital gain or "
             "loss on the sale.",
        form=form,
        script="t/biz-asset-sale.js",
        css=CSS,
        data=dict(rule=R, blocks=SALE_BLOCKS),
        example={"block": "pm15", "open": "800000", "a1": "200000", "d1": "2026-06-15", "a2": "100000",
                 "d2": "2027-01-10", "sale": "150000", "exp": "10000", "left": "some"},
        empty="Enter the block’s value, an asset you bought or a sale.",
        out_title="Your block of assets",
        related=["depreciation-and-the-180-day-rule", "additional-depreciation-on-new-machinery"],
        next=[("business-capex-tax-calculator", "Tax saved on new machinery"),
              ("business-expense-calculator", "Business expense calculator"),
              ("advance-tax-calculator", "Work out your advance tax"),
              ("partner-exit-capital-gain-calculator", "Asset handed to a leaving partner? The firm’s gain", "en")],  # round-65 partner-exit-capital-gain-calculator
        assume="One block, tax year 2026-27, normal depreciation only (no additional depreciation), the asset used only "
               "for business, and the business run on books, not presumptive tax. Days are counted from the day an "
               "asset was first used to 31 March 2027, both days included.",
        sections=[
            ("How it works", ui.steps([
                ("Depreciation on the block", "Assets of one kind form a block, written off at its rate on the "
                 "written-down value (section 33(3), rule 25 and Appendix I). An asset bought in the year and used for "
                 f"less than {R['halfDays']} days gets half the rate that year (section 33(4))."),
                ("A sale lowers the block", "The sale price, with any scrap value, comes off the block’s value, but not "
                 "below nil (section 41(1)(c)). We take it first from the value at the full rate, then from the assets "
                 "at half the rate, as the return’s depreciation schedule has done; check this with your tax adviser."),
                ("Sold for more than the block", "If the sale price is more than the opening value, the assets bought "
                 "in the year and the selling expenses together, the excess is a short-term capital gain, however long "
                 "you held the assets (section 74(2))."),
                ("The block ends", "If every asset of the block is sold, there is no depreciation that year. The sale "
                 "price less the selling expenses, the opening value and the year’s additions is a short-term capital "
                 "gain, or a short-term capital loss (section 74(3))."),
            ])),
            ("A worked example", "<p>A block of 15% machinery is worth ₹8,00,000 on 1 April 2026. A ₹2,00,000 machine "
             "is used from 15 June 2026 (290 days) and a ₹1,00,000 one from 10 January 2027 (81 days). An old machine "
             "is sold for ₹1,50,000 with ₹10,000 of expenses.</p>" + ui.bullets([
                 "Full rate: ₹8,00,000 + ₹2,00,000 − ₹1,50,000 = ₹8,50,000 × 15% = ₹1,27,500.",
                 "Half rate: ₹1,00,000 × 7.5% = ₹7,500, so ₹1,35,000 of depreciation.",
                 "Value on 31 March 2027: ₹9,50,000 − ₹1,35,000 = ₹8,15,000.",
                 "No gain: the sale price is less than the block’s value.",
             ])),
            ("Questions", ui.faq([
                ("Why is a machine owned for ten years a short-term asset?", "Section 74 treats every gain on a block "
                 "of depreciated assets as short-term, so there is no long-term rate on it."),
                ("Do selling expenses lower the block’s value?", "No. Only the sale price comes off the block "
                 "(section 41(1)(c)). The expenses count only when working out a gain (section 74(2)(a))."),
                ("What about additional depreciation?", "Not included here. See the "
                 f"{ui.tool('business-capex-tax-calculator', 'calculator for new machinery')}."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body. Depreciation is claimed "
              "only up to the year’s profit, and the rest carries forward (section 33(11)). A company, a power "
              "undertaking on straight-line depreciation, an asset used partly for business, or a slump sale should "
              "see a chartered accountant.",
        sources=[ACT, RULES],
        verified=VERIFIED,
    )]
