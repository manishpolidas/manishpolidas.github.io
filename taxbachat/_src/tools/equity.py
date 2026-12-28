"""Shares and mutual funds: capital gains on shares, funds and SIPs, tax-loss harvesting and dividends.

Scripts: static/t/eq-common.js (shared), eq-share.js, eq-mf.js, eq-sip.js, eq-harvest.js, eq-dividend.js.
Tests: tests/equity*.json (one page per file, so one file for each calculator).
"""

from taxjs import F, rupees

VERIFIED = "2026-12-09"

ACT = ("Income-tax Act, 2025: sections 2(101), 67, 72, 76, 90, 93, 108, 111, 121, 196, 197, 198, 207, 393 and 397 "
       "(Gazette of India, 21 August 2025)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
MEMO = ("Finance Bill, 2026: explanatory memorandum on direct taxes (surcharge on gains and dividends, section 93, buy-back)",
        "https://www.indiabudget.gov.in/doc/memo.pdf")
RULES = ("Income-tax Rules, 2026: rules 75 and 211 (Form 41 and Form 121)", "https://egazette.gov.in/")
EFILE = ("Income Tax e-filing portal: help on capital gains and Schedule CG", "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services")

FUNDS = [("eq", "Equity-oriented fund (65% or more in Indian shares)"),
         ("debt", "Debt fund (more than 65% in debt and money market)"),
         ("etf", "Gold, silver or international ETF bought on the exchange"),
         ("other", "Other fund: gold or international fund of funds, hybrid under 65% in both")]


HOW = [("bought", "Bought them"), ("inherited", "Inherited, or got by gift or will")]
INH_URL = "https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf"
INH_SRC = ("Income-tax Act, 2025, section 73(1) (Table, Sl. No. 1), sections 2(101)(c) and 90(9)-(10): cost and holding period of inherited or gifted assets", INH_URL)
HOW_HINT = ("<b>Bought them</b>: enter your own purchase date and price. "
            "<b>Inherited, or got by gift or will</b>: enter the previous owner’s purchase date and cost, "
            "as their holding period and cost count as yours.")


# round-106 H14, H15 (mutual funds, shares): the sale and the other income first, the rest folded. Every box keeps its name, default,
# words and sums; a fold with a figure in it opens by itself (openFilled in static/tools.js). New words are in English on every language page.
def _en(text):
    return f'<span lang="en-IN">{text}</span>'


def statement_first(ui, what, who):
    """The line above the form for someone with many sales."""
    return (f'<p class="small" lang="en-IN"><b>Many {what}?</b> Open the CSV from {who} in the '
            + ui.tool("capital-gains-statement-analyser", "capital gains statement analyser")
            + " instead. It is not uploaded.</p>")


def how(ui, what="shares you sold"):
    return ui.opt("How you got them", ui.sel("how", f"Did you buy the {what}, or inherit them?", HOW, HOW_HINT, pick="bought"),
                  _en("Inherited, a gift?"))


def person(ui, note="", fold=False):
    """The few facts about the person that every calculator here needs for the tax. fold: only the income in view (round-106)."""
    fld, seg = ui.fld, ui.seg
    inc = fld("inc", "Your other taxable income this year",
              "Salary, interest, rent and so on after deductions, without these gains. 0 if none.", "12,00,000")
    rest = (seg("regime", "Tax regime", [("new", "New"), ("old", "Old")], p="regime")
            + fld("age", "Your age on 31 March", "Over 60 or 80 changes the old regime only", "30", p="age")
            + seg("res", "Where you live for tax", [("res", "Resident"), ("nr", "Non-resident")], p="res"))
    if fold:
        return ui.fs("Your income", inc, note) + ui.opt(_en("Regime and residence"), rest, _en("New, resident"))
    return ui.fs("Your income", inc + rest, note)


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
        date("bd_{i}", "Bought on")
        + date("sd_{i}", "Sold on")
        + fld("qt_{i}", "Quantity", "Number of shares sold", "100", dec=True)
        + fld("bp_{i}", "Buy price a share", "₹, without charges. 0 for bonus shares.", "500", dec=True)
        + fld("sp_{i}", "Sell price a share", "₹, without charges", "900", dec=True)
        + ui.opt("Kind of share",
                 sel("ty_{i}", "Kind of share", [("listed", "Listed share, bought and sold on an exchange"),
                                                 ("offmkt", "Listed share, STT not paid when you bought it"),
                                                 ("unlisted", "Unlisted share")], pick="listed")
                 + fld("nm_{i}", "Share name", "Optional, to tell the sales apart", "Infosys", kind="text"),
                 _en("Taken as listed"))
        + ui.opt("Charges and the 2018 price",
                 fld("bc_{i}", "Charges when buying", "Brokerage, stamp duty, GST on them. Leave out STT.", dec=True)
                 + fld("sc_{i}", "Charges when selling", "Brokerage, DP charges, GST on them. Leave out STT.", dec=True)
                 + fld("fm_{i}", "Price on 31 January 2018 a share",
                       "Only for listed shares bought before 1 February 2018: the highest price quoted that day", dec=True))
    )
    share_form = (
        statement_first(ui, "sales", "your broker")
        + ui.rep("s", "Your sales", sale, label="Sale", add="Add another sale", most=20,
               note="One row for each purchase you sold. Sold shares bought on different days? Add a row for each day.")
        + person(ui, fold=True)
        + how(ui)
        + losses(ui)
    )
    out.append(dict(
        slug="share-capital-gains-calculator", rbar=True,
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
               "In the new regime the 87A rebate (now section 156) does not reduce tax on these gains. In the old regime the rebate (up to ₹12,500, where total income is ₹5 lakh or less) can cover tax on short-term gains on listed shares and equity funds, but not on their long-term gains. Unused basic exemption can reduce the gains in both regimes: a resident whose "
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
                f"See {ui.brk('inherited-property')}. Choose “Inherited, or got by gift or will” above and enter the previous owner’s purchase date and cost; the 31 January 2018 rule goes by their purchase date.",
                "<b>Shares bought off the exchange.</b> A long-term gain on listed shares gets the 12.5% rate over "
                "₹1.25 lakh only if STT was paid when you bought them, apart from cases the government has "
                "listed (notification 60/2018 covers, for example, shares bought before 1 October 2004). Otherwise "
                "it is taxed at 12.5% with no free limit and no 2018 rule.",
                "<b>Non-residents</b> pay the same rates. The broker may have deducted tax already: take that from your "
                "tax and claim the rest back in your return.",
                f"<b>Losses</b> must be reported in a return filed by the due date to carry forward. "
                f"The {ui.tool('tax-loss-harvesting-calculator', 'tax-loss harvesting calculator')} shows how to use them."])),
            ("Questions", ui.faq([
                ("My company is buying back my shares. Is that taxed the same way?",
                 "From tax year 2026-27, yes: buyback money is a capital gain on the shares the company accepts, at these same rates. "
                 "Compare tendering with selling on the market in the " + ui.tool("buyback-tax-calculator", "share buyback tax calculator") + "."),
                ("Do I pay tax if my income is below the tax limit?",
                 "If you are a resident and your other income is below the basic exemption limit (₹4 lakh in the new regime), the "
                 "gap is taken off your gains before tax. The ₹1.25 lakh free limit then applies to what is left. "
                 "The 87A rebate: new regime, none on these gains; old regime, it can cover tax on short-term gains (income up to ₹5 lakh) but not on long-term gains from listed shares and equity funds."),
                ("Is the ₹1.25 lakh for each year?",
                 "Yes, for each tax year and each person, on long-term gains from listed shares, equity mutual funds and "
                 "units of business trusts. Unused amounts do not carry over."),
                ("Do I need to pay tax before filing my return?",
                 "Yes. Gains count towards advance tax. If the gain comes after an instalment date, paying the tax with "
                 "the next instalment or by 31 March avoids interest for the earlier dates. See the "
                 f"{ui.tool('advance-tax-calculator', 'advance tax calculator')}."),
                ("What if I inherited the shares or got them as a gift?",
                 "Choose “Inherited, or got by gift or will” and enter the previous owner’s purchase date and cost: their cost is yours and their "
                 "holding period counts as yours (Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10)). "
                 "The 31 January 2018 rule goes by their purchase date."),
                ("Where do I report share sales?",
                 f"ITR-1 can take long-term gains on listed shares and equity funds up to {rupees(F.L['ltcgExempt'])} if nothing else rules it "
                 "out (ITR-4 too, with presumptive business income). Otherwise use the capital gains schedule of ITR-2, or ITR-3 if you "
                 "have business income, sale by sale or in the broker’s summary form, along with the 31 January "
                 f"2018 price if you use it. See {ui.tool('which-itr-form', 'which ITR form')} for the other bars. Check your AIS first: see {ui.brk('check-ais-and-form-26as')} and the "
                 f"{ui.tool('capital-gains-statement-analyser', 'capital gains statement analyser')}."),
                ("What about shares I sold in an earlier year?",
                 "Enter one tax year at a time. This calculator uses the rates for sales on or after 23 July 2024. "
                 "Sales from 1 April 2024 to 22 July 2024 were taxed at 15% and 10% and are not covered."),
            ])),
        ],
        sources=[INH_SRC, ACT, MEMO,
                 ("Income Tax Department: capital gains on shares and securities", "https://www.incometax.gov.in/iec/foportal/")],
        verified=VERIFIED,
    ))

    # ------------------------------------------------------------------ mutual funds
    mrow = (
        sel("ty_{i}", "Fund type", FUNDS, "Not sure? See the table below the calculator", pick="eq")
        + date("bd_{i}", "Bought on", "For regular instalments use the SIP calculator")
        + date("sd_{i}", "Sold on")
        + fld("ci_{i}", "Amount invested", "₹ you paid for these units", "5,00,000")
        + fld("rv_{i}", "Redemption value", "₹: units × NAV on the day, before exit load", "8,00,000")
        + ui.opt("Exit load and the 2018 value",
                 fld("xl_{i}", "Exit load or other charges on selling", "₹. Leave out STT.", dec=True)
                 + date("rd_{i}", "Date you got the units", "Only for inherited or gifted debt fund units: the 1 April 2023 rule is counted from this date")
                 + fld("fm_{i}", "Value of these units on 31 January 2018", "₹ (units × NAV). Only for equity funds bought before 1 February 2018.", dec=True)
                 + fld("nm_{i}", "Fund name", "Optional, to tell the rows apart", "Flexi cap fund", kind="text"),
                 "And name")
    )
    mf_form = (
        statement_first(ui, "redemptions", "your fund house or broker")
        + ui.rep("m", "Your redemptions", mrow, label="Redemption", add="Add another redemption", most=20,
               note="One row for each fund you sold, and one for each purchase date if you bought on several days.")
        + person(ui, fold=True)
        + how(ui, "units you redeemed")
        + ui.opt("IDCW (dividends)",
                 fld("idcw", "IDCW (dividend) received from funds this year",
                     "Payouts from IDCW plans, added to your income at slab rates", "0"), "If you got any")
        + losses(ui)
    )
    out.append(dict(
        slug="mutual-fund-tax-calculator",
        group="invest",
        also=["tax"],
        order=11,
        name="Mutual fund tax calculator",
        blurb="Tax on equity, debt, gold, international and hybrid funds you sell, by fund type and holding period, with IDCW.",
        keywords=["mutual fund", "sip", "equity fund", "debt fund", "gold fund", "international fund", "fund of funds", "hybrid",
                  "arbitrage", "idcw", "dividend plan", "etf", "specified mutual fund", "ltcg", "stcg", "redemption"],
        h1="Mutual fund tax calculator",
        lede="Pick the type of fund, enter when you bought and sold and the amounts, and see whether the gain is short or "
             "long term, which rate applies and the tax. Equity, debt, gold, international and hybrid funds are all taxed differently.",
        form=mf_form,
        script="t/eq-mf.js",
        scripts=("t/eq-common.js",),
        example={"ty_1": "eq", "bd_1": "2024-08-05", "sd_1": "2026-11-10", "ci_1": "500000", "rv_1": "800000",
                 "inc": "2000000", "regime": "new"},
        empty="Add a redemption to see the gain and the tax.",
        related=["ltcg-exemption-on-shares", "indexation-on-debt-funds", "long-term-holding-periods", "elss",
                 "tax-loss-harvesting", "carry-forward-losses", "shares-bought-before-february-2018", "advance-tax"],
        assume="Assumes the fund type you pick is right for the units you hold, the gain is a capital gain (you are not a trader), "
               "and all redemptions are in one tax year on or after 23 July 2024.",
        sections=[
            ("Which kind of fund is yours?", "<p>The law sorts funds by what they hold, not by what the fund house calls them. "
             "Check the portfolio split in the fund’s factsheet.</p>" + ui.table(
                 ["Fund", "Treated as", "Long-term after", "Short-term gain", "Long-term gain"],
                 [["Equity funds, ELSS, index funds and ETFs on Indian shares, aggressive hybrid, most arbitrage and equity savings funds (65% or more in Indian shares)",
                   "Equity-oriented", "12 months", "20%", "12.5% over ₹1.25 lakh a year"],
                  ["Liquid, short-duration, corporate bond, gilt and other debt funds, conservative hybrid (more than 65% in debt and money market), bought from 1 April 2023",
                   "Specified mutual fund", "Never", "Slab rate", "Slab rate too: no long-term rate"],
                  ["The same debt funds bought before 1 April 2023", "Debt fund, older units", "24 months", "Slab rate", "12.5%, no indexation"],
                  ["Gold, silver and international ETFs listed on an exchange", "Other listed unit", "12 months", "Slab rate", "12.5%"],
                  ["Gold and international fund of funds, and hybrids under 65% in both shares and debt, bought from the fund house",
                   "Other fund", "24 months", "Slab rate", "12.5%"]])
             + "<p>Since 1 April 2025 a fund counts as a <em>specified mutual fund</em> only if it invests more than 65% in debt and money "
               "market instruments (or 65% or more in units of such a fund). Before that the line was 35%. Gold, silver and "
               "international funds and many hybrids that were pulled into slab rates in 2023 are therefore back to "
               "long-term treatment. A fund of funds that invests in other equity funds counts as equity-oriented only "
               "if it puts at least 90% in an exchange-traded fund that itself holds 90% in Indian shares.</p>"),
            ("How it works", ui.steps([
                ("Gain", "What you received (units × NAV), less exit load, less what you paid for the units."),
                ("Clock", "Equity funds and listed ETFs: more than 12 months is long-term. Other funds: more than 24 months. "
                 "Debt fund units bought from 1 April 2023 never become long-term."),
                ("2018 rule", "Equity fund units bought before 1 February 2018 use the higher of your cost and the lower of the "
                 "31 January 2018 value and the sale value."),
                ("Set off and free limit", "Losses are set off first. The first ₹1.25 lakh of long-term gains on equity funds and "
                 "listed shares in the year is tax-free, shared with the shares you sold."),
                ("Tax", "Worked out on top of your other income, with IDCW added at slab rates."),
            ])),
            ("A worked example", "<p>You put ₹5,00,000 in an equity fund on 5 August 2024. On 10 November 2026 your units "
             "are worth ₹8,00,000. Your other income is ₹20 lakh in the new regime.</p>" + ui.table(
                 ["Step", "Sum", "Amount"],
                 [["Gain", "₹8,00,000 − ₹5,00,000", "₹3,00,000"], ["Held", "27 months: long-term", ""],
                  ["Tax-free", "First ₹1,25,000", "₹1,25,000"], ["Taxed at 12.5%", "₹1,75,000 × 12.5%", "₹21,875"],
                  ["Cess at 4%", "₹21,875 × 4%", "₹875"], ["Tax", "", "₹22,750"]])
             + "<p>Had the same units been a debt fund bought after 1 April 2023, the whole ₹3,00,000 would be added to "
               "your income and taxed at your slab rate, 25% plus cess at ₹23 lakh of income, for ₹78,000.</p>"),
            ("IDCW and switches", ui.bullets([
                "<b>IDCW</b> (income distribution cum capital withdrawal, once called the dividend option) is taxed as "
                "your income at slab rates in the year you get it, whatever the fund type. A fund house deducts 10% tax "
                "if it pays you more than ₹10,000 in a year. From 2026-27 no interest on a loan taken to invest can be "
                f"deducted from it. See the {ui.tool('dividend-tax-calculator', 'dividend tax calculator')}.",
                "<b>Growth plans</b> pay nothing until you sell, and the gain is then a capital gain as above.",
                "<b>Switching</b> from one fund to another, even in the same fund house, is a sale and a purchase: "
                "it can create a gain and restarts the clock.",
                "<b>Regular instalments.</b> Units are sold first-in, first-out, each with its own date. Use the "
                f"{ui.tool('sip-capital-gains-calculator', 'SIP capital gains calculator')}.",
                "<b>ELSS</b> units are equity-oriented funds; the 3-year lock-in is separate from the 12-month clock "
                f"(see {ui.brk('elss')})."])),
            ("Mistakes people make", ui.bullets([
                "<b>Assuming every debt fund gets 12.5%.</b> Units bought from 1 April 2023 are taxed at slab rates "
                "however long you hold them. The 2024 change removed indexation but did not bring them back to long-term.",
                "<b>Assuming a hybrid is equity.</b> Aggressive hybrids qualify; conservative hybrids are debt; multi-asset funds "
                "depend on their mix. Check the factsheet.",
                "<b>Counting the ₹1.25 lakh limit again for each fund.</b> It is one limit for shares and equity funds together.",
                "<b>Using the folio’s current value for gains you haven’t sold.</b> Only units you redeem are taxed.",
                "<b>Forgetting the 2018 value</b> for equity funds bought before 1 February 2018."])),
            ("Questions", ui.faq([
                ("Are gold funds taxed like equity funds?",
                 "No. Gold ETFs and gold funds are not equity-oriented, so there is no ₹1.25 lakh free limit and short-term "
                 "gains are taxed at slab rates. Listed gold ETFs become long-term after 12 months; gold fund of funds "
                 "after 24 months. Long-term gains are taxed at 12.5% without indexation."),
                ("How are international funds taxed?",
                 "A fund that invests abroad does not hold 65% in Indian shares, so it is not equity-oriented. Bought from "
                 "the fund house, it is long-term after 24 months at 12.5%; sooner, at your slab rate. An international ETF "
                 "listed on an Indian exchange follows the 12-month clock."),
                ("What if I inherited the units or got them as a gift?",
                 "Choose “Inherited, or got by gift or will” and enter the previous owner’s purchase date and cost: their cost is yours and their "
                 "holding period counts as yours (Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10)). "
                 "For debt fund units the 1 April 2023 rule is counted from the date you got the units; whether the previous owner’s "
                 "purchase date counts instead is not settled here, so check with a chartered accountant."),
                ("Is there a tax-free limit for debt funds?",
                 "No. The ₹1.25 lakh limit is only for equity-oriented funds and listed shares."),
                ("Do I need to pay tax if my income is low?",
                 "A resident whose other income is below the basic exemption limit has the unused part taken off the gains "
                 "first. The 87A rebate (now section 156) helps with slab-rate gains. In the new regime it does not reduce tax at 20% or 12.5%. In the old regime (income up to ₹5 lakh) it can, except on long-term gains from equity funds."),
            ])),
        ],
        sources=[INH_SRC, ACT, MEMO, ("AMFI: how mutual fund categories are defined (SEBI categorisation)", "https://www.amfiindia.com/")],
        verified=VERIFIED,
    ))

    # ------------------------------------------------------------------ SIP
    irow = (
        date("dt_{i}", "Instalment date")
        + fld("am_{i}", "Amount invested", "₹ debited, after stamp duty", "10,000")
        + fld("nv_{i}", "NAV", "On the allotment date, from your statement", "100", dec=True)
        + fld("un_{i}", "Units, if you know them", "Leave blank to use the amount divided by the NAV", dec=True)
    )
    sip_form = (
        ui.fs("Your fund", sel("ty", "Fund type", FUNDS, "Equity, debt, gold and others are taxed differently", pick="eq"))
        + ui.rep("i", "Your instalments", irow, label="Instalment", add="Add another instalment", most=60,
                 note="Each SIP debit is one purchase with its own date. For a long SIP, paste the lines below instead.")
        + ui.opt("Paste many instalments at once",
                 ui.area("paste", "One instalment on each line: date, amount, NAV",
                         "Like 2025-01-05, 10000, 100.5. Dates as 2025-01-05 or 05-01-2025. Stays in this browser, and is left out of share links.",
                         "2025-01-05, 10000, 100\n2025-02-05, 10000, 125", rows=6),
                 "Optional")
        + ui.fs("What you redeemed",
                date("rd", "Redemption date")
                + seg("rm", "You redeemed", [("units", "A number of units"), ("amount", "An amount")])
                + fld("rq", "Units or amount", "The units, or the ₹ amount, as chosen above", "200", dec=True)
                + fld("rn", "NAV on the redemption date", "₹ a unit", "300", dec=True)
                + ui.opt("Exit load and the 2018 NAV",
                         fld("rx", "Exit load or other charges on selling", "₹ in all. Leave out STT.", dec=True)
                         + fld("n18", "NAV on 31 January 2018", "Only for equity funds with instalments before 1 February 2018", dec=True)))
        + person(ui)
        + losses(ui)
    )
    out.append(dict(
        slug="sip-capital-gains-calculator",
        next=[("tax-loss-harvesting-calculator", "Use the ₹1.25 lakh exemption before 31 March"), ("advance-tax-calculator", "Advance tax on the gain"), ("which-itr-form", "Which ITR form to file")],
        group="invest",
        also=["tax"],
        order=12,
        name="SIP capital gains calculator",
        blurb="List your SIP instalments and a redemption: first-in first-out lots, each one's holding period, the short and long-term split and the tax.",
        desc="SIP capital gains calculator: from your instalments and a redemption, first-in first-out lots, each "
             "one’s holding period, the short and long-term split and tax.",
        keywords=["sip", "systematic investment plan", "fifo", "first in first out", "units", "redemption", "capital gains statement",
                  "monthly investment", "lots", "stcg", "ltcg"],
        h1="SIP capital gains calculator",
        lede="Every SIP instalment is a separate purchase with its own date, so one redemption can be part short-term and part "
             "long-term. Enter your instalments and what you sold, and see which units were sold, the gain on each lot and the tax.",
        form=sip_form,
        script="t/eq-sip.js",
        scripts=("t/eq-common.js",),
        example={"ty": "eq", "dt_1": "2025-01-05", "am_1": "10000", "nv_1": "100", "dt_2": "2025-02-05", "am_2": "10000",
                 "nv_2": "125", "dt_3": "2025-03-05", "am_3": "10000", "nv_3": "200", "dt_4": "2025-12-05", "am_4": "10000",
                 "nv_4": "250", "rd": "2026-02-10", "rm": "units", "rq": "200", "rn": "300", "inc": "2000000", "regime": "new"},
        empty="Add your instalments and the redemption to see the gain and the tax.",
        related=["elss", "ltcg-exemption-on-shares", "long-term-holding-periods", "indexation-on-debt-funds",
                 "shares-bought-before-february-2018", "carry-forward-losses", "tax-loss-harvesting"],
        assume="Assumes one fund and one redemption date, units sold first-in first-out, and the redemption is in one tax year on or after 23 July 2024. "
               "Check the units against your statement from CAMS or KFintech.",
        sections=[
            ("How SIP gains are worked out", ui.steps([
                ("Each instalment is a lot", "The date it was allotted, the amount, the NAV and so the units: amount ÷ NAV."),
                ("Sell the oldest lots first", "Units are treated as sold in the order bought (first in, first out). Your redemption "
                 "uses up the first lot, then the second, and so on, and may use only part of the last lot."),
                ("Gain on each lot", "Units sold × redemption NAV, less exit load, less what those units cost. "
                 "The cost of a part-used lot is in proportion to the units sold."),
                ("Clock for each lot", "An equity fund lot is long-term if held more than 12 months on the redemption date. "
                 "Other funds: 24 months. Debt fund lots bought from 1 April 2023 are taxed at slab rates whatever the time."),
                ("Add up and tax", "Short-term and long-term gains are totalled, losses set off, the ₹1.25 lakh free limit "
                 "applied to equity funds and the tax worked out on top of your other income."),
            ])),
            ("A worked example", "<p>You invested ₹10,000 on 5 January, 5 February and 5 March 2025 and on 5 December 2025 in an "
             "equity fund, at NAVs of ₹100, ₹125, ₹200 and ₹250. On 10 February 2026 you redeem 200 units at ₹300.</p>" + ui.table(
                 ["Instalment", "Units", "Sold", "Held", "Cost", "Value", "Gain"],
                 [["5 Jan 2025", "100", "100", "13 months: long-term", "₹10,000", "₹30,000", "₹20,000"],
                  ["5 Feb 2025", "80", "80", "12 months 5 days: long-term", "₹10,000", "₹24,000", "₹14,000"],
                  ["5 Mar 2025", "50", "20", "11 months: short-term", "₹4,000", "₹6,000", "₹2,000"]])
             + "<p>Long-term gains are ₹34,000, inside the ₹1.25 lakh free limit. The short-term gain of ₹2,000 is taxed at 20%: ₹400, "
               "₹416 with cess. You still hold 30 units from March and 40 from December.</p>"
               "<p>The example is already filled in on this page.</p>"),
            ("Rules worth knowing", ui.bullets([
                "<b>First in, first out</b> is the rule for securities held with a depository (section 67(7) of the Income-tax Act, "
                "2025). Fund houses use the same order in the capital gains statements they send.",
                "<b>Switches and STPs</b> are redemptions from one fund and instalments in the next. Enter the switch-out as the redemption "
                "and the switch-in as a new lot in the other fund.",
                "<b>Bonus units and IDCW reinvested</b> are lots too: IDCW reinvested is a purchase at the NAV; bonus units cost nil and keep the date they were allotted.",
                "<b>Stamp duty</b> of 0.005% on purchases is part of your cost. If your statement shows ₹9,999.50 invested, use that.",
                "<b>ELSS</b> units locked in for 3 years are still sold first-in first-out once the lock-in ends; "
                f"see {ui.brk('elss')}."])),
            ("Mistakes people make", ui.bullets([
                "<b>Treating the whole redemption as long-term</b> because the first instalment is old. Only the lots older than 12 months are.",
                "<b>Using today’s average NAV as cost.</b> Each lot has its own cost; the tax uses them in order, not an average.",
                "<b>Forgetting the free limit is shared.</b> The ₹1.25 lakh covers all your equity funds and shares in the year. "
                "Add gains from elsewhere under “The rest of your year”.",
                "<b>Mixing funds.</b> Use one fund at a time. Units of different funds are never matched with each other.",
                "<b>Pre-2018 instalments.</b> Equity lots bought before 1 February 2018 use the NAV of 31 January 2018 as a floor on their cost."])),
            ("Questions", ui.faq([
                ("Can I choose which units to sell, to get long-term gains?",
                 "Not for units held with the fund house or in demat: they are treated as sold oldest first. "
                 "Selling a smaller amount that fits within the oldest lots is the practical way."),
                ("How do I find the NAV for each instalment?",
                 "Your consolidated account statement (CAS) or the fund house’s statement lists the date, amount, NAV and units of each purchase."),
                ("Does it matter that the units are in a regular or a direct plan?",
                 "No. Tax works the same for both. Use the NAV and units from the statement for the plan you hold."),
                ("What if my SIP is in a debt fund?",
                 "Choose debt fund. Lots bought from 1 April 2023 are taxed at your slab rate whatever the holding period, and older lots "
                 "become long-term, at 12.5%, after 24 months."),
                ("What is the tax if I redeem everything in one year and earn little otherwise?",
                 "Enter your other income: if it is below the basic exemption limit, the unused part reduces the gains first. The 87A rebate (now section 156): new regime, none on these gains; old regime, it can cover the 20% short-term tax (income up to ₹5 lakh) but not the 12.5% long-term tax."),
            ])),
        ],
        sources=[ACT, MEMO, ("AMFI: investor education on capital gains statements", "https://www.amfiindia.com/")],
        verified=VERIFIED,
    ))

    # ------------------------------------------------------------------ tax-loss harvesting
    hrow = (
        fld("nm_{i}", "Holding", "Optional: its name", "XYZ Ltd", kind="text")
        + sel("ak_{i}", "What it is", [("eq", "Listed shares or an equity-oriented fund"),
                                       ("ot", "Anything else: debt fund, gold, unlisted shares")], pick="eq")
        + seg("tm_{i}", "Held", [("lt", "Past the long-term date"), ("st", "Not yet")],
              "Over 12 months for shares and equity funds, over 24 for other assets, never for debt funds bought from April 2023")
        + fld("ug_{i}", "Gain or loss on it now", "₹. A loss with a minus, like -40,000", "-40,000", neg=True)
        + fld("vl_{i}", "Its value now", "₹. Optional: used to estimate trading costs", "1,00,000")
    )
    # round-110 I8: the year's gains, one total of each kind of loss and the income; single holdings, dates and costs are folded.
    # Every older box keeps its name and default, and a fold that holds a figure opens by itself (openFilled in static/tools.js).
    hv_form = (
        ui.fs("Gains you have booked this year",
              fld("g_st", "Short-term gains on listed shares and equity funds", "Held 12 months or less. A net loss with a minus", "0", neg=True)
              + fld("g_lt", "Long-term gains on listed shares and equity funds", "Held over 12 months. A net loss with a minus", "0", neg=True),
              "Your capital gains statement or broker’s profit and loss report shows these for the year to date.")
        + ui.fs("Losses you could book",
                fld("tl_st", "Short-term losses, in all", "Shares and equity funds you still hold, now below cost, held 12 months or less", "60,000", neg=True)
                + fld("tl_lt", "Long-term losses, in all", "The same, held over 12 months", "0", neg=True),
                "One total of each is enough. Your broker’s holdings report shows them as unrealised losses.")
        + person(ui, fold=True)
        + ui.opt("List your holdings one by one",
            ui.rep("p", "Holdings you could sell", hrow, label="Holding", add="Add another holding", most=20,
                 note="Shows which to sell, and which gains fit the free limit. Leave out any loss you have counted in the totals above."),
            "Optional. For which to sell, and gains to book tax-free")
        + ui.opt("Is there still time?",
                 ui.date("sdt", "The day you plan to sell")
                 + ui.date("ltd", "Last trading day on or before 31 March", "From your stock exchange’s holiday list. We don’t give this date: look it up."),
                 "Optional. Check your sale date")
        + ui.opt("Cost of trading", fld("cp", "Cost of selling and buying back, as a % of the value",
                                       "About 0.25% for shares at a discount broker: STT on both sides, stamp duty, GST, charges. Mutual funds cost less.",
                                       "0.25", dec=True, val="0.25")
                 + fld("tl_vl", "What the holdings in your two totals are worth now", "₹. Used only to estimate the cost of selling them", "1,00,000"),
                 "0.25% of the value unless you change it")
        + ui.opt("Other gains, and losses from earlier years",
                       fld("g_sto", "Short-term gains on other assets", "Debt funds, unlisted shares: taxed at your slab rate", neg=True)
                       + fld("g_lto", "Long-term gains on other assets", "Taxed at 12.5%", neg=True)
                       + fld("bf_st", "Short-term losses brought forward", "Filed on time in earlier years")
                       + fld("bf_lt", "Long-term losses brought forward", "Filed on time in earlier years"))
    )
    out.append(dict(
        slug="tax-loss-harvesting-calculator",
        next=[("share-capital-gains-calculator", "Tax on the shares you sell"), ("advance-tax-calculator", "Advance tax on what is left"),
              ("bonus-dividend-stripping-checker", "Bonus stripping: is a loss ignored?"),  # round-64 bonus-dividend-stripping-checker
              ("tax-free-gain-room", "Low other income? Your tax-free gain room", "en")],  # round-64 tax-free-gain-room
        group="invest",
        also=["tax"],
        order=13,
        name="Tax-loss harvesting calculator",
        blurb="Which losses to book before 31 March to cut tax on this year’s gains, which gains to book tax-free, and the tax saved.",
        keywords=["tax loss harvesting", "book losses", "set off", "carry forward", "loss", "1.25 lakh", "ltcg harvesting",
                  "march", "wash sale", "stcg", "unrealised"],
        h1="Tax-loss harvesting calculator",
        lede="Enter this year’s gains, the losses you could book and your income. See if selling at a loss before 31 March is worth "
             "it, how much tax it saves, and how late you can leave it.",
        form=hv_form,
        script="t/eq-harvest.js",
        scripts=("t/eq-common.js",),
        example={"g_st": "100000", "g_lt": "50000", "nm_1": "Loss-making fund", "ak_1": "eq", "tm_1": "st", "ug_1": "-60000",
                 "vl_1": "100000", "nm_2": "Long-held shares", "ak_2": "eq", "tm_2": "lt", "ug_2": "300000", "vl_2": "500000",
                 "inc": "2000000", "regime": "new", "cp": "0.25"},
        empty="Enter your gains so far and the losses you could book.",
        related=["tax-loss-harvesting", "harvest-long-term-gains", "ltcg-exemption-on-shares", "carry-forward-losses",
                 "set-off-fo-losses", "long-term-holding-periods"],
        assume="Assumes tax year 2026-27 (to 31 March 2027), that you keep your other income as entered, and that the holdings are "
               "capital assets and not stock-in-trade. Whether to buy back is yours to decide.",
        sections=[
            ("What the law lets you do", ui.bullets([
                "<b>Short-term loss</b> against any capital gain, short or long term (section 108 of the Income-tax Act, 2025).",
                "<b>Long-term loss</b> only against long-term gains.",
                "<b>Unused losses</b> carry forward for 8 tax years (section 111), set off the same way, but only if you file your return "
                "by the due date (section 121). A belated return loses the carry-forward.",
                "<b>Gains and losses are netted automatically</b> in your return. You choose what to sell and when; the set-off follows. "
                "This calculator sets losses against the gains that cost most tax first.",
                "<b>Capital losses cannot be set off against salary, interest or other income.</b>"])),
            ("How the calculator decides", ui.steps([
                ("Tax on your gains so far", "Your booked gains, after brought-forward losses, taxed at 20%, 12.5% over ₹1.25 lakh, or your slab rate."),
                ("Try each loss", "Booking a loss only saves tax if there is a gain to set it against that is actually taxed. A long-term "
                 "loss against long-term gains under ₹1.25 lakh saves nothing this year."),
                ("Count the cost", "Selling and buying back costs STT, stamp duty, GST and brokerage. A loss is booked only if the tax saved is more than that."),
                ("Use the free limit", "Any room left under ₹1.25 lakh of long-term gains on listed shares and equity funds is filled "
                 "with gains from your long-held holdings, which raises your cost for next time."),
            ])),
            ("A worked example", "<p>This year you have booked ₹1,00,000 of short-term gains and ₹50,000 of long-term gains on listed shares and "
             "funds. Your other income is ₹20 lakh. A fund bought a few months ago is down ₹60,000, and some long-held shares are up ₹3,00,000.</p>"
             + ui.table(["Move", "Effect"],
                        [["Book the ₹60,000 loss", "Sets off against the ₹1,00,000 short-term gain at 20%: saves ₹60,000 × 20% × 1.04 = ₹12,480"],
                         ["Book ₹75,000 of the long-term gain", "Fills the rest of the ₹1.25 lakh free limit (₹1.25 lakh − ₹50,000). No tax now, and a higher cost later"],
                         ["Trading costs", "About 0.25% of the value sold, a few hundred rupees here"]])
             + "<p>The example is filled in on this page.</p>"),
            ("Buying back: what the law says", "<p>You can sell a loss-making holding and buy it, or something like it, back later. "
             "Indian tax law has no <em>wash-sale rule</em> that disallows the loss because you bought again, as the United States does. "
             "But that is not the same as safe:</p>" + ui.bullets([
                 "A sale and purchase of the same shares on the same day can be netted as an intraday (speculative) trade, whose loss is a business loss, not a capital loss.",
                 "A transaction arranged only to create a tax loss can be challenged as not genuine, and the general anti-avoidance rule (Chapter on impermissible avoidance arrangements, section 179 and after) can apply to arrangements whose main purpose is a tax benefit.",
                 "Specific rules ignore losses on shares or units bought just before a record date and sold soon after, if a bonus issue or an exempt dividend is involved (section 175).",
                 "Buying back at a higher price, or waiting out the market, is a real risk: you may lose more than you save."])
             + "<p>This page does not say that buying back is safe. For large amounts, ask a chartered accountant.</p>"),
            ("Mistakes people make", ui.bullets([
                "<b>Booking a long-term loss to cut short-term tax.</b> A long-term loss cannot reduce a short-term gain.",
                "<b>Booking a long-term loss when long-term gains are under ₹1.25 lakh.</b> It would be wasted: those gains were not taxed anyway. It may still be worth carrying forward.",
                "<b>Leaving it to the last day.</b> Shares settle the next trading day, and 31 March can be a market holiday. "
                "So sell at the latest on the trading day before the year’s last trading day, and earlier if you can. Your stock exchange’s "
                "holiday list has the date. For a mutual fund, ask the fund house which day’s price and date your order gets.",
                "<b>Ignoring costs.</b> STT is paid on both the sale and the purchase of shares, and it is not allowed as a cost against the gain.",
                "<b>Forgetting to file on time.</b> Losses carry forward only if the return that shows them is filed by the due date."])),
            ("Questions", ui.faq([
                ("Can I set a loss against F&O or intraday profits?",
                 "No: those are business income. A capital loss cannot be set off against business income. "
                 f"See {ui.brk('set-off-fo-losses')}."),
                ("How long can I carry a loss forward?",
                 "8 tax years after the year it arose, if you file your return for that year by the due date. Carried-forward losses are set off in the same way."),
                ("Does harvesting gains help if I will not sell the shares again?",
                 "It costs trading charges and saves nothing if you would never sell above the free limit. It helps if you expect to sell later, because your "
                 f"cost goes up. See {ui.brk('harvest-long-term-gains')}."),
                ("What about my mutual fund SIP lots?",
                 f"Units sell first-in first-out, so you cannot pick a loss-making lot. Use the {ui.tool('sip-capital-gains-calculator', 'SIP capital gains calculator')} to see which lots a sale would use."),
                ("How do I keep track of losses I carry forward?",
                 f"Use the {ui.tool('loss-carry-forward-register', 'loss carry-forward register')}: it shows what each loss can be set off against and when it expires."),
            ])),
        ],
        sources=[ACT, MEMO],
        verified=VERIFIED,
    ))

    # ------------------------------------------------------------------ dividends
    drow = (
        fld("nm_{i}", "Company or fund", "Optional, to tell them apart", "Reliance Industries", kind="text")
        + sel("ky_{i}", "Paid by", [("co", "An Indian company (dividend)"), ("mf", "A mutual fund (IDCW)"),
                                    ("fo", "A foreign company")], pick="co")
        + fld("am_{i}", "Dividend received this year", "₹, before any tax deducted", "50,000")
        + fld("td_{i}", "Tax deducted (TDS), if you know", "From your AIS or Form 26AS. Blank: worked out for you.")
    )
    dv_form = (
        ui.rep("d", "Dividends you received", drow, label="Payer", add="Add another payer", most=30,
               note="TDS is counted for each company or fund separately, so list them one by one. Your AIS and Form 26AS show them.")
        + person(ui)
        + ui.opt("More detail",
                 fld("ie", "Interest paid on a loan used to buy these shares or units", "₹ for the year. Shown so you can see it no longer counts.")
                 + fld("it", "Interest income included in your other income", "Bank and bond interest. Used only to check Form 121.")
                 + chk("f121", "I have given Form 121 (15G or 15H) to these payers", "Then no TDS is deducted")
                 + fld("tr", "Treaty rate on dividends, for non-residents (%)", "Leave blank if none. Read the dividends article of the treaty.", "10", dec=True))
    )
    out.append(dict(
        slug="dividend-tax-calculator",
        next=[("advance-tax-calculator", "Advance tax on dividends"), ("income-tax-calculator", "Your full income tax"),
              ("reit-invit-distribution-calculator", "Tax on REIT and InvIT payouts"),  # round-64 reit-invit-distribution-calculator
              ("bonus-dividend-stripping-checker", "Dividend stripping: is your loss ignored?"),  # round-64 bonus-dividend-stripping-checker
              ("company-loan-to-shareholder-checker", "Loan from your own company? Is it a dividend?", "en")],  # round-65 company-loan-to-shareholder-checker
        group="invest",
        also=["tax"],
        order=14,
        name="Dividend tax calculator",
        blurb="Tax on dividends and fund IDCW at your slab rate, TDS above ₹10,000 from each payer, non-resident rates and Form 121.",
        keywords=["dividend", "tds on dividend", "194", "idcw", "form 15g", "form 15h", "form 121", "interest deduction",
                  "nri dividend", "treaty", "dtaa", "surcharge on dividend", "393"],
        h1="Dividend tax calculator",
        lede="Dividends from companies and IDCW from funds are added to your income and taxed at your slab rate. List who paid you "
             "and see the tax, the TDS already deducted, what is left to pay or claim back, and whether you can stop TDS with Form 121.",
        form=dv_form,
        script="t/eq-dividend.js",
        scripts=("t/eq-common.js",),
        example={"nm_1": "Company A", "ky_1": "co", "am_1": "50000", "nm_2": "Company B", "ky_2": "co", "am_2": "8000",
                 "inc": "2000000", "regime": "new", "res": "res"},
        empty="Add a payer and the dividend to see the tax.",
        related=["form-15g-15h", "buyback-taxed-as-capital-gains", "dtaa-relief-and-foreign-tax-credit", "advance-tax",
                 "check-ais-and-form-26as", "savings-interest-80tta", "tax-free-bonds"],
        assume="Assumes tax year 2026-27, that you gave your PAN to the payers, and that dividends are the only income "
               "of the non-resident kind in India. Surcharge on dividends is capped at 15%.",
        sections=[
            ("How dividends are taxed", ui.steps([
                ("In your hands", "Since 2020-21 companies and funds do not pay tax on dividends. You pay it, as income from other sources, in the year the dividend is paid."),
                ("At your slab rate", "The dividends are added to your other income. In the new regime the 87A rebate (now section 156) can make the tax nil if your total income is up to ₹12 lakh. "
                 "The surcharge on the dividend part is capped at 15%."),
                ("TDS comes off first", "A company or mutual fund that pays you more than ₹10,000 in the year deducts 10% before paying. The limit is for each payer, not in total."),
                ("Settle the difference", "If TDS is more than your tax, claim a refund in your return. If it is less, pay the rest as advance tax or self-assessment tax."),
            ])),
            ("TDS on dividends at a glance", ui.table(
                ["Who receives it", "Rate", "Threshold", "Section"],
                [["Resident, from an Indian company", "10%", "For an individual: none deducted if the dividend is paid other than in cash and is ₹10,000 or less in the year from that company. An HUF, or a dividend paid in cash: from the first rupee", "393(1) Sl. 7 and 393(4) Sl. 10"],
                 ["Resident, IDCW from a mutual fund", "10%", "Above ₹10,000 in the year, for each fund house", "393(1) Sl. 4(i)"],
                 ["Resident who has not given a PAN", "20%", "The same limits", "397(2)"],
                 ["Non-resident", "20% plus cess", "None; the treaty rate can be lower", "207, 393(2)"],
                 ["Resident, foreign company", "None in India", "", "Taxed in your return"]])
             + "<p>The ₹10,000 limit was ₹5,000 until 2024-25. For company dividends the 2025 Act sets no general limit; the ₹10,000 relief is for an individual shareholder paid by a mode other than cash. The calculator assumes that is you.</p>"),
            ("A worked example", "<p>Your other income is ₹20 lakh in the new regime. Company A paid you ₹50,000 in dividend and Company B paid ₹8,000.</p>"
             + ui.table(["Step", "Sum", "Amount"],
                        [["Dividends", "₹50,000 + ₹8,000", "₹58,000"],
                         ["Tax at the 25% slab", "₹58,000 × 25%", "₹14,500"],
                         ["Cess at 4%", "₹14,500 × 4%", "₹580"],
                         ["Tax", "", "₹15,080"],
                         ["TDS", "10% of ₹50,000 from A; nothing from B, whose ₹8,000 is under ₹10,000", "₹5,000"],
                         ["Still to pay", "₹15,080 − ₹5,000", "₹10,080"]])
             + "<p>The example is already filled in on this page.</p>"),
            ("Interest on a loan: no longer deductible", "<p>Before 2026-27 you could deduct interest on money borrowed to buy shares or fund units "
             "from the dividend, up to 20% of the dividend. The Finance Act, 2026 removed that: from 1 April 2026 no deduction is allowed for interest against "
             "dividend or mutual fund income (section 93(2) of the Income-tax Act, 2025). The Memorandum to the Finance Bill, 2026 words the date as applying from 2025-26 onwards; "
             "for 2026-27, the year of this page, it is disallowed either way.</p>"),
            ("Form 121: stop the TDS", ui.bullets([
                "Form 121 replaced Forms 15G and 15H from 1 April 2026 (rule 211 of the Income-tax Rules, 2026). It is for residents whose tax for the year will be nil.",
                "Under 60, the dividend, interest and similar income it covers must also be within the basic exemption limit. At 60 or over, no such cap.",
                "Give it at the start of the year to each payer, with your PAN. A declaration without a PAN is invalid.",
                "From 1 April 2027, investors holding listed securities in demat can give one declaration to the depository, which passes it on (section 84 of the Finance Act, 2026). Not yet for 2026-27.",
                f"See {ui.brk('form-15g-15h')}."])),
            ("Non-residents", ui.bullets([
                "Dividends from Indian companies are taxed at 20% plus cess (section 207), whatever your other income, with no deduction allowed against them.",
                "A tax treaty can lower the rate. You usually need a tax residency certificate from your country and Form 41 (rule 75 of the Income-tax Rules, 2026, which replaced Form 10F) for the payer to apply it.",
                "If your only Indian income is such dividends and the payer deducted at the full rate, you need not file a return (section 207(8)).",
                f"See {ui.brk('dtaa-relief-and-foreign-tax-credit')} and the {ui.tool('foreign-tax-credit-calculator', 'foreign tax credit calculator')}."])),
            ("Mistakes people make", ui.bullets([
                "<b>Thinking dividends under ₹10,000 are tax-free.</b> No TDS is deducted, but they are taxable and show in your AIS.",
                "<b>Adding up payers for the ₹10,000 limit.</b> It applies to each company or fund on its own.",
                "<b>Deducting loan interest.</b> Not allowed against dividends from 2026-27.",
                "<b>Treating a buyback as a dividend.</b> From 2026-27 money from a buyback is a capital gain: "
                f"see {ui.brk('buyback-taxed-as-capital-gains')}.",
                "<b>Missing the dividend in advance tax.</b> Dividends count for advance tax, in the instalments after they are paid."])),
            ("Questions", ui.faq([
                ("Are dividends taxed at 10%?",
                 "No. 10% is the TDS rate. Your tax is at your slab rate, so TDS can be too low or too high for you."),
                ("Do I owe tax on dividends if my income is below ₹12 lakh?",
                 "Not in the new regime if your total income, dividends included, is up to ₹12 lakh: the rebate cancels the slab tax. TDS deducted is then refunded when you file."),
                ("Where do I report dividends?",
                 "Under income from other sources in ITR-1 or ITR-2. Match them with your AIS: see "
                 f"{ui.brk('check-ais-and-form-26as')}."),
                ("What about the dividends my company stock pays into my demat account?",
                 "Same: taxed as income, with TDS above ₹10,000 from each company. The dividends are credited to the bank account linked to your demat."),
                ("Is there a tax-free amount of dividend?",
                 "No separate limit. Dividends are part of your income, so the basic exemption and the rebate apply to the total."),
            ])),
        ],
        sources=[ACT, MEMO, RULES,
                 ("Income Tax Department: Form 121 and TDS declarations", "https://www.incometax.gov.in/iec/foportal/")],
        verified=VERIFIED,
    ))
    return out
