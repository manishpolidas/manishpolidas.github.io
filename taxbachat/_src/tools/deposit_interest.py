"""Interest income tax and TDS planner: bank and post office interest, the 80TTA/80TTB deduction and TDS, bank by bank.
Script: static/t/dep-int.js. See _src/TOOLS.md."""

VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025, section 153: deduction for interest on deposits",
       "https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf")
# settled-tds: 393(4) Table Sl. 7(c)(iii), page 413: no TDS "in respect of deposits (other than time deposits made on or after the 1st July, 1995)
# with a banking company"; Sl. 7(b)(iv), page 412: the same for a co-operative bank, except where its turnover last year is above 50 crore and the limit is passed.
S393 = ("Income-tax Act, 2025: section 393(1), serial 5(ii), the TDS limits on bank interest (Gazette page 400), and section 393(4), Table Sl. 7, no TDS on savings deposits with a bank (pages 412 to 413)",
        "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
S393A = ("Income-tax Act, 2025, section 393 (TDS on payments other than salary), on the Income Tax Department site",
         "https://www.incometaxindia.gov.in/w/section-393-6")
S397 = ("Income-tax Act, 2025: section 397 (higher rate when no PAN), FAQs from the Income Tax Department",
        "https://www.incometaxindia.gov.in/documents/d/guest/faqs-on-higher-rate-of-tds-under-section-397")
R211 = ("Income-tax Rules, 2026: rule 210 (Form 121)",
        "https://www.incometaxindia.gov.in/documents/d/guest/en-notified-it-rules-2026-20-03-2026-pdf")

TYPES = [("sav", "Savings account (bank, co-operative bank or post office)"), ("fd", "Fixed deposit"),
         ("rd", "Recurring deposit"), ("po", "Post office time deposit"),
         ("oth", "Other (company deposit, bond, loan to a person)")]


def tools(ui):
    fld, seg, sel, fs = ui.fld, ui.seg, ui.sel, ui.fs
    row = (fld("nm_{i}", "Bank or post office", "Name, to group accounts. Use the same name for the same bank.", "State Bank", kind="text")
           + sel("ty_{i}", "Type of account", TYPES, pick="sav")
           + fld("am_{i}", "Interest for the year", "₹ from the passbook, certificate or AIS", "12,000"))
    # round-105 H27: one total first (static/t/dep-int.js runs it as one deposit, with no TDS); the bank rows are folded and win when filled.
    # Old boxes keep their names, defaults and words; a fold with a figure in it opens by itself (openFilled in static/tools.js).
    form = (
        fs("Your interest and income",
           fld("tot", "All your interest this year", "One total from all banks and the post office, before any TDS. Leave blank if you fill in the bank rows below.", "87,000")
           + fld("inc", "Other taxable income this year", "Salary, rent, pension and so on, before the deductions below. 0 if none.", "6,00,000")
           + sel("age", "Your age on 31 March", [("u60", "Under 60"), ("s60", "60 to 79"), ("s80", "80 or over")], pick="u60", p=None)
           + seg("regime", "Tax regime", [("new", "New"), ("old", "Old")], p="regime"))
        + ui.opt("Will a bank cut TDS? Bank-by-bank check",
                 ui.rep("b", "Your interest, account by account", row, label="Account", add="Add another account", most=30,
                        note="One row per account or deposit. Rows with the same bank name are added together for the TDS limit.")
                 + seg("pan", "PAN given to the banks", [("y", "Yes, a valid PAN"), ("n", "No")], small="Without a valid PAN the TDS rate is higher"),
                 "Used in place of the one total")
        + ui.opt("Deductions, or living abroad",
                 fld("ded", "Deductions you will claim", "Old regime only: 80C, 80D and so on (now sections 123 to 154). Leave 0 if none.", "0")
                 + seg("res", "Where you live for tax", [("res", "Resident"), ("nr", "Non-resident")],
                       "Non-resident (NRO and NRE accounts) is not covered here: see the NRE and NRO calculator.", p="res"))
    )
    srcs = [ACT, S393, S393A, S397, R211,
            ("Income Tax Department: Form 121 FAQs", "https://www.incometaxindia.gov.in/documents/d/guest/form-121-faqs")]
    return [dict(
        slug="deposit-interest-tax-calculator",
        next=[("rbi-floating-rate-bonds-calculator", "RBI floating rate bonds against an FD"), ("form-15g-15h-checker", "Can you file Form 15G or 15H?"),
              ("pan-quoting-checker", "Does a fixed deposit or cash deposit need your PAN?", "en"),  # round-65 pan-quoting-checker
              ("bank-statement-tax-sifter", "Sift your bank statement for interest to report", "en")],  # round-67 bank-statement-tax-sifter
        group="money", also=["filing"], order=47,
        name="Interest income tax and TDS planner",
        blurb="Add up savings, FD, RD and post office interest across banks: TDS bank by bank, the 80TTA or 80TTB deduction (now section 153), and tax still to pay.",
        desc="Interest income tax and TDS planner: savings, FD, RD and post office interest across banks, TDS bank by "
             "bank, 80TTA or 80TTB (now section 153) and tax due.",
        keywords=["interest income", "fd interest", "savings interest", "tds on interest", "80tta", "80ttb", "senior citizen", "post office",
                  "bank interest", "194a", "393", "form 121", "15g", "15h", "multiple banks"],
        h1="Interest income tax and TDS planner",
        lede="Enter your total interest to see the tax on it. To see which banks may cut TDS, and what is then left to pay, "
             "fill in the bank-by-bank rows.",
        form=form,
        script="t/dep-int.js",
        example={"age": "u60", "res": "res", "regime": "old", "pan": "y", "inc": "800000", "nm_1": "Bank A", "ty_1": "sav", "am_1": "12000",
                 "nm_2": "Bank A", "ty_2": "fd", "am_2": "45000", "nm_3": "Bank B", "ty_3": "fd", "am_3": "30000"},
        empty="Add your interest to see the TDS and the tax.",
        out_title="Interest and TDS",
        related=["savings-interest-80tta", "deposit-interest-for-seniors-80ttb", "tds-on-interest-for-seniors-above-1-lakh", "form-15g-15h"],
        assume="Resident individual. TDS limits of ₹50,000 (under 60) and ₹1 lakh (60 or over) a year from each bank, all its branches together. "
               "The 80TTA and 80TTB deductions apply in the old regime only. Your own return and each bank's certificate decide the real figures.",
        sections=[
            ("How this is worked out", ui.steps([
                ("One total, or bank by bank", "One total gives the tax on your interest. It is treated as fixed deposit interest from a bank or post office, and no TDS is shown, "
                 "because the TDS limit is for each bank. The steps on TDS below need the bank rows. If you fill in both, the rows are used."),
                ("Group the interest by bank", "Rows with the same bank name are added together, because the limit is per bank across all its branches. "
                 "A row with no name counts as a bank of its own."),
                ("Check the TDS limit", "TDS at 10% is expected once one bank's fixed, recurring and other time deposit interest passes ₹50,000 a year (₹1 lakh if you are 60 or over). "
                 "Savings account interest is left out, because a banking company deducts no TDS on it. A co-operative bank deducts on savings interest only if its turnover "
                 "last year was above ₹50 crore and your interest there passes the limit; for post office savings accounts the Act is not clear, so ask. "
                 "Without a valid PAN the rate is 20%. The tax is worked out on the whole of the interest that counts, and rounded to the rupee."),
                ("Take the deduction (old regime only)", "Under 60: up to ₹10,000 of savings interest (80TTA, section 153 of the 2025 Act). "
                 "60 or over: up to ₹50,000 of savings, fixed and recurring deposit and post office deposit interest (80TTB). "
                 "Fixed and recurring deposit interest does not count for 80TTA. There is no such deduction in the new regime."),
                ("Add the rest of the interest to your income", "The page works out your tax for the year with and without the taxable interest, "
                 "for the tax year chosen in the header, including the rebate and 4% cess. The difference is the tax on the interest."),
                ("Subtract the TDS", "What is left is the extra tax to pay as advance tax or self-assessment tax. If TDS is more than that, the rest can be claimed "
                 "back in your return."),
            ])),
            ("Form 121, AIS and what to check", ui.bullets([
                f"If your total tax for the year will be nil, a Form 121 declaration (the old 15G and 15H) to each bank can stop TDS. "
                f"Under 60, there is a second test: the interest and similar income it covers must also be within the basic exemption limit (section 393(6)). "
                f"Check whether you can give it with the {ui.tool('form-15g-15h-checker', 'Form 121 checker')}.",
                f"Interest from your banks is reported to the department and shows in your AIS. Compare it with your passbooks using the "
                f"{ui.tool('ais-matcher', 'AIS matcher')} or {ui.tool('check-ais-and-form-26as', 'the guide to checking AIS and Form 26AS')}.",
                f"Interest is taxable whether or not TDS was cut. Show all of it in your return.",
                f"NRO and NRE accounts: see the {ui.tool('nre-nro-calculator', 'NRE and NRO calculator')}.",
                f"More: {ui.tool('fd-vs-debt-fund-calculator', 'FD or debt fund')}, {ui.tool('senior-citizen-tax-calculator', 'senior citizen tax calculator')}, "
                f"{ui.tool('scss-calculator', 'SCSS calculator')}, {ui.tool('tds-rate-finder', 'TDS rate finder')}.",
            ])),
            ("Questions", ui.faq([
                ("Is the TDS limit per account?", "No. It is per bank, all its branches together, so two banks with ₹40,000 each cut no TDS, and one bank with ₹60,000 of fixed deposit interest does."),
                ("Is TDS cut on savings account interest?", "Not by a banking company, whatever the amount. It is still taxable: report it in your return, and in the old regime claim 80TTA or 80TTB."),
                ("Does no TDS mean no tax?", "No. The interest is still part of your income, and tax on it is due even if the bank cut nothing."),
                ("What does this page not cover?",
                 "Whether a particular co-operative society or small finance bank counts, how joint accounts are split, how a bank treats interest that has "
                 "built up but not been paid yet, and NRO accounts. Check your bank's TDS certificate (Form 16A) and your AIS."),
                ("Is my data sent anywhere?", "No. The sums run in your browser; nothing is uploaded."),
            ])),
        ],
        sources=srcs,
        verified=VERIFIED,
        css=".di-t td:nth-child(n+2){text-align:right}",
    )]
