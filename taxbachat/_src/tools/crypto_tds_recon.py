"""Crypto TDS credit reconciler (round 77, English only). Trades (a CSV or rows) are grouped by who paid, the 1% TDS
expected is worked out with the yearly limit, and set against the TDS entries in Form 26AS or the AIS.
Script: static/t/crypto-tds-recon.js (TB.calc["crypto-tds-credit-reconciler"]). Tests: tests/crypto_tds_recon.json.
CSS prefix: cr-. Rate, the general limit and the no-PAN rate are the "crypto" row of tools/tds_tcs.py.

Read on 2026-12-27 in the Gazette text of the Income-tax Act, 2025, local copy:
  - section 393(1) Table Sl. No. 8(vi), page 403: "Any sum by way of consideration for transfer of a virtual digital
    asset", payer "Any person", "Rate: 1%", "Threshold limit: Nil".
  - Note 6, page 404: "(i) is in exchange of another virtual digital asset where there is no part in cash ... the person
    responsible for paying or providing shall ensure that the tax required to be deducted has been paid, before
    releasing such consideration".
  - section 393(4) Table Sl. No. 12, page 414: no deduction "Where value or aggregate value of such consideration during
    the tax year does not exceed (a) ₹ 50000, when payable by an individual or a Hindu undivided family, (i) whose total
    sales, gross receipts or turnover ... does not exceed one crore rupees in case of business or fifty lakh rupees in
    case of profession, during the tax year immediately preceding ...; (ii) not having any income under the head
    “Profits and gains of business or profession”; (b) ₹ 10000, when payable by any person other than the person
    referred to in clause (a)".
  - section 397(2)(b)(i)(C), page 420: no PAN, "20% in any other case".
Finance Act, 2026: section 84 amends section 393 but not these entries.
Not in the Act, so hedged: how an exchange treats the trades before the limit is crossed (both readings accepted), its
fee and GST, and who deducts when an exchange sits between buyer and seller (CBDT guidelines not read)."""
import config as C
from tools.tds_tcs import _rows

VERIFIED = "2026-12-27"
SLUG = "crypto-tds-credit-reconciler"
_R = next(x for x in _rows() if x["id"] == "crypto")
DATA = {"rate": _R["rate"], "thr": _R["thr"], "np": _R["np"], "thrInd": 50000, "year": C.TAX_YEAR}
ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 393(1) Table Sl. No. 8(vi) and Note 6, TDS on "
       "virtual digital assets (Gazette pages 403 to 404); section 393(4) Table Sl. No. 12, the yearly limits (page "
       "414); section 397(2)(b), no PAN (page 420)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
PORTAL = ("e-Filing portal: Annual Information Statement (AIS) help",
          "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/ais-annual-information-statement")
CSS = ".cr-n{margin:6px 0 0;padding-inline-start:20px}.cr-n li{margin:0 0 6px}"


def tools(ui):
    fld, sel = ui.fld, ui.sel
    y = int(C.TAX_YEAR[:4])
    area = ui.area("csv", "Or paste the trades", "One line each: date, who paid you, type, value in rupees. Columns with "
                   "names can be in any order", "Date,Exchange,Type,Value", rows=4).replace("<textarea", "<textarea data-nosave", 1)
    form = (
        ui.fs("Your trades from a CSV",
              '<p class="small"><b>The file stays on this device.</b> Your browser reads it here; nothing is uploaded.</p>'
              '<p><label class="btn">Choose a CSV file<input type="file" class="cr-in" accept=".csv,.txt,text/csv,text/plain" '
              'aria-label="Choose your trade CSV" data-nosave data-noshare hidden></label> '
              '<button type="button" class="btn ghost small cr-clear">Clear</button></p>'
              '<p class="small cr-st" role="status" aria-live="polite"></p>' + area)
        + ui.rep("s", "Or type your sales and swaps",
                 fld("sn_{i}", "Who paid you", "The exchange, or the buyer", "Exchange A", kind="text")
                 + sel("sk_{i}", "What kind of trade", [
                     ("ex", "Sold for rupees, on an exchange or to a business"), ("sw", "Swapped for another crypto, same place"),
                     ("p2p", "Sold direct to an individual with no large business"), ("p2ps", "Swapped direct with such an individual")])
                 + fld("sv_{i}", "Value you received", "In rupees, before TDS. For a swap, its value that day")
                 + ui.date("sd_{i}", "Date", "Optional. Finds the quarter with a gap"),
                 label="Trade", add="Add another trade", least=1, most=30,
                 note="You can enter a month’s or a year’s total for one exchange as one trade.")
        + ui.rep("c", "TDS in your tax statement",
                 fld("cn_{i}", "Deductor", "Use the same name as in your trades", "Exchange A", kind="text")
                 + fld("cv_{i}", "TDS credited", "From Form 26AS or the AIS")
                 + ui.date("cd_{i}", "Date of the entry", "Optional"),
                 label="TDS entry", add="Add another TDS entry", least=1, most=30)
    )
    t = dict(
        slug=SLUG, group="invest", also=["filing"], order=71, who=["inv"],
        name="Crypto TDS credit reconciler",
        title="Crypto TDS check: does the 1% TDS match your 26AS?",
        blurb="The exchange cut TDS on your crypto. Match your trades against Form 26AS or the AIS, payer by payer, and "
              "find what is missing.",
        desc="Did the 1% crypto TDS (old 194S) reach your PAN? Match trades from a CSV against Form 26AS or the AIS, "
             "with the yearly limits and swaps.",
        keywords=["crypto tds", "194s", "1% tds crypto", "crypto tds not in 26as", "crypto tds refund", "vda tds",
                  "exchange tds mismatch", "crypto to crypto tds", "p2p crypto tds", "393(1) 8(vi)"],
        h1="Crypto TDS credit reconciler",
        lede="Whoever pays you for crypto deducts 1% of the sale value. Enter your trades and the TDS in your tax "
             "statement, and see whether the credit is all there.",
        form=form, script="t/crypto-tds-recon.js", scripts=["t/cgi-core.js"], css=CSS, layout="stack", data=DATA,
        example={"sn_1": "Exchange A", "sk_1": "ex", "sv_1": "300000", "sd_1": f"{y}-05-12",
                 "sn_2": "Exchange A", "sk_2": "sw", "sv_2": "200000", "sd_2": f"{y}-08-20",
                 "cn_1": "Exchange A", "cv_1": "3000", "cd_1": f"{y}-05-12"},
        empty="Add your crypto sales and swaps, or paste a trade CSV, to see the TDS expected.",
        out_title="Your TDS match",
        assume=f"Tax year {C.TAX_YEAR}, a resident seller with a PAN on file. Limits are tested for each payer over the year.",
        sections=[
            ("How the 1% works", ui.steps([
                ("On the value, not the gain", "The payer deducts 1% of what you are paid, even if you sold at a loss "
                 "(section 393(1) Table Sl. No. 8(vi), old 194S)."),
                ("Small totals are left out", f"No TDS while one payer’s total for the tax year is within ₹10,000. "
                 f"The limit is ₹50,000 when the payer is an individual or HUF with no business income, or "
                 "whose business turnover was up to ₹1 crore (profession: ₹50 lakh) the year before."),
                ("Swaps count", "Crypto for crypto is a transfer too. With no cash to deduct from, the one paying must "
                 "make sure the tax is paid before handing over the coin."),
                ("It is a credit", "The TDS comes off your tax for the year. Any excess comes back when you file."),
            ])),
            ("If the credit is missing", ui.bullets([
                "Compare the exchange’s TDS report with Form 26AS, date by date, and check the PAN it holds for you.",
                "TDS for the latest quarter can take time to appear, because the payer’s statement comes after the quarter ends.",
                "Bought directly from a person? Then you were the payer, and the duty to deduct may have been yours.",
            ])),
            ("Questions", ui.faq([
                ("The exchange deducted from my first small trade. Is that wrong?", "It may not know if you will cross "
                 "the limit. The TDS is still your credit; claim it in your return."),
                ("Which columns does the CSV need?", "A value in rupees. A date, a name and a type help. Lines marked buy, "
                 "deposit or withdrawal are left out. Values in dollars or coins must be turned into rupees first."),
                ("Does the TDS settle my crypto tax?", f"No. Gains are taxed separately: see the {ui.tool('crypto-tax-calculator', 'crypto tax calculator')}."),
            ])),
        ],
        related=["check-ais-and-form-26as", "claim-a-tds-refund"],
        next=[("crypto-tax-calculator", "Tax on your crypto gains"),
              ("crypto-platform-reporting-preview", "What a crypto platform reports about you", "en"),  # round-82 crypto-platform-reporting-preview
              ("missing-tds-chaser", "TDS cut but missing from the AIS? Chase it", "en"),
              ("tds-certificate-tracker", "Track your TDS certificates", "en")],
        sources=[ACT, PORTAL], verified=VERIFIED,
    )
    return [t]
