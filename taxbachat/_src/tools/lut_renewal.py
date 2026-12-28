"""LUT renewal checker: does the exporter need a fresh letter of undertaking before the next export bill? (round 113 I9, English only).
Script: static/t/lut-renewal.js. Tests: tests/lut_renewal.json. CSS prefix: lr-.

Read on 28 December 2026:
  CGST Rules, CBIC copy as on 24 September 2021 (cbic-gst.gov.in), rule 96A(1): "shall furnish, prior to export, a bond or a Letter of Undertaking in FORM GST
    RFD-11"; (a) goods "fifteen days after the expiry of three months ... or such further period as may be allowed by the Commissioner, from the date of issue of the
    invoice"; (3) and (4) facility withdrawn if the tax is not paid, restored on payment; (6) the same for supplies to an SEZ.
  96A(1)(b), services, was replaced from 10 July 2024 (Notification 12/2024). Read in the state twin, Maharashtra GST Rules (India Code handle 570520, p. 223):
    "fifteen days after the expiry of one year, or the period as allowed under the Foreign Exchange Management Act, 1999 ... whichever is later".
  Notification 37/2017-Central Tax (handle 501544): "for a financial year"; not for those "prosecuted ... where the amount of tax evaded exceeds two hundred and fifty lakh rupees".
  Circular 8/8/2017-GST (handle 497013) 2(b): "valid for the whole financial year in which it is tendered".
  Circular 40/14/2018-GST: "deemed to be accepted as soon as an acknowledgement ... bearing the Application Reference Number (ARN), is generated online"; no papers to submit.
  Circular 125/44/2019-GST para 44: "The delay in furnishing of LUT in such cases may be condoned and the facility for export under LUT may be allowed on ex post facto
    basis taking into account the facts and circumstances of each case"; para 45, goods exported late: tax first "should not be insisted upon".
  Interest at 18%: Notification 13/2017, as read for tools/gst_late.py.
NOT read: Notification 12/2024 itself, the CGST Rules after 2021 as a Central copy, whether para 44 was changed later, when the portal opens the form for the new year,
whether the portal takes a form for a year that has ended, the FEMA period in force."""
import config as C
from tools.gst_late import N13
from tools.gst_year_end import LUT, MH

SLUG = "gst-lut-renewal-checker"
VERIFIED = "2026-12-28"
Y = int(C.TAX_YEAR[:4])
RULE = dict(y=Y, goodsM=3, servM=12, grace=15, interest=18)      # rule 96A(1); Notification 13/2017


def fy(y):
    return f"{y}-{(y + 1) % 100:02d}"


SRC = [
    ("CGST Rules, 2017 (CBIC copy as on 24 September 2021), rule 96A", "https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf"),
    MH, LUT,
    ("Notification 37/2017-Central Tax (India Code): who can use a letter of undertaking", "https://indiacode.gov.in/handle/123456789/501544"),
    ("CBIC Circular 40/14/2018-GST: accepted once the ARN is given", "https://cbic-gst.gov.in/pdf/circularno-40-cgst.pdf"),
    ("CBIC Circular 125/44/2019-GST, paragraphs 44 and 45: late filing", "https://cbic-gst.gov.in/pdf/circular-cgst-125.pdf"),
    N13,
]
CSS = ".lr-l{margin:6px 0 0;padding-inline-start:20px}.lr-l li{margin:4px 0}"


def tools(ui):
    fs, fld, sel, seg, date = ui.fs, ui.fld, ui.sel, ui.seg, ui.date
    a, b = fy(Y), fy(Y + 1)
    form = (fs("Your next export bill",
               date("nxt", "Date of the bill", "Already sent bills without a LUT? Give the first one’s date")
               + sel("cov", "Which year’s LUT have you filed?", [("cy", f"Only {a}"), ("both", f"{a} and {b}"), ("ny", f"Only {b}"), ("none", "None, or only an older year")],
                     "The year is printed on the form you filed")
               + seg("reg", "Are you registered for GST?", [("yes", "Yes"), ("no", "No")]))
            + ui.opt("What it could cost to miss it",
                     fld("val", "Export bills not covered by a LUT", "In rupees, all together", "5,00,000")
                     + fld("rate", "IGST rate on them", "In %. Many services are at 18", "18", dec=True, val="18"))
            + ui.opt("Check an export bill still unpaid or not shipped",
                     sel("kind", "What did you export?", [("s", "A service"), ("g", "Goods")])
                     + date("inv", "Date of that bill"))
            + ui.opt("A rare case",
                     ui.chk("pros", "I have been prosecuted for evading more than ₹2.5 crore of tax", "Under GST or an older tax law")))
    return [dict(
        slug=SLUG, group="business", order=56, who=["biz"],
        name="GST LUT renewal checker",
        title=f"LUT renewal for {b}: do you need a new one?",
        blurb="Export services or goods without paying GST first? See if you need a new letter of undertaking, by when, and what missing it could cost.",
        desc=f"LUT renewal for {b}: enter your next export bill’s date to see if you need a new letter of undertaking, by when, and what missing it could cost.",
        keywords=[f"lut renewal {b}", "lut renewal", "gst lut last date", "letter of undertaking gst", "rfd-11", "gst rfd 11 filing", "lut for freelancers", "export without lut", "forgot to file lut",
                  "lut validity", "lut expired", "lut kab renew kare"],
        h1=f"LUT renewal for {b}: do you need a new one?",
        lede="A letter of undertaking (LUT) lets you bill foreign clients without paying GST first. It lasts one financial year, April to March. "
             "Give the date of your next export bill to see if you are covered.",
        form=form, script="t/lut-renewal.js", scripts=("t/eq-common.js",), css=CSS, data=RULE, layout="stack",
        example={"nxt": f"{Y + 1}-04-10", "cov": "cy", "reg": "yes", "val": "500000", "rate": "18"},
        empty="Enter the date of your next export bill.", out_title="Do you need a new LUT?",
        next=[("gst-export-checker", "Does your sale count as an export?"),
              ("gst-year-end-checklist", "Everything else to do in GST before 1 April", "en"),
              ("freelancer-invoice-maker", "Make the export bill", "en"),
              ("gst-late-fee-interest-calculator", "Paid GST late? See the late fee and interest", "en"),
              ("freelancer-tax-set-aside", "Keep part of each fee aside for tax", "en")],
        assume="We take it that your sale is a real export and that the form you filed was for the year you picked. The cost is a guide: it takes the whole tax in cash, with no credit used.",
        small="Information, not advice. Not connected with the GST portal or CBIC.",
        sections=[
            ("A worked example", f"<p>Meera designs websites for a client in Canada. Her LUT is for {a}. Her next bill of ₹5,00,000 goes out on 10 April {Y + 1}.</p>"
             f"<p>The old LUT ends on 31 March {Y + 1}, so she needs one for {b} before 10 April. Without it she may have to pay 18% IGST first: <b>₹90,000</b>. She can usually claim it back, but the money is stuck till then.</p>"),
            ("How to file it", ui.steps([
                ("1. Sign in to the GST portal", "Type gst.gov.in yourself. The form is GST RFD-11, the letter of undertaking."),
                ("2. Pick the right year", f"For bills from 1 April {Y + 1}, choose {b}."),
                ("3. Submit and keep the number", "It counts as accepted once you get the acknowledgement with its reference number (ARN). You need not take papers to the office."),
            ])),
            ("What to keep", ui.bullets(["The LUT and its ARN for each year.", "Each export bill, marked as sent under a LUT without paying IGST.",
                                         "Bank proof of each foreign payment. For goods, the shipping bill too.", "The contract or emails that show the client is abroad."])),
            ("If you forgot", "<p>File it as soon as you see the gap. A 2019 CBIC circular says a real export should not lose its benefit over this. The officer may accept a late LUT for bills already sent, "
             "after looking at the facts. It is not automatic. If it is refused, you may have to pay IGST with interest and then claim the refund.</p>"),
            ("A LUT is a promise with a time limit", ui.bullets([
                "<b>Services.</b> The money should come within one year of the bill, or the time allowed under foreign exchange law if that is longer. After that you have 15 days to pay the tax with interest.",
                "<b>Goods.</b> They should leave India within three months of the bill. After that, again 15 days. The officer can give more time.",
                "Miss both and you can lose the right to use a LUT until you pay."])),
            ("Questions", ui.faq([
                ("Does the LUT renew by itself?", "No. You file a new one for each financial year."),
                (f"When can I file for {b}?", "We could not confirm the day the portal opens the form. Start looking in March."),
                ("Is there a last date?", "The rule says before you export. So the real limit is your first export bill of the new year. 31 March is just the safe day."),
                ("I sell to a unit in a Special Economic Zone (SEZ). Does this apply?", "Yes. The same rule covers those sales."),
                ("I am not registered for GST. Do I need a LUT?", f"No. It is only for registered people. Check whether you must register with the {ui.tool('gst-registration-checker', 'GST registration checker')}."),
                ("Is anything I type sent?", "No. It stays in this browser until you press Start again."),
            ])),
        ],
        sources=SRC, verified=VERIFIED,
    )]
