"""Stock conversion gain calculator (round 70, English only): a plot, a building or another investment turned into
stock-in-trade of your business, then sold. Enter the cost and date bought, the date converted and the fair market
value then, and the sale; see the capital gain (value on conversion less cost) and the business income (sale price
less that value), both taxed in the tax year of sale, and the extra tax for 2025-26 and 2026-27. Script:
static/t/stock-conv.js (TB.calc[SLUG]; tax through static/t/prop-lib.js). Tests: tests/stock_conversion.json.

Read on 2026-12-27 from the Gazette text of the Income-tax Act, 2025 (Gazette of India, 21 August 2025), local copy:
  - section 67(6), page 105 (old 45(2)): if the gain arises "from the transfer by way of conversion of a capital asset
    into, or its treatment by the owner as, stock-in-trade of a business carried on by him", (a) it is chargeable "in
    the tax year in which such stock-in-trade is sold or otherwise transferred by him"; (b) "for the purposes of
    section 72, the fair market value of the asset on the date of such conversion or treatment shall be deemed to be
    the full value of the consideration".
  - section 72(1), page 117 (old 48): gain = full value less transfer expenses, cost and improvements; 72(2) indexed
    costs for section 197(3).
  - section 197(1) and (3), pages 221 to 222 (old 112): 12.5%; resident individual or HUF, land or a building acquired
    before 23 July 2024: the lower of that and 20% with indexation.
Not changed by the Finance Act, 2026 (no amendment of sections 67, 72 or 197 found in its text).
Not sourced, so hedged on the page: the holding period ending on the conversion date; the split of the gain when only
part of the stock is sold in a year (in proportion); setting a business loss off against the gain."""
import config as C

VERIFIED = "2026-12-27"
SLUG = "stock-conversion-gain-calculator"
ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 67(6), conversion into stock-in-trade, taxed "
       "in the year of sale with the fair market value on conversion as the sale price (Gazette page 105); section 72, "
       "the gain (page 117); section 197, 12.5% or 20% with indexation (pages 221 to 222)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")


def tools(ui):
    from tools.property import _person
    fld, seg, date = ui.fld, ui.seg, ui.date
    form = (
        ui.fs("The asset",
              seg("atype", "What it is", [("land", "Land or a building"), ("other", "Something else")],
                  "Something else: gold, unlisted shares, art. Listed shares and equity funds are not covered")
              + date("pdate", "Date you bought it", "Inherited: the date the previous owner bought it")
              + fld("pcost", "What you paid", "With stamp duty, registration and improvements", "20,00,000"))
        + ui.fs("The conversion",
                date("cdate", "Date you made it stock of your business", "When it entered your business books as stock")
                + fld("fmv", "Fair market value on that date", "From a registered valuer; for land, at least the circle rate is a guide",
                      "50,00,000"))
        + ui.fs("The sale",
                date("sdate", "Date you sold it")
                + fld("sprice", "Sale price", "What the buyer paid for the part you sold", "65,00,000")
                + fld("scost", "Costs of selling", "Brokerage, legal fees, development costs of the stock")
                + fld("pct", "Share of the stock sold", "Percent of the converted asset sold in this sale. Blank means all of it",
                      "100", dec=True))
        + _person(ui, note="For the extra tax in the year of sale (2025-26 or 2026-27). Your business profit from "
                           "this sale is added at slab rates.")
    )
    t = dict(
        slug=SLUG, group="invest", also=["business"], order=40,
        name="Stock conversion gain calculator",
        title="Investment converted into business stock: capital gain and business income",
        blurb="Turned a plot or an investment into business stock? See the capital gain to the date of conversion, the "
              "business profit after it, and the tax.",
        keywords=["conversion of capital asset into stock in trade", "45(2)", "section 67(6)", "plot converted to stock",
                  "land developer conversion", "fair market value on conversion", "stock-in-trade", "capital gain and business income"],
        h1="Stock conversion gain calculator",
        lede="If you turn land, a building or another investment into stock of your business, the gain up to the "
             "date of conversion is a capital gain and the rest is business income. Both are taxed only in the year "
             "you sell. Enter the cost, the value on conversion and the sale. See each head, the year, and the tax.",
        desc=f"FY {C.TAX_YEAR}: plot or investment converted into business stock? See the capital gain, the business "
             "income, the year they are taxed and the tax.",
        form=form, script="t/stock-conv.js", scripts=["t/cii.js", "t/prop-lib.js"],
        who=["biz", "inv", "landlord"],
        example={"atype": "land", "pdate": "2015-06-01", "pcost": "2000000", "cdate": "2023-04-10", "fmv": "5000000",
                 "sdate": "2026-09-15", "sprice": "6500000", "scost": "100000", "salary": "0", "other": "800000",
                 "res": "res", "regime": "new"},
        empty="Enter the cost, the value on conversion and the sale to see each head and the tax.",
        out_title="Your capital gain and business income",
        assume="An individual or HUF who converts a capital asset into stock-in-trade of a business they carry on. "
               "The holding period is counted to the date of conversion; long-term means more than 24 months. Only "
               "the part sold is taxed: the gain is split in the share you enter. Tax is the extra tax for the year of "
               "sale, worked out for 2025-26 and 2026-27; business profit is added to your other income at slab "
               "rates. A business loss is not set off against the gain here.",
        small="Information, not advice. For a developer selling plots over several years, or a valuation the "
              "department may question, talk to a chartered accountant.",
        sections=[
            ("The rule", ui.bullets([
                "Turning a capital asset into stock-in-trade is a transfer, but the gain is taxed only in the tax year "
                "in which the stock is sold (section 67(6) of the Income-tax Act, 2025, the old 45(2)).",
                "Capital gain: the fair market value on the date of conversion, less the cost (section 72). It is "
                "long-term or short-term by how long you held the asset before converting it.",
                "Business income: the sale price, less that fair market value and the costs of selling. It is taxed at "
                "your slab rates with your other income.",
                "Land or a building bought before 23 July 2024, held by a resident individual or HUF: the long-term gain "
                "is taxed at the lower of 12.5% and 20% with indexation (section 197).",
            ])),
            ("A worked example", "<p>A plot bought in June 2015 for ₹20 lakh is made stock of your business in April "
             "2023, worth ₹50 lakh, and sold in September 2026 for ₹65 lakh, with ₹1 lakh of selling costs. In tax year "
             "2026-27 the capital gains head has ₹30 lakh (before indexation) and the business head ₹14 lakh. "
             "The plot was held for more than 24 months before the conversion.</p>"),
            ("Questions", ui.faq([
                ("What if I sell the plots over several years?",
                 "Each year’s sale brings in its own share of the capital gain. Enter the share of the converted land "
                 "sold this time; the page splits the gain in that proportion, which is a common way but not one the "
                 "Act spells out."),
                ("Who decides the fair market value?",
                 "You do, with a registered valuer’s report. For land, the circle rate on the conversion date is a "
                 "useful check; the department can question a value that looks low or high."),
                ("Is my data sent anywhere?", "No. What you type stays in your browser; nothing is uploaded."),
            ])),
        ],
        next=[("capital-gain-type-finder", "Is the gain long-term or short-term?"),
              ("property-capital-gains-calculator", "Selling land you still hold as an investment"),
              ("unsold-property-rent-value-calculator", "Unsold flats held as stock: notional rent")],
        sources=[ACT], verified=VERIFIED,
    )
    return [t]
