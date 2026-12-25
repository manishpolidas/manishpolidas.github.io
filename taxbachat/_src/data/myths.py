# Claims sold as tax-saving in India that don't work, or don't work the way people think.
# truth is one or two sentences; law is a short reference.

M = [
    dict(
        claim="Buy a life insurance policy every March to save tax.",
        truth="Premiums count for 80C only in the old regime, inside the same ₹1.5 lakh cap as your EPF and PPF, "
              "which many salaried people fill with EPF alone. And the maturity money is taxed once yearly premiums "
              "top ₹5 lakh (₹2.5 lakh for ULIPs) or 10% of the sum assured.",
        law="Sec 80C and 10(10D), 1961 Act; Sec 123, 2025 Act",
    ),
    dict(
        claim="Pay rent to your parents on paper and claim HRA.",
        truth="Rent to a parent who owns the home works only if the money really moves to them and they show it as "
              "income in their own return. Receipts with no payment behind them are a false claim, and the "
              "department can match your claim against your parent's return.",
        law="Sec 10(13A) and 270A, 1961 Act; Sec 11 and Schedule III, 2025 Act",
    ),
    dict(
        claim="A donation receipt from a registered political party wipes out your tax.",
        truth="Only money really given by bank or UPI counts, in the old regime. People who bought receipts from "
              "little-known parties and got the cash back have been traced in large drives, and pay the tax with "
              "interest and a penalty of up to 200%.",
        law="Sec 80GGC and 270A, 1961 Act; Sec 137, 2025 Act",
    ),
    dict(
        claim="Any trust's 80G receipt gets you a deduction.",
        truth="Only gifts to an institution with a valid 80G approval count, and only if it reports your gift to "
              "the department and gives you the certificate generated from that report. Cash over ₹2,000 gets "
              "nothing, and 80G is old regime only.",
        law="Sec 80G(5), 1961 Act; Sec 133, 2025 Act",
    ),
    dict(
        claim="Income up to ₹12 lakh is tax-free, so you don't need to file a return.",
        truth="₹12 lakh is a rebate, not an exemption: if your income is over the basic exemption limit (₹4 lakh in the "
              "new regime) you still have to file, and filing is how you get TDS back. In the new regime the rebate "
              "doesn't cover tax on special-rate income such as capital gains.",
        law="Sec 87A and 139(1), 1961 Act; Secs 156 and 263, 2025 Act",
    ),
    dict(
        claim="Crypto losses can be set off against your other gains.",
        truth="A loss on crypto or any other virtual digital asset can't be set off against any income, not even a "
              "gain on another coin, and can't be carried forward. Gains are taxed at a flat 30% with nothing "
              "deducted except the cost.",
        law="Sec 115BBH, 1961 Act",
    ),
    dict(
        claim="Put investments in your spouse's name and the income is taxed at their lower rate.",
        truth="Income from money or property you give your spouse is added back to your own income. Only what "
              "they earn on their own money, or on income already taxed in your hands, is theirs.",
        law="Sec 64(1)(iv), 1961 Act; Sec 99, 2025 Act",
    ),
    dict(
        claim="F&O losses can be set off against your salary.",
        truth="F&O trading is a business, and a business loss can't be set off against salary, though it can "
              "reduce other income and carry forward for eight years if you file on time. Intraday share losses "
              "only offset speculative gains.",
        law="Sec 43(5), 71(2A) and 73, 1961 Act",
    ),
    dict(
        claim="LTA covers your foreign holiday.",
        truth="Leave travel allowance covers only journeys within India, only the fare, for two trips in each "
              "four-year block, and only in the old regime. A foreign trip isn't covered.",
        law="Sec 10(5), 1961 Act; Sec 11 and Schedule III, 2025 Act",
    ),
    dict(
        claim="Hand in ₹15,000 of medical bills and the reimbursement is tax-free.",
        truth="That exemption ended in 2018-19, when the standard deduction replaced it. Medical reimbursement is "
              "now taxed as salary, apart from a few cases such as treatment in a hospital your employer runs.",
        law="Sec 16(ia) and 17(2), 1961 Act",
    ),
    dict(
        claim="Cash gifts of up to ₹2 lakh are fine and tax-free.",
        truth="Taking ₹2 lakh or more in cash from one person in a day, or for one event such as a wedding, is "
              "banned and draws a penalty equal to the whole amount. Money gifts above ₹50,000 a year from people who "
              "aren't close relatives are taxed as your income.",
        law="Sec 269ST, 271DA and 56(2)(x), 1961 Act",
    ),
    dict(
        claim="Show spare cash as agricultural income and it's tax-free.",
        truth="Agricultural income has to come from land you own or lease and crops you can show were sold, and the "
              "return asks for land details above ₹5 lakh. Claims that don't match your land are taxed as "
              "unexplained money, at a flat 30% plus surcharge and cess (60% before tax year 2026-27).",
        law="Sec 10(1), 68 and 115BBE, 1961 Act",
    ),
    dict(
        claim="Gold bonds bought on the stock exchange are tax-free at maturity.",
        truth="From 2026-27 the gain at maturity is tax-free only for someone who bought the bond at its original "
              "issue and held it throughout. Bought on the exchange, the gain is taxed when the RBI redeems it.",
        law="Sec 70(1)(x), 2025 Act",
    ),
    dict(
        claim="Take a bigger home loan for a bigger tax break.",
        truth="Interest on a home you live in comes off only up to ₹2 lakh a year, and only in the old regime; "
              "principal sits inside the ₹1.5 lakh 80C cap. Every rupee of interest above the cap costs you in full.",
        law="Sec 24(b) and 80C, 1961 Act; Sec 22 and 123, 2025 Act",
    ),
    dict(
        claim="Claim 80GG for your rent on top of HRA.",
        truth="80GG is only for people who get no HRA at all, and it's capped at ₹5,000 a month, in the old "
              "regime only.",
        law="Sec 80GG, 1961 Act; Sec 134, 2025 Act",
    ),
    dict(
        claim="Route your salary through an HUF to pay less tax.",
        truth="Salary is taxed to the person who earns it, and income from your own property put into your HUF is "
              "added back to yours. An HUF only helps with genuinely inherited or gifted family property.",
        law="Sec 64(2), 1961 Act",
    ),
    dict(
        claim="A private limited company lowers every tax.",
        truth="A company pays 22% or 25% plus surcharge and cess, but money you take out as salary or dividends is "
              "taxed again at your own rate, and the running costs are higher. It suits profits kept in the "
              "business, not money you mean to spend.",
        law="Sec 115BAA, 1961 Act; Sec 200, 2025 Act",
        tool="business-structure-tax-comparison",  # round-60 business-structure: link only
    ),
    dict(
        claim="There's nothing to plan in the new regime.",
        truth="The new regime still allows your employer's NPS contribution up to 14% of salary, the standard "
              "deduction, tax-free perks such as meal vouchers and the car rules, and all the capital gains "
              "planning. If you're salaried, you can also pick the cheaper regime afresh each year.",
        law="Sec 115BAC, 1961 Act; Sec 202, 2025 Act",
    ),
]
