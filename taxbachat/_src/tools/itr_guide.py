"""What to type where: a return-filling checklist for ITR-1 and ITR-2. static/t/itrg-core.js maps the figures to
lines (TB.itrg.build, tested in tests/itr_guide.json); static/t/itrg-page.js fills the form from what other tools
saved in this browser and keeps the ticks. See _src/TOOLS.md."""

CSS = """
.itrg-h{margin:0 0 14px;font-size:15px;line-height:1.5}
.itrg-c{color:var(--muted);margin-left:6px}
.itrg-h .lnk{min-height:32px;font-size:14px}
.itrg-s{margin:18px 0 0}
.itrg-s h3{margin:0 0 4px;font-size:17px;letter-spacing:-.01em;padding-bottom:4px;border-bottom:2px solid var(--ink)}
.itrg-l{list-style:none;margin:0;padding:0}
.itrg-l li{padding:9px 0;border-bottom:1px solid var(--hair)}
.itrg-l label{display:flex;gap:12px;align-items:flex-start;cursor:pointer}
.itrg-l input{margin-top:4px;width:20px;height:20px;flex:none}
.itrg-b{display:flex;flex-wrap:wrap;justify-content:space-between;gap:2px 16px;flex:1}
.itrg-t{flex:1 1 280px}
.itrg-a{font-weight:700;font-variant-numeric:tabular-nums}
.itrg-n{margin:2px 0 0 32px;font-size:13.5px;color:var(--muted)}
.y26-c{display:flex;width:100%;gap:10px;align-items:center;min-height:44px;cursor:pointer}
.y26-c input{width:20px;height:20px;flex:none}
.y26-l{padding-inline-start:24px}
.y26-l li{margin:0 0 10px}
.itrg-l input:checked~.itrg-b{opacity:.55}
@media print{#tf,.lede,.tprose,.tsrc,.trel,.tnear,.crumb,.tfav,.tb-priv{display:none!important}.itrg-h .lnk{display:none}.itrg-l li{break-inside:avoid}}
"""


# ---- BEGIN round-92 E22: tax year 2026-27, the first return under the 2025 Act. English only.
# FORMS_OUT: read on incometax.gov.in on FORMS_CHECKED: the download page's newest choice is AY 2026-27 (income of
# 2025-26), and Latest News (January to December 2026) announces no return form for tax year 2026-27. When the forms come
# out, rewrite _notice() and the first step (STALE_TEXT in build.py has the reminder).
FORMS_CHECKED = "27 December 2026"


def _notice(ui):
    return (f'<p class="hint" lang="en-IN"><b>The return forms for tax year 2026-27 are not out yet.</b> On {FORMS_CHECKED} the '
            "e-filing portal had none. See "
            # index.html: the steps are on the English page only, and the Hindi build would turn the plain link into its own page's.
            f'<a hreflang="en-IN" href="{ui.BASE}itr-filing-guide/index.html#first-return">what you can do now, step by step</a>.</p>')


def _first_return(ui):
    from config import DEADLINES as D
    A = ui.tool
    kinds = [("sal", "Salary or pension"), ("os", "Interest or dividends"), ("house", "Rent from a house"),
             ("cg", "Sold shares, funds, property or gold"), ("biz", "Business or freelance work"),
             ("abroad", "Assets or income abroad")]
    pick = "".join(f'<label class="y26-c"><input type="checkbox" data-y="{k}"> {t}</label>' for k, t in kinds)
    li = lambda b, t, f="": f'<li{f" data-for={chr(34)}{f}{chr(34)}" if f else ""}><b>{b}.</b> {t}</li>'
    steps = "".join([
        li("Pay any advance tax still due", ui.until(D["mar15"]["iso"], f"The last instalment for this year is due by {D['mar15']['long']}. ",
                                                          f"The last instalment was due by {D['mar15']['long']}. Pay what is left before you file. ") +
           f"The {A('advance-tax-calculator', 'advance tax calculator')} works it out."),
        li("Get Form 130 from each employer", "It replaces Form 16. Each employer you worked for in the year gives one, by 15 June 2027 (rule 215).", "sal"),
        li("Collect your interest and dividend papers", "Bank interest certificates, and Form 131 (it replaces Form 16A) where tax was cut.", "os"),
        li("Add up the rent", "You need the rent received, the municipal tax you paid and the loan’s interest certificate. "
           f"Use the {A('rental-income-tax-calculator', 'rental income calculator')}.", "house"),
        li("Work out your gains", "Get the broker’s or fund’s statement, or the sale and purchase deeds. "
           f"Use the {A('capital-gains-statement-analyser', 'statement analyser')} or the {A('property-capital-gains-calculator', 'property gains calculator')}.", "cg"),
        li("Close your books for the year", f"Check whether you need an audit with the {A('tax-audit-checker', 'tax audit checker')}.", "biz"),
        li("List what you hold abroad", "Accounts, shares and other assets outside India, and income from them. Rule 164 does not let you use ITR-1 or ITR-4 with these.", "abroad"),
        li("Match everything with Form 168", "It is the yearly statement on the e-filing portal of the tax cut and paid in your name (rule 245). "
           "Compare each payer, amount and tax with your own papers. If one is wrong or missing, ask the payer to correct it before you file. "
           f"The {A('tds-reconciliation', 'TDS matching tool')} compares the lists."),
        li("Check that the forms are out", f"On {FORMS_CHECKED} the portal’s download page went up to “Assessment Year 2026-27”. That is for income of 2025-26: "
           "<b>do not use it for tax year 2026-27</b>. We found no date for the new forms."),
        li("Pick your form", "Rule 164 of the Income-tax Rules, 2026, as first notified, already says who uses which form this year: ITR-1 to ITR-4 for individuals. "
           f"What the forms ask is not known yet. The {A('which-itr-form', 'ITR form finder')} helps you choose; check it against the form when it is out."),
        li("Check before you submit", f"Go through the {A('pre-filing-checklist', 'pre-filing checklist')} and pay any tax still due."),
        li("File on time", f"The last date is {D['itr']['long']} for most people (section 263(1)). The date for filing to open is not announced.", "!biz"),
        li("File on time", f"With business or professional income and no audit, the last date is {D['itrbiz']['long']} (section 263(1), as changed by the "
           "Finance Act, 2026). It is later if your accounts must be audited.", "biz"),
        li("Verify the return", "An unverified return does not count as filed. The portal now allows 30 days after filing; check that this still holds in 2027."),
    ])
    return (f'<div id="y26"><p><b>The return forms for tax year 2026-27 (1 April 2026 to 31 March 2027) were not on the e-filing portal on {FORMS_CHECKED}.</b> '
            "You file in 2027. Most of the work can be done before the forms come out.</p>"
            f'<fieldset class="fs" id="y26-pick" hidden><legend>What did you have in the year?</legend>{pick}'
            '<p class="small" id="y26-n" role="status"></p></fieldset>'
            f'<ol class="y26-l">{steps}</ol>'
            "<p class=\"small\">Returns for 2025-26 and earlier years stay on the old forms (rule 164(14)). Your ticks here are not saved.</p></div>")
# ---- END round-92 E22


def tools(ui):
    fld, seg, sel, chk, fs, opt = ui.fld, ui.seg, ui.sel, ui.chk, ui.fs, ui.opt
    A = ui.tool
    years = [("2026-27", "2026-27"), ("2025-26", "2025-26"), ("2024-25", "2024-25"), ("2023-24", "2023-24")]
    form = (
        _notice(ui)  # round-92 E22
        + '<p class="small" id="itrg-fill" role="status" hidden></p>'
        + fs("You and the year",
             sel("year", "Tax year", years, "1 April to 31 March. Tax year 2026-27 is filed in 2027.", pick="2026-27")
             + fld("age", "Your age on 31 March", "60 and 80 change the old regime", "35", p="age")
             + seg("res", "Where you live for tax", [("res", "Resident"), ("nr", "Non-resident")], p="res")
             + seg("regime", "Regime you will choose", [("new", "New"), ("old", "Old")], p="regime")
             + seg("hp", "House properties you own", [("0", "None"), ("1", "One"), ("2", "Two"), ("3", "Three or more")],
                   "Counted for the form choice")
             + chk("fa", "I hold assets or earn income abroad")
             + chk("biz", "I have business or professional income")
             + sel("bizkind", "How that income is worked out",
                   [("books", "From regular accounts (books)"), ("pres", "Presumptive scheme: section 58 (old 44AD, 44ADA or 44AE)")],
                   "Presumptive income can go in ITR-4; accounts need ITR-3"))
        + fs("Salary",
             fld("salary", "Gross salary for the year", "Form 16 (Form 130 from 2026-27) shows it", "15,00,000", p="salary")
             + fld("hraex", "HRA exemption", f"Tax-free HRA, old regime only. The {A('hra-calculator', 'HRA calculator')} works it out.")
             + fld("lta", "Leave travel allowance that is tax-free", "Old regime only")
             + fld("oexempt", "Other tax-free allowances", "Children’s education, hostel and the like, old regime only")
             + fld("pt", "Professional tax", "Up to ₹2,500, old regime only")
             + fld("enps", "Your employer’s NPS contribution", "Part of your gross salary")
             + fld("basic", "Basic pay plus DA for the year", "Caps employer NPS. Blank: half the salary.", p="basic")
             + seg("emp", "Your employer", [("pvt", "Private or other"), ("govt", "Government")]))
        + opt("House property",
              fld("home", "Interest on the home you live in", "Old regime only, up to ₹2 lakh", p="home")
              + fld("lrent", "Rent from a let-out home")
              + fld("mtax", "Municipal tax on it")
              + fld("lint", "Interest on the let-out home’s loan"))
        + opt("Interest, dividends and other income",
              fld("sav", "Savings account interest") + fld("fd", "Interest on deposits and bonds")
              + fld("div", "Dividends") + fld("fpen", "Family pension") + fld("oth", "Any other income")
              + fld("lottery", "Lottery and online-game winnings"))
        + opt("Capital gains",
              fld("stcg111a", "Short-term gains on listed shares and equity funds")
              + fld("ltcg112a", "Long-term gains on listed shares and equity funds")
              + fld("ltcg112", "Other long-term gains")
              + fld("ltcg112idx", "Long-term gains with indexation", "Land or buildings bought before 23 July 2024")
              + fld("stcgslab", "Other short-term gains taxed at slab rates")
              + fld("vda", "Crypto and other virtual digital assets"),
              "Gains after this year’s losses. The Capital gains statement analyser can total them.")
        + opt("Deductions",
              fld("c80", "80C (now 123)") + fld("nps1b", "Your own NPS, 80CCD(1B) (now 124)")
              + fld("d80", "Health insurance for you, 80D (now 126)") + fld("d80p", "Health insurance for parents, 80D")
              + chk("parsen", "A parent is 60 or older")
              + fld("e80", "Education-loan interest, 80E (now section 129)") + fld("g80", "Donations you can deduct, 80G (now section 133)")
              + fld("odd", "Other old-regime deductions") + fld("dboth", "Deductions both regimes allow"),
              "The last two groups are old regime only, apart from the last line.")
        + opt("Tax already paid",
              fld("tds", "TDS", "Salary and other income") + fld("tcs", "TCS") + fld("adv", "Advance tax and self-assessment tax"))
    )
    forms = ui.table(["", "ITR-1", "ITR-2"], [
        ["Salary", "Yes, in its income details", "Schedule S"],
        ["House property", "Up to two properties", "Schedule HP"],
        ["Capital gains", "Only long-term gains on shares and equity funds up to ₹1.25 lakh", "Schedule CG, and Schedule 112A for listed shares"],
        ["Other sources", "In its income details", "Schedule OS"],
        ["Deductions", "Chapter VI-A block", "Schedule VI-A"],
        ["Tax and total income", "Its computation block", "Part B-TI and Part B-TTI"],
        ["Tax paid", "TDS and tax paid blocks", "Schedules TDS1, TDS2, TCS and tax paid"]])
    return [dict(
        slug="itr-filing-guide",
        group="filing",
        order=6,
        name="What to type where: return filing guide",
        blurb="Your figures turned into a line-by-line checklist for ITR-1 or ITR-2, with where each came from and what to check it against.",
        desc="What to type where: return filing guide turning your figures into a line-by-line ITR-1 or ITR-2 "
             "checklist, with each one’s source and what to check it against.",
        keywords=["itr filing", "how to fill itr", "schedule s", "schedule hp", "schedule cg", "schedule vi-a", "part b-ti", "form 16 to itr",
                  "return checklist", "what to enter in itr", "itr-1", "itr-2"],
        h1="What to type where: return filing guide",
        lede="Enter your figures, or open the calculators you used before and this page fills itself in from what your browser "
             "saved. You get the form that fits, then a checklist of the lines to fill in it, with the amount, where the "
             "figure came from and what to check it against. It is a checklist to help you fill the return yourself, not the return.",
        form=form,
        script="t/itrg-page.js",
        scripts=("t/fguide-lib.js", "t/allow-common.js", "t/itrg-core.js", "t/itr-path-2627.js"),
        example={"year": "2025-26", "age": "34", "res": "res", "regime": "old", "hp": "1", "salary": "1800000", "hraex": "120000",
                 "pt": "2500", "home": "200000", "fd": "40000", "ltcg112a": "90000", "c80": "150000", "d80": "25000", "tds": "140000"},
        layout="stack",
        out_title="Your checklist",
        empty="Enter your salary and other income to see your checklist.",
        css=CSS,
        ids={"Your first return under the new Act: tax year 2026-27": "first-return"},  # round-92 E22
        sections=[
            ("Your first return under the new Act: tax year 2026-27", _first_return(ui)),  # round-92 E22
            ("How to use it", ui.steps([
                ("Fill the page", f"Your {A('income-tax-calculator', 'income tax calculator')}, {A('hra-calculator', 'HRA')} and "
                 f"{A('home-loan-tax-calculator', 'home-loan')} figures, and a Form 16 kept on the {A('form-16-reader', 'Form 16 reader')}, "
                 "are read from this browser. Nothing is sent anywhere."),
                ("Open the return on the portal", f"Use the form the page names. If unsure, the {A('which-itr-form', 'ITR form finder')} gives its reasons."),
                ("Tick each line as you enter it", "Compare it with the document in “check against”: Form 16 Part B, Form 26AS or the AIS. "
                 f"The {A('check-ais-and-form-26as', 'AIS and Form 26AS guide')} shows where to find them."),
                ("Print it or take it to a spreadsheet", "Use Print for a paper copy and Download CSV or Excel for a sheet. Your ticks stay in this browser."),
            ])),
            ("Where each kind of figure goes", f"<p>The portal’s forms change every year, so treat this as a map, not a promise of exact names.</p>{forms}"),
            ("Filing after the delay is condoned", '<div id="after-condonation">' + ui.steps([
                ("Ask for condonation first", "Missed the deadline for a return claiming a refund or carrying a loss forward? In genuine hardship "
                 "you can ask for condonation of the delay under section 119(2)(b) of the Income-tax Act, 1961."),
                ("Wait for approval", "File only after the request is approved. The portal’s manual says: “Please ensure that the condonation "
                 f"request is approved before filing ITR”. For a return you are still in time for, see the {A('belated-return-2025-26', 'belated return page')}."),
                ("Choose the right filing type", "Pick “u/s 139(9A) - After Condonation of delay u/s 119(2)(b)”. This return can be filed "
                 "through the offline utility only."),
                ("Enter the order details", "In the utility’s filing information, enter the Document Identification Number (DIN) and the date "
                 "of the condonation order."),
            ]) + '</div>'),
            ("What this page does not do", ui.bullets([
                "It is not the return and does not file anything. Field labels on the portal may differ from the plain words used here.",
                "Section numbers are shown as the 1961 Act number and the 2025 Act number only where this site has confirmed the new one. For the rest it says so; use the portal’s list.",
                "Tax for tax year 2026-27 is filed in 2027 on forms notified under the Income-tax Rules, 2026. They were not out when this page was checked, so lines follow the latest forms (for income of 2025-26). Check each line against the form you open.",
                "ITR-3 and ITR-4 (business and professional income) are not covered. Use the form finder.",
                f"Not sure which year your income belongs to, or what “AY” means? See {A('tax-year-converter', 'Which year is it?')}",
            ])),
            ("Questions", ui.faq([
                ("Does the portal fill some of this for me?", "Often it pre-fills salary, interest, TDS and some gains from your Form 26AS and AIS. Compare what it filled with the figures here; if they differ, find out why before you submit."),
                ("Why is my tax different from the portal’s?", f"The usual causes are a missed income line, an allowance the new regime does not allow and a rule this page simplifies. The {A('tax-notice-risk-checker', 'notice risk checker')} and the {A('pre-filing-checklist', 'pre-filing checklist')} help you find out which."),
                ("Where are my ticks kept?", "Only in this browser, on this device. Clear them with the link above the list."),
            ])),
        ],
        sources=[("Income Tax Department: return form downloads (newest choice on 27 December 2026: AY 2026-27)", "https://www.incometax.gov.in/iec/foportal/downloads/income-tax-returns"),  # round-92 E22
                 ("Income Tax Department: e-filing portal, return forms and utilities", "https://www.incometax.gov.in/iec/foportal/"),
                 ("Income Tax Department: ITR-1 (Sahaj) FAQs (who can use it, up to two house properties)", "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/ITR1-FAQ"),
                 ("Income Tax Department: ITR-4 (Sugam) FAQs (who can use it, 44AD, 44ADA and 44AE)", "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/itr%204-faqs"),
                 ("Income Tax Department: e-verify your return FAQs (30 days to verify)", "https://www.incometax.gov.in/iec/foportal/help/e-filing-e-verify-your-return-faq"),
                 ("Income Tax Department: user manual on filing a return after condonation of delay (119(2)(b), 139(9A))", "https://www.incometax.gov.in/iec/foportal/help/raise-e-filing-service-requests-um"),
                 ("Income-tax Act, 2025 on India Code", "https://www.indiacode.nic.in/")],
        verified="2026-12-27",
        assume="Information, not advice. A checklist to help you fill your return yourself, built only from what you enter. Field labels, schedule names and section numbers on the portal may differ; verify each line on the form you open.",
    )]
