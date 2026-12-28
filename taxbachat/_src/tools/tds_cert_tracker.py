"""TDS certificate tracker: for up to four deductors (employer, bank, client, a seller collecting TCS), the page lists
each certificate you should get for a tax year (Form No. 130 for salary, Form No. 131 for other TDS each quarter,
Form No. 133 for TCS each quarter), its due date, whether it is overdue on the date you pick, a request note for the
overdue ones and calendar reminders for the rest. English only (round 72).
Script: static/t/tds-cert-tracker.js. Tests: tests/tds_cert_tracker.json. CSS prefix: tc-.

Read on 2026-12-27:
  - Income-tax Act, 2025 (Gazette, egazette 265620), section 395(4)(a), page 419: "Every person deducting or
    collecting tax shall issue a certificate to the deductee or collectee ... within such period as may be
    prescribed". Section 465(2)(g), page 462: a daily penalty if a person fails to "furnish a certificate under
    section 395(4)"; 465(3)(b): the penalty "shall not exceed the amount of tax deductible or collectible" for it.
    The Finance Act, 2026 text read does not amend 395 or 465.
  - Income-tax Rules, 2026, rule 215(1) Table: Form 130 "By the 15th of June of the financial year immediately
    following the tax year in which the income was paid and tax deducted"; Form 131 and Form 133 "Within fifteen days
    from the due date for furnishing statement" under rule 219; Form 132 within fifteen days of the Form No. 141 due
    date. Rule 215(3): a duplicate on request. Rule 219(4) Table: quarterly statements due 31 July, 31 October,
    31 January and, for the March quarter, 31 May after the tax year. So Form 131/133 are due 15 August, 15 November,
    15 February and 15 June.
Not covered: Form No. 132 (its date runs from the month of each deduction); certificates for tax year 2025-26 and
earlier (1961 Act, Form 16/16A). The request note and reminders are this page's suggestion, not law.
"""
import re

VERIFIED = "2026-12-27"
SLUG = "tds-certificate-tracker"
ACT = ("Income-tax Act, 2025: section 395(4)(a), Gazette page 419; section 465(2)(g) and (3)(b), page 462 (e-Gazette)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026 (G.S.R. 198(E), 20 March 2026): rule 215(1) Table and 215(3), certificate forms and "
         "due dates; rule 219(4) Table, quarterly statement due dates (Income Tax Department)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")

N = 4
YEARS = [("2026-27", "2026-27"), ("2027-28", "2027-28")]
KINDS = [("", "Not used"), ("sal", "Employer: salary (Form No. 130, once a year)"),
         ("tds", "Bank, client or other payer: TDS (Form No. 131, each quarter)"),
         ("tcs", "Seller collecting TCS from you (Form No. 133, each quarter)")]
GOT = [("0", "None yet"), ("1", "April to June only"), ("2", "Up to July to September"),
       ("3", "Up to October to December"), ("4", "All of them (or the yearly Form No. 130)")]
FORM = dict(sal="Form No. 130", tds="Form No. 131", tcs="Form No. 133")

CSS = (".tc-t{width:100%;border-collapse:collapse;margin:8px 0}.tc-t th,.tc-t td{text-align:start;padding:4px 6px;"
       "border-block-end:1px solid var(--line,#ddd);vertical-align:top}.tc-o{font-weight:600}"
       ".tc-m{width:100%;font:inherit;min-height:11em}.tc-k{margin:6px 0 12px}.tc-l{margin:8px 0 0;"
       "padding-inline-start:20px}.tc-l li{margin:4px 0}")


def tools(ui):
    fs, sel, fld, tool = ui.fs, ui.sel, ui.fld, ui.tool
    pick = {1: "sal", 2: "tds"}
    rows = ""
    for i in range(1, N + 1):
        rows += fs("Deductor " + str(i),
                   sel("k" + str(i), "Who and what", KINDS, pick=pick.get(i, ""))
                   + fld("n" + str(i), "Their name (optional)", "For the table and the note only. Not saved",
                         "e.g. ABC Bank", kind="text")
                   + sel("g" + str(i), "Certificates you already have", GOT, pick="0"))
    form = (fs("The year", sel("ty", "Tax year", YEARS, "Tax year 2026-27 is 1 April 2026 to 31 March 2027",
                               pick="2026-27")
               + ui.date("asof", "Check on", "Blank is today")
               + fld("you", "Your name for the note (optional)", "", "e.g. Priya Sharma", kind="text"))
            + rows)
    form = re.sub(r"<(input|select|textarea)\b", r"<\1 data-nosave", form)
    t = dict(
        slug=SLUG, group="filing", order=49,
        name="TDS certificate tracker",
        blurb="Which TDS and TCS certificates (Form No. 130, 131, 133) you should have by now, which are overdue, a "
              "request note and reminders.",
        keywords=["tds certificate", "form 130", "form 131", "form 133", "form 16 due date", "form 16a due date",
                  "tds certificate due date", "tcs certificate", "form 16 not received", "tds certificate not issued",
                  "section 395", "rule 215"],
        h1="TDS certificate tracker: which ones are due, and which are late",
        lede="Your employer, bank, clients and some sellers must give you a certificate of the tax they cut or collected. "
             "Pick who they are and what you already have. You get each certificate’s due date, what is overdue on "
             "the day you pick, a note asking for the missing ones and calendar reminders. Nothing leaves your browser.",
        desc="TDS and TCS certificate due dates (Form No. 130, 131 and 133) for each deductor and quarter, what is "
             "overdue, a request note and reminders.",
        form=form, script="t/tds-cert-tracker.js", css=CSS, layout="stack",
        data=dict(form=FORM, n=N),
        example={"ty": "2026-27", "asof": "2026-12-27", "k1": "sal", "n1": "My employer", "g1": "0",
                 "k2": "tds", "n2": "ABC Bank", "g2": "1", "k3": "tcs", "n3": "Car dealer", "g3": "0"},
        empty="Add a deductor: pick who they are and the certificate they send.",
        out_title="Your certificates",
        assume="Due dates are from rule 215 and rule 219 of the Income-tax Rules, 2026, for tax year 2026-27 onward. "
               "The page does not see TRACES, Form 26AS or the deductor’s records, and does not cover Form No. 132 "
               "(TDS paid with a challan-cum-statement in Form No. 141).",
        small="Information, not advice. A late certificate is the deductor’s default; your credit for the tax depends on "
              "what the deductor reports, see the Missing TDS chaser.",
        sections=[
            ("The due dates", ui.bullets([
                "Form No. 130 (salary; it replaces Form 16): by 15 June after the tax year (rule 215(1), Table: Sl. No. "
                "1 of the Income-tax Rules, 2026).",
                "Form No. 131 (other TDS; it replaces Form 16A) and Form No. 133 (TCS): within fifteen days of the due "
                "date of the quarterly statement (Sl. Nos. 2 and 4). The statements are due 31 July, 31 October, "
                "31 January and, for January to March, 31 May (rule 219(4)), so the certificates are due 15 August, "
                "15 November, 15 February and 15 June.",
                "Form No. 132 (some TDS paid by individuals through Form No. 141, such as on some property purchases "
                "and rent): fifteen days after the Form No. 141 due date, which runs from the month of each deduction. "
                "Not tracked here.",
            ])),
            ("What the law says", "<p>Section 395(4)(a) of the Income-tax Act, 2025 (the old section 203): “Every "
             "person deducting or collecting tax shall issue a certificate to the deductee or collectee … within such "
             "period as may be prescribed.” A person who fails to furnish it is liable to a penalty for every day the "
             "failure continues (section 465(2)(g)), not more than the tax deductible or collectible (section "
             "465(3)(b)). The penalty is imposed by the department, not paid to you. If you lose a certificate, the "
             "deductor may issue a duplicate on request (rule 215(3)).</p>"),
            ("If one is missing", ui.bullets([
                "Check Form 26AS and the AIS on the e-filing portal (type incometax.gov.in). If the TDS shows there, the "
                "certificate is a record for you; you can file with the 26AS figures.",
                "Send the note this page writes. Deductors download certificates from the TRACES portal, so a missing "
                f"one often means a late or wrong statement: see the {tool('missing-tds-chaser', 'Missing TDS chaser')}.",
                "Keep payslips, interest statements and invoices that show the tax cut, in case the figures differ.",
            ])),
            ("Questions", ui.faq([
                ("Can I file my return without Form No. 130 or 131?", "Yes. The return is filed on your income and the "
                 "TDS shown in Form 26AS; the certificate is a check. If the TDS is not in Form 26AS either, chase the "
                 "deductor first."),
                ("My bank says the certificate is on its website.", "Then it has issued it; download it and set this "
                 "page to show you have it."),
                ("What about tax year 2025-26?", "Certificates for 2025-26 are under the 1961 Act (Form 16 and 16A). "
                 "This page starts with tax year 2026-27."),
                ("Is anything I type saved?", "No. The fields are not saved or put in a share link; the calendar files "
                 "are made in your browser."),
            ])),
        ],
        next=[("missing-tds-chaser", "TDS cut but not in Form 26AS? Chase it", "en"),
              ("itr-without-form-130", "No Form 130 or Form 16? File without it", "en"),  # round-103 itr-without-form-130
              ("tds-certificate-issue-planner", "Certificates you must give out, and by when", "en"),  # round-80 tds-certificate-issue-planner
              ("tds-reconciliation", "Match all your TDS with Form 26AS"),
              ("crypto-tds-credit-reconciler", "Crypto sales? Match the 1% TDS on them", "en"),  # round-77 crypto-tds-credit-reconciler
              ("ais-matcher", "Match the AIS with what you will declare")],
        sources=[ACT, RULES], verified=VERIFIED,
    )
    return [t]
