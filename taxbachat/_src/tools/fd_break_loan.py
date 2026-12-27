"""Break the FD or take a loan: the cost of breaking a fixed deposit early against a loan on the FD, a PPF loan or a loan
on a life policy. Script: static/t/fd-break-loan.js, after static/t/dep-common.js (TB.dep.fdFactor, the FD and RD
calculator's own growth sum). See _src/TOOLS.md.

Every rate, penalty, limit and fee is typed by the visitor; the page ships none. Tax is left out of the sum.
Checked in the Income-tax Act, 2025 (Gazette 2025/265620.pdf): section 393(1), Table serial 5(ii), page 400, a bank
deducts TDS on deposit interest above a limit (the page names the rule and links to the FD and RD calculator)."""

VERIFIED = "2026-12-27"
SLUG = "fd-break-or-loan-calculator"
ACT = "https://egazette.gov.in/WriteReadData/2025/265620.pdf"


def tools(ui):
    fld, fs, opt, t = ui.fld, ui.fs, ui.opt, ui.tool
    from tools.fd_rd import CMP

    def months(*a):   # a count, so no "₹24" readout under it
        return ui.fld(*a).replace('<input type="text"', '<input type="text" data-nowords', 1)

    form = (
        fs("Your FD",
           fld("fd_amt", "Amount in the FD", "What you put in", "1,00,000")
           + fld("fd_rate", "Interest rate on the FD, % a year", "On your FD receipt or bank app", "", dec=True)
           + months("fd_len", "Full length, in months", "A 2-year FD is 24 months", "24")
           + months("fd_run", "Time already run, in months", "Since you opened it", "0"))
        + fs("What you need",
             fld("fd_need", "Money you need", "", "50,000")
             + months("fd_mon", "For how many months", "When could you put it back?", "6"))
        + fs("If you break the FD",
             fld("fd_pen", "Penalty, % points off the rate", "Ask your bank. Enter 0 if there is none", "", dec=True)
             + fld("fd_card", "Bank’s rate for the time already run, % a year", "What the bank pays for a shorter FD. Blank: your FD’s own rate", "", dec=True))
        + fs("If you take a loan against the FD",
             fld("l_rate", "Loan or overdraft rate, % a year", "Ask your bank. Often quoted as your FD’s rate plus a little", "", dec=True)
             + fld("l_share", "Share of the FD the bank will lend, %", "Blank: taken as enough", "", dec=True)
             + fld("l_fee", "One-time fee", "", "0"))
        + opt("Compare a PPF loan or a policy loan",
              fld("p_rate", "PPF loan: rate, % a year", "Ask where your PPF account is. Loans are allowed only in some years of the account", "", dec=True)
              + fld("p_max", "PPF loan: most you can borrow", "Blank: taken as enough", "")
              + fld("p_fee", "PPF loan: one-time fee", "", "0")
              + fld("i_rate", "Policy loan: rate, % a year", "Ask your insurer. Not every policy allows a loan", "", dec=True)
              + fld("i_max", "Policy loan: most you can borrow", "Blank: taken as enough", "")
              + fld("i_fee", "Policy loan: one-time fee", "", "0"))
        + opt("More about the FD",
              ui.sel("fd_cmp", "How interest is added", CMP, "Leave it if you are not sure", pick="q")
              + fld("fd_new", "Rate on a new FD for the money left over, % a year", "Blank: your FD’s present rate", "", dec=True))
    )
    example = ui.table(["", "Break the FD", "Loan against the FD"], [
        ["Money you get today", "₹1,07,000 (7% for a year)", "₹50,000"],
        ["What you do with it", "Use ₹50,000, put ₹57,000 in a new FD at 8%", "Use ₹50,000, the FD carries on"],
        ["After 6 months", "₹59,280 in the new FD, and ₹50,000 put back: ₹1,09,280", "₹1,12,000 in the FD"],
        ["Cost", "₹1,12,000 − ₹1,09,280 = <b>₹2,720</b>", "₹50,000 × 10% × 6 ÷ 12 = <b>₹2,500</b>"]])
    return [dict(
        slug=SLUG, group="money", order=48,
        name="Break FD or take a loan calculator",
        blurb="Need money and have an FD? See if breaking it or borrowing against it costs less, on your own bank’s terms.",
        desc="Should you break your FD or take a loan against it? Compare the penalty and lost interest with the loan’s cost, "
             "using your own bank’s rates.",
        keywords=["break fd", "premature fd withdrawal", "fd penalty", "loan against fd", "overdraft against fd", "ppf loan", "loan against policy",
                  "fd todna", "fd close early", "fd todu ya loan lu"],
        h1="Break the FD or take a loan against it?",
        lede="You need money for a while and it is sitting in an FD. Enter the FD, your bank’s penalty and its loan rate. You see which "
             "costs less, by how much, and for how long a loan stays the cheaper way.",
        form=form, script="t/fd-break-loan.js", scripts=("t/dep-common.js",),
        example={"fd_amt": "100000", "fd_rate": "8", "fd_len": "24", "fd_run": "12", "fd_need": "50000", "fd_mon": "6", "fd_pen": "1",
                 "l_rate": "10", "l_share": "90", "fd_cmp": "s"},
        empty="Enter your FD, how much you need and for how long.",
        out_title="Which costs less",
        small="Information, not advice. Not connected with any bank or insurer. Every rate and fee is the one you typed.",
        next=[("fd-rd-calculator", "FD maturity, TDS and tax on the interest"),
              ("emergency-fund-calculator", "Build an emergency fund, so an FD can stay put"),
              ("household-budget-planner", "Find room in your monthly budget to repay"),
              ("gold-loan-calculator", "Have gold at home? A loan on it", "en"),
              ("deposit-insurance-cover-checker", "If the bank fails, is the FD insured?", "en")],  # round-91  # round-85 gold-loan-calculator
        assume="The money is put back, or the loan repaid, in one go at the end of the months you enter. Loan interest is paid as it falls "
               "due. Tax on the FD interest is left out.",
        sections=[
            ("How it works", ui.steps([
                ("If you break it", "The bank pays interest only for the time the FD has run, often at a lower rate and less a penalty. You "
                 "take what you need and the rest goes into a new FD."),
                ("If you borrow", "The FD carries on earning. You pay interest on the loan, plus any fee."),
                ("Compare on the same day", "We go to the day you can put the money back. The cost of breaking is what the FD would have "
                 "been worth, less what you have instead. The cost of the loan is its interest and fee."),
                ("How long you need it for", "Breaking costs you the penalty at once. A loan costs you month by month. So a loan often suits a short "
                 "need, and breaking suits a longer one. The result shows where that changes for you."),
            ])),
            ("A worked example", "<p>₹1,00,000 is in a 24-month FD at 8% simple interest, and 12 months have passed. You need ₹50,000 for 6 "
             "months. The bank’s penalty is 1% and its loan rate is 10%. These are made-up rates, to show the sum.</p>" + example
             + "<p>The loan costs ₹220 less. It stays cheaper if repaid within 7 months; after that, breaking costs less.</p>"),
            ("What to ask before you decide", ui.bullets([
                "<b>Penalty:</b> how much is it, and is it taken off the FD’s rate or the rate for the shorter period?",
                "<b>Part of the FD:</b> can you break only the part you need? If so, enter that part as the amount in the FD.",
                "<b>Loan:</b> what are the rate, the fee and the most you can borrow? Is interest charged only on what you use?",
                "<b>Special FDs:</b> some, such as tax-saver FDs, cannot be broken or borrowed against in the usual way. Ask first.",
                "<b>PPF loan:</b> does the amount you borrow go on earning PPF interest? If not, the loan costs you more than its rate. Add that to the rate you enter.",
                "<b>Policy loan:</b> what happens to the cover if the loan is not repaid?",
            ])),
            ("Questions", ui.faq([
                ("My FD pays interest out every month. Does this work?", "Roughly. Choose “Simple interest” under More about the FD. If you break it, "
                 "the bank may take back some interest it has already paid you, so ask for the exact amount you would get."),
                ("What if I cannot repay the loan?", "The bank can recover it from the FD. You could then lose the interest and pay the loan’s cost too. "
                 "If you are not sure you can repay, compare a longer time."),
                ("Is tax counted?", "No. FD interest is taxable, and a bank can deduct TDS on it above a limit (section 393 of the Income-tax Act, 2025, "
                 f"old section 194A). The {t('fd-rd-calculator', 'FD and RD calculator')} works that out."),
                ("Where do the rates come from?", "From you. Banks differ and change their terms, so we show none. Your FD receipt, bank app or branch will have them."),
            ])),
        ],
        sources=[("Income-tax Act, 2025 (Gazette): section 393(1), Table serial 5(ii), page 400, TDS on bank deposit interest. The bank’s "
                  "penalty, loan rate, limit and fee are the ones you enter", ACT)],
        verified=VERIFIED, who=["salaried", "senior"],
    )]
