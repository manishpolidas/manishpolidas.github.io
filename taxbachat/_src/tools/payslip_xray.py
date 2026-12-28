"""Payslip X-ray: one month's payslip projected to the full tax year, the tax in both regimes, the TDS so far and still
to come, the "March shock" (the TDS the employer must still catch up), common payroll slips (HRA not applied, regime
mismatch, proofs not given) and a polite email to payroll. English only (owner, 26 Dec 2026). Script:
static/t/payslip-xray.js (with t/allow-common.js for the HRA exemption). Tests: tests/payslip_xray.json.

Read on 2026-12-26 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - section 392(1) (page 396): the employer "shall deduct income-tax on the amount payable ... at the average rate of
    income-tax computed on the basis of the rates in force for the tax year ..., on the estimated income of the
    assessee under this head for such year."
  - section 392(5)(b), (c) (page 397): the employer shall "obtain from the assessee the evidence or proof or particulars
    of prescribed claims" and "may, increase or reduce the amount to be deducted under this section for adjusting any
    excess or deficiency arising out of any previous deduction or failure to deduct during the tax year."
  - section 19(1) Table Sl. No. 1 and 2 (page 41): tax on employment (professional tax), entire amount; standard
    deduction (the amounts come from static/tax.js, TB.tax.L / stdFor).
  - section 202(2)(a)(i) and (iv) (page 227): the new regime is computed without Schedule III Sl. No. 8 (travel
    concession) or 11 (HRA) and without section 19(1) Sl. No. 1 (professional tax); (xii) Chapter VIII is not
    allowed "other than the provisions of sections 124(1) and 124(2)". Finance Act, 2026 s.56 omits only (a)(iii).
  - section 202(4)(b) (page 228): a person without business income exercises the option "along with the return of
    income to be furnished under section 263(1)".
  - section 124(1), (2) (page 160): employer NPS deduction up to 10% of salary (14% for government employers, and in
    the new regime); rates from TB.tax.L.enpsOld / enpsNew.
  - Schedule III Table Sl. No. 11 (page 506): HRA exemption; worked by TB.allow.hra (rule 279).
Income-tax Rules, 2026: rule 205 (Form No. 124, evidence of claims under section 392(5)(b)); rule 204 (Form No. 122).
Not confirmed, hedged on the page: how and when a given employer collects proofs; how it spreads a shortfall over the
months left (392(5)(c) allows it, the page assumes evenly); pay taken as the same every month from April.
"""

import config as C

VERIFIED = "2026-12-26"
SLUG = "payslip-xray"

ACT = ("Income-tax Act, 2025: section 392(1) and (5) TDS on salary, Gazette pages 396-397; section 19(1), page 41; "
       "section 202(2) and (4), pages 227-228; section 124(1)-(2), page 160; Schedule III Sl. No. 11, page 506",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026: rule 204 (Form No. 122), rule 205 (Form No. 124, evidence of claims), rule 279 (HRA) "
         "(PDF, e-filing portal)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")
FA = ("Finance Act, 2026, section 56: section 202(2)(a)(iii) omitted; the clauses used here are unchanged",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")

MONTHS = ["April", "May", "June", "July", "August", "September", "October", "November", "December", "January",
          "February", "March"]

CSS = (".px-mail{white-space:pre-wrap;font:inherit;background:var(--tint);padding:10px 12px;border-radius:var(--r);"
       "text-align:start}.px-copy{margin:8px 0 0}.px-l{margin:6px 0;padding-inline-start:22px}.px-l li{margin:6px 0}")


def tools(ui):
    fs, seg, sel, fld, opt = ui.fs, ui.seg, ui.sel, ui.fld, ui.opt
    y0 = int(C.TAX_YEAR[:4])
    months = [(str(i + 1), m + f" {y0 if i < 9 else y0 + 1}") for i, m in enumerate(MONTHS)]
    form = (fs("The payslip",
               sel("m", "Which month's payslip?", months, "Months after it are the ones still to come", pick="9")
               + fld("basic", "Basic pay with DA", "A month, as on the payslip")
               + fld("hra", "House rent allowance (HRA)", "A month")
               + fld("special", "Special and other taxable allowances", "A month: everything else in gross pay")
               + fld("enps", "Employer NPS", "A month, if your payslip shows it")
               + fld("pf", "Your PF", "A month: the employee share deducted")
               + fld("pt", "Professional tax", "A month")
               + fld("tds", "Income tax (TDS) this month", "As on the payslip")
               + fld("paid", "TDS so far this year, with this month", "Blank: this month's TDS times the months so far"))
            + fs("What payroll should know",
                 seg("regime", "Regime you told your employer", [("new", "New"), ("old", "Old")], p="regime")
                 + fld("rent", "Rent you pay", "A month; the old regime only", "0")
                 + seg("city", "Where you live", [("metro", "Big 8 city"), ("other", "Elsewhere")], p="city",
                       small="Mumbai, Delhi, Kolkata, Chennai, Bengaluru, Hyderabad, Pune, Ahmedabad")
                 + fld("c80", "Other section 123 (old 80C) items", "A year, besides your PF: PPF, ELSS, insurance, fees")
                 + fld("dedx", "Other old-regime deductions", "A year: health insurance (section 126, old 80D) and the rest")
                 + seg("proof", "Proofs given to payroll (Form 124)?", [("no", "Not yet"), ("yes", "Given")]))
            + opt("Bonus and other income (optional)",
                  fld("bonus", "Bonus or variable pay still to come", "A year, paid through payroll")
                  + fld("oth", "Other income you told payroll about", "A year: interest, rent, a past employer's salary")
                  + fld("age", "Your age on 31 March", "", "30", p="age")))
    return [dict(
        slug=SLUG,
        group="salary", order=51, who=["salaried"],
        name="Payslip X-ray",
        blurb="Project one payslip to the full year: your tax, the TDS still to come, a March shock warning, payroll "
              "slips to check and an email to HR.",
        keywords=["payslip tds check", "march tds shock", "tds deducted wrong", "salary tds projection",
                  "hra not considered in tds", "regime mismatch tds", "form 124", "form 12bb", "email to hr tds",
                  "section 392", "section 192", "tds on salary calculator"],
        h1="Payslip X-ray: will March bring a TDS shock?",
        title="Payslip X-ray: full-year TDS check from one payslip",
        desc="Turn one month's payslip into the full year's tax and TDS. See the March shock coming, check HRA and regime "
             "slips, and copy an email to HR.",
        lede="Type one month's payslip. You get the year's tax in both regimes, the TDS paid so far and what the rest "
             "of the year needs, a warning if a big catch-up is coming, payroll slips worth asking about, and a polite "
             "email you can send. Nothing you type leaves this browser.",
        form=form,
        script="t/payslip-xray.js",
        scripts=["t/allow-common.js"],
        layout="stack",
        data=dict(months=MONTHS, year=C.TAX_YEAR),
        example={"m": "6", "basic": "80000", "hra": "32000", "special": "48000", "pf": "9600", "pt": "200",
                 "tds": "12000"},
        empty="Enter your basic pay and this month's TDS to see the year ahead.",
        out_title="Payslip X-ray, tax year " + C.TAX_YEAR,
        related=["standard-deduction", "professional-tax-deduction", "hra-exemption", "restructure-your-ctc"],
        next=[("tds-rest-of-year-calculator", "TDS for the rest of the year"), ("bulk-tax-calculator", "Payroll or HR? Bulk tax calculator for many employees"),  # seo-fix orphan
             
              ("salary-tds-other-credits-form-122", "Tell payroll about other income and TDS (Form 122)"),
              ("old-vs-new", "Old regime or new?"), ("hra-calculator", "Work out your HRA exemption"),
              ("ctc-offer-optimiser", "New offer? Structure the CTC to save tax"),
              ("job-exit-tax-desk", "Leaving this job? The job exit tax desk", "en"),  # round-67 job-exit-tax-desk
              ("why-is-my-tax-different", "Colleague pays less tax? See why your tax is different", "en"),  # round-67 why-is-my-tax-different
              ("form-123-perquisite-statement-checker", "Check the perquisite statement from your employer (Form 123)", "en"),  # round-76
              ("8th-pay-commission-salary-estimator", "8th Pay Commission: try a what-if", "en")],  # round-86 8th-pay-commission-salary-estimator
        assume="Information, not advice. Pay is taken as the same every month from April to March; a bonus you enter "
               "is added once. The employer may spread a shortfall differently (section 392(5)(c) lets it adjust); this "
               "page spreads it evenly over the months left. Tax uses this site's slab data for tax year " + C.TAX_YEAR + ".",
        css=CSS,
        sections=[
            ("How it works", ui.steps([
                ("The year's salary", "This month's pay times 12, plus any bonus still to come."),
                ("Tax in both regimes", "The old regime takes off HRA (Schedule III item 11), professional tax (section "
                 "19(1)), your PF and other section 123 items up to the limit and your other deductions; both take off "
                 "the standard deduction and employer NPS within section 124."),
                ("TDS so far and still to come", "TDS paid so far plus this month's TDS for each month left, against "
                 "the tax in the regime you told payroll. Section 392(1) asks the employer to deduct at the average "
                 "rate on the estimated salary for the year."),
                ("March shock", "If TDS is short, the employer can raise it in the months left (section 392(5)(c)); "
                 "the page shows the TDS a month that would close the gap."),
            ])),
            ("Payroll slips it checks", "<ul class=\"px-l\">"
             "<li><b>HRA not applied.</b> In the old regime with rent, if your TDS matches the tax without the HRA "
             "exemption, payroll may not have your rent.</li>"
             "<li><b>Regime mismatch.</b> If your TDS fits the other regime's tax better, payroll may be using the other "
             "regime. Without business income you pick the regime when you file (section 202(4)(b)).</li>"
             "<li><b>Proofs not given.</b> The employer must take evidence of claims (section 392(5)(b), Form 124 under "
             "rule 205). Without them, it may work out TDS without your deductions late in the year.</li>"
             "<li><b>Professional tax in the new regime.</b> It is not deducted there (section 202(2)(a)(iv)).</li></ul>"),
            ("Questions", ui.faq([
                ("Why does TDS jump in February or March?", "The employer estimates your tax for the whole year and "
                 "may adjust any shortfall in the months left (section 392(5)(c)). Bonuses, a late regime choice or "
                 "proofs that were not given can all leave a gap to catch up."),
                ("What if the year is over and TDS was short?", "Pay the balance as self-assessment tax before you "
                 "file. Interest may apply if advance tax was due."),
                ("TDS is more than my tax. What now?", "Ask payroll to lower it for the months left; anything still "
                 "extra comes back as a refund after you file."),
                ("Is my data sent anywhere?", "No. The sum runs in your browser; nothing is uploaded."),
            ])),
        ],
        sources=[ACT, RULES, FA],
        verified=VERIFIED,
    )]
