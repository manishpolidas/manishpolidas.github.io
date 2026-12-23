"""Trading calculators: intraday share trading (a speculative business) and futures and options (a
non-speculative business). The sums for both are in static/t/trade-lib.js. See _src/TOOLS.md."""

VERIFIED = "2026-12-17"

from tools.business_tax import AUDIT_FORMS, S_FORMS

SOURCES = [
    ("NSE circular NSE/FATAX/73524 (31 March 2026): STT rates on futures and options from 1 April 2026",
     "https://nsearchives.nseindia.com/content/circulars/FATAX73524.pdf"),
    ("Income-tax e-filing portal: set-off and carry forward of losses under the Income-tax Act, 2025",
     "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/set-offcarry-forward-losses"),
    ("Income-tax e-filing portal: returns, due dates, and section 121 (losses need a return filed on time)",
     "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/income-tax-returns"),
    ("Income-tax e-filing portal: individuals with business income (ITR-3, ITR-4, leaving the new regime)",
     "https://www.incometax.gov.in/iec/foportal/help/individual-business-profession"),
    ("Income Tax Department: section 113 of the Income-tax Act, 2025 (speculation business losses)",
     "https://www.incometaxindia.gov.in/w/section-113-98"),
    ("Income Tax Department: section 63 of the Income-tax Act, 2025 (tax audit)",
     "https://www.incometaxindia.gov.in/w/section-63-130"),
    ("Income Tax Department: FAQs on Form No. 26, the tax audit report",
     "https://www.incometaxindia.gov.in/documents/d/guest/form-26-faqs"),
    ("TaxGuru: provisions on tax audit under the Income-tax Act, 2025 (section 63 limits, section 263 due dates of "
     "31 August and 31 October)",
     "https://taxguru.in/income-tax/provisions-related-tax-audit-income-tax-act-2025-faqs.html"),
    S_FORMS,
    ("ICAI: draft guidance note on tax audit under section 63 of the Income-tax Act, 2025 (1 December 2026)",
     "https://www.icai.org/post/dtc-exp-draft-01dec2026"),
]

CSS = (".trade-h{font-weight:600;font-size:15px;margin:20px 0 0}"
       ".trade-tot[hidden],.rep[hidden]{display:none}")


def _costs(ui, stt_small):
    fld = ui.fld
    return ui.opt(
        "Expenses of your trading",
        fld("brk", "Brokerage and exchange charges", "With GST, stamp duty and SEBI fees, from your contract notes")
        + fld("stt", "Securities transaction tax (STT)", stt_small)
        + fld("net", "Internet and phone", "The share you use for trading")
        + fld("dep", "Depreciation on your computer and phone",
              "A computer 40% a year of what’s left of its cost, a phone usually 15%, for the share used for "
              "trading; half that in the year you buy one if you use it for under 180 days")
        + fld("adv", "Advisory, data and software", "Research, charting and trading-tool subscriptions")
        + fld("oth", "Other trading costs", "Demat charges and anything else spent only on the trading"),
        "They lower your tax")


def _rest(ui, other_fld, cf_note):
    fld, seg, chk = ui.fld, ui.seg, ui.chk
    return (
        ui.fs("Your other income",
              fld("salary", "Gross salary", "For the year, before the standard deduction. No trading loss can reduce it",
                  "15,00,000", p="salary")
              + fld("other", "Interest, rent and other income", "Rent after its 30% deduction")
              + other_fld)
        + ui.opt("Capital gains on shares and funds",
                 fld("stcg", "Short-term gains on listed shares and equity funds", "Taxed at 20%")
                 + fld("ltcg", "Long-term gains on listed shares and equity funds",
                       "Taxed at 12.5% on the part above ₹1.25 lakh"),
                 "Only if you have them")
        + ui.opt("Losses from earlier years",
                 fld("bfs", "Speculative losses", "Intraday losses from the last four years, shown in returns filed on time")
                 + fld("bfb", "Other business losses",
                       "F&O and other business losses from the last eight years, shown in returns filed on time"),
                 cf_note)
        + ui.fs("You",
                seg("regime", "Your regime", [("new", "New"), ("old", "Old")], "The result shows both", p="regime")
                + fld("age", "Your age on 31 March 2027", "60 and 80 change the old regime only", "30", p="age")
                + seg("res", "Where you live for tax", [("res", "Resident"), ("nr", "Non-resident")], p="res")
                + fld("ded", "Deductions in the old regime", "80C, 80D and the rest (now sections 123 to 154). Ignored in the new regime"))
        + ui.opt("Tax audit and advance tax",
                 fld("oturn", "Turnover of your other businesses",
                     "Another trading account or business, so the audit test sees all of it")
                 + chk("cash", "More than 5% of your business receipts or payments were in cash",
                       "Trading through a broker is all by bank")
                 + chk("presum", "You declared presumptive income in any of the last five years",
                       "Under section 44AD (now 58)")
                 + fld("tds", "TDS on your salary and other income",
                     "For the whole of 2026-27. Blank: the tax on your salary alone, which your employer deducts")
                 + fld("paid", "Advance tax you’ve paid for 2026-27"),
                 "Optional")
    )


def tools(ui):
    E, fld, seg, tool, brk = ui.E, ui.fld, ui.seg, ui.tool, ui.brk

    # ------------------------------------------------------------------ intraday
    intra_form = (
        ui.fs("Your intraday trades",
              seg("mode", "How you’ll enter them", [("tot", "Totals"), ("row", "Trade by trade")],
                  "The totals are on your broker’s tax P&L")
              + '<div class="trade-tot">'
              + fld("win", "Profit on your winning trades", "Every trade that made money, added up, before charges",
                    "3,00,000")
              + fld("lose", "Loss on your losing trades", "Every trade that lost money, added up, as a positive number",
                    "1,00,000")
              + "</div>",
              note="Shares bought and sold on the same day without taking delivery.")
        + ui.rep("trades", "Trade by trade",
                 fld("buy_{i}", "Bought for", "Price times quantity")
                 + fld("sell_{i}", "Sold for", "For a short sale, what you sold for first"),
                 label="Trade", add="Add a trade", most=40, note="Each trade before charges.")
        + _costs(ui, "0.025% of what you sell intraday; your tax P&L shows it")
        + _rest(ui, fld("fno", "F&O profit or loss", "After its own expenses. Type a loss with a minus: −50,000",
                        neg=True),
                "Still unused")
    )
    stt_rates = ui.table(
        ["What you trade", "STT from 1 April 2026", "Paid by", "On"],
        [["Shares, intraday", "0.025%", "Seller", "What you sell for"],
         ["Shares, with delivery", "0.1%", "Buyer and seller", "The trade value"],
         ["Futures", "0.05% (was 0.02%)", "Seller", "The traded price"],
         ["Options sold", "0.15% (was 0.1%)", "Seller", "The premium"],
         ["Options exercised", "0.15% (was 0.125%)", "Buyer", "The intrinsic value"]])

    intraday = dict(
        slug="intraday-tax-calculator",
        group="invest", also=["business"], order=60, who=["trader"],
        name="Intraday trading tax calculator",
        blurb="Tax on intraday share profits at your slab rate, what a loss can offset, your turnover, the tax audit "
              "test and advance tax.",
        keywords=["intraday", "speculative", "speculation", "day trading", "stt", "43(5)", "turnover", "tax audit",
                  "itr-3", "trader", "carry forward"],
        h1="Intraday trading tax calculator",
        lede="Intraday share trading is a speculative business: the profit is taxed at your slab rate with the rest "
             "of your income, and a loss can only offset speculative profit. Put in your trades and other income to "
             "see the tax, what carries forward, your turnover, whether you need a tax audit, and the advance tax.",
        form=intra_form,
        script="t/trade-intraday.js",
        scripts=["t/audit-rule.js", "t/trade-lib.js"],
        css=CSS,
        empty="Enter your trades to see the tax.",
        example={"win": "300000", "lose": "100000", "brk": "20000", "stt": "5000", "salary": "1500000"},
        assume="For an individual whose intraday share trades were all squared off the same day, with profits and "
               "losses before charges. Losses are set off in the order that leaves the least tax.",
        related=["traders-business-expenses", "set-off-fo-losses", "carry-forward-losses", "advance-tax",
                 "depreciation-and-the-180-day-rule", "choose-the-cheaper-regime"],
        sections=[
            ("How intraday trading is taxed", ui.steps([
                ("It is a speculative business", "Shares bought and sold on the same day without delivery are "
                 "speculative transactions under section 43(5) of the old Act (now 66(31)). The result is business "
                 "income, not a capital gain."),
                ("Your expenses come off", "Brokerage, exchange charges, STT, internet, data and advisory "
                 "subscriptions, and depreciation on the computer you trade on. STT is deductible from business "
                 "income under section 36(1)(xv) (now 32(k)), though never from capital gains."),
                ("The profit is taxed at your slab rate", "It is added to your salary and other income. In the new "
                 "regime a resident with total income up to ₹12 lakh still pays nothing, because the rebate covers "
                 "business income."),
                ("A loss only offsets speculative profit", "It can’t reduce your salary, interest, capital gains or "
                 "even F&O profit. It carries forward for four tax years against speculative profit only (section 73, "
                 "now 113), if your return is filed by its due date (section 80, now 121)."),
                ("File ITR-3 and pay advance tax", "Business income goes in ITR-3. If your tax after TDS will be "
                 "₹10,000 or more, pay advance tax in instalments through the year."),
            ])),
            ("A worked example", "<p>Ravi earns a salary of ₹15 lakh. His winning intraday trades made ₹3,00,000 "
             "and his losing ones lost ₹1,00,000. He paid ₹20,000 in brokerage and charges and ₹5,000 in STT.</p>"
             + ui.table(["Step", "Amount"], [
                 ["Profit after expenses: 3,00,000 − 1,00,000 − 25,000", "₹1,75,000"],
                 ["Turnover: 3,00,000 + 1,00,000, profits and losses added", "₹4,00,000"],
                 ["Taxable income, new regime: 15,00,000 − 75,000 + 1,75,000", "₹16,00,000"],
                 ["Tax: 20,000 + 40,000 + 60,000, plus 4% cess", "₹1,24,800"],
                 ["Tax without the trading, on ₹14,25,000", "₹97,500"],
                 ["Extra tax from the trading: 15% of ₹1,75,000 plus cess", "₹27,300"]])
             + "<p>His turnover is far below the audit limit, so he files ITR-3 without an audit. If his employer’s "
             "TDS covers the tax on his salary, he owes ₹27,300 more: ₹20,475 (75%) by 15 December 2026 and the "
             "rest by 15 March 2027.</p>"),
            ("Turnover and the tax audit", "<p>For intraday trades, turnover is not what you bought and sold for. "
             "The Institute of Chartered Accountants’ guidance note on tax audit takes the profit or loss on each "
             "trade, ignores the sign, and adds them up: ₹3 lakh of profits and ₹1 lakh of losses is ₹4 lakh of "
             "turnover.</p>" + ui.bullets([
                 "<b>Audit above ₹10 crore.</b> Your accounts need a tax audit under section 44AB (now 63) if business "
                 "turnover is above ₹10 crore, when no more than 5% of receipts and payments are in cash. Trading "
                 "through a broker is all by bank. With more cash than that, the limit is ₹1 crore.",
                 "<b>Add every business.</b> The test is on all your business turnover together, F&O included.",
                 "<b>The presumptive trap.</b> If you declared presumptive income under section 44AD (now 58) in any of "
                 "the last five years and now declare less than 6% of turnover, you need an audit when your income is "
                 "above the basic exemption (section 58(7) and (8)). Section 58(3) of the 2025 Act reads as asking the "
                 "same of anyone within the scheme’s turnover limits (₹3 crore, ₹2 crore with more cash) who declares "
                 "less than 6%, even if they never used it; it is read both ways, so the calculator says ‘probably’ "
                 "and you should check with your CA.",
                 "<b>Dates.</b> With an audit, the accountant files the report in Form 26, which replaced Forms 3CA, "
                 "3CB and 3CD, by 30 September 2027, and your return is due by 31 October 2027. Without one, ITR-3 is "
                 "due by 31 August 2027.",
                 AUDIT_FORMS + " (e-filing portal, Income Tax Forms FAQs 29 and 30.)",
             ])),
            ("Expenses you can claim", ui.bullets([
                "Brokerage, exchange transaction charges, SEBI fees, stamp duty and the GST on them.",
                "STT on the trades: deductible because the income is business income.",
                "The trading share of internet and phone bills, and data, charting and advisory subscriptions.",
                "Depreciation on the computer and phone you trade on: 40% a year of what’s left of a computer’s cost, "
                "usually 15% for a phone, for the share used for trading. Not the full price in the year you buy it.",
                "Not personal spending, penalties, or interest on money used for anything but the trading.",
            ]) + "<p>STT rates for tax year 2026-27, after the Budget of 1 February 2026 raised them on futures and "
             "options:</p>" + stt_rates),
            ("Common mistakes", ui.bullets([
                "Setting an intraday loss off against salary or F&O profit. It only offsets speculative profit.",
                "Reporting intraday profit as a short-term capital gain at 20%. It is business income at your slab "
                "rate, which can be higher or lower.",
                "Filing late. A belated return can’t carry a loss forward, and an updated return can’t add one.",
                "Using ITR-2. Business income needs ITR-3.",
                "Treating same-day futures and options as intraday. F&O on a recognised exchange is a non-speculative "
                "business: use the " + tool("fo-tax-calculator", "F&O tax calculator") + ".",
                "Losing track of earlier losses. The " + tool("loss-carry-forward-register", "loss carry-forward register") + " shows what is left and when it expires.",
                "Forgetting advance tax. Seniors are excused only when they have no business income.",
            ])),
            ("Questions", ui.faq([
                ("Can an intraday loss reduce my F&O profit?", "No. A speculative loss offsets only speculative "
                 "profit. It works the other way round, though: an F&O loss can be set off against intraday profit in "
                 "the same year, and then against any other income except salary."),
                ("How long can I carry an intraday loss forward?", "Four tax years after the year of the loss, against "
                 "speculative profit only, as long as you file the return for the loss year by its due date."),
                ("Can I use the ₹12 lakh rebate on trading profit?", "Yes. In the new regime a resident pays no tax "
                 "when total income is ₹12 lakh or less, and intraday profit is taxed at slab rates, so the rebate "
                 "covers it. It doesn’t cover capital gains taxed at special rates."),
                ("Which regime should I pick?", "Both work. With business income you are in the new regime unless "
                 "you opt out with a form filed by the return’s due date, and once out you can come back only once. "
                 "The calculator shows both."),
                ("I also hold shares for longer. Are they intraday?", "No. Shares you take delivery of are usually "
                 "investments, taxed as capital gains: use the "
                 + tool("share-capital-gains-calculator", "share capital gains calculator") + "."),
                ("When should I see a chartered accountant?", "When you have a loss to carry forward and other "
                 "business income, when you are near the audit limit, if you used presumptive tax before, or if you "
                 "also trade F&O or commodities."),
            ])),
            ("Related calculators", ui.bullets([
                tool("fo-tax-calculator", "F&O tax calculator") + ": futures and options, a non-speculative business.",
                tool("advance-tax-calculator", "Advance tax calculator") + ": instalments on all your income.",
                tool("loss-carry-forward-register", "Loss carry-forward register") + ": track losses by year and see when each expires.",
                tool("tax-audit-checker", "Tax audit checker") + ": every business, not just trading.",
                tool("interest-234-calculator", "Interest on late advance tax") + ": what a missed instalment costs.",
                tool("which-itr-form", "Which ITR form") + ": ITR-3 or another.",
            ])),
        ],
        sources=SOURCES,
        verified=VERIFIED,
    )

    # ------------------------------------------------------------------ F&O
    fo_form = (
        ui.fs("Your F&O trades",
              seg("mode", "How you’ll enter them", [("tot", "Totals"), ("row", "Trade by trade")],
                  "The totals are on your broker’s tax P&L")
              + '<div class="trade-tot">'
              + fld("fprof", "Profit on your winning trades",
                    "Every future and option that made money, added up, before charges", "1,00,000")
              + fld("floss", "Loss on your losing trades",
                    "Every one that lost money, added up, as a positive number", "2,50,000")
              + "</div>",
              note="Futures and options on shares and indices, on a recognised exchange. Same-day F&O trades count "
                   "here too.")
        + ui.rep("fo", "Trade by trade",
                 fld("buy_{i}", "Bought for", "Price or premium times quantity. Blank for an option you sold that "
                     "expired")
                 + fld("sell_{i}", "Sold for", "Blank for an option you bought that expired"),
                 label="Trade", add="Add a trade", most=40, note="Each trade before charges.")
        + ui.opt("Premium on options you sold",
                 fld("prem", "Premium you received on options you sold",
                     "Only to show the turnover under the older method"),
                 "Optional")
        + _costs(ui, "0.05% of futures sold, 0.15% of option premium sold, 0.15% on options exercised")
        + _rest(ui, fld("intra", "Intraday profit or loss", "Shares, after their own expenses. Type a loss with a "
                        "minus: −50,000", neg=True),
                "Still unused")
    )
    turnover_eg = ui.table(
        ["Trade", "Profit or loss", "Counts in turnover"],
        [["Nifty futures, bought and sold higher", "+₹40,000", "₹40,000"],
         ["Call option bought, expired worthless", "−₹12,000", "₹12,000"],
         ["Put option sold, bought back lower", "+₹8,000", "₹8,000"],
         ["Stock futures, sold lower", "−₹25,000", "₹25,000"],
         ["<b>Total</b>", "<b>+₹11,000</b>", "<b>₹85,000</b>"]])

    fo = dict(
        slug="fo-tax-calculator",
        group="invest", also=["business"], order=61, who=["trader"],
        name="F&O tax calculator",
        blurb="Tax on futures and options profit, what a loss saves and carries forward, your turnover, the tax "
              "audit test and advance tax.",
        keywords=["f&o", "fno", "futures", "options", "derivatives", "trading loss", "44ab", "tax audit", "turnover",
                  "itr-3", "stt", "trader", "carry forward", "set off"],
        h1="F&O tax calculator",
        lede="Futures and options are a non-speculative business: the profit is taxed at your slab rate, and a loss "
             "can be set off against any income except salary, then carried forward eight years. Put in your trades "
             "and other income to see the tax in both regimes, your turnover, whether you need a tax audit, and the "
             "advance tax.",
        form=fo_form,
        script="t/trade-fo.js",
        scripts=["t/audit-rule.js", "t/trade-lib.js"],
        css=CSS,
        empty="Enter your F&O profit and loss to see the tax.",
        example={"fprof": "100000", "floss": "250000", "brk": "15000", "stt": "10000", "salary": "1500000",
                 "other": "100000", "stcg": "200000"},
        assume="For an individual trading futures and options on a recognised exchange as a business, with profits "
               "and losses before charges. Losses are set off in the order that leaves the least tax.",
        related=["set-off-fo-losses", "traders-business-expenses", "carry-forward-losses", "advance-tax",
                 "presumptive-tax-for-small-business", "business-expenses"],
        sections=[
            ("How F&O trading is taxed", ui.steps([
                ("It is a non-speculative business", "Futures and options traded on a recognised stock exchange are "
                 "left out of speculative transactions (section 43(5) of the old Act, now 66(31)), even when you square "
                 "off the same day. The result is business income."),
                ("Your expenses come off", "Brokerage, exchange charges, STT (section 36(1)(xv), now 32(k)), internet, "
                 "data and advisory subscriptions, and depreciation on the computer you trade on."),
                ("A profit is taxed at your slab rate", "It is added to your salary and other income, in either "
                 "regime. The new regime’s ₹12 lakh rebate covers it too."),
                ("A loss offsets any income except salary", "In the same year it can reduce intraday profit, interest, "
                 "rent and capital gains (sections 70 and 71, now 108 and 109). Whatever is left carries forward eight "
                 "tax years against business income (section 72, now 112)."),
                ("File ITR-3 on time", "A loss carries forward only from a return filed by its due date (section 80, "
                 "now 121): 31 August 2027 without a tax audit, 31 October 2027 with one."),
            ])),
            ("A worked example", "<p>Meera earns ₹15 lakh in salary, ₹1 lakh of interest and ₹2 lakh of short-term "
             "gains on shares. Her winning F&O trades made ₹1,00,000, her losing ones lost ₹2,50,000, and she paid "
             "₹25,000 in brokerage and STT.</p>"
             + ui.table(["Step", "Amount"], [
                 ["F&O result: 1,00,000 − 2,50,000 − 25,000", "−₹1,75,000"],
                 ["Set off against her salary", "Not allowed"],
                 ["Set off against short-term gains, taxed at 20%: 2,00,000 − 1,75,000", "₹25,000 left"],
                 ["Tax: slab tax on ₹15,25,000 (₹1,08,750) + 20% of ₹25,000, plus cess", "₹1,18,300"],
                 ["Tax without the F&O loss", "₹1,54,700"],
                 ["Tax the loss saves: 20% of ₹1,75,000 plus cess", "₹36,400"],
                 ["Turnover: 1,00,000 + 2,50,000", "₹3,50,000"]])
             + "<p>The loss goes against her short-term gains first because they are taxed at 20%, more than the "
             "15% her interest would bear; against the interest first it would save only ₹31,200. Nothing is left "
             "to carry forward. Her turnover is far below the audit limit.</p>"),
            ("Turnover: the ICAI method", "<p>F&O turnover is not the value of the contracts. The Institute of "
             "Chartered Accountants’ guidance note on tax audit adds up the profit or loss on every trade, "
             "ignoring the sign:</p>" + turnover_eg
             + "<p>The premium you receive when you sell an option is already inside that trade’s profit or loss, so "
             "under the guidance note as revised in 2022 it isn’t added again. Older editions added it, and some "
             "tools still do. The note has been read both ways, and ICAI put out a draft guidance note for audits "
             "under section 63 of the new Act on 1 December 2026: if you are near a limit, check the final version "
             "with your chartered accountant.</p>"),
            ("Tax audit and presumptive tax", ui.bullets([
                "<b>The limits.</b> A tax audit under section 44AB (now 63) is needed when business turnover is above "
                "₹10 crore and no more than 5% of receipts and payments are in cash; trading through a broker is all "
                "by bank. With more cash, the limit is ₹1 crore. Add all your business turnover together.",
                "<b>A loss or low profit may now bring an audit.</b> Under the old Act, a trader below the limit needed "
                "one only after declaring presumptive income under section 44AD in one of the previous five years and "
                "then declaring less, with income above the basic exemption. The 2025 Act keeps that rule (section "
                "58(7) and (8)), and section 58(3) adds one without the five-year condition: within the presumptive "
                "scheme’s turnover limits, declaring less than 6% with income above the basic exemption means books "
                "and an audit. It is read both ways, so the calculator says ‘probably needed’ for it; check with your "
                "CA, the same answer as the " + tool("tax-audit-checker", "tax audit checker") + " gives.",
                "<b>Presumptive tax for traders is disputed.</b> Section 44AD (now 58) lets a small resident business "
                "declare 6% of turnover received by bank as its profit, with no books or audit, up to ₹3 crore of "
                "turnover. Some traders use it with the ICAI turnover; others say it was never meant for trading. On "
                "it you declare at least 6% as profit even in a year you lost money, so there is no loss to carry "
                "forward, and leaving within five years brings an audit and a five-year bar. Talk to a chartered "
                "accountant before you choose it.",
                "<b>Dates with an audit.</b> The accountant files Form 26 (it replaced Forms 3CA, 3CB and 3CD) by "
                "30 September 2027, and the return is due by 31 October 2027.",
                AUDIT_FORMS + " (e-filing portal, Income Tax Forms FAQs 29 and 30.)",
            ])),
            ("STT on F&O from 1 April 2026", "<p>The Budget of 1 February 2026 raised securities transaction tax "
             "on futures and options from 1 April 2026. It is a business expense, so it comes off your profit.</p>"
             + stt_rates),
            ("Common mistakes", ui.bullets([
                "Setting an F&O loss off against salary. The law doesn’t allow it in either regime.",
                "Not filing because you made a loss. Without a return filed on time, the loss can’t be carried forward.",
                "Counting contract value or adding option premium to turnover, which can make it look as if you need "
                "an audit.",
                "Setting an intraday loss off against F&O profit. A speculative loss offsets only speculative profit.",
                "Using a carried-forward F&O loss against salary or capital gains in a later year. Later, it offsets "
                "only business income.",
                "Skipping advance tax on a profitable year. Interest of 1% a month runs on what is short.",
            ])),
            ("Questions", ui.faq([
                ("Can I set off an F&O loss against my salary?", "No. A business loss can reduce any income except "
                 "salary in the same year. That rule is the same in both regimes."),
                ("Can an F&O loss reduce my capital gains?", "Yes, in the same year: short-term and long-term gains "
                 "both count. Once carried forward, it offsets only business income, F&O and intraday profit "
                 "included."),
                ("How long can I carry an F&O loss forward?", "Eight tax years after the year of the loss, as long as "
                 "you file that year’s return by its due date."),
                ("My loss is small. Do I still have to file ITR-3?", "If you want to carry it forward, yes, and on "
                 "time. You also have to file if your income is above the basic exemption."),
                ("Is F&O profit a capital gain?", "Not as the law treats active trading: F&O on a recognised exchange "
                 "is business income, reported in ITR-3."),
                ("When should I see a chartered accountant?", "When your turnover is near ₹10 crore, if you have "
                 "declared presumptive income before, if you want to use presumptive tax, or if you have a large loss "
                 "and other business income."),
            ])),
            ("Related calculators", ui.bullets([
                tool("intraday-tax-calculator", "Intraday trading tax calculator") + ": shares bought and sold the "
                "same day, a speculative business.",
                tool("advance-tax-calculator", "Advance tax calculator") + ": instalments on all your income.",
                 tool("loss-carry-forward-register", "Loss carry-forward register") + ": what is left of each loss and when it expires.",
                tool("tax-audit-checker", "Tax audit checker") + ": every business, not just trading.",
                tool("presumptive-tax-calculator", "Presumptive tax calculator") + ": sections 44AD and 44ADA.",
                tool("share-capital-gains-calculator", "Share capital gains calculator") + ": gains your loss can "
                "offset.",
            ])),
        ],
        sources=SOURCES,
        verified=VERIFIED,
    )
    return [intraday, fo]
