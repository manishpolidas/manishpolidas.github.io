"""Documents: read your Form 16 / Form 130 in the browser, match TDS across Form 16, Form 26AS and the AIS, and keep a
checklist of the papers you need. Nothing is uploaded: files are read on the device. See _src/TOOLS.md."""
import re

from taxjs import F as TJ, rupees

VERIFIED = "2026-12-09"

CSS = """
.doc-priv{margin:0 0 10px;font-size:14.5px}
.doc-pick{border:1px dashed var(--rule);border-radius:var(--r);padding:14px;margin:12px 0 4px}
.doc-pick .doc-file{position:relative;cursor:pointer;width:100%}
.doc-pick .doc-file input{position:absolute;width:1px;height:1px;opacity:0;overflow:hidden}
.doc-pick .doc-file:focus-within{outline:2px solid var(--acc);outline-offset:2px}
.doc-row{display:flex;flex-wrap:wrap;gap:8px 12px;align-items:center;margin-top:10px}
.doc-row input[type=password]{flex:1 1 180px;min-width:0;height:40px;border:1px solid var(--rule);border-radius:var(--r);background:var(--paper);padding:0 12px;font-size:16px;color:var(--ink)}
.doc-status{margin:10px 0 0;font-size:14.5px;min-height:1.4em}
.doc-status.bad{color:var(--red)}
.doc-status b{font-weight:600}
.doc-conf{display:inline-block;margin-left:8px;font-size:11.5px;font-weight:600;padding:0 7px;border-radius:var(--r);border:1px solid currentColor;vertical-align:middle;line-height:1.6}
.doc-conf[data-c=ok]{color:var(--green)}
.doc-conf[data-c=check]{color:var(--accText)}
.doc-conf[data-c=none]{color:var(--muted)}
.doc-paste textarea{min-height:120px}
.doc-paste .btn{margin-top:10px}
.doc-sample{margin:10px 0 0;font-size:14px}
.doc-box{border-left:2px solid var(--ink);padding:2px 0 2px 12px;margin:14px 0 0}
.doc-box b{font-weight:600}
.doc-box p{margin:4px 0 0;font-size:14.5px}
.doc-next{margin:8px 0 0;padding-left:18px;font-size:14.5px}
.doc-next li{margin:4px 0}
.doc-grp{margin:18px 0 0}
.doc-grp h3{font-size:16px;margin:0 0 4px;padding-bottom:4px;border-bottom:2px solid var(--ink)}
.doc-list{list-style:none;margin:0;padding:0}
.doc-list li{border-bottom:1px solid var(--hair)}
.doc-list label{display:grid;grid-template-columns:24px minmax(0,1fr);gap:10px;padding:10px 0;cursor:pointer;min-height:44px}
.doc-list input{width:20px;height:20px;margin:2px 0 0;accent-color:var(--ink);cursor:pointer}
.doc-list b{font-weight:600}
.doc-list small{display:block;font-size:13px;color:var(--muted);margin-top:2px}
.doc-list li.done b{text-decoration:line-through;color:var(--muted)}
.doc-list a{font-size:13px}
.doc-chips{display:flex;flex-wrap:wrap;gap:8px;padding:10px 0 4px}
.doc-chips .fld.ck{display:block;position:relative;padding:0;border:0}
.doc-chips label{display:flex;align-items:center;gap:6px;min-height:44px;padding:0 14px;border:1px solid var(--rule);border-radius:var(--r);background:var(--paper);cursor:pointer}
.doc-chips input[type=checkbox]{position:absolute;inset:0;width:100%;height:100%;opacity:0}
.doc-chips .fld:has(input:checked) label{border-color:var(--ink);box-shadow:inset 0 0 0 1px var(--ink);font-weight:600}
.doc-chips .fld:has(input:checked) label:before{content:"\\2713"/"";color:var(--accText);font-weight:700}
.doc-chips .fld:focus-within label{outline:2px solid var(--acc);outline-offset:2px}
.doc-more summary{flex-wrap:wrap}
.doc-act{margin:12px 0 0;padding:10px 12px;border:1px solid var(--rule);border-radius:var(--r)}
.doc-act>b{display:block;font-weight:600}
.doc-act ul{margin:6px 0 0;padding-left:18px;font-size:14.5px}
.doc-act li{margin:4px 0}
.doc-act.good{border-color:var(--green)}
.doc-tag{display:inline-block;font-size:11.5px;font-weight:600;padding:0 7px;border-radius:var(--r);border:1px solid currentColor;margin-right:6px;line-height:1.6}
.doc-tag.claim{color:var(--green)}
.doc-tag.fix{color:var(--accText)}
.doc-tag.note{color:var(--muted)}
@media print{.doc-pick,.doc-paste,.doc-sample,.doc-keep{display:none!important}}
"""


def ns(h):
    """Fields that hold personal figures are never saved in this browser and never put in a share link."""
    h = re.sub(r"<(input|select|textarea)\b", r"<\1 data-nosave data-noshare", h)
    return h.replace('<div class="seg"', '<div class="seg" data-nosave data-noshare')


def tools(ui):
    fld, seg, sel, chk, E = ui.fld, ui.seg, ui.sel, ui.chk, ui.E
    T = ui.tool

    def F(fid, label, small="", **kw):
        h = ns(fld(fid, label, small, **kw))
        return h.replace("</label>", f'<span class="doc-conf" data-for="{fid}" hidden></span></label>', 1)

    def brk(slug):
        b = ui.BYSLUG[slug]
        return dict(name=b["name"], url=b["url"])

    # ------------------------------------------------------------------ Form 16 / Form 130 reader
    # round-101 form-16-reader: shown while the year is 2026-27. Sections 16 to 19 of the 2025 Act, Gazette pp. 38 to 41.
    note_130 = ('<div class="doc-130 small" lang="en-IN" hidden><p><b>Form 130 (tax year 2026-27):</b> we have not seen its printed layout. '
                "The line and section numbers beside the boxes are Form 16’s, so go by the words. In the new Act, salary is in section 16, "
                "perquisites in 17, profits in lieu of salary in 18, and the standard deduction and professional tax in 19. "
                "If a figure is missing or looks wrong, type it from your form.</p></div>")
    reader_form = (
        '<fieldset class="fs"><legend>1. Pick your Form 16 or Form 130</legend>'
        '<div class="doc-pick">'
        '<p class="doc-priv"><b>Your file never leaves this device.</b> Your browser reads the PDF here. Nothing is uploaded, '
        'sent or saved, and the figures are gone when you close the page unless you choose to keep them below.</p>'
        '<label class="btn doc-file">Choose a PDF'
        '<input type="file" accept="application/pdf,.pdf" class="doc-input" aria-label="Choose your Form 16 or Form 130 PDF"></label>'
        '<div class="doc-row doc-pwrow" hidden><input type="password" class="doc-pw" autocomplete="off" '
        'aria-label="PDF password" placeholder="Password for this PDF">'
        '<button type="button" class="btn small doc-pwgo">Open</button></div>'
        '<p class="doc-status" role="status" aria-live="polite"></p>'
        '</div>'
        '<details class="opt2 doc-paste"><summary>Or paste the text of the form <small>If your PDF won’t open</small></summary>'
        '<p class="small">Open the PDF in any viewer, select all, copy, and paste here. The text stays on this device.</p>'
        '<div class="fld ar"><textarea rows="6" class="doc-text" data-nosave data-noshare spellcheck="false" '
        'aria-label="Text copied from your Form 16 or Form 130" placeholder="Paste the text of your Form 16 here"></textarea></div>'
        '<button type="button" class="btn ghost small doc-read">Read this text</button></details>'
        '<p class="doc-sample"><button type="button" class="lnk doc-try">Try it with a made-up Form 16</button></p>'
        # round-101 form-16-reader: doc-form16.js says here which year it found on the form (Form 16 or Form 130)
        '<p class="small doc-yr" lang="en-IN" role="status" hidden></p>'
        '<p class="small doc-type" lang="en-IN"><b>No PDF?</b> Type four things below: the year, the regime, your salary and the tax deducted.</p>'
        '</fieldset>'
        + ui.fs("2. Check the figures",
                ns(sel("yr", "Tax year", [("2026-27", "2026-27"), ("2025-26", "2025-26"), ("2024-25", "2024-25"), ("2023-24", "2023-24")],
                                          "2025-26 is Form 16 with assessment year 2026-27; 2026-27 is Form 130", pick="2025-26"))
                # ---- BEGIN round-101 form-16-reader: four boxes in view, the rest in two folds. doc-form16.js opens both after a file is
                # read, and any fold that holds a figure, so nothing is counted out of sight. Ids and defaults are as before.
                + note_130
                + ns(seg("regime", "Regime your employer used", [("new", "New"), ("old", "Old")],
                         "Form 16 says ‘Yes’ to opting out of the new regime if it was the old one"))
                + F("s171", "Salary under 17(1)", "Line 1(a): basic, allowances and bonus", ph="18,00,000")
                + F("tds", "Tax deducted by your employer", "The Total row of the quarterly summary in Part A", ph="2,05,170")
                + ui.opt('<span lang="en-IN">Perks, deductions, rent and home loan</span>',
                         F("perq", "Perquisites, 17(2)", "Line 1(b)")
                         + F("prof", "Profits in lieu of salary, 17(3)", "Line 1(c)")
                         + F("exempt", "Allowances exempt under section 10", "Line 2: total of all exempt allowances")
                         + F("hra", "Of which house rent allowance", "Only the old regime lets you keep this")
                         + F("lta", "Of which leave travel allowance", "Only the old regime lets you keep this")
                         + F("std", "Standard deduction", "Line 4(a): ₹50,000 in the old regime, ₹75,000 in the new")
                         + F("ptax", "Professional tax", "Line 4(c): tax on employment")
                         + F("hp", "Income from house property", "Line 7(a), as reported to your employer; a loss is negative", neg=True)
                         + F("other", "Other income reported to your employer", "Line 7(b)")
                         + F("c80", "80C, 80CCC and 80CCD(1)", "Line 10: the deductible amount, up to ₹1.5 lakh together (now sections 123 and 124)")
                         + F("nps1b", "NPS extra, 80CCD(1B)", "Up to ₹50,000")
                         + F("nps2", "Employer’s NPS, 80CCD(2)", "Allowed in both regimes")
                         + F("d80", "Health insurance, 80D")
                         + F("dother", "Other Chapter VI-A deductions", "80E, 80G, 80TTA and the rest, added up (now sections 123 to 154)"),
                         '<span lang="en-IN">Copy any that are on your form. They can change the answer</span>')
                + ui.opt('<span lang="en-IN">Figures used only to check our sums</span>',
                         F("tan", "Employer’s TAN", "The ten-character number of the deductor on the form", ph="ABCD12345E", kind="text")
                         + F("period", "Period with this employer", "From the form", ph="01-Apr-2025 to 31-Mar-2026", kind="text")
                         + F("taxable", "Total taxable income on the form", "Line 12; used only to check our sums")
                         + F("taxon", "Tax on total income on the form", "Line 13, before cess; used only to check our sums")
                         + F("rebate", "Rebate under 87A (now section 156)")
                         + F("surch", "Surcharge")
                         + F("cess", "Health and education cess")
                         + F("relief", "Relief under section 89")
                         + F("net", "Net tax payable on the form", "Line 19; used only to check our sums"),
                         '<span lang="en-IN">Optional</span>'),
                # ---- END round-101 form-16-reader
                "Every figure can be changed. A tag next to it says whether it was read from your form and checked against its own arithmetic.")
        + ui.fs("3. Your other facts",
                F("age", "Your age on 31 March", "Over 60 or 80 changes the old regime only", ph="30", p="age")
                + F("more", "Other income not on the form", "Bank and deposit interest, dividends and rent after 30%, added up")
                # round-101 form-16-reader: the rest is folded
                + ui.opt('<span lang="en-IN">Sold shares, other tax paid, living abroad, business or filing late</span>',
                ns(seg("res", "Where you live for tax", [("res", "Resident"), ("nr", "Non-resident")], p="res"))
                + F("moretds", "TDS on that other income", "From Form 26AS")
                + F("adv", "Advance tax or self-assessment tax paid")
                + ns(chk("late", "I will file after the due date", "Filing late takes the old regime away if you have no business income"))
                + ns(chk("cgains", "I sold shares, funds, property or crypto", "Capital gains decide the return form"))
                + ns(sel("cgkind", "What you sold",
                         [("other", "Anything else: held a year or less, property, gold, bonds, crypto, or long-term share gains over "
                                    + rupees(TJ.L["ltcgExempt"])),
                          ("lt", "Only listed shares or equity funds held over a year, with long-term gains of "
                                 + rupees(TJ.L["ltcgExempt"]) + " or less")],
                         "Small long-term gains on listed shares and equity funds still fit the simplest return form"))
                + ns(chk("hp2", "I have more than two house properties"))
                + ns(chk("foreign", "I have foreign assets or income"))
                + ns(chk("biz", "I have business or freelance income"))
                + ns(chk("dirsh", "I am a company director or hold unlisted shares"))
                + ns(chk("loss", "I have a loss to carry forward"))
                + ns(chk("agri", "My farm income is over ₹5,000")),
                '<span lang="en-IN">These decide your return form, and can change the tax</span>'))
        + '<p class="doc-keep small"><button type="button" class="lnk doc-save">Keep these figures in this browser</button> '
          '<button type="button" class="lnk doc-load" hidden>Load the figures I kept</button> '
          '<button type="button" class="lnk doc-forget" hidden>Delete them</button></p>'
    )
    links = {
        "which-itr-form": ui.BASE + "which-itr-form/",
        "tds-reconciliation": ui.BASE + "tds-reconciliation/",
        "documents-checklist": ui.BASE + "documents-checklist/",
        "refund-estimator": ui.BASE + "refund-estimator/",
        "old-vs-new": ui.BASE + "old-vs-new/",
    }
    reader = dict(
        slug="form-16-reader",
        group="filing",
        order=8,
        name="Form 16 reader",
        blurb="Pick your Form 16 or Form 130 PDF: your browser reads it, and you get your tax in both regimes, deductions missed and refund or tax due.",
        keywords=["form 16", "form 130", "form16", "tds certificate", "salary certificate", "pdf", "upload", "read form 16", "refund",
                  "form 130 reader"],
        h1="Form 16 and Form 130 reader",
        lede="Choose your Form 16 (Form 130 from tax year 2026-27) as a PDF. Your browser reads the figures on your device, you "
             "correct any it got wrong, and you see your tax in both regimes, the deductions you haven’t used and your refund or tax due. "
             "Nothing is uploaded.",
        form=reader_form,
        script="t/doc-form16.js",
        scripts=["t/doc-parse.js", "t/fguide-lib.js"],
        example={"yr": "2025-26", "regime": "old", "age": "35", "s171": "1800000", "exempt": "240000", "hra": "240000", "std": "50000",
                 "ptax": "2400", "c80": "150000", "nps1b": "50000", "d80": "25000", "taxable": "1282600", "taxon": "197280",
                 "cess": "7891", "net": "205170", "tds": "205170"},
        related=["claim-what-your-employer-missed", "choose-the-cheaper-regime", "check-ais-and-form-26as", "claim-a-tds-refund",
                 "hra-exemption", "section-80c", "health-insurance-80d", "nps-extra-50000"],
        next=[("two-employers-tax-calculator", "Two forms this year? Add both and see if you must pay more", "en"),  # round-92 form-16-reader
              ("salary-certificate-correction", "Does it match your payslips? What to ask your employer", "en")],  # round-102 salary-certificate-correction
        layout="stack",
        out_title="Your Form 16 report",
        empty="Choose your Form 16 or Form 130 PDF, or type the figures from it.",
        assume="This reads text from your PDF and works out tax on the figures with the same engine as the rest of the site. It assumes "
               "that house rent and leave travel allowance are the only exempt allowances the new regime takes away, that your deductions are "
               "within their limits, and that you have no business income. It rounds tax to the nearest ₹10, as returns do.",
        data=dict(brk={s: brk(s) for s in ["section-80c", "nps-extra-50000", "health-insurance-80d", "parents-health-insurance-80d",
                                           "home-loan-interest-24b", "hra-exemption", "education-loan-interest-80e", "donations-80g",
                                           "savings-interest-80tta", "employer-nps-contribution", "choose-the-cheaper-regime",
                                           "claim-a-tds-refund", "check-ais-and-form-26as", "file-on-time-to-keep-old-regime",
                                           "claim-what-your-employer-missed", "pay-self-assessment-tax-before-filing"]}, links=links),
        pre='<p class="small" lang="en-IN"><a href="#form-130">What is Form 130, and what if it has not come?</a></p>',  # round-95 form-16-reader
        sections=[
            # ---- BEGIN round-95 form-16-reader: Form 130 in plain words (Income-tax Rules, 2026 as first notified, rule 215(1)
            # Table Sl. No. 1, 215(2), 215(3) and rule 245(1); section 395(4)(b); read 2026-12-28)
            ("Form 130 in plain words", '<div lang="en-IN" id="form-130">'
             "<p><b>Form 130 is your employer’s statement of the salary it paid you and the tax it took out and paid to the "
             "government for you.</b> It does the job Form 16 did, for salary from 1 April 2026. "
             + ui.until("2027-06-15", "Your employer must give you the first one, for tax year 2026-27, by 15 June 2027.",
                        "The first one, for tax year 2026-27, was due from employers by 15 June 2027.")
             + " If no tax was taken from your pay, you may not get one.</p>"
             "<p><b>Match three things with Form 168</b> (the old Form 26AS), which you open on the e-filing portal:</p>"
             + ui.bullets([
                 "<b>Who:</b> your employer’s name and TAN are the same on both.",
                 "<b>Tax:</b> the total tax deducted is the same on both. You get credit for tax that has reached the government in your PAN.",
                 "<b>Salary:</b> the pay shown against your employer fits your payslips for the year."])
             + "<p>If the tax is missing or lower in Form 168, ask your employer to correct its TDS statement: the "
             + T("missing-tds-chaser", "missing TDS page") + " drafts the request.</p>"
             "<p><b>Has it not come?</b></p>"
             + ui.steps([
                 ("Look first", "Check your payroll or HR portal and your email, including spam."),
                 ("Ask in writing", "Write to HR or payroll and keep a copy. The " + T("tds-certificate-tracker", "TDS certificate tracker")
                  + " shows the due date and writes the request. If you had it and lost it, you can ask for a duplicate."),
                 ("Don’t miss your return date", "Use your payslips and Form 168 to fill in your salary and tax. You don’t attach Form 130 to the return.")])
             + '<p class="small">From rule 215 of the Income-tax Rules, 2026, as first notified, and section 395(4) of the Income-tax Act, 2025. '
               "Rules can change, so check the date again in 2027.</p></div>"),
            # ---- END round-95 form-16-reader
            ("How it works", ui.steps([
                ("Choose your PDF", "Your browser opens it with pdf.js, an open-source reader that is loaded from this site only when you pick a file. "
                 "It pulls out the text; nothing is sent anywhere. If the PDF has a password, you are asked for it."),
                ("Check the figures", "Each figure is matched by the words next to it on the form, not by its position, then tested against the form’s "
                 "own arithmetic (gross salary less exemptions less deductions equals taxable income). A tag says <b>Read</b>, <b>Check</b> or <b>Not found</b>. "
                 "Change anything that is wrong."),
                ("Read the report", "Your tax in both regimes on these figures, with the same tax engine as the slab calculator, set against the tax "
                 "your employer has already deducted: your refund or what is left to pay."),
                ("Use it", "Print or save the page as a PDF, and follow the links to claim the deductions you left out and to match your TDS "
                 "with Form 26AS and the AIS."),
            ])),
            ("What it reads", "<p>From the salary part of the form: salary under 17(1), perquisites and profits in lieu of salary, exempt allowances "
             "(and house rent and leave travel separately), the standard deduction, professional tax, income from house property and other "
             "income reported to your employer, the Chapter VI-A deductions, taxable income, tax, rebate, surcharge, cess, relief under "
             "section 89 and the tax deducted. From the first part: your employer’s TAN, the year and the period with the employer. "
             "It does <b>not</b> read your name, PAN or address, and it ignores everything else on the page.</p>"),
            ("Form 16 and Form 130", ui.bullets([
                "For income up to 31 March 2026 (tax year 2025-26, assessment year 2026-27) your employer gives you <b>Form 16</b>, in two parts: "
                "Part A has the employer’s details and the TDS paid in each quarter, Part B the salary and tax sums. This reader is built around it.",
                "From tax year 2026-27 the certificate is <b>Form 130</b> under the Income-tax Act, 2025 and the Income-tax Rules, 2026. The Income Tax "
                "Department’s FAQ describes three parts, A, B and C, with the salary computation in Part C. "
                + ui.until("2027-06-15", "The first Form 130 is due from employers by 15 June 2027.",
                           "The first Form 130 was due from employers by 15 June 2027."),
                "<b>We have not checked the printed layout of Form 130 against the notified form.</b> The reader looks for the words next to each figure, "
                "so it should work on it, but check every figure it reads from a Form 130.",
                "Section numbers have changed with the new Act (80C is now 123, 80D is 126), and the reader knows both. Other new numbers may not match: "
                "type those figures in yourself."])
             # ---- BEGIN round-92 form-16-reader: two forms in one year (rule 215(2), Income-tax Rules, 2026, as first notified; read 2026-12-27)
             + '<div lang="en-IN"><p><b>Changed jobs and have two forms?</b> This page reads one form at a time, so the result for one form is not your tax '
               "for the year. Open each form here in turn. From each, note the gross salary (the three salary boxes added up) and the tax deducted. "
               "Then type both into the " + T("two-employers-tax-calculator", "two employers tax calculator")
             + ". It is set to tax year 2026-27. It counts the standard deduction and the lower tax slabs once, and shows whether you have more to pay.</p>"
               "<p>Watch for double counting. Each employer gives Parts A and B for its own months, but Part C, with the salary sums, can come from each "
               "employer or only the last one, as you choose (rule 215(2) of the Income-tax Rules, 2026, as first notified). If the second form already "
               "includes the first employer’s pay, count that pay only once.</p></div>"
             # ---- END round-92 form-16-reader
             ),
            ("What this report assumes", ui.bullets([
                "It treats house rent allowance and leave travel allowance as the exemptions the new regime takes away, and keeps other exempt "
                "allowances in both regimes. Check yours against the break-up on the form.",
                "Deductions are taken as the form shows them. The new regime keeps only your employer’s NPS contribution.",
                "It leaves out business income, capital gains and other special-rate income (use the capital gains calculators for those) "
                "and works for residents and non-residents without the rebate.",
                "A return filed after the due date is taxed in the new regime if you have no business income. Tick the box to see that."])),
            ("Questions", ui.faq([
                ("Where do I get my Form 16?", "From your employer, usually by 15 June after the year ends, often on the payroll or HR portal. "
                 "It is made from the quarterly TDS returns on the TRACES system. If you changed jobs, ask each employer for one."),
                ("The reader says my PDF has no text.", "Then it is a scan or a photo, and no browser can read it without sending it to a service. "
                 "Type the figures from the printed form, or ask your employer for the original digital PDF."),
                ("The figures it read look wrong.", "Change them. The tags and the notes under the result say where the form’s own sums don’t add up. "
                 "A PDF that was printed to PDF from a different program can scramble columns."),
                ("Why is my refund different from the one in my return?", "The report uses only what is on the form plus what you add. Interest, "
                 "capital gains, rent and tax you have paid yourself change the answer. Use the fields for other income, other TDS and advance tax."),
                ("Is the file stored anywhere?", "No. It is read in your browser’s memory and dropped. The figures are not saved unless you press "
                 "‘Keep these figures in this browser’, which writes them to this browser only."),
            ])),
        ],
        sources=[
            ("Income Tax Department: Form 130 FAQs (Form 130 replaces Form 16)", "https://www.incometaxindia.gov.in/documents/d/guest/form-130-faqs"),
            ("Income Tax Department: Form 168 (earlier Form 26AS), annual tax statement", "https://www.incometaxindia.gov.in/tax-services/process-annual-tax-statement-e-filing-form-26as-form-168"),
            ("e-Filing portal: who can file ITR-1 and ITR-2, assessment year 2026-27", "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-1"),
            ("Income-tax Rules, 2026, as first notified on 20 March 2026: rule 215, Form 130 by 15 June (Income Tax Department)",
             "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf"),  # round-95
            ("pdf.js, the open-source PDF reader used here (Apache licence)", "https://github.com/mozilla/pdf.js"),
        ],
        verified=VERIFIED,
    )

    # ------------------------------------------------------------------ TDS reconciliation
    ex_plan = ("BLRS12345A  Sample Technologies Pvt Ltd  192  1800000  205170\n"
               "Sample Bank Ltd  194A  42000  0\n"
               "MUMS12345B  Sample Mutual Fund  194  8000  0")
    ex_26 = ("BLRS12345A  Sample Technologies Pvt Ltd  192  1800000  205170\n"
             "DELS12345C  Sample Bank Ltd  194A  42000  4200")
    ex_ais = ("BLRS12345A  Sample Technologies Pvt Ltd  192  1800000  205170\n"
              "DELS12345C  Sample Bank Ltd  194A  42000  4200\n"
              "MUMS12345B  Sample Mutual Fund  194  8000  0\n"
              "Sample Landlord Housing Co  194I  96000  9600")

    def area(fid, label, small, ph):
        return ns(ui.area(fid, label, small, ph, rows=7))

    recon_form = (
        ui.fs("Three lists, one line for each deductor",
              area("plan", "1. What you will declare", "Your Form 16 or Form 130 employer, and the interest, dividend and rent you know of. "
                   "Each line: TAN or name, section, amount paid to you, TDS", ex_plan)
              + area("as26", "2. Form 26AS (Form 168 from tax year 2026-27)", "From the annual tax statement on the e-filing portal. "
                     "Copy each deductor’s total line: name, TAN, amount paid, TDS", ex_26)
              + area("ais", "3. AIS", "From the Annual Information Statement: the information source, the section or code, the amount "
                     "and the TDS. You can paste rows from the CSV you download", ex_ais),
              "Paste from the portal or a spreadsheet, or type. Any gaps or commas are fine: the reader looks for the TAN, the section "
              "and the first two amounts on each line. Nothing is uploaded, saved or put in a share link.")
        + '<p class="doc-sample"><button type="button" class="lnk doc-try">Fill the three lists with a made-up example</button></p>'
    )
    recon = dict(
        slug="tds-reconciliation",
        group="filing",
        order=9,
        name="TDS reconciliation",
        blurb="Match what you will declare with Form 16, Form 26AS and the AIS: TDS to claim, income you haven’t declared, and what to do about each mismatch.",
        desc="TDS reconciliation of what you will declare against Form 16, Form 26AS and the AIS: TDS to claim, "
             "income not yet declared and what to do about each mismatch.",
        keywords=["26as", "168", "ais", "tds mismatch", "reconcile", "form 16", "tis", "annual information statement", "missing tds"],
        h1="TDS reconciliation: Form 16, Form 26AS and AIS",
        lede="Type or paste one line per deductor from your Form 16 or Form 130, Form 26AS and the AIS. You see the TDS in 26AS that "
             "you haven’t claimed, the income in the AIS that you haven’t declared, each mismatch by deductor, and what to do about it.",
        form=recon_form,
        script="t/doc-recon.js",
        scripts=["t/doc-parse.js"],
        example={"plan": ex_plan, "as26": ex_26, "ais": ex_ais},
        related=["check-ais-and-form-26as", "claim-a-tds-refund", "reply-to-a-mismatch-notice", "rectification-request",
                 "claim-what-your-employer-missed", "savings-interest-80tta"],
        next=[("missing-tds-chaser", "TDS cut but missing from Form 26AS? Chase it", "en"),  # round-67 missing-tds-chaser
              ("salary-credit-reconciler", "Match salary credits in your bank with Form 16", "en")],  # round-68 salary-credit-reconciler
        layout="stack",
        out_title="Your reconciliation",
        empty="Add at least one line to the first list and one to Form 26AS or the AIS.",
        assume="It compares totals for each deductor, matched by TAN or, when there is no TAN, by name. It treats ₹1 as no difference. "
               "AIS shows the sale value of shares, not your gain, and gross salary, so those lines are flagged to check, not counted as missed income.",
        data=dict(links=links, brk={s: brk(s) for s in ["check-ais-and-form-26as", "claim-a-tds-refund", "reply-to-a-mismatch-notice",
                                                       "rectification-request", "savings-interest-80tta"]}),
        sections=[
            ("How it works", ui.steps([
                ("Collect the three lists", "Form 16 or Form 130 from your employer, Form 26AS (Form 168 from tax year 2026-27) and the AIS, "
                 "both from the e-filing portal after you log in. See the steps below for where they are."),
                ("Add a line for each deductor", "A deductor is whoever paid you and cut tax: an employer, a bank, a company that paid a dividend, a tenant. "
                 "Put the TAN if you have it (it is on 26AS and the AIS), or the name; the section (192 for salary, 194A for interest, 194 for dividends; now sections 392 and 393); "
                 "the amount paid to you; and the TDS."),
                ("Read the mismatches", "Each deductor is matched across the lists. You see TDS you can claim, income to declare, and a plain next step for each gap."),
                ("Fix before you file", "Claim the credit, declare the income or give feedback in the AIS, and ask deductors to correct their returns where TDS is missing."),
            ])),
            ("Where to find each list", ui.bullets([
                "<b>Form 16 or Form 130</b>: from your employer. The Total row of Part A has the amount paid and the tax deducted. "
                "The " + T("form-16-reader", "Form 16 reader") + " can read the PDF.",
                "<b>Form 26AS or Form 168</b>: the annual tax statement on the e-filing portal. It lists each deductor with the amount paid, the tax deducted "
                "and the tax they deposited.",
                "<b>AIS</b>: on the e-filing portal, e-File, Income Tax Return, View AIS. It lists TDS and TCS, financial transactions reported by banks, "
                "funds and registrars, tax payments and other information. You can download it as a PDF, JSON or CSV. The PDF and JSON files are "
                "password-protected and made for the department’s AIS utility, so this page reads text you type or paste, not those files. The " + T("ais-matcher", "AIS and Form 26AS matcher") + " opens a downloaded PDF, CSV or JSON on your device and sorts it for you.",
            ])),
            ("What to do about each kind of mismatch", ui.table(
                ["You see", "It usually means", "What to do"],
                [["TDS in 26AS, not in your list", "You left out the income it was cut from, or forgot the deductor", "Add the income and claim the TDS"],
                 ["Income in AIS, not in your list", "Interest, dividends, rent or sales you haven’t declared", "Declare it. If it is wrong, give feedback on that entry in the AIS"],
                 ["TDS in your list, not in 26AS", "The deductor filed late or quoted a wrong PAN", "Ask them to correct their TDS return. Claim only what 26AS shows"],
                 ["Amounts differ", "A timing gap, a wrong figure or a part-year", "Use the figure you can prove; keep the proof"],
                 ["AIS and 26AS disagree on TDS", "A correction is pending", "Claim what 26AS shows and check again before you file"]])),
            ("Questions", ui.faq([
                ("Can I read the AIS JSON file here?", "No. The JSON file you download from the portal is protected with a password and is meant for the "
                 "department’s AIS utility. Copy the rows from the portal page or the CSV instead."),
                ("Why does AIS show more salary than my Form 16?", "AIS shows the gross amount your employer reported. Your Form 16 takes off exempt "
                 "allowances and the standard deduction. A gap equal to those is normal."),
                ("What if income in the AIS is not mine?", "Give feedback on that entry in the AIS and choose the option that fits. The portal lists them. Keep a note of what you sent."),
                ("Do I have to declare everything in the AIS?", "You have to declare all your taxable income. The AIS is what the department already knows, "
                 "so income in it that your return leaves out is likely to bring a mismatch notice."),
            ])),
        ],
        sources=[
            ("e-Filing portal: AIS (Annual Information Statement) help", "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/ais-annual-information-statement"),
            ("e-Filing portal: FAQs on AIS", "https://www.incometax.gov.in/iec/foportal/ais-faq"),
            ("Income Tax Department: Form 168 (earlier Form 26AS), annual tax statement", "https://www.incometaxindia.gov.in/tax-services/process-annual-tax-statement-e-filing-form-26as-form-168"),
        ],
        verified=VERIFIED,
    )

    # ------------------------------------------------------------------ documents checklist
    # id, where to get it (the heading of the list, in the order of PLACES), title, where to get it, tip, break slug or "", when: ids of the ticked questions that need it ([] = always)
    items = [
        ("pan", "On the e-filing portal", "PAN, linked to Aadhaar", "Your PAN card; the link status is on the e-filing portal.",
         "Check the link before you start and link it first if it isn’t.", "", []),
        ("login", "On the e-filing portal", "Your e-filing login and the mobile number and email on it", "incometax.gov.in, with your PAN as the user ID.",
         "You need the registered mobile for the OTP when you e-verify.", "", []),
        ("bank", "From your bank or lender", "Bank account number and IFSC, validated for refunds", "A cancelled cheque or passbook page; validate the account in your profile on the e-filing portal.",
         "A refund is paid only to an account in your name that is validated against your PAN.", "claim-a-tds-refund", []),
        ("form16", "From your employer", "Form 16, or Form 130 from tax year 2026-27, from each employer", "Your employer’s HR or payroll portal. Employers issue it by 15 June after the year.",
         "If you changed jobs you need one from each employer. The Form 16 reader can read it.", "claim-what-your-employer-missed", []),
        ("ais", "On the e-filing portal", "AIS and Form 26AS (Form 168 from tax year 2026-27)", "The e-filing portal: e-File, Income Tax Return, View AIS; and View Annual Tax Statement.",
         "Match them with your own records before you file. The TDS reconciliation helps.", "check-ais-and-form-26as", []),
        ("payslip", "From your employer", "Your last payslip and salary break-up", "Your payroll portal or HR.",
         "It shows basic pay, HRA and other allowances that your exemptions depend on.", "", ["sal"]),
        ("f124", "From your employer", "The declaration you gave your employer (Form 124, earlier Form 12BB)", "Your payroll portal, or ask HR.",
         "Keep the proofs for each claim in it, since your employer may ask for them again.", "", ["hra_c", "lta_c", "c80", "d80", "hl"]),
        ("prev", "From your employer", "Income and tax statement from your previous employer", "Ask the old employer’s HR before you leave, or for their Form 16 or Form 130.",
         "Salary from both employers has to be in your return once, and the standard deduction only once.", "claim-what-your-employer-missed", ["prev"]),
        ("arrears", "From your employer", "Arrears statement by year, and Form 10E (Form 39 from tax year 2026-27)", "Your employer for the split by year; the form on the e-filing portal.",
         "File Form 10E / 39 before your return, or the relief isn’t given.", "relief-for-salary-arrears", ["arrears"]),
        ("rentrec", "From people and groups you paid or who paid you", "Rent receipts or bank and UPI proof of each month’s rent, and the rent agreement", "Your landlord; your bank statement.",
         "Pay by bank transfer or UPI so there is a record. Old regime only.", "hra-exemption", ["hra_c"]),
        ("landlord", "From people and groups you paid or who paid you", "Landlord’s name, address and PAN", "Ask your landlord.",
         "The PAN is needed when your rent is over ₹1 lakh in the year.", "hra-exemption", ["hra_c"]),
        ("lta", "From your own records", "Tickets or fare receipts for the leave travel", "The airline, railway or bus booking history.",
         "Trips within India on leave; the old regime only.", "leave-travel-allowance", ["lta_c"]),
        ("hlint", "From your bank or lender", "Home-loan interest certificate for the year", "Your lender’s website or branch; it also splits the EMIs into interest and principal.",
         "The principal repaid goes under 80C (now 123). Keep the possession or completion date.", "home-loan-interest-24b", ["hl"]),
        ("rentin", "From your own records", "Rent agreement, rent received each month and property tax receipts for a let-out home", "Your records; the municipality for property tax.",
         "If the tenant cut TDS, ask them for the TDS certificate. Rent less 30% is taxed.", "30-percent-deduction-on-rent", ["rent_in"]),
        ("hlet", "From your bank or lender", "Interest certificate for a loan on a let-out home", "Your lender.",
         "Interest on a let-out home has no ₹2 lakh limit, but a loss against other income is capped at ₹2 lakh a year.", "interest-on-a-let-out-home", ["hl_let"]),
        ("c80", "From insurers and savings plans", "80C proofs: life insurance premium receipts, PPF passbook, ELSS and NSC statements, tax-saver FD receipt, tuition fee receipts",
         "Insurers, your bank or post office, the fund’s statement, the school.", "The limit is ₹1.5 lakh together; old regime only.", "section-80c", ["c80"]),
        ("nps", "From insurers and savings plans", "NPS contribution statement", "The website or app of your NPS record-keeping agency.",
         "Your employer’s NPS contribution is on your payslip and Form 16. The extra ₹50,000 is yours.", "nps-extra-50000", ["nps"]),
        ("d80", "From insurers and savings plans", "Health insurance premium certificate naming those covered", "Your insurer’s website or app.",
         "Pay by any mode but cash. The limit is for you, your spouse and children together.", "health-insurance-80d", ["d80"]),
        ("d80p", "From insurers and savings plans", "Premium receipt for your parents’ health policy, and proof of their age if they are seniors", "Your insurer.",
         "Parents have a separate limit; parents-in-law don’t count.", "parents-health-insurance-80d", ["d80p"]),
        ("dis", "From a doctor or hospital", "Disability certificate from a medical authority, showing the percentage", "A government hospital or the authority your state names.",
         "The disability has to be 40% or more. It covers you (80U) or a dependant (80DD).", "own-disability-80u", ["dis"]),
        ("ddb", "From a doctor or hospital", "A specialist’s certificate for a listed disease, and the treatment bills", "The doctor or hospital that treated it.",
         "", "specified-diseases-80ddb", ["ddb"]),
        ("e80", "From your bank or lender", "Education-loan interest certificate", "Your lender.",
         "Only the interest counts, for up to eight years; there is no upper limit.", "education-loan-interest-80e", ["e80"]),
        ("g80", "From people and groups you paid or who paid you", "Donation receipts: the charity’s name, address, PAN and 80G registration number, your PAN, the amount and how you paid", "The charity.",
         "Ask for the Form 10BE / 114 certificate. Cash over ₹2,000 gets no deduction.", "donations-80g", ["g80"]),
        ("polit", "From people and groups you paid or who paid you", "Receipt from the political party and proof of non-cash payment", "The party.",
         "", "political-donations-80ggc", ["polit"]),
        ("int", "From your bank or lender", "Interest certificates: savings, fixed and recurring deposits, post office, bonds", "Your bank’s website or app; the post office passbook.",
         "Form 16A shows any TDS. Interest is in your AIS. The ₹10,000 savings-interest deduction is old regime only.", "savings-interest-80tta", ["int"]),
        ("div", "From brokers, funds and exchanges", "Dividend statements", "Your depository or broker; the company or its registrar.",
         "Dividends are taxed at your slab rate. They are in your AIS.", "", ["div"]),
        ("senior", "From your own records", "Age proof, and copies of the forms you gave banks to stop TDS (Form 121, earlier 15G and 15H)", "Your bank branches.",
         "Seniors have a higher tax-free limit in the old regime and a ₹50,000 deposit-interest deduction.", "form-15g-15h", ["senior"]),
        ("cgsh", "From brokers, funds and exchanges", "Capital gains statement from your broker, and from each mutual fund registrar", "Your broker’s back office; the fund house or its registrar’s website.",
         "Check purchase dates and costs line by line. Shares bought before 1 February 2018 have a special cost rule.", "shares-bought-before-february-2018", ["cg_sh"]),
        ("cgprop", "From your own records", "Sale deed and purchase deed, bills for improvements, brokerage, and the stamp-duty value at sale", "The registration office; your own records.",
         "For property bought before April 2001, you need its value on 1 April 2001.", "property-bought-before-2001", ["cg_prop"]),
        ("cgex", "From your own records", "Proof that you reinvested: the new house deed, 54EC bond allotment, or a Capital Gains Account deposit slip", "The registrar, the bond issuer or the bank.",
         "Each exemption has its own deadline, and a Capital Gains Account must be used by the return’s due date.", "section-54-new-house", ["cg_prop"]),
        ("esop", "From brokers, funds and exchanges", "Grant, vest and exercise dates and values, your employer’s perquisite statement, and the sale statements", "Your employer or the plan’s portal; the broker.",
         "Perquisite tax is taken in your salary; the sale is a capital gain.", "hold-esop-shares-for-long-term-rates", ["esop"]),
        ("foreign", "From brokers, funds and exchanges", "Statements for foreign accounts, shares and property, and proof of foreign tax paid", "Your foreign bank, broker or employer’s plan.",
         "Foreign assets are reported in their own schedule even when they earned nothing.", "foreign-tax-credit-on-rsus", ["foreign", "esop"]),
        ("crypto", "From brokers, funds and exchanges", "Exchange statements for every trade and transfer of crypto, and the TDS statements", "Each exchange’s tax or report section.",
         "Crypto gains are taxed at 30% and losses can’t be set off.", "", ["crypto"]),
        ("biz", "From your own records", "Bank statements, invoices, expense bills, TDS certificates, and GST returns if you are registered", "Your accounts; the GST portal; your clients.",
         "Under the presumptive schemes you still need your receipts total.", "presumptive-tax-for-professionals", ["biz"]),
        ("agri", "From your own records", "Land records and sale bills for your farm income", "The land records office; your buyers.",
         "Farm income is tax-free but is counted to work out the rate on your other income if it is over ₹5,000.", "agricultural-income", ["agri"]),
        ("gifts", "From people and groups you paid or who paid you", "Gift deeds or bank proof, and proof of relationship for gifts from relatives", "The giver.",
         "Gifts from relatives are tax-free; from others, money and other property each have their own ₹50,000 limit.", "gifts-from-relatives", ["gift"]),
        ("loss", "On the e-filing portal", "Acknowledgements and computations of the earlier years’ returns where the loss arose", "Your e-filing account, under filed returns.",
         "A loss can be carried forward only if it was in a return filed on time.", "carry-forward-losses", ["loss"]),
        ("nri", "From your own records", "Passport pages showing your days in India, a tax residency certificate, and NRO and NRE statements", "Your passport; your foreign tax office; your bank.",
         "Your days in India decide your residential status.", "dtaa-relief-and-foreign-tax-credit", ["nri"]),
        ("challan", "On the e-filing portal", "Challans for advance tax and self-assessment tax: BSR code, serial number and date", "The e-filing portal’s e-Pay Tax history or your bank’s challan receipt.",
         "These are needed to enter the tax in your return.", "pay-self-assessment-tax-before-filing", ["adv"]),
    ]
    PLACES = ["On the e-filing portal",
              "From your employer",
              "From your bank or lender",
              "From brokers, funds and exchanges",
              "From insurers and savings plans",
              "From a doctor or hospital",
              "From people and groups you paid or who paid you",
              "From your own records"]
    for it in items:
        assert it[1] in PLACES, it[0]
        assert it[5] == "" or it[5] in ui.BYSLUG, it[0]
    # The first screen: income types as chips. The rest sit under one closed line, which tools.js opens by itself when a
    # saved visit or a shared link has something ticked there. Ids and defaults are the ones links and saved visits use.
    # round-112 I38: four incomes most people know the answer to stay open; the other seven are in a fold of their own.
    chips = [("sal", "Salary", True), ("int", "Interest", True),
             ("cg_sh", "Shares or funds sold", False), ("biz", "Business or freelance", False)]
    more = [("rent_in", "Rent received", False), ("div", "Dividends", False), ("cg_prop", "Property sold", False),
             ("esop", "ESOPs or foreign shares", False), ("crypto", "Crypto", False), ("agri", "Farm income", False),
             ("gift", "Gifts over ₹50,000", False)]
    qs = [
        ("What you claim", [("hra_c", "I pay rent and claim HRA", False), ("lta_c", "I claim leave travel allowance", False),
                            ("c80", "I invest under 80C, now section 123 (PPF, ELSS, insurance, tuition fees)", False), ("nps", "I put money in NPS", False),
                            ("d80", "I pay health insurance for my family", False), ("d80p", "I pay health insurance for my parents", False),
                            ("dis", "I or a dependant has a disability", False), ("ddb", "I pay for treatment of a listed disease", False),
                            ("e80", "I repay an education loan", False), ("hl", "I repay a loan on the home I live in", False),
                            ("hl_let", "I repay a loan on a home I let out", False), ("g80", "I give to charity", False),
                            ("polit", "I give to a political party", False)]),
        ("About you", [("prev", "I changed jobs or had two employers", False), ("senior", "I am 60 or older", False),
                       ("nri", "I was a non-resident for part of the year", False), ("arrears", "I got salary arrears", False),
                       ("adv", "I paid advance or self-assessment tax", False), ("loss", "I have a loss to carry forward", False),
                       ("foreign", "I have foreign accounts, shares or property", False)]),
    ]
    form = ui.fs("Tap each income you had", '<div class="doc-chips">' + "".join(chk(i, t, on=on) for i, t, on in chips) + "</div>")
    form += ui.opt("Any other income", '<div class="doc-chips">' + "".join(chk(i, t, on=on) for i, t, on in more) + "</div>",
                   "Rent, dividends, property, ESOPs, crypto, farm, gifts")
    form += ('<details class="opt2 doc-more"><summary>Add tax breaks and other facts <small>Rent, loans, insurance, donations, job change</small></summary>'
             + "".join(ui.fs(head, "".join(chk(i, t, on=on) for i, t, on in rows)) for head, rows in qs) + "</details>")
    # ticks "when" lists use the question ids above; check each exists
    ids = {i for i, _, _ in chips + more} | {i for _, rows in qs for i, _, _ in rows}
    for it in items:
        assert all(w in ids for w in it[6]), (it[0], it[6])
    checklist = dict(
        slug="documents-checklist",
        next=[("pre-filing-checklist", "Got the papers? The steps to file, in order"),
              ("ca-handoff-pack", "CA hand-off pack: everything on one printable page"), ("tds-reconciliation", "Match your TDS with Form 26AS"),
              ("document-redactor", "Redact a document photo before you share it", "en")],  # round-67 document-redactor
        group="filing",
        order=10,
        name="Documents checklist",
        blurb="A personal list of the papers you need to file and to claim each break, with where to get each one. Ticks stay in your browser.",
        keywords=["documents", "checklist", "papers", "proofs", "rent receipts", "form 10e", "form 39", "80g receipt", "interest certificate", "what to keep"],
        h1="Documents you need to file",
        lede="Four taps to start: the income you had. You get one list of papers, sorted by where to get them. Your ticks stay in this browser.",
        form=form,
        script="t/doc-checklist.js",  # no doc-parse.js: the checklist reads no documents (R62 page budgets)
        example={"hra_c": "1", "c80": "1", "d80": "1", "cg_sh": "1", "hl": "1"},
        related=["hra-exemption", "section-80c", "health-insurance-80d", "donations-80g", "home-loan-interest-24b",
                 "relief-for-salary-arrears", "claim-what-your-employer-missed", "check-ais-and-form-26as"],
        layout="stack",
        out_title="Your documents",
        empty="Choose what applies to you to get your list.",
        assume="The list covers the common cases for individuals. Your own situation may need more, so ask a chartered accountant if you have business income, foreign income or a large sale.",
        data=dict(items=[dict(id=i, group=g, title=t, where=w, tip=tp, brk=(brk(b) if b else None), when=wh) for i, g, t, w, tp, b, wh in items],
                  groups=PLACES,
                  tools=dict(reader=ui.BASE + "form-16-reader/", recon=ui.BASE + "tds-reconciliation/")),
        sections=[
            ("How it works", ui.steps([
                ("Tap what applies", "Choose the income you had. Salary and interest are already on; tap to turn them off. Open “Any other income” for rent, dividends, property and the rest, and the line below it for rent you pay, loans, insurance and other tax breaks."),
                ("Collect the papers", "The list is sorted by where to get each paper. Each line says where to get the paper and what to check on it. Tick it when you have it. The ticks stay in this browser."),
                ("Keep them for years", "You don’t send these papers with your return, but keep them: the department can ask for them for several years."),
                ("Print the list", "Use ‘Print or save as PDF’ to take it with you or share it with whoever files for you."),
            ])),
            ("Questions", ui.faq([
                ("Do I upload these papers with my return?", "No. You enter the figures in the return and keep the papers. You show them if the department asks."),
                ("How long should I keep them?", "Keep them for as long as the department can reopen the year, which can be several years, and for property or shares until years after you sell."),
                ("Where are my ticks saved?", "Only in this browser on this device. Clearing your browser data clears them."),
                ("What if I don’t have a receipt?", "Some claims need one and some don’t (the 30% deduction on rent, for example, needs no bills). Each break’s page says which. For rent over ₹1 lakh a year, HRA needs the landlord’s PAN."),
            ])),
        ],
        sources=[
            ("e-Filing portal: AIS and annual tax statement help", "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/ais-annual-information-statement"),
            ("Income Tax Department: Form 130 FAQs (Form 130 replaces Form 16)", "https://www.incometaxindia.gov.in/documents/d/guest/form-130-faqs"),
            ("e-Filing portal: income-tax forms, including Form 39 and Form 124", "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/income-tax-forms"),
        ],
        verified=VERIFIED,
    )
    for t in (reader, recon, checklist):
        t["css"] = CSS
    return [reader, recon, checklist]
