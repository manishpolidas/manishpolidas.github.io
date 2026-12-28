"""Home sale net proceeds calculator: the cash left after selling a house, flat or plot, and what is due when.

No sums of its own for the tax or the TDS. Its script (static/t/home-sale.js) loads the scripts of four other pages and
calls their calculators through TB.calc (they register there without wiring a form when the page is not theirs):
  property-capital-gains-calculator   prop-sale.js: the gain, the 12.5% or 20%-with-indexation choice for property
                                      acquired before 23 July 2024, the stamp duty value rule, the extra tax with cess
  capital-gains-exemption-calculator  prop-exempt.js: sections 82, 83, 85 and 86 (old 54, 54B, 54EC, 54F) on the gain
  property-purchase-tds-calculator    tdsp-prop.js: the buyer's 1% TDS for a resident seller
  nri-property-tds-calculator         nrt-tds.js: the buyer's TDS for a non-resident seller, and its deposit date
It adds only the cash flow: price less the loan, the selling costs and the TDS; tax less the TDS credit; the set-aside.

Sections read in the Gazette text of the Income-tax Act, 2025 (Gazette of India, 21 August 2025, CG-DL-E-22082025-265620),
page numbers the Gazette's: 78 (stamp duty value as the price, page 125), 82 (house for a house, pages 126 to 127; 82(2)
the deposit before the return's due date under section 263(1)), 85 (bonds within six months, page 129), 86 (any other
long-term asset into a house, page 130), 197(3) (the excess over 20% with indexation ignored for land or building
acquired before 23 July 2024, page 221), 393(1) Table item 3(i) (1% of the higher of the price and the stamp duty value,
page 399; Note 3 as amended by section 84 of the Finance Act, 2026: the limit is met when either is ₹50 lakh or more),
425(4) (no interest for a shortfall from capital gains paid in the remaining instalments or by 31 March, page 448)."""
import config as C
from tools.property import _person, S_FA
from tools import tax_calendar as _cal

VERIFIED = "2026-12-23"

S_GZ = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): sections 78, 82, 85 and 86 (old 50C, 54, 54EC and 54F) on "
        "Gazette pages 125 to 130, section 197(3) (old 112, the 23 July 2024 choice) on page 221, section 393(1) Table item 3(i) "
        "(old 194-IA) on page 399, section 425(4) (old 234C) on page 448",
        "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
S_408 = ("Income Tax Department: section 408 (old 211), advance tax instalments", "https://www.incometaxindia.gov.in/w/section-408-6")
S_PORTAL = ("Income-tax e-filing portal: income tax returns",
            "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/income-tax-returns")

CSS = ".hs-h{margin:16px 0 4px}"


def _data():
    """The dates the timeline uses, from the site's deadline data (no dates typed in the script)."""
    y = int(C.TAX_YEAR[:4])
    start, end = f"{y}-04-01", f"{y + 1}-03-31"
    adv = sorted(i["iso"] for i in _cal.items() if i.get("kind") == "advance" and start <= i["iso"] <= end)
    return dict(year=C.TAX_YEAR, start=start, end=end, adv=adv, itr=C.DEADLINES["itr"]["iso"])


def tools(ui):
    fld, seg, sel, chk, date = ui.fld, ui.seg, ui.sel, ui.chk, ui.date
    tool, faq, bullets, steps, table = ui.tool, ui.faq, ui.bullets, ui.steps, ui.table

    form = (
        ui.fs("The home you are selling",
              seg("asset", "What it is", [("house", "A house or flat"), ("land", "A plot of land")],
                  "A house can use section 54 (now 82) for a new house; a plot uses 54F (now 86)")
              + date("pdate", "Date you bought it", "Of the registered deed or the allotment")
              + fld("pcost", "What you paid", "The price plus stamp duty, registration and brokerage when you bought", "45,00,000")
              + ui.opt("Inherited, gifted or bought before 1 April 2001",
                       seg("acq", "How you got it", [("buy", "Bought it"), ("inh", "Inherited or gifted")],
                           "Inherited or gifted: put the previous owner’s cost and date above")
                       + date("idate", "Date you received it", "Inherited or gifted only")
                       + seg("ixfrom", "Index the cost from", [("prev", "The year the previous owner bought it"), ("mine", "The year you received it")],
                             "Courts have disagreed. The first gives a bigger cost")
                       + fld("fmv01", "Fair market value on 1 April 2001", "Bought before 2001: from a registered valuer. Used if higher than what was paid")
                       + fld("stamp01", "Stamp duty value on 1 April 2001", "The 2001 value can’t be more than this"),
                       "Optional"))
        + ui.rep("imp", "Improvements",
                 date("impd_{i}", "Date", "When you paid for it")
                 + fld("impa_{i}", "Amount", "Extra rooms, a new floor, major structural work. Not repairs or painting"),
                 label="Improvement", add="Add an improvement", least=1, most=15,
                 note="Work that added to the home, with bills. Each is indexed by its own year.")
        + ui.fs("The sale",
                date("sdate", "Date of the sale", "Of the sale deed, in tax year " + C.TAX_YEAR)
                + fld("sprice", "Sale price", "What the deed says the buyer pays", "90,00,000")
                + fld("stamp", "Stamp duty value", "The circle or ready reckoner rate on the sale date, or on the agreement date if some of the price came by bank or online on or before it. Blank if the same as the price")
                + fld("loan", "Home loan to close", "What the bank needs to close the loan and release the papers. Blank if none")
                + fld("brok", "Brokerage", "The broker’s fee on the sale")
                + fld("ocost", "Other costs of selling", "Legal fees and other costs of the transfer. Not repairs before the sale"))
        + _person(ui)
        + ui.opt("Money you will set aside to save the tax",
                 fld("newhouse", "Put into a new house", "Bought up to 1 year before or 2 years after the sale, or built within 3 years")
                 + fld("bonds", "Section 54EC (now 85) bonds", "Bought within 6 months of the sale. Land and buildings only")
                 + fld("cgas", "Capital Gains Account deposit", "For the house, money not yet spent by your return’s due date")
                 + sel("owned", "Houses you own besides the new one", [("0", "None"), ("1", "One"), ("2", "Two or more")],
                       "Matters for a plot: section 54F (now 86) is closed if you own more than one", pick="0")
                 + chk("two", "Two new houses: my gain is ₹2 crore or less", "Section 54 (now 82) allows it once in a lifetime"),
                 "Optional")
        + ui.opt("Non-resident sellers",
                 chk("lowcert", "I will get a lower deduction certificate before the sale",
                     "Form 128. The buyer then deducts about your tax on the gain instead of tax on the whole price"),
                 "Optional"))

    example = {"asset": "house", "pdate": "2015-06-10", "pcost": "4500000", "impd_1": "2019-03-15", "impa_1": "500000",
               "sdate": "2026-08-20", "sprice": "9000000", "stamp": "9000000", "loan": "2000000", "brok": "90000",
               "ocost": "10000", "res": "res", "regime": "new"}

    tl = table(["When", "What is due", "Amount"], [
        ["On the sale day", "The buyer pays the price less TDS; the bank and the broker are paid", "Cash in hand"],
        ["30 days after the month of the sale ends", "The buyer deposits your TDS; check it in Form 26AS or the AIS", "TDS"],
        ["The next advance tax instalment", "Tax on the gain, less the TDS", "Tax due later"],
        ["6 months after the sale", "Last day for section 54EC (now 85) bonds", "Bonds"],
        ["Your return’s due date", "Deposit unspent money for a house in a Capital Gains Account; file and claim the TDS", "Deposit"],
        ["2 years after the sale (3 to build)", "Last day to buy (or finish building) the new house", "House"],
    ])

    t = dict(
        slug="home-sale-net-proceeds-calculator",
        group="invest", also=["money", "nri"], order=29,
        who=["home", "landlord", "inv", "nri"],
        name="Home sale net proceeds calculator",
        blurb="Selling a house, flat or plot: the cash in hand at the sale, the tax still to pay after the buyer’s TDS, and what is due when.",
        desc="Home sale net proceeds calculator for a house, flat or plot: the cash in hand at the sale, the tax "
             "still to pay after the buyer’s TDS, and what is due when.",
        keywords=["sell house", "sell flat", "net proceeds", "cash after sale", "home loan", "brokerage", "tds", "194ia",
                  "nri", "capital gains", "54", "54ec", "indexation", "stamp duty value", "how much will i get"],
        h1="Home sale net proceeds calculator",
        lede="Selling your home? Enter the price, what you paid, the loan to close and the costs. You see the cash in hand on "
             "the sale day, the tax still due after the buyer’s TDS, what is left after tax, and the dates that follow.",
        form=form,
        script="t/home-sale.js",
        scripts=["t/cii.js", "t/prop-lib.js", "t/prop-sale.js", "t/prop-exempt.js", "t/tdsp-common.js", "t/tdsp-prop.js",
                 "t/nrt-core.js", "t/nrt-tds.js"],
        css=CSS,
        data=_data(),
        example=example,
        rbar=True,
        empty="Enter the purchase and sale details to see what you keep.",
        out_title="Your sale",
        assume="For an individual selling land or a building held as an investment or home, not as stock in a business, in tax "
               "year " + C.TAX_YEAR + ". The tax is the extra tax the gain adds to your other income, with cess, worked out "
               "by the property capital gains calculator; exemptions by the capital gains exemption calculator, taken as made "
               "on time. The buyer is taken to deduct TDS on the whole price at the sale, with your PAN.",
        related=["indexation-choice-on-property", "section-54-new-house", "section-54ec-bonds", "capital-gains-account-scheme",
                 "sell-within-10-percent-of-circle-rate", "section-54f-house-from-any-asset"],
        next=[("property-capital-gains-calculator", "See every step of the tax on the gain"),
              ("forfeited-property-advance-tax", "Deal fell through and you kept the advance?", "en"),
              ("capital-gains-exemption-calculator", "Plan a house or bonds to cut the tax"),
              ("property-deal-value-gap-checker", "Price below the circle rate? Check both sides"),
              ("advance-tax-calculator", "Advance tax on the gain"),
              ("co-owned-property-sale-splitter", "Selling with a co-owner? Split it by owner", "en"),  # round-65 co-owned-property-sale-splitter
              ("reverse-mortgage-calculator", "Income from the house without selling it: reverse mortgage", "en")],  # round-65 reverse-mortgage-calculator
        sections=[
            ("How the cash is worked out", steps([
                ("Cash in hand on the sale day", "The sale price, less the home loan the bank closes, less brokerage and other "
                 "costs of selling, less the TDS the buyer deducts and pays to the government on your PAN."),
                ("Tax on the gain", "Worked out exactly as the " + tool("property-capital-gains-calculator", "property capital gains calculator")
                 + " does: the stamp duty value replaces the price if it is more than 110% of it (section 50C, now 78), and a "
                 "resident who acquired the home before 23 July 2024 pays the lower of 12.5% and 20% with indexation "
                 "(section 112, now 197(3))."),
                ("Less the exemption, if you set money aside", "A new house (section 54, now 82; 54F, now 86 for a plot) or "
                 "54EC bonds (now 85) cut the gain, as in the " + tool("capital-gains-exemption-calculator", "capital gains exemption calculator")
                 + ". Only a long-term gain qualifies."),
                ("Tax due later", "The tax on the gain less the TDS already deducted. If the TDS is more, the difference comes back "
                 "as a refund after you file."),
                ("Net after tax", "The price, less the loan, the costs and the tax. Take off what you set aside to see what is "
                 "free to spend."),
            ])),
            ("A worked example", "<p>Meena bought a flat on 10 June 2015 for ₹45,00,000, added a room for ₹5,00,000 in March "
             "2019, and sells it on 20 August 2026 for ₹90,00,000. She pays ₹1,00,000 in brokerage and fees and has ₹20 lakh "
             "left on her home loan. She has no other income and is in the new regime.</p>"
             + table(["Step", "Amount"], [
                 ["Sale price", "₹90,00,000"],
                 ["Less the loan, the costs and 1% TDS: 20,00,000 + 1,00,000 + 90,000", "−₹21,90,000"],
                 ["Cash in hand on the sale day", "₹68,10,000"],
                 ["Tax on the gain, 20% with indexation (the lower option), with cess", "₹2,10,316"],
                 ["Tax due later: 2,10,316 − 90,000 TDS", "₹1,20,316"],
                 ["Net after tax: 90,00,000 − 20,00,000 − 1,00,000 − 2,10,316", "₹66,89,684"]])
             + "<p>If she puts ₹10,00,000 into 54EC bonds within six months, the indexed gain of ₹14,11,136 falls to ₹4,11,136 "
             "and the tax to ₹2,316. The TDS of ₹90,000 is then more than the tax, so ₹87,684 comes back as a refund.</p>"),
            ("What is due when", tl + "<p>The calculator fills in your dates and amounts. Advance tax: no interest is charged "
             "for a shortfall that comes from a capital gain, if the tax on it is paid in the instalments left after the sale, "
             "or by 31 March for a sale after the last one (section 234C, now 425(4)).</p>"),
            ("Things that change the cash", bullets([
                "<b>The buyer’s TDS.</b> For a resident seller, 1% of the price or the stamp duty value, whichever is higher, "
                "when either is ₹50 lakh or more (section 194-IA, now 393(1) Table item 3(i)). For a non-resident it is the "
                "capital gains rate with surcharge and cess on the whole price: see the "
                + tool("nri-property-tds-calculator", "NRI property TDS calculator") + ".",
                "<b>A stamp duty value above the price.</b> Above 110% of the price, your gain is worked out on the stamp duty "
                "value and the buyer may be taxed on the gap. Check both sides with the "
                + tool("property-deal-value-gap-checker", "property deal value gap checker") + ".",
                "<b>Closing the loan.</b> The bank needs its full dues before it releases the title papers, usually paid "
                "from the buyer’s money on the sale day. Ask for a closure letter with the exact amount.",
                "<b>Money set aside.</b> Bonds are locked for 5 years and a new house must be kept 3 years, or the exempt gain "
                "is taxed again.",
            ])),
            ("Questions", faq([
                ("Is the TDS an extra tax?", "No. It is part of your own tax, paid early by the buyer. It is a credit in your "
                 "return: if it is more than your tax on the gain, the rest is refunded."),
                ("Can I avoid tax by repaying the home loan from the sale?", "No. Repaying a loan is not an exemption. The tax is "
                 "on the gain, whatever you do with the money, unless it goes into a new house or 54EC bonds in time."),
                ("Do I have to pay advance tax on the gain?", "If your tax for the year after TDS is ₹10,000 or more, yes. Pay "
                 "the tax on the gain in the instalments left after the sale to avoid interest; the "
                 + tool("advance-tax-calculator", "advance tax calculator") + " works out the whole year."),
                ("I am a non-resident. Why is so much deducted?", "The buyer deducts tax on the whole price, not on your gain. "
                 "A lower deduction certificate (Form 128) from the department, applied for before the sale, brings it close to "
                 "your actual tax; otherwise you claim the excess back in your return."),
                ("When should I see a chartered accountant?", "For an inherited home with an unclear cost, a sale below the circle "
                 "rate, a non-resident sale, joint owners with unequal shares, or a large gain you plan to reinvest."),
            ])),
        ],
        sources=[S_GZ, S_FA, S_408, S_PORTAL],
        verified=VERIFIED,
    )
    return [t]
