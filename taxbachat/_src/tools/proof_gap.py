"""Proof-gap rescue (round 68, English only): January to March, what you declared to your employer against what you have
actually invested or can prove. The extra tax if the gap stays, the extra TDS on each payslip left, take-home a month, and
what can still be bought or paid before 31 March against what can only be claimed in the return.
Script: static/t/proof-gap.js (TB.calc["proof-gap-rescue"]). Tests: tests/proof_gap.json. CSS prefix: pg-.

Tax comes from the site's engine (TB.tax.compute) and its limits (TB.tax.L: 80C, 80CCD(1B), 80D, home-loan interest);
no Budget figure is typed here. The months-left count and the even spread over the months left follow
tds-rest-of-year-calculator (static/t/tds-rest.js); the deduction working follows payroll-investment-declaration
(static/t/pd-declare.js).
Rule: salary TDS for tax year 2026-27 is under section 392(1) of the Income-tax Act, 2025, from projected income, deductions
and regime (e-filing portal TDS compliance FAQ, questions 19 and 20, checked for tds_rest.py on 2026-12-18).
Section 123 (the old 80C) checked in the Gazette text of the Act: "123. An individual or a Hindu undivided family, shall be
allowed a ... Deduction for life insurance premia ..." (act.txt line 8612).
That a deduction the employer did not count can still be claimed in the return is the e-filing portal's general guidance;
LTA is hedged (usually only through the employer)."""
import config as C

VERIFIED = "2026-12-27"
FAQ = ("e-Filing portal: TDS compliance FAQ, questions 19 and 20 (TDS on salary under section 392(1) of the Income-tax Act, 2025)",
       "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/tds-compliance")
EFILE = ("e-Filing portal: salaried individuals, deductions you can claim in your return",
         "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-1")

# key, label, what counts as proof
ITEMS = [
    ("c80", "80C: PPF, ELSS, life insurance, tuition fees, home-loan principal", "Not your PF, which payroll already counts"),
    ("nps", "Your own NPS, 80CCD(1B) (now section 124)", "Over and above 80C"),
    ("d80", "Health insurance for you, spouse, children (80D)", ""),
    ("d80p", "Health insurance for your parents (80D)", ""),
    ("hra", "HRA exemption payroll is giving you a year", "From your payslip or payroll portal; rent receipts are the proof"),
    ("home", "Home-loan interest on a home you live in", "The lender’s interest certificate is the proof"),
    ("lta", "Leave travel allowance claimed", "Tickets and bills are the proof"),
]

CSS = (".pg-t{width:100%;border-collapse:collapse;font-size:.92em}.pg-t td,.pg-t th{padding:4px 6px;border-bottom:1px solid "
       "var(--line,#ddd);text-align:start;vertical-align:top}.pg-t td.n{text-align:end;white-space:nowrap}.pg-w{overflow-x:auto}"
       ".pg-l{margin:6px 0 0;padding-inline-start:20px}.pg-l li{margin:.35em 0}")


def tools(ui):
    fld = ui.fld
    pairs = "".join(
        f"<p><b>{label}</b>{f' <small>{note}</small>' if note else ''}</p>"
        + fld(f"d_{k}", "Declared to your employer", "", "0")
        + fld(f"p_{k}", "Actually made, with proof", "Paid or invested so far, with the receipt or statement in hand", "0")
        for k, label, note in ITEMS)
    form = (
        ui.fs("Your pay",
              fld("salary", "Gross salary a year", "Before any deduction", "18,00,000", p="salary")
              + fld("age", "Your age on 31 March", "", "30", p="age")
              + ui.seg("regime", "Regime you told your employer", [("old", "Old"), ("new", "New")])
              + ui.chk("srp", "A parent is 60 or older", "Raises the 80D (now section 126) limit for their health insurance")
              + fld("epf", "Your PF (EPF and VPF) a year", "Counts in 80C; payroll already has it", "86,400"))
        + ui.fs("Declared against proven", pairs)
        + ui.fs("Your payslips",
                fld("tds", "TDS deducted so far this year", "Add up the TDS on your payslips from April", "1,50,000")
                + fld("months", "Payslips left, this month included", "Blank counts from today’s date in India: January 3, "
                      "February 2, March 1", "", dec=True)
                + fld("net", "Take-home pay a month now", "Optional: the net pay on your last payslip", "1,10,000")
                + ui.date("cutoff", "Your employer’s last date for proofs", "Optional. Your employer sets it; often in January "
                          "or February"))
    )
    t = dict(
        slug="proof-gap-rescue", group="salary", also=["invest"], order=28,
        name="Proof-gap rescue",
        title="Proof-gap rescue: declared investments against proofs, January to March",
        blurb="Declared more than you invested? See the extra TDS on each payslip left, your take-home, and what you can "
              "still buy before 31 March.",
        keywords=["investment proof", "proof submission", "declared vs actual", "tds jump january", "form 12bb proof",
                  "missed proof deadline", "80c gap", "rent receipts", "claim in return", "take-home march"],
        h1="Proof-gap rescue: declared against proven, January to March",
        lede="Told payroll in April you would invest more than you have? Enter what you declared and what you can prove. "
             "See the extra TDS on each payslip left, your take-home a month, and for each item whether you can still "
             "invest before 31 March or only claim it in your return.",
        desc=f"FY {C.TAX_YEAR} proof-gap rescue: declared investments against proofs, the extra TDS on each payslip left, "
             "take-home, and what you can still buy by 31 March.",
        form=form, script="t/proof-gap.js", css=CSS, layout="stack", who=["salaried"],
        example={"salary": "1800000", "age": "32", "epf": "86400", "d_c80": "63600", "p_c80": "20000", "d_nps": "50000",
                 "d_d80": "25000", "p_d80": "25000", "d_hra": "180000", "tds": "150000", "months": "3", "net": "110000"},
        empty="Enter your gross salary and what you declared to see the gap.",
        out_title="Your proof gap",
        assume="Old regime figures from the site’s tax engine, tax year " + ui.TAX_YEAR + ", salary from one employer. "
               "Payroll is taken to have planned TDS on everything you declared and to spread what is left evenly over the "
               "payslips left; your employer’s payroll may differ. Each item’s figure is that item alone.",
        small="Information, not advice. Your employer sets the proofs date and which proofs it accepts.",
        sections=[
            ("How it works", ui.steps([
                ("Declared", "Payroll plans TDS on the deductions you declared at the start of the year."),
                ("Proven", "In January to March it asks for proofs. What you can’t prove by its date is usually dropped, "
                           "so the tax for the year goes up and the payslips left take the extra."),
                ("Two ways back", "Invest or pay before 31 March and give the proof to payroll in time; or, after its "
                                  "date, still invest by 31 March and claim it in your return, where the extra TDS comes "
                                  "back as a refund."),
                ("What can’t be bought", "Rent and home-loan interest were already paid: only the paperwork is missing. "
                                         "LTA is usually allowed only through your employer.")])),
            ("Questions", ui.faq([
                ("Can I claim in my return what payroll refused?", "Usually yes for deductions such as 80C (now section 123), "
                 "80D (now section 126) and your own NPS, and for HRA on rent you actually paid, if you have the documents. Keep them: the "
                 "department may ask."),
                ("Is it worth investing in March just to save tax?", "Only if the product suits you anyway. Lock-ins and "
                 "charges matter more than a few months’ tax. See the "
                 + ui.tool("march-tax-saver", "March tax saver") + "."),
                ("Does this matter in the new regime?", "Very little. The new regime does not allow 80C, 80D (now section 126), HRA or "
                 "home-loan interest on a home you live in, so these proofs don’t change your TDS."),
            ])),
        ],
        related=["section-80c", "choose-the-cheaper-regime"],
        next=[("tds-rest-of-year-calculator", "TDS for the rest of the year, from your tax and TDS so far"),
              ("payroll-investment-declaration", "Check your declaration and proofs"),
              ("march-tax-saver", "Cut the tax before 31 March"),
              ("year-end-31-march-planner", "Your dated tax actions before 31 March")],  # round-69 year-end-31-march-planner
        sources=[FAQ, EFILE], verified=VERIFIED,
    )
    return [t]
