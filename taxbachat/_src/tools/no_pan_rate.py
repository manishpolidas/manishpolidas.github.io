"""No PAN from the person paid, or from the buyer: the higher TDS or TCS rate and the extra cash (round 80, English only). tds-rate-finder and
tcs-calculator have a PAN switch; this page puts both rates side by side, adds the net-of-tax case, the shortfall, the rent cap and the
non-resident exceptions. Script: static/t/no-pan-rate.js. Rows: tools/tds_tcs._rows(); TCS: TB.TCS in static/t/tds-tcs.js. Tests:
tests/no_pan_rate.json. CSS prefix: none.

Read on 27 December 2026:
  - Income-tax Act, 2025 (egazette 265620), section 397(2), pages 420 to 421: (a) the payee or buyer "shall furnish his valid Permanent
    Account Number"; (b)(i) TDS "at the higher of" the Act's rate, the rates in force, or "5% where tax is required to be deducted under
    section 393(1) [Table: Sl. No. 8(ii) or 8(v)]; or 20% in any other case"; (b)(ii) TCS "at the higher of the following rates, not exceeding
    20%": "twice the rate specified", or 5%; (c) non-residents: long-term bond interest, and payments under prescribed conditions; (d) TCS: a
    non-resident with no permanent establishment in India; (e) rent, Sl. No. 2(i): not more than the last month's rent; (f) a declaration or
    certificate application without a valid PAN fails. Section 393(1) Table Sl. No. 2 (page 399): "₹ 50,000 for a month or part of a month".
    Section 393(1) Note 3(d) and Sl. No. 8(v): the e-commerce limit. Section 393(10), page 417: tax borne by the payer.
  - Finance Act, 2026 (egazette 271439), sections 85 to 87: section 394 rates (in TB.TCS); section 397(2) not amended.
  - Income-tax Rules, 2026 as first notified: rule 162(3)(c), inoperative PAN; rule 217, details from a non-resident.
Not settled or not sourced, hedged on the page: (a) cess on the 20% for a non-resident; (b) how the payee gets credit when the PAN comes later."""
from tools import tds_tcs as tds

VERIFIED = "2026-12-27"
SLUG = "no-pan-higher-tds-rate"
ACT = ("Income-tax Act, 2025: section 397(2), PAN and the higher rate (Gazette pages 420 to 421); section 393(10), tax paid by the payer "
       "(page 417)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026: section 85, TCS rates", "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
RULES = ("Income-tax Rules, 2026 as first notified: rule 162, inoperative PAN; rule 217, non-resident without a PAN",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")
LEFT_OUT = {"salary", "cash"}  # salary has its own working; a bank deducts on cash itself
TCS = [("edu", "Money sent abroad for education or treatment"), ("oth", "Money sent abroad for other purposes"), ("tour", "Overseas tour package"),
       ("car", "Motor vehicle above ₹10 lakh"), ("lux", "Luxury goods above ₹10 lakh"), ("min", "Scrap, liquor, timber, minerals, parking or toll")]


def tools(ui):
    fld, seg, sel, chk = ui.fld, ui.seg, ui.sel, ui.chk
    rows = [dict(id=x["id"], name=x["name"], n25=x["n25"], old=x["old"], rate=x["rate"], thr=x["thr"], mode=x["mode"], tt=x["tt"], np=x["np"])
            for x in tds._rows() if x["id"] not in LEFT_OUT]
    data = dict(rows=rows, floor=0.2, rentMonth=50000, tcs=dict(TCS), lrs=["edu", "oth"])
    opts = [("t:" + x["id"], x["name"]) for x in rows] + [("c:" + k, "TCS: " + t) for k, t in TCS]
    form = (
        ui.fs("The payment",
              sel("hpay", "What it is for", opts, "TDS first. Sales where tax is collected are at the end, marked TCS", pick="t:prof")
              + fld("hamt", "Amount", "What is being paid now. For house rent, the rent for the year", "3,00,000")
              + sel("hpan", "PAN of the payee or buyer", [("no", "Not given, or wrong"), ("inop", "Given, but inoperative"), ("ok", "Given and working")],
                    "Inoperative usually means it is not linked to Aadhaar", pick="no")
              + seg("hnet", "Who bears the TDS?", [("payee", "Payee"), ("payer", "You, as agreed")], "Pick You if you promised a fixed amount after tax", pick=0))
        + ui.opt("Earlier payments and tax already cut",
                 fld("hprior", "Paid earlier this year", "To the same person, for the same thing")
                 + chk("hdone", "TDS was already cut on those earlier payments")
                 + fld("hcut", "Tax already cut on this payment", "To see if you are short"), "Optional")
        + ui.opt("House rent, or a non-resident",
                 fld("hlast", "Last month’s rent", "House rent only: March, or the last month of the tenancy", "60,000")
                 + fld("hnr", "Rate if the non-resident had a PAN, %", "Non-resident payments only: the treaty or normal rate", "10", dec=True)
                 + chk("hdet", "The non-resident gave tax residency papers and a foreign tax number", "For interest, royalty, technical fees, dividend or a capital asset")
                 + chk("hpe", "The buyer is a non-resident with no fixed place of business in India", "For TCS only"), "If it applies"))
    return [dict(
        slug=SLUG, group="money", also=["business"], order=42,
        name="No PAN: the higher TDS or TCS rate",
        title=f"No PAN given: higher TDS and TCS rate, FY {ui.TAX_YEAR}",
        desc=f"Vendor, landlord or buyer gave no PAN? See the higher TDS or TCS rate for FY {ui.TAX_YEAR}, the extra cash it takes, and when the "
             "normal rate still applies.",
        blurb="The payee or buyer gave no PAN, or it is inoperative: the higher TDS or TCS rate, the extra cash, and the exceptions.",
        keywords=["no pan tds", "206aa", "206cc", "397(2)", "20% tds", "inoperative pan tds", "pan not furnished", "higher tds rate", "vendor without pan"],
        h1="No PAN given: the higher TDS or TCS rate",
        lede="Someone you pay, or sell to, has not given a working PAN. See the rate you must use, how much more tax that takes, and who is "
             "out of pocket.",
        form=form, script="t/no-pan-rate.js", scripts=("t/tds-tcs.js",), data=data,
        example={"hpay": "t:prof", "hamt": "300000", "hpan": "no"},
        empty="Enter the amount being paid.",
        out_title="The rate and the cash",
        next=[("tds-late-interest-fee-calculator", "Cut too little? Interest on the short amount"),
              ("pan-aadhaar-link-guide", "PAN inoperative? How to get it working"),
              ("tcs-seller-ledger", "Selling scrap, cars or minerals? List the TCS", "en"),  # round-81 tcs-seller-ledger
              ("foreign-remittance-paperwork-checker", "Paying someone abroad? The forms your bank wants", "en"),
              ("tds-deductor-ledger", "Keep a TDS ledger for the year")],
        assume=f"Rates and limits are those of the TDS rate finder and TCS calculator for tax year {ui.TAX_YEAR}. Salary and cash withdrawals are left out.",
        sections=[
            ("The higher rate", ui.table(["Payment", "Rate without a valid PAN"], [
                ["TDS on most payments", "20%, or the normal rate if that is higher"],
                ["TDS on goods bought, and on e-commerce sales", "5%, or the normal rate if that is higher"],
                ["TCS", "Twice the normal rate or 5%, whichever is higher, up to 20%"],
            ]) + "<p>The rule is section 397(2) of the 2025 Act (old sections 206AA and 206CC). It applies only when tax is due: a payment within the "
             "limit stays free of TDS, except for an e-commerce seller, whose limit depends on giving a PAN or Aadhaar.</p>"),
            ("A worked example", "<p>A designer bills a company ₹3,00,000 and gives no PAN.</p>"
             + ui.table(["", "Valid PAN", "No PAN"], [["Rate", "10%", "20%"], ["TDS", "₹30,000", "₹60,000"], ["Designer receives", "₹2,70,000", "₹2,40,000"]])
             + "<p>The designer is ₹30,000 short of cash. If the company had promised ₹3,00,000 after tax, its cost would rise from ₹3,33,333 to ₹3,75,000.</p>"),
            ("When the normal rate stays", ui.bullets([
                "<b>A non-resident with papers.</b> For interest, royalty, technical fees, dividends and capital assets, the payee can give contact "
                "details, an address abroad, a tax residency certificate and a foreign tax number instead.",
                "<b>A non-resident buyer.</b> Higher TCS does not apply if the buyer has no permanent establishment in India.",
                "<b>House rent paid by an individual.</b> The higher rate applies, but the TDS cannot be more than the last month’s rent.",
            ])),
            ("Mistakes to avoid", ui.bullets([
                "<b>Accepting Form 121 without a PAN.</b> The declaration is invalid, so the higher rate applies.",
                "<b>Waiting for a lower TDS certificate.</b> None is granted on an application without a valid PAN.",
                "<b>Checking the PAN only once.</b> A PAN can become inoperative later. Check before a large payment.",
            ])),
            ("Questions", ui.faq([
                ("Does the payee lose the extra tax?", "Not necessarily. It is still tax paid for them. But without a PAN in your statement it does not show "
                 "against their name, so they may be unable to claim it. Ask a chartered accountant if your statement can be corrected once the PAN arrives."),
                ("Can the vendor give Aadhaar instead?", "The section asks for a valid PAN. Aadhaar can stand in for a PAN in some cases, so check that "
                 "the portal accepts it for your statement before you use the normal rate."),
                ("I already paid at the normal rate. What now?", "Enter the tax you cut to see the shortfall. You may have to deposit the rest with interest."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department.",
        sources=[ACT, FA, RULES], verified=VERIFIED,
    )]
