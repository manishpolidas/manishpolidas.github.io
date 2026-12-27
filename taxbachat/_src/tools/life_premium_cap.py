"""Life insurance premium 80C checker (round 75, English only): how much of each life insurance premium counts, by whose
life is insured, the issue date and the insured person's health. Script: static/t/life-prem-cap.js. Tests:
tests/life_premium_cap.json. CSS prefix: lp-. The shared limit is TB.tax.L.c80; the tax saved is from TB.care.save.

Read on 27 December 2026 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - Section 123 (page 159): "the whole of the amount paid or deposited in the tax year", within the shared limit.
  - Schedule XV, paragraph 1(a) (page 561): premium "on life of such individual, spouse of the individual and any child
    of the individual"; for an HUF, "any member".
  - Paragraph 2(1) (page 563): "(a) as is up to 20% of the actual capital sum assured, in respect of a policy issued on
    or before the 31st March, 2012; (b) as is up to 10% ... issued on or after the 1st April, 2012; (c) as is up to 15%
    ... if the policy is issued on or after the 1st April, 2013 and where such policy covers the life of" a person with
    a disability or severe disability "as referred to in section 154" or with an illness "specified in the rules made
    under section 128". A deferred annuity contract is outside the cap.
  - Paragraph 2(2) (pages 563 to 564): "actual capital sum assured" is "the minimum amount assured under the policy on
    happening of the insured event at any time during the term", without premiums to be returned or bonus.
  - Paragraph 4, Table Sl. No. 1 (page 565): deductions come back as income where the policy ends within two years.
  - Section 2(25): "child" includes a step-child and an adopted child. Section 202(2)(a)(xii) (page 227): new regime.
  Finance Act 2026 (egazette 271439) does not amend section 123 or Schedule XV.
Not settled by the text, so hedged on the page: a disability or illness that began after the policy was issued. HUFs and
deferred annuities are left out."""

SLUG = "life-premium-80c-cap-checker"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025 (Gazette of India, Extraordinary, Part II, Section 1): section 123 (Gazette page 159) and "
       "Schedule XV, paragraphs 1(a), 2 and 4, life insurance premiums (pages 561 to 565) (e-Gazette)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
EFILE = ("Deductions for salaried individuals (e-filing portal)",
         "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-1")

CSS = ".lp-l{margin:6px 0 0;padding-inline-start:20px}.lp-l li{margin:4px 0}"

WHO = [("me", "Me"), ("sp", "My husband or wife"), ("ch", "My child, of any age"), ("par", "My parent"),
       ("oth", "Someone else")]
HEALTH = [("no", "Neither of these"), ("dis", "Has a certified disability"), ("ill", "Has an illness listed for 80DDB")]


def tools(ui):
    fs, fld, sel = ui.fs, ui.fld, ui.sel
    row = (sel("who_{i}", "Whose life is insured", WHO, pick="me")
           + ui.date("date_{i}", "Policy issue date", "On the policy schedule")
           + fld("sum_{i}", "Sum assured", "The lowest cover at any time, without bonus", "10,00,000")
           + fld("prem_{i}", "Premium you pay this tax year", "All instalments together", "60,000")
           + sel("health_{i}", "The insured person's health", HEALTH, "Now section 154 for a disability and section 128 for an illness",
                 pick="no"))
    form = (ui.rep("pol", "Your life insurance policies", row, label="Policy", add="Add another policy", most=12, least=1)
            + fs("You, to work out the tax saved",
                 fld("other", "Your other 80C items this year", "PF, PPF, ELSS, tuition, home loan principal", "90,000")
                 + fld("inc", "Your income taxed at slab rates, old regime", "After other deductions, before this one", "12,00,000")
                 + fld("age", "Your age on 31 March 2027", "", "40", p="age")))
    return [dict(
        slug=SLUG,
        group="family", also=["tax"], order=33,
        name="Life insurance premium 80C checker",
        title=f"Life insurance premium 80C checker: 10% cap, FY {ui.TAX_YEAR}",
        blurb="How much of each life insurance premium counts: the 20%, 10% or 15% cap by issue date and health, and the part you lose.",
        keywords=["80c life insurance", "10% of sum assured", "15% sum assured disability", "20% sum assured", "schedule xv",
                  "section 123", "lic premium deduction", "premium for child", "single premium 80c"],
        h1="Life insurance premium 80C checker",
        desc=f"Life insurance premium 80C checker for FY {ui.TAX_YEAR}: the 20%, 10% or 15% sum assured cap by "
             "issue date, disability or illness.",
        lede="A life insurance premium counts only up to a share of the sum assured. Enter each policy to see your cap, the "
             "premium you can deduct and the part you lose. Nothing leaves your browser.",
        form=form, script="t/life-prem-cap.js", scripts=["t/care-common.js"], css=CSS, layout="stack",
        example={"who_1": "me", "date_1": "2019-06-10", "sum_1": "500000", "prem_1": "60000", "health_1": "no",
                 "who_2": "ch", "date_2": "2021-08-01", "sum_2": "200000", "prem_2": "28000", "health_2": "dis",
                 "other": "60000", "inc": "1200000", "age": "42"},
        empty="Enter each policy's issue date, sum assured and premium.",
        out_title="Your life insurance premiums",
        next=[("school-fees-80c-checker", "Children's tuition fees: what each parent can claim", "en"),
              ("life-insurance-maturity-tax-calculator", "Will the payout be taxed?"),
              ("policy-exemption-before-you-buy", "Buying a new policy? Check it before you pay", "en"),  # round-76 policy-exemption-before-you-buy
              ("insurance-surrender-or-continue-calculator", "Thinking of stopping a policy? Compare the choices", "en"),  # round-86 insurance-surrender-or-continue-calculator
              ("disabled-dependant-policy-checker", "A policy for a disabled dependant's future care", "en"),
              ("old-vs-new", "Old regime or new?")],
        related=["life-insurance-premium", "section-80c", "life-insurance-maturity", "choose-the-cheaper-regime"],
        assume=f"Tax year {ui.TAX_YEAR}, old regime, an individual paying from their own income. HUFs, deferred annuities and "
               "pension plans are left out.",
        sections=[
            ("Which cap applies", ui.table(["Policy issued", "Insured person", "Premium counts up to"], [
                ["On or before 31 March 2012", "Anyone on the list", "20% of the sum assured"],
                ["On or after 1 April 2012", "Anyone on the list", "10% of the sum assured"],
                ["On or after 1 April 2013", "A person with a disability or a listed illness", "15% of the sum assured"],
            ]) + "<p>These are the caps in Schedule XV, paragraph 2. The list is you, your spouse and any child of yours. A step-child or "
                 "adopted child counts, and a child need not depend on you.</p>"),
            ("How it is worked out", ui.steps([
                ("Whose life", "A policy on a parent, brother or sister gives nothing here."),
                ("The cap", "The percentage above, of the lowest sum assured during the policy. Bonuses do not count."),
                ("The shared limit", "What passes the cap goes into the ₹1.5 lakh limit of section 123, with your PF, PPF, tuition "
                 "fees and other 80C items."),
            ])),
            ("Worth knowing", ui.bullets([
                "The part over the cap is lost. It does not carry to a later year.",
                "A single premium is tested the same way, against the sum assured, in the year you pay it.",
                "If the policy ends in its first two years, the deductions you took can be added back to your income.",
                "A certified disability may also give a separate deduction. See the "
                + ui.tool("disability-deduction-calculator", "disability deduction calculator") + ".",
            ])),
            ("Questions", ui.faq([
                ("Can I claim the premium for my married daughter?", "Yes. The Act says any child, without an age or dependence test, as "
                 "long as you pay the premium."),
                ("Can I claim my parents' life insurance?", "No. Parents are on the health insurance list, not this one."),
                ("Does it work in the new regime?", "No. The new regime does not give this deduction."),
                ("Is anything I type saved?", "Only in this browser, so the page remembers your figures. Start again clears them."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body.",
        sources=[ACT, EFILE], verified=VERIFIED,
    )]
