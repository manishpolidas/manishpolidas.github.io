"""Planning calculators with the tax angle: retirement corpus, goal savings, emergency fund, life cover,
inflation and the Cost Inflation Index, and FD vs debt fund vs arbitrage fund. Scripts: static/t/goal-*.js,
which share static/t/goal-common.js. See _src/TOOLS.md."""

VERIFIED = "2026-12-08"

# Shared by every planning page: labels that switch between "you" and "your parent", and the tax lists.
CSS = (
    "#tf .goal-pa{display:none}#tf.goal-parent .goal-pa{display:inline}#tf.goal-parent .goal-me{display:none}"
    ".goal-tax h3{font-size:15px;font-weight:600;margin:18px 0 0}.goal-tax .bullets{font-size:14px;margin-top:6px}"
    ".goal-tax .bullets li{margin:5px 0}"
)

SRC_ACT = ("Income-tax Act, 2025 on India Code", "https://www.indiacode.nic.in/")
SRC_RATES = ("Ministry of Finance office memorandum of 30 September 2026: small savings rates for October to December "
             "2026 (copy on TaxGuru)", "https://taxguru.in/?p=1084242")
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
              + fld("ppfr", "PPF interest, %", "7.1% for October to December 2026", "7.1", dec=True, val="7.1"),
              "Optional: monthly saving and rates")
    )
    how = ui.steps([
        ("Your expenses when you retire", "Today's monthly spending grows with inflation until you stop work: ₹50,000 "
         "at 6% for 25 years becomes about ₹2,14,600 a month."),
        ("The corpus that pays for them", "Each year's spending, rising with prices, is taken out at the start of the "
         "year while the rest keeps earning the after-retirement return. The corpus is the sum that does this and "
         "runs out exactly at the age you plan until."),
        ("What your savings will grow to", "EPF at its declared rate, PPF at its current rate, and NPS and other "
         "savings at your return before retirement, plus what you keep putting in."),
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
            "month at 10% to ₹83.8 lakh; PPF ₹3 lakh plus ₹1.5 lakh a year at 7.1% to ₹1.2 crore; other savings of "
            "₹4 lakh to ₹43.3 lakh. Together, ₹3.78 crore.",
            "The gap is ₹1.98 crore. Saving <b>₹15,951 a month</b> more from now, at 10%, closes it.",
            "At 60, 60% of her NPS (₹50.3 lakh) can come out tax-free; she may take another 20% (₹16.8 lakh) in cash, "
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
        "October to December 2026, quarterly. The interest is taxable. "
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
         "resident, which suits most retirees. The old regime can still win with large deductions such as 80TTB "
         f"and 80D. Compare them in the {ui.tool('old-vs-new', 'old vs new regime calculator')}."),
        ("What if my parent has already retired?", "Choose A parent and enter the age they retired, or any age "
         "below their age now. The calculator works out what they need from today and, if their savings fall "
         "short, the monthly support that would fill the gap this year, rising with prices."),
    ])
    return dict(
        slug="retirement-corpus-calculator",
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
        scripts=("t/goal-common.js",),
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
            "his taxable income under 80C.",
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
        f"<b>Sukanya Samriddhi</b> for a daughter under 10: 8.2% for October to December 2026, tax-free in both "
        f"regimes, and 80C in the old. Deposits run 15 years; half can be withdrawn for her education once she turns 18 or passes Class 10, and "
        f"the account matures 21 years after opening. {ui.brk('sukanya-samriddhi', 'Sukanya Samriddhi')}, "
        f"{ui.tool('sukanya-samriddhi-calculator', 'Sukanya Samriddhi calculator')}.",
        f"<b>PPF</b>: 7.1% for October to December 2026, tax-free, 80C in the old regime; 15-year term, partial "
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
        slug="goal-savings-calculator",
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
        who=["parent", "salaried", "inv"],
    )


def tools(ui):
    return [_retirement(ui), _goal(ui)]
