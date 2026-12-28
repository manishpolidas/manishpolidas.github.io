"""Crypto, employee stock and foreign shares: crypto, ESOP, RSU and foreign-shares tax calculators.
The sums are in static/t/gle-*.js (gle-core.js has the shared helpers). See _src/TOOLS.md."""

VERIFIED = "2026-12-09"

CSS = (".gle-h{font-weight:600;font-size:15px;margin:20px 0 6px}"
       ".gle-cal{margin:12px 0 0}.gle-cal small{display:block;color:var(--muted);margin-top:6px}"
       ".gle-note{color:var(--muted);font-size:14px}"
       ".gle-tl{margin:0;padding-inline-start:20px}.gle-tl li{margin:0 0 8px}")

S_ACT = ("Income-tax Act, 2025 on India Code", "https://www.indiacode.nic.in/")
S_TCS = ("TaxGuru: TCS rate chart for tax year 2026-27 under the Income-tax Act, 2025 (section 394(1): LRS 2% for education "
         "and medical, 20% for other purposes above ₹10 lakh, 2% on overseas tour packages)",
         "https://taxguru.in/income-tax/tcs-rate-chart-tax-year-2026-27-income-tax-act-2025.html")
S_BUDGET = ("Union Budget 2026-27: tax reform documents", "https://www.indiabudget.gov.in/doc/taxreform.pdf")
S_RULES = ("Income Tax Department: Income-tax Rules, 2026 (Rule 206, exchange rates; Rule 76, foreign tax credit)",
           "https://www.incometaxindia.gov.in/income-tax-rule-2026")
S_FTC = ("Income Tax Department: Form 44 and Form 45 FAQs (foreign tax credit; Form 44 replaces Form 67 from tax year 2026-27)",
         "https://www.incometaxindia.gov.in/documents/d/guest/form-44-45-faqs")
S_FTC2 = ("TaxGuru: Form 44 and Form 45, the foreign tax credit forms (they replace Form 67 from tax year 2026-27)",
          "https://taxguru.in/income-tax/foreign-tax-credit-forms-44-45-form-67.html")
S_VDA = ("Income Tax Department: taxation of virtual digital assets", "https://www.incometaxindia.gov.in/w/taxation-of-virtual-digital-asset-vda-")
S_115 = ("Income Tax Department: section 115BBH of the 1961 Act (30% on virtual digital assets)",
         "https://www.incometaxindia.gov.in/w/section-115bbh-4")
S_194S = ("Income Tax Department: TDS on transfer of virtual digital assets (section 194S, now 393(1) table 8(vi))",
          "https://www.incometaxindia.gov.in/w/tds-on-payment-for-the-transfer-of-virtual-digital-assets-vdas-")
S_SCHVDA = ("Income Tax Department: Schedule VDA", "https://incometaxindia.gov.in/w/schedule_vda")
S_ESOP = ("Income Tax Department: taxation of employee stock option plans",
          "https://www.incometaxindia.gov.in/w/taxation-of-employee-stock-option-plan-esop-")
S_ESOP2 = ("TaxGuru: TDS on ESOP perquisite by eligible start-ups (deferral to the earliest of 48 months, sale or leaving)",
           "https://taxguru.in/income-tax/tds-esop-prerequisite-eligible-start-ups.html")
S_LRS = ("Reserve Bank of India: Liberalised Remittance Scheme", "https://www.rbi.org.in/")


# round-96 F40, F22: one easy question first, then only the boxes that apply. .ge-if holds what an answer shows ("a|b");
# gle-core.js G.only shows it for that answer, or when a box in it already holds a figure (a link, a saved visit).
def _when(cond, inner, attr=""):
    return f'<div class="ge-if" data-if="{cond}"{attr}>{inner}</div>'


def _you_fold(ui):
    """The same boxes as _you, folded: a flat 30% needs them only for surcharge, gifts and staking."""
    fld, seg = ui.fld, ui.seg
    return ui.opt("Your other income",
                  "<p>Used to find the tax rate your gains meet. You are taken to be resident in India.</p>"
                  + fld("salary", "Gross salary", "For the year, before the standard deduction. Blank if none", "15,00,000", p="salary")
                  + fld("other", "Other income", "Interest, rent after its 30% deduction, business profit")
                  + seg("regime", "Your regime", [("new", "New"), ("old", "Old")], p="regime")
                  + fld("age", "Your age on 31 March 2027", "60 and 80 change the old regime only", "30", p="age")
                  + fld("ded", "Deductions in the old regime", "80C, 80D and the rest (now sections 123 to 154). Ignored in the new regime"),
                  "Optional")


def _you(ui, note=""):
    fld, seg = ui.fld, ui.seg
    return ui.fs("Your other income",
                 fld("salary", "Gross salary", "For the year, before the standard deduction. Blank if none", "15,00,000", p="salary")
                 + fld("other", "Other income", "Interest, rent after its 30% deduction, business profit")
                 + seg("regime", "Your regime", [("new", "New"), ("old", "Old")], p="regime")
                 + fld("age", "Your age on 31 March 2027", "60 and 80 change the old regime only", "30", p="age")
                 + fld("ded", "Deductions in the old regime", "80C, 80D and the rest (now sections 123 to 154). Ignored in the new regime"),
                 note or "Used to find the tax rate your gains meet. You are taken to be resident in India.")


def tools(ui):
    E, fld, seg, sel, chk, tool, brk = ui.E, ui.fld, ui.seg, ui.sel, ui.chk, ui.tool, ui.brk

    # ------------------------------------------------------------------ crypto
    # The question is English only: other languages keep every box in view, as before (gle-crypto.js).
    crypto_ask = (
        '<div id="ge-ask" lang="en-IN">'
        + ui.seg("did", "What happened to your crypto this year?",
                 [("sold", "I sold it"), ("swap", "I swapped it"), ("gift", "I got it as a gift"), ("earn", "I earned it")],
                 "More than one? Pick each in turn. Everything you fill in is counted")
        + _when("sold", f"<p class=\"small\">Was 1% TDS cut? {ui.tool('crypto-tds-credit-reconciler', 'Match it with your trades')}. "
                f"See {ui.tool('crypto-platform-reporting-preview', 'what your exchange reports about you')}.</p>")
        + _when("swap", "<p class=\"small\">A swap counts as selling the old coin. In “Sold for”, put the rupee value of the new coin that day. "
                f"{ui.tool('crypto-gift-and-swap-checker', 'Find the cost of the new coin')}.</p>")
        + _when("gift", "<p class=\"small\">A gift from a relative is not taxed. "
                f"{ui.tool('crypto-gift-and-swap-checker', 'Who counts as a relative, and wedding gifts')}.</p>")
        + _when("earn", "<p class=\"small\">Staking, mining or airdrops: use the rupee value on the day you got each one.</p>")
        + "</div>")
    crypto_form = (
        crypto_ask
        + _when("sold|swap", ui.rep(
            "trades", "Your sales",
            fld("buy_{i}", "Bought for", "What you paid for what you sold")
            + fld("sell_{i}", "Sold for", "What you got, before the fee")
            + ui.opt("More detail",
                     fld("asset_{i}", "Asset", "Bitcoin, an NFT or a token. Only for your own reference", "Bitcoin", kind="text")
                     + fld("bfee_{i}", "Fee when buying", "Counts as part of the cost")
                     + fld("sfee_{i}", "Fee when selling", "Not deductible: shown so you can see it is left out"), "Optional"),
            label="Sale", add="Add a sale", most=40,
            note="One row for each asset you sold or swapped for another coin."))
        + _when("gift|earn", ui.opt(
            "Staking, mining, airdrops and gifts",
            _when("earn", fld("stake", "Staking, mining and airdrop income", "The value in rupees on the day you got each reward, added up"))
            + _when("gift", fld("gifts", "Gifts of crypto from people who are not relatives", "The value on the day, added up. Gifts from relatives are not taxed")),
            "Only if you have them"))
        + _when("sold|swap", ui.opt(
            "TDS already deducted",
            sel("thr", "TDS limit that applies to you", [("50000", "₹50,000 a year (most people)"), ("10000", "₹10,000 a year")],
                "₹50,000 for individuals and HUFs without business income, or with business turnover up to ₹1 crore (profession ₹50 lakh); ₹10,000 for others")
            + fld("tds", "TDS shown in Form 26AS or your AIS", "Blank: 1% of your sales is estimated"),
            "Optional"))
        + _you_fold(ui))
    crypto = dict(
        slug="crypto-tax-calculator",
        next=[("advance-tax-calculator", "Advance tax on the gain"), ("crypto-tds-credit-reconciler", "Does the 1% TDS credit match your trades?", "en"),  # round-77 crypto-tds-credit-reconciler
              ("which-itr-form", "Which ITR form to file"),
              ("crypto-gift-and-swap-checker", "Swaps and gifts, one by one", "en"),  # round-96 F40
              ("crypto-platform-reporting-preview", "What your exchange reports", "en")],
        group="invest", order=70, who=["inv"],
        name="Crypto tax calculator",
        blurb="30% on every crypto gain with no deduction but the cost, no set-off of losses, the 1% TDS as a credit, and staking and gifts.",
        keywords=["crypto", "bitcoin", "vda", "virtual digital asset", "nft", "194s", "115bbh", "staking", "airdrop", "mining", "schedule vda",
                  "ethereum", "usdt"],
        h1="Crypto tax calculator",
        lede="Sold, swapped or got crypto? Each gain is taxed at a flat 30%, and a loss can’t reduce it. "
             "Answer one question, then fill only the boxes that apply.",
        form=crypto_form, script="t/gle-crypto.js", scripts=["t/gle-core.js"], css=CSS,
        empty="Add your crypto sales to see the tax.",
        example={"buy_1": "100000", "sell_1": "150000", "buy_2": "200000", "sell_2": "150000", "salary": "1500000"},
        assume="For a resident individual who treats crypto as an investment (gains taxed at 30%). Staking, mining and airdrops are taken as income at "
               "your slab rate on the day received; the law has no specific rule and a CA may see mining as business income. The 1% TDS is estimated "
               "on total sales; exchanges deduct trade by trade.",
        related=["carry-forward-losses", "gifts-from-relatives", "advance-tax"],
        sections=[
            ("How crypto is taxed", ui.steps([
                ("30% on the gain", "Income from transferring a virtual digital asset is taxed at 30% (section 115BBH, in the new Act too), plus 4% cess and any surcharge. "
                 "It is not added to your slabs, so the rebate up to ₹12 lakh does not cover it."),
                ("Only the cost comes off", "The gain is what you got less what you paid, with the fee on buying included in the cost. Exchange fees on selling, "
                 "gas fees, internet and electricity are not deducted."),
                ("Losses are wasted", "A loss on one trade can’t be set off against any other income, not even a gain on another crypto, and can’t be carried "
                 "forward. Each sale stands alone."),
                ("1% TDS on transfers", "The exchange, or the buyer in a direct deal, deducts 1% of the sale value (section 194S, now 393(1)). It is a credit, not an "
                 "extra tax: it comes off your tax or is refunded."),
                ("Report it in Schedule VDA", "Use ITR-2 or ITR-3. Schedule VDA asks, for each transfer, the dates, the cost, the sale value and the income. ITR-1 and ITR-4 can’t be used."),
            ])),
            ("Staking, mining, airdrops and gifts", ui.bullets([
                "<b>Staking, mining and airdrops.</b> There is no specific rule. The usual view is that the value on the day you receive them is income at your slab rate "
                "(income from other sources, or business income for mining as a business), and that value becomes your cost when you later sell. Ask a CA if the amounts are large.",
                "<b>Gifts of crypto.</b> Gifts from relatives are not taxed. From anyone else, crypto counts as other property, like jewellery or shares: once their total in a year passes ₹50,000 the whole of it is taxed on the receiver at slab rates. Money gifts have their own ₹50,000 limit; "
                f"see {brk('gifts-from-relatives')}.",
                "<b>Swapping one coin for another</b> is a sale of the first coin at its value on the day."])),
            ("A worked example", "<p>Priya has a salary of ₹15 lakh. She sells Bitcoin bought for ₹3,00,000 for ₹5,00,000, a gain of ₹2,00,000, and Ether bought for ₹2,00,000 for "
             "₹1,50,000, a loss of ₹50,000. She pays 30% on ₹2,00,000 = ₹60,000, plus 4% cess, ₹62,400. The ₹50,000 loss does not reduce it; if it could, the tax would be ₹46,800. "
             "TDS of 1% on ₹6,50,000 of sales, ₹6,500, is credited.</p>"),
            ("Common mistakes", ui.bullets([
                "Netting a loss on one coin against a gain on another. The law does not allow it.",
                "Deducting selling fees, gas or mining costs. Only the cost of acquisition counts.",
                "Leaving out crypto swaps and crypto spent on goods: each is a transfer.",
                "Skipping Schedule VDA because the exchange deducted TDS. TDS does not replace the report.",
                "Trusting the exchange’s own tax report without checking the cost of coins moved between wallets."])),
            ("Questions", ui.faq([
                ("Can I carry a crypto loss forward?", "No. It can’t be set off against anything and can’t be carried forward."),
                ("Is the ₹50,000 TDS limit an exemption?", "No. It is only the level above which the exchange starts deducting 1%. The 30% applies from the first rupee of gain."),
                ("Does it matter how long I held it?", "No. Crypto is taxed at 30% whether you held it for a day or ten years."),
                ("What about the new Act’s section numbers?", "The Income-tax Act, 2025 carries the rule forward: the 30% rate is in section 194(1), Table serial number 4 (old 115BBH), "
                 "and TDS is in section 393(1) (old 194S)."),
            ])),
        ],
        sources=[S_VDA, S_115, S_194S, S_SCHVDA, S_ACT], verified="2026-12-28")

    # ------------------------------------------------------------------ ESOP
    esop_form = (
        ui.seg("stage", "Where are you with your shares?",
               [("grant", "Options given, not used"), ("rsu", "RSUs, vested or not"), ("held", "Options used, shares kept"), ("sold", "Options used, shares sold")],
               "Using an option means paying the fixed price to get the share", pick=2)
        + _when("rsu", "<p class=\"small\">RSUs are shares given free. This page’s boxes are for options, so use the "
                f"{ui.tool('rsu-tax-calculator', 'RSU tax calculator')}. It also handles dollars.</p>")
        + _when("grant|held|sold", ui.fs(
            "Your options",
            fld("shares", "Shares you exercised", "Number of options turned into shares, or that you may turn into shares", "1,000")
            + fld("exp", "Exercise price a share", "What you paid, or would pay, for each share", "100", dec=True)
            + fld("fmv", "Fair market value a share on the exercise date", "In rupees, from your employer’s exercise statement. Not bought yet: today’s value", "500", dec=True)
            + _when("held|sold", ui.date("exd", "Exercise date", "Decides the tax year and the holding period"))
            + sel("list", "The shares are", [("un", "Unlisted"), ("in", "Listed in India"), ("fo", "Listed abroad")],
                  "Unlisted and foreign shares are long-term after 24 months, listed Indian shares after 12", pick="un"))
            + f'<p class="small" id="ge-fo" hidden>US or other foreign shares: enter every price in rupees. {ui.tool("foreign-income-rupee-converter", "Convert dollars to rupees")}.</p>'
            + fld("salary", "Gross salary", "For the year, before the standard deduction. Blank if none", "15,00,000", p="salary"))
        + _when("held|sold", ui.opt(
            "When you sell",
            fld("sp", "Sale price a share", "", "800", dec=True)
            + ui.date("sd", "Sale date")
            + ui.opt("Part sale or selling costs",
                     fld("sold", "Shares sold", "Blank: all of them") + fld("scost", "Brokerage and other costs of selling")),
            "Leave blank to see only the tax at exercise"))
        + _when("held|sold", ui.opt(
            "Deferral at an eligible startup",
            chk("startup", "My employer is an eligible startup", "Holds the Inter-Ministerial Board certificate under 80-IAC, so tax at exercise can be deferred")
            + ui.date("leave", "The day you leave the company", "If you know it. Leaving starts the 14 days. The deferral also ends 60 months after the end of the tax year of exercise (section 289(3) of the 2025 Act), the same date as the old 48 months from the end of the assessment year"),
            "Only if your employer has the startup certificate"))
        + _when("grant|held|sold", ui.opt(
            "Other income, regime and age",
            "<p>Used to find the tax rate. The year of sale is taken to have the same other income.</p>"
            + fld("other", "Other income", "Interest, rent after its 30% deduction, business profit")
            + ui.seg("regime", "Your regime", [("new", "New"), ("old", "Old")], p="regime")
            + fld("age", "Your age on 31 March 2027", "60 and 80 change the old regime only", "30", p="age")
            + fld("ded", "Deductions in the old regime", "80C, 80D and the rest (now sections 123 to 154). Ignored in the new regime"),
            "New regime unless you change it")))
    esop = dict(
        slug="esop-tax-calculator",
        next=[("share-capital-gains-calculator", "Tax when you sell Indian listed shares"), ("foreign-shares-tax-calculator", "Tax when you sell foreign shares"), ("schedule-fa-helper", "Report foreign shares in Schedule FA"),
              ("rsu-tax-calculator", "Tax when RSUs vest"),  # round-96 F22
              ("it-employee-tax-planner", "Plan the year's tax on pay, RSUs and ESOPs together")],
        group="invest", also=["salary"], order=72, who=["esop", "startup"],
        name="ESOP tax calculator",
        blurb="Tax when you exercise stock options (salary at slab rates), when an eligible startup lets you wait, and when you sell.",
        keywords=["esop", "stock options", "perquisite", "exercise", "80-iac", "startup", "192(1c)", "esop deferral", "esop capital gains",
                  "us company shares", "granted", "vested", "schedule fa"],
        h1="ESOP tax calculator",
        lede="Shares from your job are taxed twice: when you get them, and when you sell them. "
             "Say where you are, then fill only the boxes that apply.",
        form=esop_form, script="t/gle-esop.js", scripts=["t/gle-core.js"], css=CSS,
        empty="Enter your exercise to see the tax.",
        example={"shares": "1000", "exp": "100", "fmv": "500", "exd": "2026-06-01", "list": "un", "salary": "2000000",
                 "sp": "800", "sd": "2027-08-01", "stage": "sold"},
        assume="For a resident employee. Your other income is the same in the year of exercise and the year of sale, and the gain is the only capital gain of the year. "
               "Fair market value is the figure on your employer’s statement.",
        related=["esop-tax-deferral-at-startups", "hold-esop-shares-for-long-term-rates", "foreign-tax-credit-on-rsus"],
        sections=[
            ("How ESOPs are taxed", ui.steps([
                ("At exercise: salary", "The fair market value on the exercise date, less the price you paid, times the shares, is a perquisite: salary for that year, taxed at your slab rate. "
                 "Your employer deducts TDS on it. You pay this even if you keep the shares and the price falls later."),
                ("Eligible startups can wait", "Employees of a startup with the Inter-Ministerial Board certificate (80-IAC) need not pay at exercise. Tax is due within 14 days of the "
                 "earliest of: a set number of months after the end of the year of exercise (60 months under section 289(3) of the Income-tax Act, 2025), the sale of the shares, or leaving the company. "
                 "The amount is still worked at the exercise year’s rates; only the payment waits."),
                ("At sale: capital gains", "The cost of the shares is the value taxed as salary. The gain over it is short-term or long-term by how long you held the shares from exercise: "
                 "more than 12 months for listed Indian shares, more than 24 months for unlisted and foreign shares."),
                ("The rates", "Listed Indian shares: 20% short-term, 12.5% long-term above ₹1.25 lakh a year. Unlisted or foreign shares: slab rate short-term, 12.5% long-term, no indexation."),
            ])),
            ("A worked example", "<p>Ravi has a salary of ₹20 lakh and exercises 1,000 options at ₹100 when the shares are worth ₹500: a perquisite of ₹4,00,000. "
             "His tax rises from ₹1,92,400 to ₹2,92,500: ₹1,00,100 at exercise. He sells in August 2027 at ₹800, after 14 months: unlisted shares, so short-term. "
             "The gain is 1,000 × (₹800 − ₹500) = ₹3,00,000, taxed at his slab rate: ₹74,100 more.</p>"),
            ("Common mistakes", ui.bullets([
                "Using the exercise price as your cost. The cost is the market value taxed at exercise.",
                "Forgetting the perquisite when shares are unlisted: the tax is due though you can’t sell.",
                "Counting the holding period from the grant or vest. It runs from the exercise date.",
                "Assuming a deferral applies. It needs a certified eligible startup and your employer’s agreement on the date."])),
            ("Questions", ui.faq([
                ("Is the deferral 48 or 60 months?", "60 months from the end of the tax year of exercise under section 289(3) of the Income-tax Act, 2025. The old law said 48 months from the end of the assessment year, which is the same date. "
                 "The sale of the shares and leaving the company are earlier triggers. Ask your payroll team for your exact date."),
                ("Who values my shares?", "For shares listed in India, the average of the day’s opening and closing prices on the exchange. For unlisted shares, a merchant banker’s valuation "
                 "within 180 days before the exercise."),
                ("What if I sell some shares on exercise?", "The perquisite is on all the shares you exercised. The shares you sell the same day show little or no gain."),
            ])),
        ],
        sources=[S_ESOP, S_ESOP2, S_ACT, S_BUDGET], verified="2026-12-28")

    # ------------------------------------------------------------------ RSU
    rsu_form = (
        ui.fs("Exchange rate",
              sel("cur", "Currency of the share price", [("USD", "US dollar"), ("EUR", "Euro"), ("GBP", "Pound"), ("OTH", "Another currency")], pick="USD")
              + fld("rate", "Rupees per unit of that currency", "SBI’s telegraphic transfer buying rate on the last day of the month before each vest. One rate for all, or one per vest below",
                    "85.00", dec=True)
              + ui.date("asof", "Today’s date", "For the calendar. Blank: your device’s date"))
        + ui.rep("vests", "Your vests",
                 ui.date("vd_{i}", "Vest date")
                 + fld("vs_{i}", "Shares vested", "All shares, including those withheld")
                 + fld("vp_{i}", "Price a share on the vest date", "In the share’s own currency", dec=True)
                 + fld("vw_{i}", "Shares withheld for tax", "Optional")
                 + fld("vr_{i}", "Exchange rate for this vest", "Blank: the rate above", dec=True),
                 label="Vest", add="Add a vest", most=24,
                 note="Include vests in the past and the ones you expect in the next 12 months.")
        + ui.opt("When you sell",
                 fld("srow", "Which vest the shares came from", "The vest’s row number", "1")
                 + fld("ss", "Shares sold")
                 + fld("sp", "Sale price a share", "", dec=True)
                 + ui.date("sdt", "Sale date")
                 + fld("sr", "Exchange rate for the sale", "SBI TT buying rate on the last day of the month before the month of sale", dec=True)
                 + fld("scost", "Brokerage and other costs", "In rupees"),
                 "Leave blank if you have not sold")
        + ui.opt("Dividends on the shares",
                 fld("dv", "Dividends received", "In the share’s currency, for the year", dec=True)
                 + fld("dt", "Foreign tax withheld", "US brokers withhold 25% from Indian residents unless a different treaty rate applies", dec=True)
                 + fld("dr", "Exchange rate for the dividends", "Blank: the rate above", dec=True),
                 "Optional")
        + _you(ui))
    rsu = dict(
        slug="rsu-tax-calculator",
        next=[("foreign-shares-tax-calculator", "Tax when you sell the shares"), ("schedule-fa-helper", "Report them in Schedule FA"), ("foreign-tax-credit-calculator", "Credit for tax withheld abroad"),
              ("it-employee-tax-planner", "Plan the year's tax on pay, RSUs and ESOPs together")],
        group="invest", also=["salary"], order=74, who=["esop", "nri"],
        name="RSU tax calculator",
        blurb="Tax on each RSU vest at your slab rate, a calendar of vests and expected tax, the sale, and credit for US tax on dividends.",
        keywords=["rsu", "restricted stock", "vest", "foreign shares", "perquisite", "schedule fa", "form 67", "form 44", "ttbr", "google", "amazon", "microsoft"],
        h1="RSU tax calculator",
        lede="Each time restricted stock units vest, their value in rupees is salary and is taxed at your slab rate. Enter your vests to see the tax on each, "
             "the tax year’s total, what the next 12 months of vests will cost, and the tax when you sell.",
        form=rsu_form, script="t/gle-rsu.js", scripts=["t/gle-core.js"], css=CSS, layout="stack",
        empty="Add your vests to see the tax.",
        example={"rate": "85", "asof": "2026-12-09", "vd_1": "2026-08-15", "vs_1": "100", "vp_1": "200", "vw_1": "35",
                 "vd_2": "2027-02-15", "vs_2": "100", "vp_2": "210", "salary": "3000000"},
        assume="For a resident employee of a foreign company. Prices and exchange rates are the ones you enter, and the vest’s perquisite is worked at its own rate. "
               "Your other income is the same every year. The tax estimates what your employer deducts; the final figure is in your Form 130 (old Form 16).",
        related=["foreign-tax-credit-on-rsus", "hold-esop-shares-for-long-term-rates", "tcs-on-foreign-remittances", "dtaa-relief-and-foreign-tax-credit"],
        sections=[
            ("How RSUs are taxed", ui.steps([
                ("At vest: salary", "The value of all the shares that vest (shares × price on the vest date × exchange rate) is a perquisite. It is salary for the year, taxed at your slab rate. "
                 "Withheld shares are part of it: they are a way of paying the tax, not a reduction."),
                ("The exchange rate", "The State Bank of India’s telegraphic transfer buying rate on the last day of the month before the vest, for the perquisite. "
                 "For the sale, the same rate on the last day of the month before the month of sale (rule 206 of the Income-tax Rules, 2026, item 6 of its table; old rule 115)."),
                ("At sale: capital gains", "Cost is the perquisite already taxed. Foreign shares held more than 24 months are long-term, taxed at 12.5% with no indexation. "
                 "Held 24 months or less, the gain is taxed at your slab rate."),
                ("Dividends and foreign tax", "Dividends are taxed at your slab rate. US tax withheld on them can be claimed as credit through Form 67 (for 2025-26 and earlier; Form 44 replaces it from tax year 2026-27, rule 76), up to the Indian tax on that income."),
                ("Report the shares", "List the shares in Schedule FA for the calendar year (January to December) even if you sold nothing. Not reporting foreign assets can bring a penalty under the Black Money Act."),
            ])),
            ("A worked example", "<p>Meera, on a salary of ₹30 lakh, has 100 shares vest at $200 with the exchange rate at ₹85: 100 × $200 × 85 = ₹17,00,000, with 35 shares withheld to pay tax. "
             "That adds to her income at her top slab rate (30% plus cess); the calculator shows the exact tax, and how much of it the withheld shares cover.</p>"),
            ("Common mistakes", ui.bullets([
                "Taxing only the shares you receive. The tax is on all the shares that vest, including those withheld.",
                "Using the sale’s exchange rate for the vest. The perquisite uses the rate for the vest.",
                "Counting 12 months for long-term. Foreign shares need more than 24 months.",
                "Leaving the shares out of Schedule FA because they are held through your employer’s broker.",
                "Not claiming credit for foreign tax withheld on dividends."])),
            ("Questions", ui.faq([
                ("Does my employer cut TDS on RSUs?", "Yes, the Indian employer should deduct TDS on the perquisite along with your salary. Foreign employers’ Indian arms usually "
                 "sell shares to cover it. Compare the Form 130 with the calculator."),
                ("What if the share price falls after vest?", "You still pay tax on the value at vest. A later fall is a capital loss that offsets other capital gains."),
                ("Do I pay US tax too?", "Vesting income earned while working in India is generally not US taxed. Dividends are, through withholding; credit it in India with Form 67 (Form 44 replaces it from tax year 2026-27, rule 76)."),
            ])),
        ],
        sources=[S_RULES, S_FTC, S_FTC2, S_ESOP, S_ACT, S_BUDGET], verified=VERIFIED)

    # ------------------------------------------------------------------ foreign shares
    fs_form = (
        ui.fs("The shares you sold",
              fld("n", "Shares sold", "", "10", dec=True)
              + fld("bp", "Buy price a share, in dollars", "", "150", dec=True)
              + ui.date("bd", "Buy date")
              + fld("br", "Rupees per dollar on the buy date", "SBI telegraphic transfer buying rate", "83.00", dec=True)
              + fld("bfee", "Fees when buying", "In rupees")
              + fld("sp", "Sale price a share, in dollars", "", "300", dec=True)
              + ui.date("sd", "Sale date")
              + fld("sr", "Rupees per dollar for the sale", "SBI telegraphic transfer buying rate on the last day of the month before the month of sale", "88.00", dec=True)
              + fld("sfee", "Fees when selling", "In rupees"),
              note="Shares and ETFs bought abroad. Leave blank if you want only dividends or TCS.")
        + ui.opt("Dividends",
                 fld("dv", "Dividends received, in dollars", "", dec=True)
                 + fld("dt", "US tax withheld, in dollars", "25% for Indian residents under the treaty, or as the broker shows it", dec=True)
                 + fld("dr", "Rupees per dollar for the dividends", "Blank: the sale rate", dec=True),
                 "Optional")
        + ui.opt("Money you sent abroad",
                 sel("purpose", "Purpose", [("inv", "Investing or other (20% above ₹10 lakh)"), ("edu", "Education or medical (2% above ₹10 lakh)"),
                                            ("loan", "Education funded by a loan from a financial institution (nil)")])
                 + fld("lrs", "Sent this time, in rupees", "The remittance that paid for these shares, if it was in 2026-27")
                 + fld("prior", "Sent earlier this tax year for any purpose", "Counts toward the ₹10 lakh limit"),
                 "Optional")
        + _you(ui))
    foreign = dict(
        slug="foreign-shares-tax-calculator",
        next=[("foreign-tax-credit-calculator", "Credit for tax withheld abroad"), ("schedule-fa-helper", "Report them in Schedule FA")],
        group="invest", also=["nri"], order=76, who=["inv"],
        name="Foreign shares tax calculator",
        blurb="Tax on US shares and ETFs bought under the Liberalised Remittance Scheme: long-term after 24 months at 12.5%, dividend credit, TCS, Schedule FA.",
        desc="Foreign shares tax calculator: US shares and ETFs via the Liberalised Remittance Scheme, long-term "
             "after 24 months at 12.5%, dividend credit, TCS, Schedule FA.",
        keywords=["foreign shares", "us stocks", "lrs", "etf", "nasdaq", "vested", "indmoney", "schedule fa", "tcs", "dividend", "estate tax", "206c"],
        h1="Foreign shares tax calculator",
        lede="Sold US shares or an ETF you bought from India? Held more than 24 months, the gain is long-term at 12.5% with no indexation; sooner, it is taxed at your slab rate. "
             "Enter your trades to see the tax, the credit for US tax on dividends, and the TCS you can set against it.",
        form=fs_form, script="t/gle-foreign.js", scripts=["t/gle-core.js"], css=CSS,
        empty="Enter the shares you sold, your dividends or money you sent abroad.",
        example={"n": "10", "bp": "150", "bd": "2024-01-10", "br": "83", "sp": "300", "sd": "2026-09-10", "sr": "88", "salary": "2000000",
                 "dv": "100", "dt": "25", "lrs": "1500000", "purpose": "inv"},
        assume="For a resident individual. Cost and sale value use the rupee rate you enter for each date. Your other income is the same each year. The 24-month test counts "
               "from the buy date. Gains on the same shares are not netted with other capital gains.",
        related=["foreign-tax-credit-on-rsus", "tcs-on-foreign-remittances", "dtaa-relief-and-foreign-tax-credit", "hold-esop-shares-for-long-term-rates"],
        sections=[
            ("How foreign shares are taxed", ui.steps([
                ("Convert at the right rates", "Cost in rupees uses the State Bank of India’s telegraphic transfer buying rate for the buy date; sale value uses that rate on the last day of the month before the month of sale (rule 206 of the Income-tax Rules, 2026). The rule does not give a separate date for the cost. "
                 "The rupee’s fall is part of your gain. The rule is Rule 206 of the Income-tax Rules, 2026 (old rule 115); check its dates."),
                ("Long-term after 24 months", "Shares held abroad count as long-term only after more than 24 months. The tax is 12.5% with no indexation. The ₹1.25 lakh exemption is for listed Indian shares only."),
                ("Short-term at slab rate", "Sold in 24 months or less, the gain is added to your income and taxed at your slab rate, up to 30% plus cess."),
                ("Dividends", "Dividends are taxed at your slab rate. The US withholds 25% from Indian residents; claim it as credit with Form 67 (for 2025-26 and earlier; Form 44 replaces it from tax year 2026-27, rule 76), limited to the Indian tax on the dividend."),
                ("TCS on the money you sent", "Sending money abroad to invest attracts TCS of 20% on the amount above ₹10 lakh in the tax year; 2% for education and medical, and nil only for education funded by a loan from a financial institution. "
                 f"It is a credit against your tax and is refunded if it is more. See {brk('tcs-on-foreign-remittances')}."),
            ])),
            ("Reporting", ui.bullets([
                "<b>Schedule FA</b> lists every foreign asset held at any time in the calendar year (for tax year 2026-27, January to December 2026): initial, peak and closing value, "
                "and dividends and sale proceeds. Leaving it out can bring a penalty of ₹10 lakh under the Black Money Act.",
                "<b>Schedule FSI</b> shows the foreign income, such as dividends and the gain, and the tax paid abroad. <b>Schedule TR</b> claims the credit.",
                f"File the foreign tax credit statement (Form 67 for 2025-26 and earlier; Form 44 from 2026-27, rule 76) through the e-filing portal. Our {ui.tool('schedule-fa-helper', 'Schedule FA helper')} and "
                f"{ui.tool('foreign-tax-credit-calculator', 'foreign tax credit calculator')} help with the details."])),
            ("US estate tax: a short note", "<p>A person who is not a US citizen or resident can owe US estate tax on US-situated assets, including shares of US companies and "
             "ETFs, at rates up to 40%, with an exemption of only $60,000 for non-residents. India and the US have no estate tax treaty. This matters mainly for large "
             "holdings. Funds domiciled elsewhere, such as in Ireland, are outside it. Check the current US rules or ask an adviser before you hold a large amount of US stocks directly.</p>"),
            ("A worked example", "<p>Anil buys 10 shares at $150 on 10 January 2024 at ₹83: cost ₹1,24,500. He sells at $300 on 10 September 2026 at ₹88: ₹2,64,000. "
             "Held 32 months, the gain of ₹1,39,500 is long-term at 12.5%, ₹17,437 plus 4% cess ≈ ₹18,135.</p>"),
            ("Common mistakes", ui.bullets([
                "Using one exchange rate for cost and sale. The rupee’s move is part of the gain.",
                "Treating 12 months as long-term. For foreign shares it is 24.",
                "Not claiming the TCS: it shows in Form 26AS and reduces your tax.",
                "Skipping Schedule FA when you made no sale. Holdings are reported every year."])),
            ("Questions", ui.faq([
                ("Do I get the ₹1.25 lakh exemption?", "No. It is only for listed Indian shares and equity funds."),
                ("Is an ETF treated differently?", "Not in this calculator. A foreign ETF is a foreign share for tax: 24 months and 12.5%."),
                ("How do I get the TCS back?", "Claim it in your return as tax paid. It is set against your tax and the excess is refunded."),
            ])),
        ],
        sources=[S_RULES, S_TCS, S_BUDGET, S_FTC, S_FTC2, S_LRS, S_ACT], verified=VERIFIED)

    return [crypto, esop, rsu, foreign]
