"""NPS partial withdrawal tax checker (round 75, English only): one 25% limit tracked across several withdrawals, for
one's own or a minor's account. pension-scheme-exit-tax-checker (tools/nps_exit.py) keeps the single-withdrawal answer.
Script: static/t/nps-partial.js. Tests: tests/nps_partial.json.

Read on 27 December 2026 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - Schedule III, Table Sl. No. 4 (page 504): "Any payment from the National Pension System Trust under the pension
    scheme referred to in section 124"; eligible persons "(i) Any employee; or (ii) an assessee, being the guardian or
    parent of a minor"; conditions "(a) Such payment is on partial withdrawal made out of his account or the account of
    the minor ... as per the terms and conditions specified under the Pension Fund Regulatory and Development Authority
    Act, 2013 ... and the regulations made thereunder; and (b) exclusion shall not exceed 25% of the amount of
    contributions made by him".
  - Section 124(6) (page 160): NPS money is deemed income "on account of closure or his opting out" or as annuity
    pension; it does not mention a partial withdrawal.
Finance Act, 2026: no amendment of section 124 or of this serial found.
Hedged on the page: one 25% limit for all withdrawals (the other reading, each tested alone, is shown); a self-employed
subscriber, not named; whether the part above 25% is taxed at all, given section 124(6); PFRDA's reasons, three years
and number of withdrawals, taken from this site's nps-partial-withdrawal and nps-vatsalya-calculator pages."""

SLUG = "nps-partial-withdrawal-tax-checker"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025 (Gazette of India, Extraordinary, Part II, Section 1): Schedule III, Table Sl. No. 4, "
       "partial withdrawal from NPS (Gazette page 504); section 124(6) (page 160) (e-Gazette)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")


def tools(ui):
    fs, fld, seg, sel = ui.fs, ui.fld, ui.seg, ui.sel
    prev = (fld("pc_{i}", "Your own contributions up to that date", "Not your employer's", "4,00,000")
            + fld("pw_{i}", "Amount withdrawn", "", "80,000")
            + sel("py_{i}", "When", [("old", "In an earlier tax year"), ("now", "Earlier in this tax year")], pick="old"))
    form = (
        fs("This withdrawal",
           sel("who", "Whose account", [("emp", "My own, and I am an employee"),
                                        ("self", "My own, and I am self-employed or not working"),
                                        ("minor", "A minor's account; I am the parent or guardian")], pick="emp")
           + sel("why", "What the money is for", [
               ("ill", "Treatment of a specified illness"), ("edu", "Higher education, or a minor's education"),
               ("home", "Buying or building a first home"), ("marr", "A child's marriage"), ("dis", "Disability"),
               ("none", "None of these")], pick="ill")
           + seg("old3", "In NPS for three years or more?", [("yes", "Yes"), ("no", "No")])
           + fld("own", "Your own contributions so far", "Not your employer's, and not the growth", "8,00,000")
           + fld("wd", "Withdrawing now", "Blank: see how much can come out tax-free", "1,50,000"))
        + ui.rep("prev", "Earlier partial withdrawals", prev, label="Withdrawal", add="Add another withdrawal", most=6,
                 least=1, note="Oldest first. Leave blank if this is the first.")
        + ui.opt("The tax on any part above the limit",
                 fld("ti", "Your other taxable income this year", "After deductions", "12,00,000")
                 + seg("rg", "Your regime", [("new", "New"), ("old", "Old")], p="regime")
                 + fld("age", "Your age", "Matters only in the old regime", "40", p="age")))
    return [dict(
        slug=SLUG,
        group="schemes", order=60, who=["salaried", "govt", "parent"],
        name="NPS partial withdrawal tax checker",
        title=f"NPS partial withdrawal tax checker: 25% limit, FY {ui.TAX_YEAR}",
        blurb="Taking NPS money out for illness, education or a home: the 25% tax-free limit, less what earlier "
              "withdrawals used, for your own or a minor's account.",
        keywords=["nps partial withdrawal", "nps 25 percent withdrawal", "nps withdrawal for education",
                  "nps withdrawal for illness", "nps withdrawal for house", "nps vatsalya withdrawal",
                  "nps second withdrawal", "10(12b)", "10(12ba)", "schedule iii"],
        h1="NPS partial withdrawal tax checker",
        desc=f"NPS partial withdrawal tax checker, FY {ui.TAX_YEAR}: track the 25% tax-free limit across several "
             "withdrawals from your own or a minor's account.",
        lede="A partial withdrawal from NPS is tax-free up to 25% of what you yourself put in. Enter your contributions "
             "and any earlier withdrawals to see how much of the limit is left and what falls outside it. Nothing leaves "
             "your browser.",
        form=form, script="t/nps-partial.js", layout="stack",
        example={"who": "emp", "why": "edu", "old3": "yes", "own": "800000", "wd": "150000", "pc_1": "400000",
                 "pw_1": "80000", "py_1": "old", "ti": "1300000", "rg": "new", "age": "40"},
        empty="Enter your own contributions so far to see how much can come out tax-free.",
        out_title="Tax on the withdrawal",
        related=["nps-partial-withdrawal", "nps-vatsalya", "nps-lump-sum-at-60"],
        next=[("pension-scheme-exit-tax-checker", "Leaving NPS? Tax on the exit, early exit or a nominee's claim", "en"),
              ("ups-retirement-payout-checker", "Retiring under the Unified Pension Scheme? The full working", "en"),
              ("nps-calculator", "Still saving? NPS deduction and your pot")],
        assume=f"Information, not advice. Tax year {ui.TAX_YEAR}, a resident individual. One 25% limit is taken for all "
               "withdrawals together, and the part outside it is taken as income at your slab, with surcharge and cess "
               "from this site's rates. The exemption is the same in both regimes.",
        sections=[
            ("What the Act asks", ui.steps([
                ("The right person", "Any employee, for their own account; or the parent or guardian, for a minor's "
                 "account (Schedule III, Sl. No. 4). A self-employed subscriber is not named."),
                ("PFRDA's terms", "The withdrawal has to follow the pension regulator's rules: normally three years in "
                 "NPS, a reason on its list, and a limited number of withdrawals."),
                ("The 25% limit", "The tax-free part cannot be more than 25% of the contributions you made. Your "
                 "employer's money and the growth are left out."),
            ])),
            ("How earlier withdrawals count", ui.bullets([
                "Each earlier withdrawal is tested against 25% of what you had put in by then. The tax-free part of it "
                "uses up the limit.",
                "New contributions raise the limit: every ₹4 you add makes room for ₹1 more.",
                "The Act does not say whether the 25% is one limit for life or is tested each time. This page uses one "
                "limit, the more careful reading, and shows the other when it changes the answer.",
            ])),
            ("What is not settled", ui.bullets([
                "The part above 25% loses the exemption, and this page counts it as income. But section 124(6), which "
                "taxes NPS money, speaks of closing the account, opting out and annuity pension, not a partial withdrawal.",
                "Ask a chartered accountant if you are self-employed, or if a large amount falls outside the limit.",
            ])),
            ("Questions", ui.faq([
                ("Does my employer's contribution count for the 25%?", "No. The limit is on contributions made by you."),
                ("Can I take money out of my child's NPS Vatsalya tax-free?", "Yes, up to 25% of what you contributed, "
                 "for the child's education, a specified illness or disability, after three years. Money put in by "
                 "grandparents or friends may not count as yours."),
                ("Do I report a tax-free withdrawal?", "Show it as exempt income in your return and keep the papers for "
                 "the reason, such as an admission letter or a medical certificate."),
                ("Is anything I type saved?", "Only in this browser, so the page remembers your figures; Start again "
                 "clears them."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department, PFRDA or any official body.",
        sources=[ACT], verified=VERIFIED,
    )]
