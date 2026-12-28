"""Professional tax planning, step 8: the hub and the full report.

It reads only what the seven steps saved in this browser (tb-pro and tb-pro-restructure, -monthly, -family, -invest, -income, -events, -retire)
and joins them. It works out no tax itself, and does not need the step pages to exist to build or test.
"""
from tools._pro_steps import strip, CSS as STEPS_CSS


CSS = (".pr-sec{margin:1.2rem 0}.pr-in{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:.4rem .9rem;margin:.5rem 0}"
       ".pr-in div{display:flex;justify-content:space-between;gap:.6rem;border-bottom:1px solid var(--hair);padding:.2rem 0}.pr-in dt{color:var(--muted)}.pr-in dd{margin:0;font-weight:600}"
       ".pr-note{color:var(--muted)}.pr-acts,.pr-parts{padding-left:1.3rem}.pr-a{margin:.7rem 0;padding:.5rem .8rem;border-left:4px solid var(--rule);background:var(--face)}"
       ".pr-tick{display:flex;gap:.55rem;align-items:flex-start;font-weight:700;cursor:pointer}.pr-tick input{margin-top:.3rem}"
       ".pr-meta{color:var(--muted);margin:.2rem 0 .1rem 1.7rem}.pr-a p{margin:.25rem 0 .25rem 1.7rem}.pr-done .pr-t{text-decoration:line-through;opacity:.7}"
       ".pr-score{font-size:2rem;font-weight:700}.pr-sc{margin:.4rem 0;padding:.4rem .8rem;border-left:4px solid var(--rule);background:var(--face)}.pr-sc p{margin:.2rem 0}.pr-top{padding:.6rem .9rem;border:2px solid var(--rule);border-radius:var(--r);background:var(--face)}.pr-top ol{margin:.3rem 0 .2rem}.pr-late{border-left-color:var(--red)}.pr-late .pr-by{color:var(--red);font-weight:600}"
       ".pi-box{border:1px solid var(--rule);border-radius:var(--r);padding:.6rem .9rem;margin:1rem 0}.pi-h{font-size:1.17em;margin:.8em 0}.pi-t{width:100%;border-collapse:collapse;margin:.5rem 0}.pi-t th,.pi-t td{text-align:left;padding:.25rem .4rem;border-bottom:1px solid var(--hair);vertical-align:top}.pi-n td{color:var(--muted);font-size:.9em}"
       ".pr-pre{white-space:pre-wrap;word-break:break-word;font:inherit;border-left:4px solid var(--rule);background:var(--face);padding:.6rem .9rem}"
       "@media print{.pi-box,.pr-noprint,.pr-edit,.pr-steps,.pro-steps,#tf{display:none}.pr-top,.pr-sc{break-inside:avoid}.pr-late .pr-by{color:inherit}.pr-a{break-inside:avoid;background:none}body.pr-priv .pr-in,body.pr-priv .pr-edit{display:none}}")


def tools(ui):
    form = ui.fs("Printing",
                 ui.chk("priv", "Remove personal details", "Hides your inputs list from this page, the printout and the CSV or Excel file. Action titles and rupee figures stay, and they are worked from your inputs."))
    form = strip("professional-tax-planning") + form
    return [dict(
        slug="professional-tax-planning",
        group="salary",
        order=12,
        name="Professional tax planning: your full report",
        desc="Professional tax planning: your full report of every step for salaried people, ranked by rupees saved, "
             "with a tax health score, top three actions and dates.",
        blurb="For salaried people: one report joining all your planning steps, ranked by rupees saved, with a tax health score, your top three actions, dates and a calendar file.",
        keywords=["tax planning", "salary tax planning", "tax saving report", "restructure ctc", "tax checklist", "full tax plan", "professional"],
        h1="Professional tax planning: your full report",
        lede="Free, for salaried people, and private: the steps run in your browser and nothing is uploaded. Do steps 1 to 7, then this page joins them into "
             "one report, a tax health score, every action ranked by the rupees it saves, with the date to do it by, the documents to gather and a checklist. It is information, not advice.",
        form=form,
        script="t/pro-report.js",
        scripts=("t/pro-common.js", "t/doc-parse.js", "t/sd-parse.js", "t/sd-ocr.js", "t/pro-import.js"),
        layout="stack",
        out_title="Your full professional tax plan",
        empty="Start with the steps below to build your report.",
        sections=[
            ("How the eight steps fit", ui.steps([
                ("Restructure salary", f"{ui.tool('pro-salary-restructuring', 'Step 1')} moves pay between taxable and tax-free parts and collects the inputs the other steps reuse."),
                ("Month by month", f"{ui.tool('pro-monthly-tax-plan', 'Step 2')} spreads the tax and the moves over the months left in the year."),
                ("Family and 3 years", f"{ui.tool('pro-family-multi-year-plan', 'Step 3')} looks at your spouse, parents and the next three years."),
                ("Where to invest", "Step 4 ranks the tax-saving places for your money by what each saves and what it locks in."),
                ("Other income", "Step 5 covers interest, rent, capital gains and other income beside your salary."),
                ("Life events", "Step 6 looks at a move, a marriage, a baby, a new loan or a job change in the year."),
                ("Retirement", "Step 7 looks at the pension side: NPS, PF and what you could draw later."),
                ("Your full report", "This page. It only reads what the steps saved here, so a step you have not done shows as not done yet."),
            ])),
            ("Fill from your documents and send to HR", "<p>The panel above the report can offer values for the planner’s fields from your saved profile, a Form 16 PDF or a payslip PDF. Each value shows its source and what is saved now, and nothing is saved until you tick it and press Save. "
             "Files are read in this browser; nothing is uploaded. Further down, “Send to HR” builds a plain note with your regime, salary-structure requests, declaration amounts by section and proofs with dates, to copy or download. It is not an official form.</p>"),
            ("Where your data lives", "<p>Your inputs and each step’s result are kept in this browser’s own storage, under the names tb-pro, tb-pro-restructure, tb-pro-monthly, tb-pro-family, tb-pro-invest, tb-pro-income, tb-pro-events, tb-pro-retire, tb-pro-ticks, tb-pro-track and tb-pro-scenarios. "
             "Nothing is sent to a server. Clearing your browser data removes them. Use “Remove personal details” before you print or share the file.</p>"),
            ("Also useful", ui.bullets([
                ui.tool("salary-simulator", "Salary tax-saving simulator") + ": the most you can cut from the tax on your salary",
                ui.tool("payroll-investment-declaration", "Payroll declaration helper") + ": the sheet to give your employer",
                ui.tool("old-vs-new", "Old vs new regime calculator") + ": which regime costs less",
            ])),
            ("Questions", ui.faq([
                ("Why does a step say “not done yet”?", "The step has not saved a result in this browser. Open it, fill it in, and come back."),
                ("Why is the total only an upper figure?", "Each step works its own saving separately, so a move listed in two steps is counted once, but other overlap is possible. Check each step’s working."),
                ("What is the tax health score?", "A 0 to 100 reading of how complete and on time your plan is: regime chosen by comparison, deductions used against their limits, dates kept, risky moves flagged and steps done. It is a guide to what to look at next, not a verdict on your tax."),
                ("Is this tax advice?", "No. It is general information from the rules built into this site. Confirm with your payroll team or a chartered accountant."),
            ])),
        ],
        sources=[("Income Tax Department: e-filing portal", "https://www.incometax.gov.in/iec/foportal/"),
                 ("Income-tax Act, 2025 on India Code", "https://www.indiacode.nic.in/")],
        verified="2026-12-12",
        who=["salaried"],
        assume="Information, not advice, and not from the Income Tax Department or any official body. The report only joins results saved by the steps in this browser; it works out no tax itself.",
        css=CSS + STEPS_CSS,
    )]
