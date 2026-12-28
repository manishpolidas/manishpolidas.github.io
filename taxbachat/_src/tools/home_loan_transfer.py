"""Home loan balance transfer: does moving to a new lender save money, and from which month? (round 114 I15, English only.)
Script: static/t/home-loan-transfer.js (after t/loan-lib.js). Tests: tests/home_loan_transfer.json. The vehicle twin is tools/vehicle_moves.py.

RBI text: the paragraphs quoted in tools/loan_charges.py (352, 353: no pre-payment charge on floating loans to individuals, not for business) and
tools/loan_rate_reset.py (Interest Rates on Advances, 41: switch to an outside benchmark), read on www.rbi.org.in on 27 December 2026.
Every rate and fee is the visitor's. Not read: any lender's repricing fee, any state's stamp duty on the new loan papers."""
from tools.loan_charges import CBD, NBD, _md

SLUG = "home-loan-balance-transfer-calculator"
VERIFIED = "2026-12-27"
SRC = [
    (CBD + "paragraphs 352 and 353: charges for paying a loan early", _md(13140)),
    (NBD + "paragraphs 33 and 34: the same rule for finance and housing finance companies", _md(12942)),
    ("RBI: Commercial Banks – Interest Rates on Advances Directions, 2025, paragraph 41: moving to an outside rate", _md(13149)),
]
CSS = (".hbt-m{width:100%;font:inherit;min-height:17em}.hbt-l{margin:6px 0 0;padding-inline-start:20px}.hbt-l li{margin:4px 0}"
       ".tt.hbt-t th,.tt.hbt-t td{text-align:start;white-space:normal}")


def tools(ui):
    fs, fld, sel, opt, t = ui.fs, ui.fld, ui.sel, ui.opt, ui.tool
    form = (
        fs("Your home loan and the new offer",
           fld("bal", "What you still owe, ₹", "The balance in your latest loan statement", "40,00,000")
           + fld("yrs", "Years left", "15 and a half years is 15.5", "15", dec=True)
           + fld("r0", "Your interest rate now, %", "", "9", dec=True)
           + fld("r1", "The new lender’s rate, %", "", "8.25", dec=True)
           + fld("cost", "All costs of moving, ₹", "Processing, legal and valuation fees, stamp duty and GST. Blank counts as nil", "25,000"))
        + opt("Has your present lender offered a lower rate?",
              fld("r2", "The rate it offers, %", "", "8.5", dec=True)
              + fld("fee2", "Its fee for the change, ₹", "With GST", "5,000"))
        + opt("A different loan length, or a charge to close the old loan",
              fld("yrs1", "Years on the new loan", "Blank keeps the years you have left", "15", dec=True)
              + fld("fore", "Charge to close the old loan, ₹", "If your lender asks for one", "0")
              + sel("ty", "How is your rate set now?", [("flo", "Floating: it can move"), ("fix", "Fixed: it stays the same"), ("dk", "Not sure")],
                    "RBI’s rule on closing charges depends on it")))
    return [dict(
        slug=SLUG, group="money", order=55, who=["salaried", "home"],
        name="Home loan balance transfer calculator",
        title="Home loan balance transfer: will it save?",
        blurb="Another bank offers a lower home loan rate? See what you save after all fees, from which month, and what to say to your present lender.",
        desc="Home loan balance transfer calculator: enter both rates and the fees to see what you save, from which month, and what to ask your present lender.",
        keywords=["home loan balance transfer", "home loan transfer to another bank", "home loan switch", "housing loan takeover", "refinance home loan", "bt home loan",
                  "balance transfer break even", "home loan repricing", "reduce home loan interest rate", "home loan dusre bank me transfer"],
        h1="Should you move your home loan to another bank?",
        lede="A lower rate looks good, but moving has costs. Enter five numbers. You see what you really save, the month from which you are ahead, and what to say to "
             "your present lender first.",
        form=form, script="t/home-loan-transfer.js", scripts=("t/loan-lib.js",), css=CSS, layout="stack",
        example={"bal": "4000000", "yrs": "15", "r0": "9", "r1": "8.25", "cost": "25000", "ty": "flo"},
        empty="Enter what you owe, the years left and both rates.",
        out_title="Move or stay?",
        next=[("loan-prepayment-charge-checker", "Asked for a closing charge? See if it is allowed", "en"),
              ("home-loan-prepayment-calculator", "See what paying part of the loan early saves"),
              ("loan-rate-reset-checker", "Rate changed but not the EMI? Check the months left", "en"),
              ("home-loan-tax-calculator", "See the tax you save on home loan interest")],
        assume="All rates stay the same till the end, EMIs are monthly and paid on time, and the costs are paid from your pocket on day one. Less interest can also mean "
               "a smaller tax deduction. That is not counted here.",
        small="Information, not advice. Not connected with the RBI or any lender.",
        sections=[
            ("A worked example", "<p>Ravi owes ₹40,00,000 at 9%, with 15 years left. A new bank offers 8.25%. Moving costs ₹25,000 in all.</p>"
             + ui.table(["", "Stay at 9%", "Move at 8.25%"], [
                 ["EMI", "₹40,571", "₹38,806"], ["Interest from now", "₹33,02,719", "₹29,85,011"], ["Costs", "Nil", "₹25,000"]], "hbt-t")
             + "<p>He saves <b>₹2,92,709</b> after costs. He is ahead from month 11. If he may sell the house or close the loan before that, moving is not worth it.</p>"),
            ("Ask your present lender first", "<p>Your lender may lower your rate to keep you. It is less work: no new papers and often a smaller fee. The result shows the "
             "rate at which staying is as good as moving. Ask for that rate or lower, in writing.</p>"
             "<p>Is your loan on the bank’s older MCLR or base rate? RBI says banks must let many such borrowers move to an outside rate, such as the repo rate, with no fee "
             "except fair paperwork costs.</p>"),
            ("Costs people forget", ui.bullets([
                "Processing fee, plus GST on it.",
                "Legal check and valuation of the house.",
                "Stamp duty or a registration fee on the new loan papers. It depends on your state.",
                "Loan insurance the new lender may suggest. Ask if you are free to say no.",
                "Interest to both lenders for a few days while the loan moves."])),
            ("Can the old lender charge you for leaving?", "<p>Mostly not, for a floating-rate home loan in your own name that is not for business. RBI’s rules bar a "
             "charge for early payment there. For loans approved from 1 January 2026 they add that it does not matter where the money comes from. A fixed-rate loan can have a charge if it was told to you in your loan papers. "
             f"Check yours in the {t('loan-prepayment-charge-checker', 'foreclosure charge checker')}.</p>"),
            ("A smaller EMI can cost more", "<p>If the new loan runs for more years, the EMI falls but you pay interest for longer. So look at the total, not the EMI. Better still, keep paying "
             "your old EMI on the new loan. It ends sooner and saves more.</p>"),
            ("Questions", ui.faq([
                ("When is moving worth it?", "When a lot is still owed, many years are left, and the new rate is clearly lower. Near the end of a loan most of the interest is already paid."),
                ("What does “ahead from month 11” mean?", "By then the interest you have saved is more than the costs. If you close the loan in month 11 or later, you still gain."),
                ("Will the new rate stay low?", "A floating rate can go up or down. Compare the new lender’s margin over the repo rate too, not only today’s rate. A low first-year rate may not last."),
                ("Do I get the house papers back?", "The new lender normally collects them from the old one. Ask both for a list, and get a “no dues” letter from the old lender."),
                ("Is anything I type sent?", "No. It stays in this browser until you press Start again."),
            ])),
        ],
        sources=SRC, verified=VERIFIED,
    )]
