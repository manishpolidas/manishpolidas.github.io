"""Life policy: stop or keep calculator (round 86, English only). Keep paying a traditional life policy, surrender it and invest, or make
it paid-up. Script: static/t/policy-stop.js. Tests: tests/policy_stop.json. It shows numbers and never says which to choose.

Every value is the visitor's. Read on 27 December 2026: section 113 of the Insurance Act, 1938 (India Code, as on 15 April 2026, pages 92
and 93). The regulator's surrender value rules under it were NOT read (irdai.gov.in not reachable). Schedule XV paragraph 4 of the
Income-tax Act, 2025 as already read for tools/lock_in_break.py."""

SLUG = "insurance-surrender-or-continue-calculator"
VERIFIED = "2026-12-27"
SRC_INS = ("India Code: Insurance Act, 1938 (as on 15 April 2026), section 113, pages 92 and 93, surrender value and paid-up policies",
           "https://indiacode.gov.in/items/2b69e969-fa80-45d4-8b30-9aab7fc7f47a")
SRC_ACT = ("Income-tax Act, 2025 (Gazette): Schedule XV, paragraph 4, page 565, a policy stopped within two years",
           "https://egazette.gov.in/WriteReadData/2025/265620.pdf")


def tools(ui):
    fld, fs, opt, t = ui.fld, ui.fs, ui.opt, ui.tool

    def count(*a):   # a count, so no "₹5" readout under it
        return ui.fld(*a).replace('<input type="text"', '<input type="text" data-nowords', 1)

    form = (
        fs("Your policy",
           fld("ps_prem", "Premium for a year, ₹", "If you pay monthly, multiply by 12", "50,000")
           + count("ps_paid", "Yearly premiums paid so far", "", "5")
           + count("ps_left", "Yearly premiums left", "0 if you have paid them all", "10")
           + count("ps_years", "Years until it matures", "Blank: the same as the premiums left", "10")
           + fld("ps_cover", "Life cover (sum assured), ₹", "What your family gets if you die, before bonuses", "7,50,000"))
        + fs("Ask your insurer for these",
             fld("ps_sv", "Surrender value today, ₹", "What you would actually receive, after any loan on the policy", "1,50,000")
             + fld("ps_mat", "Amount expected at maturity, ₹", "With the bonuses you expect", "10,00,000")
             + fld("ps_gmat", "Guaranteed part of that, ₹", "Optional: with only the bonuses already added", "")
             + fld("ps_pu", "Paid-up amount at maturity, ₹", "Optional: what you get if you stop paying but do not surrender", "3,50,000"))
        + fs("If you stop",
             fld("ps_rate", "Return you expect elsewhere, % a year", "After tax. A guess, so try a low one and a high one", "7", dec=True)
             + fld("ps_term", "Cost of a term plan for the same cover, ₹ a year", "Ask for a quote at your age today. 0 if you need no cover", "5,000"))
        + opt("Tax on the surrender money", fld("ps_tax", "Tax you would pay on it, ₹", "Often nil, but not always. See the questions below", "0"))
    )
    return [dict(
        slug=SLUG, group="money", also=["family"], order=49,
        name="Stop or keep a life insurance policy calculator",
        blurb="LIC or other endowment policy: what you get if you keep it, surrender and invest, or make it paid-up, with the cover you lose.",
        keywords=["surrender lic policy", "stop endowment policy", "surrender value calculator", "paid up policy", "lic policy band kare ya nahi",
                  "money back policy", "surrender or continue", "endowment return", "lic irr", "policy return calculator"],
        h1="Stop or keep your life insurance policy?",
        desc="Keep your LIC or other endowment policy, surrender it, or make it paid-up? Compare the money at maturity, the yearly return and the "
             "life cover lost.",
        lede="Thinking of stopping an endowment or money-back policy? Enter the figures from your insurer. You see what each choice comes to on "
             "the same date, the yearly return, and the cover your family would lose.",
        form=form, script="t/policy-stop.js",
        example={"ps_prem": "50000", "ps_paid": "5", "ps_left": "10", "ps_years": "10", "ps_cover": "750000", "ps_sv": "150000",
                 "ps_mat": "1000000", "ps_pu": "350000", "ps_rate": "7", "ps_term": "5000"},
        empty="Enter the premium you pay in a year.",
        out_title="Your choices, side by side",
        small="Information, not advice: the choice is yours. Not connected with LIC, any insurer or the regulator. Every figure is one you typed.",
        next=[("life-insurance-cover-calculator", "How much life cover does your family need?"),
              ("life-insurance-maturity-tax-calculator", "Is the payout taxed?"),
              ("lock-in-break-tax-checker", "Stopping early? Tax that may come back", "en"),
              ("cagr-xirr-calculator", "Exact return from your own premium dates"),
              ("insurance-premium-gst-checker", "Is there GST on your premium?", "en")],
        assume="For traditional policies that pay one amount at maturity. Not for ULIPs. Premiums are yearly, the next one is due today, and if you stop, "
               "you invest each premium at the return you entered.",
        sections=[
            ("A worked example", "<p>Meena pays ₹50,000 a year. She has paid 5 premiums and has 10 left. Her insurer says she would get ₹1,50,000 today, "
             "or about ₹10,00,000 in 10 years. She thinks she could earn 7% elsewhere. A term plan would cost her ₹5,000 a year.</p>"
             + ui.table(["If she stops", "In 10 years"], [
                 ["₹1,50,000 invested today at 7%", "₹2,95,073"],
                 ["₹50,000 a year for 10 years, at 7%", "₹7,39,180"],
                 ["Less the term plan, with its lost growth", "− ₹73,918"],
                 ["Total", "₹9,60,335"]])
             + "<p>Keeping the policy gives ₹10,00,000, so stopping comes to ₹39,665 less. Without the term plan it would come to ₹34,253 more, but her "
             "family would have no cover. A small change in the 7% can turn the answer round.</p>"),
            ("Why the past premiums are left out", "<p>They are paid whichever way you go. What matters now is the money you can take today, the premiums "
             "still to pay, and what each choice gives you at the end. The result also shows the return on the whole policy, so you can see how it did.</p>"),
            ("What the law says", "<p>Section 113 of the Insurance Act, 1938 has three points that help here:</p>" + ui.bullets([
                "A life policy gets a surrender value by the regulator’s norms, and the policy must contain the formula for its guaranteed surrender value.",
                "Once a policy that is not market-linked has a surrender value, it does not lapse if you stop paying. It stays in force for a smaller "
                "paid-up amount, with the bonuses already added.",
                "There are exceptions: when the paid-up amount is very small, or when you and the insurer agree otherwise in writing.",
            ]) + "<p>We could not open the regulator’s current norms, such as how soon a surrender value begins. Your insurer has to tell you your own figure.</p>"),
            ("Before you decide", ui.bullets([
                "<b>Get the figures in writing.</b> Ask for the surrender value, the paid-up amount and the maturity amount, each with and without future bonuses.",
                "<b>Think of who depends on you.</b> Surrender ends the cover. If you need cover, have the new policy in force first.",
                "<b>Be honest about investing.</b> The figure for stopping assumes you invest every premium, every year.",
                "<b>Ask about a final bonus.</b> Some policies add one only if you stay to the end.",
                "<b>Need money for a short time?</b> A loan on the policy may keep the cover going.",
            ])),
            ("Questions", ui.faq([
                ("Should I stop my LIC policy?", "We can’t tell you that. The page shows what each choice comes to on your figures. Your need for cover, your health and "
                 "how sure you are of investing matter as much as the number."),
                ("What is a paid-up policy?", "You stop paying but do not take the money out. The policy goes on with a smaller amount, paid at maturity or on death."),
                ("Is the surrender money taxed?", f"It depends on the premium, the cover and the date of the policy. Try the "
                 f"{t('life-insurance-maturity-tax-calculator', 'life insurance payout tax check')}. Also, if you stop before two years’ premiums are paid, old-regime "
                 "deductions you claimed on them are added back to your income (Schedule XV, paragraph 4 of the Income-tax Act, 2025)."),
                ("My policy pays money back every few years. Can I use this?", "Only roughly. Amounts paid along the way are worth more than the same amount at the end. Use the "
                 f"{t('cagr-xirr-calculator', 'CAGR and XIRR calculator')} with the real dates."),
                ("Is anything I type sent anywhere?", "No. It is worked out in your browser. It may be kept on this device; Start again clears it."),
            ])),
        ],
        sources=[SRC_INS, SRC_ACT], verified=VERIFIED,
    )]
