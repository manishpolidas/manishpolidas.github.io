"""Gold into an Electronic Gold Receipt (EGR) or back (round 79, English only): no capital gains tax on the conversion, the cost and
holding period carry over, and a preview of a later sale. gold-tax-calculator covers plain sales and says nothing about conversion.
Script: static/t/gold-egr.js (needs prop-lib.js). Tests: tests/gold_egr.json. CSS: none.

Read on 27 December 2026 in the Gazette text of the Income-tax Act, 2025:
  - section 70(1)(y), page 111: section 67 does not apply to "conversion of gold into Electronic Gold Receipt issued by a Vault Manager,
    or conversion of Electronic Gold Receipt into gold"; definitions, page 115 (SEBI (Vault Managers) Regulations);
  - section 73(1), Table Sl. Nos. 23 and 24, page 122: "The cost of gold for the person in whose name Electronic Gold Receipt is issued";
    "The cost of the Electronic Gold Receipt for such person";
  - section 2(101)(a), (b)(i) and (c)(B)(XI), (XII), pages 20 to 21: 24 months, 12 for a "security listed in a recognised stock exchange
    in India"; the time gold, or the receipt, was held before conversion counts.
The Finance Act, 2026 has no mention of these receipts. Not settled or not sourced, hedged on the page: (a) whether a receipt is a listed
security (12 months used, 24 also shown); (b) the 1961 Act rule starting with conversions from 1 April 2023 (general knowledge); (c)
vault and withdrawal charges in the cost (left out); (d) gold to receipt to gold as one chain; (e) the 1 April 2001 value; (f) GST."""
from tools.property import S_FA, _person
from taxjs import F

VERIFIED = "2026-12-27"
SLUG = "gold-egr-conversion-cost"
ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 70(1)(y), conversion is not taxed (page 111); section 73(1) Table "
       "Sl. Nos. 23 and 24, the cost (page 122); section 2(101), the holding period (pages 20 to 21)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")


def tools(ui):
    fld, date, table = ui.fld, ui.date, ui.table
    lt = f"{F.special['ltcg112'] * 100:g}%"
    form = (
        ui.fs("The conversion",
              ui.seg("dir", "What you converted", [("g2e", "Gold into a receipt"), ("e2g", "Receipt into gold")],
                     "An electronic gold receipt, or EGR, is issued by a vault manager", p="g2e")
              + date("cdate", "Date of the conversion", "The date the receipt was issued, or the gold was released"))
        + ui.rep("lt", "What you held before",
                 date("ltd_{i}", "Date you bought it", "Inherited or gifted: the previous owner’s date")
                 + fld("ltc_{i}", "What it cost", "The part you converted, with GST you paid. Inherited: the previous owner’s cost", "4,00,000")
                 + fld("ltg_{i}", "Grams converted", "Needed only for a sale of more than one lot", "50", dec=True),
                 label="Lot", add="Add another lot", least=1, most=15)
        + ui.opt("Preview a later sale",
                 date("sdate", "Date of the sale", "Of everything you converted")
                 + fld("sprice", "Sale price", "For all of it", "6,00,000")
                 + fld("scost", "Costs of selling", "Brokerage and charges"), "Optional")
        + _person(ui))
    return [dict(
        slug=SLUG, group="invest", also=["money"], order=37, who=["inv"],
        name="Gold to EGR: cost and date",
        title=f"Gold to EGR or back: tax and cost, FY {ui.TAX_YEAR}",
        desc=f"Turned gold into an electronic gold receipt, or back? See why the switch is not taxed, the cost and date you keep, and the "
             f"tax on a sale in FY {ui.TAX_YEAR}.",
        blurb="Turned gold into an electronic gold receipt or back? The cost and date you carry forward, and the tax if you sell later.",
        keywords=["electronic gold receipt", "egr", "egr tax", "gold to egr", "vault manager", "convert gold to demat", "section 47(viid)",
                  "egr cost of acquisition", "egr holding period"],
        h1="Gold into an electronic gold receipt, or back: your cost and date",
        lede="Swapping gold for an electronic gold receipt, or a receipt for gold, is not taxed as a sale. The old cost and date move to "
             "what you hold now, and count when you do sell. Enter each lot to see what to write down.",
        form=form, script="t/gold-egr.js", scripts=["t/cii.js", "t/prop-lib.js"],
        example={"dir": "g2e", "cdate": "2026-06-01", "ltd_1": "2025-01-10", "ltc_1": "400000", "ltg_1": "50", "sdate": "2026-09-01",
                 "sprice": "600000", "salary": "1500000", "res": "res", "regime": "new"},
        empty="Enter the conversion date, and the date and cost of what you held.",
        out_title="What carries over",
        assume="For gold held as an investment by an individual, not a jeweller’s stock. Tax is the extra tax the sale adds to your other "
               "income, with cess. Other gains and losses of the year are left out.",
        next=[("gold-tax-calculator", "Sold gold, a gold fund or a gold bond? The tax"),
              ("gold-at-home-checker", "How much gold can I keep at home? Papers to keep", "en"),  # round-91
              ("gold-from-abroad-duty-checker", "Bringing gold from abroad? What is free of duty", "en"),  # round-93
              ("inherited-gifted-asset-cost-finder", "Inherited the gold? Find its cost and date", "en"),
              ("capital-gain-advance-tax-catchup", "Sold this year? Advance tax on the gain", "en")],
        sections=[
            ("What the Act says", table(["", "Gold into a receipt", "Receipt into gold"], [
                ["Tax on the conversion", "None", "None"],
                ["Cost of what you now hold", "What the gold cost you", "What the receipt cost you"],
                ["Holding period", "Includes the time you held the gold", "Includes the time you held the receipt"]])
             + "<p>The conversion is left out of capital gains by section 70(1)(y) of the 2025 Act (old section 47(viid)). It applies to a "
             "receipt issued by a vault manager under SEBI’s rules. A jeweller’s or app’s own gold balance is not one.</p>"),
            ("A worked example", "<p>Meera bought 50 grams of gold on 10 January 2025 for ₹4,00,000. On 1 June 2026 she turned it into a "
             "receipt, and on 1 September 2026 she sold that on the exchange for ₹6,00,000. Her salary is ₹15 lakh, in the new regime.</p>"
             + table(["Step", "Result"], [
                 ["Tax on 1 June 2026", "None"],
                 ["Cost and date of the receipt", "₹4,00,000, held since 10 January 2025"],
                 ["Gain on the sale", "₹2,00,000"],
                 [f"Tax if long-term after 12 months, at {lt} with cess", "₹26,000"],
                 ["Tax if 24 months were needed, at slab rates with cess", "₹32,500"]])),
            ("What is not settled", ui.bullets([
                "<b>12 or 24 months.</b> A security listed on a recognised exchange is long-term after 12 months, and other assets after 24. "
                "Receipts trade on an exchange, so this page uses 12 for them, but the Act does not name them. When it matters you see both.",
                "<b>Vault and withdrawal charges.</b> The Act gives the cost as that of the gold or the receipt. This page does not add the charges.",
                "<b>GST.</b> Taking gold out of a vault may bring GST. It is not worked out here, so ask the vault manager.",
                "<b>Conversions before April 2026</b> fall under the 1961 Act. As we understand it, its matching rule began with conversions from "
                "1 April 2023.",
            ])),
            ("Questions", ui.faq([
                ("I turned gold into a receipt and later back into gold. What is my cost?", "Going one step at a time, the first cost carries "
                 "through both: enter the first date and cost. The Act does not spell out the holding period for a double switch, so check "
                 "it before you rely on it."),
                ("Do I report the conversion in my return?", "There is no gain to report. Keep the papers, because you need them when you sell."),
                ("I bought the receipt on the exchange. What do I enter?", "If you then took delivery of gold, choose “Receipt into gold” and "
                 "enter what you paid for the receipt and when."),
                ("My gold is from before 1 April 2001. Can I use its value on that date?", "This page does not work that out. Speak to a "
                 "chartered accountant about whether the 2001 value carries over to the receipt."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department.",
        sources=[ACT, S_FA], verified=VERIFIED,
    )]
