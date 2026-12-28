"""Refunds and late, revised and updated returns: four calculators in the "filing" group. The sums are in
static/t/ret-core.js; each page has a one-line script that hands its function to TB.tool. See _src/TOOLS.md."""

VERIFIED = "2026-12-17"

SRC_ACT = ("Finance Act, 2026 (Gazette of 30 March 2026): section 263(5) and 263(6) amended, section 267(5) "
           "substituted, section 428 substituted (the late fee and the fee for a late revised return), section 439(13A)",
           "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
SRC_ACT_COPY = ("Finance Act, 2026, full text (a TaxGuru copy of the Gazette text, read on this date)",
                "https://taxguru.in/income-tax/finance-act-2026.html")
SRC_MEMO = ("Budget 2026: Memorandum explaining the Finance Bill (revised return to twelve months, updated return "
            "after a reassessment notice, loss reduction)", "https://www.indiabudget.gov.in/doc/memo.pdf")
SRC_437 = ("Income Tax Department: section 437 of the Income-tax Act, 2025 (interest on refunds)",
           "https://www.incometaxindia.gov.in/w/section-437-6")
SRC_NAV = ("Income Tax Department: section number navigator, 1961 Act to 2025 Act (154 to 287, 148 to 280, "
           "245 to 438)", "https://www.incometaxindia.gov.in/documents/20117/43138/new-income-tax-bill-2025-navigator.pdf")
SRC_DUE = ("Press Information Bureau: CBDT extends the due date for audit-case returns for AY 2026-27 to 21 November "
           "2026 (Circular 07/2026)", "https://www.pib.gov.in/PressReleseDetailm.aspx?PRID=2316050&reg=3&lang=1")
SRC_PORTAL = ("Income-tax e-filing portal: returns, refunds and rectification help",
              "https://www.incometax.gov.in/iec/foportal/")
SRC_RFAQ = ("Income Tax Department: Income Tax Returns FAQs (FAQ 7: belated return by 31 December 2026, fee ₹1,000 up "
            "to ₹5 lakh of income and ₹5,000 above; FAQ 12 and 13: time limits and the updated return)",
            "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/%20income%20tax%20returns-faq")
SRC_ITR1 = ("Income Tax Department: ITR-1 (Sahaj) FAQs (FAQ 19: from AY 2026-27 a revised return can be filed up to the "
            "end of the assessment year, 31 March)", "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/ITR1-FAQ")
SRC_EV = ("Income Tax Department: e-verify your return FAQs (30 days; otherwise treated as not filed; condonation of delay)",
          "https://www.incometax.gov.in/iec/foportal/help/e-filing-e-verify-your-return-faq")
SRC_CAL = ("TaxGuru: AY 2026-27 ITR due dates under the Finance Act, 2026 (31 July, 31 August, 31 October, "
           "31 December belated, 31 March revised; old-regime choice for business income in a return filed by the due date)",
           "https://taxguru.in/income-tax/ay-2026-27-itr-due-dates-finance-act-2026.html")

YEARS_NOW = [("2025-26", "2025-26"), ("2026-27", "2026-27")]
PORTAL = '<a href="https://www.incometax.gov.in/iec/foportal/" rel="noopener">e-filing portal</a>'



# ---- BEGIN round-92 refund-estimator: what the status says, and the next step (English on every language version).
# Read on 27 December 2026: Refund Status User Manual (SRC_STATUS): "starts only after the return is e-verified"; "Usually, it takes 4-5
# weeks"; the four statuses; the reasons a refund fails. Nine months: section 270(4), Gazette p. 305 (old 143(1), second proviso).
SRC_STATUS = ("Income Tax Department: Refund Status user manual (4 to 5 weeks, the statuses, why a refund fails)",
              "https://www.incometax.gov.in/iec/foportal/help/refund_status_user_manual")


def refund_status(ui):
    t = ui.tool
    items = [
        ("Not processed yet", "The portal says a refund usually takes 4 to 5 weeks after you e-verify. Past that, look for an email or a notice in your account. "
         "The law lets the department take up to nine months from the end of the financial year in which you filed (section 270(4) from tax year 2026-27, 143(1) of the 1961 Act before). "
         f"See {t('tax-time-limits-checker', 'the last date')}."),
        ("Processed, but less than I claimed", f"Open the intimation and compare it line by line with your return. {t('intimation-143-1-checker', 'Find the line that differs')}. "
         f"If the department missed something, ask for a {ui.brk('rectification-request', 'correction')}."),
        ("Adjusted, in full or in part", f"It went towards an old tax demand. {t('refund-adjusted-against-demand', 'Check the demand and draft a reply')}. "
         "You can still object if the demand is wrong."),
        ("Failed", "The usual reasons: the bank account is not validated, its name does not match your PAN, the IFSC is wrong, the account is closed, or your PAN is "
         "inoperative. Fix that first, then <a href=\"#reissue\">ask for the refund again</a>."),
        ("Issued, but not in my bank", "Check the account you gave in the return, not only the one you use. If the status later turns to failed, "
         "<a href=\"#reissue\">ask for it again</a>. If not, raise a grievance on the portal."),
    ]
    return ('<div lang="en-IN" id="rstatus"><p><b>What does your refund status say?</b> Pick one.</p>'
            + "".join(f"<details><summary>{a}</summary><p>{b}</p></details>" for a, b in items)
            + "<p>Waiting? The calculator below adds the interest due to you, if you give the dates. "
            + t("refund-not-received", "Late already? See your next step and a note to send") + ".</p></div>")  # link: round-110
# ---- END round-92 refund-estimator


def tools(ui):
    E, fld, seg, sel, chk, date = ui.E, ui.fld, ui.seg, ui.sel, ui.chk, ui.date
    tool, faq, steps, bullets, table = ui.tool, ui.faq, ui.steps, ui.bullets, ui.table
    css = (".ret-note{font-size:13px;color:var(--muted)}"
           ".ret-wait{margin:10px 0 14px}.ret-wait h2{font-size:17px;margin:0 0 4px}.ret-wait .bullets{margin:0}"
           ".ret-ask{margin:10px 0 14px}.ret-ask p{margin:0 0 6px}"
           "@media (scripting:none){.ret-wait[hidden]{display:block!important}.ret-ask{display:none}}")

    # ------------------------------------------------------------------ refund estimator
    refund_form = (
        ui.fs("Your tax for the year",
              sel("yr", "Tax year", YEARS_NOW, "2025-26 is the year that ended on 31 March 2026", pick="2025-26")
              + fld("tax", "Your tax for the year, with cess", "From your return or the tax payable line of your "
                    "computation. Leave blank to work it out below", "85,000")
              + ui.opt("Work out my tax instead",
                       seg("regime", "Regime", [("new", "New"), ("old", "Old")], p="regime")
                       + fld("sal", "Gross salary", "Before the standard deduction", "12,00,000", p="salary")
                       + fld("oth", "Other income", "Interest, rent after its 30% deduction, and the like")
                       + fld("ded", "Deductions in the old regime", "80C, 80D and the rest (now sections 123 to 154); ignored in the new regime")
                       + fld("age", "Your age on 31 March", "60 and 80 change the old regime only", "30", p="age"),
                       "Optional"))
        + ui.fs("What has already been paid",
                fld("tds", "TDS on your salary", "Form 130 (Form 16) and Form 26AS show it", "1,10,000")
                # round-101 refund-estimator: the other four are folded; tools.js opens the fold when one holds a figure
                + ui.opt('<span lang="en-IN">Other tax already paid</span>',
                fld("tds2", "TDS on interest, rent and other income", "Banks, tenants, payers of dividends: see Form 26AS and the AIS")
                + fld("tcs", "TCS", "Tax collected at source, on foreign remittances or an overseas tour package")
                + fld("adv", "Advance tax", "Paid in instalments during the year")
                + fld("sat", "Self-assessment tax", "Paid when you filed, with the challan"),
                '<span lang="en-IN">TDS by a bank or tenant, TCS, advance tax, self-assessment tax</span>'))
        + ui.opt("Dates, for the interest on a refund",
                 seg("filed", "Your return was filed", [("on", "By the due date"), ("late", "After the due date")],
                     "Due dates: 31 July for salaried people, 31 August for non-audit business income")
                 + date("fdate", "Date you filed", "Needed only if you filed late")
                 + date("rdate", "Date the refund came, or you expect it", "Interest runs to this day"),
                 "Optional"))
    interest_table = table(
        ["Your return was", "Interest on a refund of TDS, TCS or advance tax runs from", "Rate"],
        [["Filed by the due date", "1 April after the tax year (1 April 2026 for 2025-26) to the day the refund is paid",
          "0.5% a month or part of a month"],
         ["Filed after the due date", "The day you filed to the day the refund is paid", "0.5% a month or part of a month"],
         ["Refund under 10% of your tax", "No interest on that refund", "Nil"]])
    refund = dict(
        slug="refund-estimator",
        group="filing", order=40, who=["salaried", "senior", "student", "inv", "nri"],
        name="Income tax refund estimator",
        blurb="Your tax against the TDS, TCS and advance tax already paid: the refund or the tax due, the interest on a "
              "refund and why refunds get held up.",
        desc="Income tax refund estimator: your tax against TDS, TCS and advance tax paid, the refund or tax due, the "
             "interest on a refund and why refunds get held up.",
        keywords=["refund", "tds refund", "refund status", "refund interest", "244a", "437", "refund delay",
                  "refund not received", "excess tds"],
        h1="Income tax refund estimator",
        lede="Put your tax for the year against what has already been paid. You see the refund or the tax still due, "
             "the interest a refund earns, and what usually holds a refund up.",
        # ---- BEGIN round-101 refund-estimator: two buttons (ret-refund.js), so only one of the two jobs is in view. Without a script
        # the waiting block shows and the buttons do not. Links to #waiting open it. (pre is on the English page only.)
        pre=('<div class="ret-ask"><p id="ret-askq"><b>What do you need?</b></p><div class="seg" role="group" aria-labelledby="ret-askq">'
             '<button type="button" data-ret="est" aria-pressed="true">Estimate my refund</button>'
             '<button type="button" data-ret="filed" aria-pressed="false">I have already filed</button></div></div>'
             '<section class="ret-wait" id="waiting" hidden><h2>Already filed and waiting for your refund?</h2>'
             "<p>A refund is not certain until the department has processed your return. It can come out lower, or nil.</p>"
             + refund_status(ui) + "<details><summary><b>Five things that hold up a refund</b></summary>" + bullets([
            "<b>Not e-verified?</b> A return that is not e-verified within 30 days is treated as not filed. "
            "<a href=\"#status\">Check your refund status</a>.",
            "<b>Bank account not pre-validated?</b> Refunds go only to an account in your name, linked to your PAN and "
            f"validated on the portal. See {ui.brk('claim-a-tds-refund')}.",
            "<b>Figures don’t match?</b> TDS that doesn’t show in Form 26AS, or AIS income your return leaves out, can "
            f"cut the refund or lead to a notice. See {ui.brk('reply-to-a-mismatch-notice')}.",
            "<b>Adjusted against an old demand?</b> The department can set the refund off against a past demand after "
            f"writing to you. Reply on the portal if you disagree; the {tool('notice-explainer', 'notice explainer')} "
            "covers it.",
            "<b>Refund failed?</b> Ask for it again through Refund Reissue. "
            "<a href=\"#reissue\">Refund Reissue steps</a>."]) + "</details></section>"),
        # ---- END round-101 refund-estimator
        ids={"Check your refund status": "status", "Refund failed? Steps": "reissue"},
        form=refund_form,
        script="t/ret-refund.js", scripts=["t/itax-lib.js", "t/ret-core.js"],
        css=css,
        empty="Enter your tax and what has been paid to see the refund.",
        example={"yr": "2025-26", "tax": "85000", "tds": "110000", "filed": "on", "rdate": "2026-10-01"},
        assume="Interest is worked out on the refund of TDS, TCS and advance tax only. A refund that comes from "
               "self-assessment tax is rare and is left out. The department decides the actual refund and date.",
        related=["claim-a-tds-refund", "belated-return-2025-26", "advance-tax", "lower-tds-certificate"],
        next=[("lower-tds-certificate-calculator", "TDS more than your tax? Lower TDS certificate calculator", "en")],  # round-65 lower-tds-certificate-calculator
        sections=[
            ("How the refund is worked out", steps([
                ("Find your tax", "The tax on your total income for the year, with 4% cess. Type it in, or let the "
                 "calculator work it out from your income in either regime."),
                ("Add up what has been paid", "TDS on salary and on other income (Form 26AS and the AIS show it), TCS, "
                 "advance tax and self-assessment tax."),
                ("Subtract", "If you have paid more than the tax, the difference comes back as a refund. If less, you pay "
                 "the balance before you file."),
                ("Add interest", "A refund carries simple interest at 0.5% for every month or part of a month. The start "
                 "date depends on whether the return was on time.")])),
            ("Interest on a refund", f"<p>Section 244A of the 1961 Act, now section 437 of the Income-tax Act, 2025, "
             f"pays simple interest on a refund. A part of a month counts as a whole month. The interest is taxable in "
             f"the year you receive it.</p>{interest_table}"
             f"<p>Interest stops for any delay you caused, such as verifying the return late. The refund must also be "
             f"at least 10% of the tax for the interest to be paid.</p>"),
            ("Worked example", "<p>Meera’s tax for 2025-26 is ₹85,000. Her employer deducted ₹1,10,000 as TDS. She "
             "filed on time, so the refund is ₹1,10,000 − ₹85,000 = ₹25,000. Interest runs from 1 April 2026. If the "
             "refund arrives on 1 October 2026, that is 7 months (six full months and the day that starts the "
             "seventh): ₹25,000 × 0.5% × 7 = ₹875. She receives ₹25,875.</p>"),
            ("Why a refund gets held up", bullets([
                "<b>The return isn’t verified.</b> A return that is not e-verified within 30 days is treated as not filed.",
                "<b>The bank account isn’t pre-validated.</b> Refunds go only to an account in your name, linked to your "
                "PAN and validated on the portal. A closed account or a wrong IFSC code fails the credit.",
                "<b>PAN and Aadhaar aren’t linked.</b> An inoperative PAN can stop refunds until it is linked.",
                "<b>The figures don’t match.</b> TDS in your return that doesn’t show in Form 26AS, or income in the AIS "
                "that your return leaves out, can cut the refund or lead to a notice.",
                "<b>Past demands.</b> The department can adjust the refund against an old demand after writing to you "
                "(section 245 of the 1961 Act, now 438). Reply on the portal if you disagree.",
                "<b>The return is defective or selected for checking.</b> Reply to the notice by its date."])),
            ("Check your refund status", f"<p>Log in to the {PORTAL} with your own PAN and password, then go to e-File, "
             f"Income Tax Returns, View Filed Returns, and open the return. It shows whether the return is verified, "
             f"processed, and whether a refund has been issued or failed. Never share your password or OTP with "
             f"someone who rings you about a refund.</p>"),
            ("Refund failed? Steps", steps([
                ("Have a validated bank account", "Refund Reissue lists only validated accounts. If yours isn’t there, "
                 "use the Add Bank Account link and validate it first."),
                ("Open Refund Reissue", f"On the {PORTAL}, go to Services, then Refund Reissue, and click Create Refund "
                 "Reissue Request. Pick the record and continue."),
                ("Choose the account and e-verify", "Select the validated account, click Proceed to Verification, and "
                 "e-verify (Aadhaar OTP, DSC or EVC)."),
                ("Keep the Transaction ID", "A success message shows a Transaction ID; save it. A confirmation also goes "
                 "to your registered email and mobile."),
                ("Track it", "Use View Refund Reissue Request under Refund Reissue to see the status.")])),
            ("Questions", faq([
                ("How long does a refund take?", "The department processes a verified return and issues the refund "
                 "afterwards. There is no fixed number of days in the law, and the time varies. If it is slow, check "
                 "verification and the bank account first."),
                ("Is the interest on a refund taxable?", "Yes. It is income from other sources in the year you receive it, "
                 "taxed at your slab rate."),
                ("What if I filed late?", "Interest on the refund counts only from the day you filed, not from 1 April. "
                 f"See the {tool('late-filing-fee-calculator', 'late filing fee calculator')} for the cost of filing late."),
                ("Can I get a refund of TDS if my income is below the taxable limit?", "Yes, but only by filing a return. "
                 f"Without one the TDS stays with the department. See {ui.brk('claim-a-tds-refund')}.")])),
        ],
        sources=[SRC_437, SRC_NAV, SRC_PORTAL, SRC_STATUS,
                 ("e-Filing portal: Refund Reissue user manual (Services, Refund Reissue, Create Refund Reissue Request)",
                  "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/refund-reissue-UM"),
                 ("Income Tax Department: section 244A of the 1961 Act, interest on refunds",
                  "https://www.incometaxindia.gov.in/w/section-244a-24")],
        verified=VERIFIED, out_title="Your result",
    )

    # ------------------------------------------------------------------ late filing fee
    # ---- BEGIN round-97 G19: from the day after the belated window shuts the page starts on the next year (ret-core.js
    # R.startOn), so say first what is left for 2025-26. English on every language version.
    D1, R1 = ui.DEADLINES["dec31"], ui.DEADLINES["mar31"]
    shut = (f"<b>Looking for 2025-26?</b> The last day for a belated return was {D1['long']}. If you never filed, only an "
            f"updated return is left: see the {tool('updated-return-calculator', 'updated return calculator')}.")
    late_note = '<div lang="en-IN">' + ui.until(D1["iso"], "", f'<p class="hint">{shut}'
        + ui.until(R1["iso"], f" If you did file, you can still correct it until {R1['long']}: see the "
                   f"{tool('revised-return-checker', 'revised return checker')}.") + "</p>", tag="div") + "</div>"
    # ---- END round-97 G19
    late_form = (
        late_note + ui.fs("Your return",
              sel("yr", "Tax year", YEARS_NOW, pick="2025-26")
              + seg("kind", "Your income", [("sal", "Salary etc."), ("biz", "Business"),
                                            ("aud", "Audit")],
                    "Salary, interest or gains: 31 July. Business without audit: 31 August. Business with audit: 31 October")
              + fld("inc", "Your total income for the year", "After deductions. It decides whether the fee is ₹1,000 or "
                    "₹5,000", "12,00,000")
              + chk("must", "I had to file anyway", "Tick if your income was below the exemption but a loss to carry forward, "
                    "an asset abroad, or deposits, bills, travel or TDS above the reported limits made the return compulsory")
              + fld("unpaid", "Tax still unpaid at the due date", "Your tax less TDS and advance tax. Nil if those "
                    "covered it all", "40,000")
              + date("fdate", "Date you will file", "Blank is today"))
        + ui.opt("Tax paid before you file, and what you could lose",
                 fld("pay", "Self-assessment tax you paid before filing")
                 + date("payon", "Date you paid it")
                 + fld("loss", "A loss from business or capital gains to carry forward", "The loss you would report this year")
                 + chk("oldr", "I wanted the old regime", "To claim deductions such as HRA or 80C"),
                 "Optional"))
    dates_tbl = table(
        ["Tax year", "Return due", "Last date, belated return", "Last date, revised return"],
        [["2025-26", "31 July 2026 (31 August 2026 for business without audit; 21 November 2026 with audit)", "31 December 2026", "31 March 2027"],
         ["2026-27", "31 July 2027 (31 August 2027 for business without audit; 31 October 2027 with audit)", "31 December 2027", "31 March 2028"],
         ["2024-25 and earlier", "Passed", "Passed", "Passed"]])
    late = dict(
        slug="late-filing-fee-calculator", rbar=True,  # round-94 F18
        group="filing", order=45, who=["salaried", "biz", "senior", "inv"],
        name="Late filing fee and interest calculator",
        blurb="Filed after the due date? The late fee, the 1% a month interest, the last date for a belated return, and what "
              "else a late return loses.",
        keywords=["late fee", "234f", "428", "belated return", "late filing", "missed deadline", "234a", "423",
                  "last date", "itr late"],
        h1="Late filing fee and interest calculator",
        lede="File after the due date and you pay a fee of ₹1,000 or ₹5,000, plus 1% a month on any tax still unpaid. "
             "See what it costs on your date, what waiting longer adds, and what else a late return gives up.",
        form=late_form,
        script="t/ret-late.js", scripts=["t/itax-lib.js", "t/ret-core.js"],
        css=css + ".retnow{margin:12px 0;padding:12px 14px;border:1px solid var(--line);border-radius:var(--r)}.retnow p{margin:6px 0}",  # round-94 F18
        empty="Enter your total income to see the cost of filing late.",
        example={"yr": "2025-26", "kind": "sal", "inc": "1200000", "unpaid": "40000", "fdate": "2026-12-20"},
        assume="Interest is on the tax left after TDS and advance tax, rounded down to ₹100, for each month or part of a "
               "month counted from the day after the due date. The fee is on total income, and nil when that income is "
               "not above the basic exemption of the new regime and you didn’t tick “I had to file anyway” (the "
               "requirement to file is tested on income before deductions such as 80C). The audit due date for 2025-26 "
               "is the extended 21 November 2026, for interest too: Circular 07/2026 makes no exception for it (our reading).",
        related=["belated-return-2025-26", "file-on-time-to-keep-old-regime", "carry-forward-losses", "revised-return-2025-26"],
        next=[("return-routes-2026-27", "Your 2026-27 routes and fees")],  # round-64 return-routes-2026-27
        sections=[
            ("What filing late costs", steps([
                ("The late fee", "₹1,000 if your total income is ₹5 lakh or less, ₹5,000 if it is more. Section 428(a) of "
                 "the Income-tax Act, 2025 (section 234F of the 1961 Act). The fee is charged to a person “required to "
                 "furnish a return of income”, so if you were not required to file because your income was below the "
                 "exemption limit, the fee doesn’t apply, and the calculator shows ₹0. A loss to carry forward, an asset "
                 "abroad, or deposits, bills, travel or TDS above the reported limits can make the return compulsory even "
                 f"then: tick “I had to file anyway”, and see the {tool('must-i-file-itr-checker', 'must I file checker')}."),
                ("Interest on unpaid tax", "1% a month or part of a month on the tax not paid by the due date, from the "
                 "day after the due date to the day you file: section 423, once section 234A. Tax paid before you file "
                 "(self-assessment tax) stops the interest on that part from the day you pay it."),
                ("What you lose", "Most losses can’t be carried forward, the old regime goes if you have no business "
                 "income, and a refund earns interest only from the day you file.")])),
            ("Due dates and the last date for a belated return", dates_tbl
             + "<p>A belated return can be filed up to nine months after the end of the tax year. After that only an "
               "updated return is left, which costs 25% or more on top of the tax.</p>"),
            ("What a late return gives up", table(
                ["What", "On time", "Filed late"],
                [["Old regime (no business income)", "Choose it in the return", "Not allowed: new regime only"],
                 ["Business and capital losses", "Carry forward up to eight years", "Not carried forward"],
                 ["Loss on a let-out house", "Carries forward in the old regime; not in the new", "Old regime: still carries forward; new regime: never carried forward"],
                 ["Interest on a refund", "From 1 April", "From the day you file"],
                 ["Fee", "None", "₹1,000 or ₹5,000"]])),
            ("Worked example", "<p>Arun’s total income for 2025-26 is ₹12 lakh and he still owes ₹40,000 after TDS. He files on "
             "20 December 2026, against a due date of 31 July 2026. The fee is ₹5,000. The months from 1 August to 20 "
             "December 2026 are five (August to December), so the interest is ₹40,000 × 1% × 5 = ₹2,000. The total is "
             "₹7,000. Had he filed on the last date, 31 December 2026, it would be the same ₹7,000, because December "
             "is already counted. After 31 December 2026 no belated return is possible.</p>"),
            ("Questions", faq([
                ("Is there a fee if I have no tax to pay?", "The fee is for filing late, whether or not you owe tax. If your "
                 "income is below the exemption limit and you weren’t required to file, there is no fee. Other reasons can "
                 f"make filing compulsory below the limit: see the {tool('must-i-file-itr-checker', 'must I file checker')}."),
                ("I have a refund. Do I still pay the fee?", "Yes, ₹1,000 or ₹5,000. The refund will carry interest only "
                 f"from the day you file. See the {tool('refund-estimator', 'refund estimator')}."),
                ("Can I still claim deductions in a late return?", "Yes, most deductions such as 80C and 80D (now sections 123 and 126) work in a late "
                 "return. What you lose is the old regime itself, if you have no business income, and some loss "
                 "carry-forwards."),
                ("The last date has passed. What now?", f"File an updated return, which costs extra tax. See the "
                 f"{tool('updated-return-calculator', 'updated return calculator')}.")])),
        ],
        sources=[SRC_ACT, SRC_ACT_COPY, SRC_MEMO, SRC_DUE, SRC_CAL, SRC_RFAQ, SRC_EV, SRC_PORTAL],
        verified=VERIFIED, out_title="Your result",
    )

    # ------------------------------------------------------------------ updated return
    upd_form = (
        ui.fs("The year and the income left out",
              sel("yr", "Tax year to correct", [("2021-22", "2021-22"), ("2022-23", "2022-23"),
                                                ("2023-24", "2023-24"), ("2024-25", "2024-25"), ("2025-26", "2025-26")],
                  pick="2021-22")
              + seg("filed", "Did you file a return for that year?", [("yes", "Yes"), ("no", "No")])
              + fld("extra", "Income you left out", "Taxed at your slab rates. For capital gains, use the box below to "
                    "type the tax", "2,00,000")
              + fld("base", "Your taxable income in that return", "Used to find the tax rate on the extra income; "
                    "2023-24 and later. If you never filed, any other taxable income of that year", "15,00,000")
              + seg("regime", "Regime you used", [("new", "New"), ("old", "Old")], p="regime")
              + fld("age", "Your age on 31 March of that year", "Old regime only", "30", p="age")
              + date("when", "Date you will file", "Blank is today"))
        + ui.opt("If you know the tax or the rate",
                 fld("taxk", "Extra tax on the income left out", "If you know it, with cess. It replaces the working above")
                 + fld("rate", "Or its tax rate, in %", "The slab rate on the income, without cess. Needed for 2021-22 and 2022-23",
                       dec=True)
                 + chk("nob", "Tax was already paid on most of the year’s income", "TDS or advance tax covered 90% or more "
                       "of the total tax, so interest under 234B (now section 424) may not apply")
                 + chk("notice", "I am filing in reply to a reassessment notice (section 280)", "Adds 10% more"),
                 "Optional"))
    tiers_tbl = table(
        ["File within", "Extra tax on tax plus interest", "For 2021-22 that is"],
        [["After the belated or revised return window, up to 12 months after the year following the tax year", "25%", "to 31 March 2024"],
         ["Next 12 months", "50%", "to 31 March 2025"], ["Next 12 months", "60%", "to 31 March 2026"],
         ["Last 12 months", "70%", "to 31 March 2027"]])
    updated = dict(
        slug="updated-return-calculator",
        group="filing", order=50, who=["salaried", "biz", "inv", "nri"],
        name="Updated return (ITR-U) calculator",
        blurb="Left income out of an old return? The extra tax of 25% to 70% on top of tax and interest, set against the "
              "penalty if the department finds it.",
        keywords=["itr-u", "updated return", "263(6)", "139(8a)", "267", "140b", "income left out", "25%", "70%",
                  "undisclosed income", "ais mismatch", "four years"],
        h1="Updated return (ITR-U) calculator",
        lede="An updated return lets you declare income you left out of a return, up to four years after the year that "
             "follows the tax year. You pay the tax, interest, and an extra 25%, 50%, 60% or 70% of both. See the total, "
             "and compare it with what the department can charge if it finds the income first.",
        form=upd_form,
        script="t/ret-updated.js", scripts=["t/itax-lib.js", "t/ret-core.js"],
        css=css, layout="stack",
        empty="Enter the income you left out to see the cost.",
        example={"yr": "2023-24", "regime": "new", "base": "1500000", "extra": "200000", "when": "2026-12-09"},
        assume="Interest is 1% a month or part of a month under sections 234A (now 423; from the day after the original due date) and "
               "234B (from 1 April of the assessment year; 234A only if you never filed a return for the year) on the extra tax rounded down to ₹100 (rule 269(c) of the "
               "Income-tax Rules, 2026, as on the interest calculator), to the day you file. Section 234C (now 425) is left out. The "
               "portal works out the exact figure. If you filed a return for 2025-26 or later, the updated return may "
               "open only after the revised window closes (see the note under the table).",
        related=["updated-return", "belated-return-2025-26", "revised-return-2025-26", "reply-to-a-mismatch-notice"],
        sections=[
            ("How an updated return works", steps([
                ("Who can file", "Anyone, whether or not they filed a return for the year, within 48 months from the end of "
                 "the financial year after the tax year (section 263(6) of the Income-tax Act, 2025; 139(8A) of the 1961 Act)."),
                ("What you pay first", "The tax on the income you left out, interest under sections 234B and 234C, and "
                 "additional tax of 25%, 50%, 60% or 70% of that tax plus interest, depending on how late you are (section "
                 "267(5), once 140B). If you never filed for that year, also interest under 234A and the late fee. The challan goes in the return."),
                ("What it must show", "More tax. An updated return can’t show a loss, lower your tax or raise your refund."),
                ("After a reassessment notice", "Since the Finance Act, 2026, an updated return can be filed in reply to a "
                 "section 280 notice (148 in the 1961 Act) within the time in the notice, with a further 10%. It does not end "
                 "the reassessment.")])),
            ("The extra tax by year", tiers_tbl
             + "<p>The 25% band starts “after the expiry of the time available under section 263(4) or (5)” (section "
               "267(5)(a) of the Act as substituted by the Finance Act, 2026; section 140B(3) of the 1961 Act for 2025-26). "
               "From 2025-26 a revised return can be filed until 31 March after the year following the tax year (31 March "
               "2027 for 2025-26), three months after the belated window closes on 31 December. If you didn’t file, the "
               "updated return opens after 31 December. If you did file, it may open only after the revised window: "
               "this is not settled here, and the portal had not yet released the 2025-26 updated return utility when we "
               "last checked, in December 2026. Revising costs no extra tax, so use the revised return while it is open.</p>"),
            ("When you can’t file one", bullets([
                "It would be a return of loss, lower your tax or raise a refund. (Since the Finance Act, 2026, one that "
                "only reduces a loss you claimed in an on-time return of loss is allowed.)",
                "An assessment, reassessment or revision for that year is pending or finished, apart from the section 280 "
                "case above.",
                "A search, a survey or a prosecution has started for you: the Act bars an updated return for the year.",
                "You have already filed an updated return for that year. There is one per year.",
                "Other bars exist, such as information about foreign assets under the black money law. Check the Act or "
                "ask a chartered accountant."])),
            ("Updated return or penalty?", "<p>If the department finds under-reported income, the penalty is 50% of the "
             "tax on it, and 200% for misreporting (section 439 of the Act; 270A before). That comes on top of the tax "
             "and interest, which keeps running. An updated return costs 25% to 70% of the tax plus interest. The extra tax is additional tax, not a penalty. Early in the window (25%) it is cheaper than the 50% penalty; late in it (60% or 70%) it can cost more, but it is certain, while a penalty can be 200% and misreporting can lead to prosecution. Whether the penalty is waived for income you declare in an updated return is not settled here: ask a chartered accountant.</p>"),
            ("Worked example", "<p>Rani left ₹2 lakh of freelance income out of her 2023-24 return (taxable income ₹15 "
             "lakh, new regime). The tax on ₹17 lakh is ₹2,18,400 with cess, against ₹1,56,000 on ₹15 lakh: ₹62,400 more. "
             "She files on 9 December 2026, in the second year (50%). She had filed on time, so there is no 234A. Interest: "
             "33 months of 234B from 1 April 2024, at 1% of ₹62,400 a month: 33 × ₹624 = ₹20,592. The extra tax is 50% × "
             "(₹62,400 + ₹20,592) = ₹41,496. She pays ₹1,24,488 in all. If the department finds it first, the tax and interest come to ₹82,992 and a 50% penalty adds ₹31,200: ₹1,14,192 at least, and ₹2,07,792 or more at 200%. So at 50% the updated return costs more than the under-reporting penalty would, but it is certain, and it removes the risk of a 200% misreporting penalty and of prosecution. Had she filed in the first year, at 25%, it would have been cheaper than the penalty.</p>"),
            ("Questions", faq([
                ("What if I haven’t filed the return for that year at all?", "You can still file an updated return, "
                 "once the belated window has ended, with the same extra tax, plus interest for filing late (234A, now 423) and the late fee of ₹1,000 or ₹5,000. Before then, file a belated return, which costs "
                 f"less: see the {tool('late-filing-fee-calculator', 'late filing fee calculator')}."),
                ("Can I fix a deduction I forgot?", "Not with an updated return, which can’t lower tax. If the revised "
                 f"return window is still open, revise. See the {tool('revised-return-checker', 'revised return checker')}."),
                ("Where do I find the income I left out?", "Your AIS and Form 26AS list interest, dividends, share sales and "
                 "other reported income. Compare them with your return."),
                ("Is the extra tax deductible?", "No. The additional tax and interest are not an allowable expense.")])),
        ],
        sources=[SRC_ACT, SRC_ACT_COPY, SRC_MEMO,
                 ("TaxGuru: section 139(8A) to 263(6), did the updated return regime change?",
                  "https://taxguru.in/income-tax/section-139-8a-263-6-updated-return-regime-change.html"),
                 SRC_PORTAL],
        verified=VERIFIED, out_title="Your result",
    )

    # ------------------------------------------------------------------ revised return checker
    rev_form = (
        ui.fs("Your return",
              sel("yr", "Tax year", [("2026-27", "2026-27"), ("2025-26", "2025-26"), ("2024-25", "2024-25"),
                                     ("2023-24", "2023-24"), ("2022-23", "2022-23"), ("2021-22", "2021-22"),
                                     ("2020-21", "2020-21 or earlier")], pick="2025-26")
              + sel("status", "Where your return stands", [("filed", "Filed on time"), ("late", "Filed late"),
                                                           ("none", "Not filed")])
              + sel("fix", "What needs fixing",  [("less", "Missed deduction"),
                                                 ("more", "Income left out"),
                                                 ("detail", "A detail only")])
              + sel("sit", "Has the department written to you?", [
                  ("none", "No"), ("intim", "Yes, intimation differs"),
                  ("defect", "Yes, defective return"),
                  ("scrutiny", "Yes, scrutiny notice"),
                  ("reassess", "Yes, income escaped")])
              + date("when", "Check as on", "Blank is today"))
    )
    rev_tbl = table(
        ["Tax year", "Belated return", "Revised return", "Updated return"],
        [["2025-26", "31 December 2026", "31 March 2027 (fee after 31 December 2026)", "After 31 December 2026, to 31 March 2031 (see the note below)"],
         ["2026-27", "31 December 2027", "31 March 2028 (fee after 31 December 2027)", "After 31 December 2027, to 31 March 2032 (see the note below)"],
         ["2024-25", "Closed", "Closed", "To 31 March 2030"],
         ["2023-24", "Closed", "Closed", "To 31 March 2029"],
         ["2022-23", "Closed", "Closed", "To 31 March 2028"],
         ["2021-22", "Closed", "Closed", "To 31 March 2027"]])
    revised = dict(
        slug="revised-return-checker",
        group="filing", order=55, who=["salaried", "biz", "inv", "senior"],
        name="Revised return checker",
        desc="Found a mistake in a filed return? See whether to revise it, file an updated return, ask for rectification "
             "or reply to a notice, and by when.",
        blurb="Found a mistake in a filed return? See whether to revise it, file an updated return, ask for rectification or "
              "reply to a notice, with the deadline for your year.",
        keywords=["revised return", "139(5)", "263(5)", "rectification", "154", "287", "mistake in itr", "wrong itr",
                  "missed deduction", "intimation", "defective return", "139(9)", "itr correction"],
        h1="Revised return checker",
        lede="Spotted a mistake after filing? Say what went wrong and where your return stands. You get the route that "
             "fits, its deadline for your tax year, what it can and can’t fix, and the steps.",
        form=rev_form,
        script="t/ret-revised.js", scripts=["t/ret-core.js"],
        css=css, layout="stack",
        empty="Choose your tax year and what happened.",
        example={"yr": "2025-26", "status": "filed", "fix": "less", "sit": "none", "when": "2026-12-09"},
        assume="This is a guide to the usual cases, not a ruling on yours. A year under assessment, search or survey has "
               "its own rules.",
        related=["revised-return-2025-26", "updated-return", "belated-return-2025-26", "reply-to-a-mismatch-notice"],
        next=[("after-filing-second-look", "Someone filed it for you? Check what was filed", "en")],  # round-67 after-filing-second-look
        sections=[
            ("Deadlines by tax year", rev_tbl
             + "<p>A revised return after nine months from the end of the tax year (31 December) carries a fee of ₹1,000 "
               "if total income is ₹5 lakh or less and ₹5,000 above that: section 428(b) of the Act, and section 234I of "
               "the 1961 Act for 2025-26. A revised return is also barred once the assessment is complete.</p>"
             "<p>The updated return’s first band (25%) starts “after the expiry of the time available under section 263(4) "
               "or (5)” (section 267(5)(a) of the Act; section 140B(3) of the 1961 Act for 2025-26). From 2025-26 the "
               "revised window runs three months past the belated one, so if you filed a return, the updated return may "
               "open only after the revised window closes. This is not settled here: check the e-filing portal. While "
               "the revised window is open, revising costs no extra tax.</p>"
             f"<p>For 2025-26, see every route still open on a date: {tool('return-routes-2025-26', 'your 2025-26 options today')}.</p>"),
            ("Which route fixes what", table(
                ["Route", "Use it when"],
                [["Revised return (section 263(5), 139(5) in the 1961 Act)", "You filed a return and found an omission or a wrong statement: "
                  "income, a deduction, a TDS credit, a detail."],
                 ["Belated return (263(4), 139(4))", "You didn’t file by the due date."],
                 ["Updated return (263(6), 139(8A))", "The revised window has closed and the fix adds tax."],
                 ["Rectification (154, now 287)", "The department’s processing made the mistake: your return was right."],
                 ["Reply to the notice", "The department has asked you a question: answer by its date."]])),
            ("Common mistakes", bullets([
                "Filing a fresh return instead of a revised one. Choose “revised return” and give the acknowledgement number "
                "and date of the original.",
                "Forgetting to e-verify the revised return. It does not count until it is verified, within 30 days.",
                "Waiting past 31 December when the fee starts, if you can revise earlier.",
                "Using rectification for a new claim. It corrects the department’s mistakes, not yours.",
                "Ignoring a defective return notice. It has 15 days to answer."])),
            ("Questions", faq([
                ("Can I change my regime in a revised return?", "A revised return replaces the original, so the choice in it "
                 "is the one that counts, but the rules on opting out of the new regime depend on whether you have business "
                 "income. Ask a chartered accountant before you switch."),
                ("How many times can I revise?", "As often as you like inside the window. Each one replaces the last."),
                ("I left out a loss. Does revising help?", "A revised return filed in time can report it. See what it can be set off against in the "
                 + tool("loss-carry-forward-register", "loss carry-forward register") + "."),
                ("I filed late. Can I revise?", "Yes. A belated return can be revised within the same time."),
                ("What if the department already processed my return?", "You can still revise, if the window is open and "
                 "the assessment is not complete. The intimation is then replaced when the revised return is processed.")])),
        ],
        sources=[SRC_ACT, SRC_ACT_COPY, SRC_MEMO, SRC_NAV, SRC_CAL, SRC_ITR1, SRC_RFAQ, SRC_EV, SRC_PORTAL],
        verified=VERIFIED, out_title="Your result",
    )
    return [refund, late, updated, revised]
