"""Professional tax planning, step 4: the hub and the full report.

It reads only what steps 1 to 3 saved in this browser (tb-pro, tb-pro-restructure, tb-pro-monthly, tb-pro-family) and joins them.
It works out no tax itself, and does not need the other three pages to exist to build or test.
"""

CSS = (".pr-steps{margin:.2rem 0 1rem;padding:.55rem .8rem;border:1px solid var(--rule);border-radius:6px;background:var(--face);line-height:1.8}"
       ".pr-steps a{white-space:nowrap}.pr-steps a[aria-current=page]{font-weight:700;color:inherit;text-decoration:none;border-bottom:2px solid currentColor}"
       ".pr-sec{margin:1.2rem 0}.pr-in{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:.4rem .9rem;margin:.5rem 0}"
       ".pr-in div{display:flex;justify-content:space-between;gap:.6rem;border-bottom:1px solid var(--hair);padding:.2rem 0}.pr-in dt{color:var(--muted)}.pr-in dd{margin:0;font-weight:600}"
       ".pr-note{color:var(--muted)}.pr-acts,.pr-parts{padding-left:1.3rem}.pr-a{margin:.7rem 0;padding:.5rem .8rem;border-left:4px solid var(--rule);background:var(--face)}"
       ".pr-tick{display:flex;gap:.55rem;align-items:flex-start;font-weight:700;cursor:pointer}.pr-tick input{margin-top:.3rem}"
       ".pr-meta{color:var(--muted);margin:.2rem 0 .1rem 1.7rem}.pr-a p{margin:.25rem 0 .25rem 1.7rem}.pr-done .pr-t{text-decoration:line-through;opacity:.7}"
       ".pr-late{border-left-color:var(--red)}.pr-late .pr-by{color:var(--red);font-weight:600}"
       "@media print{.pr-noprint,.pr-edit,.pr-steps,.pro-steps,#tf{display:none}.pr-late .pr-by{color:inherit}.pr-a{break-inside:avoid;background:none}body.pr-priv .pr-in,body.pr-priv .pr-edit{display:none}}")


def tools(ui):
    form = ui.fs("Printing",
                 ui.chk("priv", "Remove personal details", "Hides your inputs list from this page, the printout and the CSV or Excel file. Action titles and rupee figures stay, and they are worked from your inputs."))
    return [dict(
        slug="professional-tax-planning",
        group="salary",
        order=12,
        name="Professional tax planning: your full report",
        blurb="For salaried people: one report joining your salary restructure, month-by-month plan and family plan, ranked by rupees saved, with dates, documents and a checklist.",
        keywords=["tax planning", "salary tax planning", "tax saving report", "restructure ctc", "tax checklist", "full tax plan", "professional"],
        h1="Professional tax planning: your full report",
        lede="Free, for salaried people, and private: the steps run in your browser and nothing is uploaded. Do steps 1 to 3, then this page joins them into "
             "one report, every action ranked by the rupees it saves, with the date to do it by, the documents to gather and a checklist. It is information, not advice.",
        form=form,
        script="t/pro-report.js",
        scripts=("t/pro-common.js",),
        layout="stack",
        out_title="Your full professional tax plan",
        empty="Do the steps below to build your report.",
        sections=[
            ("How the four steps fit", ui.steps([
                ("Restructure salary", f"{ui.tool('pro-salary-restructuring', 'Step 1')} moves pay between taxable and tax-free parts and collects the inputs the other steps reuse."),
                ("Month by month", f"{ui.tool('pro-monthly-tax-plan', 'Step 2')} spreads the tax and the moves over the months left in the year."),
                ("Family and 3 years", f"{ui.tool('pro-family-multi-year-plan', 'Step 3')} looks at your spouse, parents and the next three years."),
                ("Your full report", "This page. It only reads what the steps saved here, so a step you have not done shows as not done yet."),
            ])),
            ("Where your data lives", "<p>Your inputs and each step’s result are kept in this browser’s own storage, under the names tb-pro, tb-pro-restructure, tb-pro-monthly, tb-pro-family and tb-pro-ticks. "
             "Nothing is sent to a server. Clearing your browser data removes them. Use “Remove personal details” before you print or share the file.</p>"),
            ("Also useful", ui.bullets([
                ui.tool("salary-simulator", "Salary tax-saving simulator") + ": the most you can cut from the tax on your salary",
                ui.tool("payroll-investment-declaration", "Payroll declaration helper") + ": the sheet to give your employer",
                ui.tool("old-vs-new", "Old vs new regime calculator") + ": which regime costs less",
            ])),
            ("Questions", ui.faq([
                ("Why does a step say “not done yet”?", "The step has not saved a result in this browser. Open it, fill it in, and come back."),
                ("Why is the total only an upper figure?", "Each step works its own saving separately, so a move counted in two steps would be counted twice. Check each step’s working."),
                ("Is this tax advice?", "No. It is general information from the rules built into this site. Confirm with your payroll team or a chartered accountant."),
            ])),
        ],
        sources=[("Income Tax Department: e-filing portal", "https://www.incometax.gov.in/iec/foportal/"),
                 ("Income-tax Act, 2025 on India Code", "https://www.indiacode.nic.in/")],
        verified="2026-12-12",
        who=["salaried"],
        assume="Information, not advice, and not from the Income Tax Department or any official body. The report only joins results saved by steps 1 to 3 in this browser; it works out no tax itself.",
        css=CSS,
    )]
