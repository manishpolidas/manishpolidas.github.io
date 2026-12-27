"""Debt payoff planner: which of several loans to close first, highest rate first against smallest balance first.

Script: static/t/debt-payoff.js, with static/t/loan-lib.js for month names and spans. Tests: tests/debt_payoff.json.
Every balance, rate and EMI is the visitor's own; the figures in the form are examples. English only (round 84, D5).
"""
from tools.loans import VERIFIED  # the day the two RBI pages below were read (rbi.org.in was not reachable on 27 Dec 2026)

SLUG = "debt-payoff-planner"

KINDS = [("cc", "Credit card"), ("pl", "Personal loan"), ("app", "Loan app"), ("gold", "Gold loan"), ("two", "Two-wheeler loan"),
         ("car", "Car loan"), ("edu", "Education loan"), ("home", "Home loan"), ("shop", "Shop or phone EMI"),
         ("fam", "Family or friend"), ("oth", "Other loan")]


def tools(ui):
    fld, fs = ui.fld, ui.fs
    form = (
        ui.rep("loans", "Your loans",
               ui.sel("kind_{i}", "What kind of loan", KINDS)
               + fld("bal_{i}", "Left to pay", "What you still owe today", "50,000")
               + fld("rate_{i}", "Interest rate, % a year", "On your statement. If it is a monthly rate, multiply by 12", "36", dec=True)
               + fld("emi_{i}", "What you pay each month", "The EMI, or the fixed amount you pay on a card", "3,000"),
               label="Loan", add="Add another loan", least=2, most=12,
               note="Leave a row blank if you do not need it.")
        + fs("Your spare money",
             fld("spare", "Extra you can pay each month", "On top of all the EMIs, after food, rent and bills", "5,000")
             + fld("lump", "Extra you can pay today", "Optional: a bonus or savings, after keeping some for emergencies", "0"))
    )
    worked = ui.table(
        ["Way to pay", "Time to clear all", "Interest"],
        [["Highest rate first (the credit card)", "21 months", "₹40,570"],
         ["Smallest loan first (the two-wheeler loan)", "21 months", "₹45,643"],
         ["Only the EMIs", "43 months", "₹79,057"]])
    return [dict(
        slug=SLUG, group="money", order=15,
        name="Debt payoff planner: which loan to close first",
        title="Debt payoff planner: which loan should I close first?",
        blurb="Enter your loans and your spare money. See which loan to close first, when you will be debt-free and the interest saved.",
        desc="Which loan should I close first? Enter your loans, EMIs and spare money to see the best order, your debt-free month "
             "and the interest you save.",
        keywords=["which loan should i close first", "debt payoff", "debt free", "debt snowball", "debt avalanche", "close loan early",
                  "credit card debt", "multiple loans", "clear loans faster", "karz kaise chukaye"],
        h1="Which loan should I close first?",
        lede="Enter each loan and the extra money you can spare. See which loan to pay off first, the month you would be "
             "debt-free, and how much interest you save.",
        form=form, script="t/debt-payoff.js", scripts=("t/loan-lib.js",), layout="stack",
        example={"kind_1": "cc", "bal_1": "50000", "rate_1": "36", "emi_1": "3000",
                 "kind_2": "pl", "bal_2": "200000", "rate_2": "14", "emi_2": "6000",
                 "kind_3": "two", "bal_3": "40000", "rate_3": "10", "emi_3": "2000", "spare": "5000"},
        empty="Enter each loan: what is left to pay, the yearly rate and what you pay each month.",
        out_title="Your way out of debt",
        who=["salaried", "home", "biz"],
        next=[("monthly-interest-rate-converter", "Rate quoted by the month or day? Make it yearly", "en"),
              ("home-loan-prepayment-calculator", "Prepay a home loan: how much it saves"),
              ("emi-calculator", "One loan: the EMI and the schedule"),
              ("emergency-fund-calculator", "How much to keep aside for emergencies"),
              ("family-loan-note-generator", "Borrowing from family to clear a loan? Write a note", "en"),
              ("loan-prepayment-charge-checker", "Asked to pay for closing a loan early? Check it", "en"),  # round-89 loan-prepayment-charge-checker
              ("loan-penal-charge-checker", "Charged a penalty for a late EMI? Check it", "en")],  # round-89 loan-penal-charge-checker
        assume="Interest is worked each month on what is left to pay. Rates and EMIs stay the same, you borrow nothing new, and "
               "charges for closing early, late fees and taxes on interest are left out.",
        small="Information, not advice. Every rate here is one you typed; the figures shown before that are only examples. Your "
              "lender’s own statement decides what you owe.",
        sections=[
            ("How it works", ui.steps([
                ("Keep paying every EMI", "Missing one can bring late fees and hurt your credit record."),
                ("Put all spare money on one loan", "The one with the highest rate costs you the most for each rupee you owe, so "
                 "closing it first saves the most interest. This is often called the avalanche way."),
                ("Move on when it ends", "The EMI you no longer pay goes to the next loan, along with your spare money. "
                 "The amount you pay each month stays the same until all the loans are gone."),
                ("Or start with the smallest loan", "This is often called the snowball way. It can cost more interest, but you "
                 "may see a loan end sooner, which helps some people keep going. The page shows both."),
            ])),
            ("A worked example", "<p>These are made-up figures. You owe ₹50,000 on a credit card at 36% a year (paying ₹3,000 a "
             "month), ₹2,00,000 on a personal loan at 14% (EMI ₹6,000) and ₹40,000 on a two-wheeler loan at 10% (EMI ₹2,000). "
             "You can spare ₹5,000 more each month.</p>" + worked
             + "<p>Paying the credit card first saves ₹38,487 of interest against paying only the EMIs. It ends in 8 months. "
               "Starting with the smallest loan costs ₹5,073 more, but that first loan ends in 6 months.</p>"),
            ("Before you pay a loan off early", ui.bullets([
                "Ask the lender for the exact closing amount on the day you will pay, and whether there is a charge for paying "
                "early. The Reserve Bank has rules that stop this charge on many floating-rate loans to individuals; other "
                "loans can have one. If the charge is more than the interest saved, pay another loan first.",
                "Keep some money for emergencies, so that one bad month does not mean a new loan.",
                "After the last payment, get a letter saying nothing is due, and take back any papers or gold you gave.",
                "For one home loan on its own, the " + ui.tool("home-loan-prepayment-calculator", "home loan prepayment calculator")
                + " also shows the tax side.",
            ])),
            ("Questions", ui.faq([
                ("My rate is per month. What do I type?", "Multiply it by 12: 3% a month is 36% a year. The "
                 + ui.tool("monthly-interest-rate-converter", "monthly interest rate converter") + " does this, and also turns a "
                 "flat rate into the real one."),
                ("What if I have no spare money?", "Leave it at 0. The order still matters: when one loan ends, its EMI can go to "
                 "the next loan."),
                ("It says my payments will not clear the loans. Why?", "The interest each month is as much as you pay, or more, so "
                 "the debt does not shrink. Pay more each month if you can, or ask the lender about a lower rate or a longer plan."),
                ("Is what I type saved or sent anywhere?", "The sums are done in your browser and nothing you type is sent to us. It is kept on this device only if you choose to save it."),
            ])),
        ],
        sources=[
            ("RBI: Pre-payment Charges on Loans Directions, 2025",
             "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12878"),
            ("RBI: reset of floating interest rate on EMI-based personal loans, 18 August 2023",
             "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12529"),
        ],
        verified=VERIFIED,
    )]
