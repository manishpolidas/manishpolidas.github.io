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


def tools(ui):
    return [_retirement(ui)]
