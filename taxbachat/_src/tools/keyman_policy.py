"""Keyman policy receipt tax checker (round 71, English only): a sum received under a keyman insurance policy by the
business, by an employee or director (often after the policy is assigned to them), or by anyone else. Shows the head
of income, that Schedule II gives no exemption, the 2% TDS the insurer may cut, and the extra tax at slab rates.
Script: static/t/keyman-policy.js (TB.calc[SLUG]). Tests: tests/keyman_policy.json.

Read on 2026-12-27 from the Gazette text of the Income-tax Act, 2025 (Gazette of India, 21 August 2025), local copy:
  - Schedule II, Note 1(c), page 502: "Keyman insurance policy" means a life insurance policy "(i) taken by a person
    on the life of another person; (ii) such person is or was the employee of the first-mentioned person or is or was
    connected in any manner with the business of the first-mentioned person; and (iii) includes such policy which has
    been assigned to a person at any time during the term of the policy, with or without any consideration".
  - Schedule II, Sl. No. 2, condition (c)(ii), page 499: "the following sums shall not be eligible for exclusion from
    total income: ... (ii) any sum received under a Keyman insurance policy" (old 10(10D)).
  - section 2(49)(p), page 14: "income" includes "any sum received under a Keyman insurance policy including the sum
    allocated by way of bonus on such policy".
  - section 26(2)(i), page 50: business income includes the same words (old 28(vi)).
  - section 16(f), page 37 and section 18(1)(c)(iii), page 41: "profits in lieu of salary" includes "any sum received
    under a Keyman insurance policy as defined in Schedule II (Note 1), including the sum allocated by way of bonus on
    such policy" (old 17(3)(iii)).
  - section 92(2)(d), page 138: other sources, "if such income is not chargeable to income-tax under the head 'Profits
    and gains of business or profession' or under the head 'Salaries'" (old 56(2)(iv)).
  - section 393(1) Table, Sl. No. 8(i), page 402: 2% on the income comprised in a life insurance policy sum, other
    than an amount not includible under Schedule II Sl. No. 2; threshold Rs 1,00,000 (old 194DA).
No mention of a keyman policy found in the Finance Act, 2026 text or the Income-tax Rules, 2026.
Not sourced, so hedged on the page: whether premiums you paid can be set against the sum; how a death payout to the
family under an assigned policy is treated; the value taxed when the policy is assigned (a perquisite); the exact
"income comprised" the insurer uses for TDS."""
import config as C

VERIFIED = "2026-12-27"
SLUG = "keyman-policy-receipt-tax-checker"
ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): Schedule II, Note 1(c), the meaning of a keyman "
       "insurance policy (page 502), and Sl. No. 2, condition (c)(ii), no exemption for it (page 499); section "
       "26(2)(i), business income (page 50); section 18(1)(c)(iii), profits in lieu of salary (page 41); section "
       "92(2)(d), other sources (page 138); section 393(1), Sl. No. 8(i), 2% TDS (page 402)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")


def tools(ui):
    fld, seg, sel = ui.fld, ui.seg, ui.sel
    form = (
        ui.fs("The policy",
              seg("taker", "Who took the policy", [("biz", "An employer or a business, on the life of someone working for it"),
                                                   ("self", "I took it on my own or my family's life")],
                  "A keyman policy is one a business takes on the life of an employee, director or partner, or anyone "
                  "connected with the business. It stays one after it is assigned to someone else.")
              + sel("who", "Who received the money", [("emp", "The employee or director, or a former one (often after assignment)"),
                                                      ("biz", "The business that took the policy (I run it as a proprietor)"),
                                                      ("oth", "Someone else it was assigned or sold to")], pick="emp")
              + sel("event", "What was paid", [("mat", "Maturity, with bonus"), ("sur", "Surrender before maturity"),
                                               ("dth", "Death of the insured person")], pick="mat"))
        + ui.fs("The money",
                fld("pay", "Amount received", "₹ from the insurer, with any bonus", "25,00,000")
                + fld("paid", "Premiums paid on the policy", "₹ in total over the years, by whoever paid them. Used for the TDS estimate.", "15,00,000"))
        + ui.fs("Your tax",
                seg("regime", "Tax regime", [("new", "New"), ("old", "Old")], p="regime")
                + fld("inc", "Your other taxable income this year", "Salary, business profit, interest and so on, after deductions", "18,00,000"))
    )
    t = dict(
        slug=SLUG, group="money", also=["salary", "business"], order=49,
        name="Keyman policy receipt tax checker",
        title="Keyman insurance policy payout: which head, and the tax",
        blurb="Got money from a keyman policy, as the business, an employee or an assignee? See the head of income, "
              "why it is not exempt, the TDS and the extra tax.",
        keywords=["keyman insurance policy", "keyman policy taxable", "keyman policy assigned to employee", "10(10D) keyman",
                  "28(vi)", "17(3)(iii)", "56(2)(iv)", "profits in lieu of salary", "director insurance policy", "194DA"],
        h1="Keyman policy receipt tax checker",
        lede="A sum from a keyman insurance policy is never exempt as life insurance money. Who receives it decides "
             "the head: business income, salary, or other income. Enter who took the policy, who got the money and "
             "how much. See the head, the TDS the insurer may cut and the extra tax.",
        desc=f"FY {C.TAX_YEAR}: keyman insurance payout to a business, director or assignee? See the head of income, "
             "the 2% TDS and the extra tax.",
        form=form, script="t/keyman-policy.js",
        who=["salaried", "biz"],
        example={"taker": "biz", "who": "emp", "event": "mat", "pay": "2500000", "paid": "1500000", "regime": "new", "inc": "1800000"},
        empty="Enter who took the policy, who received the money and the amount to see the head and the tax.",
        out_title="Your keyman policy payout",
        assume="A life insurance policy taken by an employer or business on the life of an employee, director, partner "
               "or someone connected with the business, including one assigned to someone else later. The whole sum "
               "received, with bonus, is treated as income; premiums are not set off. The extra tax is for the tax year "
               "in the header, at slab rates with cess, added to the other taxable income you enter. A firm or company "
               "adds the sum to its profits at its own rate, which is not worked out here.",
        small="Information, not advice. For an assignment, a death payout to the family, or premiums the business "
              "claimed, talk to a chartered accountant.",
        sections=[
            ("The rule", ui.bullets([
                "A keyman policy is a life insurance policy one person takes on the life of another who is or was its "
                "employee, or is or was connected with its business. It stays a keyman policy after it is assigned to "
                "anyone, with or without payment (Schedule II, Note 1(c) of the Income-tax Act, 2025).",
                "Life insurance money is usually exempt under Schedule II, Sl. No. 2 (old 10(10D)), but a sum under a "
                "keyman policy is expressly left out of that exemption.",
                "The business that took the policy: the sum, with bonus, is business income (section 26(2)(i)).",
                "An employee or director, or a former one: it is profits in lieu of salary, taxed under Salaries "
                "(section 18(1)(c)(iii)).",
                "Anyone else: income from other sources (section 92(2)(d), old 56(2)(iv)).",
                "The insurer may cut 2% TDS on the income part when the payout is above ₹1 lakh (section 393(1), "
                "Sl. No. 8(i), old 194DA).",
            ])),
            ("A worked example", "<p>A company takes a policy on its director's life and later assigns it to her. At "
             "maturity she receives ₹25 lakh with bonus; ₹15 lakh of premiums had been paid. The ₹25 lakh is salary "
             "income in her hands. Payout less premiums is ₹10 lakh. The insurer may cut 2% of that, ₹20,000, as TDS. Her extra tax is the tax "
             "on her other income plus ₹25 lakh, less the tax on her other income alone, at slab rates with cess.</p>"),
            ("Questions", ui.faq([
                ("Can I take off the premiums I paid?",
                 "The Act taxes the sum received, with bonus. Whether premiums you paid after the assignment can be set "
                 "off is not confirmed on this page; this page taxes the whole sum. Ask a chartered accountant."),
                ("What about a death payout to the family?",
                 "Paid to the business on the death of the key person, it is business income. Where the policy was "
                 "assigned and the family receives the money, how it is treated is not confirmed here. Check with a "
                 "chartered accountant."),
                ("Is the assignment itself taxed?",
                 "When an employer assigns a policy to an employee, the value of what is handed over may be taxed as a "
                 "perquisite. This page does not work that out."),
                ("Is my data sent anywhere?", "No. What you type stays in your browser; nothing is uploaded."),
            ])),
        ],
        next=[("life-insurance-maturity-tax-calculator", "Your own life insurance payout: is it exempt?"),
              ("income-heads-finder", "Which head is each of your incomes under?"),
              ("tds-rate-finder", "TDS rates and limits"),
              ("joining-and-exit-payment-head-checker", "Joining bonus, non-compete or exit payment: is it salary?", "en")],  # round-73 joining-and-exit-payment-head-checker
        sources=[ACT], verified=VERIFIED,
    )
    return [t]
