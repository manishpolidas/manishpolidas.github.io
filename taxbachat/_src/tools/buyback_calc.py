"""Share buyback tax calculator: money from a listed company's buyback as a capital gain from 2026-27.

Script: static/t/buyback-calc.js (uses static/t/eq-common.js). Tests: tests/buyback_calc.json.
"""

VERIFIED = "2026-12-15"

ACT = ("Income-tax Act, 2025, section 69, as substituted by the Finance Act, 2026",
       "https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf")
FA = ("Finance Act, 2026 (Gazette of India, 30 March 2026): section 35 (omits section 2(40)(f), so a buyback is no longer a dividend) and section 42 (new section 69(2) and (3), promoters)",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")


def tools(ui):
    fld, chk, date = ui.fld, ui.chk, ui.date
    form = (
        ui.fs("Are you a promoter?",
              chk("promo", "I am a promoter of the company", "Promoters have extra rules that this calculator does not cover"))
        + ui.fs("The buyback",
                date("bd", "Buyback date", "The date the company bought the shares, on or after 1 April 2026")
                + fld("tn", "Shares you tendered", "How many you offered", "100", dec=True)
                + fld("ac", "Shares accepted", "From the acceptance note. Leave blank if all were accepted.", "40", dec=True)
                + fld("bpx", "Buyback price a share", "₹", "150", dec=True))
        + ui.fs("What you paid",
                fld("cps", "Cost a share", "₹, with charges of buying. 0 for bonus shares.", "100", dec=True)
                + date("pd", "Bought on", "The date you bought the shares"))
        + ui.opt("Compare with selling on the market",
                 fld("mk", "Market price a share", "₹ you could sell the same shares for today", "140", dec=True)
                 + fld("fee", "Brokerage and charges on that sale", "₹ in all. Optional.", dec=True))
        + ui.opt("The rest of your year",
                 fld("oth_lt", "Other long-term gains on listed shares and equity funds this year",
                     "Sold elsewhere. The ₹1.25 lakh tax-free limit is shared across all of them.")))
    return [dict(
        slug="buyback-tax-calculator",
        group="invest",
        also=["tax"],
        order=12,
        name="Share buyback tax calculator",
        blurb="Tax on money from a company's share buyback as a capital gain from 2026-27, and whether tendering beats selling on the market.",
        keywords=["buyback", "buy back", "share buyback", "tender offer", "46A", "section 69", "capital gain", "ltcg", "stcg",
                  "tender ratio", "acceptance ratio", "listed shares"],
        h1="Share buyback tax calculator",
        lede="Enter the shares you tendered and the ones the company accepted, the buyback price and what you paid. You get the "
             "gain or loss, whether it is short or long term, the tax and the money in your hand, and how that compares with "
             "selling the same shares on the market.",
        form=form,
        script="t/buyback-calc.js",
        scripts=("t/eq-common.js",),
        example={"bd": "2026-06-15", "tn": "100", "ac": "40", "bpx": "150", "cps": "100", "pd": "2025-05-11", "mk": "140"},
        empty="Add the buyback date, the shares and the prices to see the tax.",
        related=["buyback-taxed-as-capital-gains", "ltcg-exemption-on-shares", "long-term-holding-periods",
                 "carry-forward-losses", "tax-loss-harvesting"],
        assume="Assumes you are an ordinary shareholder (not a promoter) of a listed company, you hold the shares as an investor, "
               "and the buyback is on or after 1 April 2026. Surcharge is not included.",
        sections=[
            ("How the tax on a buyback is worked out", ui.steps([
                ("Take the money you received", "Accepted shares times the buyback price. Shares the company did not accept stay with you and are not taxed now."),
                ("Take off your cost", "What the accepted shares cost you. The difference is your capital gain, or a capital loss if it is negative."),
                ("Count how long you held them", "Listed shares held for more than 12 months are long-term; 12 months or less is short-term."),
                ("Apply the rate", "Long-term: 12.5% on the gain over the ₹1.25 lakh a year that is tax-free for listed shares and equity funds together. "
                 "Short-term: 20%. Then 4% cess."),
            ])),
            ("What changed in 2026-27", "<p>Until March 2026 buyback money was taxed as a dividend. From 2026-27 it is a capital gain "
             "(section 69 of the Income-tax Act, 2025, as substituted by the Finance Act, 2026; section 46A before). Earlier buybacks were taxed "
             "differently; this calculator is for 2026-27 onwards. Promoters pay an additional income-tax on the gain "
             "(section 69(2)): 2% on short-term and 9.5% on long-term gains for a promoter that is a domestic company, 10% and 17.5% for any other promoter. In an unlisted company, anyone holding more than 10% counts as a promoter. The calculator leaves this out: ask a chartered accountant.</p>"),
            ("A loss on a buyback", "<p>If the buyback price is below your cost you have a capital loss and no tax. A short-term loss can meet any "
             "capital gain; a long-term loss meets only long-term gains; either carries forward for 8 years if you file your return by the due date. "
             f"The {ui.tool('tax-loss-harvesting-calculator', 'tax-loss harvesting calculator')} shows how to use it.</p>"),
            ("Related calculators", ui.bullets([
                ui.tool("share-capital-gains-calculator", "Share capital gains calculator") + " for shares you sold on the market.",
                ui.tool("dividend-tax-calculator", "Dividend tax calculator") + " for dividends, which are taxed differently.",
                ui.tool("tax-loss-harvesting-calculator", "Tax-loss harvesting calculator") + " to use a loss."])),
            ("Questions", ui.faq([
                ("Is the buyback price always better than the market price?",
                 "Not always. Compare the money in your hand after tax, as this page does. A buyback may accept only part of what you tender."),
                ("Where do I report it?", "In the capital gains schedule of your return, with your purchase cost. Keep the acceptance note."),
            ])),
        ],
        sources=[ACT, FA],
        verified=VERIFIED,
    )]
