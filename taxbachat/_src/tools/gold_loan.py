"""Gold loan calculator: the most a lender may give on gold, what is repaid, and how far the gold price can fall before the
loan passes RBI's loan-to-value line. Script: static/t/gold-loan.js, after static/t/loan-lib.js (TB.loan.emi).

Gold price, interest rate and fee are the visitor's; the page ships none. The RBI limits are in GOLD_RULE below, read on
27 December 2026 at www.rbi.org.in (pages marked updated as on 1 October 2026 for banks, 15 July 2026 for NBFC credit and
1 July 2026 for NBFC conduct):
  banks, Credit Facilities Directions, 2025: paras 34, 36, 39 to 45; NBFCs, same subject: paras 33, 35, 38 to 44
    para 44: "≤ ₹2.5 lakh | 85 per cent", "> ₹2.5 lakh & ≤ ₹5 lakh | 80 per cent", "> ₹5 lakh | 75 per cent"; "In case of
    bullet repayment loans, however, the LTV calculation, and the loan amount, shall take into account the total amount
    repayable at maturity." Para 45: "shall be maintained on an ongoing basis throughout the tenor of the loan."
  banks, Responsible Business Conduct Directions, 2025: paras 377, 379, 382, 385, 388; NBFCs: paras 58, 60, 63, 66, 69
Small finance banks (13124, paras 34 to 45), urban (13028) and rural (13002) co-operative banks, paras 33 to 44: same limits, read the same day. In 13002,
para 43, the cell for "> ₹5 lakh" says only "per cent"; 75 is in para 19 of the 6 June 2025 Directions, which covered these banks.
These replaced the stand-alone Lending Against Gold and Silver Collateral Directions of 6 June 2025 with the same limits."""

VERIFIED = "2026-12-27"
SLUG = "gold-loan-calculator"
RBI = "https://www.rbi.org.in/Scripts/"
BANK = RBI + "NotificationUser.aspx?Id=13156&Mode=0"
BANK_RBC = RBI + "NotificationUser.aspx?Id=13140&Mode=0"
NBFC = RBI + "BS_ViewMasDirections.aspx?id=12957"
NBFC_RBC = RBI + "BS_ViewMasDirections.aspx?id=12942"

# [total personal gold loan up to, highest % of the gold's value]; bullet = longest bullet loan for personal use, months;
# coin / orn = most grams one borrower may pledge; check = above this the lender must assess repayment capacity;
# reserve = lowest auction reserve price, % of current value.
GOLD_RULE = dict(tiers=[[250000, 85], [500000, 80], [None, 75]], bullet=12, coin=50, orn=1000, check=250000, reserve=90)


def tools(ui):
    fld, sel, fs, opt, t = ui.fld, ui.sel, ui.fs, ui.opt, ui.tool

    def count(*a, **k):   # grams and months, so no rupee readout under them
        return ui.fld(*a, **k).replace('<input type="text"', '<input type="text" data-nowords', 1)

    form = (
        fs("Your gold",
           sel("kind", "What is it?", [("jewel", "Jewellery or ornaments"), ("coin", "Gold coins"), ("bar", "A bar or biscuit")], pick="jewel")
           + count("grams", "Weight of the gold, in grams", "Without stones or gems", "20", dec=True)
           + sel("carat", "Purity", [("24", "24 carat"), ("23", "23 carat"), ("22", "22 carat"), ("21", "21 carat"), ("20", "20 carat"),
                                     ("18", "18 carat"), ("14", "14 carat")], "Look for the hallmark", pick="22")
           + fld("price", "Gold price for 1 gram", "Ask the lender which price it will use today", "")
           + sel("basis", "That price is for", [("same", "Gold of my purity"), ("pure", "24 carat gold")], pick="same"))
        + fs("The loan",
             sel("way", "How will you repay?", [("bullet", "All at the end, with the interest"), ("emi", "Equal monthly EMIs"),
                                                ("int", "Interest every month, the loan at the end")], pick="bullet")
             + fld("rate", "Interest rate, % a year", "From the lender’s offer", "", dec=True)
             + count("mon", "For how many months", "", "12")
             + fld("want", "Loan you want", "Blank: the most you could get", ""))
        + opt("More details",
              sel("use", "What is the loan for?", [("home", "Personal or family needs"), ("biz", "Business or farming")], pick="home")
              + fld("ltv", "Lender’s own limit, % of the gold’s value", "Blank: the RBI limit. Many lenders give less", "", dec=True)
              + fld("other", "Other gold loans you already have", "What you owe on them. It can lower your limit", "0")
              + sel("comp", "For a loan repaid at the end, interest is", [("s", "Simple"), ("m", "Added every month")], "Ask the lender", pick="s")
              + fld("fee", "Fees", "Processing, valuation and so on", "0"))
    )
    lim = ui.table(["Your total gold loans for personal use", "Most you can get on ₹100 of gold"], [
        ["Up to ₹2.5 lakh", "₹85"], ["Above ₹2.5 lakh, up to ₹5 lakh", "₹80"], ["Above ₹5 lakh", "₹75"]])
    ex = ui.table(["Step", "Sum", "Result"], [
        ["Value of the gold", "20 grams × ₹10,000", "₹2,00,000"],
        ["RBI limit", "₹2,00,000 × 85%", "₹1,70,000"],
        ["To repay at the end", "₹1,25,000 + 12% for a year", "₹1,40,000"],
        ["Gold value at the limit", "₹1,40,000 ÷ 85%", "₹1,64,706"],
        ["Fall the loan can take", "₹2,00,000 down to ₹1,64,706", "<b>about 17.6%</b>"]])
    return [dict(
        slug=SLUG, group="money", order=49,
        name="Gold loan calculator",
        blurb="How much loan you can get on your gold, what you will repay, and how far the gold price can fall before there is trouble.",
        desc="Enter your gold’s weight, purity and today’s price. See the most a lender may give under RBI limits, what you repay, "
             "and what happens if gold falls.",
        keywords=["gold loan", "loan on gold", "gold loan per gram", "gold loan ltv", "gold loan interest", "gold loan emi", "bullet repayment gold loan",
                  "gold auction", "sone par loan", "sona girvi"],
        h1="How much loan can I get on my gold?",
        lede="Enter your gold and the price the lender uses. You see the most it may lend under RBI’s limits, what you will pay back, and how far "
             "gold can fall before you may have to pay money in.",
        form=form, script="t/gold-loan.js", scripts=("t/loan-lib.js",), data=GOLD_RULE,
        example={"kind": "jewel", "grams": "20", "carat": "22", "price": "10000", "basis": "same", "way": "bullet", "rate": "12", "mon": "12",
                 "want": "125000", "use": "home", "comp": "s"},
        empty="Enter the weight of your gold, its price and the loan terms.",
        out_title="Your gold loan",
        small="Information, not advice. Not connected with the RBI or any lender. The gold price and interest rate are the ones you typed.",
        next=[("personal-loan-true-cost-calculator", "Compare a personal loan, with all its fees"),
              ("gold-at-home-checker", "How much gold can I keep at home? Papers to keep", "en"),  # round-91
              ("fd-break-or-loan-calculator", "Have an FD too? Break it or borrow on it"),
              ("debt-payoff-planner", "Several loans? See which to clear first"),
              ("gold-tax-calculator", "Selling the gold instead? The tax on it"),
              ("loan-prepayment-charge-checker", "Asked to pay for closing the loan early? Check it", "en"),  # round-89 loan-prepayment-charge-checker
              ("gold-loan-release-checker", "Loan paid but the gold is not back? What is due", "en"),  # round-95
              ("credit-report-error-compensation", "Wrong entry in your credit report? Get it fixed")],  # round-89
        assume="The gold price stays where it is except in the “if gold falls” table. Payments are made on time. The lender’s own weighing, "
               "purity test and policy decide the real offer.",
        sections=[
            ("The RBI limits", lim + "<p>These are the most a bank or finance company may lend for personal use. It can always offer less. We read the same limits for commercial, small finance and co-operative banks and for finance companies. One gap: RBI’s page for rural co-operative banks leaves out the "
             "last figure, so there we used the ₹75 from its June 2025 rules. For business or farm loans this table does not apply, and the lender sets its own limit.</p>" + ui.bullets([
                 "<b>Repaying everything at the end?</b> The limit covers the loan <b>and</b> its interest, so you get less in hand. Such a loan "
                 "for personal use can run for at most 12 months.",
                 "<b>The price used</b> is the lower of two: the average of the last 30 days, or the day before. Stones and making charges count for nothing.",
                 "<b>Bars and biscuits</b> are not accepted. Nor are gold ETFs or gold mutual funds. One person can pledge up to 50 grams of coins and "
                 "1 kg of ornaments.",
                 "<b>A loan to buy gold</b> is not allowed.",
             ])),
            ("A worked example", "<p>You have 20 grams of 22 carat jewellery. The lender’s price is ₹10,000 a gram. You take ₹1,25,000 for 12 months "
             "at 12% simple interest and repay it all at the end. The price and rate are made up, to show the sum.</p>" + ex
             + "<p>If gold fell by 20%, you would be over the limit. Paying in about ₹3,571 straight away would bring you back.</p>"),
            ("If the gold price falls or you cannot pay", ui.steps([
                ("The limit runs all through the loan", "It is not only for the first day. If gold falls too far, the lender may ask you to pay part of "
                 "the loan or add gold. What it does, and how soon, is in your loan agreement."),
                ("You must get notice first", "Before an auction the lender has to give you enough notice to repay. The number of days is in the agreement, so look for it before you sign."),
                ("The lowest price is controlled", "The auction’s reserve price must be at least 90% of the gold’s value that day. If two auctions fail, it can go down to 85%."),
                ("Anything left over is yours", "The lender must show you the figures and return the extra within 7 working days of getting the full auction money. "
                 "If the auction falls short, it can ask you for the rest."),
            ])),
            ("Questions", ui.faq([
                ("When do I get my gold back?", "On the day you repay in full, or within 7 working days at most. If the lender is at fault for a delay beyond that, it must pay you ₹5,000 for each day. " + t("gold-loan-release-checker", "Check your dates and get a letter") + "."),
                ("Which gold price should I enter?", "The one the lender will use for gold of your purity. A jeweller’s selling price is usually higher, so it makes the loan look bigger than it will be."),
                ("My loan is from before April 2026. Do these limits apply?", "Perhaps not. RBI let loans given before a lender moved to the new rules carry on under the earlier ones. Lenders had until 1 April 2026 to move. Ask yours."),
                ("Will they check my income?", "For more than ₹2.5 lakh in all, the lender must look at whether you can repay. Below that, it decides how much to ask."),
                ("Is this page linked to a lender?", f"No, and it recommends none. To compare offers, put each one’s rate and fees in turn. To compare with another loan, use the {t('personal-loan-true-cost-calculator', 'personal loan true cost calculator')}."),
            ])),
        ],
        sources=[("RBI: Commercial Banks – Credit Facilities Directions, 2025 (updated 1 October 2026), paragraphs 34 to 45: limits, price and purity", BANK),
                 ("RBI: Commercial Banks – Responsible Business Conduct Directions, 2025 (updated 1 October 2026), paragraphs 377 to 388: auction and return of gold", BANK_RBC),
                 ("RBI: NBFC – Credit Facilities Directions, 2025 (updated 15 July 2026), paragraphs 33 to 44: the same limits for finance companies", NBFC),
                 ("RBI: Small Finance Banks – Credit Facilities Directions, 2025 (updated 1 October 2026), paragraphs 34 to 45", RBI + "BS_ViewMasDirections.aspx?id=13124"),
                 ("RBI: Urban Co-operative Banks – Credit Facilities Directions, 2025 (updated 1 October 2026), paragraphs 33 to 44", RBI + "BS_ViewMasDirections.aspx?id=13028"),
                 ("RBI: Rural Co-operative Banks – Credit Facilities Directions, 2025 (updated 1 April 2026), paragraphs 33 to 44", RBI + "BS_ViewMasDirections.aspx?id=13002"),
                 ("RBI: NBFC – Responsible Business Conduct Directions, 2025 (updated 1 July 2026), paragraphs 58 to 69", NBFC_RBC),
                 ("RBI: the first gold and silver loan Directions, 6 June 2025, paragraphs 4 and 19: older loans and the limits", RBI + "NotificationUser.aspx?Id=12859")],
        verified=VERIFIED, who=["salaried", "biz", "home"],
    )]
