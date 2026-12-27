"""Health deduction proof checker (round 74, English only): each premium, medical bill and check-up tested against
section 126 of the Income-tax Act, 2025 (old 80D): payment mode, whose health, the check-up limit, a senior with no
health insurance, and a lump-sum premium split over tax years. Script: static/t/health-proof.js. Tests:
tests/health_proof.json. CSS prefix: hd-. Limits come from TB.tax.L (static/tax.js), the tax saved from TB.care.save.

Read on 27 December 2026 in the Gazette text (egazette 265620), section 126 (pages 161 to 162):
  - (2)(a) to (d): premiums, Central Government Health Scheme contributions and check-ups for "the assessee or his
    family"; premiums and check-ups for "the parent or parents"; medical expenditure for each group.
  - (3): check-ups "shall be allowed up to ₹ 5000 in aggregate"; (4): each group's aggregate "shall not exceed ₹ 50000".
  - (7): medical expenditure on a senior citizen is allowed "if no amount has been paid to effect or to keep in force
    the health insurance of such person".
  - (8)(a): the higher limit where the insured "is a senior citizen"; (8)(b): a sum "paid in lump sum in the tax year
    for more than a year, a deduction shall be allowed for each of the relevant tax year equal to the appropriate
    fraction"; (10)(a): one over "the total number of relevant tax years"; (10)(c): "the tax year beginning with the tax
    year in which such lump sum amount is paid and the subsequent tax year or years during which the health insurance
    remains in force".
  - (9): "including cash" for check-ups, "other than cash in all other cases"; (10)(b): "family" means the spouse and
    dependant children.
  Section 2(100) (page 20), senior citizen. Section 202(2)(a)(xii) (page 227): the new regime leaves Chapter VIII out.
  Finance Act 2026 (egazette 271439) does not amend section 126.
Not settled by the text, so hedged on the page: a policy starting after 1 April is split over one more tax year than its
policy years (the literal reading of (10)(c); an insurer's certificate may differ); a senior's CGHS contribution kept to
the lower limit; medical bills of a person under 60 shown as not allowed, as under the old 80D. HUFs left out."""

SLUG = "health-deduction-proof-checker"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025 (Gazette of India, Extraordinary, Part II, Section 1): section 126, health insurance, check-ups "
       "and medical bills (Gazette pages 161 to 162); section 2(100), senior citizen (page 20) (e-Gazette)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
EFILE = ("Deductions for salaried individuals (e-filing portal)",
         "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-1")

CSS = ".hd-l{margin:6px 0 0;padding-inline-start:20px}.hd-l li{margin:4px 0}"

KINDS = [("prem", "Health insurance premium"), ("med", "Medical bills (treatment, medicines, tests)"),
         ("chk", "Preventive health check-up"), ("cghs", "CGHS or another notified scheme")]
WHO = [("me", "Me"), ("sp", "My spouse"), ("ch", "My dependent child"), ("fam", "Me, my spouse and children, one policy"),
       ("fa", "My father"), ("mo", "My mother"), ("par", "Both my parents, one policy"),
       ("ch2", "My child who does not depend on me"), ("oth", "Someone else, such as a parent-in-law, brother or sister")]


def tools(ui):
    fs, fld, sel, chk = ui.fs, ui.fld, ui.sel, ui.chk
    row = (sel("kind_{i}", "What it is for", KINDS, pick="prem")
           + sel("who_{i}", "For whom", WHO, pick="me")
           + fld("amt_{i}", "Amount you pay", "In this tax year", "20,000")
           + sel("mode_{i}", "How you pay", [("bank", "Card, UPI, bank transfer or cheque"), ("cash", "Cash")], pick="bank")
           + fld("age_{i}", "Person's age on 31 March 2027", "The oldest person, if one policy covers several", "45")
           + sel("yrs_{i}", "Years the premium covers", [(str(n), f"{n} year" + ("s" if n > 1 else "")) for n in range(1, 6)],
                 "Premiums only", pick="1")
           + sel("start_{i}", "When the cover starts", [("", "Choose, if over one year"), ("apr", "On 1 April"),
                                                        ("mid", "After 1 April")], "Only for more than one year", pick="")
           + chk("ins_{i}", "Someone pays for a health policy for this person", "For medical bills only"))
    form = (ui.rep("pay", "What you have paid or plan to pay", row, label="Payment", add="Add another payment", most=20, least=1)
            + fs("You, to work out the tax saved",
                 fld("inc", "Your income taxed at slab rates, old regime", "After other deductions, before this one", "10,00,000")
                 + fld("age", "Your age on 31 March 2027", "", "40", p="age")))
    return [dict(
        slug=SLUG,
        group="family", also=["tax"], order=31,
        name="Health deduction proof checker",
        title=f"Health deduction proof checker: 80D payments, FY {ui.TAX_YEAR}",
        blurb="Test each premium, medical bill and check-up: payment mode, age, insurance and years covered. See what counts "
              "and why the rest does not.",
        keywords=["80d proof", "80d cash payment", "multi year premium 80d", "section 126", "preventive check-up cash",
                  "senior citizen medical bills 80d", "health insurance receipt", "mediclaim", "cghs deduction"],
        h1="Health deduction proof checker",
        desc=f"Health deduction proof checker for FY {ui.TAX_YEAR}: test each premium, medical bill and check-up under section "
             "126 (old 80D), with the reason when one fails.",
        lede="About to pay or claim a health cost? Enter each payment. See how much counts this year, how much belongs to later "
             "years, and what fails and why. Nothing leaves your browser.",
        form=form, script="t/health-proof.js", scripts=["t/care-common.js"], css=CSS, layout="stack",
        example={"kind_1": "prem", "who_1": "fam", "amt_1": "60000", "mode_1": "bank", "age_1": "38", "yrs_1": "3", "start_1": "mid",
                 "kind_2": "chk", "who_2": "me", "amt_2": "6000", "mode_2": "cash", "age_2": "38", "yrs_2": "1",
                 "kind_3": "med", "who_3": "fa", "amt_3": "40000", "mode_3": "bank", "age_3": "70", "yrs_3": "1",
                 "kind_4": "med", "who_4": "mo", "amt_4": "15000", "mode_4": "cash", "age_4": "66", "yrs_4": "1",
                 "inc": "1000000", "age": "38"},
        empty="Enter each premium, medical bill or check-up.",
        out_title="Your health payments",
        next=[("serious-illness-prescription-checker", "Cancer, kidney failure or another listed illness? Check the prescription", "en"),
              ("health-insurance-80d-calculator", "Just the totals: health insurance 80D calculator"),
              ("old-vs-new", "Old regime or new?"),
              ("medical-bill-from-employer-checker", "Did your employer pay the bill?", "en"),
              ("health-claim-shortfall-calculator", "Insurance paid less than the bill? See why", "en"),  # round-86 health-claim-shortfall-calculator
              ("life-premium-80c-cap-checker", "Life insurance too? How much of the premium counts", "en")],  # round-75 life-premium-80c-cap-checker,
        related=["health-insurance-80d", "parents-health-insurance-80d", "preventive-health-check-up",
                 "medical-bills-of-an-uninsured-senior"],
        assume=f"Tax year {ui.TAX_YEAR}, old regime, an individual paying from their own income. HUFs are left out. The policy "
               "is taken as one approved for this deduction, and its cover as starting in the year you pay.",
        sections=[
            ("The tests each payment goes through", ui.steps([
                ("Whose health", "You, your spouse, your dependent children, and your own parents, who need not depend on you. "
                 "Parents-in-law, brothers and sisters do not count (section 126(2) and (10)(b))."),
                ("How you paid", "Cash works only for a preventive check-up. Premiums and medical bills need any other mode, such "
                 "as card, UPI, bank transfer or cheque (section 126(9))."),
                ("Check-ups", "₹5,000 a year for everyone together. It sits inside the limits below, not on top (section 126(3))."),
                ("Medical bills", "For a senior citizen, only if nobody paid for health insurance for that person (section 126(7))."),
                ("The limits", "₹25,000 for you and your family and ₹25,000 for your parents. Each becomes ₹50,000 for a senior "
                 "citizen's premium or medical bills, and neither group can pass ₹50,000."),
                ("Premiums for several years", "Divided equally over the tax years in which the cover runs, starting with the year "
                 "you pay (section 126(8)(b)). Claim one part each year."),
            ])),
            ("Why a three-year policy can mean four parts", "<p>The Act counts tax years, not policy years. A three-year policy bought in "
             "August 2026 ends in August 2029, so it is in force in four tax years: 2026-27, 2027-28, 2028-29 and 2029-30. A "
             "₹60,000 premium then gives ₹15,000 a year, not ₹20,000. If it starts on 1 April it covers three tax years, and "
             "gives ₹20,000 a year.</p><p>This is our reading of the words of section 126(10). We have not found official guidance "
             "on it, so compare it with your insurer's certificate.</p>"),
            ("Before you pay", ui.bullets([
                "Do not pay a premium or a hospital bill in cash.",
                "Pay from your own account if you are the one claiming.",
                "Ask the lab to write “preventive health check-up” on the bill.",
                "Before paying a senior parent's bills with this deduction in mind, check that no policy covers them, even one "
                "another child pays for.",
            ])),
            ("Questions", ui.faq([
                ("Can I claim a cash hospital bill for my parents?", "No. Section 126(9) allows cash only for a preventive check-up."),
                ("My mother has a small policy. Can I claim her bills too?", "No. If any amount was paid for her health insurance, "
                 "only the premium counts."),
                ("Does it work in the new regime?", "No. The new regime does not give this deduction."),
                ("Is anything I type saved?", "Only in this browser, so the page remembers your figures. Start again clears them."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body.",
        sources=[ACT, EFILE], verified=VERIFIED,
    )]
