"""What borrowing really costs, two pages (round 84, D1 and D4). English only.

personal-loan-true-cost-calculator: the true yearly rate on a loan-app loan or a "no-cost EMI", once fees, GST on them,
insurance and a lost cash discount are counted. Script static/t/loan-true-cost.js (TB.vehb.solveRate in veh-b-lib.js, on
loan-lib.js). Tests: tests/loan_true_cost.json.
credit-card-minimum-due-calculator: how long a card balance lasts on the minimum due, against a fixed payment and the
payment that clears it in N months. Script static/t/cc-min-due.js (loan-lib.js). Tests: tests/cc_min_due.json.

Every rate, fee and percentage is the visitor's; the numbers in the placeholders and worked examples are made up. The
Reserve Bank's pages could not be opened while building, so what the pages say about its rules is hedged and rbi.org.in is
named in the text, not listed as a source that was checked. Read on 2026-12-27: Income-tax Act, 2025, section 32(b)
(Gazette page 53); Income-tax Rules, 2026, rule 237 Table item 4 (as in tools/credit_card.py).
"""
import tools.sft_report as sft

VERIFIED = "2026-12-27"
LOAN, CARD = "personal-loan-true-cost-calculator", "credit-card-minimum-due-calculator"
LEVEL = {k: lvl for k, _, _, lvl, *_ in sft.ITEMS}   # rule 237 item 4 levels, from the checker that owns them
RBI = '<a href="https://www.rbi.org.in/" rel="noopener">Reserve Bank of India</a>'
NOT_READ = f"We could not open the {RBI}’s rules while making this page, so check the current ones on its site."

ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 32(b), interest on money borrowed for a business "
       "or profession (page 53)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026 (G.S.R. 198(E), 20 March 2026), as first notified: rule 237 Table item 4, credit card bills "
         "(PDF, e-filing portal)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")


def _loan(ui):
    fld, fs, t = ui.fld, ui.fs, ui.tool
    form = (
        fs("What are you checking?",
           ui.seg("kind", "Type of borrowing", [("loan", "A loan paid to me"), ("shop", "Buying on EMI"), ("days", "A loan for a few days")],
                  "“Buying on EMI” is for a no-cost EMI offer; “a few days” is for a loan app you repay in one go"))
        + '<div id="lt-loan">' + fs("Your loan",
            fld("amt", "Loan amount", "If you only know what reached your bank, type that and leave the fees blank", "1,00,000")
            + fld("quo", "Yearly rate you were told, %", "Optional: we compare it with the true rate", "18", dec=True))
        + '</div><div id="lt-shop" hidden>' + fs("Your purchase",
            fld("cash", "Price if you pay in full today", "After any discount you lose by choosing EMI", "28,500")
            + fld("down", "Down payment", "Paid in the shop on day one. Leave blank if none", "0"))
        + '</div><div id="lt-days" hidden>' + fs("Your short loan",
            fld("dgot", "Amount that reached your bank", "After anything the app kept back", "8,000")
            + fld("dback", "Amount to repay", "The full amount on the due date, with every charge", "10,000")
            + fld("ddays", "Number of days", "From the day you get the money to the day you repay", "14"))
        + '</div><div id="lt-emi">'
        + fs("Your instalments",
             fld("emi", "Monthly instalment (EMI)", "The full amount you pay each month, with any tax added to it", "9,168")
             + fld("mon", "Number of instalments", "One a month", "12"))
        + fs("Taken at the start",
             fld("fee", "Processing and other fees, ₹", "Before GST. Cut from the loan or paid on day one", "3,000")
             + fld("gst", "GST on those fees, %", "From your loan papers. Leave blank if the fee includes it", "18", dec=True)
             + fld("ins", "Insurance or add-ons, ₹", "Anything sold with the loan and paid at the start", "2,000"))
        + "</div>"
    )
    worked = ui.table(["Step", "Sum", "Result"], [
        ["Fee with GST", "₹3,000 + 18% of it", "₹3,540"],
        ["Money you really get", "₹1,00,000 − ₹3,540 − ₹2,000 insurance", "₹94,460"],
        ["Total you pay back", "₹9,168 × 12", "₹1,10,016"],
        ["Extra you pay", "₹1,10,016 − ₹94,460", "₹15,556"],
        ["True yearly rate", "The rate at which 12 payments of ₹9,168 repay ₹94,460", "29.12%"]])
    return dict(
        slug=LOAN, group="money", order=13,
        name="Personal loan true cost calculator",
        blurb="The real yearly interest on a loan app, personal loan or no-cost EMI, once fees, insurance and the lost cash "
              "discount are counted.",
        desc="Personal loan true cost calculator: find the real yearly interest on a loan app or no-cost EMI after fees, "
             "GST, insurance and a lost discount.",
        keywords=["loan app interest rate", "real interest rate on loan", "true apr calculator", "apr", "no-cost emi",
                  "no cost emi real interest", "7 day loan app interest", "short term loan app", "processing fee", "personal loan", "hidden charges in loan", "instant loan"],
        h1="Personal loan true cost calculator",
        lede="A loan can cost far more than the rate you were told. Type what you get and what you pay back, and see the "
             "true yearly rate. It works for personal loans, “no-cost” EMI, and loan apps that lend for a few days.",
        form=form, script="t/loan-true-cost.js", scripts=("t/loan-lib.js", "t/veh-b-lib.js"),
        example={"kind": "loan", "amt": "100000", "quo": "18", "emi": "9168", "mon": "12", "fee": "3000", "gst": "18", "ins": "2000"},
        empty="Enter the loan amount, the monthly instalment and the number of instalments.",
        out_title="What it really costs",
        next=[(CARD, "Paying only the minimum on a card? See when it ends"), ("emi-calculator", "The EMI on any loan"),
              ("digital-loan-app-checker", "Loan from an app? Cancel it in the cooling-off time, or check it", "en"),  # round-93
              ("flat-vs-reducing-rate-calculator", "Turn a flat rate into the real rate"),
              ("gold-loan-calculator", "Have gold? See what a loan on it costs", "en")],  # round-85 gold-loan-calculator
        assume="Assumes equal instalments, the first one a month after you get the money, all paid on time. A loan for a "
               "few days is repaid once, on the due date, and a year is 365 days. Late fees and early closing charges are not covered.",
        small="Information, not advice. Not linked to any lender. Every number here is the one you typed.",
        sections=[
            ("How it works", ui.steps([
                ("What you really get", "The loan, less every fee, tax and insurance taken at the start."),
                ("What you pay back", "The monthly instalment times the number of instalments."),
                ("The true yearly rate", "The one rate that links the two. Lenders often call it the APR, the annual "
                 "percentage rate. We find it by trying rates until the instalments fit."),
            ])),
            ("A worked example", "<p>Made-up round figures. You are told 18% a year on ₹1,00,000 for 12 months:</p>" + worked
             + "<p>The 18% is right for the full ₹1,00,000. But you never got the full amount, so the money you did get cost "
             "you about 29% a year.</p>"),
            ("A loan for a few days", "<p>Made-up round figures. A loan app sends you ₹8,000 and wants ₹10,000 back in 14 days.</p>"
             + ui.table(["Step", "Sum", "Result"], [
                 ["Extra you pay", "₹10,000 − ₹8,000", "₹2,000"],
                 ["Cost per ₹100 per day", "₹2,000 ÷ ₹8,000 × 100 ÷ 14", "₹1.79"],
                 ["Simple yearly rate", "₹2,000 ÷ ₹8,000 × 365 ÷ 14", "651.79%"]])
             + "<p>You don’t pay 651% in two weeks: you pay a quarter of what you got. The yearly rate lets you compare it with "
             "other loans. If you keep taking a new loan to repay the old one, the cost really does add up like that.</p>"),
            ("Is a no-cost EMI really free?", "<p>Often there is a catch: you give up a discount, or pay a fee. Say a phone is "
             "₹2,500 a month for 12 months, ₹30,000 in all. If you could have it for ₹28,500 by paying today, the EMI costs "
             "₹1,500 more. That is a true rate of about 9.6% a year.</p><p>If the cash price is also ₹30,000 and there are no "
             "fees, it really is free.</p>"),
            ("Before you say yes", ui.bullets([
                "Ask for the APR and the full list of charges in writing. As we understand it, lenders must give most "
                f"individual borrowers a short key facts sheet with both. {NOT_READ}",
                "Ask if the insurance is optional, and what the loan costs without it.",
                "Compare offers on the true yearly rate and the same number of months, not on the monthly instalment.",
                "On a loan app, find the name of the lender behind it and check it is registered with the Reserve Bank.",
            ])),
            ("Questions", ui.faq([
                ("Why is the true rate so much higher than the fee?", "A 3% fee is paid at once, but you repay the loan bit by "
                 "bit, so you hold the full amount only for the first month. On a short loan, a small fee is a big yearly rate."),
                ("My loan is for a few days. Can I use this?", "Yes. Choose <b>A loan for a few days</b>, then type what "
                 "reached your bank, what you must repay and the number of days."),
                ("Do I save tax on this interest?", "Usually not on personal spending. Interest on money borrowed for your "
                 "business or profession can be deducted from its income (section 32(b), old 36(1)(iii)). For a home, see the "
                 + t("home-loan-tax-calculator", "home loan tax calculator") + "."),
                ("Is anything I type sent anywhere?", "No. It is worked out in this browser. <b>Start again</b> clears it."),
            ])),
        ],
        sources=[ACT], verified=VERIFIED,
    )


def _card(ui):
    fld, fs, t = ui.fld, ui.fs, ui.tool
    form = (
        fs("From your card statement",
           fld("bal", "What you owe now", "The total amount due", "50,000")
           + fld("mr", "Interest a month, %", "Often called finance charges. A yearly rate? Divide it by 12", "3.5", dec=True)
           + fld("gst", "GST on the interest, %", "Shown on your statement. Leave blank to leave it out", "18", dec=True))
        + fs("How your minimum due is worked out",
             ui.seg("how", "The minimum is", [("all", "A share of the whole bill"), ("plus", "All the interest, plus a share of the rest")],
                    "Your card’s terms say which. Not sure? Try both")
             + fld("mp", "That share, %", "", "5", dec=True)
             + fld("low", "Lowest minimum, ₹", "The smallest minimum your card asks for. Blank: we use ₹100", "200"))
        + fs("A better plan",
             fld("fix", "Fixed amount you could pay a month", "Blank: we use your first minimum and keep it the same", "4,000")
             + fld("goal", "Or clear it in this many months", "Blank: 12 months", "12"))
    )
    worked = ui.table(["What you pay each month", "How long", "Interest and GST"], [
        ["Only the minimum, falling as the debt falls", "277 months: 23 years 1 month", "₹1,81,036"],
        ["₹2,604, the first minimum, kept the same", "39 months: 3 years 3 months", "₹51,351"],
        ["₹5,368", "12 months", "₹14,414"]])
    return dict(
        slug=CARD, group="money", order=46,
        name="Credit card minimum due calculator",
        blurb="How long your card debt lasts if you pay only the minimum due, what it costs, and the monthly payment that ends "
              "it sooner.",
        desc="Credit card minimum due calculator: see how long the debt lasts if you pay only the minimum, the interest you "
             "pay, and how to clear it sooner.",
        keywords=["credit card minimum due", "minimum amount due", "paying only minimum due", "credit card interest calculator",
                  "credit card payoff calculator", "credit card debt", "finance charges", "clear credit card bill",
                  "how long to pay off credit card"],
        h1="Credit card minimum due calculator",
        lede="Pay only the minimum due and a card bill can last for years. Type the numbers from your statement to see when it "
             "ends, what it costs, and what to pay each month to finish sooner.",
        form=form, script="t/cc-min-due.js", scripts=("t/loan-lib.js",),
        example={"bal": "50000", "mr": "3.5", "gst": "18", "how": "all", "mp": "5", "low": "200", "goal": "12"},
        empty="Enter what you owe, the monthly interest rate and the minimum due share.",
        out_title="When your card debt ends",
        next=[("credit-card-closure-compensation", "Asked to close the card and it is still open? Money due", "en"),  # round-89 credit-card-closure-compensation
              (LOAN, "Thinking of a loan to clear it? Find its true cost"), ("emi-calculator", "The EMI on any loan"),
              ("emergency-fund-calculator", "Build a cushion so it doesn’t happen again")],
        assume="Assumes no new spending on the card, every payment on time, and a full month’s interest before each payment. "
               "Real cards count interest by the day, so your statement will differ a little. Late fees are left out.",
        small="Information, not advice. Not linked to any bank or card company. Every number here is the one you typed.",
        sections=[
            ("Why the minimum takes so long", "<p>Most of the minimum goes on interest and GST. Only a little comes off what you "
             "owe. Then, as the debt falls, the minimum falls too, so you pay it off ever more slowly.</p><p>Keeping your "
             "payment <b>the same every month</b> fixes this. It costs nothing extra today and can save years.</p>"),
            ("A worked example", "<p>Made-up round figures: you owe ₹50,000 at 3.5% a month, with 18% GST on the interest. The "
             "minimum is 5% of the bill, and never under ₹200.</p>" + worked),
            ("If you can’t pay the full bill", ui.bullets([
                "Stop using this card until it is clear. New spending may be charged interest at once while a bill "
                "is unpaid, so check your card’s terms.",
                "Pay at least the minimum on time, to avoid a late fee and a mark on your credit record.",
                "Pay any extra as soon as you have it. You don’t need to wait for the due date.",
                "Ask your bank if it can turn the debt into a cheaper loan. Check the offer’s real cost with the "
                + t(LOAN, "personal loan true cost calculator") + ".",
            ])),
            ("Questions", ui.faq([
                ("Can the debt grow even if I pay the minimum?", "In the sums here, yes, if the share is smaller than the "
                 "month’s interest and GST. As we understand it, card companies must set the minimum so that this does not "
                 f"happen. {NOT_READ}"),
                ("Which way does my card work out the minimum?", "Look for “minimum amount due” in your card’s most important "
                 "terms and conditions. It may also add fees, EMIs and any amount over your limit."),
                ("Does the tax department see my card bills?", f"The card company reports a year’s bills of {ui.inr(LEVEL['ccc'])} "
                 f"or more paid in cash, or {ui.inr(LEVEL['cco'])} or more paid in other ways (rule 237 of the Income-tax Rules, 2026). "
                 "That is a report, not a tax. See the "
                 + t("high-value-transaction-report-checker", "high-value transaction report checker") + "."),
                ("Is anything I type sent anywhere?", "No. It is worked out in this browser. <b>Start again</b> clears it."),
            ])),
        ],
        sources=[RULES], verified=VERIFIED,
    )


def tools(ui):
    return [_loan(ui), _card(ui)]
