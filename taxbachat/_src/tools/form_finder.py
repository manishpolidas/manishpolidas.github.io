"""Old to new form finder: the Income-tax Rules, 2026 renumbered the forms. Every row below is a mapping other pages of this
site already state, with the Income Tax Department source that page uses. Where the site's own wording is unsure, the row says "check"."""
from html import escape as E

ITD = "https://www.incometaxindia.gov.in/documents/d/guest/"
R26 = "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf"
F141E = ("https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/"
         "form%20141%20schedule%20e%20challan-cum-statement%20of%20deduction%20of%20tax%20under%20section%20393-%20um")

# (old numbers, new number, what it is, who files it or gets it, (tool slug, tool name) or None, (source name, url), check note or "")
FORMS = [
    (["16"], "130", "The TDS certificate for your salary, given after the tax year ends.",
     "Your employer gives it to you, usually by mid-June.", ("form-16-reader", "Form 16 reader"),
     ("Form 130 FAQs", ITD + "form-130-faqs"), ""),
    (["16A"], "131", "The certificate for tax deducted on payments other than salary, such as fees or sale of property by a non-resident.",
     "The person who deducted the tax gives it to the person paid, within 15 days of the quarterly statement’s due date.",
     ("tds-rate-finder", "TDS rate finder"), ("Income-tax Rules, 2026, rule 215 (PDF)", R26), ""),
    (["15G", "15H"], "121", "A declaration that your tax for the year will be nil, so the bank or payer does not deduct TDS. One form replaced both.",
     "A resident gives it to the bank, post office or other payer, each year.",
     ("form-15g-15h-checker", "Form 121 checker"), ("Form 121 FAQs", ITD + "form-121-faqs"), ""),
    (["12BB"], "124", "Your declaration to your employer of rent, home loan interest and investments, used to work out TDS on salary.",
     "You give it to your employer at the start of the year, in the old regime.",
     ("payroll-investment-declaration", "Payroll investment declaration"), ("Form 124 FAQs", ITD + "form-124-faqs"), ""),
    (["12B", "12BAA"], "122", "A declaration of your pay and tax from another employer in the year.",
     "You give it to your new employer.", ("two-employers-tax-calculator", "Two employers calculator"),
     ("Form 122 (PDF)", ITD + "fn-122"), ""),
    (["12BBA"], "125", "A declaration by a specified senior citizen aged 75 or more, so the bank paying the pension deducts the tax.",
     "The senior citizen gives it to the bank that pays the pension.",
     ("senior-citizen-tax-calculator", "Senior citizen tax calculator"), ("Form 125 FAQs", ITD + "form-125-faqs"), ""),
    (["13"], "128", "The application for a certificate of lower or nil TDS.",
     "You apply online on TRACES before the payer deducts.", ("lower-tds-certificate", "Lower TDS certificate"),
     ("Form 128 FAQs", ITD + "form-128-faqs"), ""),
    (["26QB"], "141", "The challan-cum-statement on the e-filing portal for TDS paid by an individual or HUF, such as on a property purchase or on rent. No TAN is needed.",
     "The individual or HUF who deducts the tax files it with their PAN.",
     ("property-purchase-tds-calculator", "Property purchase TDS calculator"),
     ("e-Filing portal: Form 141 Schedule E user manual", F141E),
     "Old number: 26QB is what this site names for property. Check the old number for rent."),
    (["27Q"], "144", "The quarterly TDS statement for payments to non-residents.",
     "The person who deducts the tax files it, by 31 July, 31 October, 31 January and 31 May.",
     ("nri-property-tds-calculator", "NRI property TDS calculator"),
     ("Income-tax Rules, 2026, rules 217 to 219 (PDF)", R26), ""),
    ([], "140", "The quarterly TDS statement for payments other than salary, due 31 July, 31 October, 31 January and 31 May.",
     "The person who deducts the tax files it.", ("tds-rate-finder", "TDS rate finder"),
     ("Income-tax Rules, 2026, rules 217 to 219 (PDF)", R26),
     "This site does not name the old number: check before you rely on a match."),
    (["49B"], "135", "The application for a TAN, the number a deductor needs before deducting TDS.",
     "A deductor applies for it. Individuals and HUFs paying on or after 1 October 2026 do not need one.", None,
     ("Income-tax Rules, 2026, rule 216 (PDF)", R26), ""),
    (["15CA"], "145", "The declaration filed on the e-filing portal for a payment sent abroad.",
     "The person sending the money files it, and the bank asks for the acknowledgement.",
     ("repatriation-calculator", "Repatriation calculator"), ("Income-tax Rules, 2026, rule 220 (PDF)", R26), ""),
    (["15CB"], "146", "The chartered accountant’s certificate for a payment sent abroad, needed above ₹5 lakh.",
     "A chartered accountant files it on the portal for the person sending the money.",
     ("repatriation-calculator", "Repatriation calculator"), ("Income-tax Rules, 2026, rule 220 (PDF)", R26), ""),
    (["26AS"], "168", "The annual tax statement: the tax deducted and paid against your PAN.",
     "You download it from the e-filing portal.", ("check-ais-and-form-26as", "How to check AIS and Form 26AS"),
     ("Form 168, annual tax statement (e-filing)", "https://www.incometaxindia.gov.in/tax-services/process-annual-tax-statement-e-filing-form-26as-form-168"),
     "Some pages still say Form 26AS and another describes Form 168 as the AIS: check which name the portal shows."),
    (["3CA", "3CB", "3CD"], "26", "The tax audit report. One form replaced the three.",
     "A chartered accountant files it for a business or professional that needs a tax audit.",
     ("tax-audit-checker", "Tax audit checker"), ("Form 26 (Income Tax Department)", ITD + "form-no-26-1"), ""),
    (["67"], "44", "The form that claims credit for tax paid abroad.",
     "You file it on the e-filing portal before your return.", ("foreign-tax-credit-calculator", "Foreign tax credit calculator"),
     ("Form 44 and 45 FAQs (reported; unconfirmed)", ITD + "form-44-45-faqs"),
     "Form 44 (reported; unconfirmed). Form 67 for tax year 2025-26 and earlier."),
    (["10E"], "39", "The form that claims relief when salary for earlier years is paid late.",
     "You file it on the e-filing portal before your return.", ("relief-for-salary-arrears", "Salary arrears relief"),
     ("e-Filing portal: income-tax forms", "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/income-tax-forms"), ""),
]


def norm(s):
    return "".join(c for c in s.lower() if c.isalnum())


def tools(ui):
    fld = ui.fld
    rows = []
    for old, new, what, who, tool, src, chk in FORMS:
        o = ", ".join(old) if old else "Check"
        om = " ".join(norm(x) for x in old)
        tl = ui.tool(*tool) if tool else "None yet"
        note = f'<br><span class="ff-chk">Check: {E(chk)}</span>' if chk else ""
        rows.append(
            f'<tr data-o="{E(om)}" data-n="{E(norm(new))}"><td class="ff-o">Form {E(o)}</td><td class="ff-n"><b>Form {E(new)}</b></td>'
            f'<td>{E(what)}{note}</td><td>{E(who)}</td><td>{tl}</td>'
            f'<td><a href="{E(src[1])}" rel="noopener">{E(src[0])}</a></td></tr>')
    table = ('<div class="ff-wrap"><table class="ff-tab" id="fftab"><thead><tr><th>Old form</th><th>New form</th><th>What it is</th>'
             '<th>Who files it or gets it</th><th>On this site</th><th>Source</th></tr></thead><tbody>' + "".join(rows) + "</tbody></table></div>")
    return [dict(
        slug="old-to-new-form-finder",
        group="filing",
        order=46,
        name="Old to new tax form numbers",
        blurb="Type Form 16, 26AS, 15G or 130 and see the matching number under the Income-tax Act, 2025, with what the form is and who files it.",
        keywords=["form 16", "form 130", "26as", "form 168", "15g", "15h", "form 121", "12bb", "form 124", "form 13", "27q", "15ca",
                  "new form numbers", "income-tax rules 2026", "form finder", "renumbered forms"],
        h1="Old to new tax form numbers",
        lede="The Income-tax Act, 2025 and the Income-tax Rules, 2026 renumbered the forms from 1 April 2026: Form 16 is now Form 130. "
             "Type the number you know, old or new, to see its pair.",
        form=fld("q", "Form number", "Like 16, Form 16, 26AS, 15G or 130. You can also type a word like salary or rent.", "16", kind="text"),
        script="t/form-find.js",
        example={"q": "16"},
        layout="stack",
        out_title="Matching forms",
        empty="Enter a form number to see its old or new pair. The full list is below.",
        sections=[
            ("Which number do I use?", "<p>Old numbers still appear on your documents for tax year 2025-26 and earlier: your 2025-26 salary "
             "certificate is Form 16, and Form 26AS and Forms 15G and 15H apply to those years. The new numbers apply from 1 April 2026, "
             "which is tax year 2026-27. For a year before that, use the form numbers printed on your own papers.</p>"),
            ("All the forms", table),
            ("Questions", ui.faq([
                ("Is a form from before April 2026 still valid?", "For tax year 2025-26 and earlier the old forms apply. The new numbers start with tax year 2026-27."),
                ("Why does a row say Check?", "It means this site’s own pages do not agree on, or do not name, that detail. Open the source link or look at the form on the e-filing portal."),
                ("Is this list complete?", "No. It holds only the forms this site already explains. The Income-tax Rules, 2026 changed more."),
                ("Do the section numbers also change?", "Yes. See the " + ui.tool("sections", "section finder") + " for 80C, 80D and the rest (now sections 123 to 154)."),
            ])),
        ],
        sources=[("Income-tax Rules, 2026, as notified on 20 March 2026 (PDF)", R26),
                 ("Income Tax Department: Form 130 FAQs (Form 130 replaces Form 16)", ITD + "form-130-faqs"),
                 ("Income Tax Department: Form 121 FAQs", ITD + "form-121-faqs")],
        verified="2026-12-15",
        assume="Information, not advice. A guide to numbers, not a copy of any form. Check the form itself on the e-filing portal before you file it.",
        css=".ff-wrap{overflow-x:auto}.ff-tab{width:100%;border-collapse:collapse;font-size:.92rem}"
            ".ff-tab th,.ff-tab td{border-bottom:1px solid var(--rule);padding:.45rem .5rem;text-align:left;vertical-align:top}"
            ".ff-chk{color:var(--accText);font-size:.85rem}.ff-m{border-left:4px solid var(--rule);padding:.4rem .8rem;margin:.5rem 0;background:var(--face)}"
            ".ff-m p{margin:.2rem 0}",
    )]
