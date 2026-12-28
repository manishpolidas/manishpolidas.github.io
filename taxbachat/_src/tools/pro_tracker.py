"""Professional tax planning tool: track the saved plan through the year, month by month, for salaried people.

Limits come from this site's own data (static/tax.js TB.tax.L): 80C ₹1.5 lakh, 80D ₹25,000 or ₹50,000, NPS 80CCD(1B) ₹50,000, home-loan interest ₹2 lakh.
Scripts: static/t/pro-tracker.js (the sums, TB.pro.track) and static/t/pro-tracker-page.js (the form and the report)."""

VERIFIED = "2026-12-12"

import config as C
from tools._pro_steps import strip, CSS as STEPS_CSS

CSS = (STEPS_CSS + ".tk-box{border-left:4px solid var(--rule);padding:.5rem .8rem;margin:.6rem 0;background:var(--face)}.tk-box h4{margin:0 0 .2rem}"
       ".tk-jump,.tk-short{border-inline-start-color:var(--warn)}.tk-refund{border-inline-start-color:var(--green)}.tk-n{color:var(--muted)}.tk-t{list-style:none;margin:.3rem 0;padding:0}.tk-t li{margin:.3rem 0}"
       "@media print{.tk-box{break-inside:avoid}}")


def tools(ui):
    fld, seg, chk, fs = ui.fld, ui.seg, ui.chk, ui.fs
    paid = [("C80", "80C investments paid so far", "PPF, ELSS, FD, life cover, tuition; not your PF"), ("Prin", "Home-loan principal paid so far", "Your share"),
            ("D80s", "Health premium paid so far: you and family", ""), ("D80p", "Health premium paid so far: your parents", ""),
            ("Nps", "Own NPS paid so far (80CCD(1B))", ""), ("Home", "Home-loan interest paid so far", "Your share, a home you live in"), ("Rent", "Rent paid so far", "")]
    form = (
        strip("pro-plan-tracker")
        + fs("Where you are in the year",
             fld("trkMonths", "Salary months received so far", "0 to 12; blank uses today’s date (April = 0 until the April pay)", "0")
             + fld("trkTds", "TDS deducted so far", "The year-to-date figure on your latest payslip", "0")
             + chk("trkRescue", "Show year-end rescue options now", "They switch on by themselves from January"))
        + fs("Paid so far this year", "".join(fld("trkPaid" + k, lab, sm, "0") + chk("trkProof" + k, "I have given the proof to my employer") for k, lab, sm in paid),
             "The planned amounts come from your pay and deductions below and from the plan you saved on the other planning pages.")
        + fs("Your plan inputs",
             fld("ctc", "Yearly pay package (CTC)", "Everything in the offer, bonus included", "30,00,000", p="salary")
             + fld("basic", "Basic pay with DA", "", "0", p="basic") + fld("hra", "HRA you receive", "", "0", p="hra")
             + fld("epfEr", "Employer PF", "", "0") + fld("enps", "Employer NPS", "", "0") + fld("gratuity", "Gratuity in the package", "", "0")
             + fld("epf", "Your own PF and VPF", "", "0", p="epf") + fld("rent", "Rent paid a year", "", "0", p="rent")
             + seg("city", "City", [("metro", "8 big cities"), ("other", "Elsewhere")], "Big 8: Mumbai, Delhi, Kolkata, Chennai, Bengaluru, Hyderabad, Pune, Ahmedabad", p="city") + fld("age", "Your age", "Years", "35", p="age")
             + seg("regime", "Regime you use now", [("best", "Cheaper"), ("new", "New"), ("old", "Old")], p="regime")
             + fld("d80self", "Health premium planned: you and family", "A year", "0") + fld("d80par", "Health premium planned: your parents", "A year", "0")
             + chk("parSenior", "A parent is 60 or older") + fld("c80", "Other 80C planned", "A year, not your PF", "0") + fld("nps1b", "Own NPS planned (80CCD(1B))", "Over ₹50,000 counts under 80CCD(1), within the 80C limit (now sections 124 and 123)", "0")
             + fld("homeInt", "Home-loan interest planned a year", "Your share", "0", p="home") + fld("homePrin", "Home-loan principal planned a year", "Your share", "0", p="prin"))
    )
    srcs = [
        ("Income-tax Act, 2025, deduction sections and TDS on salary (Income Tax Department, PDF)",
         "https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf"),
    ]
    return [dict(
        slug="pro-plan-tracker",
        group="salary",
        order=49,
        name="Track your tax plan",
        title="Track your tax plan through the year",
        desc="Track your tax plan month by month against what you have paid: behind or ahead, the tax a gap costs, a "
             "TDS check and year-end rescue options.",
        blurb="Enter what you have paid so far to see what is behind plan, the tax it costs, your expected TDS and last-minute options before 31 March.",
        keywords=["tax plan tracker", "80c catch up", "tds check", "year end tax saving", "proof submission", "salaried", "tax planning", "behind on investments",
                  "january tax rescue", "monthly tds"],
        h1="Track your tax plan through the year",
        lede="A planner tool for your saved plan. Enter what you have paid so far this year. You get each item as on track, behind or ahead, the rupee gap, "
             "the tax that gap costs, the amount to catch up by 31 March, a TDS check, and from January the last-minute options that still work.",
        form=form,
        script="t/pro-tracker-page.js",
        scripts=("t/struct-common.js", "t/pro-common.js", "t/pro-tracker.js"),
        css=CSS,
        example={"ctc": "2400000", "basic": "960000", "hra": "384000", "epfEr": "115200", "epf": "115200", "rent": "360000", "city": "metro", "age": "34", "regime": "old",
                 "c80": "34800", "nps1b": "50000", "d80self": "25000", "homeInt": "0", "trkMonths": "8", "trkTds": "140000", "trkPaidC80": "6000", "trkPaidNps": "0",
                 "trkPaidRent": "180000", "trkProofRent": True},
        layout="stack",
        out_title="Your plan, tracked",
        empty="Enter your pay to see where you stand.",
        sections=[
            ("How to read it", "<p>The plan for each item is what you declared plus what your saved plan on the other pages adds, kept within the legal limit. "
             "A rent, home-loan or similar item that is paid across the year is judged against an even spread: within 10% of it is on track. A lump-sum item "
             "(an investment or a premium) is not called late before January. The tax a gap costs is the tax with everything else at plan and that item at what you have paid, "
             "less the tax at plan. Most items matter only in the old regime; in the new regime the page says so.</p>"),
            ("The rules this page uses", ui.bullets([
                "<b>Limits.</b> 80C (now section 123) ₹1.5 lakh in all, NPS 80CCD(1B) (section 124) ₹50,000, 80D (section 126) ₹25,000 or ₹50,000 for a senior, home-loan interest ₹2 lakh. <i>Status: from this site’s own limits, checked 2026-12-12.</i>",
                "<b>Only money paid by 31 March counts</b> for the year. Your employer’s cut-off for proofs is earlier, and it varies by employer. <i>Status: ask your HR; a late item can still be claimed in your return.</i>",
                "<b>TDS.</b> Payroll estimates the year’s tax from your pay and the proofs it holds, deducts what is left over the remaining months, and the final tax is settled when you file. <i>Status: described in general terms; your employer’s method may differ.</i>",
            ])),
            ("Questions", ui.faq([
                ("Is my data sent anywhere?", "No. The sums run in your browser. Figures are kept in this browser only so the other planning pages can reuse them."),
                ("Why is nothing shown as behind in the new regime?", "Because 80C, 80D and 80CCD(1B) do not cut tax there, so a gap costs nothing in tax."),
            ])),
        ],
        sources=srcs + [C.NPS_80CCE],
        verified=VERIFIED,
        assume="Information, not advice. A planning aid based on what you type and on this site’s own data. Check each figure with the Income Tax Department’s portal "
               "and your employer’s payroll, and see a chartered accountant before you act.",
    )]
