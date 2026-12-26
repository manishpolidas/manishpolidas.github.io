"""Must I file an ITR checker: whether a person has to file a return even with income below the basic exemption, and
when filing is still worth it. The basic exemption comes from tax.js (TB.tax.slabsFor), not from this file. The money
triggers (savings and current account deposits, electricity, foreign travel, TDS and TCS, business turnover, professional
receipts) are the 1961 Act's section 139(1) seventh proviso and Rule 12AB as widely reported; they could not be opened on an
official page on 2026-12-17, nor their place in the Income-tax Act, 2025 (section 263) and the Rules, 2026, so the page labels
each "reported threshold, check the e-filing portal". VERIFY.md row 35. Script: static/t/must-file.js."""

VERIFIED = "2026-12-17"


def tools(ui):
    fld, seg, chk, fs, opt = ui.fld, ui.seg, ui.chk, ui.fs, ui.opt
    form = (
        fs("About you",
           seg("age", "Age during the year", [("u60", "Below 60"), ("60", "60 to 79"), ("80", "80 or more")])
           + seg("res", "Residence", [("res", "Resident"), ("nr", "Non-resident")],
                 "Not sure? The NRI status checker works it out")
           + seg("regime", "Regime", [("new", "New"), ("old", "Old")], p="regime")
           + fld("inc", "Total income before deductions", "₹ a year: salary, interest, rent, gains and the rest, before 80C, 80D and the like (now sections 123 to 154)", "0"))
        + fs("Money moved in the year",
             fld("dsav", "Deposited in savings accounts", "₹, all your savings accounts together", "0")
             + fld("dcur", "Deposited in current accounts", "₹, all your current accounts together", "0")
             + fld("elec", "Electricity bills you paid", "₹ in the year", "0")
             + fld("trav", "Spent on foreign travel", "₹, for yourself or anyone else", "0")
             + fld("tds", "TDS and TCS together", "₹, from Form 26AS or your AIS", "0"))
        + opt("Business or profession",
              fld("turn", "Business turnover", "₹ sales or turnover in the year", "0")
              + fld("prof", "Professional gross receipts", "₹ fees received in the year", "0"))
        + fs("Other facts",
             chk("fa", "I hold an asset outside India, or can sign for a foreign account", "Residents")
             + chk("dir", "I was a director of a company")
             + chk("unl", "I held unlisted equity shares")
             + chk("refund", "Tax was deducted that I want back as a refund")
             + chk("loss", "I have a loss I want to carry forward"))
    )
    srcs = [
        ("Returns and forms applicable to individuals, and the slabs (e-filing portal)",
         "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-1"),
        ("Income Tax Department: e-filing portal", "https://www.incometax.gov.in/iec/foportal/"),
        ("Income-tax Act, 2025 as amended (Income Tax Department, PDF)",
         "https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf"),
    ]
    rules = ui.table(["Trigger", "Level", "Status"], [
        ["Total income before deductions above the basic exemption", "The exemption for your regime, age and residence, from this site's slab data", "Slabs checked on the e-filing portal"],
        ["Deposits in savings accounts", "₹50 lakh or more in the year", "Reported threshold, check the e-filing portal"],
        ["Deposits in current accounts", "More than ₹1 crore in the year", "Reported threshold, check the e-filing portal"],
        ["Electricity bills", "More than ₹1 lakh in the year", "Reported threshold, check the e-filing portal"],
        ["Foreign travel", "More than ₹2 lakh, for yourself or another person", "Reported threshold, check the e-filing portal"],
        ["TDS and TCS together", "₹25,000 or more (₹50,000 for a resident aged 60 or more)", "Reported threshold, check the e-filing portal"],
        ["Business turnover", "More than ₹60 lakh", "Reported threshold, check the e-filing portal"],
        ["Professional gross receipts", "More than ₹10 lakh", "Reported threshold, check the e-filing portal"],
        ["Foreign asset or signing authority (residents)", "Any amount", "Reported, check the e-filing portal"],
    ])
    return [dict(
        slug="must-i-file-itr-checker",
        group="filing", order=12,
        who=["salaried", "student", "senior", "nri", "biz"],
        name="Must I file an ITR? checker",
        blurb="Income below the exemption limit? See whether a deposit, bill, trip, TDS or foreign asset still means you must file, and when filing is worth it anyway.",
        keywords=["must i file itr", "is itr mandatory", "who must file income tax return", "itr below exemption limit",
                  "seventh proviso 139(1)", "file itr if income below 2.5 lakh", "electricity bill 1 lakh itr",
                  "foreign travel 2 lakh itr", "50 lakh savings deposit itr", "tds 25000 itr", "nil return"],
        h1="Must I file an income tax return?",
        lede="Enter your income and a few facts about the year. You see whether you must file even with income below the "
             "basic exemption, which triggers apply and at what level, and whether filing is still worth it for a refund or a loss.",
        form=form,
        script="t/must-file.js",
        layout="stack",
        example={"age": "u60", "res": "res", "regime": "new", "inc": "300000", "dsav": "6000000", "tds": "12000", "refund": True},
        empty="Enter your income or a fact about the year to see the answer.",
        out_title="Do you have to file?",
        next=[("senior-75-no-return-check", "75 or older with only pension? No return at 75 checker", "en")],  # round-64 senior-75-no-return-check
        related=["no-return-at-75-with-pension-and-interest", "claim-a-tds-refund", "belated-return-2025-26"],
        assume="Information, not advice. The basic exemption is taken from this site's slab data for the tax year picked at the top. "
               "The other levels are the ones widely reported under the 1961 Act (section 139(1), seventh proviso, and Rule 12AB); "
               "their place in the Income-tax Act, 2025 and the Rules, 2026 is not confirmed here. Check the e-filing portal or a chartered accountant.",
        sections=[
            ("The triggers this page checks", rules),
            ("Before you rely on it", ui.bullets([
                "Income is counted before deductions such as 80C and 80D. A rebate that makes your tax nil does not remove the duty to file.",
                "The deposit, electricity, travel, TDS, turnover and receipts levels come from the old Act's seventh proviso to section 139(1) "
                "and Rule 12AB. The 2025 Act moved filing to section 263; this page has not confirmed where these levels now sit, so each is "
                "labelled \"reported threshold, check the e-filing portal\".",
                "Being a director or holding unlisted shares is shown as something to check, not as a duty to file. What is confirmed, by the "
                "e-filing portal's ITR applicability page (read 17 December 2026): a director, a holder of unlisted equity shares, and anyone "
                "with an asset or signing authority outside India cannot use ITR-1.",
                "At 75 or more, with only pension and interest from the bank that pays the pension, you may not need to file. See "
                "<a href=\"/taxbachat/no-return-at-75-with-pension-and-interest/\">no return at 75</a>.",
            ])),
            ("Next steps", ui.bullets([
                ui.tool("which-itr-form", "Which ITR form") + ": the form that fits your income.",
                ui.tool("refund-estimator", "Refund estimator") + ": how much TDS you may get back.",
                ui.tool("pre-filing-checklist", "Pre-filing checklist") + " and the " + ui.tool("tax-notice-risk-checker", "tax notice risk checker") + ".",
                ui.tool("first-job-tax-calculator", "First job tax calculator") + ": tax in your first year of work.",
                ui.tool("loss-carry-forward-register", "Loss carry-forward register") + ": a loss carries forward only in a return filed by the due date.",
                "Missed the date? <a href=\"/taxbachat/belated-return-2025-26/\">Belated return for 2025-26</a> and the " + ui.tool("late-filing-fee-calculator", "late filing fee calculator") + ".",
            ])),
            ("Questions", ui.faq([
                ("My tax is nil because of the rebate. Must I file?", "Yes, if your income before deductions is above the basic exemption. The rebate cancels tax, not the duty to file."),
                ("I am an NRI with no income in India. Must I file?", "Usually not, unless a trigger here applies. The foreign-asset trigger is for residents only. Check your case on the e-filing portal."),
                ("Is my data sent anywhere?", "No. The check runs in your browser; nothing is uploaded."),
            ])),
        ],
        sources=srcs,
        verified=VERIFIED,
    )]
