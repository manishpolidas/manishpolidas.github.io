"""Life insurance payout tax check: is a maturity, surrender or death payout exempt, the income part, TDS and the slab tax.
Script: static/t/ins-maturity.js. See _src/TOOLS.md."""

VERIFIED = "2026-12-23"

ACT = ("Income-tax Act, 2025, Schedule II (Sl. No. 2) and Note 1, sums under a life insurance or unit linked policy, "
       "and section 393(1), Sl. No. 8(i), 2% TDS on the income in a policy payout",
       "https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf")

# round-88: read in the local copy of the Rules as first notified on 20 March 2026
RULES = ("Income-tax Rules, 2026: rule 49, gains on a ULIP that is not exempt, and rule 59, income from other policies (e-filing portal)",
         "https://www.incometax.gov.in/")


def tools(ui):
    fld, seg, sel, chk, fs, datef = ui.fld, ui.seg, ui.sel, ui.chk, ui.fs, ui.date
    form = (
        fs("The payout",
           sel("pay_kind", "What you received", [("mat", "Maturity payout"), ("sur", "Surrender payout (before maturity)"),
                                                 ("dth", "Death benefit")], pick="mat")
           + fld("pay", "Payout amount", "₹ received from the insurer", "8,50,000")
           + fld("paid", "Total premiums paid on this policy", "₹ over the years, excluding GST", "7,00,000")
           + fld("used", "Premiums that no longer count", "Already counted against a payout in an earlier tax year. For a traditional policy, also any claimed "
                 "as a deduction (section 123, old 80C). Count each rupee once. Blank if none", "0"))
        + fs("The policy",
             seg("ptype", "Type of policy", [("trad", "Traditional (endowment, money-back)"), ("ulip", "ULIP")])
             + datef("issue", "Date the policy was issued", "From the policy schedule")
             + fld("prem", "Yearly premium on this policy", "₹ a year", "1,00,000")
             + fld("sa", "Sum assured", "₹ the cover on death", "10,00,000")
             + chk("dis", "Disability or specified illness", "Tick if the insured person is disabled or has a specified illness (15% limit)")
             + fld("oth", "Yearly premium on your other policies of the same kind issued in the same window",
                   "Traditional policies issued from 1 April 2023, or ULIPs from 1 February 2021. 0 if none.", "0"))
        + fs("Your tax",
             seg("regime", "Tax regime", [("new", "New"), ("old", "Old")], p="regime")
             + fld("inc", "Your other taxable income this year", "Salary, rent, interest and so on, after deductions. Used for the slab tax estimate.", "12,00,000"))
    )
    srcs = [ACT, RULES]
    return [dict(
        slug="life-insurance-maturity-tax-calculator",
        group="money", also=["filing"], order=48,
        name="Is my life insurance payout taxable?",
        blurb="Check a maturity, surrender or death payout against the premium limits, see the income part, the likely 2% TDS and the extra tax at your slab.",
        keywords=["life insurance maturity", "lic maturity tax", "ulip maturity tax", "10(10d)", "endowment policy", "5 lakh premium",
                  "2.5 lakh ulip", "194da", "393", "surrender value", "death benefit", "policy payout"],
        h1="Is my life insurance payout taxable?",
        lede="Enter the policy and the payout. You see whether the money is likely to be exempt and which test decides it, the income part "
             "of the payout, the TDS the insurer may cut, and the extra tax at your slab if it is taxable.",
        form=form,
        script="t/ins-maturity.js",
        example={"pay_kind": "mat", "ptype": "trad", "issue": "2023-06-15", "prem": "600000", "sa": "7500000", "dis": False, "oth": "0",
                 "paid": "3000000", "pay": "3300000", "regime": "new", "inc": "1200000"},
        empty="Enter the payout, the issue date and the premium to see if it is taxable.",
        out_title="Your payout",
        related=["ulip-maturity", "life-insurance-maturity", "life-insurance-premium"],
        next=[("keyman-policy-receipt-tax-checker", "A keyman policy from an employer or business? Head and tax", "en"),  # round-71 keyman-policy-receipt-tax-checker
              ("insurance-surrender-or-continue-calculator", "Thinking of stopping a policy? Compare the choices", "en"),  # round-86 insurance-surrender-or-continue-calculator
              ("policy-exemption-before-you-buy", "Buying a new policy? Check it before you pay", "en")],  # round-76 policy-exemption-before-you-buy
        assume="A payout to the policyholder from a policy issued in India. Premium limits as on the checked date: 10% of the sum assured (15% for disability or "
               "specified illness, policies from 1 April 2013), ₹5 lakh a year for traditional policies from 1 April 2023, ₹2.5 lakh for ULIPs from 1 February 2021. "
               "Your policy document and your insurer's statement decide the real figures.",
        sections=[
            ("How this is worked out", ui.steps([
                ("A death benefit is exempt", "A payout on the death of the insured person is exempt whatever the premium, so nothing else is tested. "
                 "The one exception in the Act is a keyman policy, taken by a business on the life of an employee or someone connected with it."),
                ("Premium against sum assured", "For policies issued from 1 April 2012, the yearly premium should be within 10% of the sum assured, or 15% for a "
                 "person with a disability or specified illness on policies from 1 April 2013. Policies issued from 1 April 2003 to 31 March 2012 have a 20% "
                 "limit, and those issued before 1 April 2003 have no premium test (Schedule II, Sl. No. 2)."),
                ("The yearly premium cap", "Traditional policies issued from 1 April 2023: exempt only if the yearly premiums across such policies total ₹5 lakh or less. "
                 "ULIPs issued from 1 February 2021: ₹2.5 lakh in total, and above that the gain is taxed as capital gains."),
                ("The income part", "Payout minus the premiums that still count, not below zero. This is the part a taxable traditional policy adds to your income, and the part "
                 "the insurer's 2% TDS is worked out on (section 393(1), Sl. No. 8(i)), when the payout is above ₹1 lakh a year."),
                ("A part payout, then a later one", "The first payout is set against every premium paid up to that date. A payout in a later tax year is set "
                 "only against premiums not already counted (rule 49 for a ULIP, rule 59 for other policies). Example, a taxable ULIP: ₹10 lakh paid in, then a part "
                 "payout of ₹4 lakh leaves no gain but uses up the whole ₹10 lakh. You pay ₹3 lakh more and later get ₹12 lakh: the gain is ₹12 lakh less "
                 "₹3 lakh, ₹9 lakh. For two payouts in one tax year, add them together here; for a ULIP the rule does not spell that case out."),
                ("Tax at your slab", "The page works out your tax with and without the income part, for the tax year in the header, including the rebate and 4% cess."),
            ])),
            ("What to check", ui.bullets([
                f"Several policies: if your premiums cross ₹5 lakh across policies, which of them is taxed is not confirmed on this page. It shows the result as if "
                f"this policy is the taxed one. Ask your insurer or an adviser.",
                f"A taxable ULIP is taxed as capital gains. The split between equity and debt, and the holding period, are not worked out here. Use the "
                f"{ui.tool('mutual-fund-tax-calculator', 'mutual fund tax calculator')} as a guide.",
                f"Surrender before maturity: the same tests are shown as a guide, but the rules for a surrender are not confirmed on this page. Check with your insurer.",
                f"TDS rates and limits: {ui.tool('tds-rate-finder', 'TDS rate finder')}. Cover and premium planning: "
                f"{ui.tool('life-insurance-cover-calculator', 'life insurance cover calculator')}.",
                f"Break pages: {ui.brk('life-insurance-maturity', 'Life insurance maturity')}, {ui.brk('ulip-maturity', 'ULIP maturity')}.",
            ])),
            ("Questions", ui.faq([
                ("Is a death payout ever taxed?", "Not for a policy you hold on your own life or your family's: the death benefit is exempt whatever the premium. "
                 "Schedule II takes out only a keyman policy, which a business holds on the life of an employee or someone connected with it."),
                ("Does an exempt payout need to go in my return?", "An exempt amount is usually reported in the exempt income part of the return. Check the form for your year."),
                ("What does this page not cover?",
                 "Which policies are taxed when the ₹5 lakh total is crossed across several, how a ULIP gain is split and "
                 "its holding period, and surrender rules. Check your policy and your insurer."),
                ("Is my data sent anywhere?", "No. The sums run in your browser; nothing is uploaded."),
            ])),
        ],
        sources=srcs,
        verified=VERIFIED,
    )]
