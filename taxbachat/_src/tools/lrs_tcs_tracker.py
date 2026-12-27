"""LRS TCS tracker: several remittances abroad under the Liberalised Remittance Scheme, across banks, each with its date,
purpose, bank, amount and the TCS the bank charged. Shows the running total against the ₹10 lakh limit, the TCS expected
on each (TB.TCS from static/t/tds-tcs.js, the TCS calculator's own rates and limit), charged against expected, and the
TCS credit to claim in the return. Kept only in this browser (the calculator autosave, with a Clear button).
English only (owner, 26 Dec 2026). Script: static/t/lrs-tcs.js. Tests: tests/lrs_tcs_tracker.json. CSS prefix: lt-.

No figure is typed here: rates and the limit are TB.TCS's (see tools/before_pay.py for the reading):
  - Income-tax Act, 2025, section 394(1) Table Sl. No. 7 (Gazette page 418), local text read 2026-12-27: "Remittance
    under the Liberalised Remittance Scheme of an amount or aggregate of the amounts exceeding ten lakh rupees", person
    "Authorised dealer", rates "(a) 5% for purposes of education or medical treatment; (b) 20% for purposes other than
    education or medical treatment". Finance Act, 2026, section 85 substitutes 2% for 5% in clause (a).
  - Section 394(4)(b): no collection "if the amount being remitted out is a loan obtained from any financial
    institution as defined in section 129(3)(b), for the purpose of pursuing any education".
Not confirmed, hedged on the page: whether the ₹10 lakh limit is counted per bank or across all your banks (the Table
names the authorised dealer as collector and does not say); whether loan-funded remittances count towards the limit
(this page leaves them out, as the TCS calculator does). The credit to claim is the TCS actually collected, as shown in
Form 26AS and the AIS (the TCS calculator's wording).
"""
from tools import before_pay

VERIFIED = "2026-12-27"
SLUG = "lrs-tcs-tracker"

PURPOSES = [("edu", "Education abroad, from your own money"), ("med", "Medical treatment abroad"),
            ("loan", "Education abroad, paid from an education loan"), ("fam", "Gift or family maintenance"),
            ("inv", "Foreign shares, funds or property"), ("trv", "Personal travel (not a tour package)"),
            ("oth", "Anything else under the LRS")]
KIND = {"edu": "edu", "med": "edu", "loan": "loan", "fam": "oth", "inv": "oth", "trv": "oth", "oth": "oth"}

CSS = (".lt-t td:nth-child(n+4){text-align:end}.lt-l{margin:6px 0;padding-inline-start:22px}.lt-l li{margin:5px 0}"
       ".lt-clr{margin:4px 0 0}")


def tools(ui):
    fs, seg, sel, fld, rep = ui.fs, ui.seg, ui.sel, ui.fld, ui.rep
    tool = ui.tool
    row = (ui.date("dt_{i}", "Date sent", "As on the bank's advice")
           + sel("pu_{i}", "Purpose", PURPOSES, pick="edu")
           + fld("bk_{i}", "Bank", "Name only, never the account number", "Bank A", kind="text")
           + fld("amt_{i}", "Amount sent", "In rupees, before the TCS", "5,00,000")
           + fld("tcs_{i}", "TCS the bank charged", "From the bank's advice or TCS certificate. Blank: not known yet"))
    form = ('<div class="lt">'
            + fs("You", seg("pan", "Valid PAN given and linked to Aadhaar?", [("y", "Yes"), ("n", "No or inoperative")]))
            + rep("rm", "Your remittances this tax year", row, label="Remittance", add="Add a remittance", least=1, most=40,
                  note="One row per transfer, in any order. Saved in this browser as you type and sent nowhere.")
            + '<p class="lt-clr"><button type="button" class="lnk" id="lt-clear">Clear my remittances</button> '
              '<span id="lt-msg" class="small" role="status" aria-live="polite"></span></p></div>')
    return [dict(
        slug=SLUG,
        group="money", also=["invest", "family"], order=46,
        name="LRS TCS tracker",
        blurb="List each foreign remittance across your banks: the running total against the LRS limit, the TCS "
              "expected, what each bank charged, and the TCS to claim in your return.",
        keywords=["lrs tracker", "tcs on foreign remittance", "liberalised remittance scheme tcs", "10 lakh lrs limit",
                  "tcs multiple banks", "tcs charged wrong", "claim tcs in itr", "foreign remittance tracker",
                  "section 394", "206c(1g)"],
        h1="LRS TCS tracker: your remittances abroad across banks",
        title=f"LRS TCS tracker: remittances abroad and TCS across banks, FY {ui.TAX_YEAR}",
        desc=f"Track LRS remittances abroad across banks for FY {ui.TAX_YEAR}: running total, TCS expected against "
             "what each bank charged, and the credit to claim.",
        lede="Sending money abroad several times in the year, maybe through more than one bank? List each transfer. "
             "You see the running total against the ₹10 lakh limit, the TCS expected on each, whether the bank charged "
             "more or less, and the TCS to claim back in your return. It stays in this browser.",
        form=form,
        script="t/lrs-tcs.js", scripts=["t/tds-tcs.js"], css=CSS, layout="stack",
        data=dict(kind=KIND, purposes=dict(PURPOSES), fy=ui.TAX_YEAR),
        example={"pan": "y", "dt_1": "2026-05-10", "pu_1": "edu", "bk_1": "Bank A", "amt_1": "800000", "tcs_1": "0",
                 "dt_2": "2026-08-20", "pu_2": "edu", "bk_2": "Bank A", "amt_2": "600000", "tcs_2": "8000",
                 "dt_3": "2026-11-02", "pu_3": "fam", "bk_3": "Bank B", "amt_3": "300000", "tcs_3": "0"},
        empty="Add a remittance: the date, the bank and the amount sent.",
        out_title=f"Your LRS remittances and TCS, tax year {ui.TAX_YEAR}",
        next=[("tcs-calculator", "Work out the TCS on one payment"),
              ("before-you-pay-checker", "Before you pay: TCS, PAN, cash and reporting", "en"),
              ("travel-cash-limit-checker", "Carrying cash on a trip? Check the limits", "en")],  # round-93
        assume="Information, not advice. The ₹10 lakh limit is counted for you across all your banks and purposes in the "
               "tax year, in date order, as the TCS calculator does; remittances paid from an education loan are left "
               "out of it. Rates are the TCS calculator's for tax year 2026-27.",
        small="Information, not advice. A bank works out TCS on what it knows: ask it if its figure differs from yours.",
        sections=[
            ("How it works", ui.steps([
                ("Running total", "Your remittances are put in date order and added up for the tax year (1 April to 31 "
                 "March). Only the part above ₹10 lakh has TCS, at 2% for education or medical treatment and 20% for "
                 "other purposes (section 394(1), Table Sl. No. 7, as amended by the Finance Act, 2026)."),
                ("Expected against charged", "Each row's expected TCS is set against what the bank charged. The "
                 "difference is shown bank by bank."),
                ("Credit to claim", "The TCS actually collected is credited against your PAN. Check it in Form 26AS "
                 "and your AIS, then claim it in your return: it is set against your tax, and any excess is refunded."),
            ])),
            ("Per bank or across banks?", "<p>The Act names the authorised dealer (your bank) as the one who collects, "
             "on “an amount or aggregate of the amounts exceeding ten lakh rupees”. It does not say in so many words "
             "whether the limit is counted per bank or across all your banks; we have not confirmed it. This page counts "
             "it across all your banks, and also shows what each bank would charge if it counted only the payments "
             "sent through it. Banks often ask you to declare your other remittances in the year. Either way, TCS is "
             "not an extra tax: what is collected comes back against your tax or as a refund.</p>"),
            ("If the bank charged a different amount", ui.bullets([
                "Charged more than expected: ask the bank to check the purpose code and your earlier remittances. What "
                "it collected is still yours to claim in your return, so the money is not lost.",
                "Charged less than expected: you owe nothing extra for it. TCS is only collected in advance; your tax "
                "is worked out in your return either way.",
                "Paid from an education loan: give the bank the loan sanction letter. Section 394(4)(b) says no TCS is "
                "collected on a remittance that is a loan from a financial institution for education.",
                "No PAN, or an inoperative one: the rate is higher, the higher of twice the rate and 5%, at most 20%, as "
                f"the {tool('tcs-calculator', 'TCS calculator')} shows.",
            ])),
            ("Questions", ui.faq([
                ("Is my list sent anywhere?", "No. It is saved in this browser only and never leaves it. “Clear my "
                 "remittances” or “Start again” deletes it."),
                ("Does an overseas tour package count?", "Not here. TCS on a tour package is collected by the seller "
                 "from the first rupee, and section 394(4)(a) stops the bank collecting again on the same amount. Use "
                 f"the {tool('before-you-pay-checker', 'before-you-pay checker')} for a tour."),
                ("Does the limit reset?", "Yes, each tax year, 1 April to 31 March. Remittances dated outside the year "
                 "are listed but not counted."),
            ])),
        ],
        sources=[before_pay.ACT, before_pay.FA26],
        verified=VERIFIED,
    )]
