"""E-commerce seller TDS reconciler (round 71, English only). A marketplace seller enters, month by month, the gross
sales through one operator, the returns and the TDS shown in Form 26AS or the AIS; see the TDS expected under section
393(1) Table Sl. No. 8(v) (old 194-O), the threshold test for an individual or HUF, the no-PAN rate, and a table of
mismatches with a CSV.
Script: static/t/ecom-tds-recon.js (TB.calc["ecommerce-seller-tds-reconciler"]). Tests: tests/ecom_tds_recon.json.
CSS prefix: ec-. Rate, threshold and no-PAN rate are the "ecom" row of tools/tds_tcs.py (imported, not copied).

Read on 2026-12-27 from the Gazette text of the Income-tax Act, 2025 (Gazette of India, 21 August 2025), local copy:
  - section 393(1), Table Sl. No. 8(v), Gazette page 403: "Any sum on account of sale of goods or provision of services
    by an e-commerce participant, facilitated by an e-commerce operator through its digital or electronic facility or
    platform", by "Any e-commerce operator", "Rate: 0.1% of gross amount of such sale or services or both", "Threshold
    limit: Nil". Note 3, pages 403 to 404: (b) a payment by the buyer directly to the participant is deemed paid by the
    operator and "included in the gross amount"; (c) the operator is the person responsible; (d) no second deduction
    under another item.
  - section 393(4), Table Sl. No. 11, Gazette page 414: no deduction where the participant is "(a) an individual or a
    Hindu undivided family; and (b) the gross amount of the sales or services or both during the tax year does not
    exceed ₹ 500000; and (c) the e-commerce participant has furnished the Permanent Account Number or Aadhaar number".
  - section 397(2)(b)(i)(C), Gazette page 420 (old 206AA): without a PAN, "the rate of 5% where tax is required to be
    deducted under section 393(1) [Table: Sl. No. 8(ii) or 8(v)]".
Finance Act, 2026 (fa26/fact.html, searched): section 84 amends section 393 (sub-sections (1) Note 3 to Sl. No. 3,
(4) Sl. No. 7, (6) and (7)), not Sl. No. 8(v) or (4) Sl. No. 11; no surcharge on TDS from a resident.
Not in the Act text, so hedged on the page: whether returns, cancellations, discounts and GST come off the gross
amount (operators follow CBDT guidance not read here, so the page shows the TDS on the gross and on the gross less
returns, and treats anything in between as a match); when an operator starts deducting once a seller crosses ₹5 lakh
mid-year (the page expects TDS on the whole year's sales once the year passes it); that the AIS shows TDS by the month
it was deducted."""
from tools.tds_tcs import _rows

VERIFIED = "2026-12-27"
SLUG = "ecommerce-seller-tds-reconciler"
_E = next(x for x in _rows() if x["id"] == "ecom")
DATA = {"rate": _E["rate"], "thr": _E["thr"], "np": _E["np"]}
ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 393(1) Table Sl. No. 8(v) and Note 3, "
       "e-commerce operators (Gazette pages 403 to 404); section 393(4) Table Sl. No. 11, no deduction up to ₹5 lakh "
       "(page 414); section 397(2)(b), no PAN (page 420)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
PORTAL = ("e-Filing portal: Annual Information Statement (AIS) help, where TDS deducted on your sales is shown",
          "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/ais-annual-information-statement")

CSS = ".ec-n{margin:6px 0 0;padding-inline-start:20px}.ec-w .seg button{white-space:normal;height:auto;min-height:40px}"


def tools(ui):
    fld, seg = ui.fld, ui.seg
    form = ('<div class="ec-w">'
            + ui.fs("You, the seller",
                    seg("who", "You sell as", [("ind", "An individual or HUF"), ("oth", "A company, firm or LLP")])
                    + seg("pan", "Have you given the marketplace your PAN or Aadhaar?", [("y", "Yes"), ("n", "No")],
                          "Without either, the rate is 5%"))
            + ui.rep("m", "Month by month, for one marketplace",
                     fld("mon_{i}", "Month", "For example April 2026", "April 2026", kind="text")
                     + fld("gs_{i}", "Gross sales", "What buyers paid through this marketplace that month")
                     + fld("rt_{i}", "Returns and cancellations", "Sales reversed that month. Blank if none")
                     + fld("td_{i}", "TDS shown", "In Form 26AS or the AIS against this marketplace for the month"),
                     label="Month", add="Add another month", least=1, most=12,
                     note="Use the marketplace's monthly settlement report for sales and returns.")
            + "</div>")
    t = dict(
        slug=SLUG, group="business", also=["filing"], order=58, who=["biz"],
        name="E-commerce seller TDS reconciler",
        title="E-commerce seller TDS check: expected 0.1% TDS vs your AIS",
        blurb="Sell on a marketplace? Match the 0.1% TDS it should deduct on your sales against what your AIS shows, "
              "month by month, and download the mismatches.",
        desc="Marketplace seller? Check the 0.1% e-commerce TDS (old 194-O) on your monthly sales against Form 26AS or "
             "the AIS, with the ₹5 lakh test and a CSV.",
        keywords=["194o tds", "194-o reconciliation", "e-commerce tds", "amazon seller tds", "flipkart seller tds",
                  "meesho tds", "marketplace tds mismatch", "393(1) 8(v)", "0.1% tds e-commerce", "26as seller tds"],
        h1="E-commerce seller TDS reconciler",
        lede="A marketplace deducts 0.1% of your gross sales as TDS and reports it against your PAN. Enter each month's "
             "sales, returns and the TDS your Form 26AS or AIS shows. See what should have been deducted and where the "
             "two differ.",
        form=form, script="t/ecom-tds-recon.js", css=CSS, layout="stack", data=DATA,
        example={"who": "ind", "pan": "y", "mon_1": "April 2026", "gs_1": "300000", "rt_1": "20000", "td_1": "280",
                 "mon_2": "May 2026", "gs_2": "350000", "rt_2": "0", "td_2": "200"},
        empty="Enter each month's gross sales and the TDS shown to see the match.",
        out_title="Your TDS match",
        assume="One marketplace at a time: the ₹5 lakh test is per operator. TDS between the figure on gross sales and "
               "on sales less returns counts as a match. GST is left to how you enter the sales.",
        small="Information, not advice. This page does not cover GST TCS by marketplaces, which is a separate GST matter.",
        sections=[
            ("How the TDS works", ui.steps([
                ("Who deducts", "The marketplace (the e-commerce operator), under section 393(1) Table Sl. No. 8(v) of "
                 "the Income-tax Act, 2025 (old 194-O), even when the buyer pays you directly."),
                ("How much", "0.1% of the gross amount of your sales or services through it, from the first rupee for a "
                 "company or firm."),
                ("Individuals and HUFs", "No TDS if your gross sales through that marketplace in the tax year stay "
                 "within ₹5 lakh and you have given it your PAN or Aadhaar (section 393(4) Table Sl. No. 11)."),
                ("No PAN", "Without a PAN or Aadhaar the rate is 5% (section 397(2), old 206AA)."),
            ])),
            ("When the figures differ", ui.bullets([
                "Less TDS shown than expected: the marketplace may not have filed or may have used another PAN. Ask it "
                "for its TDS certificate and the statement it filed.",
                "More shown than expected: check whether returns were left in, or the marketplace deducted before you "
                "crossed ₹5 lakh because it could not tell you would stay within it.",
                "Claim the TDS actually shown in your return; any excess over your tax comes back as a refund.",
            ])),
            ("Questions", ui.faq([
                ("Is the TDS on sales before or after returns?", "The Act says gross amount. Many marketplaces deduct on "
                 "the amount after returns and cancellations; this page shows both and accepts anything in between."),
                ("Does GST count in the gross?", "Not settled on this page. Enter sales the way your marketplace's report "
                 "shows them, and compare like with like."),
                ("I sell on two marketplaces.", "Check each separately. The ₹5 lakh limit is the sales through one "
                 "marketplace."),
            ])),
        ],
        related=["check-ais-and-form-26as", "claim-a-tds-refund"],
        next=[("ais-matcher", "Match the rest of your AIS"),
              ("missing-tds-chaser", "TDS cut but missing from the AIS? Chase it", "en"),
              ("tds-rate-finder", "TDS rates on other payments"),
              ("tds-certificate-tracker", "Track your Form No. 131 certificates", "en"),  # round-72 tds-certificate-tracker
              ("shop-price-margin-calculator", "Set a price that leaves a profit after fees", "en")],  # round-84 shop-price-margin-calculator
        sources=[ACT, PORTAL], verified=VERIFIED,
    )
    return [t]
