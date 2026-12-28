"""School fees 80C checker (round 75, English only): the tuition part of children's fees, two children for each parent,
what each parent can claim and the split that saves the household most. Script: static/t/school-fees-80c.js. Tests:
tests/school_fees_80c.json. CSS prefix: sf-. The shared limit is TB.tax.L.c80; the tax saved is from TB.care.save.

Read on 27 December 2026 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - Schedule XV, paragraph 1(q) (page 562): "tuition fees (excluding any development fees or donation or payment of
    similar nature) paid by an individual to any University, college, school or other educational institution situated in
    India (at the time of admission or thereafter), for full time education of any two children of such individual".
  - Section 123 (page 159): "the whole of the amount paid or deposited in the tax year", within the shared limit.
  - Section 2(25): "child" includes a step-child and an adopted child. Section 202(2)(a)(xii) (page 227): new regime.
  Finance Act 2026 (egazette 271439) does not amend section 123 or Schedule XV.
Not settled by the text, so hedged on the page: exam, library and laboratory fees (kept out), nursery and play schools,
and what "full time" means."""

SLUG = "school-fees-80c-checker"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025 (Gazette of India, Extraordinary, Part II, Section 1): section 123 (Gazette page 159) and "
       "Schedule XV, paragraph 1(q), tuition fees (page 562) (e-Gazette)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
EFILE = ("Deductions for salaried individuals (e-filing portal)",
         "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-1")

CSS = ".sf-l{margin:6px 0 0;padding-inline-start:20px}.sf-l li{margin:4px 0}"

KINDS = [("full", "School, college or university in India, full time"), ("abroad", "School or college outside India"),
         ("part", "Part-time course"), ("coach", "Coaching class or private tuition")]


def tools(ui):
    fs, fld, sel = ui.fs, ui.fld, ui.sel
    row = (sel("kind_{i}", "Where the child studies", KINDS, pick="full")
           + fld("ta_{i}", "Tuition fee the first parent pays", "This tax year", "80,000")
           + fld("tb_{i}", "Tuition fee the second parent pays", "This tax year", "0")
           + fld("dev_{i}", "Development fee, donation or capitation fee", "Paid by either parent", "20,000")
           + fld("oth_{i}", "Transport, hostel, meals, books and other charges", "Paid by either parent", "15,000"))

    def parent(k, title, inc, age):
        return fs(title,
                  sel(k + "_reg", "Tax regime", [("old", "Old regime"), ("new", "New regime")], pick="old")
                  + fld(k + "_oth", "Other 80C items this year", "PF, PPF, ELSS, life insurance, home loan principal", "50,000")
                  + fld(k + "_inc", "Income taxed at slab rates, old regime", "After other deductions, before tuition", inc)
                  + fld(k + "_age", "Age on 31 March 2027", "", age, p="age"))

    form = (ui.rep("kid", "Your children's fees", row, label="Child", add="Add another child", most=6, least=1)
            + parent("a", "First parent", "15,00,000", "42") + parent("b", "Second parent", "8,00,000", "40"))
    return [dict(
        slug=SLUG,
        group="family", also=["tax"], order=34,
        name="School fees 80C checker",
        title=f"School fees 80C checker: tuition for two children, FY {ui.TAX_YEAR}",
        blurb="Separate tuition from donations and development fees, apply the two-child limit for each parent, and see who should pay what.",
        keywords=["school fees 80c", "tuition fees deduction", "development fee 80c", "two children 80c", "school donation tax",
                  "both parents claim tuition", "schedule xv", "section 123", "college fees tax"],
        h1="School fees 80C checker",
        desc=f"School fees 80C checker for FY {ui.TAX_YEAR}: tuition only, two children per parent, donations left out, "
             "and the best split between you.",
        lede="Only the tuition part of a school bill counts for 80C. Enter the fees for each child and who pays them. See what each "
             "parent can claim, and whether another split saves more. Nothing leaves your browser.",
        form=form, script="t/school-fees-80c.js", scripts=["t/care-common.js"], css=CSS, layout="stack",
        example={"kind_1": "full", "ta_1": "90000", "tb_1": "0", "dev_1": "25000", "oth_1": "18000",
                 "kind_2": "full", "ta_2": "70000", "tb_2": "0", "dev_2": "20000", "oth_2": "12000",
                 "a_reg": "old", "a_oth": "80000", "a_inc": "1500000", "a_age": "42",
                 "b_reg": "old", "b_oth": "40000", "b_inc": "800000", "b_age": "40"},
        empty="Enter the fees each parent pays for each child.",
        out_title="Your children's fees",
        next=[("life-premium-80c-cap-checker", "Life insurance premiums: how much counts?", "en"),
              ("couple-tax-split-optimiser", "Split the home loan, rent and other items too", "en"),
              ("employer-school-perk-calculator", "Your employer pays the school? The taxable perk", "en"),
              ("education-cost-planner", "Plan for the cost of college"),
              ("pm-vidyalaxmi-checker", "College loan? See if the government may pay part of the interest", "en")],  # round-109
        related=["childrens-tuition-fees", "section-80c", "choose-the-cheaper-regime"],
        assume=f"Tax year {ui.TAX_YEAR}. Every child entered is a child of both parents, and each parent pays from their own money. "
               "Splits are tried in steps of ₹5,000.",
        sections=[
            ("What counts and what does not", ui.table(["On the fee bill", "Counts?"], [
                ["Tuition fee, at admission or later", "Yes"],
                ["Development fee", "No"],
                ["Donation, capitation fee or a similar payment", "No"],
                ["Transport, hostel, meals, books, uniform", "No: these are not tuition"],
                ["Exam, library or laboratory fee", "The Act does not say. Kept out here"],
            ]) + "<p>The words are in Schedule XV, paragraph 1(q). The school, college or university must be in India and the course full time.</p>"),
            ("The two-child limit is for each parent", "<p>The Act lets an individual claim for any two of their children. So with three "
             "children, one parent can claim for two and the other for the third. Both can also claim for the same child, each for the part "
             "they pay. Each parent then has their own ₹1.5 lakh limit, shared with their other 80C items.</p>"),
            ("Before you pay", ui.bullets([
                "Ask for a receipt that lists tuition separately.",
                "Decide who will claim, and pay from that parent's account.",
                "Fees count in the tax year you pay them, even if the term starts after 31 March.",
                "Do not let both parents claim the same rupee.",
            ])),
            ("Questions", ui.faq([
                ("Can I claim my own course fees?", "Not here. This deduction is for your children's education only."),
                ("Do coaching classes count?", "We treat them as not counting. The fee must go to a school, college, university or other "
                 "educational institution for full-time education."),
                ("Does it work in the new regime?", "No. The new regime does not give this deduction."),
                ("Is anything I type saved?", "Only in this browser, so the page remembers your figures. Start again clears them."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body.",
        sources=[ACT, EFILE], verified=VERIFIED,
    )]
