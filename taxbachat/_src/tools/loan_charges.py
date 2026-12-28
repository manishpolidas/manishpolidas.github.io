"""Two loan-charge checkers (round 89 E4 and E37, English only): the charge for paying a loan early, and the penalty on a late EMI.
Scripts: static/t/loan-prepay-charge.js, static/t/loan-penal.js (after static/t/eq-common.js for dates).
Tests: tests/prepay_charge.json, tests/penal_charge.json. Results are "looks allowed", "looks not allowed" or "not clear", never a ruling.

Read on www.rbi.org.in on 27 December 2026: the Responsible Business Conduct Directions, 2025, as updated to July or October 2026, for each lender type
(BS_ViewMasDirections.aspx?id=): commercial 13140, small finance 13108, local area 13063, regional rural 13039, urban co-operative 13013, rural
co-operative 12987, All India Financial Institutions 12968, NBFCs including housing finance companies 12942.
  EARLY PAYMENT (commercial banks, paras 352 and 353; the others match except where RULES below differs):
    352 "existing floating rate term loans sanctioned before December 31, 2025 for purposes other than business to individual borrowers ... shall not
        charge pre-payment charges"; rural and regional rural banks: any floating term loan to individuals (paras 312, 372)
    353 "sanctioned or renewed on or after January 01, 2026"; (1) floating, individual, not business: none; (2) floating, business, individuals and
        MSEs: none (small finance, rural co-op, regional rural, Tier 3 urban co-op, NBFC Middle Layer: "sanctioned amount / limit up to 50 lakh";
        Tier 4 urban co-op and NBFC Upper Layer: none at any size; local area banks: no such line); (3) any source of funds, no lock-in;
        (4) mixed-rate loans: "whether the loan is on floating rate at the time of pre-payment"; (5) else the lender's policy, "based on the amount
        being prepaid", for overdrafts "not exceeding the sanctioned limit"; (6) overdraft not renewed; (7) at the lender's instance; (8) "No
        pre-payment charges which have not been disclosed ... shall be charged"; (9) none already waived
    400 "no pre-payment charge levied on microfinance loans" (not in the 12968 text)
  Same text first issued as RBI/2025-26/64, 2 July 2025 (NotificationUser.aspx?Id=12878). Before it, for banks including local area banks: RBI/2019-20/29,
  2 August 2019 (Id=11646). KFS, para 348(5): fees not in the KFS need "explicit consent" (retail and MSME term loans from 1 October 2024).
  LATE PAYMENT (para 351; first issued as RBI/2023-24/53, 18 August 2023, Id=12527): new loans "from April 1, 2024", older "from June 30, 2024"; (1) "shall
    not be levied in the form of 'penal interest' that is added to the rate of interest"; "no further interest computed on such charges"; interest on an
    "unpaid EMI" goes on "at the contracted rate"; note (ii) "only on the amount under default"; (iii) no fresh penal charge on earlier penal charges;
    (4) "no upper limit / cap" but reasonable; (6) disclosed "upfront in the loan agreement and KFS". Not for credit cards, export trade credit or
    foreign currency loans.
Not found or not read: any penal-charge paragraph in the rural co-operative text (12987); older early-payment rule for AIFIs; the 2014 urban co-operative
circular; any lender's own policy. The pages say "not clear" there.
Ombudsman: RBI FAQ on the Integrated Ombudsman Scheme, 2026 (FAQDisplay.aspx?Id=153)."""

VERIFIED = "2026-12-27"
SLUG_PRE = "loan-prepayment-charge-checker"
SLUG_PEN = "loan-penal-charge-checker"

# ---- RBI's dates and limits, each with its paragraph in the docstring. VERIFY.md has the row.
# biz: floating business loans of individuals and MSEs from 2026: "none" no charge at any size, "cap" none up to `cap`, "size" depends on the lender's class, "pol" its policy
# old: floating term loans of individuals before 2026: "per" none unless for business, "any" none for any use, "" not found.  gap: 31 December 2025 is in neither text
RULES = dict(
    newFrom="2026-01-01", gapDay="2025-12-31", cap=5000000, kfs="2024-10-01",
    lenders=dict(
        cb=dict(n="bank", id=13140, old="per", biz="none", p="paragraphs 352, 353 and 400"),
        sfb=dict(n="small finance bank", id=13108, old="per", biz="cap", p="paragraphs 352, 353 and 400"),
        nbfc=dict(n="finance company", id=12942, old="per", biz="size", p="paragraphs 33, 34 and 81"),
        ucb=dict(n="urban co-operative bank", id=13013, old="per", biz="size", gap=1, p="paragraphs 260, 261 and 308"),
        rcb=dict(n="state or central co-operative bank", id=12987, old="any", biz="cap", p="paragraphs 312, 313 and 361"),
        rrb=dict(n="regional rural bank", id=13039, old="any", biz="cap", p="paragraphs 372, 373 and 420"),
        lab=dict(n="local area bank", id=13063, old="per", biz="pol", p="paragraphs 172 and 219"),
        aifi=dict(n="All India Financial Institution", id=12968, old="", biz="none", p="paragraph 31"),
    ))
PENAL = dict(newLoans="2024-04-01", allFrom="2024-06-30", year=365, noRule=["rcb"],
             para=dict(cb="paragraph 351", sfb="paragraph 351", nbfc="paragraph 30", ucb="paragraph 257", rrb="paragraph 369", lab="paragraph 171", aifi="paragraph 30"),
             names={k: x["n"] for k, x in RULES["lenders"].items()})

LENDERS = [("cb", "Bank (government, private or foreign)"), ("nbfc", "Finance company (NBFC) or housing finance company"), ("sfb", "Small finance bank"),
           ("ucb", "Urban co-operative bank"), ("rcb", "State or central co-operative bank"), ("rrb", "Regional rural (gramin) bank"),
           ("lab", "Local area bank"), ("aifi", "National body such as SIDBI or NABARD"), ("oth", "Someone else, or not sure")]
YN = [("yes", "Yes"), ("no", "No"), ("dk", "Not sure")]
NY = [("no", "No"), ("yes", "Yes")]

_md = lambda i: f"https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id={i}"
CBD = "RBI: Commercial Banks – Responsible Business Conduct Directions, 2025, updated on 1 October 2026, "
NBD = "RBI: Non-Banking Financial Companies – Responsible Business Conduct Directions, 2025, updated on 1 July 2026, "
OMB = ("RBI: questions on the Integrated Ombudsman Scheme, 2026", "https://www.rbi.org.in/Scripts/FAQDisplay.aspx?Id=153")
CSS = ".lc-m{width:100%;font:inherit;min-height:17em}.lc-l{margin:6px 0 0;padding-inline-start:20px}.lc-l li{margin:4px 0}.tt.lc-t th,.tt.lc-t td{text-align:start;white-space:normal}"
SMALL = ("Information, not advice, and not a ruling. Not connected with the RBI or any lender. Your loan papers and the lender’s records decide the facts.")
NOBODY = "Money borrowed from a person, a shop or an employer is not covered. For a loan taken through an app, choose the bank or finance company named in the agreement."


def tools(ui):
    fs, fld, sel, seg, date, opt = ui.fs, ui.fld, ui.sel, ui.seg, ui.date, ui.opt
    pre = dict(
        slug=SLUG_PRE, group="money", order=52, who=["salaried", "home", "biz"],
        name="Loan foreclosure charge checker",
        title="Loan foreclosure charge: is it allowed?",
        blurb="Lender asking for a charge to close your loan early? See if RBI’s rules allow it, with a letter you can send.",
        desc="Bank asking for a foreclosure or prepayment charge? See if RBI rules look to allow it for your loan, by lender, use and date, and copy a letter.",
        keywords=["foreclosure charge", "prepayment charge", "prepayment penalty", "loan closing charge", "preclosure charges", "personal loan foreclosure charges",
                  "home loan foreclosure charges", "car loan preclosure", "rbi prepayment rule", "loan jaldi band karne ka charge", "foreclosure charges on business loan"],
        h1="Charged for closing your loan early? Check if it is allowed",
        lede="For many loans, RBI does not let a lender charge you for paying early. Answer a few questions from your loan papers. You see whether the charge "
             "looks allowed, why, and a letter you can copy.",
        form=fs("Your loan",
                sel("lender", "Who gave the loan?", LENDERS)
                + sel("who", "Who took it?", [("ind", "A person, alone or jointly"), ("mse", "A micro or small business"), ("oth", "Any other company or body")])
                + seg("use", "What was it for?", [("per", "Personal or home"), ("biz", "Business")])
                + sel("rate", "What is the interest rate now?", [("flo", "Floating: it can move up or down"), ("fix", "Fixed: it stays the same"), ("dk", "Not sure")],
                      "If the loan is part fixed and part floating, choose what runs today")
                + date("sd", "Date the loan was approved", "Or last renewed, if later")
                + '<div id="lc-size" hidden>'
                + fld("lim", "Loan amount or limit approved", "For a business loan")
                + sel("size", "RBI’s class for this lender", [("dk", "Not sure"), ("top", "NBFC Upper Layer, or Tier 4 co-operative bank"), ("mid", "NBFC Middle Layer, or Tier 3 co-operative bank"),
                                                              ("low", "Any lower class")], "Only for a finance company or urban co-operative bank. Ask the lender") + "</div>")
        + fs("The charge",
             fld("chg", "Charge asked for", "Without GST", "10,000")
             + fld("amt", "Amount you are paying early", "Without the charge", "5,00,000")
             + sel("disc", "Is the charge in your sanction letter and loan agreement?", YN, "Look in the Key Facts Statement too, if you got one", pick="dk"))
        + opt("Special cases",
              fld("pct", "Charge rate in the agreement, %", "To check the sum", "2", dec=True)
              + sel("kind", "Type of loan", [("term", "Loan with EMIs or fixed payments"), ("dem", "Loan payable on demand"), ("od", "Overdraft or cash credit")])
              + seg("ask", "Did the lender ask you to close it early?", NY)
              + seg("wav", "Had the lender waived this charge before?", NY)
              + seg("mic", "Is it a microfinance loan?", NY, "A small loan without security to a low-income household. Your papers will say so")
              + seg("ren", "Overdraft: told them in time you won’t renew, and closing on the due date?", NY)),
        script="t/loan-prepay-charge.js", scripts=("t/eq-common.js",), data=RULES, layout="stack", css=CSS,
        example={"lender": "cb", "who": "ind", "use": "per", "rate": "flo", "sd": "2026-03-10", "chg": "10000", "amt": "500000", "disc": "yes"},
        empty="Enter the date the loan was approved and the charge asked for.",
        out_title="Does the charge look allowed?",
        next=[("bank-complaint-escalation", "The bank will not fix it? Your next step", "en"),
              ("vehicle-loan-prepayment-calculator", "See what paying early saves on a vehicle loan"),
              ("home-loan-prepayment-calculator", "See what paying early saves on a home loan"),
              ("home-loan-balance-transfer-calculator", "Moving a home loan? See if it saves after costs", "en"),  # round-114
              (SLUG_PEN, "Charged a penalty for a late EMI? Check it", "en"),
              ("loan-rate-reset-checker", "Rate changed but the EMI is the same? Check the months left", "en"),  # round-93
              ("digital-loan-app-checker", "Loan from an app? Cancel it in the cooling-off time, or check it", "en"),  # round-93
              ("education-loan-emi-calculator", "Education loan? See the EMI after the course", "en"),  # round-92
              ("bank-mis-selling-refund", "Insurance forced on you with a loan? Check for a refund", "en"),  # round-93
              ("debt-payoff-planner", "Several loans? See which to clear first", "en")],
        assume="You are paying the loan off now, and the answers match your loan papers. The page reads RBI’s rules only. It has not seen your agreement.",
        small=SMALL,
        sections=[
            ("Loans approved or renewed from 1 January 2026", ui.table(["Your floating-rate loan", "Charge for paying early"], [
                ["A person’s loan, not for business", "Not allowed, whichever RBI-regulated lender on this page gave it"],
                ["Business loan of a person, or a micro or small business: from a commercial bank, or a lender in RBI’s top class", "Not allowed"],
                ["Same, from a small finance, regional rural, state or central co-operative bank, or a middle-class lender", "Not allowed if the approved amount is up to ₹50 lakh"],
                ["Any other loan, and most fixed-rate loans", "The lender’s policy decides, but only if the charge is in your papers"],
            ], "lc-t") + "<p>It does not matter where the money comes from, whether you pay a part or all of it, or how soon you pay.</p>"),
            ("Loans approved before that", "<p>For a floating-rate EMI loan to a person, not for business, banks and finance companies still can’t charge you for paying early. "
             "For older business loans and fixed-rate loans we found no such bar, so your agreement matters most.</p>"),
            ("A worked example", "<p>Meena took a floating-rate personal loan from a bank in March 2026. She wants to pay off the last ₹5,00,000. The bank asks for 2%, "
             "which is ₹10,000. The loan is hers, not for business, and floating. So the charge <b>looks not allowed</b>, even though it is in her agreement. "
             "If the rate were fixed, the same charge would look allowed.</p>"),
            ("If the lender insists", ui.steps([
                ("Ask for the reason in writing", "Ask which line of your agreement and which RBI rule it relies on."),
                ("Do not miss an EMI", "Keep paying on time while you argue. A late payment brings its own charges."),
                ("Complain to the lender", "Send the letter from this page to its grievance officer. Keep the complaint number and date."),
                ("Then the RBI Ombudsman", 'If there is no reply in 30 days, or a bad one, you may be able to complain free at <a href="https://cms.rbi.org.in" rel="noopener">cms.rbi.org.in</a>. '
                 "Check there that your lender is covered."),
            ])),
            ("Questions", ui.faq([
                ("How do I know if my rate is floating?", "Look in the sanction letter. A floating rate is linked to something, such as the repo rate, and can be reset. Many car and personal loans are fixed."),
                ("Can the lender call it by another name?", "A closing or foreclosure fee taken because you paid early is still a charge for paying early. Ask for a break-up. Interest due up to the day you pay is separate, and you do owe it."),
                ("What if I already paid it?", "You can still write and ask for it back. Change the letter to say that you paid and when."),
                ("Is a loan from a friend or a shop covered?", NOBODY),
            ])),
        ],
        sources=[(CBD + "paragraphs 352, 353 and 400", _md(13140)), (NBD + "paragraphs 33, 34 and 81", _md(12942)),
                 ("RBI: Pre-payment Charges on Loans Directions, 2025 (2 July 2025)", "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12878"),
                 ("RBI: circular of 2 August 2019 on pre-payment penalty, for older bank loans", "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=11646&Mode=0"), OMB],
        verified=VERIFIED)

    pen = dict(
        slug=SLUG_PEN, group="money", order=53, who=["salaried", "home", "biz"],
        name="Late EMI penalty checker",
        title="Late EMI penalty: is penal interest allowed?",
        blurb="Paid an EMI late and got charged? See which parts look allowed under RBI’s rules, which don’t, and a letter to send.",
        desc="Bank added penal interest on a late EMI? See which charges look allowed under RBI rules, which do not, how much to question, and copy a letter.",
        keywords=["penal interest", "penal charges", "late emi charges", "emi bounce penalty", "interest on penalty", "overdue emi interest", "late payment charges loan",
                  "rbi penal charges rule", "emi late hone par charge", "loan penalty complaint"],
        h1="Penalty on a late EMI: check what the lender added",
        lede="A lender can charge a penalty for a late EMI, but not as extra interest, and not interest on the penalty. Copy the charges from your loan "
             "statement. You see which look allowed, and how much to question.",
        form=fs("The late payment",
                sel("lender", "Who gave the loan?", LENDERS)
                + seg("lt", "What kind of loan is it?", [("loan", "Any ordinary loan"), ("card", "Credit card"), ("fx", "Foreign currency or export")])
                + fld("due", "Amount that was late", "The EMI, or the part not paid", "20,000")
                + fld("days", "Days late", "", "30")
                + fld("rate", "Your loan’s interest rate, % a year", "", "12", dec=True)
                + date("cd", "Date the penalty was charged"))
        + fs("What the lender added",
             fld("pen", "Penalty", "Without GST", "400")
             + sel("how", "How is it shown?", [("sep", "As a separate charge"), ("rate", "As extra interest or a higher rate"), ("dk", "Not sure")])
             + sel("base", "What was it worked out on?", [("due", "Only the late amount, or a fixed sum"), ("all", "The whole loan"), ("dk", "Not sure")])
             + sel("disc", "Is the penalty in your loan agreement?", YN, "Or in the Key Facts Statement", pick="dk")
             + fld("nint", "Interest on the late EMI", "If shown separately")
             + fld("iop", "Interest on the penalty", "If any")
             + fld("pop", "Fresh penalty on an old unpaid penalty", "If any"))
        + opt("Penalty charged before 30 June 2024?", date("ld", "Date you took the loan", "The rules began at different times for old and new loans")),
        script="t/loan-penal.js", scripts=("t/eq-common.js",), data=PENAL, layout="stack", css=CSS,
        example={"lender": "cb", "due": "20000", "days": "30", "rate": "12", "cd": "2026-12-05", "pen": "400", "how": "rate", "base": "due", "disc": "yes", "nint": "197", "iop": "8"},
        empty="Enter the late amount, the days late, the rate, the date and the penalty.",
        out_title="Which charges look allowed?",
        next=[("bank-complaint-escalation", "The bank will not fix it? Your next step", "en"),
              ("emi-calculator", "Check the EMI and the interest in it"),
              (SLUG_PRE, "Asked to pay for closing a loan early? Check it", "en"),
              ("loan-rate-reset-checker", "Rate changed but the EMI is the same? Check the months left", "en"),  # round-93
              ("loan-recovery-agent-checker", "Recovery agent calling at night or using threats? Check the rule", "en"),  # round-93
              ("debt-payoff-planner", "Falling behind on several loans? Plan which to clear first", "en"),
              ("household-budget-planner", "Fit the next EMI in your household budget")],
        assume="Interest on the late EMI is worked out for the days late on a 365-day year. A small gap because your lender counts days or adds interest in another way is ignored.",
        small=SMALL,
        sections=[
            ("What the rule says", ui.table(["What the lender adds", "How it looks"], [
                ["A separate penalty on the late amount, stated in your agreement", "Allowed. RBI sets no upper limit, but it must be reasonable"],
                ["A higher interest rate because you were late", "Not allowed"],
                ["A penalty worked out on the whole loan", "Not allowed. Only the late amount counts"],
                ["Interest on the penalty", "Not allowed"],
                ["A new penalty on an old unpaid penalty", "Not allowed"],
                ["Normal interest on the late EMI, at your loan’s own rate", "Allowed, until you pay it"],
            ], "lc-t") + "<p>This applies to new loans from 1 April 2024, and to older loans from 30 June 2024.</p>"),
            ("A worked example", "<p>Imran pays an EMI of ₹20,000 thirty days late. His loan is at 12% a year. The bank adds:</p>"
             + ui.table(["Added", "Amount", "How it looks"], [
                 ["Interest at 12% for 30 days", "₹197", "Allowed: ₹20,000 × 12% × 30 ÷ 365"],
                 ["“Penal interest” at 2% a month", "₹400", "Not allowed as extra interest"],
                 ["Interest on that penalty", "₹8", "Not allowed"]], "lc-t")
             + "<p>He can question <b>₹408</b>. The bank may answer that a separate penalty was due, so he should ask for its written policy.</p>"),
            ("What to do", ui.steps([
                ("Pay the late EMI first", "Interest runs until you do, and a late payment can hurt your credit record."),
                ("Ask for a break-up", "Ask for each charge, its dates, how it was worked out, and the line in your agreement."),
                ("Send the letter", "Use the lender’s complaint channel. Keep the complaint number and date."),
                ("Then the RBI Ombudsman", 'If there is no reply in 30 days, or a bad one, you may be able to complain free at <a href="https://cms.rbi.org.in" rel="noopener">cms.rbi.org.in</a>. '
                 "Check there that your lender is covered."),
            ])),
            ("What this does not cover", ui.bullets([
                "<b>Credit cards.</b> They have their own rules.",
                "<b>Bounce charges.</b> A fee because a cheque or auto-debit failed is separate. We have not checked a rule for it, so look in your agreement.",
                "<b>State and central co-operative banks.</b> We did not find this rule in RBI’s text for them.",
                "<b>Tax on the penalty.</b> Leave out any GST. Ask the lender why it was added.",
            ])),
            ("Questions", ui.faq([
                ("How big can the penalty be?", "RBI has set no limit. It says the penalty must be reasonable, and not a way to earn more. For a person’s non-business loan it can’t be higher than what others pay for the same default."),
                ("The penalty is not in my agreement. What then?", "RBI says the amount and reason must be stated upfront in the loan agreement and Key Facts Statement. A link to a list on the lender’s website is not enough on its own. Ask the lender to show you the line."),
                ("Is a loan from an app or a person covered?", NOBODY),
            ])),
        ],
        sources=[(CBD + "paragraph 351", _md(13140)), (NBD + "paragraph 30", _md(12942)),
                 ("RBI: Fair Lending Practice – Penal Charges in Loan Accounts (18 August 2023)", "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12527&Mode=0"), OMB],
        verified=VERIFIED)
    return [pre, pen]
