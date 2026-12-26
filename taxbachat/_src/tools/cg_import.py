"""Capital gains statement analyser: a broker's or fund house's CSV in, the year's capital gains and tax out.

The sums are in static/t/cgi-core.js (reading the file, matching, sorting and setting off losses, on TB.cgi) and
static/t/cgi-ui.js (the page). The file never leaves the browser: the text box and everything read from it are kept
out of saved values and links.
"""

# A short statement for the example link the smoke test opens: one long-term and one short-term sale.
EXAMPLE_CSV = ("Symbol,Quantity,Buy date,Buy value,Sell date,Sell value\n"
               'KAVCEM,100,12-01-2025,"1,20,000",18-06-2026,"1,60,000"\n'
               'SAHBANK,50,10-02-2026,"80,000",20-07-2026,"95,000"\n')

CSS = (
    ".cgi-drop{border:1px dashed var(--rule);border-radius:var(--r);padding:14px;margin-top:12px;background:var(--paper)}"
    ".cgi-drop.on{border-color:var(--acc);border-style:solid}"
    ".cgi-load{display:flex;gap:10px;flex-wrap:wrap}"
    ".cgi-file{position:relative;overflow:hidden;cursor:pointer}"
    ".cgi-file input{position:absolute;inset:0;width:100%;height:100%;opacity:0;cursor:pointer}"
    ".cgi-file:focus-within{outline:2px solid var(--acc);outline-offset:2px}"
    ".cgi-priv{margin:10px 0 0;font-size:13.5px;color:var(--muted)}"
    ".cgi-st{margin:12px 0 0;font-size:14px;border-left:2px solid var(--green);padding-left:10px}"
    ".cgi-st.bad{border-color:var(--red);color:var(--red)}"
    "#cgi-map .fld select{text-align:left}"
    "#cgi-gf .fs{margin-top:10px}"
    ".cgi-h{font-size:17px;font-weight:700;margin:26px 0 4px;letter-spacing:-.01em}"
    ".cgi-p{font-size:14.5px;margin:4px 0 0;max-width:70ch}"
    ".cgi-ul{font-size:14.5px;margin-top:6px}"
    ".cgi-ul li{max-width:70ch}"
    ".cgi-sm{display:block;font-size:12.5px;color:var(--muted);font-weight:400}"
    ".cgi-scroll{max-height:75vh;overflow:auto}"
    ".cgi-tt thead th{position:sticky;top:0;background:var(--face);z-index:1}"
    ".cgi-tt td small{display:block;font-size:12px;color:var(--muted);white-space:normal}"
    ".cgi-tt td small.cgi-fl{color:var(--accText)}"
    ".cgi-tt td.cgi-nm{min-width:150px;max-width:230px}"
    ".cgi-tt td.l:last-child{min-width:150px;max-width:220px}"
    ".cgi-tt select{height:40px;border:1px solid var(--rule);border-radius:var(--r);background-color:var(--paper);"
    "font-size:14px;padding:0 30px 0 8px;max-width:200px;background-position:right 10px center}"
    ".cgi-bar{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin-top:12px;font-size:14px}"
    ".cgi-bar select{height:40px;background-color:var(--paper)}"
    ".cgi-bar span{color:var(--muted)}"
    ".cgi-wt td:first-child,.cgi-wt th:first-child{min-width:170px;text-align:left}"
    ".cgi-pg{display:flex;align-items:center;gap:12px;flex-wrap:wrap;margin-top:12px;font-size:14px}"
    "@media(max-width:640px){.cgi-load .btn{flex:1 1 100%}}"
)


def tools(ui):
    fld, seg, sel, chk = ui.fld, ui.seg, ui.sel, ui.chk
    pick = (
        '<div class="cgi-drop" id="cgi-drop">'
        '<div class="cgi-load"><label class="btn cgi-file"><input type="file" data-cgi-file '
        'accept=".csv,.tsv,.txt,text/csv,text/plain,text/tab-separated-values" aria-describedby="cgi-priv">'
        'Choose a CSV file</label>'
        '<button type="button" class="btn ghost" id="cgi-sample">Try it with sample data</button></div>'
        '<p class="cgi-priv" id="cgi-priv">Your file is read here, in this browser, and never uploaded. It isn’t saved '
        'or put in links you share: close the page and it’s gone.</p></div>'
        '<p class="cgi-st" id="cgi-st" role="status" hidden></p>'
    )
    paste = ui.area("cgi_csv", "Or paste the file here", "Everything, column names included. Excel can save any "
                    "statement as CSV.", "Symbol,Quantity,Buy date,Buy value,Sell date,Sell value", rows=4)
    paste = paste.replace(" data-noshare", " data-noshare data-nosave")
    hidden = ('<input type="hidden" id="cgi_sig" data-kind="text" data-nosave data-noshare>'
              '<input type="hidden" id="cgi_ovr" data-kind="text" data-nosave data-noshare>'
              '<div id="cgi-map" hidden></div><div id="cgi-gf" hidden></div>')
    years = [("2026-27", "2026-27 (sold April 2026 to March 2027)"), ("2025-26", "2025-26 (sold April 2025 to March 2026)")]
    kinds = [("auto", "Work it out from each name"), ("eq", "Listed shares and equity funds"), ("debt", "Debt funds"),
             ("othL", "Other listed: gold ETFs, bonds"), ("othU", "Other unlisted: gold and overseas funds")]
    form = (
        ui.fs("Your statement", pick + paste + hidden)
        + ui.fs("Your other income",
                fld("salary", "Salary for the year", "Before the standard deduction", "0", p="salary")
                + fld("other", "Other income at slab rates", "Interest, pension, rent after its 30% deduction", "0")
                + fld("ded", "Deductions you claim", "80C, 80D and the rest (now sections 123 to 154) in the old regime; employer NPS in the new", "0")
                + seg("regime", "Regime", [("new", "New"), ("old", "Old")], p="regime")
                + fld("age", "Your age", "60 or more changes the old regime only", "30", p="age")
                + seg("res", "Where you live for tax", [("res", "Resident"), ("nr", "Non-resident")], p="res"),
                note="Gains are taxed on top of your other income, so it changes the tax.")
        + ui.opt("How to read the file",
                 sel("cgi_year", "Tax year of the sales", years, "Sales in other years are left out", pick="2026-27")
                 + sel("cgi_def", "Treat every row as", kinds, "You can still change single rows in the results", pick="auto")
                 + chk("cgi_intra", "A same-day buy and sell of shares is intraday", "Business income, not capital gains",
                       on=True))
        + ui.opt("Losses from earlier years",
                 fld("bf_st", "Short-term capital loss", "Carried forward in your earlier returns, still within 8 years", "0")
                 + fld("bf_lt", "Long-term capital loss", "Can only reduce long-term gains", "0")
                 + fld("bf_sp", "Intraday (speculation) loss", "Within 4 years; only reduces intraday profit", "0"))
    )

    rules = ui.table(
        ["What you sold", "Long-term after", "Short-term gain", "Long-term gain"],
        [["Listed shares, equity mutual funds and ETFs, REITs and InvITs (STT paid)", "12 months", "20%",
          "12.5% on the year’s total above ₹1.25 lakh"],
         ["Debt funds (over 65% in debt) bought from 1 April 2023", "Never", "Slab rate", "Slab rate"],
         ["Debt funds bought before 1 April 2023", "24 months (12 if listed, like a debt ETF)", "Slab rate", "12.5%"],
         ["Gold and silver ETFs, listed bonds, Sovereign Gold Bonds sold on the exchange", "12 months", "Slab rate", "12.5%"],
         ["Gold, silver and overseas funds of funds, unlisted shares", "24 months", "Slab rate", "12.5%"],
         ["Market-linked debentures; unlisted bonds sold from 23 July 2024", "Never", "Slab rate", "Slab rate"],
         ["Shares bought and sold the same day (intraday)", "Not capital gains", "Business income at slab rate", "–"]])
    example = ui.table(
        ["Kind of gain", "Sales in the sample", "Net"],
        [["Short-term, shares", "Malabar Spices ₹32,030 gain; Deccan Motors ₹62,265 loss", "−₹30,235"],
         ["Long-term, shares and equity funds", "Kaveri Cement ₹63,410 (cost raised to its 2018 value), Sahyadri Bank "
          "₹36,770, Konkan Logistics −₹20,270, Tapti Pharma ₹64,105, a flexi cap fund ₹57,450", "₹2,01,465"],
         ["Other long-term", "Corporate bond fund bought in 2022 ₹21,650; gold ETF held 14 months ₹29,210", "₹50,860"],
         ["Slab rate", "Liquid fund bought in 2026 ₹3,820; overseas fund of funds held 16 months ₹7,800", "₹11,620"],
         ["Intraday", "Two same-day trades: ₹670 and −₹400", "₹270"]])
    return [dict(
        slug="capital-gains-statement-analyser",
        group="invest",
        also=["filing"],
        order=12,
        name="Capital gains statement analyser",
        blurb="Open your broker’s or fund house’s CSV to see every sale’s gain, the tax, losses set off and the ITR schedules.",
        keywords=["tax p&l", "p&l statement", "capital gains statement", "tradebook", "csv", "broker", "demat",
                  "mutual fund statement", "stcg", "ltcg", "112a", "schedule cg", "schedule 112a", "grandfathering",
                  "fifo", "set off", "losses", "intraday", "debt fund"],
        h1="Capital gains statement analyser",
        lede="Open the capital gains or profit and loss CSV from your broker or fund house, or a tradebook. You get "
             "each sale’s gain, the tax on the year’s total and where each figure goes in your return. The file is "
             "read in this browser and never uploaded.",
        form=form,
        script="t/cgi-ui.js",
        scripts=["t/cgi-core.js"],
        layout="stack",
        example={"cgi_csv": EXAMPLE_CSV, "salary": "1800000"},
        empty="Choose your file, or try the sample, to see your capital gains.",
        out_title="Your capital gains",
        assume="It assumes you are an individual, the figures in your file are right, and the charges in it are "
               "brokerage and similar costs of buying and selling.",
        css=CSS,
        related=["ltcg-exemption-on-shares", "long-term-holding-periods", "shares-bought-before-february-2018",
                 "indexation-on-debt-funds", "tax-loss-harvesting", "carry-forward-losses", "set-off-fo-losses",
                 "harvest-long-term-gains", "buyback-taxed-as-capital-gains"],
        who=["inv", "trader"],
        sections=[
            ("Get the file from your broker or fund house", ui.steps([
                ("Shares, ETFs and funds in your demat account", "Log in to your broker’s website or app and look for "
                 "reports: the tax P&L, capital gains report or realised profit and loss. Pick the tax year and "
                 "download it as CSV or Excel. If it only comes as Excel, open it and save it as CSV."),
                ("Mutual funds held with the fund house", "The registrars that keep mutual fund records email a "
                 "capital gains statement for all your funds on request: ask for the detailed, transaction-wise "
                 "statement for the tax year, in Excel, and save it as CSV."),
                ("A tradebook works too", "If your broker only gives a list of trades, download the tradebook from "
                 "the first buy of anything you sold. The analyser matches each sale to the earliest buys, first in, "
                 "first out, and treats same-day buys and sells of a share as intraday."),
                ("One file at a time", "Have accounts with two brokers? Run each file, then add the totals, or join "
                 "the files under one row of column names."),
            ])),
            ("How it works", ui.steps([
                ("It reads the file", "Commas, semicolons or tabs; Indian amounts like 1,23,456.00; dates like "
                 "05-04-2026, 05/04/2026, 5-Apr-2026 or 2026-04-05. Title, total and blank rows are skipped."),
                ("It finds the columns", "From names brokers and registrars use, such as Symbol, ISIN, Qty, Buy Date, "
                 "Sell Value and Charges. Change any under “Columns in your file”; this browser remembers your choice "
                 "for files with the same columns."),
                ("It sorts each sale", "By what you sold and how long you held it: shares and equity funds, debt "
                 "funds, or other assets, listed or not. Names like “Liquid” or “Gold ETF” decide the type; you can "
                 "change any row, or set one type for all."),
                ("It sets off losses", "Short-term losses against any gain, long-term losses against long-term gains "
                 "only, choosing the order that saves the most tax, then losses from earlier years."),
                ("It works out the tax", "With your other income and regime, using the same tax engine as the site’s "
                 "other calculators: the ₹1.25 lakh exemption, any unused basic exemption, surcharge capped at 15% on "
                 "these gains, and 4% cess."),
            ])),
            ("A worked example", "<p>Load the sample and enter a salary of ₹18 lakh in the new regime. Its 13 sales "
             "fall like this:</p>" + example +
             "<p>The ₹30,235 short-term loss is set off first against the ₹11,620 taxed at the slab rate, where it "
             "saves 20.8% (the 20% slab and cess), then against ₹18,615 of the other long-term gains, leaving ₹32,245 "
             "of those. "
             "Long-term gains on shares and equity funds are ₹2,01,465; the first ₹1,25,000 is tax-free and ₹76,465 "
             "pays 12.5%, or ₹9,558. The other long-term gains pay ₹4,031, and the ₹270 of intraday profit ₹54 at "
             "the 20% slab. With 4% cess that is <b>₹14,188 of tax on the sales</b>.</p>"
             "<p>Tapti Pharma was bought in 2016. Enter its price on 31 January 2018, say ₹905.50, and its cost rises "
             "to ₹54,330, cutting its gain to ₹42,175 and the tax to ₹11,338.</p>"),
            ("The rules for tax year 2026-27", "<p>The Income-tax Act, 2025 kept the rates and holding periods that "
             "applied from 23 July 2024. Holding periods are in section 2(101) (2(42A) before April 2026); the rates "
             "in sections 196, 197 and 198 (111A, 112 and 112A).</p>" + rules + ui.bullets([
                 "<b>Long-term</b> means sold after the same date 12 or 24 months later: shares bought on 5 April 2025 "
                 "are long-term if sold on 6 April 2026 or later.",
                 "<b>Bought before 1 February 2018:</b> for listed shares and equity funds, the cost is the higher of "
                 "what you paid and the 31 January 2018 price, but no more than the sale price (section 90(7), 55(2)(ac) "
                 "before). " + ui.brk("shares-bought-before-february-2018", "More on 2018 grandfathering") + ".",
                 "<b>Debt funds:</b> the slab-rate rule covers funds with more than 65% in debt and money market "
                 "instruments, bought from 1 April 2023 (section 76, 50AA before). Since April 2025, gold, overseas and "
                 "many hybrid funds fall outside it.",
                 "<b>Losses:</b> a short-term capital loss reduces any capital gain; a long-term loss only long-term "
                 "gains (section 108). Neither reduces salary or other income (section 109). They carry forward 8 "
                 "years if you file your return by the due date (sections 111 and 121).",
                 "<b>Intraday:</b> a same-day buy and sell of shares is a speculative business. Profit is taxed at "
                 "your slab rate; a loss only reduces speculative profit and carries forward 4 years (section 113). "
                 "See the " + ui.tool("intraday-tax-calculator", "intraday tax calculator") + ".",
                 "<b>Earlier losses:</b> the " + ui.tool("loss-carry-forward-register", "loss carry-forward register") + " shows what is left of each and when it expires.",
                 "<b>Rebate:</b> in the new regime, the rebate that clears tax up to ₹12 lakh doesn’t cover the 20% and "
                 "12.5% gains, though unused basic exemption does for residents.",
             ])),
            ("Questions", ui.faq([
                ("Is my file uploaded anywhere?", "No. It is read by this page, in your browser, with nothing sent to "
                 "any server. It isn’t saved on this device either: the column choices are remembered, but not the "
                 "file, its rows or the prices you type. Close the page and it’s gone."),
                ("Which file is best?", "Your broker’s tax P&L or capital gains statement, as it already pairs each "
                 "sale with its buy and handles corporate actions. A tradebook works if it goes back to the first buy "
                 "of everything you sold; bonus shares and splits in between will throw the matching off."),
                ("Why is my tax different from my broker’s report?", "Brokers often show gains before the ₹1.25 lakh "
                 "exemption, set-off and the 31 January 2018 price, and leave out debt fund rules and other income. "
                 "This page also follows the dates rather than the broker’s short or long term label."),
                ("Do I pay tax on long-term gains under ₹1.25 lakh?", "Not on listed shares and equity funds: the first "
                 "₹1.25 lakh a year of those gains is tax-free. Short-term gains have no such exemption, though a "
                 "resident with income below the basic exemption limit uses up the rest of it against them."),
                ("Can a long-term loss reduce my short-term gains?", "No. It only reduces long-term gains, now or in the "
                 "next 8 years. A short-term loss can reduce either."),
                ("Is a mutual fund switch a sale?", "Yes. Switching from one scheme or plan to another is a sale of the "
                 "first and a buy of the second, so it can make a taxable gain."),
                ("What about F&O?", "Futures and options are business income, not capital gains. The analyser spots "
                 "them and leaves them out; use the " + ui.tool("fo-tax-calculator", "F&O tax calculator") + "."),
                ("When should I see a chartered accountant?", "With intraday or F&O trading (you file ITR-3 and may "
                 "need a tax audit), large losses to carry forward, unlisted or foreign shares, ESOPs, shares from a "
                 "merger, demerger or buyback, or if you are a non-resident."),
            ])),
            ("What it doesn’t do", ui.bullets([
                "Corporate actions: bonus shares, splits, mergers and demergers change cost and dates. Brokers’ tax "
                "reports usually adjust for them; a tradebook doesn’t."
                # ---- round-64 corporate-action-cost-calculator: link to the lot cost calculator
                " The " + ui.tool("corporate-action-cost-calculator", "bonus, rights and demerger cost calculator")
                + " gives each lot’s cost and date.",
                "Foreign shares, unlisted shares bought before 2001, crypto and property: see the "
                + ui.tool("foreign-shares-tax-calculator", "foreign shares") + ", "
                + ui.tool("crypto-tax-calculator", "crypto") + " and "
                + ui.tool("property-capital-gains-calculator", "property") + " calculators.",
                "Exemptions for reinvesting gains, such as in a home or 54EC bonds (now sections 82 and 85): see the "
                + ui.tool("capital-gains-exemption-calculator", "capital gains exemption calculator") + ".",
                "Tax already deducted on a non-resident’s sales, and treaty rates.",
                "It checks one tax year at a time. For advance tax on these gains, use the "
                + ui.tool("advance-tax-calculator", "advance tax calculator") + "; to plan sales before 31 March, the "
                + ui.tool("tax-loss-harvesting-calculator", "tax-loss harvesting calculator") + ".",
            ])),
        ],
        sources=[
            ("Income-tax Act, 2025, as amended by the Finance Act, 2026: sections 2(101), 76, 90(7), 108, 109, 111, "
             "113, 121, 196, 197 and 198 (Income Tax Department)",
             "https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf"),
            ("Finance Bill, 2026: buybacks taxed as capital gains, rates for sections 196 to 198 (e-filing portal)",
             "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/Finance_Bill.pdf"),
            ("Section 50AA of the Income-tax Act, 1961: specified mutual funds, more than 65% in debt from 1 April "
             "2025 (Income Tax Department)", "https://www.incometaxindia.gov.in/w/section-50aa-3"),
            ("Set-off and carry forward of losses (Income Tax Department)",
             "https://www.incometaxindia.gov.in/w/set-off-and-carry-forward-of-losses-under-the-income-tax-law%E2%80%8B"),
            ("FAQs on the move from the Income-tax Act, 1961 to the Income-tax Act, 2025 (Income Tax Department)",
             "https://www.incometaxindia.gov.in/documents/20117/43120/Updated-FQAs-on-Interplay&Transitions.pdf"),
            ("ITR-2 validation rules for 2025-26: Schedule CG, Schedule 112A and the 31 January 2018 value "
             "(e-filing portal)",
             "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-05/CBDT__e-Filing_ITR%202_Validation%20Rules_AY%202026-27_V1.0.pdf"),
            ("ITR-2 user manual: Schedules CG, 112A, CYLA, BFLA, CFL and SI (e-filing portal)",
             "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/file-itr-2-online/itr-2-UM"),
            ("Which ITR form: ITR-1 allows long-term gains under section 112A up to ₹1.25 lakh (e-filing portal)",
             "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-1"),
        ],
        verified="2026-12-09",
    )]
