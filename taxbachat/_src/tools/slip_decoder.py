"""Salary slip and offer letter decoder: reads pasted text, a PDF with text, or (opt in) a photo or scan, all in the browser."""
import re


def ns(h):
    """Fields that hold personal figures are never saved in this browser and never put in a share link."""
    h = re.sub(r"<(input|select|textarea)\b", r"<\1 data-nosave data-noshare", h)
    return h.replace('<div class="seg"', '<div class="seg" data-nosave data-noshare')


def tools(ui):
    fld, seg, E = ui.fld, ui.seg, ui.E

    def F(fid, label, small="", **kw):
        h = ns(fld(fid, label, small, **kw))
        return h.replace("</label>", f'<span class="sd-conf" data-for="{fid}" hidden></span></label>', 1)

    pick = (
        '<fieldset class="fs"><legend>1. Give it your slip or letter</legend>'
        '<p class="sd-priv"><b>Nothing leaves this device.</b> Your browser reads the text, the PDF or the photo here. '
        'Nothing is uploaded, sent or saved, and the figures are gone when you close the page.</p>'
        '<div class="fld ar"><label for="sd-text">Paste the text of your payslip or offer letter</label>'
        '<textarea id="sd-text" rows="7" class="sd-text" data-nosave data-noshare spellcheck="false" '
        'placeholder="Basic Salary 50,000&#10;House Rent Allowance 20,000&#10;Special Allowance 30,000&#10;Gross Earnings 1,00,000"></textarea>'
        '<span class="small">Open the document, select all, copy, and paste here. Lines like “Basic 50,000” work best.</span></div>'
        '<div class="sd-row"><button type="button" class="btn sd-read">Read this text</button> '
        '<button type="button" class="btn ghost sd-try">Try a made-up payslip</button></div>'
        '<div class="sd-pick"><label class="btn ghost sd-file">Choose a PDF that has text'
        '<input type="file" accept="application/pdf,.pdf" class="sd-pdf" aria-label="Choose a payslip or offer letter PDF"></label>'
        '<div class="sd-row sd-pwrow" hidden><input type="password" class="sd-pw" autocomplete="off" aria-label="PDF password" '
        'placeholder="Password for this PDF"><button type="button" class="btn small sd-pwgo">Open</button></div></div>'
        '<details class="opt2 sd-ocrbox"><summary>Read a photo or scanned PDF <small>Optional, loads a reader on your device</small></summary>'
        '<p class="small">A photo or a scan has no text to copy, so a text reader has to look at the picture. The first time you press the '
        'button below, your browser loads a reader (about 7 MB, from this site and nowhere else) and then works on your device. '
        'The picture is never uploaded. Reading takes from a few seconds to a minute, and it can misread digits: check every figure.</p>'
        '<button type="button" class="btn sd-ocr-go">Read a photo or scanned PDF</button>'
        '<div class="sd-ocr-pick" hidden><label class="btn ghost sd-file">Choose a photo or scanned PDF'
        '<input type="file" accept="image/*,application/pdf,.pdf" class="sd-img" aria-label="Choose a photo or a scanned PDF"></label></div>'
        '</details>'
        '<div class="sd-progwrap" hidden><label class="small sd-proglabel" for="sd-prog">Working</label>'
        '<progress id="sd-prog" class="sd-prog" max="100" value="0"></progress>'
        '<button type="button" class="btn ghost small sd-cancel">Cancel</button></div>'
        '<p class="sd-status" role="status" aria-live="polite"></p>'
        '</fieldset>'
    )

    pay = (
        ns(seg("basis", "The figures below are", [("month", "A month"), ("year", "A year")], "A payslip is a month; an offer letter’s table is usually a year"))
        + F("basic", "Basic pay", "", ph="50,000")
        + F("da", "Dearness allowance (DA)", "Part of the salary on which PF is worked, if you have it")
        + F("hra", "House rent allowance (HRA)")
        + F("lta", "Leave travel allowance (LTA)")
        + F("special", "Special, flexi and other allowances", "Everything else that is paid in cash")
        + F("conv", "Conveyance or transport allowance")
        + F("medical", "Medical allowance")
        + F("bonus", "Bonus, variable or performance pay", "Paid in cash")
        + F("meal", "Meal card or food coupons", "Tax-free up to ₹200 a meal when it is a card or coupon")
        + F("meals", "Meals a month on the meal card", "Days you eat from it, up to 31; 22 working days if blank", ph="22", val="22")
        + F("tel", "Telephone or internet reimbursement")
        + F("gross", "Gross pay on the document", "Used to check the parts; blank means the parts added up")
    )
    employer = (
        F("ctc", "CTC, for a year", "Cost to company on the letter, always a year here")
        + F("epfer", "Employer’s PF", "Paid by your employer on top of your pay")
        + F("npser", "Employer’s NPS")
        + F("grat", "Gratuity provision")
        + F("ins", "Insurance paid by your employer")
    )
    taken = (
        F("epfee", "Your PF", "Taken from your pay")
        + F("pt", "Professional tax")
        + F("tds", "Income tax (TDS) on the slip")
        + F("net", "Net pay on the document", "Used to check the sums")
    )
    facts = (
        seg("city", "Where you live", [("metro", "Big 8 city"), ("other", "Elsewhere")], "Mumbai, Delhi, Kolkata, Chennai, Bengaluru, Hyderabad, Pune or Ahmedabad", p="city", pick=1)
        + fld("rent", "Rent you pay a year", "Old regime only. Blank means none, so HRA is fully taxed there", p="rent")
        + fld("age", "Your age on 31 March", "", "30", p="age")
        + fld("c80x", "More 80C savings a year", "Besides your PF. Old regime only")
        + fld("ded", "Other old-regime deductions a year", "80D, home-loan interest, 80CCD(1B)")
    )
    form = (
        pick
        + ui.fs("2. Check what we found", pay, "Every figure can be changed. A tag shows whether it was read from your text.")
        + ui.fs("Paid by your employer on top of your pay", employer)
        + ui.fs("Taken from your pay", taken)
        + ui.fs("3. A few facts", facts)
    )

    links = {s: ui.BASE + s + "/" for s in
             ["salary-structure-optimiser", "hra-calculator", "employer-nps-calculator", "compare-job-offers", "payslip-checker",
              "rent-to-parents-calculator", "in-hand-salary-calculator", "old-vs-new"]}
    for s in ["leave-travel-allowance", "meal-vouchers", "employer-nps-contribution", "hra-exemption"]:
        b = ui.BYSLUG.get(s)
        if b:
            links[s] = b["url"]

    css = (
        ".sd-priv{margin:0 0 12px;padding:10px 12px;border-left:3px solid var(--green);background:var(--face)}"
        ".sd-row{display:flex;gap:10px;flex-wrap:wrap;margin:8px 0}"
        ".sd-pick{margin:12px 0}.sd-file{position:relative;cursor:pointer}"
        ".sd-file input{position:absolute;inset:0;opacity:0;cursor:pointer;width:100%;height:100%}"
        # the file input is invisible over its label button, so its focus ring is drawn on the label
        ".sd-file:focus-within{outline:2px solid var(--accText);outline-offset:2px}"
        ".sd-ocrbox{margin:12px 0}.sd-ocr-pick{margin-top:10px}"
        ".sd-progwrap{margin:12px 0}.sd-prog{width:100%;height:14px;display:block;margin-top:4px}"
        ".sd-status{margin:8px 0 0;font-size:15px}.sd-status.bad{color:var(--red)}"
        ".sd-conf{display:inline-block;margin-left:8px;padding:0 6px;font-size:11.5px;font-weight:700;letter-spacing:.02em;"
        "text-transform:uppercase;border:1px solid var(--rule);color:var(--muted)}"
        ".sd-conf[data-c=ok]{color:var(--green);border-color:var(--green)}.sd-conf[data-c=check]{color:var(--accText);border-color:var(--accText)}"
        ".sd-box{margin:16px 0;padding:12px 14px;border:1px solid var(--rule);background:var(--face)}"
        ".sd-box h3{margin:0 0 6px;font-size:16px}.sd-box ul{margin:6px 0 0;padding-left:20px}.sd-box li{margin:5px 0}"
        ".sd-acts{display:flex;gap:10px;flex-wrap:wrap;margin:14px 0}.sd-acts .btn{text-align:center}"
    )

    sections = [
        ("How it works", ui.steps([
            ("Give it the text", "Paste the text of a payslip or offer letter, choose a PDF that has text (your browser reads it with pdf.js, "
             "the reader this site already uses for Form 16), or read a photo or a scanned PDF with a text reader that runs on your device."),
            ("Check the figures", "Each line is matched by the words next to its number: Basic, HRA, special allowance, PF, professional tax, TDS and so on. "
             "It copes with ₹, Rs. and INR, Indian commas, “12.5 LPA” and “₹12 lakh”, and with monthly, annual and year-to-date columns. "
             "It tests the figures against the document’s own sums, and tags each one. Change any that is wrong."),
            ("Read the result", "Your take-home a month and a year in both regimes, worked with the same tax engine as the rest of the site, "
             "and the tax breaks that your pay structure leaves unused."),
        ])),
        ("What it reads", "<p>Basic, DA, HRA, LTA, special and flexi allowances, conveyance, medical allowance, bonus and variable pay, meal card, "
         "telephone, gross pay, CTC, your PF and your employer’s, employer NPS, gratuity, insurance, professional tax, TDS and net pay. Anything else with an "
         "amount is listed so you can see what was left out. It does <b>not</b> read your name, PAN, bank account or address, and it keeps no copy of "
         "the text.</p>"),
        ("What it assumes", ui.bullets([
            "A figure for a month is multiplied by 12. A payslip with a one-off bonus or arrears will overstate the year: remove them first.",
            "HRA is tax-free only in the old regime, and only when you give your rent. The tax-free part is the least of the HRA you get, "
            "rent less 10% of basic pay with DA, and 50% (a Big 8 city) or 40% of basic pay with DA.",
            "A meal card or food coupons are tax-free up to ₹200 a meal, for the meals a month you give (22 working days unless you change it, "
            "₹52,800 a year), in both regimes. A cash meal allowance is fully taxed.",
            "LTA, conveyance, medical and telephone allowances are counted as taxable pay. LTA is tax-free in the old regime only against travel bills.",
            "Employer NPS is tax-free up to 14% of basic pay and DA in the new regime and 10% in the old. Employer PF, NPS and superannuation "
            "together above ₹7.5 lakh a year are taxed. Both are in the sums.",
            "The old regime counts your PF and the professional tax, with the 80C and other deductions you add below. "
            "The new regime allows none of these, only the standard deduction.",
            "Your tax is worked on this one pay for the whole year, for a resident with no other income. Your employer’s TDS follows your declarations "
            "and the months left, so it differs.",
        ])),
        ("Reading a photo or a scan", "<p>Pictures need a text reader (OCR). This page uses Tesseract.js, an open-source reader, and its English data. "
         "Both are copied into this site, so pressing the button fetches nothing from any other website, and the picture never leaves "
         "your device. The first reading loads about 7 MB and takes longer. Photos work best when they are flat, well lit and sharp. "
         "OCR can swap digits (a 5 for a 6, a 0 for an 8), so check every figure in the table before you rely on the result.</p>"),
        ("Questions", ui.faq([
            ("Is my payslip uploaded anywhere?", "No. The text, the PDF and the photo are read in your browser. This page makes no requests to any "
             "other site, and the figures are not saved unless you press the button to save a few of them to your profile."),
            ("My PDF has no text.", "Then it is a scan or a photo. Use “Read a photo or scanned PDF” above, or paste the text from the original."),
            ("The figures came out wrong.", "Change them in the table: the result follows at once. Layouts vary a lot, so treat the tags as a guide, "
             "and use the “month or year” choice if the table is in the wrong unit."),
            ("Why does my TDS differ from your tax?", "Payroll works from your declared investments and rent, and spreads the tax over the months left in the year. "
             "The payslip checker compares one slip with the rules."),
        ])),
    ]

    return [dict(
        slug="salary-slip-decoder",
        group="salary",
        order=14,
        name="Salary slip and offer letter decoder",
        blurb="Paste a payslip or offer letter, or pick a PDF or photo: your browser reads it, and you see your take-home in both regimes and the breaks you miss.",
        desc="Salary slip and offer letter decoder: paste one, or pick a PDF or photo; your browser reads it and "
             "shows take-home in both regimes and the breaks you miss.",
        keywords=["payslip", "salary slip", "offer letter", "ocr", "read pdf", "ctc breakup", "take home", "in hand", "scan", "photo",
                  "decode", "salary structure", "lpa"],
        h1="Salary slip and offer letter decoder",
        lede="Paste your payslip or offer letter, or pick a PDF or a photo. Your browser reads the figures, you correct any it got wrong, "
             "and you see what you take home each month in both regimes and which tax breaks your pay structure misses. "
             "Nothing is uploaded.",
        form=form,
        script="t/sd-tool.js",
        scripts=["t/doc-parse.js", "t/sd-parse.js", "t/sd-ocr.js"],
        example={"basis": "month", "basic": "50000", "hra": "20000", "special": "25000", "lta": "5000", "gross": "100000",
                 "epfee": "3000", "epfer": "3000", "pt": "200", "tds": "6500", "net": "90300", "city": "metro", "rent": "240000", "age": "30"},
        layout="stack",
        out_title="What your pay comes to",
        empty="Choose a file, paste a payslip or offer letter, or type the figures.",
        assume="Works on one month’s pay (times 12) or a yearly break-up, for a resident with no other income. It leaves out a one-off "
               "bonus, arrears, perks and income from other sources. Tax comes from the same engine as the slab calculator.",
        data=dict(links=links),
        who=["salaried", "student"],
        related=["hra-exemption", "employer-nps-contribution", "meal-vouchers", "leave-travel-allowance", "standard-deduction",
                 "choose-the-cheaper-regime", "claim-what-your-employer-missed", "remote-area-allowance",
                 "armed-forces-field-and-high-altitude-allowances", "running-allowance-for-transport-staff",
                 "underground-allowance-for-miners", "helper-allowance", "academic-and-research-allowance",
                 "laptop-from-your-employer"],
        css=css,
        sections=sections,
        sources=[("Income-tax Rules, 2026: perquisites, meals up to ₹200 (rule 15)", "https://wm.incometaxindia.gov.in/w/rule-15-23"),
                 ("Income-tax Act, 2025, section 124: employer contributions to the pension scheme", "https://www.incometaxindia.gov.in/w/section-124-98"),
                 ("Income-tax Act, 2025 on India Code", "https://www.indiacode.nic.in/"),
                 ("Employees’ Provident Fund Organisation", "https://www.epfindia.gov.in/"),
                 ("Tesseract.js (Apache-2.0), the reader used for photos and scans", "https://github.com/naptha/tesseract.js"),
                 ("pdf.js (Apache-2.0), the reader used for PDFs", "https://github.com/mozilla/pdf.js")],
        verified="2026-12-10",
    )]
