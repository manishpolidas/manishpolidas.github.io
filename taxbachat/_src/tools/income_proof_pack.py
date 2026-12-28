"""Income proof pack: for a visa, a loan or a rental, the figures you copy from your own returns turned into a
year-wise summary, the change from year to year, the papers to attach and a cover letter you sign yourself, clearly
marked as prepared by the taxpayer and not a certificate. Nothing is checked against the department and nothing
leaves the browser. Script: static/t/income-proof.js. Tests: tests/income_proof_pack.json. CSS prefix: ip-.
English only (round 67).

Year labels: section 3(1) of the Income-tax Act, 2025 (Gazette page 24): “tax year” means the twelve months period of
the financial year commencing on the 1st April. The old Act's assessment-year label is shown for years up to the
year before config.TAX_YEAR (config.ay_old), as the tax year converter does (Income Tax Department FAQ 8 on the new
Act: "the use of term ‘assessment year’ has been discontinued"). No figure is typed here.
Not sourced (hedged on the page): how many years an embassy, lender or landlord asks for, and which papers; the name
of the return acknowledgement for returns under the 2025 Act.
"""
from tools import year_labels

VERIFIED = "2026-12-26"
ACT = ("Income-tax Act, 2025, Gazette of India (Extraordinary, Part II, Section 1): section 3(1), “tax year” (Gazette "
       "page 24) (e-Gazette)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
EFILE = ("Income Tax Department e-filing portal: download filed returns, the acknowledgement, Form 26AS and the AIS",
         "https://www.incometax.gov.in/iec/foportal/")

PURPOSES = [("visa", "A visa application"), ("loan", "A loan or credit card"), ("rent", "Renting a home")]

CSS = (".ip-l{margin:8px 0 0;padding-inline-start:20px}.ip-l li{margin:4px 0}"
       ".ip-letter{white-space:pre-wrap;border:1px solid currentColor;border-radius:var(--r);padding:12px;margin:10px 0;"
       "font-family:inherit;text-align:start}.ip-mark{font-weight:700}")


def tools(ui):
    fld, fs, seg, sel, tool, C = ui.fld, ui.fs, ui.seg, ui.sel, ui.tool, ui.C
    last = int(C.prev_year()[:4])
    years = [f"{y}-{(y + 1) % 100:02d}" for y in range(last, last - 8, -1)]
    labels = {y: f"{C.fy(y)} ({C.ay_old(y)})" for y in years}
    rows = ui.rep("yr", "Year-wise figures from your own returns",
                  sel("yr_{i}", "Year", [(y, labels[y]) for y in years], pick=years[0])
                  + fld("inc_{i}", "Gross total income", "As shown in the return you filed for that year", "12,00,000")
                  + fld("tax_{i}", "Tax paid for the year", "Total tax after rebate, with cess, as in the return", "0"),
                  label="Year", add="Add another year", most=8,
                  note="Copy each figure from the return you filed (download it from the e-filing portal). Add one "
                       "row for each year you are asked for.")
    form = (
        fs("What it is for",
           seg("why", "Purpose", PURPOSES)
           + fld("name", "Your name, for the cover letter", "Stays in this browser", "Your name", kind="text")
           + fld("to", "Addressed to", "The embassy, bank or landlord", "The Visa Officer", kind="text"))
        + rows
    )
    t = dict(
        slug="income-proof-pack", group="filing", also=["family"], order=46,
        name="Income proof pack",
        blurb="For a visa, loan or rental: a year-wise summary of your returns, the change each year, the papers to "
              "attach and a cover letter you sign.",
        keywords=["income proof", "itr for visa", "itr for loan", "income proof for rent", "last three years itr",
                  "income summary", "cover letter visa income", "itr acknowledgement", "proof of income",
                  "year on year income", "visa financial documents"],
        h1="Income proof pack for a visa, loan or rental",
        lede="Copy the income and tax from the returns you filed. Get a year-wise summary with the change each year, a "
             "list of papers to attach, and a short cover letter you sign yourself. It is your own statement, not a "
             "certificate: nothing is checked and nothing leaves this browser.",
        desc="Income proof for a visa, loan or rental: year-wise summary of your own returns, the yearly change, papers "
             "to attach and a cover letter.",
        form=form, script="t/income-proof.js", css=CSS, layout="stack",
        data=dict(labels=labels, cur=C.TAX_YEAR, purposes=dict(PURPOSES)),
        example={"why": "visa", "name": "", "to": "", "yr_1": years[0], "inc_1": "1450000", "tax_1": "93600",
                 "yr_2": years[1], "inc_2": "1300000", "tax_2": "85800", "yr_3": years[2], "inc_3": "1150000",
                 "tax_3": "62400"},
        empty="Add the income from at least one return.",
        out_title="Your income proof pack",
        assume="The figures are yours, copied from your returns; this page adds them up and works out the change from "
               "year to year. It checks nothing against the Income Tax Department. Year labels follow the tax year "
               "converter.",
        small="Information, not advice. The cover letter is your own statement, not a certificate from the Income Tax "
              "Department, a chartered accountant or this site.",
        sections=[
            ("Where to get each paper", ui.bullets([
                "The return you filed and its acknowledgement: download them from the e-filing portal under your "
                "filed returns. For returns under the 1961 Act the acknowledgement is the ITR-V.",
                "Form 26AS and the Annual Information Statement (AIS): on the same portal. They show TDS and reported "
                "income, and back up the figures in your summary.",
                "Form 16 from your employer (Form No. 130 from tax year 2026-27): if you are salaried.",
                "Bank statements showing the salary or business receipts.",
                f"Not sure which year a return belongs to? Use the {tool('tax-year-converter', 'tax year converter')}.",
            ])),
            ("Questions", ui.faq([
                ("Is this a certified income statement?", "No. It is a summary you prepare and sign. An embassy or "
                 "lender relies on the returns and acknowledgements you attach, and may ask for a chartered "
                 "accountant’s certificate as well."),
                ("How many years do I need?", "It depends on who asks. Check the checklist of the embassy, bank or "
                 "landlord; this page does not assume a number."),
                ("Where is my data kept?", "Only in this browser, so you can come back to it. Use Start again, at the foot of the form, to clear the "
                 "figures and your name from this browser."),
            ])),
        ],
        next=[("documents-checklist", "Documents checklist for filing"),
              ("tax-year-converter", "Which year is it? Tax year and AY"),
              ("ais-matcher", "Match your AIS with your return"),
              ("ews-obc-creamy-layer-checker", "For an EWS or OBC certificate? Check the tests", "en")],  # round-87 ews-obc-creamy-layer-checker
        sources=[ACT, year_labels.SRC_SCOPE, EFILE], verified=VERIFIED,
    )
    return [t]
