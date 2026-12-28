"""Freelancer invoice maker: your details and the client's, the items with the GST rate you pick, whether you are
registered for GST and the place of supply; a printable invoice with the GST split into CGST and SGST (same state) or
IGST (another state, or an export not under a letter of undertaking), the TDS the client is expected to cut, and a
tracker of invoices still unpaid. Kept only in this browser (the calculator autosave, with a Clear button).
English only (owner, 26 Dec 2026). Script: static/t/inv-maker.js. Tests: tests/invoice_maker.json. CSS prefix: im-.

Reused, not copied:
  - GST rates: tools/gst_basics.py RATES (the GST calculator's list), current rates only; the user picks one per item.
  - TDS: tools/tds_tcs.py _rows() (the TDS rate finder's rows): professional fees and technical services (section
    393(1) item 6(iii)), contractors (item 6(i)) and payments by an individual not under audit (item 6(ii)), with
    their rates, limits and modes. The single-payment ₹30,000 test for contractors is the rate finder's (tds-rates.js).
  - Income-tax Act, 2025, section 37(2)(g), Gazette page 64, local text read 2026-12-27: "amount payable by the assessee
    to a micro or small enterprise beyond the time limit specified in section 15 of the Micro, Small and Medium
    Enterprises Development Act, 2006" (the msme-payment-tracker's rule; no day count is typed here).
Not confirmed, hedged on the page: the list of what a GST tax invoice must show (rule 46 of the CGST Rules, 2017, not
read for this page); the place of supply for services (IGST Act sections 12 and 13: taken here as the client's state, the
usual case for a registered client); that TDS is worked on the fee before GST when GST is shown separately; whether a
supply abroad meets the export conditions.
"""
from tools import tds_tcs
from tools.gst_basics import RATES, S_RATES, S_PORTAL

VERIFIED = "2026-12-27"
SLUG = "freelancer-invoice-maker"

TDS_IDS = ["prof", "tech", "contr-i", "194m"]
TDS_LABEL = {"prof": "Professional fees (section 393(1) item 6(iii))",
             "tech": "Technical services or film royalty (section 393(1) item 6(iii))",
             "contr-i": "Contract work, you are an individual (section 393(1) item 6(i))",
             "194m": "Paid by an individual or HUF not under audit (section 393(1) item 6(ii))"}
ACT = ("Income-tax Act, 2025: section 37(2)(g), Gazette page 64; section 393(1) Table items 6(i) to 6(iii) as on the "
       "TDS rate finder (e-Gazette)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")

CSS = (".im-doc{border:1px solid var(--rule);border-radius:var(--r);padding:14px 16px}.im-doc h3{margin:0 0 8px}"
       ".im-pp{display:flex;gap:16px;flex-wrap:wrap}.im-pp>div{flex:1 1 220px}.im-pp p{margin:2px 0;white-space:pre-line}"
       ".im-doc table{width:100%;border-collapse:collapse;margin:10px 0}"
       ".im-doc th,.im-doc td{text-align:start;padding:5px 8px;border-block-end:1px solid var(--hair)}"
       ".im-doc td.im-n,.im-doc th.im-n{text-align:end}.im-l{margin:6px 0;padding-inline-start:22px}.im-l li{margin:5px 0}"
       ".im-clr{margin:4px 0 0}@media print{.im-doc{border:0;padding:0}.im-doc tr{break-inside:avoid}}")


def tools(ui):
    fs, seg, sel, fld, rep, chk, opt = ui.fs, ui.seg, ui.sel, ui.fld, ui.rep, ui.chk, ui.opt
    tool = ui.tool
    st = sorted(ui.C.STATES.items(), key=lambda x: x[1])
    rates = [r for r in RATES if "before" not in r[1]]
    rows = {r["id"]: r for r in tds_tcs._rows()}
    tds = {k: dict(rate=rows[k]["rate"], thr=rows[k]["thr"], mode=rows[k]["mode"], rt=rows[k]["rt"], tt=rows[k]["tt"],
                   sec=rows[k]["n25"], old=rows[k]["old"]) for k in TDS_IDS}
    item = (fld("ds_{i}", "Description", "What you did", "Website design, May 2026", kind="text")
            + fld("am_{i}", "Amount", "Before GST", "60,000", dec=True)
            + sel("rt_{i}", "GST rate", rates, "Ignored if you are not registered", pick="18"))
    pend = (fld("pn_{i}", "Invoice number", "", "INV-007", kind="text")
            + fld("pc_{i}", "Client", "", "Client name", kind="text")
            + ui.date("pd_{i}", "Invoice date")
            + fld("pa_{i}", "Amount you expect", "Invoice total less the client's TDS", "54,000")
            + fld("pr_{i}", "Received so far", "", "0"))
    form = ('<div class="im">'
            + fs("You",
                 fld("me", "Your name or business name", "", "Asha Rao Design", kind="text")
                 + fld("myadd", "Your address", "", "12 MG Road, Bengaluru", kind="text")
                 + fld("mypan", "Your PAN", "Shown so the client can deduct TDS at the normal rate", "", kind="text")
                 + seg("reg", "Registered for GST?", [("n", "No"), ("y", "Yes, I have a GSTIN")])
                 + fld("mygst", "Your GSTIN", "If registered", "", kind="text")
                 + sel("mys", "Your state or union territory", [("", "Pick your state")] + st))
            + fs("Client",
                 fld("cl", "Client name", "", "Acme Pvt Ltd", kind="text")
                 + fld("cladd", "Client address", "", "4 Park Street, Kolkata", kind="text")
                 + fld("clgst", "Client GSTIN", "If the client is registered", "", kind="text")
                 + sel("pos", "Place of supply", [("", "Pick the client's state"), ("ab", "Outside India (export)")] + st,
                       "Usually the client's state for a registered client")
                 + seg("lut", "Export: letter of undertaking (LUT)?", [("y", "Yes, no IGST"), ("n", "No, charge IGST")],
                       "Only for a client outside India")
                 + sel("tds", "TDS the client will cut", [("none", "None (client abroad, or does not deduct)")]
                       + [(k, TDS_LABEL[k]) for k in TDS_IDS], pick="prof")
                 + fld("prior", "Already billed to this client this tax year", "Before GST, for the TDS limit", "0"))
            + fs("Invoice",
                 fld("no", "Invoice number", "One series, no gaps", "INV-008", kind="text")
                 + ui.date("idt", "Invoice date")
                 + fld("due", "Payment due in (days)", "", "15"))
            + rep("it", "Items", item, label="Item", add="Add an item", least=1, most=20)
            + opt("Unpaid invoices tracker",
                  rep("up", "Invoices waiting for payment", pend, label="Invoice", add="Add an unpaid invoice", least=1,
                      most=40, note="Saved in this browser only. Clear a row when the money arrives.")
                  + chk("udyam", "I am registered as a micro or small enterprise (Udyam)",
                        "Shows the note on when a business client must pay")
                  + ui.date("asof", "Count days up to", "Blank: today"))
            + '<p class="im-clr"><button type="button" class="lnk" id="im-clear">Clear everything saved on this page</button> '
              '<span id="im-msg" class="small" role="status" aria-live="polite"></span></p></div>')
    return [dict(
        slug=SLUG,
        group="business", also=["money"], order=45, who=["biz"],
        name="Freelancer invoice maker",
        blurb="Make a printable invoice with the GST split into CGST and SGST or IGST, the TDS your client will cut, "
              "and a tracker of invoices still unpaid.",
        keywords=["freelancer invoice", "invoice maker", "gst invoice format", "cgst sgst igst invoice", "invoice with tds",
                  "consultant invoice", "export invoice lut", "unpaid invoices", "invoice generator india", "bill of supply"],
        h1="Freelancer invoice maker with GST and TDS",
        title=f"Freelancer invoice maker: GST split, TDS and unpaid tracker, FY {ui.TAX_YEAR}",
        desc=f"Freelancer invoice maker for FY {ui.TAX_YEAR}: printable invoice, CGST and SGST or IGST at your rate, the "
             "client's expected TDS and an unpaid tracker.",
        lede="Fill in your details, the client's and what you did. You get an invoice to print or save as PDF, the GST "
             "split by place of supply, the TDS the client is likely to cut and what will reach your account, plus a "
             "list of invoices still unpaid. Nothing leaves this browser.",
        form=form,
        script="t/inv-maker.js", css=CSS, layout="stack",
        data=dict(tds=tds, states=dict(ui.C.STATES), fy=ui.TAX_YEAR),
        example={"me": "Asha Rao Design", "reg": "y", "mys": "KA", "cl": "Acme Pvt Ltd", "pos": "WB", "tds": "prof",
                 "no": "INV-008", "idt": "2026-06-01", "due": "15", "ds_1": "Website design", "am_1": "60000", "rt_1": "18"},
        empty="Enter an item and its amount to make the invoice.",
        out_title="Your invoice",
        next=[("freelancer-tax-set-aside", "Log the fee and see what to set aside", "en"),
              ("msme-payment-tracker", "MSME payment tracker"),
              ("udyam-msme-category-checker", "Are you a micro or small enterprise?", "en"),  # round-87 udyam-msme-category-checker
              ("tds-rate-finder", "TDS rate finder"),
              ("gst-calculator", "GST calculator")],
        assume="Information, not advice. GST is at the rate you pick, split into CGST and SGST when your state and the "
               "place of supply are the same, else IGST. TDS is worked on the amount before GST, at the TDS rate "
               "finder's rate and limit, assuming you gave the client a valid PAN. Amounts are rounded to the paisa.",
        small="Information, not advice. Check the format with your accountant before you rely on it for GST.",
        sections=[
            ("What the invoice shows", ui.bullets([
                "Your name, address, PAN and GSTIN, and the client's name, address and GSTIN.",
                "An invoice number and date, the place of supply, each item with its amount, rate and tax, and the total.",
                "Not registered for GST? The invoice charges no GST. A business that is not registered cannot collect it.",
                "We have not read rule 46 of the CGST Rules, 2017 (what a tax invoice must contain) for this page. It may "
                "ask for more, such as a code for the service (SAC) and a signature: check it with your accountant.",
            ])),
            ("CGST and SGST, or IGST", "<p>When your state and the place of supply are the same, the GST is split half "
             "and half into CGST and SGST. When they differ, it is all IGST. For services the place of supply is usually "
             "where a registered client is (IGST Act, 2017, sections 12 and 13; we have not confirmed every case). For a "
             "client outside India, an export under a letter of undertaking is charged no GST if it meets the export "
             f"conditions; see the {tool('gst-calculator', 'GST calculator')}.</p>"),
            ("The TDS your client cuts", "<p>A business client paying professional fees deducts TDS once its payments to "
             "you pass the year's limit, under section 393(1) of the Income-tax Act, 2025. The rates and limits here are "
             f"the {tool('tds-rate-finder', 'TDS rate finder')}'s. TDS is usually worked on the fee before GST when GST "
             "is shown separately; we have not confirmed this for the 2025 Act. The TDS is not lost: it shows in your "
             "AIS and Form 26AS and counts against your tax. Keep aside the rest with the "
             f"{tool('freelancer-tax-set-aside', 'set-aside ledger')}.</p>"),
            ("Unpaid invoices", "<p>The tracker lists what each client still owes and how many days it is past due. If "
             "you are a micro or small enterprise, a business client that pays you later than the time limit in section "
             "15 of the MSMED Act, 2006 cannot deduct the amount until the year it pays (section 37(2)(g) of the "
             f"Income-tax Act, 2025). The {tool('msme-payment-tracker', 'MSME payment tracker')} has the details.</p>"),
            ("Questions", ui.faq([
                ("Is anything I type sent anywhere?", "No. It is saved in this browser only. “Clear everything saved on "
                 "this page” or “Start again” deletes it. A version you saved by name stays in My TaxBachat until you delete it there. Print or save the invoice as PDF to keep a copy."),
                ("Is this an official format?", "No. It is a plain invoice from what you enter. The Income Tax Department "
                 "and the GST portal do not issue this page."),
            ])),
        ],
        sources=[ACT, S_RATES, S_PORTAL],
        verified=VERIFIED,
    )]
