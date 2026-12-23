"""Tax notice risk checker: a pre-filing self-check of the common triggers for an automated notice."""


def tools(ui):
    fld, seg, chk, fs, opt = ui.fld, ui.seg, ui.chk, ui.fs, ui.opt
    form = (
        fs("Income you plan to report",
           fld("p_sal", "Salary", "Gross, a year", "0")
           + fld("p_int", "Interest", "Savings, FD, post office", "0")
           + fld("p_div", "Dividends", "", "0")
           + fld("p_rent", "Rent received", "Before the 30% deduction", "0")
           + fld("p_cg", "Capital gains", "Shares, funds, property, crypto", "0")
           + fld("p_biz", "Business or profession", "Gross receipts or turnover", "0"),
           "Type the figures as they will appear in your return. Leave blank what you have none of.")
        + opt("Income shown in your AIS and Form 26AS",
              fld("a_sal", "Salary", "", "0") + fld("a_int", "Interest", "", "0") + fld("a_div", "Dividends", "", "0")
              + fld("a_rent", "Rent", "", "0") + fld("a_cg", "Capital gains (sale value or gain as listed)", "", "0")
              + fld("a_biz", "Business receipts", "", "0"),
              "Download it from the e-filing portal. Blank means you haven’t looked yet.")
        + fs("Tax deducted and refund",
             fld("t_claim", "TDS you will claim", "From your own records", "0")
             + fld("t_26as", "TDS shown in Form 26AS", "Blank if you haven’t checked", "0")
             + fld("refund", "Refund you expect", "", "0"))
        + fs("Deductions you will claim",
             seg("regime", "Regime you will file in", [("new", "New"), ("old", "Old")], p="regime")
             + fld("d80c", "80C (now 123)", "PPF, ELSS, life insurance, EPF", "0")
             + fld("d80d", "80D (now 126)", "Health insurance", "0")
             + fld("d_home", "Home loan interest", "", "0", p="home")
             + fld("d80g", "80G donations (now 133)", "", "0")
             + fld("d80e", "80E education loan interest", "Now section 129", "0")
             + fld("d_oth", "Other deductions", "NPS extra, 80TTA, and the rest (now sections 124 to 154)", "0")
             + fld("hra", "HRA exemption", "", "0", p="hra")
             + fld("rent", "Rent you paid in the year", "", "0", p="rent")
             + fld("f16", "Total deductions shown in Form 16", "Blank if you have no Form 16 (called Form 130 from tax year 2026-27)", "0")
             + chk("proof", "I hold proof for every claim above what Form 16 shows", "Receipts, certificates, statements")
             + chk("lpan", "I have my landlord’s PAN")
             + chk("g_cash", "Some donation was paid in cash above ₹2,000")
             + chk("g_unv", "I have not checked that every charity is registered for 80G"))
        + opt("Big transactions during the year",
              fld("x_cash", "Cash deposited in bank accounts", "", "0") + fld("x_prop", "Property bought or sold", "", "0")
              + fld("x_forex", "Foreign travel or money sent abroad", "", "0") + fld("x_card", "Credit-card spend", "", "0")
              + fld("x_inv", "Shares and mutual funds bought", "", "0"),
              "The department receives these from banks, registrars and card companies.")
        + fs("Other facts",
             chk("fa", "I have foreign assets or foreign income")
             + chk("fa_sched", "I will fill Schedule FA in my return")
             + chk("iea", "I have business income and chose the old regime in my return, filed on time")
             + chk("late", "I will file after the due date")
             + chk("prior", "I had a notice or demand in an earlier year that is not closed")
             + fld("emp", "Employers in the year", "Number", "1")
             + chk("std2", "The standard deduction or rebate is counted against each employer’s salary separately"))
    )
    srcs = [
        ("Income Tax Department: e-filing portal, AIS and Form 26AS", "https://www.incometax.gov.in/iec/foportal/"),
        ("Income-tax Act, 2025 on India Code", "https://www.indiacode.nic.in/"),
        ("Income-tax Rules, 2026, as notified on 20 March 2026 (PDF)",
         "https://www.incometaxindia.gov.in/documents/d/guest/en-notified-it-rules-2026-20-03-2026-pdf"),
    ]
    levels = ui.table(["Level", "Meaning"], [
        ["High", "A rule is clearly not met, or the gap against the department’s own records is large. An adjustment or notice is likely if you file as entered."],
        ["Medium", "A gap or a pattern the department’s checks often pick up. Worth fixing or keeping proof."],
        ["Low", "A reminder. It rarely triggers a notice on its own."]])
    rules = ui.bullets([
        "<b>Income lower than AIS by more than ₹1,000 and 1%.</b> This page’s own cut-off. High if you report nothing for that head, or the gap is ₹10,000 and 10% or more. <i>Status: Our rule of thumb.</i>",
        "<b>TDS claimed above Form 26AS.</b> Credit is given for tax that shows against your PAN. High if the excess is ₹1,000 or more. <i>Status: Our rule of thumb.</i>",
        "<b>Landlord’s PAN when rent is over ₹1 lakh a year.</b> Part of the HRA declaration (Form 124, once 12BB) and Rule 279. <i>Status: From this site’s HRA page, checked 2026-12-08; not re-read at the source today.</i>",
        "<b>Cash donations above ₹2,000 get no 80G deduction.</b> Section 80G (now 133). <i>Status: From this site’s 80G page, checked 2026-12-08.</i>",
        "<b>Deductions in the return above Form 16.</b> A claim you make only in the return needs proof if asked. <i>Status: Our rule of thumb.</i>",
        "<b>Large refund: ₹50,000 and half your TDS (High: ₹1 lakh and 80%).</b> Big refunds get a closer look. <i>Status: Our rule of thumb.</i>",
        "<b>Big transactions: ₹10 lakh each (₹45 lakh for property).</b> Levels at which banks, registrars and card companies report to the department. High if they add up to more than your reported income. <i>Status: Resolved 2026-12-10 against rule 237 of the Income-tax Rules, 2026 (Notification 22/2026): ₹10 lakh for cash deposits and withdrawals and for card bills paid other than in cash, and ₹45 lakh for buying, selling or gifting property (not ₹30 lakh, the level under the old rules).</i>",
        "<b>Business person using the old regime must choose it in a return filed on time.</b> This was Form 10-IEA under the old rules. Under the Income-tax Rules, 2026 (rule 136) the option is made in the return itself, so no separate form is needed from tax year 2026-27. <i>Status: Resolved 2026-12-10 against rule 136 and section 202(4) of the Act.</i>",
    ])
    return [dict(
        slug="tax-notice-risk-checker",
        group="filing",
        order=44,
        name="Tax notice risk checker",
        blurb="Before you file, see which parts of your return often draw an automated notice, ranked High, Medium or Low, with the fix for each.",
        keywords=["notice", "143(1)", "mismatch", "scrutiny", "ais", "26as", "tds mismatch", "refund flagged", "defective", "pre-filing"],
        h1="Tax notice risk checker",
        lede="Enter what you plan to file and, if you can, what your AIS and Form 26AS show. You get the common triggers "
             "that apply, in order, with the reason and the next step. It does not predict a notice.",
        form=form,
        script="t/nr-check.js",
        example={"p_sal": "1800000", "p_int": "20000", "a_sal": "1800000", "a_int": "60000", "a_cg": "250000",
                 "t_claim": "205000", "t_26as": "190000", "regime": "old", "d80c": "150000", "d80d": "25000",
                 "d80g": "30000", "g_cash": True, "f16": "100000", "hra": "120000", "rent": "300000",
                 "x_cash": "1200000", "refund": "70000"},
        layout="stack",
        out_title="Likely triggers",
        empty="Enter your numbers to see the triggers.",
        sections=[
            ("How to read it", f"<p>Each line is a common trigger, not a forecast. A High line means a rule or a record "
             f"points the wrong way; fixing it before you file costs less than answering a notice later. Check every "
             f"figure against your AIS and the e-filing portal.</p>{levels}"),
            ("What to do before you file", ui.steps([
                ("Download your AIS and Form 26AS", f"Compare each head and your TDS. {ui.tool('check-ais-and-form-26as', 'How to check AIS and Form 26AS')} and the {ui.tool('tds-reconciliation', 'TDS reconciliation')} tool help, and the {ui.tool('ais-matcher', 'AIS and Form 26AS matcher')} reads the file for you."),
                ("Fix what you can at the source", "Ask the deductor to correct a wrong entry; give feedback on the AIS for a wrong one."),
                ("Run the " + ui.tool("pre-filing-checklist", "pre-filing checklist"), "Then file, and check the " + ui.tool("intimation-143-1-checker", "intimation under 143(1)") + " when it arrives."),
            ])),
            ("If you already have a notice", ui.bullets([
                f"A figure mismatch: {ui.tool('reply-to-a-mismatch-notice', 'reply to a mismatch notice')}.",
                f"An error in the intimation: {ui.tool('rectification-request', 'rectification request')}.",
                f"Income left out: the {ui.tool('updated-return-calculator', 'updated return calculator')}.",
                f"Two employers: the {ui.tool('two-employers-tax-calculator', 'two employers calculator')}.",
                f"Foreign assets: the {ui.tool('schedule-fa-helper', 'Schedule FA helper')}."])),
            ("The rules this page uses", rules),
            ("Questions", ui.faq([
                ("Does a High line mean I will get a notice?", "No. It means the common checks would pick it up if you file as entered. "
                 "Many people with a High line are never contacted, and some with none are."),
                ("Is my data sent anywhere?", "No. The sums run in your browser; nothing is uploaded."),
            ])),
        ],
        sources=srcs,
        verified="2026-12-08",
        assume="Information, not advice. It checks only what you type, with rules of thumb marked on the page. It does not read your AIS. Verify every figure on the e-filing portal and see a chartered accountant for a notice.",
        css=".nr-f{border-left:4px solid var(--rule);padding:.5rem .8rem;margin:.6rem 0;background:var(--face)}"
            ".nr-f p{margin:.25rem 0}.nr-3{border-left-color:var(--red)}.nr-2{border-left-color:var(--accText)}"
            ".nr-1{border-left-color:var(--muted)}.nr-l{font-weight:700;margin-right:.4rem}.nr-3 .nr-l{color:var(--red)}"
            ".nr-2 .nr-l{color:var(--accText)}.nr-1 .nr-l{color:var(--muted)}",
    )]
