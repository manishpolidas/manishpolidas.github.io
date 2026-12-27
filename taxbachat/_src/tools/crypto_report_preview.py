"""Crypto platform reporting preview (round 82, English only). The reader's trades, sorted into the groups a crypto platform reports in
Form No. 167, and set against what a statement shows. For keeping full and correct records: every result says to report all of it.
Script: static/t/crypto-report-preview.js. Tests: tests/crypto_report_preview.json. CSV reader: static/t/cgi-core.js. CSS prefix: xr-.

Read on 27 December 2026:
  - Income-tax Act, 2025 (egazette 265620), section 509(1) (page 477): "Any person, being a reporting entity, as may be prescribed, in
    respect of a crypto-asset, shall furnish information in respect of a transaction of such crypto-asset in a statement"; 509(4): an
    inaccuracy found later is reported "within ten days". Finance Act, 2026 changes section 446 (the platform's penalty), not 509.
  - Income-tax Rules, 2026 as first notified, rule 241(12), (13), (16)(g): "reportable person" is one "resident in a country or territory
    outside India under the tax laws of such country"; rule 242(1), who reports; rule 243(1), "each relevant calendar year starting on or
    after the 1st January, 2026", "crypto-asset users that are reportable users", and the groups in 243(1)(e)(ii) to (ix); 243(7), Form
    No. 167 "by the 31st of May of the calendar year following"; 243(8)(a)(i) "net of transaction fees"; 243(8)(a)(vi) and (b)(vi), a trade
    whose other side the platform does not know goes in as a transfer; 243(8)(e)(vi), totals; 244(2)(a), self-certification of residence,
    for existing individual users "within twelve months on and from the 1st January, 2026"; 245(1)(a) and (2), what the AIS can show.
So the spec's premise is narrower in law: an Indian platform names only users tax resident outside India (or in both) in Form No. 167.
Not in the rules, hedged: which countries have like rules or send data to India; how fees are netted on a swap (own reading, so a difference
within the fees is accepted); what a platform's own statement looks like. Tax comes from TB.tax.compute."""
import config as C

VERIFIED = "2026-12-27"
SLUG = "crypto-platform-reporting-preview"
Y = int(C.TAX_YEAR[:4])
DATA = {"year": C.TAX_YEAR, "first": 2026}
ACT = ("Income-tax Act, 2025: section 509, statement of crypto-asset transactions (Gazette pages 477 to 478)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026 as first notified: rules 241 to 244, reporting by crypto platforms; rule 245, the Annual Information "
         "Statement (PDF, e-filing portal)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")
CSS = ".xr-n{margin:6px 0 0;padding-inline-start:20px}.xr-n li{margin:0 0 6px}.tt.xr-t th:nth-child(2),.tt.xr-t td:nth-child(2),.tt.xr-t th:nth-child(7),.tt.xr-t td:nth-child(7){text-align:start;white-space:normal}"
KINDS = [("buy", "Bought with money"), ("sell", "Sold for money"), ("swap", "Swapped for another coin"), ("in", "Coins came in (transfer, reward, gift)"),
         ("out", "Coins sent to another platform or person"), ("wal", "Coins sent to a private wallet"),
         ("pay", "Paid for goods, above US$50,000"), ("pays", "Paid for goods, US$50,000 or less")]
GROUPS = [("buy", "Bought with money"), ("sell", "Sold for money"), ("swin", "Coins got in swaps"), ("swout", "Coins given in swaps"),
          ("in", "Transfers in"), ("out", "Transfers out"), ("wal", "Sent to private wallets"), ("pay", "Large payments for goods")]


def tools(ui):
    fld, sel = ui.fld, ui.sel
    area = ui.area("csv", "Or paste the trades", "Needs a heading line. Columns can be in any order; value and fee in rupees",
                   "Date,Type,Coin,Units,Value,Fee,Other coin,Cost", rows=4).replace("<textarea", "<textarea data-nosave", 1)
    form = (
        ui.fs("You and the platform",
              sel("rs", "Where are you tax resident?", [("", "Choose one"), ("in", "India only"), ("both", "India and another country"),
                                                        ("ab", "Another country only")],
                  "Under each country’s own tax law, not your passport")
              + sel("pl", "Where did you trade?", [("in", "A platform based in India or with an office here"), ("fo", "A foreign platform"),
                                                   ("no", "No platform: direct deals or my own wallet")])
              + sel("cy", "Calendar year", [(str(y), f"January to December {y}") for y in (Y, Y + 1)], "Platforms report by calendar year"))
        + ui.fs("Your trades from a CSV",
                '<p class="small"><b>The file stays on this device.</b> Your browser reads it here; nothing is uploaded or saved.</p>'
                '<p><label class="btn">Choose a CSV file<input type="file" class="xr-in" accept=".csv,.txt,text/csv,text/plain" '
                'aria-label="Choose your trade CSV" data-nosave data-noshare hidden></label> '
                '<button type="button" class="btn ghost small xr-clear">Clear</button></p>'
                '<p class="small xr-st" role="status" aria-live="polite"></p>' + area)
        + ui.rep("t", "Or type your trades",
                 sel("tk_{i}", "What happened", KINDS)
                 + fld("tc_{i}", "Coin", "For a swap, the coin you gave", "BTC", kind="text")
                 + fld("tv_{i}", "Value", "In rupees that day, before the fee")
                 + fld("tu_{i}", "Units", "Optional", dec=True)
                 + fld("tf_{i}", "Fee", "Optional, in rupees")
                 + fld("to_{i}", "Coin you got", "Swaps only", "ETH", kind="text")
                 + fld("tx_{i}", "What the coin cost you", "Optional, for sales and swaps")
                 + ui.date("td_{i}", "Date", "Splits the calendar year between two tax years"),
                 label="Trade", add="Add another trade", least=1, most=30)
        + ui.rep("m", "What a statement shows",
                 fld("mc_{i}", "Coin", "", "BTC", kind="text") + sel("mk_{i}", "Group", GROUPS)
                 + fld("mv_{i}", "Amount in rupees", "The total for the year") + fld("mn_{i}", "Number of trades", "Optional"),
                 label="Statement line", add="Add another line", least=1, most=40,
                 note="Optional. Use the platform’s yearly statement or your AIS, one line for each coin and group.")
    )
    return [dict(
        slug=SLUG, group="invest", also=["filing"], order=72, who=["inv", "nri"],
        name="Crypto platform reporting preview",
        title="What does a crypto exchange report to the tax office?",
        blurb="See which crypto trades a platform reports, build your own matching record from a CSV, and find what does not match.",
        desc=f"Crypto platform reporting preview for FY {ui.TAX_YEAR}: which trades a platform reports in Form 167, your own matching record from "
             "a CSV, and what does not match.",
        keywords=["crypto reporting", "form 167", "section 509", "crypto exchange reports income tax", "carf india", "crypto ais mismatch",
                  "crypto self certification", "crypto trade record", "vda reporting", "crypto wallet transfer reporting"],
        h1="Crypto platform reporting preview",
        lede="From 2026, crypto platforms must send the tax department a yearly statement about some users. See whether it covers you, how your "
             "trades would be grouped, and whether your own record agrees. You report every sale and swap either way.",
        form=form, script="t/crypto-report-preview.js", scripts=["t/cgi-core.js"], css=CSS, layout="stack", data=DATA,
        example={"rs": "both", "pl": "in", "cy": str(Y),
                 "tk_1": "buy", "tc_1": "BTC", "tv_1": "200000", "tf_1": "400", "td_1": f"{Y}-02-10",
                 "tk_2": "sell", "tc_2": "BTC", "tv_2": "300000", "tf_2": "600", "tx_2": "200000", "td_2": f"{Y}-06-15",
                 "tk_3": "swap", "tc_3": "SOL", "to_3": "ETH", "tv_3": "50000", "tx_3": "40000", "td_3": f"{Y}-08-01",
                 "mc_1": "BTC", "mk_1": "buy", "mv_1": "200000", "mc_2": "BTC", "mk_2": "sell", "mv_2": "250000"},
        empty="Choose where you are tax resident and add your trades to see what is reported.",
        out_title="What gets reported",
        assume="Groups follow the rules as first notified in March 2026. The platform decides from its own records, so its totals can differ. "
               "The tax preview counts crypto gains only, in the new regime.",
        small="Information, not advice. Not the Income Tax Department.",
        sections=[
            ("Who a platform names", ui.table(["You are tax resident in", "Platform with a tie to India", "What else can show your trades"], [
                ["India only", "Not named in Form 167", "TDS statements, and your Annual Information Statement (AIS)"],
                ["India and another country", "Named, with every such country", "TDS statements and the AIS"],
                ["Another country only", "Named", "TDS statements, and your own country’s records"],
            ]) + "<p>The statement is made under section 509 of the Income-tax Act, 2025 and rule 243. It lists users who are tax resident outside "
                 "India, and companies or trusts controlled by such people. A platform with no such users files a nil statement.</p>"),
            ("What goes in the statement", ui.bullets([
                "Your name, address, countries of residence, tax numbers there and date of birth.",
                "For each coin: total rupees, units and number of trades, for buys, sales and both sides of swaps.",
                "Other transfers in and out, by type if the platform knows it.",
                "Coins sent to wallets the platform can’t link to another platform or a financial institution. The wallet address itself is not reported, but the platform keeps it for at least seven years.",
                "Payments for goods or services above US$50,000 that the platform handles for a merchant. Smaller ones count as transfers.",
            ]) + "<p>Digital rupee and some regulated electronic money tokens are left out of these coins.</p>"),
            ("The form about your residence", "<p>Platforms must ask each user to declare where they are tax resident. For individuals who joined "
             "by the end of 2025, the rules give the platform twelve months from 1 January 2026 to get it. Answer it truthfully, name every country, "
             "and update it if you move.</p>"),
            ("Keep a record that matches", ui.steps([
                ("Download each year’s trades", "Save the full export from every platform, including closed accounts."),
                ("Keep both kinds of year", "Platforms total January to December. Your return covers April to March."),
                ("Log your wallet moves", "Moving coins to your own wallet is not a sale, but it can be reported. Note the date, coin, units and where it went."),
                ("Keep proof of cost", "Without it, you can’t show the gain."),
            ])),
            ("Questions", ui.faq([
                ("I am not named in the statement. Do I still report my trades?", "Yes. Your duty to report income does not depend on what anyone else sends. Report every sale and swap in your return."),
                ("What if the platform’s figure is wrong?", "Write to the platform with your record and ask for a correction. A platform that finds an error in its statement has ten days to tell the tax department. If the AIS is wrong, send feedback on the portal."),
                ("What if my own record was wrong?", "Correct it and report the right figure. If you have already filed, look at a revised or updated return."),
                ("Does a foreign platform report me to India?", "It may report to its own country under similar rules, and countries can share such data. We have not confirmed which countries send it to India. Foreign accounts can also need their own disclosure in your return."),
            ])),
        ],
        next=[("crypto-tax-calculator", "Tax on your crypto gains"),
              ("crypto-tds-credit-reconciler", "Does the 1% TDS credit match your trades?", "en"),
              ("crypto-gift-and-swap-checker", "Gifts and swaps, one by one", "en")],
        sources=[RULES, ACT], verified=VERIFIED,
    )]
