"""Credit card hub (credit-card/) and its main feature, the credit card reward calculator
(credit-card-reward-calculator): what one purchase earns back on the visitor's OWN card terms, less any surcharge,
forex markup or fee, the progress to a fee-waiver target and the cost of not paying the bill in full. No bank or card
names and no preset rates: reward rates, point values, caps, fees and interest change and differ by card, so the
visitor types their own. Script: static/t/cc-reward.js. Tests: tests/credit_card.json. CSS prefix: cr-. English only
(round 66). See _src/TOOLS.md.

Read on 2026-12-26 (the tax side links to the pages that work it out; nothing is recomputed here):
  - Income-tax Rules, 2026 (G.S.R. 198(E), 20 March 2026), rule 237(2) Table (local text lines 5727 and 5732):
    item 4, "Payments made by any person against bills raised in respect of one or more credit cards issued to that
    person, in a financial year", reported by the card issuer; levels as in tools/sft_report.py ITEMS (read from
    there, not typed again). Item 8 (line 5747): foreign currency "including ... expense in such currency, through a
    debit or credit card". Section 508 of the Income-tax Act, 2025 (tools/sft_report.py).
  - Rule 159 Table item 1 (local text line 4045): PAN is quoted when "Making an application to any banking company
    ... for issue of a credit card" (tools/pan_quoting.py).
  - Rule 15 (Valuation of perquisites), Table (local text line 721): "The amount of expenses including membership fees
    and annual fees incurred by the employee ... which is charged to a credit card (including any add-on-card)
    provided by the employer" is a perquisite, with no value where the expenses are "wholly and exclusively for
    official purposes" and the conditions of sub-rule (5)(b) are met.
Not found in the Act or Rules, so hedged on the pages: whether reward points or cashback on personal spending are
income (no specific provision found; treated by most as a discount, to verify); whether rewards earned on business
spending are business receipts; whether tax is collected at source on card spends abroad (the page links to the TCS
calculator rather than saying). No interest rate, fee or reward rate is typed anywhere: the visitor enters their own.
"""
import tools.sft_report as sft

VERIFIED = "2026-12-26"
SLUG = "credit-card-reward-calculator"
HUB = "credit-card/"

CATS = [("std", "Everyday shopping, dining, travel"), ("fuel", "Fuel"), ("rent", "Rent through an app or platform"),
        ("util", "Electricity, phone and other utility bills"), ("ins", "Insurance premium"),
        ("tax", "Income tax, GST or another government payment"), ("fx", "In a foreign currency (abroad or online)"),
        ("emi", "Converted to EMI")]
LEVEL = {k: lvl for k, _, _, lvl, *_ in sft.ITEMS}   # rule 237 item 4 levels, from the checker that owns them

CSS = (".cr-warn{border-inline-start:4px solid var(--warn);padding:8px 12px;margin:10px 0}"
       ".cr-hub .tcards a:first-child{border-width:2px}.cr-hub h2{margin-block-start:28px}")

RULES = ("Income-tax Rules, 2026 (G.S.R. 198(E), 20 March 2026): rule 237 Table items 4 and 8, rule 159 Table item 1, "
         "rule 15 Table (perquisites) (PDF, e-filing portal)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")

RELATED = [   # (slug, name, blurb): the hub lists the calculator first, then these existing pages
    (SLUG, "Credit card reward calculator", "Enter a purchase and your own card’s terms: what it earns back, what fees and "
     "forex markup take away, and how close you are to the fee waiver."),
    ("high-value-transaction-report-checker", "High-value transaction report checker",
     "Will your card issuer report this year’s card bills to the tax department?"),
    ("pan-quoting-checker", "PAN quoting checker", "When you must give your PAN, including when you apply for a credit card."),
    ("tcs-calculator", "TCS calculator", "Tax collected at source on money sent or spent abroad, and how you get it back."),
    ("cash-rules-checker", "Cash rules checker", "Limits on paying and receiving cash, and the safer ways to pay."),
    ("ais-matcher", "AIS matcher", "Check what your Annual Information Statement shows against your own records."),
    ("emi-calculator", "EMI calculator", "The monthly instalment and total interest on a loan, before you convert a purchase to EMI."),
    # ---- BEGIN round-84 credit-card-minimum-due-calculator, personal-loan-true-cost-calculator
    ("credit-card-minimum-due-calculator", "Credit card minimum due calculator", "How long the debt lasts if you pay only the "
     "minimum, and the payment that ends it sooner."),
    ("personal-loan-true-cost-calculator", "Personal loan true cost calculator", "The real yearly rate on a loan or a no-cost "
     "EMI, once fees and the lost discount are counted."),
    # ---- END round-84 credit-card-minimum-due-calculator, personal-loan-true-cost-calculator
]


def _tax_side(ui):
    t = ui.tool
    return ui.bullets([
        f"<b>Big card bills are reported.</b> Your card issuer reports the year’s bills you paid in cash from "
        f"{ui.inr(LEVEL['ccc'])}, or paid any other way from {ui.inr(LEVEL['cco'])} (rule 237 of the Income-tax Rules, "
        f"2026). Reported is not taxed: it shows in your AIS. Check yours with the "
        f"{t('high-value-transaction-report-checker', 'high-value transaction report checker')}.",
        "<b>Pay the bill from your bank, not in cash.</b> Cash bills are reported at a much lower level, and a bank "
        f"payment leaves a record. See the {t('cash-rules-checker', 'cash rules checker')}.",
        f"<b>You quote your PAN when you apply for a card</b> (rule 159). See the {t('pan-quoting-checker', 'PAN quoting checker')}.",
        "<b>Spending in a foreign currency.</b> Card spends in a foreign currency are among the foreign currency sales a "
        "dealer reports (rule 237, item 8). Whether tax is also collected at source on them depends on the rules in force "
        f"when you pay: check the {t('tcs-calculator', 'TCS calculator')}.",
        "<b>Rewards and cashback on your own spending</b> are generally treated as a discount on what you bought, not "
        "as income. We found no provision in the Income-tax Act, 2025 or the Rules that taxes them, nor one that "
        "exempts them, so treat this as the common view, not a ruling.",
        "<b>A business or employer card is different.</b> Rewards earned on business spending may be a business "
        "receipt: ask a chartered accountant. Expenses, membership and annual fees on a card your employer pays for "
        "are a taxable perquisite unless wholly for official purposes (rule 15, table of perquisites).",
    ])


def tools(ui):
    fld, fs, sel, seg, opt, chk = ui.fld, ui.fs, ui.sel, ui.seg, ui.opt, ui.chk
    form = (
        fs("The purchase",
           fld("amt", "Purchase amount", "In rupees", "50,000")
           + sel("cat", "What are you paying for?", CATS, "Cards often treat these differently", pick="std"))
        + fs("Your card’s reward terms",
             seg("mode", "How does your card reward you?", [("pts", "Reward points"), ("cb", "Cashback")])
             + fld("pts", "Points you earn", "Per block of spend below", "2", dec=True)
             + fld("per", "For every ₹ spent", "The spend block, often ₹100 or ₹150", "100")
             + fld("pval", "Value of one point, ₹", "What a point is worth when you redeem it", "0.25", dec=True)
             + fld("cb", "Cashback, % of spend", "Only if your card pays cashback", "1", dec=True)
             + chk("excl", "My card gives no rewards on this kind of payment", "Many cards leave out rent, fuel, tax or EMI")
             + fld("cap", "Most rewards on this, ₹", "A monthly or per-purchase cap, if your card has one. Blank is no cap"),
             "From your card’s terms or the rewards page of your bank’s app. We have no preset rates.")
        + fs("What it costs to pay this way",
             fld("fee", "Surcharge or convenience fee, %", "Charged by the card, the platform or the biller. Include any GST on it", "1", dec=True)
             + fld("fx", "Forex markup, %", "Only for foreign currency spends. From your card’s fee schedule", "3.5", dec=True))
        + opt("Annual fee waiver",
              fld("af", "Annual fee, ₹", "What the card charges if you miss the waiver")
              + fld("tgt", "Spend that waives the fee, ₹", "From your card’s terms")
              + fld("sofar", "Spent so far this card year, ₹", "From your statements"))
        + opt("If you do not pay the full bill",
              fld("mrate", "Your card’s monthly interest rate, %", "From your statement or the card’s terms", "", dec=True)
              + fld("mo", "Months you would carry this amount", "", "1"))
    )
    return [dict(
        slug=SLUG, group="money", order=45,
        name="Credit card reward calculator",
        blurb="What a purchase really earns back on your own card: rewards less surcharge, forex markup and fees, "
              "and how close you are to the fee waiver.",
        keywords=["credit card rewards", "reward points value", "credit card cashback", "is it worth paying by credit card",
                  "credit card surcharge", "rent payment by credit card", "pay income tax by credit card",
                  "forex markup", "annual fee waiver", "credit card interest cost"],
        h1="Credit card reward calculator",
        title="Credit card reward calculator: what a purchase earns back",
        desc="Credit card reward calculator: enter a purchase and your own card’s terms to see the reward in rupees, "
             "the % back and what fees take away.",
        lede="Type what you are buying and your own card’s reward rate, point value and fees. See what you really get "
             "back, whether a surcharge wipes it out, and how far you are from the fee waiver. No bank or card is "
             "named and no rates are preset.",
        form=form,
        script="t/cc-reward.js",
        example={"amt": 40000, "cat": "std", "mode": "pts", "pts": 2, "per": 100, "pval": 0.25},
        empty="Enter the purchase amount and your card’s reward terms.",
        out_title="What this purchase earns back",
        css=CSS,
        next=[("high-value-transaction-report-checker", "Will your card issuer report this year’s card bills?"),
              ("pan-quoting-checker", "When you must quote your PAN"),
              ("tcs-calculator", "Spending abroad? The TCS calculator"),
              ("credit-card-minimum-due-calculator", "Paying only the minimum due? See when it ends", "en"),  # round-84 credit-card-minimum-due-calculator
              ("personal-loan-true-cost-calculator", "Is a no-cost EMI really free?", "en"),  # round-84 personal-loan-true-cost-calculator
              ("debt-payoff-planner", "Card dues and other loans: which to clear first", "en")],  # round-84 debt-payoff-planner
        assume="Rewards are worked on full spend blocks (₹250 at 2 points per ₹100 earns 4 points), as most cards do; "
               "check yours. Interest is a rough figure: your rate times the months, with no compounding, GST or late fee.",
        small="Information, not advice. Not affiliated with any bank or card network. Every rate here is the one you typed.",
        sections=[
            ("Pay the full bill by the due date", "<p>Rewards are worth a fraction of what you spend. Card interest, if "
             "you carry a balance, is charged on the whole purchase, usually from the purchase date, and quickly costs "
             "more than any reward. If you would not pay this bill in full, the rewards are not worth having. Enter your "
             "card’s monthly rate under <i>If you do not pay the full bill</i> to see the cost.</p>"),
            ("Paying tax or rent by card for points", ui.bullets([
                "A surcharge or convenience fee of even 1% is more than many cards pay back. Compare the fee with the "
                "effective % back above before you pay.",
                "Never pay income tax or GST by card just for the points if a fee is charged and the result above is a loss.",
                "Many cards give no points, or reduced points, on rent, fuel, tax, insurance, utilities or EMI. Tick "
                "<i>My card gives no rewards</i> if yours does.",
            ])),
            ("Your card and your tax", _tax_side(ui) + f'<p>More on cards: <a href="{ui.BASE}credit-card/">credit card: '
             'rewards, costs and tax</a>.</p>'),
            ("Questions", ui.faq([
                ("Why does it ask for my own card’s rates?", "Reward rates, point values, caps and fees change often and "
                 "differ card by card. A preset rate would be out of date or wrong for your card."),
                ("Are credit card rewards taxable?", "On your own personal spending they are generally treated as a "
                 "discount, not income; we found no rule in the Act either way. Rewards on business spending may be "
                 "business income. Ask a chartered accountant if the amounts are large."),
                ("Is anything I type saved or sent?", "No. It is worked out in this browser and is not sent anywhere."),
            ])),
        ],
        sources=[sft.ACT, RULES], verified=VERIFIED,
    )]


def pages(ui):
    E, t = ui.E, ui.tool
    cards = "".join(f'<a href="{ui.BASE}{s}/"><b>{E(n)}</b><span>{E(b)}</span></a>' for s, n, b in RELATED)
    body = (
        f'<article class="bp cr-hub">{ui.crumb((ui.BASE + "calculators/", "Calculators"), (None, "Credit card"))}'
        f'<h1>{ui.nw("Credit card: rewards, costs and tax")}</h1>'
        '<p class="lede">What a card purchase really earns you, what surcharges, forex markup and interest take away, and '
        'what the tax department sees. Information, not advice. Not affiliated with any bank.</p>'
        f'<h2>Calculators and checkers</h2><div class="tcards">{cards}</div>'
        '<h2>Before you chase rewards</h2>' + ui.bullets([
            "Pay the full bill by the due date. Interest on a carried balance costs more than any reward.",
            "Compare any surcharge or convenience fee with what your card pays back. A fee often wipes out the reward.",
            "Check your own card’s terms for what earns no points, the caps and the fee-waiver spend.",
        ])
        + '<h2>Your card and your tax</h2>' + _tax_side(ui)
        + f'<p class="small">Sources: <a href="{E(RULES[1])}" rel="noopener">{E(RULES[0])}</a>; '
          f'<a href="{E(sft.ACT[1])}" rel="noopener">{E(sft.ACT[0])}</a>. Checked on 26 December 2026.</p></article>')
    return [dict(rel=HUB, title=f"Credit card rewards, costs and tax, {ui.C.FY_LABEL} | {ui.C.SITE_NAME}",
                 desc=f"Credit card rewards, surcharges, forex markup and the tax side for {ui.C.FY_LABEL}: a reward "
                      "calculator on your own card’s terms, plus what gets reported.",
                 body=body, css=CSS)]
