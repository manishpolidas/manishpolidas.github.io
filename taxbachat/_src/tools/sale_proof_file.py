"""Future sale proof file: just bought a flat, land, gold or unlisted shares? Record the cost, the payment trail and
the papers now, so the sale years later has its proof. Out: a cost record, the date it turns long-term, a stamp duty
value check, a missing-proof list, a printable file and a JSON file to download and load again later. English only
(round 67). Script: static/t/sale-proof.js (with t/cii.js and t/prop-lib.js for dates). Tests:
tests/sale_proof_file.json. CSS prefix: spf-. Nothing is worked out as tax: the property capital gains calculator does
that at sale time. Saved figures stay in this browser (localStorage, "Clear" button) and in the JSON the person keeps.

Read on 2026-12-26 in the Gazette text of the Income-tax Act, 2025 (egazette 265620, local copy):
  - section 72(1) (page 117): capital gains are computed "by deducting from the full value of the consideration ...
    (a) expenditure incurred wholly and exclusively in connection with such transfer; and (b) the cost of acquisition of
    the asset and the cost of any improvement thereto." The Act does not list what makes up the cost of acquisition;
    adding stamp duty, registration, brokerage and legal fees is the usual reading, hedged on the page.
  - section 2(101) (page 20): long-term after more than 24 months (holding periods reused from
    tools/inherited_asset_cost.py ASSETS).
  - section 92(2)(m)(ii)(B) (page 139): immovable property bought "for a consideration, the stamp duty value of such
    property that exceeds such consideration, if this excess amount is more than the higher of the following amounts:--
    (I) ₹ 50000; or (II) 10% of the consideration" is income of the buyer. 92(4)(a) (page 140): if the agreement and
    registration dates differ, "the stamp duty value on the date of agreement shall apply, provided the consideration,
    in whole or in part, has been paid in specified banking or online mode as defined in section 66(32) on or before the
    date of agreement".
  - section 73(1) Table Sl. No. 17 (page 121): property taxed under 92(2)(m) costs "The value taken into account under
    section 92(2)(m)" (reused from tools/inherited_asset_cost.py; whether that is the stamp duty value or the excess is
    not spelt out, hedged).
  - sections 185 and 186: cash limits, reused from tools/cash_rules.py LAW.
  - Finance Act, 2026 (egazette 271439): its amendments to the 2025 Act do not touch sections 72, 73, 92 or 2(101)
    (checked against the list of amended sections in the local copy; hedged as "as read on").
Not from the Act or Rules: the list of papers to keep is the usual one, said so on the page.
"""
from tools import cash_rules
from tools import inherited_asset_cost as IAC

VERIFIED = "2026-12-26"
SLUG = "future-sale-proof-file"
ACT = ("Income-tax Act, 2025: section 72(1), Gazette page 117; 2(101), page 20; 73(1) Table Sl. No. 17, page 121; "
       "92(2)(m)(ii)(B), page 139, and 92(4)(a), page 140", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")

LT = {a[0]: a[2] for a in IAC.ASSETS}
ASSETS = [("land", "A flat, house or land"), ("gold", "Gold, silver or jewellery"), ("unl", "Unlisted shares"),
          ("art", "A painting, sculpture or other work of art")]
# Section 92(2)(m)(ii)(B): the excess over the price is income only if more than the higher of these two.
SDV_GAP = dict(floor=50000, pct=10)

# key, label, asset keys it applies to
DOCS = [
    ("deed", "Registered sale deed (or conveyance deed)", "land"),
    ("agr", "Agreement for sale or allotment letter, with its date", "land"),
    ("sdr", "Stamp duty and registration receipts", "land"),
    ("sdv", "The stamp duty value (circle rate) on the agreement and registration dates", "land"),
    ("tds", "TDS challan and the certificate you gave the seller, if you deducted TDS", "land"),
    ("loan", "Loan sanction letter and the bank’s disbursement statement", "land"),
    ("pos", "Possession letter, and builder demand letters for a new flat", "land"),
    ("mut", "Society share certificate, khata or mutation in your name", "land"),
    ("inv", "Tax invoice with your name, PAN, weight, purity and hallmark (HUID)", "gold"),
    ("sh4", "Share transfer deed with stamp duty paid, or the allotment letter", "unl"),
    ("val", "Valuation report on the date you bought", "unl art"),
    ("reg", "Demat statement or share certificate, and the company’s register entry", "unl"),
    ("bill", "Bill or invoice from the seller, gallery or auction house", "art"),
    ("brk", "Broker’s or agent’s invoice for the commission", "land unl art"),
    ("bank", "Bank statements showing every payment", "land gold unl art"),
]

CSS = (".spf-k[hidden]{display:none!important}.spf-l{margin:8px 0 0;padding-inline-start:20px}.spf-l li{margin:4px 0}"
       ".spf-keep{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin:8px 0 0}.spf-imp{cursor:pointer}"
       ".spf-msg{margin:6px 0 0;font-size:14px}.spf-t th,.spf-t td{white-space:normal;text-align:start}")


def _k(keys, inner):
    return f'<div class="spf-k" data-k="{keys}">{inner}</div>'


def tools(ui):
    fs, fld, sel, date, chk, rep, opt, tool = ui.fs, ui.fld, ui.sel, ui.date, ui.chk, ui.rep, ui.opt, ui.tool
    form = (
        fs("What you bought",
           sel("asset", "What is it?", ASSETS, pick="land")
           + fld("what", "Short name for your file", "For example: Flat 402, Green Park. Stays in this browser and "
                 "your file; never in a link", "Flat 402", kind="text")
           + date("bdate", "Date you bought it", "The registration date, the invoice date or the share transfer date")
           + _k("land", date("agdate", "Date of the agreement for sale", "If it was signed before registration")))
        + fs("What it cost",
             fld("price", "Price paid", "The agreement value or the bill amount, with making charges for jewellery")
             + _k("land unl", fld("stamp", "Stamp duty and registration", "Including registration fee and e-stamping"))
             + fld("brok", "Brokerage or commission")
             + fld("legal", "Legal, valuation and other buying costs", "Lawyer, valuer, title search")
             + fld("gst", "GST paid", "On a flat under construction or a jewellery bill")
             + _k("land", fld("sdv", "Stamp duty value (circle rate value)", "From the registration papers. Used to "
                              "check section 92(2)(m)"))
             + _k("land", fld("sdva", "Stamp duty value on the agreement date", "Only if different; optional")))
        + rep("py", "How you paid",
              date("pdt_{i}", "Date") + fld("pamt_{i}", "Amount")
              + sel("pmode_{i}", "How", [("bank", "Bank transfer or cheque"), ("loan", "Loan paid by the bank"),
                                        ("card", "Card or UPI"), ("cash", "Cash")])
              + chk("pprf_{i}", "I have the proof", "Bank statement, receipt or loan statement"),
              label="Payment", add="Add a payment", most=40,
              note="Every payment to the seller or builder, including the token amount.")
        + fs("Papers you have", "".join(_k(k, chk("dc_" + d, lab)) for d, lab, k in DOCS),
             "Tick what you already hold. What is left becomes your missing-proof list.")
        + '<div class="spf-keep"><button type="button" class="btn ghost" id="spf-exp">Download my file (JSON)</button>'
          '<label class="lnk spf-imp">Load a saved file <input type="file" id="spf-file" accept=".json,application/json" hidden></label>'
          '<button type="button" class="lnk" id="spf-clr">Clear from this browser</button></div>'
          '<p id="spf-msg" class="spf-msg" role="status" aria-live="polite"></p>'
    )
    return [dict(
        slug=SLUG, group="invest", also=["family"], order=39, who=["inv", "home"],
        name="Future sale proof file",
        blurb="Just bought a flat, land, gold or unlisted shares? Record the cost and payments now and see which proofs "
              "are missing, for the day you sell.",
        keywords=["proof for capital gains", "cost of acquisition proof", "documents to keep after buying a flat",
                  "property purchase records", "gold purchase bill capital gains", "unlisted shares cost proof",
                  "stamp duty value", "92(2)(m)", "56(2)(x)", "section 72", "payment proof property",
                  "holding period", "capital gains documents"],
        h1="Future sale proof file: record your cost and proofs the day you buy",
        title="Just bought a flat, gold or shares? Build your sale proof file",
        desc="Future sale proof file: record the cost, payments and papers of a flat, land, gold or unlisted shares you "
             "just bought, and see the proofs missing.",
        lede="Years from now, when you sell, the tax depends on a cost you must prove. Record it today: the price, the "
             "buying costs, every payment and the papers you hold. You get a cost record, the date it turns long-term, "
             "a stamp duty value check, a list of missing proofs, and a file to print or download and load again later. "
             "Nothing you type leaves this browser.",
        form=form, script="t/sale-proof.js", scripts=["t/cii.js", "t/prop-lib.js"], css=CSS,
        data=dict(assets=[dict(id=i, label=t, lt=LT[i]) for i, t in ASSETS],
                  docs=[dict(k=d, label=lab, a=k.split()) for d, lab, k in DOCS],
                  gap=SDV_GAP, cash=cash_rules.LAW),
        example={"asset": "land", "bdate": "2026-11-20", "agdate": "2026-09-15", "price": "8500000", "stamp": "595000",
                 "brok": "85000", "sdv": "9000000", "pdt_1": "2026-09-15", "pamt_1": "850000", "pmode_1": "bank",
                 "pprf_1": "true", "pdt_2": "2026-11-20", "pamt_2": "7650000", "pmode_2": "loan"},
        empty="Pick what you bought and enter the price.",
        out_title="Your sale proof file",
        related=["long-term-holding-periods", "sell-within-10-percent-of-circle-rate", "home-loan-principal-and-stamp-duty"],
        next=[("property-capital-gains-calculator", "When you sell: the gain and tax on a property"),
              ("inherited-gifted-asset-cost-finder", "Got it by gift or inheritance instead? Find its cost", "en"),
              ("loan-interest-double-claim-checker", "Loan interest in the cost? What you already claimed can’t go in", "en"),  # round-79 loan-interest-double-claim-checker
              ("property-buyer-checklist", "Buying a property: TDS and other checks"),
              ("capital-gain-type-finder", "Is my gain short-term or long-term?")],
        assume="Information, not advice. The cost adds the price and the buying costs you enter (section 72(1)(b) of "
               "the Income-tax Act, 2025 allows the cost of acquisition; the Act does not list what goes into it, and "
               "counting stamp duty, registration, brokerage and legal fees is the usual reading). Holding periods from "
               "section 2(101); the stamp duty value check from section 92(2)(m)(ii)(B) and 92(4)(a). Law as read on "
               + VERIFIED + ". The list of papers is the usual one, not a list from the Act or Rules.",
        small="Information, not advice. Your saved figures stay in this browser until you press Clear; the JSON file "
              "holds what you typed, so keep it private.",
        sections=[
            ("Why record it now", ui.bullets([
                "The gain is the sale price less your cost (section 72). A cost you cannot prove may not be allowed.",
                "Builders close, brokers move and bank statements older than a few years are hard to get.",
                "Payments through a bank make the trail; a large cash payment is barred for the seller (sections 185 "
                f"and 186; see the {tool('cash-rules-checker', 'cash rules checker')}).",
                "Improvements you pay for later (an extension, not repairs) add to the cost: load your file and add them.",
            ])),
            ("Bought below the stamp duty value?", "<p>If the stamp duty value is more than what you paid, and the "
             "excess is more than the higher of ₹50,000 and 10% of the price, the excess is taxed as your income in "
             "the year you buy (section 92(2)(m)(ii)(B)). If the agreement was signed earlier and at least part was "
             "paid through a bank on or before that date, the value on the agreement date is used (section 92(4)(a)). "
             "Keep the circle rate on both dates.</p>"),
            ("Questions", ui.faq([
                ("Where is my file stored?", "In this browser only, until you press Clear. Download the JSON file to "
                 "keep it; load it here later to see it again or add to it. Nothing is uploaded."),
                ("Does the home-loan interest add to the cost?", "This page does not add it. Interest you claimed under "
                 "house property cannot count again; ask a tax adviser before adding any of it."),
                ("Which tax will I pay when I sell?", "That depends on the sale year’s rules: the "
                 f"{tool('property-capital-gains-calculator', 'property capital gains calculator')} works it out."),
            ])),
        ],
        sources=[ACT, IAC.FA, cash_rules.RULES], verified=VERIFIED,
    )]
