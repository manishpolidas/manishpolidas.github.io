"""Shares and mutual funds: capital gains on shares, funds and SIPs, tax-loss harvesting and dividends.

Scripts: static/t/eq-common.js (shared), eq-share.js, eq-mf.js, eq-sip.js, eq-harvest.js, eq-dividend.js.
Tests: tests/equity*.json (one page per file, so one file for each calculator).
"""

VERIFIED = "2026-12-09"

ACT = ("Income-tax Act, 2025: sections 2(101), 67, 72, 76, 90, 93, 108, 111, 121, 196, 197, 198, 207, 393 and 397 "
       "(Gazette of India, 21 August 2025)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
MEMO = ("Finance Bill, 2026: explanatory memorandum on direct taxes (surcharge on gains and dividends, section 93, buy-back)",
        "https://www.indiabudget.gov.in/doc/memo.pdf")
RULES = ("Income-tax Rules, 2026: rules 75 and 211 (Form 41 and Form 121)", "https://egazette.gov.in/")
EFILE = ("Income Tax e-filing portal: help on capital gains and Schedule CG", "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services")


def person(ui, note=""):
    """The few facts about the person that every calculator here needs for the tax."""
    fld, seg = ui.fld, ui.seg
    return ui.fs(
        "Your income",
        fld("inc", "Your other taxable income this year",
            "Salary, interest, rent and so on after deductions, without these gains. 0 if none.", "12,00,000")
        + seg("regime", "Tax regime", [("new", "New"), ("old", "Old")], p="regime")
        + fld("age", "Your age on 31 March", "Over 60 or 80 changes the old regime only", "30", p="age")
        + seg("res", "Where you live for tax", [("res", "Resident"), ("nr", "Non-resident")], p="res"),
        note)


def losses(ui, extra=""):
    """Gains and losses from outside the list on the page."""
    fld = ui.fld
    return ui.opt(
        "The rest of your year",
        fld("oth_lt", "Other long-term gains on listed shares and equity funds this year",
            "Sold elsewhere. The ₹1.25 lakh tax-free limit is shared across all of them.")
        + fld("oth_st", "Other short-term gains on listed shares and equity funds this year", "Taxed at 20%")
        + fld("bf_lt", "Long-term capital losses brought forward", "From returns for the last 8 years, filed on time", neg=False)
        + fld("bf_st", "Short-term capital losses brought forward", "Can meet any capital gain")
        + extra,
        "Optional")


def tools(ui):
    E, fld, seg, sel, chk, date = ui.E, ui.fld, ui.seg, ui.sel, ui.chk, ui.date
    out = []

    # ------------------------------------------------------------------ shares
    sale = (
        fld("nm_{i}", "Share name", "Optional, to tell the sales apart", "Infosys", kind="text")
        + sel("ty_{i}", "Kind of share", [("listed", "Listed share, bought and sold on an exchange"),
                                          ("offmkt", "Listed share, STT not paid when you bought it"),
                                          ("unlisted", "Unlisted share")], pick="listed")
        + date("bd_{i}", "Bought on")
        + date("sd_{i}", "Sold on")
        + fld("qt_{i}", "Quantity", "Number of shares sold", "100", dec=True)
        + fld("bp_{i}", "Buy price a share", "₹, without charges. 0 for bonus shares.", "500", dec=True)
        + fld("sp_{i}", "Sell price a share", "₹, without charges", "900", dec=True)
        + ui.opt("Charges and the 2018 price",
                 fld("bc_{i}", "Charges when buying", "Brokerage, stamp duty, GST on them. Leave out STT.", dec=True)
                 + fld("sc_{i}", "Charges when selling", "Brokerage, DP charges, GST on them. Leave out STT.", dec=True)
                 + fld("fm_{i}", "Price on 31 January 2018 a share",
                       "Only for listed shares bought before 1 February 2018: the highest price quoted that day", dec=True))
    )
    share_form = (
        ui.rep("s", "Your sales", sale, label="Sale", add="Add another sale", most=20,
               note="One row for each purchase you sold. Sold shares bought on different days? Add a row for each day.")
        + person(ui)
        + losses(ui)
    )
    out.append(dict(
        slug="share-capital-gains-calculator",
        group="invest",
        also=["tax"],
        order=10,
        name="Share capital gains calculator",
        blurb="Gain or loss on shares you sold, short or long term, the ₹1.25 lakh tax-free limit, the 2018 cost rule and the tax.",
        keywords=["shares", "stock", "stcg", "ltcg", "capital gains", "112a", "111a", "grandfathering", "31 january 2018",
                  "unlisted shares", "demat", "zerodha", "groww", "stt"],
        h1="Share capital gains calculator",
        lede="Enter the shares you sold: when you bought and sold, how many, and the prices. You get the gain or loss on "
             "each, whether it is short or long term, how much of it is tax-free, and the tax, worked out on top of your "
             "other income.",
        form=share_form,
        script="t/eq-share.js",
        scripts=("t/eq-common.js",),
        example={"bd_1": "2024-06-10", "sd_1": "2026-10-20", "qt_1": "500", "bp_1": "600", "sp_1": "1100",
                 "bc_1": "300", "sc_1": "400", "inc": "2000000", "regime": "new"},
        empty="Add a sale to see the gain and the tax.",
        related=["ltcg-exemption-on-shares", "shares-bought-before-february-2018", "harvest-long-term-gains",
                 "tax-loss-harvesting", "long-term-holding-periods", "carry-forward-losses",
                 "buyback-taxed-as-capital-gains", "advance-tax"],
        assume="Assumes the shares were sold on an Indian exchange with STT paid, you hold them as an investor and not as a "
               "trader, and your sales are all in one tax year. Rates are for sales from 23 July 2024.",
        sections=[
            ("How the tax on shares is worked out", ui.steps([
                ("Find the gain", "Sale value, less brokerage and other charges of selling, less what the shares cost you "
                 "including the charges of buying. STT is not deducted."),
                ("Count the months you held them", "Listed shares: more than 12 months is long-term. Unlisted shares: more "
                 "than 24 months. A sale on the very last day of the period is still short-term."),
                ("Use the 2018 rule if it helps", "Listed shares bought before 1 February 2018 take the higher of what you "
                 "paid and the lower of the 31 January 2018 price and the sale price as their cost."),
                ("Set off losses", "A short-term loss meets any gain. A long-term loss meets only long-term gains. What "
                 "is left carries forward for 8 years if your return is filed on time."),
                ("Take off the free ₹1.25 lakh", "The first ₹1,25,000 a year of long-term gains on listed shares and "
                 "equity funds is not taxed. It is one limit for all your sales and funds in the year."),
                ("Add the tax", "Short-term gains on listed shares: 20%. Long-term: 12.5%. Short-term gains on unlisted "
                 "shares are added to your income and taxed at your slab rate. Then surcharge, capped at 15% on these gains, and 4% cess."),
            ])),
            ("The rates for 2026-27", ui.table(
                ["Shares", "Held", "Taxed at", "Free limit"],
                [["Listed, STT paid", "12 months or less", "20% (section 111A, now 196)", "None"],
                 ["Listed, STT paid", "More than 12 months", "12.5% (section 112A, now 198)", "₹1.25 lakh a year"],
                 ["Listed, STT not paid on the purchase", "More than 12 months", "12.5% (section 112, now 197)", "None"],
                 ["Unlisted", "24 months or less", "Your slab rate", "None"],
                 ["Unlisted", "More than 24 months", "12.5% with no indexation (section 112, now 197)", "None"]])
             + "<p>The 2018 rule, the ₹1.25 lakh and the 15% cap on surcharge are the same in the old and new regimes. "
               "The 87A rebate does not reduce tax on these gains, but unused basic exemption can: a resident whose "
               "other income is below the basic exemption limit has the difference taken off the gains first.</p>"),
            ("A worked example", f"<p>You bought 500 shares of a listed company on 10 June 2024 at ₹600, paying ₹300 in "
             f"brokerage and stamp duty. You sold them on 20 October 2026 at ₹1,100, paying ₹400 in charges. Your other "
             f"income is ₹20 lakh in the new regime.</p>"
             + ui.table(["Step", "Sum", "Amount"],
                        [["Sale value", "500 × ₹1,100", "₹5,50,000"], ["Less charges of selling", "", "₹400"],
                         ["Cost", "500 × ₹600 + ₹300", "₹3,00,300"],
                         ["Gain", "₹5,50,000 − ₹400 − ₹3,00,300", "₹2,49,300"],
                         ["Held", "16 months: long-term", ""],
                         ["Tax-free", "First ₹1,25,000", "₹1,25,000"],
                         ["Taxed at 12.5%", "₹1,24,300 × 12.5%", "₹15,538"],
                         ["Cess at 4%", "₹15,538 × 4%", "₹622"],
                         ["Tax", "", "₹16,159"]])
             + "<p>The example is already filled in on this page: change a number to see what moves.</p>"),
            ("Shares bought before 1 February 2018", "<p>Before 1 February 2018, long-term gains on listed shares were "
             "tax-free. When the tax came in, the law made gains up to 31 January 2018 stay free. Your cost is the "
             "<b>higher</b> of what you paid and the <b>lower</b> of the highest price on 31 January 2018 and what you "
             "sold for.</p>" + ui.table(
                 ["You paid", "Price on 31 Jan 2018", "You sold at", "Cost to use", "Why"],
                 [["₹100", "₹250", "₹600", "₹250", "The 2018 price is higher than what you paid and lower than the sale price"],
                  ["₹100", "₹250", "₹200", "₹200", "The sale price is lower than the 2018 price, so it is used: no gain"],
                  ["₹300", "₹250", "₹200", "₹300", "You paid more than both: your loss is real and counts"],
                  ["₹100", "₹250", "₹60", "₹100", "Sold below what you paid: the real loss is ₹40"]])
             + "<p>Find the 31 January 2018 price on the exchange website, or in your broker’s capital gains report. "
               "For shares you got by bonus, split or demerger before 2018, your broker’s statement or the company’s "
               "notice shows the adjusted cost.</p>"),
            ("Mistakes people make", ui.bullets([
                "<b>Counting the ₹1.25 lakh twice.</b> It is one limit a year for all your listed shares and equity funds "
                "together, not one for each broker or fund. Put gains from other sales or funds under “The rest of your year”.",
                "<b>Deducting STT.</b> Securities transaction tax is not allowed as a cost. Brokerage, exchange charges, "
                "DP charges and GST on them are.",
                "<b>Selling a few days early.</b> The shares must be held for <em>more than</em> 12 months. Bought on 15 March "
                "2025, a sale on 15 March 2026 is still short-term; 16 March 2026 is long-term.",
                "<b>Forgetting the different cost of bonus shares and shares from ESOPs.</b> Bonus shares cost nothing and their "
                "clock starts on the day they were allotted. For ESOP and RSU shares your cost is the value that was "
                "taxed as salary when you got them.",
                "<b>Treating day trading as investing.</b> Intraday and F&amp;O trades are business income, not capital gains: "
                f"use the {ui.tool('intraday-tax-calculator', 'intraday')} and {ui.tool('fo-tax-calculator', 'F&O')} calculators.",
                "<b>Missing a buyback.</b> From 2026-27, money from a company buying back its shares is a capital gain, "
                "not a dividend. Add it as a sale at the buyback price."])),
            ("Rules that can change the answer", ui.bullets([
                "<b>First in, first out.</b> Shares in a demat account are treated as sold in the order you bought them "
                "(section 67(7) of the Income-tax Act, 2025). If you bought on several days, enter a row for each lot "
                f"sold, or try the {ui.tool('sip-capital-gains-calculator', 'FIFO calculator for regular purchases')}.",
                "<b>Gift and inheritance.</b> You take the previous owner’s cost and the time they held the shares. "
                f"See {ui.brk('inherited-property')}.",
                "<b>Shares bought off the exchange.</b> A long-term gain on listed shares gets the 12.5% rate over "
                "₹1.25 lakh only if STT was paid when you bought them, apart from cases the government has "
                "listed (notification 60/2018 covers, for example, shares bought before 1 October 2004). Otherwise "
                "it is taxed at 12.5% with no free limit and no 2018 rule.",
                "<b>Non-residents</b> pay the same rates. The broker may have deducted tax already: take that from your "
                "tax and claim the rest back in your return.",
                f"<b>Losses</b> must be reported in a return filed by the due date to carry forward. "
                f"The {ui.tool('tax-loss-harvesting-calculator', 'tax-loss harvesting calculator')} shows how to use them."])),
            ("Questions", ui.faq([
                ("Do I pay tax if my income is below the tax limit?",
                 "If you are a resident and your other income is below the basic exemption limit (₹4 lakh in the new regime), the "
                 "gap is taken off your gains before tax. The ₹1.25 lakh free limit then applies to what is left. "
                 "The 87A rebate does not cover tax on these gains."),
                ("Is the ₹1.25 lakh for each year?",
                 "Yes, for each tax year and each person, on long-term gains from listed shares, equity mutual funds and "
                 "units of business trusts. Unused amounts do not carry over."),
                ("Do I need to pay tax before filing my return?",
                 "Yes. Gains count towards advance tax. If the gain comes after an instalment date, paying the tax with "
                 "the next instalment or by 31 March avoids interest for the earlier dates. See the "
                 f"{ui.tool('advance-tax-calculator', 'advance tax calculator')}."),
                ("Where do I report share sales?",
                 "In the capital gains schedule of ITR-2 or ITR-3, sale by sale or in the broker’s summary form, along with the 31 January "
                 f"2018 price if you use it. Check your AIS first: see {ui.brk('check-ais-and-form-26as')} and the "
                 f"{ui.tool('capital-gains-statement-analyser', 'capital gains statement analyser')}."),
                ("What about shares I sold in an earlier year?",
                 "Enter one tax year at a time. This calculator uses the rates for sales on or after 23 July 2024. "
                 "Sales from 1 April 2024 to 22 July 2024 were taxed at 15% and 10% and are not covered."),
            ])),
        ],
        sources=[ACT, MEMO,
                 ("Income Tax Department: capital gains on shares and securities", "https://www.incometax.gov.in/iec/foportal/")],
        verified=VERIFIED,
    ))
    return out
