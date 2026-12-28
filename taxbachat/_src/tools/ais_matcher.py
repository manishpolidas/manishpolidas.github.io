"""AIS and Form 26AS matcher: read the statement you downloaded in the browser, sort it into kinds of income and
transactions, and set it against what you plan to report. Nothing is uploaded. See _src/TOOLS.md."""
import re

from tools.documents import CSS as DOC_CSS

VERIFIED = "2026-12-17"

CSS = DOC_CSS + """
.ais-f{border-left:4px solid var(--rule);padding:.5rem .8rem;margin:.6rem 0;background:var(--face)}
.ais-f p{margin:.25rem 0}.ais-3{border-left-color:var(--red)}.ais-2{border-left-color:var(--accText)}
.ais-1{border-left-color:var(--muted)}.ais-l{font-weight:700;margin-right:.4rem}.ais-3 .ais-l{color:var(--red)}
.ais-2 .ais-l{color:var(--accText)}.ais-1 .ais-l{color:var(--muted)}
.ais-ded{width:100%;border-collapse:collapse;font-size:14px;margin:8px 0}
.ais-ded th,.ais-ded td{border-bottom:1px solid var(--hair);padding:4px 6px;text-align:left}
.ais-ded td.r,.ais-ded th.r{text-align:right}
/* round-103 G25: English pages open on one kind of income. .ai-if shows when it has .on (ais-check.js only()); every other
   language keeps all its boxes in view and does not see the English question. */
html[lang^="en"] .ai-if:not(.on){display:none}html:not([lang^="en"]) .ai-ask{display:none}
.ais-one .ai-fold>summary,.ais-one .fs>p:not(.doc-status){display:none}
@media print{#tf,.lede,.tprose,.tsrc,.trel,.tnear,.crumb,.tfav,.tb-priv{display:none!important}}
"""


def ns(h):
    """Personal figures are never saved in this browser and never put in a share link."""
    h = re.sub(r"<(input|select|textarea)\b", r"<\1 data-nosave data-noshare", h)
    return h.replace('<div class="seg"', '<div class="seg" data-nosave data-noshare')


def _if(kinds, h):
    """Mark the first tag of h as shown only for these answers to the first question (round-103 G25)."""
    on = " on" if "int" in kinds.split("|") else ""
    return re.sub(r'^<(\w+)( class="([^"]*)")?', lambda m: f'<{m[1]} class="{(m[3] + " ") if m[3] else ""}ai-if{on}" data-if="{kinds}"', h, count=1)


def tools(ui):
    fld, seg, chk, E = ui.fld, ui.seg, ui.chk, ui.E

    pick = _if("all",
        '<fieldset class="fs"><legend>1. Open your AIS or Form 26AS</legend>'
        '<div class="doc-pick">'
        '<p class="doc-priv"><b>Your file never leaves this device.</b> Your browser reads it here. Nothing is uploaded or sent, '
        'neither the file nor its password is kept, and the figures are gone when you close the page unless you choose to keep them below.</p>'
        '<label class="btn doc-file">Choose a file (PDF, JSON, CSV or text)'
        '<input type="file" accept="application/pdf,.pdf,.json,.csv,.txt,text/plain,text/csv,application/json" class="doc-input" '
        'aria-label="Choose your AIS or Form 26AS file"></label>'
        '<div class="doc-row doc-pwrow" hidden><input type="password" class="doc-pw" autocomplete="off" '
        'aria-label="PDF password" placeholder="Password for this PDF">'
        '<button type="button" class="btn small doc-pwgo">Open</button></div>'
        '<p class="doc-status" role="status" aria-live="polite"></p>'
        '</div>'
        '<details class="opt2 doc-paste"><summary>Or paste the text <small>If your file won’t open</small></summary>'
        '<p class="small">Open the file in any viewer, select all, copy, and paste here. The text stays on this device.</p>'
        '<div class="fld ar"><textarea rows="6" class="doc-text" data-nosave data-noshare spellcheck="false" '
        'aria-label="Text copied from your AIS or Form 26AS" placeholder="Paste the text of your AIS or Form 26AS here"></textarea></div>'
        '<button type="button" class="btn ghost small doc-read">Read this text</button></details>'
        '<p class="doc-sample"><button type="button" class="lnk doc-try">Try the sample (made-up data)</button></p>'
        '</fieldset>'
    )
    plan = ui.fs(
        "2. What you plan to report",
        ns(_if("sal", fld("p_sal", "Salary", "Gross, a year", "0", p="salary"))
           + _if("int", fld("p_int", "Interest", "Savings, deposits, post office", "0"))
           + _if("div", fld("p_div", "Dividends", "", "0"))
           + _if("tds", fld("t_claim", "TDS you will claim", "From Form 16 or your own records", "0")))
        # round-95 F33: four boxes first; the rest is folded with its old names and defaults. A saved figure opens its fold.
        + _if("rent|sale|fee", ui.opt("Rent, capital gains or other income", ns(
           _if("rent", fld("p_rent", "Rent received", "Before the 30% deduction", "0"))
           + _if("sale", fld("p_cg", "Capital gains", "The gain, not the sale value", "0"))
           + _if("fee", fld("p_oth", "Fees, commission, business and other income", "", "0"))), "Only if you have them")).replace("opt2", "opt2 ai-fold", 1)
        + _if("all", ui.opt("Regime, deductions and age", ns(
           seg("regime", "Regime you will file in", [("new", "New"), ("old", "Old")], p="regime")
           + fld("d_ded", "Deductions you will claim", "Old regime only: 80C, 80D and the rest (now sections 123 to 154), added up", "0")
           + fld("age", "Your age on 31 March", "", "35", p="age")), "New regime unless you change it")),
        "Type the figures as they will appear in your return, or press the button to bring in what you kept. Leave blank what you have none of.")
    plan += '<p class="doc-keep small ai-if" data-if="all"><button type="button" class="lnk ais-fill">Fill from my profile and Form 16 reader</button></p>'
    ais = ui.opt("3. Check what was read", ui.fs(
        "What the department holds",
        ns(_if("sal", fld("a_sal", "Salary", "AIS or 26AS, before exemptions", "0"))
           + _if("int", fld("a_int", "Interest", "Savings, deposits, recurring deposits", "0"))
           + _if("div", fld("a_div", "Dividends", "", "0"))
           + _if("rent", fld("a_rent", "Rent received", "", "0"))
           + _if("fee", fld("a_biz", "Fees, commission, contract receipts", "", "0"))
           + _if("sale", fld("a_sale", "Sale of shares and units", "Sale value, not gain", "0"))
           + _if("tds", fld("a_tds", "TDS in total", "Tax deducted against your PAN", "0"))
           + _if("all", fld("a_tcs", "TCS in total", "Tax collected at source", "0")))
        + _if("all", ui.opt("Big transactions and other entries",
                 ns(fld("x_cash", "Cash deposited", "", "0") + fld("x_prop", "Property bought or sold", "", "0")
                    + fld("x_card", "Credit-card payments", "", "0") + fld("x_forex", "Money sent abroad", "", "0")
                    + fld("x_inv", "Shares and funds bought", "", "0") + fld("a_vda", "Crypto transfers", "", "0")
                    + fld("a_refund", "Refund of an earlier year", "", "0")),
                 "Filled from the file. Change any that is wrong."))
        + '<div class="fld ar ai-if" data-if="all"><label for="ded">Deductors found <small>One per line: TAN, name, section, amount paid, TDS</small></label>'
          '<textarea id="ded" rows="5" data-nosave data-noshare spellcheck="false" placeholder="ABCD12345E  Sample Employer Ltd  192  1800000  205170"></textarea></div>',
        "Every figure can be changed. They are added up from the lines of your file by the words and section codes on each line."),
        "Or type it here if you have no file").replace("opt2", "opt2 ai-fold", 1)
    keep = ('<p class="doc-keep small"><button type="button" class="lnk doc-save">Keep these figures in this browser</button> '
            '<button type="button" class="lnk doc-load" hidden>Load the figures I kept</button> '
            '<button type="button" class="lnk doc-forget" hidden>Delete them</button></p>')
    # round-103 G25: one question first, in English only. Every answer keeps the sums as they were (ais-check.js).
    ask = ('<div class="ai-ask" lang="en-IN">'
           + ns(seg("kind", "What does not match?", [("int", "Interest"), ("sal", "Salary"), ("div", "Dividends"), ("rent", "Rent"),
                                                     ("fee", "Fees or commission"), ("sale", "Shares or funds sold"), ("tds", "TDS"),
                                                     ("all", "Not sure: check it all")],
                    "Pick one and fill two boxes. “Not sure” opens your AIS file and checks everything"))
           + "</div>")
    form = ask + pick + plan + ais + keep

    srcs = [
        ("Income Tax Department: e-filing portal, where the AIS and Form 26AS are downloaded", "https://www.incometax.gov.in/iec/foportal/"),
        ("e-filing portal: AIS FAQs (formats, feedback, TIS, Form 26AS from AY 2023-24), read 17 December 2026", "https://www.incometax.gov.in/iec/foportal/ais-faq"),
        ("Income-tax Rules, 2026, as notified on 20 March 2026 (PDF), rules 237 and 245",
         "https://www.incometaxindia.gov.in/documents/d/guest/en-notified-it-rules-2026-20-03-2026-pdf"),
    ]
    levels = ui.table(["Level", "Meaning"], [
        ["High", "The department holds income you have left out, or a claim that its record does not support. An adjustment is likely if you file as entered."],
        ["Medium", "A gap or a pattern that the department’s checks often pick up. Worth fixing or keeping proof."],
        ["Low", "Something to know or a credit you may claim. It rarely causes trouble."]])
    rules = ui.bullets([
        "<b>Income lower than the AIS by more than ₹1,000 and 1%.</b> The cut-off is this site’s own, the same one the notice risk checker uses. "
        "High if you report none for that head, or the gap is ₹10,000 and 10% or more. <i>Status: Our rule of thumb.</i>",
        "<b>TDS claimed above what the statement shows.</b> Credit is given for tax that shows against your PAN. High if the excess is ₹1,000 or more. "
        "<i>Status: Our rule of thumb.</i>",
        "<b>Sales of shares and units.</b> The AIS shows the sale value, so it is never set against your gain. <i>Status: Our reading of how the AIS reports sales.</i>",
        "<b>Large transactions: ₹10 lakh each (₹45 lakh for property).</b> Levels at which banks, registrars and card companies report to the department. "
        "High if they add up to more than your planned income. <i>Status: Resolved 2026-12-10 against rule 237 of the Income-tax Rules, 2026 (Notification 22/2026); see VERIFY.md.</i>",
        "<b>Where a summary and its detail both appear,</b> the larger of the two is kept for each kind of income. <i>Status: This page’s own choice, to avoid counting twice.</i>",
        "<b>The layout of the AIS and the names of its information codes are not checked here.</b> The reader goes by the words and section codes on each line and may "
        "miss or misread a line, so check each figure against your file. <i>Status: Not confirmed against the current AIS layout.</i>",
    ])
    t = ui.tool
    return [dict(
        slug="ais-matcher",
        group="filing",
        order=10,
        name="AIS and Form 26AS matcher",
        blurb="Open the AIS or Form 26AS you downloaded: your browser reads it, finds mismatches with your return, and tells you what to do about each.",
        desc="AIS and Form 26AS matcher: open the file you downloaded, your browser reads it, finds mismatches with "
             "your return and says what to do about each.",
        keywords=["ais", "26as", "annual information statement", "form 26as", "form 168", "tds mismatch", "ais pdf", "tis", "reconcile",
                  "high value transactions", "feedback", "mismatch", "interest mismatch"],
        h1="AIS and Form 26AS matcher",
        lede="Does the tax department’s record match your return? Open your AIS, Form 26AS or Form 168, then type what you plan to report. "
             "You see what to fix first. Nothing is uploaded.",
        form=form,
        script="t/ais-check.js",
        scripts=["t/doc-parse.js", "t/ais-parse.js"],
        example={"p_sal": "1850000", "p_int": "18500", "p_div": "8000", "t_claim": "227930", "regime": "new", "age": "35",
                 "a_sal": "1850000", "a_int": "79500", "a_div": "8000", "a_rent": "96000", "a_sale": "540000", "a_tds": "227930",
                 "a_tcs": "2000", "x_cash": "1250000", "x_card": "1150000", "x_forex": "800000", "x_inv": "300000", "a_refund": "12000", "kind": "all"},
        related=["check-ais-and-form-26as", "reply-to-a-mismatch-notice", "claim-a-tds-refund", "rectification-request"],
        next=[("missing-tds-chaser", "TDS cut but missing from the AIS? Chase it", "en"),  # round-67 missing-tds-chaser
              ("ecommerce-seller-tds-reconciler", "Marketplace seller? Match its TDS month by month", "en")],  # round-71 ecommerce-seller-tds-reconciler
        layout="stack",
        out_title="Your mismatches",
        empty="Choose your AIS or Form 26AS file, or try the sample, to see the match.",
        css=CSS,
        sections=[
            ("Only one thing does not match?", ui.bullets([  # round-103 G25
                "Pick it in the first question. Type what your AIS shows and what you plan to report.",
                "Example: your AIS shows ₹80,000 of interest and you planned ₹20,000. The gap is ₹60,000, so the page says High and tells you to add it, "
                "or to give feedback in the AIS if the entry is wrong.",
                "You plan to report nothing for it? Type 0.",
                "To check the whole statement, or to see the extra tax, pick “Not sure: check it all”."])),
            ("How it works", ui.steps([
                ("Download the statement", "Log in to the e-filing portal, open the AIS and download it as a PDF, JSON or CSV. Form 26AS (Form 168 from tax year 2026-27) is also on the portal. "
                 "A PDF may be password-protected: the portal’s download page says what the password is."),
                ("Open it here", "Pick the file, or paste its text. Your browser reads it with pdf.js, loaded from this site only when you pick a PDF. If it asks for a password, "
                 "type it: it is used once, in this page’s memory, and is not saved."),
                ("Type what you plan to report", "Your salary, interest, dividends and the rest, as they will be in your return, and the TDS you will claim."),
                ("Read the mismatches", "Each line says what the department holds, what you plan to report, how serious the gap is, and the next step: report the income, "
                 "or give feedback on the AIS if the entry is wrong. The report adds the tax the gaps would bring."),
            ])),
            ("When you file for 2026-27", ui.bullets([  # round-95 F33
                "From tax year 2026-27 the annual statement is <b>Form 168</b>. It carries TDS and TCS, reported transactions, taxes paid, demands and refunds "
                "(rule 245 of the Income-tax Rules, 2026). For 2025-26 and earlier years it is still Form 26AS and the AIS.",
                "<b>Something missing? Look again before you file.</b> The department has up to 90 days from the end of the month in which it gets the "
                "information to put it in Form 168 (rule 245(1)). A deduction near March can show up late.",
                "This page goes by the words on each line. It has not been tried on a real Form 168, so check each figure against your file."])),
            ("How to read the levels", f"<p>A line is a mismatch in the department’s records, not a forecast of a notice. Fixing it before you file costs less than answering a notice later.</p>{levels}"),
            ("If an AIS entry is wrong", ui.bullets([
                "Give feedback on that entry in the AIS on the e-filing portal: choose the feedback option that fits, as listed on the portal (Optional button in the Feedback column), and attach proof where asked.",
                "For a wrong TDS entry, ask the deductor to correct their TDS return. " + t("tds-reconciliation", "TDS reconciliation") + " sets Form 16, Form 26AS and the AIS side by side.",
                "Report income that is yours and right, even when the entry is late: " + t("check-ais-and-form-26as", "how to check AIS and Form 26AS") + ".",
                "If a notice has already come: " + t("reply-to-a-mismatch-notice", "reply to a mismatch notice") + "."])),
            ("What the e-filing portal says about the AIS", ui.bullets([
                "You can download the AIS as a PDF, JSON or CSV file.",
                "After you give feedback, the AIS shows your modified value beside the reported value.",
                "The Taxpayer Information Summary (TIS) is a category-wise summary of the AIS. Its values, as you accept them or as the source confirms them, are used to pre-fill your return where they apply.",
                "From AY 2023-24, Form 26AS shows only TDS and TCS. Other information about you is in the AIS.",
                "There is no limit on how many times you can modify feedback you gave, and you can download an acknowledgement receipt for it."]) +
             "<p class=\"small\">From the e-filing portal’s AIS FAQs, read 17 December 2026. Listed under sources below.</p>"),
            ("What it reads", "<p>It sorts each line by the words on it and by the section code of the deduction: salary (192), interest (194A and bank "
             "interest), dividends (194), rent (194I), fees and commission (194J, 194C, 194H; all now in the table of section 393), sales of shares and units, cash deposits, property, credit cards, money sent abroad, tax collected at source "
             "(206C), and refunds. Where it finds a TAN, it lists the deductor. It does <b>not</b> keep your name, PAN, or the file; a PAN found in the text is shown masked.</p>"),
            ("The rules this page uses", rules),
            ("Questions", ui.faq([
                ("Is my file sent anywhere?", "No. It is opened and read in your browser. The page makes no request that carries your file, your figures or your password."),
                ("Why did it miss a line?", "Layouts differ, and a PDF can break a row across lines. Edit the figures in step 3, or add the missing deductor line yourself."),
                ("Does the sale value mean I owe tax on that?", "No. The AIS reports what you sold for. The tax is on the gain, which you work out from your broker’s statement."),
            ])),
        ],
        sources=srcs,
        verified=VERIFIED,
        assume="Information, not advice. The reader goes by words and section codes, not by a fixed layout, so it can miss or misread a line: check every figure against your file. "
               "The tax shown is on salary, interest, dividends, rent and fees, with no capital gains, and no deductions in the new regime. Verify on the e-filing portal and see a chartered accountant for a notice.",
    )]
