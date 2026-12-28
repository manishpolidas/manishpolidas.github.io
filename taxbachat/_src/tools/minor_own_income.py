"""Minor's own income: disability, talent and which parent (round 74, English only). Goes line by line where
child-income-clubbing-calculator takes totals: own work, own skill, a disability, a house given by a parent, separated
parents, an earlier year's choice. Script: static/t/minor-own-income.js. Tests: tests/minor_own_income.json.

Read on 2026-12-27 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - section 99(1)(c) (pages 143 and 144): "to the minor child of the such individual, but shall not include income
    accruing or arising— (i) on account of work done by such child; or (ii) from activities where his skill, talent,
    specialised knowledge or experience is applied; or (iii) where such minor child is suffering from disability of the
    nature specified in section 154".
  - section 99(5)(b) (page 145): the parent "whose total income before such inclusion is greater, in case where the
    marriage of his parents subsists", or "who maintains such child during the tax year, in case where marriage of his
    parents does not subsist"; once included, not the other parent's "unless the Assessing Officer is so satisfied".
  - section 25(a) (page 48): the owner of house property includes "an individual who transfers without adequate
    consideration, any property to the spouse (except under an agreement to live apart), or to a minor child (other than
    a married daughter)".
  - Schedule III Sl. No. 17 (page 507): exempt "to the extent such income does not exceed ₹ 1,500 in respect of each
    minor child whose income is so includible"; section 202(2)(a)(i) (page 227) leaves it out of the new regime.
  - section 2(25): "child" includes a step-child and an adopted child. Section 100 (page 145). Section 154 (page 185).
  Finance Act, 2026, section 45 amends section 99(2) only.
Our readings, hedged on the page: interest on the child's saved earnings is clubbed; no certificate, no exception;
section 25(a) applies to a child with a disability too; equal incomes; no parent living.
"""

import config as C

SLUG = "minor-disabled-or-talent-income-checker"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025: section 99(1)(c) and 99(5)(b), a minor child's income (Gazette pages 143 to 145); section 25(a), "
       "a house given to a minor child (page 48); section 154, disability (page 185); section 202(2)(a)(i) (page 227); "
       "Schedule III Sl. No. 17 (page 507)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026, section 45: amends section 99(2) only, not the rule for a minor child",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")


def tools(ui):
    fs, fld, sel, seg, chk = ui.fs, ui.fld, ui.sel, ui.seg, ui.chk
    regs = [("new", "New"), ("old", "Old")]
    form = (fs("The child",
               sel("age", "Age this tax year", [("minor", "Under 18 all year"), ("turned", "Turned 18 during the year"),
                                                ("adult", "18 or older all year")],
                   "If the child turned 18, enter only income from before the birthday", pick="minor")
               + sel("dis", "Disability of the kind in section 154 (old 80U)", [
                   ("no", "No"), ("cert", "Yes, certified by a medical authority"), ("uncert", "Yes, but no certificate yet")], pick="no"))
            + fs("The child's income this year",
                 fld("c_work", "Work done by the child", "A job, modelling, casual work", "0")
                 + fld("c_skill", "Skill, talent or special knowledge", "Acting, music, sport, coaching, videos", "3,00,000")
                 + fld("c_ownint", "Interest on the child's saved earnings", "Deposits made from the two lines above", "20,000")
                 + fld("c_int", "Interest on other deposits", "Gifts, family money; leave out PPF and Sukanya", "50,000")
                 + fld("c_div", "Dividends", "", "0")
                 + fld("c_st", "Short-term gains on shares and equity funds", "", "0")
                 + fld("c_lt", "Long-term gains on shares and equity funds", "Before the yearly exemption", "0"))
            + ui.opt("Rent from a house in the child's name",
                     fld("c_rent", "Rent after the 30% deduction", "", "0")
                     + sel("rentby", "Who gave the house", [("other", "Someone else, or bought with the child's money"),
                                                            ("p1", "Parent 1, for no or low payment"), ("p2", "Parent 2, for no or low payment")], pick="other")
                     + chk("wed", "The child is a married daughter", "Section 25(a) leaves her out"))
            + fs("The parents",
                 sel("par", "The parents are", [("together", "Married, living together"), ("apart", "Married, living apart (no divorce)"),
                                                ("divorced", "Divorced, or the marriage has ended"),
                                                ("one", "Only one is living (enter as Parent 1)"), ("none", "Neither is living")], pick="together")
                 + seg("keep", "Who maintains the child", [("p1", "Parent 1"), ("p2", "Parent 2")], "Used only if the marriage has ended")
                 + fld("p1inc", "Parent 1's total income", "Taxable, without the child's income", "20,00,000")
                 + seg("p1reg", "Parent 1's regime", regs)
                 + fld("p2inc", "Parent 2's total income", "Taxable, without the child's income", "8,00,000")
                 + seg("p2reg", "Parent 2's regime", regs)
                 + sel("prev", "Added to a parent in an earlier year?", [("none", "No, or not sure"), ("p1", "Yes, Parent 1"), ("p2", "Yes, Parent 2")], pick="none")))
    return [dict(
        slug=SLUG,
        group="family", order=21, who=["parent", "disability"],
        name="Minor’s talent or disability income checker",
        blurb="A child who acts, plays or has a disability: which income is the child’s own, which goes to a parent, and to which one.",
        keywords=["minor child own income", "child actor tax", "child artist income tax", "minor disability clubbing", "64(1A)",
                  "section 99(1)(c)", "clubbing after divorce", "child youtube income tax"],
        h1="Is a minor child’s income the child’s own or a parent’s?",
        title=f"Minor’s talent or disability income: whose tax? FY {C.TAX_YEAR}",
        desc=f"Minor’s talent or disability income checker, FY {C.TAX_YEAR}: is it the child’s own or a parent’s, and which "
             "parent’s? Covers divorce too.",
        lede="A minor child’s income is normally added to a parent’s. What the child earns from their own work or talent is not, "
             "and nor is the income of a child with a disability. Enter each kind of income to see whose it is, which parent takes "
             "the rest, and the tax.",
        form=form, script="t/minor-own-income.js", layout="stack",
        example={"age": "minor", "dis": "no", "c_skill": "300000", "c_ownint": "20000", "c_int": "50000", "par": "together",
                 "p1inc": "2000000", "p1reg": "new", "p2inc": "800000", "p2reg": "new"},
        empty="Enter the child’s income to see whose return it goes in.",
        out_title="Whose income it is",
        next=[("child-income-clubbing-calculator", "Several children? Child income clubbing calculator"),
              ("divorce-separation-asset-income-checker", "Assets moved between separated or divorced spouses", "en"),
              ("disability-deduction-calculator", "Disability deduction for the child or the parent"),
              ("education-cost-planner", "Saving the money for the child’s education"),
              ("child-turns-18-checklist", "Child turning 18? What changes, by date", "en"),  # round-98
              ("minor-bank-account-rules", "Open a bank account for the child: who can run it", "en")],  # round-95 minor-bank-account-rules
        related=["minor-child-income-1500", "minor-child-with-disability", "own-disability-80u"],
        assume=f"Information, not advice. Tax year {C.TAX_YEAR}, one child at a time, everyone resident and under 60, amounts taxed at "
               "slab rates except the share gains. The child’s own tax is worked out in the new regime. Lottery and game winnings, "
               "taxed at a special rate, are not covered.",
        sections=[
            ("Whose income is it?", ui.table(["The child’s income", "Whose", "Rule"], [
                ["“on account of work done by such child”", "The child’s", "99(1)(c)(i)"],
                ["“from activities where his skill, talent, specialised knowledge or experience is applied”", "The child’s", "99(1)(c)(ii)"],
                ["Any income of a child with a “disability of the nature specified in section 154”", "The child’s", "99(1)(c)(iii)"],
                ["Interest, dividends, gains and other income", "A parent’s", "99(1)(c)"],
                ["Rent from a house a parent gave the child for no or low payment", "The parent who gave it", "25(a)"],
            ]) + "<p>The rule was section 64(1A) of the 1961 Act; it is now section 99(1)(c) of the Income-tax Act, 2025. “Child” includes a step-child "
               "and an adopted child.</p>"),
            ("Which parent", ui.steps([
                ("The marriage continues", "The parent whose total income, before adding the child’s, is greater. Living apart does not change this."),
                ("The marriage has ended", "The parent who maintains the child during the tax year, even if that parent earns less."),
                ("Added in an earlier year", "It stays with the same parent, unless the Assessing Officer decides otherwise after hearing the other parent."),
                ("Take off the exclusion", "Up to ₹1,500 for each child, in the old regime only.")])),
            ("Not settled in the Act’s words", ui.bullets([
                "<b>Interest on the child’s own earnings.</b> The fee for a role is the child’s. The interest it earns later in a deposit is not itself from work or "
                "skill, so this page adds it to the parent, the cautious reading.",
                "<b>Disability without a certificate.</b> The page applies the exception only with a medical authority’s certificate.",
                "<b>A house given to a child with a disability.</b> Section 25(a) has no disability exception, so the page shows the rent as the giver’s.",
                "<b>No parent living.</b> The rule speaks only of parents, not guardians, so the page leaves the income with the child."])),
            ("Questions", ui.faq([
                ("Does a child actor or player file a return?", "If the child’s own income is above the tax-free limit, yes. A parent or guardian files and "
                 "verifies it for the child. TDS cut on the child’s own fees is claimed there."),
                ("What if the income is a prize?", "A prize won by using a skill, such as in a music or chess contest, is commonly treated as the child’s own. A prize "
                 "won by luck is not from skill. Keep the contest’s rules and the award letter."),
                ("How is this different from the child income clubbing calculator?", "That one handles several children with totals. This one goes through one child’s "
                 "income line by line, with disability, separated parents and a house given by a parent."),
            ])),
        ],
        sources=[ACT, FA], verified=VERIFIED,
    )]
