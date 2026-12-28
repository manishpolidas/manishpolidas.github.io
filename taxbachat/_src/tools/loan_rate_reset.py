"""Floating loan rate changed: what happens to the EMI or the months left? (round 93 F10, English only.)
Script: static/t/loan-rate-reset.js (after t/eq-common.js for dates and t/loan-lib.js for the EMI sums). Tests: tests/loan_rate_reset.json.

Read on www.rbi.org.in on 27 December 2026.
RESET OF FLOATING RATES, Responsible Business Conduct Directions, 2025 (BS_ViewMasDirections.aspx?id=): commercial 13140 paras 349, 350 (updated as on
  1 October 2026); small finance 13108 paras 349, 350; regional rural 13039 paras 370, 371; urban co-operative 13013 para 258; rural co-operative 12987
  paras 310, 311; NBFC 12942 paras 31, 32, applied to housing finance companies by 12939 para 176(3). The text is the same apart from the lender's name:
    (1) "any increase in the EMI / tenor or both ... shall be communicated to the borrower immediately"
    (2) "a bank may, at its option, provide a choice to the borrowers to switch over to a fixed rate"  (so a fixed rate is the lender's option)
    (3) "choice to opt for (i) enhancement in EMI or elongation of tenor or for a combination of both options; and, (ii) to prepay, either in part or in
        full, at any point"; the Note lists the same choices for a rise "due to increase in the reference benchmark". No line gives a right to a LOWER EMI
        after a fall, so the page says "ask".
    (5) "shall ensure that the elongation of tenor in case of floating rate loan does not result in negative amortisation"
    (6) "a statement at the end of each quarter which shall at the minimum, enumerate the principal and interest recovered till date, EMI amount, number of
        EMIs left and annualised rate of interest / APR"
  Not found in the local area bank (13063) or AIFI (12968) text. "Personal loans" (Id=11199, 4 January 2018) are loans to individuals: consumer credit
  including auto loans not for commercial use, education loans, housing loans, and loans for investment in financial assets.
HOW OFTEN, Interest Rates on Advances Directions, 2025: commercial 13149, small finance 13117, local area 13072:
    38 (37 in the other two) "The interest rate under external benchmark shall be reset at least once in three months."
    36 (35) MCLR: "The periodicity of reset shall be one year or lower."
    41 (40) floating term loans that can be prepaid without charge "shall be eligible for switchover to External Benchmark without any charges / fees, except
        reasonable administrative / legal costs"
    33 (32) spread: credit risk premium changes only when "credit assessment undergoes a substantial change"; other parts "once in three years"
  No such gap found for regional rural 13047, urban 13022 or rural 12996 co-operative banks, or NBFCs.
REPO RATE: Id=13775, 4 December 2026: "increase the policy repo rate ... by 50 basis points from 5.50 per cent to 6.00 per cent with immediate effect".
Not read: any lender's own policy; the lender's own limit on the length of a loan."""
from tools.bank_complaint import OMB

SLUG = "loan-rate-reset-checker"
VERIFIED = "2026-12-27"

# ---- RBI figures and paragraphs, quoted in the docstring. VERIFY.md has the row.
RESET = dict(
    ext=3, mclr=12, wait=OMB["wait"],
    # p: paragraph of the EMI / months rule; gap: the bank has RBI's reset gaps; n: name in the letter
    lenders=dict(
        cb=dict(n="commercial banks", p="paragraph 349", gap=1),
        sfb=dict(n="small finance banks", p="paragraph 349", gap=1),
        nbfc=dict(n="finance companies", p="paragraph 31", gap=0),
        hfc=dict(n="housing finance companies", p="paragraph 31 of the directions for finance companies, which applies to them", gap=0),
        rrb=dict(n="regional rural banks", p="paragraph 370", gap=0),
        ucb=dict(n="urban co-operative banks", p="paragraph 258", gap=0),
        rcb=dict(n="state and central co-operative banks", p="paragraph 310", gap=0),
        lab=dict(n="local area banks", p="", gap=1),
    ))
REPO = dict(day="4 December 2026", old="5.50%", new="6.00%")

_md = lambda i: f"https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id={i}"
_n = lambda i: f"https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id={i}"
SRC = [
    ("RBI: Commercial Banks – Responsible Business Conduct Directions, 2025, updated on 1 October 2026, paragraphs 349 and 350", _md(13140)),
    ("RBI: Non-Banking Financial Companies – Responsible Business Conduct Directions, 2025, updated on 1 July 2026, paragraphs 31 and 32", _md(12942)),
    ("RBI: Housing Finance Companies Directions, 2025, paragraph 176", _md(12939)),
    ("RBI: Commercial Banks – Interest Rates on Advances Directions, 2025, paragraphs 33 to 41", _md(13149)),
    ("RBI: what counts as a personal loan (4 January 2018)", _n(11199)),
    ("RBI: change in the repo rate, 4 December 2026", _n(13775)),
]
CSS = (".lr-m{width:100%;font:inherit;min-height:18em}.lr-l{margin:6px 0 0;padding-inline-start:20px}.lr-l li{margin:4px 0}"
       ".tt.lr-t th,.tt.lr-t td{text-align:start;white-space:normal}")


def tools(ui):
    fs, fld, sel, seg, date, opt = ui.fs, ui.fld, ui.sel, ui.seg, ui.date, ui.opt
    form = (
        fs("Your loan now",
           fld("bal", "What you still owe", "The balance in your latest loan statement", "25,00,000")
           + fld("r0", "Old interest rate, % a year", "", "8.5", dec=True)
           + fld("r1", "New interest rate, % a year", "Not told yet? Use the rate you expect", "9", dec=True)
           + fld("mon", "EMIs left before the change", "In months. 15 years is 180", "180")
           + fld("emi", "Your EMI", "Leave blank and we work it out"))
        + fs("Which rule fits",
             sel("co", "Who gave the loan?", [
                 ("cb", "Bank (government, private or foreign)"), ("sfb", "Small finance bank"), ("nbfc", "Finance company (NBFC)"), ("hfc", "Housing finance company"),
                 ("rrb", "Regional rural (gramin) bank"), ("ucb", "Urban co-operative bank"), ("rcb", "State or central co-operative bank"),
                 ("lab", "Local area bank"), ("oth", "Someone else, or not sure")])
             + sel("use", "What is the loan for?", [("home", "Home"), ("veh", "Own vehicle"), ("edu", "Education"), ("per", "Other personal use"), ("biz", "Business")])
             + sel("ty", "How is the rate set?", [
                 ("ext", "Linked to the repo rate or another outside rate"), ("mclr", "Linked to the bank’s own MCLR"),
                 ("old", "Linked to a base rate or other older rate"), ("dk", "It can change, but I don’t know how"), ("fix", "Fixed")], "Look in the sanction letter")
             + seg("chg", "Has the new rate reached your loan?", [("yes", "Yes"), ("no", "No"), ("dk", "Not sure")]))
        + opt("What did the lender tell you?",
              fld("temi", "New EMI the lender told you", "If any")
              + fld("tmon", "New number of EMIs left", "If any")
              + date("ld", "When did your rate last change?", "To see when the next change was due")))
    W = RESET["wait"]
    return [dict(
        slug=SLUG, group="money", order=54, who=["salaried", "home", "biz"],
        name="Loan rate change: EMI or months?",
        title="Repo rate changed, EMI same? Check your loan",
        blurb="Loan rate went up or down but the EMI stayed the same? See how many EMIs are left now, or what the new EMI should be.",
        desc="Repo rate changed but your EMI is the same? See how many EMIs are left at the new rate, what a new EMI would be, and copy a letter to your lender.",
        keywords=["repo rate cut but emi same", "emi not reduced after repo rate cut", "repo rate hike emi", "home loan rate reset", "loan tenure increased", "emi or tenure",
                  "floating rate reset", "emi does not cover interest", "negative amortisation", "rate kam hua emi kam nahi hua"],
        h1="Your loan rate changed: what should happen to the EMI?",
        lede="When a floating rate changes, lenders often keep the EMI the same and change the number of months. So the same EMI can hide a longer loan, or a shorter "
             "one. Enter five numbers from your statement to see both choices, and a letter to send.",
        form=form, script="t/loan-rate-reset.js", scripts=("t/eq-common.js", "t/loan-lib.js"), css=CSS, data=RESET, layout="stack",
        example={"bal": "2500000", "r0": "8.5", "r1": "9", "mon": "180", "co": "cb", "use": "home", "ty": "ext", "chg": "yes"},
        empty="Enter what you owe, the old rate, the new rate and the EMIs left.",
        out_title="EMI or months?",
        next=[("home-loan-prepayment-calculator", "See what paying part of the loan early saves"),
              ("home-loan-balance-transfer-calculator", "Lower rate at another bank? See if moving saves", "en"),  # round-114
              ("loan-prepayment-charge-checker", "Moving the loan or paying early? Check the charge", "en"),
              ("bank-complaint-escalation", "Lender not solving your complaint? Your next step", "en"),
              ("household-budget-planner", "Fit the new EMI in your household budget"),
              ("debt-payoff-planner", "Several loans? See which to clear first", "en")],
        assume="Monthly EMIs, all paid on time, with interest worked out each month on what you still owe. The new rate is taken to stay the same until the end. Your "
               "lender may count days or round a little differently.",
        small="Information, not advice. Not connected with the RBI or any lender.",
        sections=[
            ("A worked example", "<p>Meena owes ₹25,00,000 on her home loan. She has 180 EMIs left at 8.5%, so her EMI is ₹24,618. The rate goes up to 9%.</p>"
             + ui.table(["Her choice", "EMI", "EMIs left", "Interest from now"], [
                 ["Keep the EMI", "₹24,618", "192", "₹22,24,365"], ["Keep the end date", "₹25,357", "180", "₹20,64,200"]], "lr-t")
             + "<p>Her EMI looks the same, but the loan is 12 months longer. Paying ₹739 more a month keeps the end date and costs less in all.</p>"),
            ("When the EMI is too small", "<p>If the rate rises a lot, the EMI may not even cover the month’s interest. Then what you owe grows, and the loan never ends. "
             "RBI says a lender must make sure that a longer loan does not lead to this.</p>"
             "<p>Example: on ₹25,00,000 at 12%, one month’s interest is ₹25,000. An EMI of ₹24,618 is ₹382 short, so the debt grows by ₹382 in the first month.</p>"),
            ("What RBI’s rule gives you", ui.bullets([
                "<b>A choice when the rate goes up.</b> A higher EMI, more months, or a mix of both. You can also pay part or all of the loan early.",
                "<b>News at once.</b> The lender must tell you straight away if the EMI or the number of months goes up.",
                "<b>A statement every quarter.</b> It must show the principal and interest paid so far, the EMI, the EMIs left and the yearly rate.",
                "<b>A fixed rate only if the lender offers one.</b> It may charge for the switch, and must tell you the charge."])
             + "<p>For a rate <b>cut</b>, the text we read does not promise a smaller EMI. Ask for the choice you want in writing.</p>"),
            ("When the rate should change", ui.table(["Loan linked to", "How often the bank must reset it"], [
                ["The repo rate or another outside rate", "At least once in three months"], ["The bank’s own MCLR", "At least once a year. Your agreement gives the gap"]], "lr-t")
             + "<p>This is for commercial, small finance and local area banks. We found no fixed gap for finance companies, or for rural and co-operative banks. Look in your agreement.</p>"
             f"<p>On {REPO['day']} RBI raised the repo rate from {REPO['old']} to {REPO['new']}. Check for any later change. Your own rate is the repo rate plus the lender’s margin.</p>"),
            ("Questions", ui.faq([
                ("The repo rate was cut but my EMI is the same. Is that wrong?", "Not by itself. The months left may have fallen instead. Look at “EMIs left” in your next statement. If neither has changed, ask when your rate resets, and what your loan is linked to."),
                ("Is it better to keep the EMI or the end date?", "The bigger EMI always costs less interest, because the loan ends sooner. The smaller one leaves you more money each month. Pick an EMI you can pay without a new loan."),
                ("My loan is linked to MCLR. Can I move?", "Commercial, small finance and local area banks must let many borrowers move to an outside rate without a fee, except fair paperwork costs. It covers "
                 "floating term loans that you could prepay without a charge. Ask your bank."),
                ("What if the lender does not answer?", f"Complain to it in writing first. If there is no good answer in {W} days, you may be able to go to the RBI Ombudsman, free. Housing finance companies are outside that scheme."),
                ("Is anything I type sent or saved?", "Nothing is sent. Your entries stay in this browser until you press Start again."),
            ])),
        ],
        sources=SRC, verified=VERIFIED,
    )]
