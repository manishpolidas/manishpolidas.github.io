"""Before you buy a life insurance policy (round 76, English only): would the maturity money be tax-free, the smallest sum
assured and the largest premium that keep it so, and the room left under the total premium limit. Pre-purchase only: a
payout already received is life-insurance-maturity-tax-calculator, and the deduction for premiums is
life-premium-80c-cap-checker. Script: static/t/policy-before-buy.js. Tests: tests/policy_before_buy.json. CSS prefix: pb-.

Read on 27 December 2026 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - Schedule II, Table Sl. No. 2 (pages 498 to 499), row 5, issued "On or after the 1st April, 2023": "premium to sum assured
    ratio is <= 15% for special policy; and <= 10% for other policies", and "aggregate of premium for all such policies (in
    any of the tax years during the term of all of such policies)" <= Rs 2,50,000 for ULIPs and <= Rs 5,00,000 for others.
    Clause (b): the totals do not apply to a policy "issued on or after the 1st April, 2025, by the international Financial
    Services Centre Insurance Office". "except where such sum is received on the death of a person".
  - Note 1(d) and (e) (page 503): the ratio is "the highest percentage of annual premium payable to the actual capital sum
    assured, during the term of the policy"; the special policy.
  - Section 92(2)(l) (page 139) and rule 59 of the Income-tax Rules, 2026: the sum less premiums not claimed as a deduction.
    Section 67(5) (page 105) and rule 49: a ULIP that is not exempt is a capital gain.
  Finance Act 2026 (egazette 271439): no change to Schedule II, Sl. No. 2 found.
Not settled by the text, so hedged on the page: which policy loses the exemption when the total goes over; whether ULIPs of
rows 4 and 5 are added together (we add them); whose policies "all such policies" means."""

SLUG = "policy-exemption-before-you-buy"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025: Schedule II, Table Sl. No. 2, and Note 1, money from a life insurance policy (Gazette pages 498 to "
       "499 and 502 to 503); section 92(2)(l), the taxable part (page 139); section 67(5), ULIPs (page 105)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026: rule 49, gains on a ULIP that is not exempt, and rule 59, the taxable part of other policies "
         "(e-filing portal)", "https://www.incometax.gov.in/")

CSS = ".pb-l{margin:6px 0 0;padding-inline-start:20px}.pb-l li{margin:4px 0}"


def tools(ui):
    fs, seg, fld, sel, chk = ui.fs, ui.seg, ui.fld, ui.sel, ui.chk
    kinds = [("trad", "Traditional (endowment, money-back, guaranteed)"), ("ulip", "ULIP")]
    row = (sel("exk_{i}", "Type", kinds, pick="trad")
           + ui.date("exd_{i}", "Issue date", "On the policy schedule")
           + fld("exp_{i}", "Yearly premium", "Leave out a policy whose premiums will be over before the new one starts", "2,00,000")
           + fld("exs_{i}", "Sum assured", "The lowest cover at any time", "20,00,000")
           + sel("exh_{i}", "Insured person has a certified disability or listed illness?", [("no", "No"), ("yes", "Yes")], pick="no"))
    form = (fs("The policy you are offered",
               sel("kind", "Type of policy", kinds, pick="trad")
               + fld("prem", "Yearly premium", "The highest in any year. For a single premium, the whole amount", "1,00,000")
               + fld("sum", "Sum assured", "The lowest cover at any time, without bonus", "10,00,000")
               + seg("health", "Does the insured person have a certified disability or a listed illness?", [("no", "No"), ("yes", "Yes")])
               + chk("ifsc", "Issued by an insurance office in GIFT City (IFSC)", "Most policies sold in India are not"))
            + ui.rep("ex", "Policies you already hold", row, label="Policy", add="Add another policy", most=15, least=1,
                     note="Leave this blank if you have none.")
            + ui.opt("What it could cost if it fails",
                     fld("mat", "Maturity amount in the quote", "All benefits, on survival", "20,00,000")
                     + fld("yrs", "Number of years you pay", "1 for a single premium", "10")
                     + fld("claimed", "Premiums you will claim as a deduction", "Total over the years, old regime. 0 if none", "0")
                     + fld("inc", "Your other yearly income", "Taxed at slab rates, after deductions", "12,00,000")
                     + fld("age", "Your age", "", "40", p="age")
                     + seg("reg", "Tax regime", [("new", "New"), ("old", "Old")], p="regime")))
    return [dict(
        slug=SLUG,
        group="family", also=["invest", "tax"], order=34,
        name="Life insurance tax check before you buy",
        title="Before you buy life insurance: will the maturity be tax-free?",
        blurb="Offered an endowment, guaranteed plan or ULIP? Check the quote: the cover it needs and the premium that keeps maturity tax-free.",
        keywords=["10(10d) check before buying", "guaranteed plan tax free", "5 lakh premium limit", "ulip 2.5 lakh limit",
                  "endowment maturity tax", "10 times sum assured", "single premium policy tax", "gift city insurance", "high premium policy"],
        h1="Will this life insurance policy be tax-free on maturity?",
        desc="Check a life insurance quote before you buy: the sum assured it needs, the largest tax-free premium, and the room "
             "left under the ₹5 lakh or ₹2.5 lakh limit.",
        lede="“Tax-free returns” depends on the premium, the cover and the policies you already hold. Enter the quote to see "
             "whether the maturity money would be tax-free, and what to ask for if not. Nothing leaves your browser.",
        form=form, script="t/policy-before-buy.js", css=CSS, layout="stack",
        example={"kind": "trad", "prem": "300000", "sum": "2500000", "health": "no", "exk_1": "trad", "exd_1": "2024-06-10",
                 "exp_1": "250000", "exs_1": "3000000", "exh_1": "no", "mat": "5000000", "yrs": "10", "claimed": "0", "inc": "1500000", "age": "40"},
        empty="Enter the yearly premium and sum assured from the quote.",
        out_title="The quote, tested",
        next=[("life-premium-80c-cap-checker", "How much of the premium can I deduct?", "en"),
              ("insurance-surrender-or-continue-calculator", "Thinking of stopping a policy? Compare the choices", "en"),  # round-86 insurance-surrender-or-continue-calculator
              ("life-insurance-cover-calculator", "How much cover does my family need?"),
              ("life-insurance-maturity-tax-calculator", "Already got a payout? Check its tax")],
        related=["life-insurance-maturity", "ulip-maturity"],
        assume="Information, not advice. A new policy issued now to an individual. Policies taken by an employer or business on "
               "someone else’s life, pension plans and surrender before maturity are left out.",
        sections=[
            ("The two tests for a new policy", ui.table(["Test", "Traditional policy", "ULIP"], [
                ["Yearly premium against the sum assured", "Up to 10%, or 15% for a disability or listed illness", "The same"],
                ["Yearly premium on all such policies together", "Up to ₹5 lakh, for policies issued from 1 April 2023",
                 "Up to ₹2.5 lakh, for ULIPs issued from 1 February 2021"],
            ]) + "<p>Both must hold in every year of the policy. The tests are in Schedule II, Table Sl. No. 2 of the Act (old "
                 "section 10(10D)). A payout on death is tax-free without them.</p>"),
            ("How to use the answer", ui.steps([
                ("Look at the cover first", "At 10%, the sum assured must be at least ten times the yearly premium. Many single premium "
                 "plans offer far less."),
                ("Add what you hold", "Only policies of the same kind issued from the dates above use up the limit."),
                ("Change the quote, not the story", "Ask for more cover or a smaller premium before you pay. It is hard to fix later."),
            ])),
            ("Policies you already hold", "<p>Each one is checked by its own issue date: up to 20% of the sum assured from 1 April 2003 to 31 March 2012, and up to 10% after that, or 15% for a disability or listed illness from 1 April 2013. The Act’s table starts at 1 April 2003, so older policies are shown without this test.</p>"),
            ("If it fails", "<p>For a traditional policy, the maturity money less the premiums you never claimed as a deduction is "
             "added to your income (section 92(2)(l) and rule 59). For a ULIP, the gain is a capital gain (section 67(5) and rule 49).</p>"
             "<p>It may still suit you. Compare what is left after tax.</p>"),
            ("Questions", ui.faq([
                ("Can I buy two smaller policies instead?", "It does not help with the total limit, which adds up all such policies."),
                ("Do my husband’s or wife’s policies count in my total?", "The Act’s table says “all such policies” and does not say whose. "
                 "This page is for the policies you hold and pay for. Ask the insurer or a tax adviser if you pay for each other’s."),
                ("Which policy is taxed if I go over?", "The table does not say. It lets the tax board issue guidelines, so check for a "
                 "current one before you rely on keeping one policy tax-free."),
                ("What if the insured person falls ill later?", "The Act does not spell out whether the 15% limit then applies. Plan on 10%."),
                ("Is anything I type sent anywhere?", "No. It runs in your browser. Start again clears what you typed."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department, IRDAI or any insurer.",
        sources=[ACT, RULES], verified=VERIFIED,
    )]
