"""Spouse's pay from a family business (round 74, English only): is it clubbed, and in whose hands? Script:
static/t/spouse-salary-check.js. Tests: tests/spouse_salary_check.json. Assets given to a spouse stay on
whose-income-is-it-clubbing-checker.

Read on 2026-12-27 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - section 99(1)(a)(i) (page 143): an individual's total income includes income arising to the spouse "by way of
    salary, commission, fees or any other form of remuneration, whether in cash or kind, from a concern in which such
    individual has a substantial interest but shall not include income solely attributable to the application of
    technical or professional knowledge, experience and technical or professional qualification of the spouse".
  - section 99(5)(a)(i) and (ii) (page 145): the income "shall be included in the hands of either of the spouse whose
    total income before such inclusion is greater"; "once included in the total income of either spouse, for a tax year,
    shall not be included in the income of the other spouse for any succeeding tax year, unless the Assessing Officer is
    so satisfied, after giving the other spouse an opportunity of being heard".
  - section 99(5)(a)(iii) (page 145): substantial interest: a company, "shares (not being shares entitled to a fixed
    rate of dividend whether with or without a further right to participate in profits) carrying not less than 20% of
    the voting power are, at any time during the tax year, owned beneficially by the individual or jointly with one or
    more of his relatives"; any other case, "such person is entitled, or such person and one or more of his relatives
    are jointly entitled, to at least 20% of the profits of such concern at any time during the tax year".
  - section 2(94) (page 19): "relative" "means the husband, wife, brother, sister or any lineal ascendant (maternal as
    well as paternal) or descendant of that individual".
  - section 36(2) (page 61): excessive or unreasonable payments to specified persons are not deductible.
  Finance Act, 2026 (egazette 271439), section 45: amends section 99(2) only.
Our readings, hedged on the page: a spouse with experience but no qualification fails the exception (the Act joins them
with "and"); pay partly for qualified work is split; no holding of one's own means no substantial interest; equal
incomes are put in the user's hands; the pay is clubbed after the standard deduction in the spouse's regime."""

import config as C

SLUG = "spouse-salary-from-family-business-checker"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025: section 99(1)(a)(i), spouse’s remuneration (Gazette page 143); section 99(5)(a), whose hands "
       "and substantial interest (page 145); section 2(94), relative (page 19); section 36(2), unreasonable payments "
       "(page 61)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026, section 45: amends section 99(2) only, not the rule on a spouse’s pay",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")

CSS = (".ssc .fld.sg{grid-template-columns:minmax(0,1fr)}"
       ".ssc .seg button{white-space:normal;height:auto;min-height:40px;padding:6px 8px;line-height:1.25}")


def tools(ui):
    fs, seg, fld = ui.fs, ui.seg, ui.fld
    reg = [("new", "New"), ("old", "Old")]
    form = ('<div class="ssc">'
            + fs("The business",
                 seg("kind", "What kind of business is it?", [("co", "A company"),
                                                             ("firm", "A firm, LLP, proprietorship or other concern")])
                 + fld("myshare", "Your own share, %", "Company: voting power of shares you own beneficially, not fixed-dividend "
                       "shares. Otherwise: your share of profits. Use the highest in the year", "40", dec=True)
                 + fld("rel", "Your relatives’ share, %", "Your spouse, brothers, sisters, parents, grandparents, children and "
                       "grandchildren, added up", "20", dec=True))
            + fs("Your spouse’s pay from it",
                 fld("pay", "Pay for the year", "Salary, commission, fees or other pay, in cash or kind", "6,00,000")
                 + seg("ptype", "How is it paid?", [("sal", "As salary"), ("fee", "As commission, fees or partner’s pay")],
                       "The standard deduction is taken off salary only")
                 + seg("skill", "Is it for work that uses your spouse’s technical or professional qualification?",
                       [("no", "No, or no such qualification"), ("exp", "Skill and experience, but no qualification"),
                        ("part", "Only part of it"), ("yes", "Yes, all of it")])
                 + fld("skamt", "Part of the pay for that qualified work", "Only if you picked “Only part of it”", "0"))
            + fs("Your two incomes, without this pay",
                 fld("me", "Your total income", "After the standard deduction and deductions", "20,00,000")
                 + seg("merg", "Your tax regime", reg, p="regime")
                 + fld("sp", "Your spouse’s other total income", "Leave out the pay above", "1,00,000")
                 + seg("sprg", "Your spouse’s tax regime", reg)
                 + seg("prev", "Was this pay clubbed in an earlier year?", [("none", "No"), ("me", "Yes, in my income"),
                                                                          ("sp", "Yes, in my spouse’s income")]))
            + ui.opt("Ages on 31 March 2027", fld("age", "Your age", "", "40", p="age") + fld("spage", "Your spouse’s age", "", "38"),
                     "Matters only in the old regime")
            + "</div>")
    return [dict(
        slug=SLUG,
        group="family", also=["business"], order=36, who=["biz"],
        name="Spouse’s salary from a family business: clubbing checker",
        blurb="You or your family hold 20% or more of a business that pays your spouse? See whether the pay is clubbed, in "
              "whose income, and what it does to the tax.",
        keywords=["salary to spouse", "salary to wife from own company", "clubbing of spouse salary", "substantial interest 20%",
                  "section 99(1)(a)(i)", "64(1)(ii)", "wife salary family business tax", "remuneration to spouse"],
        h1="Your spouse’s salary from the family business: is it taxed as yours?",
        title=f"Salary to spouse from family business: clubbing, FY {C.TAX_YEAR}",
        desc=f"Is your spouse’s salary from the family business taxed as yours in FY {C.TAX_YEAR}? Test the 20% interest and "
             "the qualification exception.",
        lede="Pay from a business in which you have a substantial interest can be added to the income of whichever of you "
             "earns more, unless it is earned by your spouse’s own professional qualification. Enter the holdings, the pay "
             "and both incomes.",
        form=form,
        script="t/spouse-salary-check.js",
        css=CSS,
        layout="stack",
        example={"kind": "co", "myshare": "40", "rel": "20", "pay": "600000", "ptype": "sal", "skill": "no", "me": "2000000",
                 "merg": "new", "sp": "100000", "sprg": "new", "prev": "none"},
        empty="Enter the holdings, your spouse’s pay and both incomes to see whose income it is.",
        out_title="Whose income is the pay?",
        next=[("whose-income-is-it-clubbing-checker", "Gave your spouse money or shares? Clubbing checker", "en"),
              ("couple-tax-split-optimiser", "Couple tax split optimiser: who should claim what", "en"),
              ("partner-remuneration-calculator", "Partners’ pay a firm can deduct", "en"),
              ("daughter-in-law-and-reinvested-gift-checker", "Gift put into a business or firm? The share that is yours", "en")],  # round-75 daughter-in-law-and-reinvested-gift-checker
        related=["avoid-clubbing-with-your-spouse", "partner-salary-and-interest-from-a-firm"],
        assume=f"Information, not advice. Tax year {C.TAX_YEAR}, both of you resident, incomes taxed at slab rates. Salary is "
               "clubbed after the standard deduction in your spouse’s regime; if another salary has already used it, pick "
               "“commission, fees”. Tax includes surcharge and cess.",
        sections=[
            ("The three tests", ui.steps([
                ("Substantial interest", "In a company, you alone or together with your relatives beneficially own shares with "
                 "at least 20% of the voting power, at any time in the year. In any other concern, you are entitled to at "
                 "least 20% of the profits, alone or with them (section 99(5)(a)(iii))."),
                ("The qualification exception", "Pay is left out only if it is solely attributable to your spouse’s technical "
                 "or professional knowledge, experience and qualification (section 99(1)(a)(i)). A qualified "
                 "doctor’s pay for treating patients at the family clinic is an example."),
                ("Whose hands", "The pay is added to the income of the spouse whose total income, before adding it, is greater. "
                 "Once added to one spouse’s income, it stays there in later years unless the assessing officer decides "
                 "otherwise after hearing the other spouse."),
            ])),
            ("Who counts as a relative", "<p>Your husband or wife, brother, sister, and anyone in your direct line: parents, "
             "grandparents, children, grandchildren (section 2(94)). In-laws, uncles, aunts and cousins do not count here.</p>"),
            ("What to keep", ui.bullets([
                "The degree, licence or registration, the appointment letter and proof of the work done.",
                "Proof that the pay is fair for the work. The business can lose the deduction for the part the assessing officer "
                "finds excessive or unreasonable (section 36(2)).",
                "The shareholding or profit-sharing at each change in the year, since the 20% test looks at any time in it.",
            ])),
            ("Questions", ui.faq([
                ("Can we avoid clubbing by holding under 20%?", "The test adds your relatives’ holdings to yours, your spouse’s "
                 "included, and one day at 20% in the year is enough."),
                ("My spouse has no degree but runs the business. Does the exception apply?", "The Act asks for knowledge, "
                 "experience and qualification together, so this page treats that pay as clubbed. What counts as a "
                 "qualification can be argued; ask a chartered accountant."),
                ("What if we both draw pay from it?", "Your own pay can be tested the same way from your spouse’s side. This page "
                 "tests your spouse’s pay only; include yours in your income."),
                ("Is my data sent anywhere?", "No. The working runs in your browser; Start again clears what you typed."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body.",
        sources=[ACT, FA],
        verified=VERIFIED,
    )]
