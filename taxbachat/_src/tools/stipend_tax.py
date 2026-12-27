"""Is my scholarship or stipend taxable (round 86 D34, English only). Script: static/t/stipend-tax.js. Tests: tests/stipend_tax.json.

Read on 27 December 2026 in the Gazette text of the Income-tax Act, 2025 (local copy):
  Schedule II, Table Sl. No. 9 (page 501): "Scholarships." with the condition "Such scholarship is granted to meet the cost of education." No amount,
    course or payer is named. Section 11 brings the Schedule in; section 202(2)(a) (page 227), the new regime, does not take Schedule II away.
  Section 15(1) (page 37): "any salary due from an employer to an assessee"; section 16: "salary" includes wages, fees or commission.
  Section 26(2)(a) (page 49) profits of a profession; section 92(1) (page 137) other sources, for income under no other head.
  Section 263(1)(a)(iii) (page 290): a return when total income exceeds the amount not charged to tax.
  Section 392(1) (page 396) TDS on salary; section 393(1) Table Sl. No. 6(iii) (pages 401, 402) TDS on fees for professional services.
The Act does not define stipend, scholarship or fellowship. Not read: any court ruling, circular, UGC, CSIR or apprenticeship rule, so the
result is only what the visitor's answers point to. All tax is from TB.tax (static/tax.js)."""

SLUG = "scholarship-and-stipend-tax-checker"
VERIFIED = "2026-12-27"
ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): Schedule II, Sl. No. 9 (page 501), scholarships; sections 15 and 16 (page 37), 26 (page 49), "
       "92 (page 137), 263 (page 290), 392 (page 396) and 393 (pages 401 and 402)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")

CSS = ".tt.sp-t th,.tt.sp-t td{text-align:start;white-space:normal}.sp-l{margin:6px 0 0;padding-inline-start:20px}.sp-l li{margin:4px 0}"
PICK = ("", "Choose")


def tools(ui):
    fs, sel, fld = ui.fs, ui.sel, ui.fld
    form = (fs("What the money is for",
               sel("kind", "What do you get?", [("sch", "A scholarship for a course"), ("phd", "A PhD or research fellowship"), ("int", "An internship stipend"),
                                                ("app", "An apprentice or trainee stipend"), ("med", "House job or residency pay"), ("oth", "Something else")])
               + sel("use", "Why do they pay you?", [PICK, ("study", "For my studies"), ("work", "For my work"), ("mix", "Both, or not sure")],
                     "Studies: to help with fees, books, hostel and living costs. Work: for what you do for them")
               + sel("duty", "What must you do for it?", [PICK, ("own", "Only study"), ("part", "Some work too"),
                                                          ("staff", "Work like staff")],
                     "Study includes research for your own degree. Some work: you also teach or help on their project")
               + sel("paper", "What paper did they give you?", [PICK, ("award", "Award letter"), ("job", "Job letter"),
                                                                ("fee", "Contract for a fee"), ("none", "None, or unclear")],
                     "An award letter is for a scholarship or fellowship. A job letter appoints you"))
            + fs("Your year",
                 fld("amt", "Scholarship or stipend this year", "April to March, all of it together", "3,00,000")
                 + fld("tds", "Tax cut from it (TDS)", "Form 26AS or your AIS shows it. Blank if none"))
            + ui.opt("Other income and costs",
                     fld("sal", "Salary from a job", "Before any tax is cut")
                     + fld("inc", "Other income", "Interest, rent and the like")
                     + fld("tdso", "TDS on that other income")
                     + fld("cost", "Costs of doing the work", "Used only if the money is a professional fee")))
    return [dict(
        slug=SLUG, group="tax", also=["salary"], order=47, who=["student", "salaried"],
        name="Is my scholarship or stipend taxable?",
        title=f"Is my stipend or scholarship taxable? FY {ui.TAX_YEAR}",
        blurb="PhD fellowship, internship stipend or scholarship: see if it looks tax-free, the tax if it is not, and if filing gets TDS back.",
        keywords=["is stipend taxable", "phd stipend tax", "internship stipend taxable", "scholarship taxable", "fellowship income tax", "jrf srf tax", "apprentice stipend tax",
                  "residency stipend tax", "tds on stipend", "10(16)", "stipend par tax"],
        h1="Is my scholarship or stipend taxable?",
        desc="PhD fellowship, internship stipend or scholarship? See if it looks tax-free or taxable, the tax either way, and whether to file for a TDS refund.",
        lede="Money given to help you study is tax-free. Money paid for work is not. The name on the paper does not settle it: the facts do. "
             "Answer three questions to see which way yours points, and the tax either way.",
        form=form, script="t/stipend-tax.js", css=CSS,
        example={"kind": "int", "use": "work", "duty": "staff", "paper": "none", "amt": "300000", "tds": "30000"},
        empty="Choose an answer to each of the three questions about the money.",
        out_title=f"Tax year {ui.TAX_YEAR}",
        related=["scholarships", "claim-a-tds-refund"],
        next=[("exempt-receipt-finder", "Got a prize or award too? Is it tax-free", "en"),
              ("must-i-file-itr-checker", "Other reasons you may have to file"),
              ("first-job-tax-calculator", "Starting a job this year? Your first-year tax"),
              ("income-tax-calculator", "All your income: tax in the old and new regime"),
              ("ews-obc-creamy-layer-checker", "Applying under EWS or OBC? Check the tests", "en")],  # round-87 ews-obc-creamy-layer-checker
        assume="Assumes you are resident in India and use the new tax regime. Other income is taxed at the usual slab rates.",
        small="Information, not advice. The Act does not define “stipend” or “scholarship”, so a tax officer looks at your facts. For a large sum, ask a chartered accountant.",
        sections=[
            ("What the law says", "<p>The Income-tax Act, 2025 leaves out a scholarship “granted to meet the cost of education” (Schedule II, Sl. No. 9; earlier section 10(16), now section 11). "
             "It sets no money limit and does not say who must pay it. It works in both tax regimes.</p>"
             "<p>It says nothing about a “stipend”. So a stipend is tax-free only if it is really a scholarship.</p>"),
            ("Which way do the facts point?", ui.table(["Fact", "Looks like a scholarship", "Looks like pay"], [
                ["Why it is paid", "To help you study or do research for your own degree", "For work the payer needs done"],
                ["What you give back", "Good marks, progress reports", "Fixed hours, tasks, a boss"],
                ["The paper", "An award letter", "A job letter, or a contract for a fee"],
                ["How it is shown", "A grant to students", "In the payer’s salary or fee records"],
            ], "sp-t") + "<p>No single line decides it. When they point both ways, keep the papers and ask the payer to say in writing what the money is for.</p>"),
            ("If it is taxable, what kind of income is it?", ui.table(["Your position", "Kind of income", "What changes"], [
                ["You are an employee", "Salary (section 15)", "You get the standard deduction. The payer cuts TDS as for salary (section 392)"],
                ["You do the work on your own account", "Fee from a profession (section 26)", "You can take off the costs of the work. TDS may be cut as a professional fee (section 393)"],
                ["Neither", "Other income (section 92)", "No standard deduction"],
            ], "sp-t")),
            ("A worked example", "<p>Asha gets ₹3 lakh from a six-month internship. She works like the staff, so it looks like pay. The company cut ₹30,000 as TDS. "
             "She has no other income.</p><p>Her income is below the level where tax starts, so her tax is nil. If she files a return, she can claim back the full <b>₹30,000</b>.</p>"),
            ("What to keep", ui.bullets([
                "The award, offer or appointment letter, with its conditions.",
                "Fee receipts, your college ID and progress reports.",
                "Form 26AS and your AIS. They show if the payer reported it as salary or as a fee.",
                "A short letter from the payer saying what the money is for, if the papers are unclear.",
            ])),
            ("Questions", ui.faq([
                ("They cut TDS. Does that mean it is taxable?", "No. TDS shows how the payer treated it, not what it is. If it is a scholarship, show it as tax-free income in your return and claim the TDS back. Keep the award letter in case you are asked."),
                ("Is a PhD fellowship tax-free?", "It can be, if it is given so you can study and research for your own degree. If you also have to teach or work on the payer’s project, the answer is less clear. We have not read court rulings on this."),
                ("My college makes the internship compulsory. Is the stipend tax-free?", "Not for that reason alone. If the company pays you for work, it looks like pay."),
                ("Must I report a tax-free scholarship?", "If you file a return, show it under exempt income. A tax-free scholarship alone does not push you over the filing level."),
                ("Is there a tax-free limit for scholarships?", "The Act names none. What counts is that it was given to meet the cost of education."),
            ])),
        ],
        sources=[ACT], verified=VERIFIED,
    )]
