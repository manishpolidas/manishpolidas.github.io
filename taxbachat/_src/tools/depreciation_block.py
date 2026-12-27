"""Depreciation block register (round 70, English only): several blocks of assets through tax year 2026-27 under
the Income-tax Act, 2025. For each block: the opening written-down value, up to two assets bought with the date each
was first put to use, the sale price and selling expenses, and whether the block ended. Gives the year's normal
depreciation (section 33(3) and (4)), additional depreciation on new machinery where the reader ticks that the
conditions are met (section 33(8) and (9)), the closing written-down value (section 41(1)(c)), and a short-term
capital gain or loss on a block sold out or sold above its value (section 74(2) and (3)). The rows are kept in this
browser (the site's autosave) with a visible Clear button. The arithmetic of one block follows
static/t/biz-asset-sale.js (tools/business_asset_sale.py); rates, the 180 days, 50% and the additional-depreciation
percentages come from tools/business_capex.py. Script: static/t/dep-block.js. Tests: tests/depreciation_block.json.
CSS prefix: dbr-.

Read again on 27 December 2026 in the Gazette text of the Act (egazette 265620): section 33(3) and (4) (pages 55 to
56: "restricted to 50% of the prescribed rate" where an asset is acquired in the year and "put to use ... for less
than one hundred and eighty days in that tax year"); section 33(8) and (9) (pages 56 to 57: additional depreciation
for a manufacturer or power business on new machinery or plant, not used before by anyone, not in an office or
residence, not an office appliance or road transport vehicle; "20% of the actual cost", or "10% ... if ... put to use
for less than one hundred and eighty days ... and 10% ... in the immediately succeeding tax year"); section 41(1)(c)
(pages 69 to 70); section 74(2) and (3) (page 123: the excess over expenses, opening value and additions "shall be
deemed to be capital gains arising from the transfer of short-term capital assets"); section 202(2)(a)(vi) (page 227:
no deduction under section 33(8) in the new regime). The brief named sections 66 and 72: section 66 is the
interpretation clause of Part D and section 72 the mode of computing capital gains, which section 74 modifies for
depreciable assets, so the page cites section 74. Income-tax Rules, 2026: rule 25(1) and Appendix I (rates, through
tools/business_capex.py BLOCKS) and rule 25(2) (the 40% ceiling for an individual or HUF in the new regime; no block
on this page has a higher rate). Finance Act 2026 does not amend sections 33, 41 or 74 (searched fa26/fact.html).
Not settled in the Act, hedged on the page: the order in which a sale is taken off full-rate and half-rate value (the
return's depreciation schedule's order, as tools/business_asset_sale.py); whether the deferred 10% of additional
depreciation is still allowed when the block has ended or is nil."""

from tools.business_capex import BLOCKS, RULE as CAPEX

SLUG = "depreciation-block-calculator"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025 (Gazette of India, Extraordinary, Part II, Section 1): section 33(3), (4), (8) and (9), "
       "depreciation and additional depreciation, Gazette pages 55 to 57; section 41(1)(c), written down value, pages "
       "69 to 70; section 74(2) and (3), depreciable assets, page 123; section 202(2)(a)(vi), page 227 (e-Gazette)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026 (G.S.R. 198(E), 20 March 2026): rule 25 and Appendix I, table of rates at which "
         "depreciation is admissible (Income Tax Department)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")

RULE = dict(halfDays=CAPEX["halfDays"], halfPct=CAPEX["halfPct"], addFull=CAPEX["addFull"], addHalf=CAPEX["addHalf"],
            yFrom=CAPEX["yFrom"], yTo=CAPEX["yTo"], most=8)
DEP_BLOCKS = [dict(k=b["k"], rate=b["rate"], pm=b["pm"], name=b["name"]) for b in BLOCKS if b["rate"]]

CSS = (".dbr-t{width:100%;border-collapse:collapse;margin:6px 0}.dbr-t th,.dbr-t td{padding:4px 6px;text-align:start;"
       "border-bottom:1px solid var(--line,#ddd);vertical-align:top}.dbr-t td.n{text-align:end;white-space:nowrap}"
       ".dbr-l{margin:6px 0 0;padding-inline-start:20px}.dbr-c{margin:4px 0 0}")


def tools(ui):
    fld, fs, seg, sel, chk, date = ui.fld, ui.fs, ui.seg, ui.sel, ui.chk, ui.date
    R = RULE
    row = (sel("blk_{i}", "Kind of asset (its depreciation rate)", [(b["k"], b["name"]) for b in DEP_BLOCKS],
               "Rates from Appendix I of the Income-tax Rules, 2026")
           + fld("open_{i}", "Written-down value on 1 April 2026", "Last year’s closing value for this block")
           + fld("a1_{i}", "Asset bought in the year: cost", "With freight and installation; blank if none")
           + date("d1_{i}", "Date it was first put to use")
           + fld("a2_{i}", "Second asset bought: cost", "Blank if none")
           + date("d2_{i}", "Date the second asset was first put to use")
           + fld("sale_{i}", "Sale price of assets sold from this block", "With any scrap value")
           + fld("exp_{i}", "Selling expenses", "Brokerage, transport and other costs of the sale")
           + chk("end_{i}", "Every asset of this block was sold", "The block ends this year")
           + chk("new_{i}", "The assets bought are new machinery that qualifies for additional depreciation",
                 "Only for a manufacturer or a power business: see the conditions below")
           + fld("carry_{i}", "Additional depreciation held over from 2025-26",
                 f"The other {R['addHalf']}% on new machinery used under {R['halfDays']} days last year"))
    form = (fs("Your business",
               seg("reg", "Tax regime for 2026-27", [("new", "New regime"), ("old", "Old regime")],
                   "Additional depreciation is not allowed in the new regime"))
            + ui.rep("dbr", "Your blocks of assets", row, label="Block", add="Add a block", least=1, most=R["most"],
                     note="One row for each kind of asset. Your register stays in this browser, saved as you type.")
            + '<p class="dbr-c small"><button type="button" class="lnk" id="dbr-clear">Clear the register</button> '
              '<span id="dbr-msg" role="status" aria-live="polite"></span></p>')
    return [dict(
        slug=SLUG,
        group="business", order=48, who=["biz"],
        name="Depreciation block calculator",
        title=f"Depreciation block calculator: block-wise WDV register, FY {ui.TAX_YEAR}",
        blurb="Every block of assets in one register: the year’s depreciation, additional depreciation, closing "
              "values and any gain or loss on a block sold out.",
        keywords=["depreciation calculator", "block of assets", "wdv", "written down value", "depreciation register",
                  "block-wise depreciation", "180 days half rate", "additional depreciation", "section 33",
                  "section 41", "section 74", "short-term capital gain depreciable asset", "appendix i rates"],
        h1="Depreciation block calculator: your WDV register",
        desc=f"Depreciation block calculator for FY {ui.TAX_YEAR}: depreciation, closing WDV and the gain or loss on "
             "each block of business assets, kept in your browser.",
        lede="Add a row for each block of business assets: its value on 1 April 2026, what you bought and when you "
             "first used it, and what you sold. See each block’s depreciation, its value for next year, and any "
             "short-term gain or loss. The register stays in this browser.",
        form=form, script="t/dep-block.js", css=CSS, layout="stack",
        data=dict(rule=R, blocks=DEP_BLOCKS),
        example={"reg": "old", "blk_1": "pm15", "open_1": "800000", "a1_1": "200000", "d1_1": "2026-06-15",
                 "new_1": True, "blk_2": "comp40", "open_2": "120000", "a1_2": "90000", "d1_2": "2027-01-10",
                 "blk_3": "car15", "open_3": "300000", "sale_3": "450000", "exp_3": "20000", "end_3": True},
        empty="Enter a block’s value, an asset you bought or a sale.",
        out_title="Your depreciation register, tax year " + ui.TAX_YEAR,
        related=["depreciation-and-the-180-day-rule", "additional-depreciation-on-new-machinery",
                 "unabsorbed-depreciation-carries-forward"],
        next=[("business-asset-sale-calculator", "One block, step by step", "en"),
              ("business-capex-tax-calculator", "Tax saved on new machinery over five years", "en"),
              ("advance-tax-calculator", "Work out your advance tax")],
        assume=f"Tax year {ui.TAX_YEAR}, assets used only for business, accounts on books (not presumptive tax). Days "
               "are counted from the day an asset was first used to 31 March 2027, both days included. A sale comes "
               "off the full-rate value first, then the half-rate additions. Additional depreciation is on the "
               "assets bought this year when you tick that they qualify, and only in the old regime.",
        sections=[
            ("How it works", ui.steps([
                ("Each block", "Assets of one kind form a block, written off at its rate on the written-down value "
                 "(section 33(3), rule 25 and Appendix I). An asset bought in the year and used for less than "
                 f"{R['halfDays']} days gets {R['halfPct']}% of the rate that year (section 33(4))."),
                ("Additional depreciation", f"A manufacturer or a power business gets another {R['addFull']}% of the "
                 f"cost of new machinery or plant in the year it is first used, or {R['addHalf']}% that year and "
                 f"{R['addHalf']}% the next if used under {R['halfDays']} days (section 33(8) and (9)). Not for "
                 "machinery used before by anyone, in an office or a home, office appliances or road vehicles. Not "
                 "in the new regime (section 202(2)(a)(vi))."),
                ("The value for next year", "The opening value plus additions, less the sale price, less the year’s "
                 "depreciation (section 41(1)(c))."),
                ("Sold out or sold above value", "A sale above the opening value, additions and expenses gives a "
                 "short-term capital gain, however long you held the assets (section 74(2)). A block sold out gets no "
                 "depreciation; the sale less expenses, opening value and additions is a short-term gain or loss "
                 "(section 74(3))."),
            ])),
            ("Questions", ui.faq([
                ("Where is my register kept?", "Only in this browser, saved as you type. Clear the register (or Start "
                 "again) deletes it here; use Download CSV to keep a copy."),
                ("Can I claim more than my profit?", "Depreciation beyond the year’s profit carries forward "
                 "(section 33(11)). See the guide on unabsorbed depreciation."),
                ("Is the held-over additional depreciation allowed if the block has ended?", "The Act does not say "
                 "plainly. This page leaves it out for a block that ended or fell to nil; check with your tax "
                 "adviser."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body. A company, a power "
              "undertaking on straight-line depreciation, an asset used partly for business, or a slump sale should "
              "see a chartered accountant.",
        sources=[ACT, RULES], verified=VERIFIED,
    )]
