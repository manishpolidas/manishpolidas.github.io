"""Reverse mortgage calculator: what a home owner can draw from a reverse mortgage loan against the house they live in,
the balance it builds up over the years, the equity left, and the tax position (the payouts are a loan, not income).
English only (owner, 26 Dec 2026). Script: static/t/reverse-mortgage.js. Tests: tests/reverse_mortgage.json.

Read on 2026-12-26 in the Gazette text of the Income-tax Act, 2025 (egazette 265620, local copy):
  - section 70(1)(zh) (Gazette page 113): "The provisions of section 67 shall not apply to transfer-- ... (zh) of a
    capital asset in a transaction of reverse mortgage under a scheme notified by the Central Government;"
  - section 11 and Schedule III (heading "(See section 11) INCOME NOT TO BE INCLUDED IN TOTAL INCOME OF ELIGIBLE
    PERSONS", Gazette page 504), Table Sl. No. 35 (Gazette page 512): column B "Any amount received as a loan, either in
    lump sum or in instalment, in a transaction of reverse mortgage referred to in section 70(1)(zh)"; column C "Any
    individual"; column D "Nil."
  - Finance Act, 2026 (egazette 271439): section 43 amends section 70(1) only in clause (x) (Sovereign Gold Bonds);
    section 123 amends Schedule III only by inserting Sl. Nos. 38A to 38D and Notes 12 and 13. Clause (zh) and Sl. No. 35
    are not amended.
Not in the sources this page read, so they are user inputs with no figures of ours and the page says so: who may apply
(age, the kind of house), the share of the value a lender lends, the interest rate, the tenure, the payout options, how
often the value is re-assessed and how interest compounds. Not confirmed, hedged on the page: the scheme notified by the
Central Government for section 70(1)(zh) (not read; the lender must say whether its product is under it); the tax on the
sale of the house when the loan is finally repaid (no exemption for it in the text read); whether an annuity bought
through a reverse mortgage is covered by Sl. No. 35; any deduction for the interest that builds up. The old numbers
10(43) and 47(xvi) are the mapping already used by the break data/savings.py "reverse-mortgage".
"""

VERIFIED = "2026-12-26"
SLUG = "reverse-mortgage-calculator"

ACT = ("Income-tax Act, 2025: section 70(1)(zh), reverse mortgage not a transfer, Gazette page 113; section 11 and "
       "Schedule III, Table Sl. No. 35, a loan received in a reverse mortgage not included in total income, Gazette "
       "pages 504 and 512", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026: section 43 amends section 70(1) only in clause (x); section 123 adds Sl. Nos. 38A to 38D to "
      "Schedule III; clause (zh) and Sl. No. 35 are not amended", "https://egazette.gov.in/WriteReadData/2026/271439.pdf")

CSS = ".rvm .seg button{white-space:normal;height:auto;min-height:40px;padding:6px 8px;line-height:1.25}"


def tools(ui):
    fs, seg, fld, opt = ui.fs, ui.seg, ui.fld, ui.opt
    form = ('<div class="rvm">'
            + fs("Your home and the lender’s terms",
                 fld("val", "Value of your home today", "The lender’s valuation, or your best estimate", "1,00,00,000")
                 + fld("ltv", "Share of the value the lender will lend, %", "From your lender’s offer. This page has no "
                       "figure of its own", "", dec=True)
                 + fld("rate", "Interest rate a year, %", "From your lender’s offer. Interest is added to the loan; you pay "
                       "nothing while you live there", "", dec=True)
                 + fld("yrs", "Years the payments run", "From your lender’s offer", "", dec=True)
                 + seg("mode", "How you take the money",
                       [("m", "Every month"), ("q", "Every quarter"), ("y", "Every year"), ("l", "All at the start")]),
                 "Lenders set who can borrow, how much, the rate and the years. Enter the figures from your lender’s "
                 "offer: none of them is official.")
            + opt("After the payments stop",
                  fld("grow", "Rise in the home’s value a year, %", "Your own guess. Blank means no rise", "", dec=True)
                  + fld("stay", "Years you expect to live there after the payments stop", "Interest keeps building up "
                        "until the loan is repaid", "", dec=True),
                  "Optional")
            + opt("Your tax this year",
                  fld("age", "Your age on 31 March 2027", "", "70", p="age")
                  + fld("pen", "Pension a year", "Taxed as salary; the standard deduction comes off")
                  + fld("oth", "Interest, rent after the 30% deduction and other income a year", "")
                  + seg("regime", "Tax regime", [("new", "New"), ("old", "Old")], p="regime"),
                  "Optional")
            + "</div>")
    return [dict(
        slug=SLUG,
        group="money", also=["family"], order=45,
        who=["senior", "home"],
        name="Reverse mortgage calculator",
        blurb="Income from your home without selling it: the monthly payout, the loan balance year by year, the equity "
              "left, and why the payouts are not taxed.",
        keywords=["reverse mortgage", "reverse mortgage loan", "reverse mortgage calculator", "senior citizen home loan",
                  "income from house without selling", "reverse mortgage tax", "70(1)(zh)", "47(xvi)", "10(43)",
                  "schedule iii", "monthly income from home", "home equity release"],
        h1="Reverse mortgage calculator",
        title="Reverse mortgage calculator: monthly payout, loan balance and tax",
        desc="Enter your home’s value and your lender’s terms to see the payout a reverse mortgage gives, the balance it "
             "builds, the equity left and the tax.",
        lede="A reverse mortgage pays you from the value of the home you live in, as a loan you do not repay while you "
             "live there. Enter your home’s value and the terms from your lender’s offer to see the payout, how the loan "
             "grows, what is left of the home’s value, and why the payouts are not income.",
        form=form,
        script="t/reverse-mortgage.js",
        layout="stack",
        css=CSS,
        example={"val": "10000000", "ltv": "60", "rate": "9", "yrs": "15", "mode": "m", "grow": "4", "stay": "5",
                 "age": "70", "pen": "600000", "oth": "200000", "regime": "new"},
        empty="Enter your home’s value and the lender’s share, rate and years.",
        out_title="Your reverse mortgage",
        related=["reverse-mortgage"],
        next=[("senior-citizen-tax-calculator", "Your tax on pension and interest"),
              ("retirement-corpus-calculator", "How much you need for retirement"),
              ("home-sale-net-proceeds-calculator", "Selling the house instead: what you keep"),
              ("scss-calculator", "Senior Citizens Savings Scheme"),
              ("retiree-monthly-income-planner", "Monthly income from your savings", "en")],  # round-85
        assume="Information, not advice. The lender’s share, rate and years are what you enter; this page has no "
               "official figures for them. It takes the lender to size the payments so that, with interest added every "
               "month at a twelfth of the yearly rate, the loan reaches the lender’s share of today’s value when the "
               "payments stop; each payment is made at the start of its month, quarter or year. Your lender may work it "
               "out another way. The tax is on your other income in tax year 2026-27, from this site’s tax tables.",
        sections=[
            ("How a reverse mortgage works", ui.bullets([
                "You mortgage the house you live in to a bank or housing finance company. It pays you every month, "
                "quarter or year, or in one sum.",
                "You pay nothing back while you live there. Interest is added to the loan, so the amount owed grows.",
                "When the loan ends, usually when you and your spouse have died or moved out for good, the loan is "
                "repaid: by your heirs, who keep the house, or from a sale of the house. What is left after the sale "
                "goes to your heirs.",
                "Who can borrow, the share of the value lent, the rate, the years and what happens after the payments "
                "stop are the lender’s terms. Read them in the offer and the loan agreement.",
            ])),
            ("How it is taxed", ui.bullets([
                "<b>The payouts are not income.</b> “Any amount received as a loan, either in lump sum or in "
                "instalment, in a transaction of reverse mortgage” is not included in an individual’s total income "
                "(section 11 and Schedule III, Table Sl. No. 35 of the Income-tax Act, 2025; the old 10(43)). You do "
                "not show them as income or pay tax on them.",
                "<b>Mortgaging the house is not a sale.</b> Section 70(1)(zh) (the old 47(xvi)) says the capital gains "
                "rule does not apply to the transfer of a capital asset “in a transaction of reverse mortgage under a "
                "scheme notified by the Central Government”.",
                "<b>Only under the notified scheme.</b> Both rules need the loan to be under the scheme the Central "
                "Government has notified. This page did not read the notification: ask your lender in writing whether "
                "its product is under it.",
                "<b>The final sale is another matter.</b> When the house is sold to repay the loan, the texts above do "
                "not exempt that sale, so a capital gain can arise on it. The " + ui.tool(
                    "property-capital-gains-calculator", "property capital gains calculator") + " works out a gain.",
                "<b>Interest.</b> The interest that builds up is not paid by you while you live there; this page does "
                "not treat it as a deduction.",
                "<b>Annuities.</b> Some lenders pay through an annuity bought from an insurer. Whether such an annuity "
                "is covered by Sl. No. 35 is not settled by the text this page read: an annuity is usually taxed as "
                "income, so check before you choose it.",
            ])),
            ("How the figures are worked out", ui.steps([
                ("The most you can owe", "Today’s value × the lender’s share. This page takes the loan, with interest, "
                 "to reach this when the payments stop."),
                ("The payment", "The payment that, made at the start of each month, quarter or year and with interest "
                 "added every month at the yearly rate ÷ 12, grows to that amount at the end of the years you entered."),
                ("The balance", "What you have received plus the interest on it, year by year. After the payments stop "
                 "it goes on growing with interest."),
                ("The equity left", "The home’s value, rising at the rate you enter, less the balance."),
            ])),
            ("A worked example", "<p>Lakshmi, 70, owns a flat worth ₹1 crore. Her lender’s offer, for illustration "
             "only, is 60% of the value at 9% a year over 15 years, paid monthly. The most she can owe is ₹60,00,000. "
             "A monthly payment that grows to ₹60,00,000 in 180 months at 0.75% a month is about ₹15,740. Over 15 "
             "years she receives about ₹28.3 lakh; the rest of the ₹60 lakh is interest. If the flat’s value rises 4% "
             "a year it is worth about ₹1.8 crore then, so about ₹1.2 crore is left for her heirs. None of the payouts "
             "is income. Enter her figures to see each year.</p>"),
            ("Questions", ui.faq([
                ("Is the monthly money from a reverse mortgage taxed?", "No. It is a loan, and Schedule III, Table Sl. No. "
                 "35 of the Income-tax Act, 2025 keeps it out of your total income, whether you take it in one sum or "
                 "in instalments."),
                ("Do I need to show it in my return?", "It is not part of your total income. Whether your return form "
                 "asks for it among exempt income is a question for the form you file; check its schedule of exempt "
                 "income."),
                ("Can my heirs keep the house?", "Usually, by repaying the loan. Check the terms in your loan agreement."),
                ("What if the loan grows bigger than the house is worth?", "That depends on the lender’s terms; this page "
                 "flags the year it would happen on your figures."),
                ("Where do the share, rate and years come from?", "From your lender. They are not in the Income-tax Act "
                 "or Rules, and this page has no figures of its own for them."),
                ("Is my data sent anywhere?", "No. The sum runs in your browser; nothing is uploaded."),
            ])),
        ],
        sources=[ACT, FA],
        verified=VERIFIED,
    )]
