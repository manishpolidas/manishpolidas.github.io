"""TDS that a family deducts on large payments to one contractor, professional or broker: tds-on-large-payments-by-individuals
(section 393(1) Table item 6(ii) of the Income-tax Act, 2025; old 194M). Script: static/t/tdsp-large.js, with the shared
static/t/tdsp-common.js (Form 141 due date, CSV). The rate, the limit and the no-PAN rate are the TDS rate finder's "194m" row
(tools/tds_tcs.py), passed to the page in `data`, so the two pages cannot drift apart. See _src/TOOLS.md.

Read on 25 Dec 2026 in the local Gazette text of the Act, the Income-tax Rules, 2026 and the Finance Act, 2026:
  - section 393(1)(a), Gazette page 398: TDS "on the entire amount of such income or sum, where the amount or aggregate of
    amounts exceeds the threshold limit specified in column D"; (c): at credit or payment, whichever is earlier.
  - Table item 6(ii), Gazette pages 401 to 402: "Any sum–– (a) for carrying out any work (including supply of labour for carrying
    out any work) in pursuance of a contract; or (b) by way of fees for professional services; or (c) by way of commission [not
    being insurance commission ...] or brokerage", payer "Any person, being an individual or Hindu undivided family [other than
    those required to deduct income-tax as per Sl. No. 6(i) and (iii) or Sl. No. 1(ii)]", "Rate: 2%", "Threshold limit: Fifty
    lakh rupees."
  - section 397(1)(c)(i), Gazette page 420: no TAN for a person deducting under Sl. No. 2(i), 3(i) and 6(ii); Finance Act, 2026,
    section 87, substitutes clause (c) from 1 October 2026 and keeps 6(ii) in it ("in respect of a transaction").
  - section 397(2)(b)(i), Gazette page 420: no PAN, the higher of the Act's rate, the rates in force or "20% in any other case".
    The cap at the last month's rent, 397(2)(e) on page 421, is for rent (Sl. No. 2(i)) only.
  - section 402(37), Gazette page 430: "specified person" (turnover above one crore rupees from business or fifty lakh rupees
    from profession in the preceding tax year); 402(11)(l), page 427: the same test for "designated person".
  - section 393(4) Table items 8(b) and 9, Gazette page 413: items 6(i) and 6(iii) do not apply to sums paid by an individual or
    HUF exclusively for personal purposes.
  - section 402(28), page 429 ("professional services", including architectural and interior decoration); 402(47), page 431
    ("work"); Finance Act, 2026, section 90(b), adds "(f) supply of manpower to a person to work under his supervision, control
    or direction".
  - Rules 2026, rule 218(3)(c) and 218(5)(c): pay "within a period of thirty days from the end of the month in which the
    deduction is made", with the challan-cum-statement in Form No. 141; rule 215(1) Table Sl. 3: certificate in Form No. 132
    "Within fifteen days from the due date for furnishing challan cum statement in Form No. 141"."""

import tools.tds_tcs as tds
from tools.tds_payer import F141_FAQ, F141_UM

VERIFIED = "2026-12-25"
SLUG = "tds-on-large-payments-by-individuals"

ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 393(1)(a) and Table item 6(ii) (old 194M), Gazette "
       "pages 398 and 401 to 402; section 393(4) Table items 8 and 9, page 413; section 397(1)(c) and (2)(b), page 420; "
       "section 402(28), (37) and (47), pages 429 to 431",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA26 = ("Finance Act, 2026 (Gazette): section 87 (section 397(1)(c), no TAN for item 6(ii), from 1 October 2026) and "
        "section 90(b) (supply of manpower added to “work” in section 402(47))",
        "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
RULES = ("Income-tax Rules, 2026 (Notification No. 22/2026, G.S.R. 198(E), 20 March 2026): rule 218(3) and (5), Form No. 141 "
         "within thirty days from the end of the month of deduction; rule 215(1), Form No. 132",
         "https://www.incometaxindia.gov.in/w/notification-no.-22/2026-f.-no.-370142/41/2025-tpl-/-g.s.r.-198-e-")

CSS = ".fld select{max-width:100%;min-width:0}"
SMALL = ("A guide, not advice: check the rules and with a chartered accountant before you deduct. Your numbers stay in this browser.")


def _row():
    """The TDS rate finder's row for 393(1) item 6(ii): one source for the rate, the limit and the no-PAN rate."""
    for x in tds._rows():
        if x["id"] == "194m":
            return dict(rate=x["rate"], thr=x["thr"], np=x["np"], n25=x["n25"], old=x["old"])
    raise KeyError("194m row missing from tools/tds_tcs.py")


def tools(ui):
    fld, seg, sel, fs, datef = ui.fld, ui.seg, ui.sel, ui.fs, ui.date
    row = datef("dt_{i}", "Date", "The date you pay or credit it, whichever is first") + fld("amt_{i}", "Amount", "₹ before any TDS", "10,00,000")
    form = (
        fs("Who pays",
           seg("payer", "You are", [
               ("ind", "An individual or HUF whose business or profession was below the limits last year, or who has none"),
               ("bigp", "Above the limits, but this is a personal payment (your home, a family wedding)"),
               ("bigb", "Above the limits, and this is for the business, or a company or firm")],
               small="The limits are ₹1 crore of business turnover or ₹50 lakh of professional receipts in the last tax year (2025-26)")
           + seg("res", "Is the payee a resident?", [("res", "Resident in India"), ("nri", "Non-resident")]))
        + fs("The payee and the work",
             sel("kind", "What you are paying for", [
                 ("work", "Contract work: building, renovation, interiors with material, a wedding or event contract"),
                 ("prof", "Professional fees: architect, interior designer, lawyer, doctor, chartered accountant"),
                 ("comm", "Commission or brokerage: a property broker or agent (not insurance commission)")], pick="work")
             + seg("pan", "Payee’s PAN", [("y", "Valid PAN given"), ("n", "No PAN, or inoperative")]))
        + ui.rep("pay", "Payments to this one payee in the tax year", row, label="Payment", add="Add a payment", least=1, most=60,
                 note="Every payment to the same person from 1 April to 31 March, in any order. Advances count. For a second payee, use the page again."))
    return [dict(
        slug=SLUG, group="money", also=["family", "filing"], order=63,
        name="TDS on large payments to a contractor or professional",
        blurb="Paying one contractor, architect, interior designer or broker over ₹50 lakh in a year? See the 2% TDS, the net to pay and the due date.",
        keywords=["194m", "tds 194m", "tds on contractor by individual", "393(1) 6(ii)", "tds on house construction", "tds architect fees",
                  "interior designer tds", "wedding planner tds", "broker commission tds", "50 lakh tds", "form 141", "2% tds"],
        desc="Paying a contractor, architect or broker over ₹50 lakh in a year? Work out the 2% TDS, the net to pay, the Form 141 due date and the certificate.",
        h1="TDS on large payments by individuals: contractors, professionals and brokers",
        lede="An individual or HUF who pays one contractor, professional or broker more than ₹50 lakh in a tax year must deduct 2% TDS, "
             "even on a personal payment such as building a house. Enter the payments to see if it applies, how much to keep back from each, "
             "the net to pay, and when to deposit it with Form 141.",
        form=form, script="t/tdsp-large.js", scripts=("t/tdsp-common.js",), data=_row(),
        example={"kind": "work", "dt_1": "2026-05-10", "amt_1": "2000000", "dt_2": "2026-08-20", "amt_2": "2500000",
                 "dt_3": "2026-11-15", "amt_3": "1500000"},
        empty="Enter each payment to the payee, with its date, to see whether you must deduct TDS.",
        out_title="TDS on payments to one payee, tax year 2026-27", css=CSS, small=SMALL,
        related=["lower-tds-certificate"],
        next=[("tds-deductor-ledger", "Several payees, or payments for a business: the TDS ledger"),
              ("tds-certificate-issue-planner", "Certificates you must give out, and by when", "en"),  # round-80 tds-certificate-issue-planner
              ("no-pan-higher-tds-rate", "Payee gave no PAN? The higher rate and the extra cash", "en"),  # round-80 no-pan-higher-tds-rate
              ("first-time-tds-deductor-setup", "Do you need a TAN? First-time setup", "en"),  # round-80 first-time-tds-deductor-setup
              ("tds-late-interest-fee-calculator", "Interest and fee if the TDS is late")],
        sections=[
            ("How this is worked out", ui.steps([
                ("Who it is for", "An individual or HUF who is not covered by the business TDS rows: in the last tax year, business turnover was not above "
                 "₹1 crore and professional receipts not above ₹50 lakh. The rule is section 393(1), table item 6(ii) of the Income-tax Act, 2025 "
                 "(old section 194M): “Rate: 2%”, “Threshold limit: Fifty lakh rupees” (Gazette page 401)."),
                ("Add up the year", "Payments to one payee from 1 April to 31 March are added, in date order. Contract work, professional fees and "
                 "commission or brokerage are all in the same table item, with one limit."),
                ("The crossing payment", "Once the total is above ₹50 lakh, TDS is on the whole amount, not only the part above it: section 393(1)(a) "
                 "says “on the entire amount of such income or sum, where the amount or aggregate of amounts exceeds the threshold limit” "
                 "(Gazette page 398). This tool takes the TDS on the earlier payments out of the payment that crosses the limit, "
                 "and 2% of each later payment."),
                ("Rate without PAN", "20%: section 397(2)(b)(i) takes the higher of the Act’s rate and “20% in any other case” (Gazette page 420). "
                 "The cap at the last month’s rent in section 397(2)(e) is for rent only, so it does not apply here."),
                ("Deposit", "Within thirty days from the end of the month in which you deduct, with the Form 141 challan-cum-statement on the "
                 "e-filing portal, using your PAN (Income-tax Rules, 2026, rule 218(3) and (5)). No TAN is needed (section 397(1)(c))."),
                ("Certificate", "Give the payee the certificate in Form No. 132 within fifteen days from the Form 141 due date "
                 "(rule 215(1)). The portal’s Form 141 FAQs say the certificate is downloaded from TRACES."),
            ])),
            ("Worked example", "<p>You pay a builder ₹20 lakh on 10 May, ₹25 lakh on 20 August and ₹15 lakh on 15 November, all in 2026. "
             "After August the total is ₹45 lakh, below the limit, so no TDS. The November payment takes it to ₹60 lakh, above ₹50 lakh, "
             "so TDS is 2% of the whole ₹60 lakh: ₹1,20,000, all kept back from the November payment. You pay the builder ₹13,80,000 "
             "and deposit ₹1,20,000 by 30 December 2026. Any later payment to the same builder this tax year has 2% kept back from it.</p>"),
            ("Edge cases", ui.bullets([
                "<b>Exactly ₹50 lakh</b> is not above the limit, so this tool shows no TDS.",
                "<b>The crossing payment is too small</b> to cover the TDS on the earlier ones: the tool shows the shortfall. You may have to pay it "
                "from your own pocket, or keep it back from later payments. How to handle this is not spelled out in the Act text: check.",
                "<b>Several payees.</b> The limit is for each payee. Use this page once for each, or list them all in the "
                + ui.tool("tds-deductor-ledger", "TDS ledger for payers") + ", which leaves this row out because it is deposited with Form 141, not by the 7th.",
                "<b>Contract work and fees to the same person.</b> Both are in item 6(ii) and this tool adds them together. Pick the main type of work; the rate is the same.",
                "<b>Your business or profession was above the limits last year.</b> A payment for the business follows the business rows "
                "(contractors 1% or 2%, fees 2% or 10%, commission 2%), with a TAN and quarterly statements: see the "
                + ui.tool("tds-rate-finder", "TDS rate finder") + " and the " + ui.tool("tds-deductor-ledger", "TDS ledger") + ". "
                "For a personal payment, section 393(4) table items 8(b) and 9 switch off the contractor and fee rows, so this 2% row may apply instead. "
                "This reading is not confirmed here: check. Commission has no such personal-payment exception, so it stays on the business row.",
                "<b>Non-resident payee.</b> Different rules at higher rates, with a TAN: see the " + ui.tool("tds-rate-finder", "TDS rate finder") + ".",
                "<b>GST on the bill.</b> Whether TDS is on the amount with or without GST is not worked out here. Enter the amount you treat as the sum paid and check.",
                "<b>Buying a flat from a builder</b> is not contract work: that is TDS on buying property. See the "
                + ui.tool("property-purchase-tds-calculator", "property purchase TDS calculator") + ".",
            ])),
            ("Not confirmed on this page", ui.bullets([
                "Whether the limit is counted for each payee separately. That is how the old 194M worked and how this tool counts it; the 2025 Act’s "
                "table does not say “to a person” in item 6(ii) itself.",
                "Whether TDS on payments made before the limit was crossed must come out of the crossing payment, or can be spread over later ones.",
                "The Finance Act, 2026 adds “supply of manpower” to the meaning of “work” (section 90(b)); when that change takes effect is not checked here.",
                "Interest for late deduction or deposit, and the late fee for Form 141. The Finance Act, 2026 (section 96) sets a fee for each day of delay "
                "for a late TDS statement under section 397(3)(b), up to the TDS; whether that covers Form 141 is not confirmed. See the "
                + ui.tool("tds-late-interest-fee-calculator", "TDS late interest and fee calculator") + ".",
                "Which schedule of Form 141 this row uses on the portal.",
            ])),
            ("Related calculators", ui.bullets([ui.tool("tds-rate-finder", "TDS rate finder"), ui.tool("tds-deductor-ledger", "TDS ledger for payers"),
                ui.tool("rent-tds-calculator", "Rent TDS calculator"), ui.tool("property-purchase-tds-calculator", "Property purchase TDS calculator")])),
            ("Questions", ui.faq([
                ("Do I need a TAN?", "No. Section 397(1)(c) frees a person deducting under item 6(ii) from getting a TAN, and the Finance Act, 2026 "
                 "keeps that from 1 October 2026. You use the Form 141 challan-cum-statement on the e-filing portal with your PAN."),
                ("Is TDS only on the amount above ₹50 lakh?", "No. Once the year’s total to the payee is above ₹50 lakh, TDS is on the entire amount "
                 "(section 393(1)(a)). TDS only on the excess is a different row: buying goods above ₹50 lakh by a business."),
                ("Does this apply to building my own house?", "Yes, if you pay one contractor more than ₹50 lakh in the tax year. A personal payment is not left out of this row."),
                ("Is TDS an extra cost for the contractor?", "No. It is their tax paid in advance. It shows in their Form 26AS and AIS and they claim it in their return."),
            ])),
        ],
        assume="Tax year 2026-27. Payments by an individual or HUF to one resident payee, for contract work, professional fees, or commission or "
               "brokerage. The date you enter is taken as the date of payment or credit, whichever is first.",
        sources=tds.SRC_TDS[:1] + [tds.SEC397, ACT, FA26, RULES, F141_FAQ, F141_UM], verified=VERIFIED)]
