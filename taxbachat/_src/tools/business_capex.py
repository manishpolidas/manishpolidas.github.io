"""Tax saved on new machinery or business capital spending: normal depreciation (section 33(3) and (4)), additional
depreciation on new machinery (section 33(8) and (9); old section 32(1)(iia)) and the full deduction of capital
spending of a specified business (section 46; old section 35AD) of the Income-tax Act, 2025.
Script: static/t/biz-capex.js. See _src/TOOLS.md."""

from tools.partner_pay import FA26, FIRM

VERIFIED = "2026-12-22"

ACT = ("Income-tax Act, 2025 as published in the Gazette of India (Extraordinary, Part II, Section 1): section 33(3), "
       "(4), (8), (9) and (11), depreciation and additional depreciation; section 41(1), written down value; section 46, "
       "capital expenditure of specified business; section 114, its losses; section 202(2)(a)(vi) and (x), the new "
       "regime (e-Gazette)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026 (G.S.R. 198(E), 20 March 2026): rule 25 and Appendix I, table of rates at which "
         "depreciation is admissible (Income Tax Department)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")

# Every figure of the law the script uses. The script reads them from here.
RULE = dict(
    addFull=20,        # section 33(9)(a): "20% of the actual cost of the new machinery or plant"
    addHalf=10,        # section 33(9)(b): "10% of the actual cost ... and 10% ... in the immediately succeeding tax year"
    halfDays=180,      # section 33(4)(b) and 33(9)(b): "less than one hundred and eighty days"
    halfPct=50,        # section 33(4): "restricted to 50% of the prescribed rate"
    newCap=40,         # rule 25(2): not above 40% of written down value for an individual or HUF in the new regime
    yFrom="2026-04-01", yTo="2027-03-31", years=["2026-27", "2027-28", "2028-29", "2029-30", "2030-31"],
)

# Common blocks of assets with their rates, from Appendix I of the Income-tax Rules, 2026 (rule 25(1)).
# pm: plant or machinery that can get additional depreciation if the conditions in section 33(8) are met;
# road transport vehicles, buildings, furniture and intangible assets can't (section 33(8) and (8)(d)(iii)).
BLOCKS = [
    dict(k="pm15", rate=15, pm=True, name="Machinery and plant, general (15%)"),
    dict(k="mould30", rate=30, pm=True, name="Moulds used in rubber and plastic goods factories (30%)"),
    dict(k="pm40", rate=40, pm=True, name="Pollution-control, energy-saving or renewable-energy plant (40%)"),
    dict(k="comp40", rate=40, pm=True, name="Computers and computer software (40%)"),
    dict(k="car15", rate=15, pm=False, name="Motor cars not run on hire (15%)"),
    dict(k="hire30", rate=30, pm=False, name="Buses, lorries and taxis run on hire (30%)"),
    dict(k="bld10", rate=10, pm=False, name="Buildings not mainly residential, such as a factory, hotel or warehouse (10%)"),
    dict(k="res5", rate=5, pm=False, name="Buildings mainly residential, not hotels or boarding houses (5%)"),
    dict(k="temp40", rate=40, pm=False, name="Purely temporary structures, such as wooden ones (40%)"),
    dict(k="furn10", rate=10, pm=False, name="Furniture and fittings, including electrical fittings (10%)"),
    dict(k="int25", rate=25, pm=False, name="Know-how, patents, copyrights, trademarks, licences, franchises (25%)"),
    dict(k="own", rate=0, pm=True, name="Another machinery or plant rate: type it below"),
]


def tools(ui):
    fld, chk, fs, seg, sel, opt = ui.fld, ui.chk, ui.fs, ui.seg, ui.sel, ui.opt
    tool, brk, inr = ui.tool, ui.brk, ui.inr
    R = RULE
    form = (
        fs("What you bought",
           fld("cost", "Cost of the asset", "What it cost you, with freight and installation, without GST you take "
               "credit for. For section 46, leave out land, goodwill and financial instruments.")
           + ui.date("put", "Date first put to use", "Between 1 April 2026 and 31 March 2027")
           + sel("block", "Kind of asset (its depreciation rate)", [(b["k"], b["name"]) for b in BLOCKS],
                 "Rates from Appendix I of the Income-tax Rules, 2026")
           + fld("rate", "Depreciation rate, %", "Only if you picked “Another machinery or plant rate”", "15", dec=True))
        + fs("Your business",
             chk("mfg", "It manufactures or produces goods, or generates, transmits or distributes power",
                 "Needed for additional depreciation (section 33(8)(a))")
             + chk("newm", "The machine is new and nobody used it before you, in India or abroad",
                   "And it isn’t a ship, an aircraft, an office appliance or a road vehicle, isn’t installed in an office "
                   "or a home, and isn’t written off in full in one year (section 33(8)(d))", on=True)
             + chk("spec", "It is a specified business under section 46",
                   "A new cold chain, farm-produce or sugar warehouse, two-star-plus hotel, 100-bed hospital, notified "
                   "affordable or slum housing project, fertiliser plant, bee-keeping, container depot, listed pipeline, "
                   "notified chip fab or new infrastructure facility"))
        + fs("Your tax",
             seg("who", "Who pays the tax", [("ind", "Individual or HUF"), ("firm", "Firm or LLP")])
             + seg("regime", "Regime (individuals and HUFs)", [("old", "Old"), ("new", "New")], p="regime",
                   small="A firm has no regime choice")
             + fld("profit", "Business profit before this asset’s write-off", "After every other expense and the "
                   "depreciation on your other assets. We assume the same profit for each of the five years.")
             + opt("Your other income (individuals)",
                   fld("oth", "Other income taxed at slab rates", "Salary after its standard deduction, interest, rent "
                       "after 30%, less your deductions for the regime you picked")
                   + fld("age", "Your age on 31 March 2027", "Over 60 or 80 changes the old regime only", "30", p="age")))
    )
    rate_tbl = ui.table(["Kind of asset", "Rate on written-down value", "Bought and used under 180 days"],
                        [[b["name"].rsplit(" (", 1)[0], f"{b['rate']}%", f"{b['rate'] / 2:g}%"]
                         for b in BLOCKS if b["rate"]])
    t = dict(
        slug="business-capex-tax-calculator",
        group="business",
        order=46,
        name="Tax saved on new machinery or business capital spending",
        title="Tax saved on new machinery and capital spending",  # room for the year (seo-titles-data)
        blurb="Normal depreciation, the extra 20% for manufacturers and the full write-off for cold chains, hotels and "
              "other listed businesses, side by side for five years.",
        desc="Tax saved on new machinery or business capital spending over 5 years: normal depreciation, "
             "manufacturers’ extra 20% and full write-off for listed businesses.",
        keywords=["depreciation", "additional depreciation", "32(1)(iia)", "33(8)", "35ad", "46",
                  "capital expenditure", "new machinery", "plant and machinery", "half rate", "manufacturer",
                  "cold chain", "warehouse", "hotel", "hospital", "capex"],
        who=["biz"],
        h1="Tax saved on new machinery or business capital spending",
        lede="Enter what you spent, when you started using it and what kind of business you run. See the first-year "
             "deduction and the tax it saves under normal depreciation, with the extra 20% for new machinery in "
             "manufacturing, and with the full write-off for specified businesses, and how they compare over five years.",
        form=form,
        script="t/biz-capex.js",
        layout="stack",
        rbar=True,
        data=dict(rule=RULE, blocks=BLOCKS, firm=FIRM),
        example={"cost": "1000000", "put": "2026-06-15", "block": "pm15", "mfg": True, "regime": "old",
                 "profit": "2000000"},
        related=["additional-depreciation-on-new-machinery", "capital-spending-of-specified-businesses"],
        next=[("business-expense-calculator", "Business expense calculator"),
              ("advance-tax-calculator", "Work out your advance tax"),
              ("tax-audit-checker", "Do you need a tax audit?"),
              ("business-asset-sale-calculator", "Depreciation and gain when you sell an asset"),  # round-64 business-asset-sale-calculator
              ("amt-calculator", "Alternate minimum tax on the section 46 deduction"),  # round-64 amt-calculator
              ("new-employee-deduction-calculator", "Hiring too? The extra 30% for new employees", "en"),  # round-65 new-employee-deduction-calculator
              ("preliminary-expenses-writeoff-calculator", "Write off set-up, expansion and VRS costs over five years", "en"),  # round-65 preliminary-expenses-writeoff-calculator
              ("depreciation-block-calculator", "All your blocks in one depreciation register", "en")],  # round-70 depreciation-block-calculator
        assume="Assumes the asset is the only one in its block, nothing in the block is sold in the five years, the "
               "business is run on books (not presumptive tax), the profit is the same each year and the 2026-27 rates "
               "hold. An individual’s tax uses the 2026-27 slabs for every year. Days are counted from the day it was "
               "first used to 31 March, both days included.",
        sections=[
            ("How it works", ui.steps([
                ("Normal depreciation", "Each block of assets is written off at its rate on the written-down value "
                 "(section 33(3), rule 25 and Appendix I). Bought in the year and used for less than "
                 f"{R['halfDays']} days, the rate is halved that year (section 33(4)). This is allowed in both regimes."),
                ("Additional depreciation", f"A business that manufactures or produces goods, or generates, transmits or "
                 f"distributes power, gets an extra {R['addFull']}% of the cost of new plant or machinery in the year it "
                 f"is put to use. Used for less than {R['halfDays']} days, it is {R['addHalf']}% now and {R['addHalf']}% "
                 "the next year (section 33(8) and (9)). Both come off the written-down value, so later years’ normal "
                 "depreciation is smaller (section 41(1))."),
                ("Section 46", "A specified business can instead deduct the whole capital spending in the year it is "
                 "spent, or the year the business starts if spent before (section 46(1) and (2)). The asset then gets no "
                 "depreciation (section 46(5))."),
                ("Only up to the profit", "Depreciation more than the year’s profit carries forward to the next year "
                 "(section 33(11)). A section 46 loss carries forward too, against a specified business’s profit "
                 "(section 114). Both are shown in the five-year table."),
            ])),
            ("The new regime", "<p>Both extra breaks are old-regime only: the new regime works out income without "
             "section 33(8) and section 46 (section 202(2)(a)(vi) and (x)). Normal depreciation stays, but not above "
             f"{R['newCap']}% of the written-down value for an individual or HUF in the new regime (rule 25(2)). "
             "A firm or LLP isn’t covered by section 202, so it gets both.</p>"),
            ("Depreciation rates for 2026-27", "<p>From Appendix I of the Income-tax Rules, 2026, on the written-down "
             "value of the block.</p>" + rate_tbl),
            ("A worked example", "<p>A manufacturer buys a ₹10,00,000 machine and starts it on 15 June 2026. Its "
             "business profit before this is ₹20,00,000 and it files in the old regime.</p>" + ui.bullets([
                 "Normal depreciation: 15% × ₹10,00,000 = ₹1,50,000.",
                 "Additional depreciation: 20% × ₹10,00,000 = ₹2,00,000, so ₹3,50,000 in all.",
                 "At the 30% slab with 4% cess, ₹1,50,000 saves ₹46,800 and ₹3,50,000 saves ₹1,09,200: ₹62,400 more.",
                 "Started on 10 January 2027 instead (81 days): 7.5% and 10%, ₹1,75,000 this year, and another 10% "
                 "next year.",
             ])),
            ("Questions", ui.faq([
                ("Does a trader or a professional get additional depreciation?", "No. Only a business that manufactures "
                 "or produces an article or thing, or generates, transmits or distributes power (section 33(8)(a))."),
                ("Is a second-hand machine allowed?", "Not for additional depreciation: nobody may have used it before, "
                 "in India or abroad (section 33(8)(d)(i)). Section 46 allows old machinery up to 20% of the total, and "
                 "imported machinery never used in India (section 46(11)(e) and (f))."),
                ("Can I claim both section 46 and depreciation?", "No. Once section 46 is claimed, no other section "
                 "allows a deduction for that spending (section 46(5)), and the business can’t claim a profit-linked "
                 "deduction either (section 46(4))."),
                ("What if I stop using it for the specified business?", "The assets must be used only for that business "
                 "for eight years. Used for anything else, the deduction less the depreciation you would have had is "
                 "taxed as business income that year (section 46(9))."),
                ("What about presumptive tax?", f"On presumptive tax, no allowance or deduction comes off the deemed "
                 f"profit (section 58(4)), so neither break adds anything, and the written-down value falls as if "
                 f"depreciation had been claimed (section 58(6)). See the "
                 f"{tool('presumptive-tax-calculator', 'presumptive tax calculator')}."),
                ("Where are the breaks explained?", f"{brk('additional-depreciation-on-new-machinery')}, "
                 f"{brk('capital-spending-of-specified-businesses')} and {brk('depreciation-and-the-180-day-rule')}."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body. A company, an asset added to "
              f"a block that already has assets or sales, a business with unabsorbed depreciation or losses, or a power "
              f"undertaking on straight-line depreciation should see a chartered accountant. Firm tax at "
              f"{FIRM['rate']}% with {FIRM['cess']}% cess, and {FIRM['sur']}% surcharge above {inr(FIRM['surFrom'])}.",
        sources=[ACT, RULES, FA26],
        verified=VERIFIED,
    )
    return [t]
