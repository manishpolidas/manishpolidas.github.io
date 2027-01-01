"""Planning calculators with the tax angle: retirement corpus, goal savings, emergency fund, life cover,
inflation and the Cost Inflation Index, and FD vs debt fund vs arbitrage fund. Scripts: static/t/goal-*.js,
which share static/t/goal-common.js. See _src/TOOLS.md."""
import config as C  # noqa: E402
import taxjs  # noqa: E402

VERIFIED = "2026-12-08"

# Shared by every planning page: labels that switch between "you" and "your parent", and the tax lists.
CSS = (
    "#tf .goal-pa{display:none}#tf.goal-parent .goal-pa{display:inline}#tf.goal-parent .goal-me{display:none}"
    ".goal-tax h3{font-size:15px;font-weight:600;margin:18px 0 0}.goal-tax .bullets{font-size:14px;margin-top:6px}"
    ".goal-tax .bullets li{margin:5px 0}"
    ".goal-if-past,.goal-if-cii,.goal-if-pidx{display:none}"
    "#tf.goal-m-past .goal-if-past,#tf.goal-m-cii .goal-if-cii{display:block}"
    "#tf.goal-m-past .goal-if-fwd,#tf.goal-m-cii .goal-if-fwd{display:none}"
    "#tf.goal-s-cii .goal-if-pidx{display:block}#tf.goal-s-cii .goal-if-prate{display:none}"
)

SRC_ACT = ("Income-tax Act, 2025 on India Code", "https://www.indiacode.nic.in/")
SRC_DICGC = ("Deposit Insurance and Credit Guarantee Corporation: FAQs (₹5 lakh a depositor in each bank)",
             "https://www.dicgc.org.in/FAQs")
SRC_AMFI = ("AMFI: tax regime for mutual funds (specified mutual funds, equity-oriented funds)",
            "https://www.amfiindia.com/investor/knowledge-center-info?zoneName=TaxRegimeForMutualFunds")
SRC_MEMO = ("Memorandum explaining the Finance Bill, 2025: life insurance and ULIPs (indiabudget.gov.in)",
            "https://www.indiabudget.gov.in/budget2025-26/doc/memo.pdf")
SRC_LIFE = ("TaxGuru: taxation of life insurance policies (10% and 20% tests, ₹5 lakh and ₹2.5 lakh limits, 2% TDS)",
            "https://taxguru.in/finance/taxation-life-insurance-policies-income-tax-act.html")
SRC_TDS = ("Income Tax Department: TDS on interest, section 393 of the Income-tax Act, 2025",
           "https://www.incometaxindia.gov.in/w/section-393-6")
SRC_RATES = ("Ministry of Finance office memorandum of 31 December 2026: small savings rates unchanged for January to March "
             "2027", "https://dea.gov.in/files/budget_division_documents/Revision_of_interest_rates_for_Small_Savings_Schemes_for_Q4_2026-27.pdf")
SRC_NPS = ("PIB, 19 December 2025: key amendments to the PFRDA exit and withdrawal regulations for NPS (copy on TaxGuru)",
           "https://taxguru.in/?p=1012127")
SRC_PFRDA = ("Pension Fund Regulatory and Development Authority", "https://www.pfrda.org.in/")
SRC_EPF = ("Report: government ratifies 8.25% EPF interest for 2025-26 (ThePrint, June 2026)",
           "https://theprint.in/economy/govt-ratifies-8-25-pc-epf-interest-rate-for-fy26-to-be-credited-this-month/2963099/")
SRC_RBI = ("RBI Annual Report 2025-26: CPI inflation of 4.6% in 2024-25 and 2.1% in 2025-26",
           "https://rbi.org.in/Scripts/AnnualReportPublications.aspx?Id=1463")
SRC_ITD = ("Income Tax Department", "https://incometaxindia.gov.in/")


def _two(me, pa):
    """A label that reads one way for you and another for a parent (goal-retirement.js switches them)."""
    return f'<span class="goal-me">{me}</span><span class="goal-pa">{pa}</span>'


def _retirement(ui):
    fld, seg, chk, fs, opt = ui.fld, ui.seg, ui.chk, ui.fs, ui.opt
    form = (
        fs("Whose retirement",
           seg("who", "Planning for", [("me", "Me"), ("parent", "A parent")],
               "For a parent, use their age, spending and savings")
           + fld("age", _two("Your age", "Your parent's age"), "", "35")
           + fld("retire", _two("Age you plan to retire", "Age they retire, or retired"),
                 "Already retired? Enter the age they stopped work", "60", val="60")
           + fld("life", "Plan until age", "Plan for longer than you expect to live", "85", val="85")
           + fld("spend", _two("Your monthly expenses today", "Their monthly expenses today"),
                 "What the home spends now, leaving out savings and EMIs that end before retirement", "50,000"))
        + fs("Assumptions",
             fld("infl", "Inflation a year, %", "Prices rose 4.6% in 2024-25 and 2.1% in 2025-26; 6% is a cautious "
                 "long-run figure", "6", dec=True, val="6")
             + fld("r1", "Return before retirement, %", "What savings might earn a year: an assumption, not a promise",
                   "10", dec=True, val="10")
             + fld("r2", "Return after retirement, %", "Usually lower, as the money moves somewhere safer", "7",
                   dec=True, val="7"))
        + fs(_two("What you have saved", "What they have saved"),
             fld("epf", "EPF balance", "From the EPFO passbook", "0")
             + fld("nps", "NPS balance", "Tier I, from your statement", "0")
             + fld("ppf", "PPF balance", "", "0")
             + fld("oth", "Other savings for retirement", "Mutual funds, shares, FDs, gold", "0"))
        + opt(_two("What you keep putting in", "What they keep putting in"),
              fld("epfm", "EPF each month", "Your share and your employer's", "0")
              + fld("npsm", "NPS each month", "", "0")
              + fld("ppfy", "PPF each year", "Up to ₹1.5 lakh", "0")
              + fld("othm", "Other saving each month", "SIPs and the like", "0")
              + chk("npsgov", "NPS through a government job", "Government subscribers buy an annuity with at least "
                    "40% of NPS; others with 20%")
              + fld("epfr", "EPF interest, %", "8.25% for 2025-26", "8.25", dec=True, val="8.25")
              + fld("ppfr", "PPF interest, %", f"7.1% for {C.RATE_QTR['label']}", "7.1", dec=True, val="7.1"),
              "Optional: monthly saving and rates")
    )
    how = ui.steps([
        ("Your expenses when you retire", "Today's monthly spending grows with inflation until you stop work: ₹50,000 "
         "at 6% for 25 years becomes about ₹2,14,600 a month."),
        ("The corpus that pays for them", "Each year's spending, rising with prices, is taken out at the start of the "
         "year while the rest keeps earning the after-retirement return. The corpus is the sum that does this and "
         "runs out exactly at the age you plan until."),
        ("What your savings will grow to", "EPF at its declared rate, PPF at its current rate, and NPS and other "
         "savings at your return before retirement, plus what you keep putting in. EPF money follows the EPF rule: "
         "each month's money earns from the month after it goes in, and the interest is added once a year. NPS "
         "money goes in at the end of each month, as on the NPS calculator; other savings at the start of every "
         "month."),
        ("The gap, and the saving that closes it", "The gap divided by what ₹1 saved at the start of every month "
         "grows to by retirement gives the extra monthly saving. Or the gap, discounted back, is the lump sum to put "
         "away today."),
    ])
    example = (
        "<p>Asha is 35, spends ₹50,000 a month and wants to retire at 60 and plan until 85, assuming 6% inflation, "
        "10% returns before retirement and 7% after.</p>"
        + ui.bullets([
            "Her expenses at 60: ₹50,000 × 1.06<sup>25</sup> = ₹2,14,594 a month, or ₹25,75,122 in the first year.",
            "To pay that for 25 years, rising 6% a year while the rest earns 7%, she needs 22.39 years' expenses at 60: "
            "<b>₹5.76 crore</b>.",
            "Her savings: EPF ₹5 lakh plus ₹10,000 a month at 8.25% grows to ₹1.31 crore; NPS ₹2 lakh plus ₹5,000 a "
            "month at 10%, put in at each month's end, to ₹83.3 lakh; PPF ₹3 lakh plus ₹1.5 lakh a year at 7.1% to ₹1.2 crore; other savings of "
            "₹4 lakh to ₹43.3 lakh. Together, ₹3.77 crore.",
            "The gap is ₹1.99 crore. Saving <b>₹16,037 a month</b> more from now, at 10%, closes it.",
            "At 60, 60% of her NPS (₹50 lakh) can come out tax-free; she may take another 20% (₹16.7 lakh) in cash, "
            "but that part is taxed at her slab rate, and at least 20% buys a pension that is taxed every year.",
        ]))
    rules = ui.bullets([
        f"<b>EPF</b> is tax-free when you withdraw it after five years of continuous service, counting jobs whose PF "
        f"you transferred. Interest on your own contributions above ₹2.5 lakh a year is taxed each year. "
        f"{ui.brk('epf-withdrawal-after-five-years', 'EPF after five years')}.",
        f"<b>PPF</b> is tax-free: deposits count for 80C (now section 123) in the old regime, and the interest and "
        f"the maturity amount are exempt in both regimes. {ui.brk('ppf', 'PPF')}.",
        "<b>NPS at retirement.</b> Since PFRDA changed its exit rules in December 2025, a non-government subscriber "
        "can take up to 80% of the corpus as cash and must buy an annuity with at least 20%; a government "
        "subscriber can take up to 60%. A corpus of ₹8 lakh or less can be taken out in full. The tax law has not "
        "followed: only 60% of the corpus is tax-free, so cash above that is taxed at your slab rate in the year you "
        f"take it. {ui.brk('nps-lump-sum-at-60', 'NPS lump sum')}.",
        "<b>Annuities and pensions</b> are taxed at your slab rate every year. A pension from a former employer is "
        "taxed as salary, with the standard deduction; an annuity bought from an insurer is not salary.",
        "<b>Mutual funds and shares:</b> long-term gains on equity funds and shares are taxed at 12.5% above ₹1.25 "
        "lakh a year, short-term ones at 20%. Gains on debt funds bought from 1 April 2023 are taxed at your slab "
        "rate, however long you hold them.",
        "<b>Interest</b> from FDs, the Senior Citizens' Savings Scheme and bonds is taxed at your slab rate. At 60 "
        "and over, the old regime lets you deduct up to ₹50,000 of bank and post office interest "
        f"({ui.brk('deposit-interest-for-seniors-80ttb', '80TTB')}).",
        "<b>Withdrawals of your own money aren't income.</b> In retirement you are taxed on what your savings earn, "
        "not on what you take out. Under the new regime a resident pays no tax on taxable income up to ₹12 lakh a "
        "year, other than capital gains taxed at special rates.",
    ])
    parent = ui.bullets([
        "Money you give a parent is a gift from a relative: it isn't taxed for them, and the income it earns in "
        f"their name is theirs, not yours, so it is often taxed at a lower slab. "
        f"{ui.brk('invest-in-your-parents-names', 'Investing through your parents')}.",
        "At 60 or over they can put up to ₹30 lakh into the Senior Citizens' Savings Scheme, which pays 8.2% for "
        f"{C.RATE_QTR['label']}, quarterly. The interest is taxable. "
        f"{ui.brk('senior-citizens-savings-scheme', 'SCSS')}.",
        "Banks cut no TDS on a senior's interest until it passes ₹1 lakh a year from that bank, and a Form 121 "
        f"declaration (the old 15H) stops it when their tax will be nil. {ui.brk('form-15g-15h', 'Form 121')}.",
        f"Health insurance you pay for them can come off your income in the old regime "
        f"({ui.brk('parents-health-insurance-80d', '80D for parents')}). Medical costs rise faster than most prices, "
        "so keep some of their money easy to reach.",
        f"Use the {ui.tool('senior-citizen-tax-calculator', 'senior citizen tax calculator')} for their tax this "
        f"year and the {ui.tool('parents-tax-planner', 'parents tax planner')} to see what moving money to them "
        "saves.",
    ])
    mistakes = ui.bullets([
        "<b>Leaving out inflation.</b> ₹50,000 a month today is about ₹2.15 lakh a month in 25 years at 6%.",
        "<b>Planning until 75.</b> Many people live into their late 80s; running out early is worse than leaving "
        "money behind.",
        "<b>Using the same return after retiring.</b> Money you need soon belongs somewhere steadier, which usually "
        "earns less.",
        "<b>Counting all of NPS as tax-free cash.</b> Only 60% is tax-free, and at least 20% (40% for government "
        "subscribers) must buy a pension.",
        "<b>Counting your home.</b> You still need somewhere to live; count it only if you plan to sell or rent it "
        f"out (a {ui.brk('reverse-mortgage', 'reverse mortgage')} is another route).",
        "<b>Spending EPF on a job change.</b> Withdrawing it early can make it taxable and leaves less to compound.",
    ])
    faq = ui.faq([
        ("Is 6% inflation right?", "Nobody knows. Consumer prices rose 4.6% in 2024-25 and 2.1% in 2025-26, but "
         "over 25 years a cautious plan assumes more, because medical and service costs often rise faster. Try 5% "
         "and 7% to see how much the answer moves."),
        ("Is the NPS lump sum tax-free?", "Up to 60% of the corpus is. Since December 2025 a non-government "
         "subscriber may take up to 80% as cash, but under the tax law as it stands the slice from 60% to 80% is "
         "taxed at your slab rate in the year you take it. Government subscribers can take up to 60%."),
        ("Do I pay tax when I take money out of my savings?", "Not on your own money coming back to you. You pay tax "
         "on the interest, pension and gains it earns, each under its own rule. EPF and PPF withdrawals are "
         "tax-free."),
        ("Which regime suits a retiree?", "The new regime charges nothing on taxable income up to ₹12 lakh for a "
         "resident, which suits most retirees. The old regime can still win with large deductions such as 80TTB (now section 153) "
         f"and 80D (section 126). Compare them in the {ui.tool('old-vs-new', 'old vs new regime calculator')}."),
        ("What if my parent has already retired?", "Choose A parent and enter the age they retired, or any age "
         "below their age now. The calculator works out what they need from today and, if their savings fall "
         "short, the monthly support that would fill the gap this year, rising with prices."),
    ])
    return dict(
        slug="retirement-corpus-calculator", rates=True,
        group="money",
        also=["family"],
        order=30,
        name="Retirement corpus calculator",
        blurb="How much you, or a parent, need to retire, the gap, the monthly saving that closes it, and how EPF, "
              "PPF, NPS and funds are taxed.",
        keywords=["retirement", "corpus", "pension", "nps", "epf", "ppf", "annuity", "parents", "fire", "retire"],
        h1="Retirement corpus calculator",
        lede="Find the corpus you need at retirement, what your EPF, NPS, PPF and other savings will grow to, and the "
             "monthly saving that closes the gap. It also shows how each source is taxed when you draw it, and can "
             "plan a parent's retirement.",
        form=form,
        scripts=("t/goal-common.js", "t/grow-lib.js"),
        script="t/goal-retirement.js",
        css=CSS,
        example={"age": "35", "spend": "50000", "epf": "500000"},
        related=["nps-lump-sum-at-60", "epf-withdrawal-after-five-years", "ppf", "nps-extra-50000", "epf-and-vpf",
                 "senior-citizens-savings-scheme", "deposit-interest-for-seniors-80ttb",
                 "higher-basic-exemption-for-seniors", "commuted-pension", "invest-in-your-parents-names"],
        sections=[
            ("How it works", how),
            ("A worked example", example),
            ("How each source is taxed when you draw it", rules),
            ("Planning for a parent", parent),
            ("Common mistakes", mistakes),
            ("Questions", faq),
        ],
        assume="Works in whole years: each year's expenses come out at the start of the year. Inflation and returns "
               "are assumptions you can change; nothing here is guaranteed.",
        sources=[SRC_NPS, SRC_PFRDA, SRC_EPF, SRC_RATES, SRC_RBI, SRC_ACT, SRC_ITD],
        verified=VERIFIED,
        out_title="Your retirement",
        who=["salaried", "senior", "parents"],
    )


def _goal(ui):
    fld, sel, chk, fs = ui.fld, ui.sel, ui.chk, ui.fs
    goals = [("edu", "Child's higher education"), ("wed", "A wedding"), ("home", "Home down payment"),
             ("car", "A car"), ("trip", "Travel"), ("other", "Something else")]
    form = (
        fs("Your goal",
           sel("goal", "Saving for", goals, pick="edu")
           + fld("cost", "What it costs today", "In today's prices", "20,00,000")
           + fld("years", "Years from now", "When you'll need the money", "10", dec=True)
           + fld("have", "Already saved for it", "", "0")
           + chk("girl", "It's for a daughter under 10", "To include Sukanya Samriddhi"))
        + fs("Assumptions",
             fld("infl", "Price rise for this goal a year, %", "Blank uses our starting figure: education 8%, a wedding, "
                 "a home or travel 6%, a car 5%", "8", dec=True)
             + fld("ret", "Return on your savings a year, %", "Blank uses 6.5% for goals up to 3 years away, 8% up to 7 "
                   "years and 10% beyond", "10", dec=True))
    )
    how = ui.steps([
        ("What it will cost then", "Today's cost rises by the goal's own price rise every year: ₹20 lakh of college "
         "fees at 8% a year costs about ₹50.4 lakh in 12 years."),
        ("What you have already grows", "Anything saved for the goal grows at your expected return until the date."),
        ("The gap", "Cost then, less what your savings will be worth then."),
        ("The monthly saving or lump sum", "The monthly saving, made at the start of each month, that grows to the gap "
         "at your expected return; or the single sum to put away today."),
    ])
    example = (
        "<p>Ravi's daughter is 6. A four-year degree costs ₹20 lakh today and she will start in 12 years. He has ₹2 "
        "lakh put aside. With the starting figures, fees rise 8% a year and his savings earn 10%.</p>"
        + ui.bullets([
            "Cost in 12 years: ₹20,00,000 × 1.08<sup>12</sup> = ₹50,36,340.",
            "His ₹2 lakh grows to ₹2,00,000 × 1.10<sup>12</sup> = ₹6,27,686.",
            "Still to find: ₹44,08,655. Saving <b>₹16,310 a month</b> for 144 months does it, or ₹14,04,733 put away "
            "today.",
            "Because she is under 10, a Sukanya Samriddhi account can take up to ₹1.5 lakh a year at 8.2% tax-free, "
            "and half of it can be taken out for her education once she turns 18 or passes Class 10. In the old regime that ₹1.5 lakh also cuts "
            "his taxable income under 80C (now section 123).",
        ]))
    starting = ui.bullets([
        "<b>Education, 8% a year.</b> College fees, especially for private and overseas courses, have often risen "
        "faster than prices in general. Check the fees of the course you have in mind.",
        "<b>A wedding, 6%.</b> Roughly the rise in prices in general.",
        "<b>A home down payment, 6%.</b> Home prices vary a lot by city and year; check prices where you want to buy.",
        "<b>A car, 5%. Travel, 6%.</b> Fares abroad also move with the rupee.",
        "<b>Returns: 6.5% up to three years, 8% up to seven, 10% beyond.</b> Money you need soon belongs in deposits "
        "or debt funds; only a long goal can ride out the falls in shares.",
        "All of these are our assumptions, not forecasts. Consumer prices in general rose 4.6% in 2024-25 and 2.1% "
        "in 2025-26.",
    ])
    where = ui.bullets([
        f"<b>Sukanya Samriddhi</b> for a daughter under 10: 8.2% for {C.RATE_QTR['label']}, tax-free in both "
        f"regimes, and 80C in the old. Deposits run 15 years; half can be withdrawn for her education once she turns 18 or passes Class 10, and "
        f"the account matures 21 years after opening. {ui.brk('sukanya-samriddhi', 'Sukanya Samriddhi')}, "
        f"{ui.tool('sukanya-samriddhi-calculator', 'Sukanya Samriddhi calculator')}.",
        f"<b>PPF</b>: 7.1% for {C.RATE_QTR['label']}, tax-free, 80C in the old regime; 15-year term, partial "
        f"withdrawals from the seventh year. {ui.brk('ppf', 'PPF')}, {ui.tool('ppf-calculator', 'PPF calculator')}.",
        f"<b>ELSS</b>: equity funds with a three-year lock-in that count for 80C in the old regime. Long-term gains "
        f"above ₹1.25 lakh a year are taxed at 12.5%. {ui.brk('elss', 'ELSS')}, "
        f"{ui.tool('elss-calculator', 'ELSS calculator')}.",
        f"<b>Equity funds</b> for goals five or more years away: the first ₹1.25 lakh of long-term gains each year "
        f"is tax-free ({ui.brk('ltcg-exemption-on-shares', 'the ₹1.25 lakh exemption')}), so selling a little each "
        f"year before the goal keeps the tax down.",
        f"<b>Deposits and debt funds</b> for near goals. FD interest is taxed every year at your slab rate; a debt "
        f"fund's gain is taxed at your slab rate only when you sell. Compare them in the "
        f"{ui.tool('fd-vs-debt-fund-calculator', 'FD vs debt fund calculator')}.",
        f"Borrowing for education instead? Interest on an education loan comes off your income for eight years in "
        f"the old regime ({ui.brk('education-loan-interest-80e', '80E')}).",
    ])
    mistakes = ui.bullets([
        "<b>Saving for today's price.</b> ₹20 lakh of fees today is about ₹50 lakh in 12 years at 8% a year.",
        "<b>Keeping a near goal in shares.</b> A fall in the last year or two can leave you short; move to safer "
        "savings as the date comes close.",
        "<b>Keeping a far goal in a savings account.</b> After tax and inflation it shrinks.",
        "<b>Locking money in past the date.</b> PPF runs 15 years, ELSS three, Sukanya Samriddhi until she turns 18 or passes "
        "Class 10 for the first withdrawal.",
        "<b>Counting 80C twice.</b> PPF, ELSS, Sukanya Samriddhi, EPF, life cover and tuition fees all share one "
        "₹1.5 lakh limit, and only in the old regime.",
    ])
    faq = ui.faq([
        ("Is 8% right for education costs?", "It is a starting point. Look up today's fees for the course and "
         "college you have in mind, and how much they have risen in recent years, and type your own figure."),
        ("A monthly saving or a lump sum?", "A lump sum put away today needs less money in all, because it grows for "
         "longer. A monthly saving suits money that comes from your pay. Many people do both."),
        ("I'm in the new regime. Do PPF and Sukanya Samriddhi still help?", "Yes: there is no 80C deduction, but the "
         "interest and the maturity amount stay tax-free, which beats a deposit whose interest is taxed every year."),
        ("What about a child plan from an insurer?", "It mixes cover and saving. Its maturity is tax-free only if "
         "the premium stays within 10% of the sum assured and within the yearly premium limits; the "
         f"{ui.tool('life-insurance-cover-calculator', 'life insurance cover calculator')} explains the rules."),
    ])
    return dict(
        slug="goal-savings-calculator", rates=True,
        group="money",
        order=32,
        name="Goal savings calculator",
        blurb="What a goal will cost when you need it, the monthly saving or lump sum that gets you there, and "
              "tax-efficient places to save.",
        keywords=["goal", "sip", "education", "wedding", "down payment", "car", "travel", "sukanya", "child", "plan"],
        h1="Goal savings calculator",
        lede="Pick a goal, its cost today and how far away it is. See what it will cost then, the monthly saving or "
             "lump sum that gets you there, and where the tax on your savings is lowest.",
        form=form,
        scripts=("t/goal-common.js",),
        script="t/goal-savings.js",
        css=CSS,
        example={"cost": "2000000", "years": "12", "have": "200000"},
        related=["sukanya-samriddhi", "ppf", "elss", "section-80c", "ltcg-exemption-on-shares", "tax-saver-fd",
                 "education-loan-interest-80e"],
        sections=[
            ("How it works", how),
            ("A worked example", example),
            ("Our starting figures", starting),
            ("Where to save, and the tax", where),
            ("Common mistakes", mistakes),
            ("Questions", faq),
        ],
        assume="Price rises and returns are assumptions you can change. Monthly savings are made at the start of each "
               "month.",
        sources=[SRC_RATES, SRC_RBI, SRC_ACT, SRC_ITD],
        verified=VERIFIED,
        out_title="Your goal",
        next=[("emergency-fund-calculator", "Build an emergency fund first"),
              ("retirement-corpus-calculator", "Retirement corpus you need"),
              ("atal-pension-yojana-calculator", "Atal Pension Yojana: contribution for a fixed pension"),  # seo-fix orphan
              ("household-budget-planner", "Find the money in your monthly budget", "en")],  # round-84 household-budget-planner
        who=["parent", "salaried", "inv"],
    )


def _emergency(ui):
    fld, seg, sel, chk, fs, opt = ui.fld, ui.seg, ui.sel, ui.chk, ui.fs, ui.opt
    form = (
        fs("Your monthly essentials",
           fld("rent", "Rent or home loan EMI", "", "25,000")
           + fld("emi", "Other EMIs", "Car, personal or education loan", "0")
           + fld("food", "Food and groceries", "", "12,000")
           + fld("util", "Electricity, water, gas, phone and internet", "", "5,000")
           + fld("ins", "Insurance premiums, per month", "A yearly premium divided by 12", "0")
           + fld("fees", "School and tuition fees, per month", "", "0")
           + fld("other", "Transport, medicines and other must-pay costs", "", "0"),
           "Count only what you must pay even if your income stops.")
        + fs("Your situation",
             fld("dep", "People who depend on your income", "A spouse who doesn't earn, children, parents", "0", val="")
             + sel("job", "How secure is your income?",
                   [("gov", "Very secure: a government job or similar"),
                    ("sal", "Steady: salaried in an established company"),
                    ("less", "Less certain: a small firm, commission or contract work"),
                    ("irr", "Irregular: freelance, business or gig work")], pick="sal")
             + seg("earners", "Earners in the household", [("1", "One"), ("2", "Two or more")],
                   "A second income lets you keep a month less")
             + fld("have", "Already set aside for emergencies", "Savings you could use at once", "0")
             + fld("build", "Months you want to take to build it", "Blank uses 12", "12", dec=True))
        + opt("Where you keep it, and the tax on it",
              fld("income", "Your taxable income a year", "After deductions, before this interest; blank skips the tax",
                  "15,00,000")
              + seg("regime", "Tax regime", [("new", "New"), ("old", "Old")], pick=0)
              + chk("senior", "I am 60 or older", "Old regime: 80TTB instead of 80TTA")
              + fld("rsav", "Savings account interest, %", "Check your bank", "3", dec=True, val="3")
              + fld("rfd", "Sweep-in FD interest, %", "Check your bank", "6", dec=True, val="6")
              + fld("rliq", "Liquid fund return, %", "An assumption, not a promise", "5.5", dec=True, val="5.5"),
              "Optional: rates and your tax")
    )
    how = ui.steps([
        ("Add up your essentials", "Rent or EMI, food, utilities, insurance, school fees and the rest of what you must pay "
         "if your pay stopped. Leave out holidays, eating out and subscriptions."),
        ("Pick the months of cover", "Start from how secure your income is: 3 months if it is very secure, 6 if steady, 9 "
         "if less certain, 12 if irregular. Add 1 month for each person who depends on you, up to 3. Take off 1 if two "
         "people earn. The answer is never less than 3."),
        ("Multiply", "Essentials × months is the target. Take away what you already have set aside to see what is left "
         "to build, and divide it by the months you give yourself for the monthly saving."),
        ("Choose where to keep it", "Keep a month of essentials in the savings account you use every day. Put the rest "
         "in a sweep-in FD or a liquid fund, which pay more but take a little longer to reach."),
    ])
    example = (
        "<p>Meera works at a private company, her husband is at home with their two children, and she has set aside "
        "₹1.5 lakh. She pays rent ₹25,000, food ₹12,000, utilities ₹5,000, insurance ₹4,000 and school fees ₹6,000.</p>"
        + ui.bullets([
            "Essentials: 25,000 + 12,000 + 5,000 + 4,000 + 6,000 = <b>₹52,000 a month</b>.",
            "Months: 6 for a steady income, plus 3 for the three people who depend on her = <b>9 months</b>.",
            "Target: ₹52,000 × 9 = <b>₹4,68,000</b>. Gap: ₹4,68,000 − ₹1,50,000 = ₹3,18,000, or ₹26,500 a month for a year.",
            "Where: ₹52,000, one month, stays in her savings account; the other ₹4,16,000 goes into a sweep-in FD or a "
            "liquid fund.",
        ]))
    rules = ui.bullets([
        f"<b>Savings account interest</b> is part of your income and is taxed at your slab rate. In the old regime up to "
        f"₹10,000 of it is deducted ({ui.brk('savings-interest-80tta', '80TTA')}, section 153 in the new Act); at 60 or "
        f"more, up to ₹50,000 of interest on savings and deposits together ({ui.brk('deposit-interest-for-seniors-80ttb', '80TTB')}). "
        f"The new regime allows neither deduction, but a resident pays no tax on income up to ₹12 lakh.",
        "<b>FD interest</b>, including a sweep-in FD, is taxed at your slab rate every year as it accrues, even if "
        "the bank pays it only at maturity. The bank deducts 10% TDS when your interest from it passes ₹50,000 in a "
        f"year (₹1 lakh for a senior citizen). {ui.brk('form-15g-15h', 'Form 121')} stops it if your tax will be nil.",
        "<b>A liquid fund’s gain</b> is taxed at your slab rate, and only in the year you sell the units. Liquid "
        "funds hold debt and money market instruments, so units bought from 1 April 2023 are taxed like this however "
        f"long you hold them. {ui.brk('indexation-on-debt-funds', 'Debt fund tax')}.",
        "<b>Deposit insurance</b> covers ₹5 lakh a depositor in each bank, principal and interest together. A "
        "liquid fund has no such cover, but holds short-term debt that is rarely hurt.",
    ])
    mistakes = ui.bullets([
        "<b>Counting lifestyle costs.</b> A fund sized on everything you spend is far larger than you need. Size it on "
        "what you must pay.",
        "<b>Leaving it in shares or long FDs.</b> You want the money when markets are down and when you can't wait for "
        "a maturity date.",
        "<b>Mixing it with other savings.</b> Money in the same account as your holiday fund gets spent.",
        "<b>Counting PPF, EPF or a home.</b> Those are locked in or hard to sell. They are not an emergency fund.",
        f"<b>Using a chit fund as the fund.</b> A chit pays out only in your turn or at a discount. Compare it in the "
        f"{ui.tool('chit-fund-return-calculator', 'chit fund return calculator')}.",
        "<b>Treating it as a substitute for health insurance.</b> One hospital bill can be larger than the fund.",
        "<b>Forgetting to refill.</b> After a withdrawal, rebuild it first. Review the target when your rent, EMIs or "
        "family change.",
    ])
    faq = ui.faq([
        ("Why does the number of months depend on my job?", "Because the fund has to last until you find another "
         "source of income. A government job rarely ends suddenly; freelance and business income can dry up for months. "
         "These months are a rule of thumb, not a rule of law: you may reasonably want more."),
        ("Do I count EMIs?", "Yes. A lender expects its EMI even when you are out of work. Count them in essentials, "
         "so the fund covers them."),
        ("Should I use a savings account, a sweep-in FD or a liquid fund?", "A small part in the savings account for "
         "instant cash and the rest where it earns more. A sweep-in FD moves money above a limit you set into an FD and "
         "back when you need it; a liquid fund usually pays out the next working day. Neither is a promise of a "
         "return; check the rate and the terms."),
        ("Do I pay tax on the interest if I never withdraw it?", "On a savings account or an FD, yes, every year. On a "
         "liquid fund, only when you sell units."),
        ("What if I already have a credit card or a personal loan?", "A card or loan is a bill that comes due, not "
         "a fund. If interest on debt is far above what the fund earns, it is common to keep a smaller fund of 1 to 3 "
         "months while clearing the debt; the target here is the full amount."),
    ])
    return dict(
        slug="emergency-fund-calculator",
        group="money",
        order=34,
        name="Emergency fund calculator",
        blurb="How many months of essentials to keep aside, the rupee target, the monthly saving to build it, and how "
              "a savings account, sweep FD and liquid fund are taxed.",
        desc="Emergency fund calculator: months of essentials to keep, the rupee target and monthly saving, and how a "
             "savings account, sweep FD and liquid fund are taxed.",
        keywords=["emergency", "fund", "rainy day", "savings", "liquid fund", "sweep fd", "80tta", "job loss"],
        h1="Emergency fund calculator",
        lede="Add up your essentials, say how secure your income is and who depends on it, and see how many months of "
             "cover to keep, the rupee target and what to save each month. It then compares a savings account, a "
             "sweep-in FD and a liquid fund after tax.",
        form=form,
        scripts=("t/goal-common.js",),
        script="t/goal-emergency.js",
        css=CSS,
        example={"rent": "25000", "food": "12000", "util": "5000", "ins": "4000", "fees": "6000", "dep": "3",
                 "have": "150000"},
        related=["savings-interest-80tta", "deposit-interest-for-seniors-80ttb", "form-15g-15h",
                 "tds-on-interest-for-seniors-above-1-lakh", "indexation-on-debt-funds", "health-insurance-80d"],
        sections=[
            ("How it works", how),
            ("A worked example", example),
            ("How the interest is taxed, and where to keep the fund", rules),
            ("Common mistakes", mistakes),
            ("Questions", faq),
        ],
        assume="The months of cover are a rule of thumb. Interest rates are assumptions you can change. Tax is worked "
               "for tax year 2026-27 slabs on top of the taxable income you enter.",
        sources=[SRC_ACT, SRC_TDS, SRC_AMFI, SRC_DICGC, SRC_ITD],
        verified=VERIFIED,
        out_title="Your emergency fund",
        next=[("household-budget-planner", "Plan the monthly budget: find what you can set aside", "en"),  # round-84 household-budget-planner
              ("fd-break-or-loan-calculator", "Money stuck in an FD? Break it or take a loan", "en"),  # round-84 fd-break-or-loan-calculator
              ("goal-savings-calculator", "What to save each month for a goal")],
        who=["salaried", "biz", "parent"],
    )


def _life(ui):
    fld, seg, sel, chk, fs, opt = ui.fld, ui.seg, ui.sel, ui.chk, ui.fs, ui.opt
    form = (
        fs("You and your family",
           fld("age", "Your age", "", "35")
           + fld("retire", "Age you would retire", "Blank uses 60", "60", val="60")
           + fld("inc", "Your income a year, after tax", "Your family's main support", "12,00,000")
           + fld("spend", "Household spending a month", "Leave out EMIs: loans are counted below", "50,000")
           + fld("loans", "Loans still to pay", "Home, car and personal loans", "0")
           + fld("goal", "Money needed for goals", "Children's education and weddings, in today's money", "0")
           + fld("gy", "Years until those goals", "Blank uses 10", "10", dec=True))
        + fs("What you already have",
             fld("cover", "Existing life cover", "Term plans and any employer cover you would keep", "0")
             + fld("sav", "Savings and investments the family could use", "Leave out your own retirement money", "0"))
        + opt("Assumptions",
              fld("infl", "Inflation a year, %", "", "6", dec=True, val="6")
              + fld("ret", "Return on the money your family receives, %", "Usually a safe, after-tax rate", "7", dec=True, val="7")
              + fld("rep", "Share of your income to replace, %", "Your own costs and tax stop with you", "70", dec=True, val="70")
              + fld("share", "Share of household spending that continues, %", "", "80", dec=True, val="80")
              + fld("sup", "Years your family would need support", "Blank uses 20", "20", dec=True),
              "Optional: change the assumptions")
        # round 88: current policies against a term quote (blank = no change to the result)
        + opt("Compare my current policies with a term plan",
              fld("p1c", "Policy 1: life cover, ₹", "The sum assured, before bonuses", "7,50,000")
              + fld("p1p", "Policy 1: premium for a year, ₹", "If you pay monthly, multiply by 12", "50,000")
              + fld("p2c", "Policy 2: life cover, ₹", "Have more? Add the rest up here", "5,00,000")
              + fld("p2p", "Policy 2: premium for a year, ₹", "", "30,000")
              + fld("tqc", "Term plan quote: life cover, ₹", "From a quote at your age today", "1,00,00,000")
              + fld("tqp", "Term plan quote: premium for a year, ₹", "Include any tax shown on the quote", "12,000"),
              "Optional: cover and cost per ₹1 lakh")
        + opt("Is one policy's payout tax-free?",
              sel("pol", "Kind of policy",
                  [("trad", "Endowment, money-back or other non-ULIP"), ("ulip", "Unit-linked (ULIP)")], pick="trad")
              + sel("era", "Policy issued",
                    [("old", "Before 1 April 2003"), ("e1", "1 April 2003 to 31 March 2012"),
                     ("e2a", "1 April 2012 to 31 March 2013"), ("e2", "1 April 2013 to 31 January 2021"),
                     ("e3", "1 February 2021 to 31 March 2023"),
                     ("e4", "1 April 2023 or later")], pick="e2")
              + fld("prem", "Yearly premium of this policy", "", "1,00,000")
              + fld("sa", "Sum assured of this policy", "Without bonus", "20,00,000")
              + fld("totprem", "Yearly premiums on all your policies of this kind", "Blank uses this policy's premium", "0")
              + chk("dis", "The insured has a disability or a specified illness", "15% instead of 10%, for policies issued from 1 April 2013"),
              "Optional: premium test for maturity money")
    )
    how = ui.steps([
        ("Method 1: replace your income", "Your family needs part of your income, after tax, until the year you would "
         "have retired. We take 70% of it, rising with inflation each year, and work out what that stream is worth "
         "today if the money earns a safe return."),
        ("Method 2: add up their needs", "Living costs for the years your family would need support, plus the loans "
         "that would have to be cleared, plus the goals you would have funded, such as school and college."),
        ("Subtract what you have", "Existing cover and savings the family could use come off each total."),
        ("Take the higher", "The higher of the two, rounded up to the next ₹5 lakh, is the term cover to look for."),
    ])
    example = (
        "<p>Ravi is 35, takes home ₹10 lakh a year, spends ₹50,000 a month, owes ₹20 lakh on a home loan and needs "
        "₹20 lakh in today's money for his children in 10 years. He has no cover or savings to count. Inflation 6%, "
        "returns 7%.</p>"
        + ui.bullets([
            "Method 1: ₹10,00,000 × 70% = ₹7,00,000 a year, for 25 years to 60, worth ₹7,00,000 × 22.39 = <b>₹1.57 crore</b> today.",
            "Method 2: living costs ₹50,000 × 12 × 80% = ₹4,80,000 a year for 20 years, worth ₹4,80,000 × 18.32 = ₹87.9 lakh; "
            "plus ₹20 lakh of loans; plus the goals, ₹20 lakh × (1.06 ÷ 1.07)<sup>10</sup> = ₹18.2 lakh. In all, <b>₹1.26 crore</b>.",
            "The higher is ₹1.57 crore, rounded up to the next ₹5 lakh: about <b>₹1.6 crore</b> of term cover.",
        ]))
    policies = (
        "<p>Say Ravi already has two endowment policies, and a quote of ₹12,000 a year for a ₹1 crore term plan. These are made-up "
        "figures: use your own.</p>"
        + ui.table(["Policy", "Life cover", "Premium a year", "Per ₹1 lakh of cover"],
                   [["Policy 1", "₹7,50,000", "₹50,000", "₹6,667"],
                    ["Policy 2", "₹5,00,000", "₹30,000", "₹6,000"],
                    ["Term plan quote", "₹1,00,00,000", "₹12,000", "₹120"]])
        + "<p>The policies cover ₹12,50,000 of the ₹1.57 crore his family would need, so he still needs about ₹1.45 crore. At the "
        "quoted price that costs about ₹17,400 a year. The endowment premium also buys savings that come back at maturity, so "
        "this is not a like-for-like price. To weigh up stopping one, use the "
        f"{ui.tool('insurance-surrender-or-continue-calculator', 'stop or keep a policy calculator')}.</p>")
    taxrules = ui.bullets([
        f"<b>A payout on death is tax-free</b> in both regimes, whatever the premium. {ui.brk('life-insurance-premium', 'Life insurance premiums')}.",
        "<b>Premiums count for 80C</b> (now section 123), in the old regime only, within the shared ₹1.5 lakh limit. For "
        "policies issued from 1 April 2012, the premium must not exceed 10% of the sum assured (15% for a person with "
        "a disability or specified illness, for policies issued from 1 April 2013); for older ones, 20%. Stop paying within two years (five for a ULIP) and "
        "the deductions are added back to your income.",
        "<b>Maturity money is tax-free only if the test is met.</b> The yearly premium must not be above 10% of the sum "
        "assured (20% for policies issued from 1 April 2003 to 31 March 2012; 15% for a disabled or specified-illness "
        "insured, from 1 April 2013). For a policy other than a ULIP issued from 1 April 2023, your yearly premiums "
        f"across such policies must also total ₹5 lakh or less. {ui.brk('life-insurance-maturity', 'Life insurance maturity')}.",
        "<b>ULIPs issued from 1 February 2021</b> need yearly premiums of ₹2.5 lakh or less in all, as well as the 10% "
        f"test. {ui.brk('ulip-maturity', 'ULIP maturity')}.",
        "<b>When the test fails</b>, a policy other than a ULIP is taxed on the gain, maturity money less the premiums "
        "paid, at your slab rate; the insurer deducts 2% TDS on that gain. A ULIP is taxed as a capital gain: since "
        "Budget 2025, a ULIP that loses the exemption is treated like an equity fund if it invests mainly in shares, "
        "12.5% on long-term gains above ₹1.25 lakh and 20% on short-term ones, from tax year 2026-27.",
        "<b>The rules sit in a new place.</b> The exemption was section 10(10D) of the 1961 Act and is now in Schedule "
        "II of the Income-tax Act, 2025, read with section 11. We found no change to these conditions in the Finance "
        "Act, 2026.",
        "<b>A pure term plan has no maturity.</b> Return-of-premium plans do, and the same test applies to them.",
    ])
    mistakes = ui.bullets([
        "<b>Counting the cover you get at work.</b> It usually ends when you leave. Count only what you would keep.",
        "<b>Buying cover for the tax break.</b> The 80C deduction is worth at most ₹46,800 a year at the top slab, and "
        "only in the old regime. Buy the cover your family needs.",
        "<b>Counting your whole income.</b> You would no longer pay your own costs or your tax, so a part of it, "
        "not all of it, needs replacing.",
        "<b>Counting a loan twice.</b> If the loans are counted separately, leave their EMIs out of monthly spending.",
        "<b>Buying a policy that returns the premium or pays at maturity without checking the test.</b> The maturity "
        "money can be taxable if the premium is more than 10% of the sum assured.",
        "<b>Setting it and forgetting it.</b> Review after a child, a new loan or a big pay rise.",
    ])
    faq = ui.faq([
        ("How is this different from ‘10 to 15 times income’?", "That rule of thumb ignores your age, your loans and your "
         "goals. The two methods here use them; the rule is shown on the result for comparison."),
        ("Why term cover?", "Term cover pays only if you die within the term, and has no maturity value, so it gives "
         "the most cover for the premium. The money a family would need is a sum insured, not a savings plan."),
        ("Is the death benefit really always tax-free?", "Yes, a sum received on the death of the insured is exempt, "
         "whatever the premium. The premium tests apply to maturity money."),
        ("Does the ₹5 lakh premium limit apply to term plans?", "It applies to the total yearly premium on policies "
         "other than ULIPs issued from 1 April 2023 whose maturity you want tax-free. A term plan has no maturity, so "
         "it doesn't affect your cover; its premiums are small."),
        ("Which regime is better for insurance premiums?", "The new regime has no 80C deduction. Premiums don't "
         f"change the choice much; compare the two regimes in the {ui.tool('old-vs-new', 'old vs new regime calculator')}."),
    ])
    return dict(
        slug="life-insurance-cover-calculator",
        group="money",
        also=["family"],
        order=36,
        name="Life insurance cover calculator",
        blurb="How much term cover your family needs by two methods, less what you already have, and when a policy's "
              "payout is tax-free.",
        keywords=["life insurance", "term", "cover", "sum assured", "ulip", "10(10d)", "maturity", "premium", "80c",
                  "endowment vs term", "premium per lakh"],
        h1="Life insurance cover calculator",
        lede="Work out the term cover your family needs by replacing your income and by adding up their needs, after "
             "what you already have. Then test whether the maturity money from a policy is tax-free.",
        form=form,
        scripts=("t/goal-common.js",),
        script="t/goal-life.js",
        css=CSS,
        example={"age": "35", "inc": "1000000", "spend": "50000", "loans": "2000000", "goal": "2000000"},
        related=["life-insurance-premium", "life-insurance-maturity", "ulip-maturity", "section-80c",
                 "health-insurance-80d", "elss"],
        sections=[
            ("How it works", how),
            ("A worked example", example),
            ("Your current policies against a term plan", policies),
            ("When a policy is tax-free, and the Budget 2025 rules for ULIPs", taxrules),
            ("Common mistakes", mistakes),
            ("Questions", faq),
        ],
        assume="Estimates from the assumptions you set; not a recommendation. Money is assumed to earn the return "
               "you enter, after tax, and to be paid out at the start of each year.",
        sources=[SRC_MEMO, SRC_LIFE, SRC_ACT, SRC_ITD],
        verified=VERIFIED,
        out_title="Your cover",
        who=["salaried", "parent", "biz"],
    )


def _cii_rows():
    """The Cost Inflation Index table, from static/t/cii.js (the one copy) through taxjs."""
    return taxjs.cii()


def _inflation(ui):
    fld, seg, sel, fs = ui.fld, ui.seg, ui.sel, ui.fs
    cii = _cii_rows()
    years = [(a, a) for a, _ in cii]
    form = (
        seg("mode", "What do you want to know?",
            [("fwd", "Future cost"), ("past", "Past amount today"), ("cii", "Indexed cost (capital gains)")])
        + '<div class="goal-if goal-if-fwd">'
        + fs("Price today",
             fld("amt", "Amount today", "What it costs or what you hold, in today's money", "1,00,000")
             + fld("years", "Years ahead", "", "10", dec=True)
             + fld("rate", "Inflation a year, %", "Prices rose 4.6% in 2024-25 and 2.1% in 2025-26; blank uses 6%",
                   "6", dec=True, val="6"))
        + "</div>"
        + '<div class="goal-if goal-if-past">'
        + fs("An amount from the past",
             fld("pamt", "Amount then", "What it was in that year", "10,000")
             + seg("src", "Measure the rise by", [("rate", "A rate I choose"), ("cii", "The Cost Inflation Index")],
                   "The index is the government's, for 2001-02 to 2026-27")
             + '<div class="goal-if-prate">'
             + fld("pyears", "Years ago", "", "15", dec=True)
             + fld("prate", "Inflation a year, %", "Blank uses 6%", "6", dec=True, val="6")
             + "</div>"
             + '<div class="goal-if-pidx">'
             + sel("ifrom", "Year of the amount", years, pick="2010-11")
             + sel("ito", "Worth in the year", years, pick="2026-27")
             + "</div>")
        + "</div>"
        + '<div class="goal-if goal-if-cii">'
        + fs("Capital gains: indexed cost",
             fld("cost", "What the asset cost you", "Purchase price, or an improvement's cost", "20,00,000")
             + sel("ibuy", "Financial year you bought it", years, pick="2010-11")
             + sel("isell", "Financial year you sell it", years, pick="2026-27")
             + fld("sale", "Sale price", "Optional: to compare 12.5% without indexation and 20% with it", "0"))
        + "</div>"
    )
    table = ui.table(["Financial year", "Index", "Financial year", "Index"],
                     [(a, str(x), b, str(y)) for (a, x), (b, y) in zip(cii[:13], cii[13:])])
    how = ui.steps([
        ("Future cost", "Amount × (1 + inflation)<sup>years</sup>. At 6% for 10 years prices rise by a factor of 1.79, so "
         "₹1,00,000 today costs ₹1,79,085 then, and ₹1,00,000 kept as cash buys what ₹55,839 buys today."),
        ("A past amount, at a rate", "The same sum run forward: ₹10,000 fifteen years ago at 5% is ₹20,789 today."),
        ("A past amount, by the Cost Inflation Index", "Amount × the index of the later year ÷ the index of the "
         "earlier year. From 2010-11 (167) to 2026-27 (384) the factor is 2.2994: ₹1,00,000 then is ₹2,29,940 now."),
        ("Indexed cost for capital gains", "Cost × the index of the year of sale ÷ the index of the year of purchase. "
         "The gain is the sale price less that indexed cost."),
    ])
    example = (
        "<p>Neha bought a flat in 2010-11 for ₹20,00,000 and sells it in 2026-27 for ₹60,00,000. She is a resident, and "
        "the flat was bought before 23 July 2024, so she can choose.</p>"
        + ui.bullets([
            "Indexed cost: ₹20,00,000 × 384 ÷ 167 = <b>₹45,98,802</b>.",
            "With indexation: gain ₹60,00,000 − ₹45,98,802 = ₹14,01,198, at 20% = <b>₹2,80,240</b>.",
            "Without it: gain ₹40,00,000 at 12.5% = ₹5,00,000.",
            "She pays the lower, ₹2,80,240, plus 4% cess (and surcharge if it applies).",
        ]))
    where = ui.bullets([
        f"<b>Land and buildings bought before 23 July 2024</b>, sold by a resident individual or HUF after holding them "
        f"for more than 24 months: the tax is the lower of 12.5% on the gain without indexation and 20% with it. "
        f"{ui.brk('indexation-choice-on-property', 'Indexation or 12.5%')}.",
        "<b>Property bought from 23 July 2024</b>: no indexation. The plain gain is taxed at 12.5%. "
        f"{ui.brk('indexation-on-property-bought-from-july-2024', 'Property bought from July 2024')}.",
        "<b>Property you owned before 1 April 2001:</b> your cost is its value on 1 April 2001, indexed from 2001-02 "
        f"(index 100). {ui.brk('property-bought-before-2001', 'Property bought before 2001')}.",
        "<b>Gold, unlisted shares, debt funds</b> and other assets no longer get indexation for sales from 23 July "
        f"2024. {ui.brk('indexation-on-debt-funds', 'Debt fund indexation')}.",
        "<b>Improvements</b> are indexed from the year they were made, each one on its own.",
    ])
    mistakes = ui.bullets([
        "<b>Mixing up the years.</b> The index of the year of sale goes on top and the index of the year of purchase "
        "underneath; both are financial years (April to March).",
        "<b>Using the calendar year.</b> A purchase in March 2015 falls in 2014-15; one in April 2015 in 2015-16.",
        "<b>Indexing a purchase from July 2024 or later.</b> It isn't allowed.",
        "<b>Using today's CPI inflation for the index.</b> The Cost Inflation Index is notified for tax. It follows "
        "75% of the average rise in urban consumer prices, so it won't match what you personally spent.",
        "<b>Planning with one inflation rate for every cost.</b> School fees, medical care and rent can rise faster. "
        f"For goals use the {ui.tool('goal-savings-calculator', 'goal savings calculator')}.",
    ])
    faq = ui.faq([
        ("What is the Cost Inflation Index?", "A number the government notifies each year. Under the law it is set "
         "having regard to 75% of the average rise in the all-India Consumer Price Index (Urban) for the year before. "
         "It is used to raise the cost of an asset for inflation when computing certain capital gains."),
        ("Which index applies to the year I sell?", "The year of sale, April to March. For a sale from 1 April 2026 to "
         "31 March 2027 the index is 384, notified by the CBDT on 15 July 2026 under section 72(8)(a) of the "
         "Income-tax Act, 2025."),
        ("Why is the index 100 in 2001-02?", "The government moved the base year from 1981-82 to 2001-02 from tax year "
         "2017-18. Assets bought earlier use their value on 1 April 2001 as the cost."),
        ("Is the CPI figure the same as the index?", "No. The Cost Inflation Index follows the urban CPI, but only 75% "
         "of its rise. The Reserve Bank of India reports that consumer prices rose 4.6% in 2024-25 and 2.1% in "
         "2025-26; the index rose 3.6% and 2.1% in those years (363 to 376, then 376 to 384)."),
    ])
    return dict(
        slug="inflation-calculator",
        group="money",
        order=38,
        name="Inflation calculator",
        blurb="What an amount will cost in future, what a past amount is worth today, and the Cost Inflation Index "
              "table for capital gains, 2001-02 to 2026-27.",
        desc="Inflation calculator: what an amount will cost in future, what a past amount is worth today, and the "
             "Cost Inflation Index for capital gains, 2001-02 to 2026-27.",
        keywords=["inflation", "cpi", "cost inflation index", "cii", "indexation", "purchasing power", "indexed cost"],
        h1="Inflation calculator and Cost Inflation Index",
        lede="See what an amount will cost in future, what a past amount is worth today, and the indexed cost of "
             "an asset using the Cost Inflation Index the government notifies for capital gains.",
        form=form,
        scripts=("t/goal-common.js", "t/cii.js"),
        script="t/goal-inflation.js",
        css=CSS,
        example={"amt": "100000", "years": "10"},
        related=["indexation-choice-on-property", "property-bought-before-2001",
                 "indexation-on-property-bought-from-july-2024", "indexation-on-debt-funds"],
        sections=[
            ("How it works", how),
            ("A worked example: indexed cost of a flat", example),
            ("The Cost Inflation Index, 2001-02 to 2026-27",
             "<p>Notified by the CBDT: 2001-02 to 2017-18 in Notification 44/2017 (S.O. 1790(E), 5 June 2017); 2018-19, "
             "280 (26/2018); 2019-20, 289 (63/2019); 2020-21, 301 (32/2020); 2021-22, 317 (73/2021); 2022-23, 331 "
             "(62/2022); 2023-24, 348 (21/2023); 2024-25, 363 (44/2024); 2025-26, 376 (70/2025); 2026-27, 384 "
             "(85/2026, 15 July 2026).</p>" + table),
            ("Where the index is used", where),
            ("Common mistakes", mistakes),
            ("Questions", faq),
        ],
        assume="Future inflation is an assumption you set. The Cost Inflation Index figures are the ones notified; "
               "the capital gains comparison leaves out cess, surcharge, selling costs and exemptions.",
        sources=[("Cost Inflation Index for 2026-27: CBDT Notification 85/2026 (copy on TaxGuru)",
                  "https://taxguru.in/income-tax/cost-inflation-index-fy-2026-27-notified-384-cbdt-notification-85-2026.html"),
                 ("Cost Inflation Index for 2025-26: CBDT Notification 70/2025 (copy on TaxGuru)",
                  "https://taxguru.in/income-tax/cost-inflation-index-f-y-2025-26-376.html"),
                 ("Cost Inflation Index 2001-02 to 2017-18: CBDT Notification 44/2017 (copy on TaxGuru)",
                  "https://taxguru.in/income-tax/cbdt-notifies-cost-inflation-indexes-base-year-200102.html"),
                 ("Cost Inflation Index for 2019-20 (copy on TaxGuru)",
                  "https://taxguru.in/income-tax/cost-inflation-index-financial-year-2019-20.html"),
                 ("Cost Inflation Index for 2022-23 (copy on TaxGuru)",
                  "https://taxguru.in/income-tax/cost-inflation-index-financial-year-2022-23.html"),
                 SRC_RBI, SRC_ACT, SRC_ITD],
        verified=VERIFIED,
        out_title="Your answer",
        who=["inv", "home", "landlord", "salaried"],
    )


def _fd(ui):
    fld, seg, chk, fs, opt = ui.fld, ui.seg, ui.chk, ui.fs, ui.opt
    form = (
        fs("The money",
           fld("amt", "Amount to invest", "A lump sum", "10,00,000")
           + fld("years", "Years you would stay invested", "", "3", dec=True))
        + fs("Returns before tax: assumptions",
             fld("fdr", "FD interest, % a year", "The rate your bank offers; paid quarterly", "7", dec=True, val="7")
             + fld("dfr", "Debt fund return, % a year", "After the fund's costs; not guaranteed", "7", dec=True, val="7")
             + fld("afr", "Arbitrage fund return, % a year", "After the fund's costs; not guaranteed", "6.5", dec=True, val="6.5"))
        + fs("Your tax",
             fld("income", "Your other taxable income a year", "After deductions, before this investment", "20,00,000")
             + seg("regime", "Tax regime", [("new", "New"), ("old", "Old")], pick=0)
             + chk("senior", "I am 60 or older", "Old regime: a higher basic exemption"))
    )
    how = ui.steps([
        ("FD", "Interest is added every quarter and is taxed every year at your slab rate, whether or not you take it. "
         "We take each year's tax out of the FD, so the next year compounds on what is left."),
        ("Debt fund", "The value grows every day and nothing is taxed until you sell. The whole gain is then added "
         "to that year's income and taxed at your slab rate. This holds for units bought from 1 April 2023."),
        ("Arbitrage fund", "It is taxed as an equity fund: 20% on gains if you sell within 12 months, and 12.5% above "
         "₹1.25 lakh if you hold longer."),
        ("Compare", "Each is shown as the money you would have after tax, and the table shows which wins for other "
         "holding periods."),
    ])
    example = (
        "<p>Anil's other taxable income is ₹20 lakh, in the new regime, so extra income is taxed at 25% plus 4% cess "
        "(26%). He puts ₹10,00,000 away for 3 years, expecting 8% from each.</p>"
        + ui.bullets([
            "<b>FD:</b> interest of ₹82,432 in year 1 less tax ₹21,432, and so on; after 3 years ₹11,94,389.",
            "<b>Debt fund:</b> ₹10,00,000 × 1.08<sup>3</sup> = ₹12,59,712. The gain of ₹2,59,712 is taxed once, at 26%: "
            "₹67,525. He keeps <b>₹11,92,187</b>.",
            "<b>Arbitrage fund:</b> the same gain, but after more than 12 months only the part above ₹1.25 lakh "
            "(₹1,34,712) is taxed, at 12.5% plus cess: ₹17,513. He keeps <b>₹12,42,199</b>.",
            "At the same 8% before tax, the arbitrage fund wins; the FD edges the debt fund because its interest "
            "is added quarterly. In a lower slab, the gaps shrink.",
        ]))
    rules = ui.bullets([
        "<b>FD interest</b> is income from other sources, taxed at your slab rate every year as it accrues. TDS of 10% "
        "is cut if a bank's interest passes ₹50,000 (₹1 lakh for seniors); you settle the rest in your return.",
        "<b>Debt fund gains</b> on units bought from 1 April 2023 are taxed at your slab rate however long you hold "
        f"them, and only when you sell. {ui.brk('indexation-on-debt-funds', 'Debt fund tax')}. The rule covers funds with "
        "more than 65% in debt and money market instruments, a change from the earlier test of 35% in shares.",
        "<b>Arbitrage funds</b> are equity-oriented funds for tax: 20% on gains from units sold within 12 months and "
        f"12.5% above ₹1.25 lakh a year after that. {ui.brk('ltcg-exemption-on-shares', 'The ₹1.25 lakh exemption')}.",
        "<b>The slab matters.</b> At the bottom of the new regime, up to ₹12 lakh of taxable income pays no tax, so "
        "interest on top of it can cost nothing; the tax on a large gain taken in one year can reach 30%.",
        f"<b>A chit fund</b> is a different kind of saving, with its own tax questions: see the "
        f"{ui.tool('chit-fund-return-calculator', 'chit fund return calculator')} and the "
        f"{ui.tool('chit-fund-tax-guide', 'chit fund tax guide')}.",
    ])
    mistakes = ui.bullets([
        "<b>Comparing the headline rate only.</b> A 7% FD and a 7% debt fund don't leave the same money after tax.",
        "<b>Counting a debt fund as guaranteed.</b> Its value can fall; an FD's rate is fixed.",
        "<b>Selling an arbitrage fund inside 12 months.</b> The 20% rate can be higher than your slab rate.",
        "<b>Forgetting that a big redemption lands in one year.</b> It can push you into a higher slab.",
        "<b>Ignoring TDS and reporting.</b> FD interest is taxable even if no TDS was cut; your AIS shows it.",
        "<b>Using older debt fund rules.</b> Units bought before 1 April 2023 follow other rules.",
    ])
    faq = ui.faq([
        ("Which is best?", "It depends on your slab, the years and the returns. The table shows who wins for other "
         "holding periods with your numbers. Money you cannot afford to lose belongs in the FD."),
        ("Are returns really the same?", "No. We start them equal so that tax is the only difference. Type your own "
         "FD rate and a realistic fund return, which can be lower or higher."),
        ("Does an arbitrage fund carry risk?", "Yes. It holds shares hedged with futures, so it carries little market "
         "risk, but returns vary with the gap between spot and futures prices, and can be low in some years."),
        ("What about the fund's own costs?", "They are already in the return you type; the net asset value you see "
         "is after them."),
        ("Does TDS change the answer?", "No. TDS is credit against the tax you owe, so it shifts when you pay, not how much."),
    ])
    return dict(
        slug="fd-vs-debt-fund-calculator",
        group="money",
        order=40,
        name="FD vs debt fund vs arbitrage fund calculator",
        blurb="What a fixed deposit, a debt fund and an arbitrage fund leave you after tax at your slab, and when each wins.",
        keywords=["fd", "fixed deposit", "debt fund", "arbitrage fund", "post tax", "liquid fund", "tds", "slab rate"],
        h1="FD vs debt fund vs arbitrage fund",
        lede="Enter an amount and the years. See what a fixed deposit, a debt fund and an arbitrage fund leave you after "
             "tax at your slab rate, and for how many years each one wins.",
        form=form,
        scripts=("t/goal-common.js",),
        script="t/goal-fd.js",
        css=CSS,
        example={"amt": "1000000", "years": "3", "income": "2000000", "fdr": "8", "dfr": "8", "afr": "8"},
        related=["indexation-on-debt-funds", "ltcg-exemption-on-shares", "tds-on-interest-for-seniors-above-1-lakh",
                 "form-15g-15h", "savings-interest-80tta", "tax-saver-fd"],
        sections=[
            ("How it works", how),
            ("A worked example", example),
            ("How each is taxed", rules),
            ("Common mistakes", mistakes),
            ("Questions", faq),
        ],
        assume="Returns are your assumptions. Tax is worked with the 2026-27 slabs for every year, on top of the taxable "
               "income you enter, and no other gains. The FD's yearly tax is paid out of the FD.",
        sources=[SRC_AMFI, SRC_ACT, SRC_TDS, SRC_DICGC, SRC_ITD],
        verified=VERIFIED,
        out_title="After tax",
        next=[("emergency-fund-calculator", "Emergency fund: savings account, sweep FD or liquid fund"),
              ("inflation-calculator", "What inflation leaves of the return")],
        who=["inv", "senior", "salaried"],
    )


def tools(ui):
    return [_retirement(ui), _goal(ui), _emergency(ui), _life(ui), _inflation(ui), _fd(ui)]
