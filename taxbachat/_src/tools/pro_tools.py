"""Tools for HR teams, CAs and website owners: an embeddable deadline countdown, a bulk salary tax calculator and an
employee tax briefing pack. See _src/TOOLS.md."""
import importlib

import config as C

CHECKED = "2026-12-10"
EMBED = "embed/next-deadline/"

SAMPLE_HEAD = ["name", "gross salary", "basic", "HRA received", "rent", "80C", "80D", "NPS employee", "employer NPS",
               "home loan interest", "age", "metro yes/no"]
SAMPLE = [
    ["Meera Iyer", "600000", "240000", "96000", "0", "0", "0", "0", "0", "0", "27", "no"],
    ["\"Rao, Kiran\"", "1500000", "600000", "300000", "0", "0", "0", "0", "0", "0", "34", "yes"],
    ["Sunita Desai", "1800000", "720000", "360000", "300000", "150000", "25000", "50000", "100000", "0", "34", "yes"],
    ["Arjun Nair", "2000000", "1000000", "500000", "600000", "150000", "25000", "50000", "0", "200000", "40", "yes"],
    ["\"Pooja \"\"PJ\"\" Shah\"", "\"12,50,000\"", "\"5,00,000\"", "\"2,00,000\"", "\"1,80,000\"", "\"1,50,000\"", "25000", "", "", "",
     "31", "no"],
    ["Harish Kulkarni", "1200000", "480000", "240000", "", "300000", "80000", "80000", "", "", "65", "no"],
    ["Latha Menon", "3000000", "1200000", "600000", "480000", "150000", "25000", "50000", "168000", "0", "45", "yes"],
]


def _tc():
    return importlib.import_module("tools.tax_calendar")


def deadline_data():
    """The same dated items as the calendar page, without approximate dates. Monthly TDS and GST dates are added
    for the business audience only."""
    tc = _tc()
    out = []
    for x in tc.items():
        if x["approx"]:
            continue
        out.append(dict(iso=x["iso"], id=x["id"], t=x["title"], who=x["who"], st=x["status"]))
    for e in tc.monthly_events():
        who = ["biz"] if e["id"].startswith(("tds-", "tcs-")) else ["gst"]
        out.append(dict(iso=e["iso"], id=e["id"], t=e["title"], who=who, st="set", m=1))
    out.sort(key=lambda d: (d["iso"], d["id"]))
    return dict(checked=tc.CHECKED, items=out)


def _csv(rows):
    return "\r\n".join(",".join(r) for r in rows) + "\r\n"


def files(ui):
    return [("bulk-tax-calculator-sample/employees-sample.csv", _csv([SAMPLE_HEAD] + SAMPLE))]


EMBED_CSS = """
body>div.w,body>footer,body>header,.skip,.skiplink{display:none!important}
:root{--eb:#fff;--ei:#1b1f24;--em:#58616b;--er:#d9dde2;--ea:#a23f08;--ec:#f3f5f7}
@media (prefers-color-scheme:dark){:root{--eb:#15181d;--ei:#eceff2;--em:#a3acb6;--er:#323841;--ea:#ff9d62;--ec:#1f242b}}
html,body{background:var(--eb)!important;color:var(--ei);margin:0;padding:0}
main.w{max-width:none;margin:0;padding:10px 12px}
.ed{font:15px/1.4 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:var(--ei)}
.ed-l{list-style:none;margin:0;padding:0;display:grid;gap:8px}
.ed-i{display:grid;grid-template-columns:64px 1fr;gap:10px;align-items:center;background:var(--ec);border:1px solid var(--er);border-radius:8px;padding:8px 10px}
.ed-d{text-align:center;line-height:1.1}
.ed-d b{display:block;font-size:26px;font-weight:700;color:var(--ea)}
.ed-d span{font-size:12px;color:var(--em)}
.ed-t{font-weight:600;font-size:14px;overflow-wrap:anywhere}
.ed-s{font-size:12.5px;color:var(--em)}
.ed-f{margin:8px 0 0;font-size:12px;color:var(--em);display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap}
.ed-f a{color:var(--ea);font-weight:600;text-decoration:none}
.ed-f a:hover{text-decoration:underline}
.ed-h{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;margin:0;padding:0;border:0}
.ed-n{padding:10px;border:1px solid var(--er);border-radius:8px}
"""

WIDGET_CSS = """
.pt-w-f{display:grid;grid-template-columns:1fr 1fr;gap:12px}
@media (max-width:520px){.pt-w-f{grid-template-columns:1fr}}
.pt-h{font-size:1rem;margin:16px 0 6px}
.pt-prev{border:1px dashed var(--rule);border-radius:8px;padding:8px;max-width:440px}
.pt-prev iframe{width:100%;border:0;display:block;background:transparent}
.pt-code{width:100%;font:13px/1.4 ui-monospace,Menlo,Consolas,monospace;background:var(--paper);color:var(--ink);border:1px solid var(--rule);border-radius:8px;padding:8px;box-sizing:border-box}
"""


def pages(ui):
    site = ui.SITE + "/"
    embed_body = (
        '<div class="ed" id="ed"><h1 class="ed-h">Next income tax deadline</h1><ol class="ed-l" id="ed-l"></ol>'
        '<p class="ed-f"><span id="ed-c">Income tax deadlines</span>'
        f'<a href="{site}calendar/" target="_blank" rel="noopener">TaxBachat</a></p></div>'
        '<noscript><p class="ed-n">This countdown needs JavaScript. See the '
        f'<a href="{site}calendar/" target="_blank" rel="noopener">TaxBachat tax calendar</a>.</p></noscript>'
    )
    embed = dict(rel=EMBED, title="Next income tax deadline | TaxBachat embed",
                 desc="A small countdown to the next income tax deadline, made to sit inside another page.",
                 body=embed_body, scripts=("t/pt-embed.js",), css=EMBED_CSS, data=deadline_data(),
                 head='<meta name="robots" content="noindex">')

    widget_body = (
        f'<article class="bp">{ui.crumb((None, "Deadline widget"))}'
        '<h1>Next tax deadline widget for your website</h1>'
        '<p class="lede">Put a live countdown to the next income tax deadline on your intranet, blog or client portal. '
        'Pick who it is for, copy one line of HTML and paste it in. It updates itself as dates pass.</p>'
        '<section class="plate pt-w" id="pt-w">'
        '<div class="pt-w-f">'
        '<div class="fld"><label for="pt-who">Who is it for</label><select id="pt-who">'
        '<option value="salaried">Salaried people</option><option value="business">Business owners and freelancers</option>'
        '<option value="senior">Senior citizens</option><option value="all">Everyone</option></select></div>'
        '<div class="fld"><label for="pt-n">How many deadlines</label><select id="pt-n">'
        '<option value="1">1</option><option value="2" selected>2</option><option value="3">3</option></select></div>'
        '</div>'
        '<h2 class="pt-h">Preview</h2>'
        '<div class="pt-prev"><iframe id="pt-frame" title="Preview of the deadline widget"></iframe></div>'
        '<h2 class="pt-h">Copy this into your page</h2>'
        '<textarea id="pt-code" class="pt-code" rows="5" readonly spellcheck="false" aria-label="Embed code"></textarea>'
        '<div class="acts2"><button type="button" class="btn" id="pt-copy">Copy the code</button>'
        '<span class="small" id="pt-ok" role="status"></span></div>'
        '</section>'
        '<section class="sp"><h2>How it works</h2>'
        + ui.bullets([
            "The countdown is worked out in your visitor’s browser from today’s date, so it is right on the day.",
            "It uses the same dates as the " + ui.tool("calendar", "TaxBachat tax calendar") + ". Dates that are only usual, "
            "or set by an employer (such as when proofs are asked for), are left out.",
            "No cookies, no tracking and no sign-up. The widget loads one small page from this site and makes no other requests.",
            "It follows the visitor’s light or dark setting and works inside any iframe. Give the frame a fixed height, "
            "as the code above does, so the page does not jump.",
            "When the government extends a due date we update the dates here, and every widget picks up the change. "
            "Treat it as a reminder and confirm on the <a href=\"https://www.incometax.gov.in/\" rel=\"noopener\">e-filing portal</a>."])
        + '</section>'
        '<section class="sp"><h2>Options</h2>'
        + ui.table(["Setting", "Values", "What it does"],
                   [["who", "salaried, business, senior, all", "Which deadlines to show. Business adds monthly TDS and GST dates."],
                    ["n", "1, 2 or 3", "How many upcoming deadlines to list."]])
        + '</section>'
        '<p class="small">Information, not advice. The widget shows dates as a reminder: check them with the department '
        'or a chartered accountant before you rely on one.</p></article>'
    )
    widget = dict(rel="deadline-widget/", title="Next tax deadline widget: add a countdown to your website | TaxBachat",
                  desc="A free, copy-and-paste countdown to the next income tax deadline for salaried people, business owners "
                       "and seniors. No cookies, no tracking.",
                  body=widget_body, scripts=("t/pt-widget.js",), css=WIDGET_CSS, data=dict(embed=EMBED))
    return [embed, widget]


# ---------------------------------------------------------------- bulk tax calculator
BULK_CSS = """
.pt-drop{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:8px 0}
.pt-drop input[type=file]{max-width:100%}
.pt-ta{width:100%;box-sizing:border-box;font:13px/1.4 ui-monospace,Menlo,Consolas,monospace;background:var(--paper);color:var(--ink);border:1px solid var(--rule);border-radius:8px;padding:8px;white-space:pre;overflow:auto}
.pt-err td:first-child{color:var(--red)}
.pt-sec{margin:14px 0 4px;font-size:1rem}
"""


def bulk(ui):
    E, sel = ui.E, ui.sel
    cols = ui.table(
        ["Column", "What to put in it", "Used for"],
        [["name or id", "Employee name or code. Anything that helps you find the row.", "Labels the row"],
         ["gross salary", "Gross salary for the year, in rupees, including the employer’s NPS contribution. Required.", "Both regimes"],
         ["basic", "Basic pay (plus DA that counts for retirement) for the year.", "HRA exemption, employer NPS limit"],
         ["HRA received", "House rent allowance for the year.", "Old regime HRA exemption"],
         ["rent", "Rent actually paid in the year.", "Old regime HRA exemption"],
         ["80C", "Provident fund, ELSS, life insurance and other 80C payments (section 123 of the 2025 Act). Capped at ₹1,50,000.", "Old regime"],
         ["80D", "Health insurance premium for self and family (section 126 of the 2025 Act). Capped at ₹25,000, or ₹50,000 from age 60.", "Old regime"],
         ["parents 80D (optional)", "Optional column. Health insurance premium for the employee’s parents, a separate limit: ₹25,000, or ₹50,000 if a parent is 60 or older (add a “parent 60 or older yes/no” column). Without these columns nothing is claimed for parents.", "Old regime"],
         ["NPS employee", "The employee’s own NPS contribution: ₹50,000 under 80CCD(1B); more counts under 80CCD(1), up to 10% of basic, within the 80C limit.", "Old regime"],
         ["employer NPS", "Employer’s NPS contribution. Allowed up to 14% of basic in the new regime and 10% in the old.", "Both regimes"],
         ["home loan interest", "Interest on a home you live in. Capped at ₹2,00,000.", "Old regime"],
         ["age", "Age on 31 March 2027. Blank is treated as under 60.", "Old regime slabs and 80D"],
         ["metro yes/no", "Yes if the employee lives in Mumbai, Delhi, Kolkata, Chennai, Bengaluru, Hyderabad, Pune or Ahmedabad.", "HRA: 50% of basic, else 40%"]])
    form = (
        '<div class="fld ar"><label for="csv">Paste your rows<small>First row is the column names. Commas, tabs '
        '(straight from Excel) and quoted numbers like "12,50,000" all work. Up to 2,000 rows.</small></label>'
        '<textarea id="csv" class="pt-ta" rows="10" data-noshare data-nosave spellcheck="false" wrap="off" '
        'placeholder="name,gross salary,basic,HRA received,rent,80C,80D,NPS employee,employer NPS,home loan interest,age,metro yes/no"></textarea></div>'
        '<div class="pt-drop"><label>Or pick a CSV file <input type="file" class="pt-file" accept=".csv,.tsv,.txt,text/csv"></label>'
        '<button type="button" class="btn ghost pt-sample">Fill with sample rows</button>'
        f'<a class="btn ghost" href="{ui.BASE}bulk-tax-calculator-sample/employees-sample.csv" download>Download sample CSV</a></div>'
        '<p class="small">The file is read in your browser. Nothing is uploaded, saved or sent anywhere, and the rows are '
        'forgotten when you close the page. In Excel, use File, Save As, CSV.</p>'
        + sel("sort", "Sort the results by",
              [("file", "Order in your file"), ("name", "Name, A to Z"), ("gross", "Gross salary, highest first"),
               ("tax", "Tax payable, highest first"), ("saving", "Saving from the better regime, highest first"),
               ("tds", "Monthly TDS, highest first")], pick="file")
    )
    return [dict(
        slug="bulk-tax-calculator",
        group="salary", also=["tax", "business"], order=40,
        name="Bulk tax calculator for HR and CAs",
        blurb="Paste or load a CSV of salaries to get every employee’s tax in both regimes, the better regime and monthly TDS.",
        keywords=["bulk", "hr", "payroll", "csv", "excel", "group", "tds", "employees", "ca", "regime"],
        h1="Bulk tax calculator: a whole payroll at once",
        lede="Paste a table of salaries, or load a CSV file, and see each person’s tax in the old and new regime, which is "
             "cheaper, how much it saves and the monthly TDS. Then download the results as CSV or Excel. "
             "Everything stays in your browser.",
        form=form,
        script="t/pt-bulk.js",
        layout="stack",
        empty="Add your rows (paste them in) to see the results.",
        out_title="Tax year 2026-27, every row",
        example={"csv": "name,gross salary,basic,HRA received,rent,80C,80D,NPS employee,employer NPS,home loan interest,age,metro yes/no\n"
                        "Asha,1500000,600000,300000,0,0,0,0,0,0,34,yes\nBen,2000000,1000000,500000,600000,150000,25000,50000,0,200000,40,yes"},
        data=dict(head=SAMPLE_HEAD, rows=[[c.strip('"').replace('""', '"') for c in r] for r in SAMPLE],
                  sample=_csv([SAMPLE_HEAD] + SAMPLE)),
        css=BULK_CSS,
        related=["choose-the-cheaper-regime", "hra-exemption", "employer-nps-contribution", "section-80c", "health-insurance-80d"],
        sections=[
            ("The columns", f"<p>Use one row per employee and a header row with these names. Other names that mean the "
                            f"same thing (for example “employee id”, “basic pay”, “age”) are recognised too. Amounts are for the "
                            f"whole year. Blank cells count as zero.</p>{cols}"),
            ("What the sums assume", ui.bullets([
                "Income tax comes from the same engine as the " + ui.tool("old-vs-new", "old vs new regime calculator") + ": slabs, rebate, "
                "surcharge, marginal relief and 4% cess for tax year 2026-27.",
                "The only income is salary. Other income, capital gains, a second employer and perquisites are not here.",
                "New regime: the ₹75,000 standard deduction and the employer’s NPS contribution (up to 14% of basic). Nothing else.",
                "Old regime: the ₹50,000 standard deduction, the HRA exemption (least of HRA received, rent minus 10% of basic, "
                "and 50% or 40% of basic), 80C, 80D, NPS, employer NPS (up to 10% of basic) and home loan interest, "
                "each within its limit. Rows that go over a limit are capped and the note column says so.",
                "Monthly TDS is the tax of the cheaper regime divided by 12, which is what an employer deducts when the "
                "employee picks that regime for the year. Actual TDS depends on the regime each employee declares, the "
                "joining month, bonuses and proofs.",
                "A row with a problem is left out of the totals and listed under the table with its row number."])),
            ("Questions", ui.faq([
                ("Is the data sent anywhere?", "No. The page reads the file with your browser’s file reader and does the "
                 "sums in the page. The rows are not saved, even in this browser, and are not put in the share link."),
                ("My file is .xlsx. What do I do?", "Open it in Excel or Sheets and save a copy as CSV. The page reads "
                 "CSV and tab-separated text, so you can also copy cells from a sheet and paste them in."),
                ("Why does the new regime win for most rows?", "The new regime has lower slabs and no tax up to ₹12 lakh "
                 "of taxable income. The old regime wins when HRA, 80C, home loan interest and the rest add up to a "
                 "large amount. For a gross salary of ₹15 lakh, deductions and exemptions of about ₹5.4 lakh are needed."),
                ("What is the cap on rows?", "2,000 rows. If you paste more, the first 2,000 are calculated and the page says "
                 "how many were left out. Split the file to do the rest."),
            ])),
        ],
        assume="Salary income only, for residents, tax year 2026-27. Limits and rates are those in force for 2026-27.",
        small="Information, not advice. This is an estimate for planning and payroll checks. Final tax depends on each "
              "person’s full income and the proofs they give, so confirm with a chartered accountant before you act.",
        sources=[("Income-tax Act, 2025 on India Code", "https://www.indiacode.nic.in/"),
                 ("Income Tax Department: Form 124 FAQs (declarations to the employer)", "https://www.incometaxindia.gov.in/documents/d/guest/form-124-faqs"),
                 ("Income-tax Rules, 2026, rule 279: house rent allowance", "https://wm.incometaxindia.gov.in/web/guest/w/rule-279-1"),
                 C.NPS_80CCE],
        verified=CHECKED,
    )]


# ---------------------------------------------------------------- employee briefing pack
BRIEF_CSS = """
.pt-brief{background:#fff;color:#111;border:1px solid var(--rule);border-radius:10px;padding:22px 26px;font-size:15px;line-height:1.5;max-width:860px;margin:0 auto}
.pt-brief h2{font-size:1.25rem;margin:0 0 4px;color:#111}
/* the brief is always black on white: beat the looks' result-heading and dark-mode focus colours */
.pt-brief h2,.pt-brief h3{color:#111!important}
.pt-brief :focus-visible{outline-color:#111!important}
.pt-brief h3{font-size:1.02rem;margin:18px 0 6px;color:#111;border-bottom:2px solid #d9dde2;padding-bottom:3px;break-after:avoid}
.pt-brief p,.pt-brief li{color:#111}
.pt-brief .pt-k{color:#555;font-size:.9rem;margin:0 0 10px}
.pt-brief a{color:#8a3504}
.pt-brief table{border-collapse:collapse;width:100%;font-size:.92rem;margin:8px 0}
.pt-brief th,.pt-brief td{border:1px solid #c7ccd2;padding:5px 8px;text-align:left;vertical-align:top}
.pt-brief th{background:#eef0f3}
.pt-brief td.r,.pt-brief th.r{text-align:right}
.pt-brief ul,.pt-brief ol{margin:6px 0 6px 20px;padding:0}
.pt-brief .pt-box{border:1px solid #c7ccd2;border-left:4px solid #b4470f;padding:8px 12px;margin:10px 0;break-inside:avoid}
.pt-brief .pt-foot{font-size:.82rem;color:#444;border-top:1px solid #c7ccd2;margin-top:18px;padding-top:8px}
.pt-brief .pt-pb{break-before:page}
.pt-brief .pt-ck li{list-style:none;margin-left:-18px}
.pt-brief .pt-ck li:before{content:"\\2610\\00a0";}
.pt-brief tr,.pt-brief li{break-inside:avoid}
@media screen{.pt-brief ul:not(.pt-ck) li{margin:6px 0}}
@page{size:A4;margin:12mm}
@media print{
  body>div.w,body>footer,body>header,.skip,.skiplink,.crumb,.bp>h1,.bp>.lede,.tool-in,#tf,.plate.in,.plate.out>*:not(#tx),#tx~*,
  .acts,.acts2,.small,.sp,.rail,.faq,nav{display:none!important}
  .plate,.plate.out,main,main.w,.bp,.tool,.grid,.cols{display:block!important;border:0!important;box-shadow:none!important;padding:0!important;margin:0!important;max-width:none!important;background:#fff!important}
  html,body{background:#fff!important}
  .pt-brief{border:0;border-radius:0;padding:0;max-width:none;font-size:9.5pt;line-height:1.4}
  .pt-brief a{color:#111;text-decoration:none}
}
"""


def brief(ui):
    fld, chk = ui.fld, ui.chk
    form = (
        ui.fs("Your company",
              fld("company", "Company name", "Printed at the top", "Example Pvt Ltd", kind="text")
              + fld("contact", "Who employees should ask", "A team name or email, as you want it printed", "payroll@example.in",
                    kind="text"))
        + ui.fs("Dates",
                ui.date("declare", "Declare regime and investments by", "Leave blank to say “as HR announces”")
                + ui.date("proofs", "Submit proofs by", "The last date for proofs; leave blank to say “as HR announces”"))
        + ui.fs("What your company offers", chk("enps", "Employer NPS contribution")
                + chk("meal", "Meal card or meal vouchers") + chk("lta", "Leave travel allowance (LTA)")
                + chk("car", "Car lease through salary"))
    )
    return [dict(
        slug="employee-tax-briefing-pack",
        group="salary", also=["tax", "business"], order=41,
        name="Employee tax briefing pack for HR",
        blurb="Enter your company’s basics and print a 3 to 4 page briefing: old vs new regime, what to submit by when, documents, deadlines.",
        desc="Employee tax briefing pack for HR: enter your company’s basics and print 3 to 4 pages on old vs new "
             "regime, what to submit by when, documents and deadlines.",
        keywords=["hr", "briefing", "employees", "declaration", "proofs", "investment proof", "form 124", "regime", "print", "handout"],
        h1="Employee tax briefing pack",
        lede="Tell us what your company offers and the proof dates. You get a printable briefing for employees: the two regimes "
             "in plain words, worked examples, what to submit by when, a documents checklist and the deadlines that matter. "
             "No employee data is needed.",
        form=form,
        script="t/pt-brief.js",
        layout="stack",
        out_title="Briefing for employees",
        example={"company": "Example Pvt Ltd", "proofs": "2027-01-31", "enps": "1", "meal": "1"},
        data=dict(deadlines=[d for d in deadline_data()["items"] if "sal" in d["who"] and "m" not in d and d["st"] == "set"]),
        css=BRIEF_CSS,
        related=["choose-the-cheaper-regime", "hra-exemption", "employer-nps-contribution", "meal-vouchers", "leave-travel-allowance",
                 "car-from-your-employer", "section-80c"],
        sections=[
            ("How to use it", ui.steps([
                ("Fill in the basics", "Company name, the dates for declarations and proofs, and what your payroll offers."),
                ("Print or save as PDF", "Use the Print button. The briefing prints on A4 with the rest of the page left out."),
                ("Hand it out", "Send it with the investment declaration window. Add your own policy on top where it differs.")])),
            ("What is in it", ui.bullets([
                "The old and new regime in plain words, with the tax at ₹8 lakh, ₹15 lakh and ₹30 lakh of gross salary worked "
                "out by the " + ui.tool("old-vs-new", "old vs new calculator") + "’s engine.",
                "How much of deductions and exemptions an employee needs before the old regime beats the new one at each salary.",
                "Which declarations to make and which proofs to hand in, and by when.",
                "A documents checklist, key tax dates and links to the free tools on this site."])),
        ],
        assume="The examples are for a resident under 60 with only salary, tax year 2026-27. They are illustrations, "
               "not a figure for any one employee.",
        small="Information, not advice. The briefing explains the rules in general terms; each employee’s tax depends on their own income.",
        sources=[("Income Tax Department: Form 124 FAQs (the declaration that replaced Form 12BB)", "https://www.incometaxindia.gov.in/documents/d/guest/form-124-faqs"),
                 ("Income-tax Act, 2025 on India Code", "https://www.indiacode.nic.in/"),
                 ("Income Tax Department: Form 130 (the salary TDS certificate)", "https://www.incometaxindia.gov.in/documents/d/guest/form-no-130-1")],
        verified=CHECKED,
    )]


def tools(ui):
    return bulk(ui) + brief(ui)
