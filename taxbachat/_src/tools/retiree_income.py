"""Retiree monthly income planner: the visitor's own split across SCSS, the Post Office Monthly Income Scheme, RBI floating
rate bonds and bank FDs, as monthly income after tax and a 12-month payout calendar. It recommends no product or split.
Script: static/t/retiree-income.js, after static/t/ssav-calc.js (TB.ssav.scss). Tests: tests/retiree_income.json.

No rate or cap is typed here: SCSS and the monthly scheme come from tools/schemes_save.py (DATA), the bond coupon from
tools/schemes_more.py (RFRB), all for config.RATE_QTR. The FD rate is the visitor's. Deposit insurance: tools/goals.py SRC_DICGC."""
from taxjs import rupees
from tools.goals import SRC_DICGC
from tools.pomis import S_CAP, S_NSI
from tools.schemes_more import RFRB, S_RBI2, S_RBI3
from tools.schemes_save import DATA as SAVE, QUARTER, S_153, S_RATES

VERIFIED = "2026-12-27"
SLUG = "retiree-monthly-income-planner"
INSURED = 500000  # each depositor in each bank, principal and interest: the DICGC page in SRC_DICGC


def tools(ui):
    fld, seg, fs, opt, t = ui.fld, ui.seg, ui.fs, ui.opt, ui.tool
    lk, R = ui.lakh, SAVE["rates"]
    scss, mis = SAVE["scss"], SAVE["mis"]
    data = dict(SAVE, bond=RFRB, insured=INSURED)

    def num(*a, **k):   # an age, so no "₹65" readout under it
        return ui.fld(*a, **k).replace('<input type="text"', '<input type="text" data-nowords', 1)

    form = (
        fs("You",
           fld("ri_corpus", "Money you have to invest", "Type 30l or 30,00,000", "30,00,000")
           + num("ri_age", "Your age", "", "65")
           + num("ri_age2", "Husband’s or wife’s age", "Leave blank if you are planning alone", ""))
        + fs("Your split",
             fld("ri_scss", "Senior Citizens’ Savings Scheme (SCSS), yours", f"Up to {lk(scss['max'])} a person, at 60 or over", "0")
             + fld("ri_scss2", "SCSS, husband or wife", f"Their own account, up to {lk(scss['max'])}", "0")
             + fld("ri_mis", "Post office monthly scheme", f"Up to {lk(mis['single'])} alone, {lk(mis['joint'])} in a joint account", "0")
             + fld("ri_bond", "RBI floating rate bonds", "No upper limit. Locked in for years", "0")
             + fld("ri_fd", "Bank FD that pays out interest", "", "0")
             + fld("ri_fdr", "FD interest rate, % a year", "Ask your bank for its payout FD rate", "", dec=True)
             + seg("ri_fdp", "FD pays you", [("m", "Monthly"), ("q", "Quarterly"), ("y", "Yearly")]))
        + fs("Your tax",
             fld("ri_pen", "Your pension or salary a year", "0 if none", "0")
             + fld("ri_oth", "Your other income a year", "Rent, other interest", "0")
             + seg("regime", "Tax regime", [("new", "New"), ("old", "Old")], p="regime"))
        + opt("Planning as a couple",
              seg("ri_own", "Whose money is it?", [("mine", "All mine"), ("each", "Each puts in their own")],
                  "Income from money you give your spouse is normally taxed as yours")
              + fld("ri_pen2", "Husband’s or wife’s pension a year", "", "0"))
        + opt("Monthly need, and other rates",
              fld("ri_need", "What you need a month from this money", "", "20,000")
              + fld("ri_rs", "SCSS rate, % a year", f"Blank: {R['scss']:g}%, for {QUARTER}", "", dec=True)
              + fld("ri_rm", "Monthly scheme rate, % a year", f"Blank: {R['mis']:g}%, for {QUARTER}", "", dec=True)
              + fld("ri_rb", "RBI bond rate, % a year", f"Blank: {RFRB['rate']:g}%, for {RFRB['rate_for']}", "", dec=True))
    )

    # Worked example, from the same rates the page uses: 15 lakh SCSS, 9 lakh monthly scheme, 6 lakh FD at a made-up 7%.
    q = round(1500000 * R["scss"] / 400)
    m = round(900000 * R["mis"] / 1200)
    f = round(600000 * 7 / 1200)
    year = q * 4 + (m + f) * 12
    return [dict(
        slug=SLUG, rates=True, group="money", also=["schemes", "family"], order=50,
        name="Retiree monthly income planner",
        blurb="Split your retirement money your own way across SCSS, the post office, RBI bonds and FDs, and see each month’s income after tax.",
        desc="How much monthly income will your retirement money give? Try your own split across SCSS, post office, RBI bonds and FDs, "
             "after tax.",
        keywords=["monthly income after retirement", "retirement income", "invest 30 lakh monthly income", "senior citizen monthly income", "scss",
                  "pomis", "post office monthly income", "rbi bonds", "pension from savings", "retirement ke baad har mahine paisa"],
        h1="Retirement money into monthly income",
        lede="Enter what you have and how you would split it. You see what it pays each month after tax, which months are lean, and "
             "whether each amount fits the scheme’s limit.",
        form=form, script="t/retiree-income.js", scripts=("t/ssav-calc.js",), data=data,
        example={"ri_corpus": "3000000", "ri_age": "65", "ri_scss": "1500000", "ri_mis": "900000", "ri_fd": "600000", "ri_fdr": "7",
                 "ri_pen": "300000"},
        empty="Enter your money, your age and how you would split it.",
        out_title="Your monthly income",
        small="Information, not advice. We do not suggest a split or a product. Not connected with any bank, the post office or the RBI.",
        next=[("retirement-path", "Retiring soon: what you will get and what to do", "en"),  # round-90
              ("scss-calculator", "SCSS in detail, with early closing"),
              ("ppf-maturity-choices", "PPF completing 15 years? Your choices and dates", "en"),  # round-104
              ("scss-maturity-choices", "SCSS account maturing? Your choices and dates", "en"),  # round-108
              ("post-office-mis-calculator", "Post office monthly scheme in detail", "en"),
              ("rbi-floating-rate-bonds-calculator", "RBI bonds in detail"),
              ("form-15g-15h-checker", "Stop TDS if your tax is nil"),
              ("central-pension-da-calculator", "Central government pension with the current DR", "en"),
              ("deposit-insurance-cover-checker", "Large FDs? See how much is insured", "en")],  # round-91  # round-86 central-pension-da-calculator
        assume=f"Rates for {QUARTER}, kept the same all year. Only the interest is spent; the money you put in comes back at the end of each term.",
        sections=[
            ("How it works", ui.steps([
                ("You choose the split", "Type an amount for each place. We check it against the limit and leave out anything over it."),
                ("Each pays on its own dates", "SCSS pays in April, July, October and January. The post office scheme pays every month. RBI bonds pay on "
                 "1 January and 1 July. An FD pays as you arrange with the bank."),
                ("Tax comes off", "Interest is added to your income. We work out your tax with it and without it. The difference is the tax on it."),
                ("Then we average", "The year’s interest less the tax, divided by 12, is your monthly figure. The calendar shows the real ups and downs."),
            ])),
            ("A worked example", f"<p>You are 65 with ₹30 lakh and a pension of ₹3 lakh a year. You put ₹15 lakh in SCSS at {R['scss']:g}%. "
             f"The post office scheme gets ₹9 lakh at {R['mis']:g}%. An FD gets ₹6 lakh at 7%. The FD rate is made up, to show the sum.</p>" + ui.bullets([
                 f"SCSS: {rupees(q)} every three months.",
                 f"Post office: {rupees(m)} a month. FD: {rupees(f)} a month.",
                 f"In a year: {rupees(q)} × 4 + {rupees(m + f)} × 12 = {rupees(year)}, or about <b>{rupees(round(year / 12))} a month</b>.",
                 "With that pension there is no tax on it in the new regime.",
                 f"A usual month brings {rupees(m + f)}. April, July, October and January bring {rupees(m + f + q)}."])),
            ("Limits and lock-ins", ui.table(["Where", "Most you can put in", "When you get it back"], [
                ["SCSS", f"{lk(scss['max'])} a person", "5 years. Closing early costs part of the deposit or interest"],
                ["Post office monthly scheme", f"{lk(mis['single'])} alone, {lk(mis['joint'])} jointly", "5 years. Not in the first year; a cut after that"],
                ["RBI floating rate bonds", "No limit", f"{RFRB['tenure']} years. From 60, after {RFRB['lock']['a60']} years; from 70, {RFRB['lock']['a70']}; from 80, {RFRB['lock']['a80']}"],
                ["Bank FD", "No limit", "As you choose. Ask about the penalty for breaking it"]])),
            ("Before you decide", ui.bullets([
                "<b>Keep some money free.</b> Hospital bills do not wait for a term to end.",
                "<b>Prices rise.</b> Most of this income stays the same in rupees, so it buys less each year.",
                f"<b>Bank FDs are insured up to {lk(INSURED)}</b> for each person in each bank, interest included.",
                "<b>A payout FD often pays a little less</b> when you take interest monthly. Use the rate the bank quotes for that.",
            ])),
            ("Questions", ui.faq([
                ("Which split is best?", "We do not pick one. It depends on your needs, your tax and how soon you may want the money. Try a few and compare."),
                ("Can my husband or wife also invest?", f"Yes. Each person has their own {lk(scss['max'])} SCSS limit, if old enough. For the monthly scheme we use one joint account."),
                ("If I put money in my wife’s name, is the tax hers?", "Usually not: income from money you give a husband or wife is normally added to yours. See the "
                 f"{t('whose-income-is-it-clubbing-checker', 'clubbing checker')}."),
                ("Is anything saved or sent?", "No. The sum runs in your browser."),
            ])),
        ],
        sources=[S_RATES[0], S_RATES[2], S_NSI, S_CAP, S_RBI2, S_RBI3, SRC_DICGC, S_153],
        verified=VERIFIED, who=["senior"],
    )]
