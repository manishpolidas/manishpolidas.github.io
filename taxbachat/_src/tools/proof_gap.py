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
LTA is hedged (usually only through the employer).
Proofs: Income-tax Rules, 2026, rule 205 (Form No. 124), as first notified on 20 March 2026."""
import config as C

VERIFIED = "2026-12-27"
FAQ = ("e-Filing portal: TDS compliance FAQ, questions 19 and 20 (TDS on salary under section 392(1) of the Income-tax Act, 2025)",
       "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/tds-compliance")
EFILE = ("e-Filing portal: salaried individuals, deductions you can claim in your return",
         "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-1")

RULE = ("Income-tax Rules, 2026: rule 205 and Form No. 124, proofs an employee gives the employer (G.S.R. 198(E), 20 March 2026)",
        "https://egazette.gov.in/")

# round-98 G4: the first question. key -> the short name on its tick box.
SHORT = {"c80": "80C savings", "nps": "NPS", "d80": "Health cover", "d80p": "Parents’ health cover",
         "hra": "Rent (HRA)", "home": "Home-loan interest", "lta": "Leave travel"}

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
       ".pg-l{margin:6px 0 0;padding-inline-start:20px}.pg-l li{margin:.35em 0}"
       # round-98: tick boxes as chips; the two amounts of an item side by side
       ".pg-q{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0 4px}.pg-q label{display:flex;align-items:center;gap:7px;min-height:44px;"
       "padding:4px 12px 4px 9px;border:1px solid var(--rule);border-radius:var(--r);background:var(--paper);font-size:14.5px;cursor:pointer}"
       ".pg-q input{width:20px;height:20px;margin:0;accent-color:var(--ink)}"
       ".pg-2{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:0 14px}.pg-2 .fld{grid-template-columns:minmax(0,1fr)}"
       ".pg-i>p{margin-top:10px;color:inherit}")


def tools(ui):
    fld = ui.fld
    # round-98 G4: only the ticked items' boxes show (static/t/jan-path.js); a box that holds a figure always shows.
    more = {"c80": fld("epf", "Your PF (EPF and VPF) a year", "Counts in 80C; payroll already has it", "86,400"),
            "d80p": ui.chk("srp", "A parent is 60 or older", "Raises the 80D (now section 126) limit for their health insurance")}
    ticks = "".join(f'<label for="q_{k}"><input type="checkbox" id="q_{k}">{SHORT[k]}</label>' for k, _, _ in ITEMS)
    pairs = "".join(
        f'<div class="jp-if pg-i" data-if="{k}" hidden>'
        f"<p><b>{label}</b>{f' <small>{note}</small>' if note else ''}</p>"
        + '<div class="pg-2">' + fld(f"d_{k}", "You declared", "", "0") + fld(f"p_{k}", "You can prove", "", "0") + "</div>"
        + more.get(k, "") + "</div>"
        for k, label, note in ITEMS)
    # round-110 I1: the employer's date, what was declared and proven, the pay and the regime; the rest is folded. A fold that
    # holds a figure opens by itself (openFilled in static/tools.js). Every box keeps its name and default.
    form = (
        '<div class="jp-if" data-if="old">'
        + ui.fs("When does your employer want the proofs?",
                ui.date("cutoff", "Your employer’s last date for proofs", "From the payroll email or portal. Leave it blank if you don’t know: "
                        "each employer sets its own, often in January or February")) + "</div>"
        + ui.fs("What did you tell payroll you would claim?",
              f'<div class="pg-q" role="group" aria-label="What did you tell payroll you would claim?">{ticks}</div>'
              + '<div class="jp-if" data-if="any" hidden><p>“You can prove” means already paid or invested, with the receipt in hand.</p></div>'
              + pairs, "Tick each one. You fill in only those.")
        + ui.fs("Your pay",
              fld("salary", "Gross salary a year", "Before any deduction", "18,00,000", p="salary")
              + ui.seg("regime", "Regime you told your employer", [("old", "Old"), ("new", "New")]))
        + '<div class="jp-if" data-if="old">' + ui.opt("TDS so far, take-home, payslips left, age",
                fld("tds", "TDS deducted so far this year", "From your last payslip, or add them up from April", "1,50,000")
                + fld("net", "Take-home pay a month now", "The net pay on your last payslip", "1,10,000")
                + fld("months", "Payslips left, this month included", "Blank counts from today’s date in India: January 3, "
                      "February 2, March 1", "", dec=True)
                + fld("age", "Your age on 31 March", "", "30", p="age"),
                "Optional. Shows your new TDS and take-home") + "</div>"
    )
    t = dict(
        slug="proof-gap-rescue", group="salary", also=["invest"], order=28,
        name="Proof-gap rescue",
        title="Proof-gap rescue: declared investments against proofs, January to March",
        blurb="Declared more than you invested? See the extra TDS on each payslip left, your take-home, and what you can "
              "still buy before 31 March.",
        keywords=["investment proof", "proof submission", "declared vs actual", "tds jump january", "form 12bb proof", "investment proof submission last date", "form 124",
                  "missed proof deadline", "80c gap", "rent receipts", "claim in return", "take-home march"],
        h1="Proof-gap rescue: declared against proven, January to March",
        lede="Told payroll you would invest more than you have? See the extra TDS a month, and what you can still claim when you file.",
        desc=f"FY {C.TAX_YEAR} proof-gap rescue: declared investments against proofs, the extra TDS on each payslip left, "
             "take-home, and what you can still buy by 31 March.",
        form=form, script="t/proof-gap.js", scripts=["t/jan-path.js"], css=CSS, layout="stack", who=["salaried"],
        example={"salary": "1800000", "age": "32", "epf": "86400", "d_c80": "63600", "p_c80": "20000", "d_nps": "50000",
                 "d_d80": "25000", "p_d80": "25000", "d_hra": "180000", "tds": "150000", "months": "3", "net": "110000"},
        empty="Pick what you declared, then enter the amounts and your salary to see the gap.",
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
                ("The form", "Payroll takes the details in Form 124 (the old Form 12BB): rent, with the landlord’s name, address and PAN if "
                             "the year’s rent is over ₹1,00,000, and how you are related, if you are; the home-loan lender’s name, address "
                             "and PAN; and proof of what you spent or invested (rule 205 of the Income-tax Rules, 2026, as first notified)."),
                ("Two ways back", "Invest or pay before 31 March and give the proof to payroll in time; or, after its "
                                  "date, still invest by 31 March and claim it in your return, where the extra TDS comes "
                                  "back as a refund."),
                ("What can’t be bought", "Rent and home-loan interest were already paid: only the paperwork is missing. "
                                         "LTA is usually allowed only through your employer.")])),
            ("Questions", ui.faq([
                ("Why do only some boxes show?", "The page asks only about what you ticked. A box that already holds a figure always "
                 "shows and always counts, ticked or not: clear it to leave it out."),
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
        sources=[FAQ, EFILE, RULE], verified=VERIFIED,
    )
    return [t]
