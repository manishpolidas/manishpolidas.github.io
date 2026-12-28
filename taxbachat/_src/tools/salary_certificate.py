"""Salary TDS certificate against your payslips (round 102 G32, English only): what differs, which part only the employer can correct, what you can
claim yourself in the return, the employer's last date, and a request to send. Form 130 for tax year 2026-27, Form 16 for 2025-26 and earlier.
Script: static/t/salary-certificate.js. Tests: tests/salary_certificate.json. CSS prefix: sc-. No PAN, TAN or name is asked for.

Read on 28 December 2026:
  - Income-tax Rules, 2026, as first notified (20 March 2026), rule 215(1): the certificate is furnished "after generating and downloading the same
    from the web portal specified by the Director General of Income-tax (Systems)"; Table Sl. No. 1: section 392, Form 130, "By the 15 th of June of
    the financial year immediately following the tax year"; 215(2): each employer gives Parts A and B for its own period.
  - rule 219(1) Table Sl. No. 1: section 392, Form 138, quarterly; 219(4): due 31 July, 31 October, 31 January, and 31 May after the tax year.
  - rule 203(1): credit for TDS is given "on the basis of information relating to deduction or collection of tax furnished by the deductor".
  - Income-tax Act, 2025 (egazette 265620): section 395(4)(a), page 419, the certificate; section 397(3)(f), page 422: a correction statement "within
    two years from the end of the tax year in which such statement is required to be delivered under the said clauses or under section 200 of the
    Income-tax Act, 1961"; section 202(2)(a), page 227, what the new regime leaves out; 202(4)(b), page 228, the option is made "along with the
    return of income"; section 536(2)(c), page 491, earlier years.
The Finance Act, 2026 does not change section 397(3)(f) (Bill text searched).
Hedged on the page: how the employer gets a fresh certificate after a correction (rule 215(1) says only that it is downloaded from the portal); no
time limit for the employer to answer was found; the 1962 Rules (Form 16, Form 24Q) were not read; NEAR is the site's own rounding allowance."""

SLUG = "salary-certificate-correction"
VERIFIED = "2026-12-28"
NEAR = 12

ACT = ("Income-tax Act, 2025 (Gazette of India): section 395(4), certificate (page 419); section 397(3)(f), correction statement (page 422); section 202, "
       "new regime (pages 227 to 228); section 536(2)(c), earlier years (page 491)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026, as first notified on 20 March 2026: rule 203, credit for TDS; rule 215, Form 130; rule 219, Form 138 (Income Tax Department)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")

# key: (name in the table, who can put it right: "emp" only the employer, "own" you can also claim it in your return)
ROWS = [("sal", "Salary, without perks", "emp"), ("tds", "TDS", "emp"), ("perk", "Value of perks", "emp"),
        ("hra", "Tax-free allowances", "own"), ("pt", "Professional tax", "own"), ("pf", "Your own PF", "own"),
        ("ded", "Other deductions", "own")]
CSS = (".sc-t{width:100%;font:inherit;min-height:19em}.sc-l{margin:6px 0 0;padding-inline-start:20px}.sc-l li{margin:4px 0}")


def tools(ui):
    fs, fld, sel, chk, opt, tool = ui.fs, ui.fld, ui.sel, ui.chk, ui.opt, ui.tool

    def pair(k, what, small, c, p):
        return fld("c_" + k, "Certificate: " + what, small, c) + fld("p_" + k, "Payslips: " + what, "Add up the months", p)

    qs = [("q1", "April to June"), ("q2", "July to September"), ("q3", "October to December"), ("q4", "January to March")]
    form = (
        fs("The certificate and your payslips",
           sel("cy", "Year on the certificate", [("", "Choose the year"), ("2026", "2026-27 (Form 130)"), ("2025", "2025-26 (Form 16)"),
                                                 ("2024", "2024-25 (Form 16)"), ("2023", "2023-24 (Form 16)")], pick="")
           + pair("sal", "salary for the year", "Before any deduction. Leave out perks. Type 0 if it is missing", "12,00,000", "12,00,000")
           + pair("tds", "tax cut (TDS)", "The total for the year. Type 0 if it is missing", "60,000", "72,000"))
        + opt("A detail is wrong",
              chk("d_pan", "My PAN is wrong", "Do not type it here")
              + chk("d_name", "My name is wrong")
              + chk("d_emp", "The employer’s name or TAN is wrong")
              + chk("d_per", "The dates I worked there are wrong")
              + chk("d_reg", "It uses the regime I did not pick"),
              "PAN, name, dates or regime")
        + opt("Perks, allowances and deductions",
              pair("perk", "value of perks", "Company car, house and the like", "24,000", "24,000")
              + fld("c_hra", "Certificate: tax-free allowances", "HRA and travel allowance that were left out of tax", "1,20,000")
              + fld("p_hra", "Your figure: tax-free allowances", "Only the part that should be free of tax, not all the HRA on your payslips", "1,20,000")
              + pair("pt", "professional tax", "", "2,400", "2,400")
              + fld("c_pf", "Certificate: your own PF", "Shown under section 123 (old 80C). The full amount, before any limit", "72,000") + fld("p_pf", "Payslips: your own PF", "Add up the months", "72,000")
              + fld("c_ded", "Certificate: other deductions", "Insurance, health cover, NPS and so on", "50,000")
              + fld("p_ded", "What you gave payroll proof for", "Only what it accepts proof for", "50,000")
              + ui.seg("creg", "Regime on the certificate", [("ns", "Not sure"), ("new", "New"), ("old", "Old")], "The new regime leaves out most of these"),
              "If they look wrong")
        + opt("TDS by quarter",
              "".join(fld("c_" + k, "Certificate: TDS, " + n, "", "15,000") + fld("p_" + k, "Payslips: TDS, " + n, "", "18,000") for k, n in qs),
              "Shows which quarter to correct"))
    return [dict(
        slug=SLUG, group="filing", also=["salary"], order=11, who=["salaried", "govt"],
        name="Form 130 or Form 16 wrong? What to ask",
        title="Form 130 or Form 16 wrong? What to ask for",
        blurb="Compare your salary TDS certificate with your payslips. See what only your employer can correct, and get a request to send.",
        desc="Form 130 or Form 16 does not match your payslips? See what differs, what only your employer can correct, by when, and get a request to send.",
        keywords=["form 130 wrong details", "form 16 wrong", "form 16 correction", "form 16 not matching payslip", "wrong pan in form 16", "tds less in form 16",
                  "salary wrong in form 16", "employer correct form 16", "revised form 16", "form 130 correction request", "form 16 galat hai"],
        h1="Is your Form 130 or Form 16 wrong?",
        lede="This is the yearly paper from your employer that shows your salary and the tax cut from it. Type its figures and your payslip totals. See what "
             "differs, what only your employer can correct, and a request you can send.",
        form=form, script="t/salary-certificate.js", css=CSS, layout="stack",
        data=dict(near=NEAR, rows=[list(r) for r in ROWS], q=[list(q) for q in qs]),
        example={"cy": "2026", "c_sal": "1200000", "p_sal": "1200000", "c_tds": "60000", "p_tds": "72000"},
        empty="Choose the year, then enter the certificate and payslip figures.",
        out_title="What to correct",
        next=[("change-tax-regime-when-filing", "Employer used the other tax regime? See if you can switch", "en"),  # round-105
              ("missing-tds-chaser", "TDS is on the payslip, but not in Form 26AS", "en"),
              ("form-16-reader", "Work out your tax from the certificate"),
              ("form-123-perquisite-statement-checker", "Check the value of each perk", "en"),
              ("itr-without-form-130", "No certificate at all? File without it", "en"),  # round-103 itr-without-form-130
              ("tds-certificate-tracker", "No certificate yet? See if it is late", "en"),
              ("name-mismatch-checker", "Name spelt differently on your papers?")],
        assume=f"You type every figure; the page cannot see your certificate or Form 26AS. A gap of up to ₹{NEAR} is treated as rounding. The reasons given are common ones, not a "
               "finding about your employer.",
        small="Information, not advice. Not the Income Tax Department. This page does not ask for a PAN, a TAN or a name.",
        sections=[
            ("A worked example", "<p>Asha’s payslips add up to ₹12,00,000 of salary and ₹72,000 of TDS. Her Form 130 shows the same salary, but only ₹60,000 of TDS.</p>"
             + ui.table(["", "Certificate", "Payslips", "Gap"], [["Salary", "₹12,00,000", "₹12,00,000", "None"], ["TDS", "₹60,000", "₹72,000", "<b>₹12,000 less</b>"]])
             + "<p>Only her employer can correct this. She sends the request with her payslips, and checks Form 26AS after a few weeks.</p>"),
            ("Who can correct what", ui.table(["What is wrong", "Who puts it right"], [
                ["TDS, salary, perks, PAN, name or dates", "<b>Only your employer.</b> TDS credit is given on what the employer reports (rule 203(1))"],
                ["HRA, PF, insurance or other deductions left out", "Your employer can, but <b>you can also claim them in your return</b> if you are entitled and have proof. Most need the old regime (section 202(2))"],
                ["The wrong regime", "With no business income, you make the choice in the return itself (section 202(4)(b)). File it by the due date"],
                ["Pay from another employer is missing", "Often not a mistake. Each employer gives a certificate for its own period (rule 215(2)). Add both in your return"]])),
            ("How an employer corrects it", ui.steps([
                ("It checks its own records", "Your payslips, the tax it paid in, and the statement it filed for each quarter."),
                ("It files a correction statement", "The salary statement is Form 138 from 2026-27 (rule 219); before that, Form 24Q. The last date is two years after the end of the tax year in "
                 "which the statement was due (section 397(3)(f))."),
                ("It gives you a fresh certificate", "Form 130 is downloaded from the department’s portal (rule 215(1)). So the statement is normally corrected first. The rule does not "
                 "spell out the steps for a corrected copy, so ask payroll.")])),
            ("Questions", ui.faq([
                ("Can I correct the certificate myself?", "No. Do not change a figure on it. Ask your employer, and put the right figures in your return."),
                ("How long does the employer have to reply?", "We found no fixed number of days. Ask for a date in writing, and send a reminder."),
                ("My return is due and it is still wrong. What now?", "File by your due date with your correct income, and keep your payslips. TDS that is not in Form 26AS may not be credited "
                 f"at first. The {tool('missing-tds-chaser', 'missing TDS page')} has the next steps."),
                ("Form 130 or Form 16?", "Form 130 is for salary of 2026-27 onwards, and is due by 15 June after the year ends. For 2025-26 and earlier it stays Form 16, under the 1961 Act (section 536(2)(c))."),
                ("Is anything I type sent?", "No. The figures stay in this browser. Start again clears them.")])),
        ],
        sources=[ACT, RULES], verified=VERIFIED,
    )]
