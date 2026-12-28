"""Income tax for the self-employed: presumptive tax, the tax audit test, freelancers, and paying MSME suppliers on time.
Scripts: static/t/biz-common.js (shared helpers) and one biz-*.js per calculator. See _src/TOOLS.md."""

VERIFIED = "2026-12-17"

from data.business import ITR4_FAQ, ITR4_OR_3

AUDIT_FORMS = ("Form 26 replaces Forms 3CA/3CB/3CD for tax year 2026-27 (audit report due 30 September 2027); for 2025-26 (AY 2026-27) the old forms applied, due 30 September 2026.")

# What was read for these pages. The Income Tax Department's own section pages (incometaxindia.gov.in) refused
# automated reading, so the statutory text was read as reproduced in the articles below.
S_FAQ = ("Income Tax Department e-filing portal: Income Tax Returns FAQs under the Income-tax Act, 2025 (due dates, "
         "section 263, section 428 fee)",
         "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/%20income%20tax%20returns-faq")
S_EFILE = ("Income Tax Department e-filing portal: business and profession, returns and forms (ITR-4 and its bars, "
           "Note 1, AY 2026-27)", "https://www.incometax.gov.in/iec/foportal/help/individual-business-profession")
S_58 = ("Text of section 58 of the Income-tax Act, 2025 set beside sections 44AD, 44ADA and 44AE (TaxGuru)",
        "https://taxguru.in/income-tax/audit-rules-under-presumptive-taxation-scheme-it-act-1961-vs-it-act-2025.html")
S_58B = ("Section 58 table: business, goods carriages and professions (TaxGuru)",
         "https://taxguru.in/income-tax/analysis-presumptive-taxation-section-58-income-tax-act-2025.html")
S_583 = ("Section 58(3): is a tax audit compulsory below 6% or 8%? (TaxGuru, June 2026)",
         "https://taxguru.in/income-tax/income-6-percent-8-percent-tax-audit-compulsory-section-583.html")
S_FORMS = ("Income Tax Department e-filing portal: Income Tax Forms FAQs (tax audit FAQs 28 to 30: Form 26 for tax "
           "year 2026-27, Forms 3CA, 3CB and 3CD for AY 2026-27)",
           "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/income-tax-forms")
S_63 = ("Section 63 of the Income-tax Act, 2025: tax audit limits, Form 26 and the specified date (TaxGuru)",
        "https://taxguru.in/income-tax/provisions-related-tax-audit-income-tax-act-2025-faqs.html")
S_63B = ("Section 63(1) table: the lower-profit audit trigger (TaxGuru)", "https://taxguru.in/?p=1039920")
S_FB = ("Finance Act, 2026 (assented 30 March 2026): section 428 fee for missing a tax audit; section 263 due date of "
        "31 August (text as published, TaxGuru)", "https://taxguru.in/income-tax/finance-act-2026.html")
S_FB2 = ("Finance Bill 2026: return due date of 31 August for business taxpayers not under audit (TaxGuru)",
         "https://taxguru.in/?p=1023906")
S_MSME = ("Rajya Sabha reply of 21 July 2026: section 43B(h) is section 37(2)(g) of the 2025 Act (TaxGuru)",
          "https://taxguru.in/income-tax/finance-ministry-clarifies-section-43bh-45-day-msme-payment-rule.html")


def tools(ui):
    E, fld, seg, sel, chk, fs, opt = ui.E, ui.fld, ui.seg, ui.sel, ui.chk, ui.fs, ui.opt
    tool, brk = ui.tool, ui.brk

    def k(kinds, inner):
        """A part of the form shown only for some kinds of work (biz-common.js hides the rest)."""
        return f'<div class="biz-k" data-k="{kinds}">{inner}</div>'

    hide_css = (".biz-k[hidden]{display:none!important}"
                ".biz-txt th,.biz-txt td{text-align:left;white-space:normal;padding-right:12px}")

    # ------------------------------------------------------------------ presumptive tax
    veh_row = (
        seg("vt_{i}", "Type", [("heavy", "Over 12,000 kg"), ("other", "12,000 kg or less")],
            "Gross vehicle weight on the registration certificate")
        + fld("wt_{i}", "Gross vehicle weight in tonnes", "Heavy vehicles only, for example 16.2", "16.2", dec=True)
        + fld("mo_{i}", "Months you owned it in 2026-27", "A part of a month counts as a whole month", "12", dec=True)
    )
    # round-111 I36: the kind of work and the receipts; residence, the books' profit and other income are folded. Every box keeps
    # its name, default and (translated) words, and a fold that holds a figure opens by itself (openFilled in static/tools.js).
    p_form = (
        fs("Your work",
           seg("kind", "What you do", [("biz", "Business"), ("prof", "Profession"), ("veh", "Vehicles")],
               "Profession: doctors, lawyers, engineers, architects, accountants, technical consultants, interior "
               "decorators, IT professionals, film artists, company secretaries"),
           "A shop, trading, a workshop, a food stall or contract work: choose Business. Your own trucks or tempos: choose Vehicles.")
        + k("biz prof", fs("Receipts for tax year 2026-27",
                           fld("dig", "Received by bank, UPI or card", "Bank transfers, UPI, cards and account-payee "
                               "cheques, received in the year or by the return’s due date", "45,00,000")
                           + fld("cash", "Received in cash", "Cash, and cheques or drafts that aren’t account payee",
                                 "0")))
        + k("veh", ui.rep("veh", "Your goods vehicles", veh_row, label="Vehicle", add="Add a vehicle", least=1,
                          most=15, note="Trucks, tempos and other goods carriages you own, hire out or lease. "
                                        "Not taxis or buses."))
        + opt("Your actual profit",
              fld("actual", "Profit from your books, if you keep them", "Receipts less real business expenses. A loss "
                  "is a negative number. Leave blank if you don’t know", "", neg=True))
        + opt("Your other income, deductions and tax paid",
              fld("sal", "Salary for the year", "Gross salary, before the standard deduction", p="salary")
              + fld("oth", "Other income", "Interest, rent after its 30% deduction, and the rest")
              + fld("ded", "Deductions, old regime only", "80C, 80D and the rest (now sections 123 to 154)")
              + fld("age", "Your age on 31 March 2027", "Over 60 or 80 changes the old regime only", "30", p="age")
              + fld("tds", "TDS and advance tax already paid", "From your AIS or Form 26AS"))
        + opt("Where you live for tax",
              seg("res", "Where you live for tax", [("res", "Resident"), ("nr", "Non-resident")], p="res"), "Resident")
    )
    p_rates = ui.table(
        ["Scheme", "Who can use it", "Limit", "Profit taken"],
        [["<b>Business</b><br>Old 44AD; section 58, table row 1", "Resident individual, HUF or firm (not an LLP)",
          "Turnover up to ₹2 crore, or ₹3 crore if cash is 5% or less of it",
          "6% of receipts by bank or UPI, 8% of the rest"],
         ["<b>Profession</b><br>Old 44ADA; section 58, table row 3", "Resident individual or firm (not an LLP) in a listed profession",
          "Receipts up to ₹50 lakh, or ₹75 lakh if cash is 5% or less of them", "50% of receipts"],
         ["<b>Goods vehicles</b><br>Old 44AE; section 58, table row 2", "Anyone owning up to 10 goods vehicles",
          "No turnover limit",
          "₹1,000 a tonne a month for each heavy vehicle, ₹7,500 a month for each other one"]], cls="biz-txt")
    presumptive = dict(
        slug="presumptive-tax-calculator",
        group="business",
        also=["tax"],
        order=20,
        name="Presumptive tax calculator",
        blurb="Profit and tax under 44AD, 44ADA or 44AE in both regimes, checked against your actual profit and the limits.",
        keywords=["44ad", "44ada", "44ae", "section 58", "presumptive", "itr-4", "sugam", "6%", "8%", "50%",
                  "small business", "doctor", "consultant", "truck", "transporter"],
        who=["biz"],
        h1="Presumptive tax calculator",
        lede="Small businesses, listed professionals and owners of up to 10 goods vehicles can pay tax on a fixed share "
             "of their receipts instead of keeping books. Choose your work and enter what came in by bank and in cash. See the "
             "profit the law takes, your tax in both regimes, and then the limits.",
        form=p_form,
        script="t/biz-presumptive.js",
        scripts=("t/biz-common.js",),
        css=hide_css,
        example={"kind": "biz", "dig": "25000000", "cash": "500000"},
        next=[("tax-audit-checker", "Do you need a tax audit?"), ("advance-tax-calculator", "Work out your advance tax"), ("which-itr-form", "Which ITR form?"),
              ("presumptive-exit-five-year-check", "Declaring less than 6% or 8%? Check the five-year bar", "en")],
        related=["presumptive-tax-for-small-business", "presumptive-tax-for-professionals",
                 "presumptive-tax-for-goods-vehicles", "one-advance-tax-payment-for-presumptive-tax",
                 "choose-the-cheaper-regime", "rebate-87a-new-regime"],
        assume="Assumes you are an individual, that your receipts are for tax year 2026-27, and that a business loss "
               "isn’t set off against salary.",
        sections=[
            ("How presumptive tax works", ui.steps([
                ("The law fixes your profit", "Instead of working out profit from books, you declare a fixed share of "
                 "what you received: 6% or 8% for a business, 50% for a profession, or a fixed amount a month for each "
                 "goods vehicle. Expenses and depreciation are treated as already allowed."),
                ("It is taxed like any other income", "That profit is added to your salary and other income and taxed "
                 "at your slab rates, in the new or the old regime. The ₹12 lakh rebate in the new regime covers it."),
                ("No books, no audit", "You don’t need to keep books of account or get a tax audit, as long as you "
                 "declare at least the presumptive profit."),
                ("One advance tax payment", "For a business or profession on presumptive tax, the whole year’s advance "
                 + ui.until("2027-03-15", "tax can be paid in one go by 15 March 2027.",
                            "tax is paid in one go by 15 March: 15 March 2027 for 2026-27 has passed, and for 2027-28 it "
                            "is 15 March 2028.")
                 + " Goods vehicle owners pay in the usual four instalments."),
                ("File the simple return", "For presumptive income the return is " + ITR4_OR_3 + " (Note 1 of the e-filing portal’s business and profession page and its ITR-4 FAQ, AY 2026-27). The forms for tax year 2026-27 are due to be notified in "
                 "2027. A return without a tax audit is due by 31 August 2027."),
            ])),
            ("The three schemes side by side", "<p>The Income-tax Act, 2025 put the three old sections into one, "
             "section 58, with a table of three rows.</p>" + p_rates),
            ("A worked example", "<p>A shop takes ₹2.5 crore by UPI and bank transfer and ₹5 lakh in cash in tax year "
             "2026-27. Cash is 1.96% of its ₹2.55 crore turnover, under 5%, so the limit is ₹3 crore and it qualifies.</p>"
             + ui.table(["Step", "Amount"],
                        [["6% of ₹2.5 crore received digitally", "₹15,00,000"], ["8% of ₹5 lakh received in cash", "₹40,000"],
                         ["Presumptive profit", "₹15,40,000"],
                         ["New regime: 5% of ₹4 lakh, 10% of ₹4 lakh, 15% of ₹3.4 lakh", "₹1,11,000"],
                         ["Add 4% cess", "₹4,440"], ["Tax in the new regime", "₹1,15,440"],
                         ["Tax in the old regime, with no deductions", "₹2,85,480"]])
             + "<p>The owner pays ₹1,15,440 in the new regime, in one payment by 15 March 2027 if nothing was paid "
               "earlier, and files without books or an audit.</p>"),
            ("The rules that catch people out", ui.bullets([
                "<b>Cash decides the limit.</b> Turnover up to ₹3 crore (₹75 lakh for a profession) qualifies only if "
                "cash is no more than 5% of it. Cheques and drafts that aren’t account payee count as cash.",
                "<b>Declaring less costs you the shortcut.</b> Declare less than the presumptive profit and your total "
                "income is above the basic exemption (₹4 lakh in the new regime), and you must keep books and get a "
                "tax audit (section 58(3) and section 63). Under the 2025 Act this is read by many to apply even if "
                f"you never used the scheme before: see the {tool('tax-audit-checker', 'tax audit checker')}.",
                "<b>The five-year rule.</b> If you use the business scheme in one year and declare less than 6% or 8% "
                "in any of the next five, you can’t use it again for the five years after that, and you need books and "
                "an audit in those years if your income is above the basic exemption (section 58(7) and (8), the old "
                "44AD(4) and (5)).",
                "<b>Who can’t use it.</b> The business and profession schemes are not for LLPs, companies or non-residents, and "
                "the profession scheme is not for an HUF. The business scheme is also closed to anyone earning commission or brokerage, "
                "running an agency business or claiming a deduction under Chapter VIII-C (for certain incomes), and to listed "
                "professionals, who use the 50% scheme (section 58(11)(a) and (b)). The goods vehicle scheme is open to any owner of up "
                "to 10, LLPs and companies too.",
                "<b>Goods vehicles.</b> Own more than 10 at any time in the year and the scheme is off for that year. "
                "A heavy goods vehicle is one over 12,000 kg gross vehicle weight; a part of a month counts as a "
                "full month.",
                "<b>Choosing the old regime.</b> With business income you stay in the new regime unless you choose "
                "the old regime in a return filed by its due date (Form 10-IEA under the old rules; under rule 136 of the Income-tax Rules, 2026 the choice is made in the return itself). Once you have left, you "
                "can come back to the new regime only once while you have business income (section 202, the old "
                "115BAC(6)).",
            ])),
            ("Common mistakes", ui.bullets([
                "Counting GST you collected as turnover when you report it separately: be consistent with your GST "
                "returns, which the department compares with your ITR.",
                "Paying advance tax in four instalments when one by 15 March would do, or forgetting it: tax of "
                "₹10,000 or more after TDS needs advance tax, and missing 15 March costs 1% interest, then 1% a month "
                "after 31 March.",
                "Ignoring TDS: clients who deduct TDS on your fees give you a credit for it. Check it in your AIS and "
                "Form 26AS before you pay or file.",
                "Using presumptive tax for one part of a business and books for another part of the same business.",
            ])),
            ("Questions", ui.faq([
                ("My real profit is higher than 6%, 8% or 50%. Must I declare it?", "The law takes the "
                 "presumptive share or the profit you claim to have actually earned, whichever is higher (section 58(2), table, "
                 "column E). It does not ask you to work out your real profit if you claim the presumptive share. Keep your bank statements and invoices in case of questions."),
                ("Can I claim 80C, 80D or home-loan interest on top?", "Yes, in the old regime, as deductions from "
                 "total income. What you can’t claim is business expenses or depreciation, which the scheme treats as "
                 "already allowed."),
                ("Does presumptive tax work in the new regime?", "Yes. It is only a way of working out business "
                 "profit; the profit is then taxed in whichever regime you are in, and the ₹12 lakh rebate applies."),
                ("What if my turnover crosses ₹2 crore or ₹3 crore during the year?", "The limit is tested on the "
                 "whole year’s turnover. Above it you can’t use the scheme for that year: keep books, and check "
                 f"whether you need a tax audit with the {tool('tax-audit-checker', 'tax audit checker')}."),
                ("I am a freelancer with a salary too. Which calculator?", "The "
                 f"{tool('freelancer-tax-calculator', 'freelancer tax calculator')} adds your salary, client TDS, "
                 "expenses and GST."),
            ])),
        ],
        sources=[S_58, S_58B, S_583, S_63, S_FB2, S_FAQ, S_EFILE, ITR4_FAQ],
        verified=VERIFIED,
    )

    # ------------------------------------------------------------------ tax audit checker
    a_form = (
        fs("Your work",
           seg("kind", "What you do", [("biz", "Business"), ("prof", "Profession"), ("fo", "F&O"),
                                       ("veh", "Vehicles")],
               "F&O trading includes intraday and trading shares as a business")
           + fld("turn", "Turnover or gross receipts for 2026-27", "Sales or fees for the year. For F&O and intraday: "
                 "the total of the profit or loss on each trade, ignoring minus signs", "1,50,00,000")
           + k("biz prof veh", fld("cash", "Of this, received in cash", "Cash, and cheques or drafts that aren’t "
                                   "account payee", "0"))
           + k("biz veh fo", seg("cpay", "Payments you make in cash", [("low", "5% or less"), ("high", "More than 5%")],
                                 "Of all your business payments, expenses included")))
        + fs("Your profit",
             fld("profit", "Profit you will declare", "From your books, or your presumptive profit. A loss is a negative "
                 "number", "8,00,000", neg=True)
             + k("veh", fld("deemed", "Presumptive profit for your vehicles", "₹1,000 a tonne a month for heavy "
                            "vehicles, ₹7,500 a month for others", "4,50,000"))
             + k("biz fo", chk("used", "You used presumptive tax in any of the last five years",
                               "Declared 6% or 8% under section 44AD in 2021-22 to 2025-26"))
             + k("prof", chk("listed", "Your profession is on the list for the 50% scheme", "Medical, legal, "
                             "engineering, architecture, accountancy, technical consultancy, interior decoration, IT, "
                             "film artists, company secretaries", on=True)))
        + opt("Your other income",
              fld("oth", "Other income", "Salary after the standard deduction, interest, rent and the rest")
              + seg("regime", "Regime", [("new", "New"), ("old", "Old")], p="regime")
              + fld("age", "Your age on 31 March 2027", "Over 60 or 80 raises the old regime’s exemption", "30", p="age"))
    )
    audit = dict(
        slug="tax-audit-checker",
        group="business",
        also=["filing"],
        order=30,
        name="Tax audit checker",
        blurb="Do you need a tax audit for 2026-27? Turnover limits, cash, declaring less than 6%, 8% or 50%, F&O, and the due date.",
        keywords=["44ab", "section 63", "tax audit", "form 26", "3cd", "3cb", "turnover", "f&o audit", "1 crore",
                  "10 crore", "50 lakh", "audit penalty", "audit fee"],
        who=["biz", "trader"],
        h1="Tax audit checker",
        lede="A tax audit is a chartered accountant’s check of your books, filed before your return. See whether the "
             "Income-tax Act, 2025 asks you for one this year, why, by when, and what it costs to miss it.",
        form=a_form,
        next=[("books-of-account-checker", "Do you need books of account?"),  # round-63 books-of-account-checker
              ("defective-return-checker", "Audit report after the return? Defective return checker"),  # round-64 defective-return-checker
              ("compliance-penalty-finder", "Fee or penalty for a late audit report"),  # round-64 compliance-penalty-finder
              ("unpaid-dues-deduction-checker", "Unpaid dues your auditor checks: which count this year", "en"),  # round-65 unpaid-dues-deduction-checker
              ("new-employee-deduction-calculator", "Audited and hiring? The extra 30% for new employees", "en")],  # round-65 new-employee-deduction-calculator
        script="t/biz-audit.js",
        scripts=("t/biz-common.js", "t/audit-rule.js"),
        css=hide_css,
        example={"kind": "biz", "turn": "15000000", "cash": "1500000", "profit": "500000"},
        related=["business-expenses", "presumptive-tax-for-small-business", "presumptive-tax-for-professionals",
                 "traders-business-expenses", "new-employee-deduction", "partner-salary-and-interest-from-a-firm"],
        assume="Assumes you are a resident individual, HUF or firm, and that a business loss isn’t set off against "
               "salary.",
        sections=[
            ("When you need a tax audit", ui.table(
                ["You", "Audit if", "Section"],
                [["Run a business", "Turnover is over ₹1 crore", "63(1)"],
                 ["Run a business with little cash", "Turnover is over ₹10 crore, when cash receipts and cash payments "
                  "are each 5% or less of the totals", "63(1)"],
                 ["Practise a profession", "Gross receipts are over ₹50 lakh", "63(1)"],
                 ["Fit the presumptive scheme but declare less", "Your profit is below 6% or 8% (50% for a profession, "
                  "or the vehicle amount) and your total income is above the basic exemption", "58(3), 63(1)"],
                 ["Left the business scheme within five years", "Your total income is above the basic exemption",
                  "58(7), 58(8)"]], cls="biz-txt") +
             "<p>Declare at least the presumptive profit and you need no audit, even above ₹1 crore of turnover, as "
             "long as you are within the scheme’s ₹2 crore or ₹3 crore limit (section 63(2)).</p>"),
            ("What changed in 2026-27", ui.bullets([
                "<b>New section numbers.</b> The tax audit is now section 63 of the Income-tax Act, 2025 (the old 44AB), "
                "presumptive tax is section 58, and books of account are section 62. The audit report is Form 26 "
                "under the Income-tax Rules, 2026, in place of Forms 3CA, 3CB and 3CD.",
                "<b>Declaring less than 6% or 8%.</b> Under the 1961 Act a small business declaring less than 6% or 8% "
                "needed an audit only if it had left 44AD within five years. Section 58(3) and the section 63 table "
                "now say anyone whose business fits the scheme and who declares less must keep books and get an "
                "audit if their income is above the basic exemption. Many read this as a new rule; others argue the "
                "turnover limits should still decide. Until the law is clarified, plan for an audit or ask a CA.",
                "<b>A fee instead of a penalty.</b> From tax year 2026-27 a missed or late audit costs a fixed fee of "
                "₹75,000 if you are up to a month late and ₹1,50,000 after that (section 428, as amended by the "
                "Finance Act, 2026). The old penalty was 0.5% of turnover, at most ₹1,50,000.",
            ])),
            ("Dates for tax year 2026-27", ui.table(
                ["", "Due"],
                [["Audit report (Form 26)", "30 September 2027, a month before the return"],
                 ["Return, with an audit", "31 October 2027"],
                 ["Return, business or profession without an audit", "31 August 2027"],
                 ["Return, everyone else", "31 July 2027"]], cls="biz-txt") +
             f"<p>{AUDIT_FORMS} (e-filing portal, Income Tax Forms FAQs 29 and 30.)</p>"
             "<p>The government sometimes extends these dates; for 2025-26 it moved the audit report to 21 October "
             "2026. Plan for the dates in the law.</p>"),
            ("A worked example", "<p>Ravi trades electronics. His turnover is ₹1.5 crore, of which ₹15 lakh came in "
             "cash (10%), so his audit limit is ₹1 crore and the presumptive limit is ₹2 crore. His presumptive profit "
             "is 6% of ₹1.35 crore plus 8% of ₹15 lakh, ₹9,30,000.</p>" + ui.bullets([
                 "If he declares ₹9,30,000 or more, he is on presumptive tax: no books, no audit.",
                 "If his books show ₹5 lakh and he declares that, he needs an audit twice over: his turnover is above "
                 "₹1 crore with more than 5% in cash, and his profit is below the presumptive share.",
                 "If he took less than 5% in cash and paid less than 5% in cash, the turnover limit would be ₹10 crore, "
                 "but declaring ₹5 lakh would still bring an audit under section 58(3)."])),
            ("F&O and intraday traders", ui.bullets([
                "Turnover for the audit is the total of the profit or loss on each trade with the minus signs ignored "
                "(the method in the ICAI’s Guidance Note on Tax Audit), not the value of the contracts.",
                "Trades go through the bank, so the ₹10 crore limit applies to the turnover test.",
                "A trader whose turnover is within the presumptive limit and who declares a loss, with total income "
                "above the basic exemption, falls under section 58(3) on a plain reading. Experts disagree; many "
                "traders with salary and an F&O loss will want a CA’s view.",
                f"Losses can be carried forward for eight years only if you file by the due date. See the "
                f"{tool('fo-tax-calculator', 'F&O tax calculator')}.",
            ])),
            ("Questions", ui.faq([
                ("Who can do the audit?", "Only a chartered accountant in practice, who isn’t your employee, partner or "
                 "relative. The report goes on the e-filing portal, and you accept it from your login."),
                ("Do I need books if I need an audit?", "Yes. An audit is of your books of account, so you must keep "
                 "them (section 62). Without an audit, see the "
                 f"{tool('books-of-account-checker', 'books of account checker')}."),
                ("My receipts are between ₹50 lakh and ₹75 lakh and I declare 50%. Do I need an audit?", "If cash was "
                 "5% or less of your receipts and you declare at least 50% under the presumptive scheme, section 63(2) "
                 "is read as excusing the audit. Some read the ₹50 lakh limit strictly, so confirm with a CA before "
                 "skipping it."),
                ("Does GST turnover count?", "Turnover means your sales or fees for income tax; whether GST is inside "
                 "it depends on how you keep your books. Use the same figure your accountant uses."),
                ("Is a company or LLP different?", "Both can’t use presumptive tax. A company is audited under company "
                 "law and also needs the tax audit report if it crosses these limits."),
            ])),
        ],
        sources=[S_FORMS, S_63, S_63B, S_58, S_583, S_FB, S_FB2, S_FAQ],
        verified=VERIFIED,
    )

    # ------------------------------------------------------------------ freelancer
    states = [("", "Pick your state")] + sorted(((c, n) for c, n in ui.C.STATES.items()), key=lambda x: x[1])
    # round-108 H19: fees and kind of work first, the rest folded. Every box keeps its name and default; a fold with a figure in it
    # opens by itself (openFilled in static/tools.js).
    f_form = (
        fs("Your fees for tax year 2026-27",
           fld("ind", "From clients in India", "What you billed for the year, before TDS and without GST", "12,00,000")
           + fld("abr", "From clients abroad", "In rupees, as credited to your bank", "6,00,000")
           + seg("prof", "Your work", [("yes", "Listed profession"), ("no", "Other work")],
                 "Listed: information technology, engineering, architecture, interior decoration, technical "
                 "consultancy, medicine, law, accountancy, film artists, company secretaries. Writing, marketing, "
                 "photography and graphic design are not on the list"))
        + opt("Your costs, to compare with books",
              fld("rent", "Rent for your home for the year", "Leave blank if you own it", "3,60,000")
              + fld("share", "Share of your home used for work, %", "A room used only for work, or a fair share",
                    "20", dec=True)
              + fld("net", "Internet and phone, work share", "", "24,000")
              + fld("lap", "Laptop or equipment bought this year", "Written off at 40% a year", "1,20,000")
              + seg("lapd", "When you started using it", [("early", "By 3 Oct 2026"), ("late", "After 3 Oct 2026")],
                    "Used under 180 days in the year: half the rate")
              + fld("soft", "Software, subscriptions and tools", "", "30,000")
              + fld("trav", "Travel for work", "", "")
              + fld("othx", "Other expenses", "Co-working, accountant’s fees, depreciation on older equipment", ""),
              "Needed for other work")
        + opt("TDS, tax paid and cash fees",
              seg("tdsr", "TDS your Indian clients cut", [("10", "10%"), ("2", "2%"), ("0", "None")],
                  "10% on professional fees, 2% on technical services. Section 194J, now section 393")
              + fld("paid", "Advance tax already paid", "")
              + fld("cashr", "Fees received in cash", "Over 5% of your fees in cash lowers the 50% scheme’s limit to "
                    "₹50 lakh", "0"),
              "We assume 10% TDS")
        + opt("A salaried job too",
              fld("sal", "Gross salary for the year", "Before the standard deduction", p="salary")
              + fld("saltds", "TDS your employer cuts", "From your payslips or Form 130 (the old Form 16)"))
        + opt("Other income, deductions and more",
              fld("intr", "Other income", "Interest, rent after its 30% deduction, and the rest")
              + fld("ded", "Deductions, old regime only", "80C, 80D and the rest (now sections 123 to 154)")
              + fld("age", "Your age on 31 March 2027", "Over 60 or 80 changes the old regime only", "30", p="age")
              + sel("state", "Your state, for the GST limit", states, p="state"))
    )
    freelancer = dict(
        slug="freelancer-tax-calculator", rbar=True,
        group="business",
        also=["tax", "salary"],
        order=10,
        name="Freelancer tax calculator",
        blurb="Freelance fees from India and abroad, with or without a job: 44ADA or actual profit, TDS, GST and what you keep.",
        keywords=["freelance", "freelancer", "consultant", "44ada", "194j", "tds", "upwork", "foreign clients",
                  "side income", "gst for freelancers", "advance tax", "itr-4"],
        who=["biz", "salaried"],
        h1="Freelancer tax calculator",
        lede="For freelancers and consultants, including those with a salaried job. Enter your fees and pick your kind of "
             "work to see your tax after your clients’ TDS, the advance tax to pay and whether you need GST. Add your "
             "costs to see whether the 50% presumptive scheme or your actual profit costs less.",
        form=f_form,
        script="t/biz-freelancer.js",
        scripts=("t/biz-common.js", "t/audit-rule.js"),
        example={"ind": "1200000", "abr": "1500000", "rent": "360000", "share": "20", "net": "24000", "lap": "120000",
                 "soft": "30000", "trav": "30000"},
        next=[("presumptive-tax-calculator", "Compare presumptive tax"), ("advance-tax-calculator", "Work out your advance tax"), ("gst-registration-checker", "Do you need GST registration?"), ("freelancer-rate-calculator", "Work out the fee to charge"),
              ("freelancer-tax-set-aside", "Tax set-aside ledger: what to keep aside from each fee", "en"), ("creator-tax-kit", "YouTuber or influencer? Creator tax kit", "en")],  # round-66 freelancer-tax-set-aside, creator-tax-kit
        related=["presumptive-tax-for-professionals", "home-office-costs-for-freelancers",
                 "depreciation-and-the-180-day-rule", "one-advance-tax-payment-for-presumptive-tax",
                 "gst-registration-threshold", "export-services-under-lut", "check-ais-and-form-26as",
                 "claim-a-tds-refund"],
        assume="Assumes you are a resident individual, that all fees are for 2026-27 and that you are not already "
               "registered for GST.",
        sections=[
            ("How the calculator works", ui.steps([
                ("Adds up your fees", "Fees from Indian clients, before TDS, and from foreign clients, in rupees."),
                ("Works out profit two ways", "The 50% presumptive scheme (section 44ADA, now section 58) takes half your "
                 "fees as profit and needs no books. Actual profit is fees less the work share of your rent, internet, "
                 "laptop depreciation, software, travel and the rest, and needs books."),
                ("Taxes each in both regimes", "With your salary and other income, through the same tax engine as the "
                 "rest of this site, including the ₹12 lakh rebate in the new regime."),
                ("Takes off TDS", "TDS your clients and employer cut is a credit against the tax. What is left is "
                 "advance tax, or a refund if TDS is more than the tax."),
                ("Checks GST", "Your fees, foreign ones included, against the registration limit for your state."),
            ])),
            ("A worked example", "<p>Asha is a software developer. In 2026-27 she bills Indian clients ₹12 lakh, who "
             "cut 10% TDS, and a US client ₹15 lakh. Her costs: ₹72,000 for the 20% of her rent she uses as an office, "
             "₹24,000 for internet, ₹48,000 of depreciation on a ₹1,20,000 laptop (40%), ₹30,000 of software and "
             "₹30,000 of travel, ₹2,04,000 in all.</p>" + ui.table(
                ["Step", "50% scheme", "Actual profit"],
                [["Fees", "₹27,00,000", "₹27,00,000"], ["Less costs", "Treated as allowed", "₹2,04,000"],
                 ["Profit", "₹13,50,000", "₹24,96,000"],
                 ["New regime tax with cess", "₹85,800", "₹3,41,952"]]) +
             "<p>The 50% scheme saves her ₹2,56,152 and needs no books. TDS of ₹1,20,000 is more than the ₹85,800 "
             "of tax, so she gets a ₹34,200 refund and keeps ₹24,10,200 of her ₹27 lakh. Her fees are over the ₹20 "
             "lakh GST limit: exports count, so she must register, and can then bill her US client without GST under "
             "a Letter of Undertaking.</p>"),
            ("The rules for freelancers", ui.bullets([
                "<b>The 50% scheme.</b> Open to residents in a listed profession whose fees are up to ₹75 lakh with no "
                "more than 5% in cash (₹50 lakh otherwise). It works in both regimes. You can’t also claim expenses.",
                "<b>Declaring less than 50%.</b> If your real costs are more than half your fees, you can declare your "
                "actual profit, but then you must keep books and get a tax audit if your income is above the basic "
                f"exemption. See the {tool('tax-audit-checker', 'tax audit checker')}.",
                "<b>TDS.</b> Indian businesses paying you more than ₹50,000 in a year cut 10% on professional fees or "
                "2% on technical services. It shows in your AIS and Form 26AS; claim it in your return.",
                "<b>Advance tax.</b> If your tax after TDS is ₹10,000 or more, pay advance tax. On the 50% scheme you "
                "can pay it all by 15 March 2027; otherwise 15% by 15 June, 45% by 15 September, 75% by 15 December "
                "and the rest by 15 March. Seniors with business income must pay it too.",
                "<b>Regime.</b> You are in the new regime unless you choose the old regime in a return filed by its due date (Form 10-IEA under the "
                "old rules; under rule 136 of the Income-tax Rules, 2026 the choice is made in the return itself). With business income, once you leave you can come back to the "
                "new regime only once.",
                "<b>GST.</b> Register within 30 days of your fees for the financial year crossing ₹20 lakh (₹10 lakh "
                "in Manipur, Mizoram, Nagaland and Tripura; confirm your state’s limit on the GST portal). Export fees count "
                "towards the limit. Indian clients then "
                "pay 18% GST on top, and exports can go out without GST under a Letter of Undertaking: see the "
                f"{tool('gst-export-checker', 'GST export checker')} and the "
                f"{tool('gst-registration-checker', 'GST registration checker')}.",
                "<b>Return.</b> On the 50% scheme, " + ITR4_OR_3 + ". Due "
                "31 August 2027 if you don’t need an audit.",
            ])),
            ("Common mistakes", ui.bullets([
                "Treating foreign fees as tax-free. They are taxed in India like Indian fees; only GST can be zero on "
                "exports.",
                "Counting GST you charged as income, or leaving TDS out of your receipts: fees are counted before TDS.",
                "Claiming rent you already use for HRA exemption from your job.",
                "Writing a laptop off in one year: it is depreciated at 40% a year, 20% if first used after 3 October.",
                "Missing advance tax because your clients cut TDS: 10% TDS seldom covers the tax on large fees.",
            ])),
            ("Questions", ui.faq([
                ("I have a job and do freelance work on the side. Is that allowed for tax?", "Yes. Your salary and your "
                 "freelance profit are added together and taxed at your slab rates. Check your employment contract "
                 "for any rule on outside work."),
                ("Do foreign clients deduct Indian TDS?", "No. Tax isn’t cut on fees from abroad, so you may owe advance "
                 "tax on them. If tax was withheld abroad, you may get credit for it: see the "
                 f"{tool('foreign-tax-credit-calculator', 'foreign tax credit calculator')}."),
                ("My fees are ₹24 lakh. Do I pay tax?", "On the 50% scheme, ₹24 lakh of fees is ₹12 lakh of "
                 "profit, which the new regime’s rebate makes tax-free if you have no other income. A little above "
                 "that, marginal relief limits the tax to the amount by which your income is over ₹12 lakh."),
                ("Should I take the 50% scheme if my profit is higher?", "It taxes half your fees whatever you "
                 "actually earn, so with low costs it usually costs less; you may declare more if you choose."),
            ])),
        ],
        sources=[S_58, S_58B, S_583, S_63, S_FB2, S_FAQ, S_EFILE, ITR4_FAQ],
        verified=VERIFIED,
    )

    # ------------------------------------------------------------------ MSME payments, 43B(h)
    m_row = (
        fld("sup_{i}", "Supplier", "", "Supplier name", kind="text")
        + sel("typ_{i}", "On their Udyam certificate", [("micro", "Micro"), ("small", "Small"), ("medium", "Medium"),
                                                       ("trader", "Trader (wholesale or retail)"),
                                                       ("none", "Not registered")])
        + fld("amt_{i}", "Amount you claim as an expense", "Leave out GST you take as input tax credit", "1,00,000")
        + ui.date("inv_{i}", "Invoice date")
        + ui.date("acc_{i}", "Date you received the goods or services", "Leave blank to use the invoice date")
        + fld("days_{i}", "Days to pay in your written agreement", "Leave blank if there is no written agreement "
              "(15 days). Never more than 45", "", dec=True)
        + ui.date("paid_{i}", "Date you paid", "Leave blank if it is still unpaid")
    )
    m_form = (
        ui.rep("bills", "Bills from your suppliers", m_row, label="Bill", add="Add a bill", least=1, most=40,
               note="Bills for goods or services you claim as expenses in 2026-27, and last year’s bills you are "
                    "paying this year. Part-paid? Enter the unpaid part as its own bill.")
        + fs("Your business",
             sel("ent", "Who runs it", [("ind", "You, as an individual or HUF"), ("firm", "A firm or LLP"),
                                        ("co22", "A company paying 22%"), ("rate", "Another rate")])
             + fld("inc", "Taxable income for 2026-27", "With all these bills claimed as expenses", "20,00,000")
             + k("ind", seg("regime", "Regime", [("new", "New"), ("old", "Old")], p="regime"))
             + k("rate", fld("rate", "Tax rate, with surcharge and cess, %", "For example 26 for a company paying 25% "
                             "with cess", "26", dec=True)))
    )
    msme = dict(
        slug="msme-payment-tracker",
        group="business",
        order=40,
        name="MSME payment tracker (43B(h))",
        blurb="Which bills from micro and small suppliers lose their deduction this year, the extra tax, and what to pay first.",
        keywords=["43b(h)", "43bh", "msme", "udyam", "45 days", "15 days", "msmed", "section 37", "supplier payments",
                  "disallowance", "micro", "small enterprise"],
        who=["biz"],
        h1="MSME payment tracker",
        lede="Pay a micro or small supplier late and the expense can’t be deducted until the year you pay. List your "
             "bills to see which ones lose their deduction for tax year 2026-27, the extra tax, and which to pay "
             "first and by when.",
        form=m_form,
        script="t/biz-msme.js",
        scripts=("t/biz-common.js",),
        css=hide_css + ".biz-pay{margin:14px 0 0;padding:0;list-style:none}"
                       ".biz-pay li{padding:8px 0;border-bottom:1px solid var(--hair);font-size:14.5px}"
                       ".biz-pay b{font-weight:600}.biz-pay span{display:block;color:var(--muted);font-size:13.5px}",
        layout="stack",
        example={"sup_1": "Asha Packaging", "typ_1": "micro", "amt_1": "250000", "inv_1": "2027-02-01",
                 "acc_1": "2027-02-03", "days_1": "30"},
        related=["pay-msme-suppliers-within-45-days", "business-expenses", "presumptive-tax-for-small-business",
                 "pay-taxes-bonus-and-loan-interest-before-filing"],
        assume="Assumes each bill is an expense of the year it was received, and treats a blank paid date as unpaid on "
               "31 March 2027.",
        sections=[
            ("How the rule works", ui.steps([
                ("Who it covers", "Suppliers registered on Udyam as micro or small enterprises, making goods or "
                 "giving services. Medium enterprises and unregistered suppliers are outside it, and so are traders "
                 "(wholesale and retail) on the Ministry of MSME’s view that the MSMED Act’s payment rules don’t cover "
                 "them, even when they hold Udyam registration."),
                ("The time to pay", "Within the days in your written agreement, never more than 45, or within 15 days "
                 "if there is no written agreement, counted from the day you accepted the goods or services (section 15 "
                 "of the MSMED Act, 2006)."),
                ("Paid on time", "The expense is deductible in the year it belongs to, even if you pay after 31 March "
                 "within the time."),
                ("Paid late", "Paid late but by 31 March, the expense is still deductible this year. Unpaid on 31 March "
                 "with the time over, it is deductible only in the year you pay (section 43B(h), now section 37(2)(g) "
                 "of the 2025 Act). The test is made on 31 March: a bill whose time hasn’t run out by then is not caught. Paying "
                 "before you file the return doesn’t help, unlike other section 43B items."),
                ("Interest", "A late buyer owes the supplier compound interest at three times the RBI bank rate, with "
                 "monthly rests (section 16 of the MSMED Act). That interest is never deductible (section 23)."),
            ])),
            ("A worked example", "<p>A firm accepts ₹2,50,000 of packaging from a micro supplier on 3 February 2027, "
             "with a written agreement to pay in 30 days. Payment is due by 5 March 2027.</p>" + ui.bullets([
                 "Paid on 1 March: on time, deductible in 2026-27.",
                 "Paid on 20 March: late, but by 31 March, so still deductible in 2026-27. Interest is owed for 15 "
                 "days and isn’t deductible.",
                 "Paid on 10 April 2027: late and after 31 March. The ₹2,50,000 is added back to 2026-27’s income "
                 "and deducted in 2027-28. At the firm’s 31.2% rate, that is ₹78,000 more tax this year.",
                 "A bill accepted on 10 March 2027 with 45 days to pay falls due on 24 April 2027. Unpaid on 31 March, it "
                 "is not yet overdue, so it stays deductible in 2026-27."])),
            ("Who doesn’t need to worry", ui.bullets([
                "Businesses and professionals on presumptive tax, who don’t claim expenses.",
                "Bills from medium enterprises, traders and suppliers not on Udyam.",
                "Capital goods, which are depreciated rather than claimed as expenses, as most advisers read it.",
            ])),
            ("Common mistakes", ui.bullets([
                "Counting 45 days from the invoice date when the goods arrived later: the clock runs from acceptance.",
                "Agreeing to 60 or 90 days: the law caps the agreed time at 45 days.",
                "Waiting until the return is filed: unlike bonus or PF, paying after 31 March doesn’t save the deduction.",
                "Not asking suppliers for their Udyam certificate; it says whether they are micro, small or medium.",
            ])),
            ("Questions", ui.faq([
                ("How do I know if a supplier is micro or small?", "Ask for their Udyam registration certificate, which "
                 "states the category. You can check a number on the Udyam portal."),
                ("What happens to last year’s late bills?", "A bill from 2025-26 that was unpaid and overdue on 31 March "
                 "2026 is deductible in the year you pay it. Pay it by 31 March 2027 and it comes off 2026-27’s income. "
                 "Add it with its dates and the tracker counts it."),
                ("Does the supplier’s Udyam registration date matter?", "The supplier should be registered when the "
                 "goods or services are supplied. A later registration is generally read as not covering earlier bills; "
                 "ask a CA if this applies to you."),
                ("My tax auditor asks for this. Is this enough?", "It is a working list. The tax audit report (Form 26) "
                 "asks for these figures; your auditor will check them against your books."),
            ])),
        ],
        sources=[S_MSME, S_63, S_FAQ],
        verified=VERIFIED,
    )

    return [freelancer, presumptive, audit, msme]
