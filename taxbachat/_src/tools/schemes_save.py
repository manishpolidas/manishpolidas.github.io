"""Small savings and deposits: Sukanya Samriddhi, SCSS, NSC, Kisan Vikas Patra and the five-year tax-saver FD.

All five pages share one script, static/t/ssav-calc.js. Update the rates below each quarter: the government
announces them by the last working day of the quarter before (next due by 31 March 2027, for April to
June 2027). Rates are % a year.
"""
import config as C  # noqa: E402
from taxjs import F  # noqa: E402  Budget figures, read from static/tax.js

QUARTER = C.RATE_QTR["span"]
RATES = dict(ssy=8.2, scss=8.2, nsc=7.7, kvp=7.5, ppf=7.1, td5=7.5, mis=7.4)  # mis: Post Office Monthly Income Scheme
KVP_MONTHS = 115  # the months a KVP takes to double at RATES["kvp"]
CHECKED = "2026-12-09"  # the whole pages; the quarter's rates were read on 1 January 2027

DATA = dict(
    quarter=QUARTER, rates=RATES, kvpMonths=KVP_MONTHS, startYear=2026,
    memo="Department of Economic Affairs office memorandum F.No.1/4/2019-NS, 31 December 2026",
    ssy=dict(min=250, max=150000, payYears=15, term=21, ageUnder=10),
    scss=dict(min=1000, step=1000, max=3000000),
    nsc=dict(min=1000), kvp=dict(min=1000), fd=dict(max=150000),
    # Monthly Income Scheme: NSI scheme page (Id_Pk=57); caps raised from 1 April 2023 by G.S.R. 239(E), 31 March 2023
    mis=dict(min=1000, step=1000, single=900000, joint=1500000, years=5),
    tds=dict(senior=100000, other=50000, rate=0.10),
    ttb=F.L["ttb"], c80=F.L["c80"], elssDefault=10,  # TB.tax.L (static/tax.js)
)

CSS = (".ssav-h{font-size:15px;font-weight:600;margin:24px 0 0}"
       ".tt.ssav-txt th,.tt.ssav-txt td{text-align:left;white-space:normal}"
       ".tt.ssav-txt td:first-child{width:26%;font-weight:600}"
       ".tt.ssav-nw td:first-child{white-space:nowrap}")

# Sources read for these pages (December 2026). nsiindia.gov.in, indiapost.gov.in and dea.gov.in pages were read
# through search results; their PDFs could not be opened from where this was built.
S_RATES = [
    ("Small savings rates for " + QUARTER + ": unchanged, DEA office memorandum of 31 December 2026",
     "https://dea.gov.in/files/budget_division_documents/Revision_of_interest_rates_for_Small_Savings_Schemes_for_Q4_2026-27.pdf"),
    ("Department of Economic Affairs: small savings notices", "https://dea.gov.in/budget-division/475"),
    ("National Savings Institute: interest rates on small savings", "https://www.nsiindia.gov.in/InternalPage.aspx?Id_Pk=132"),
]
S_123 = ("Income Tax Department: Schedule XV, the list for section 123 (old 80C)", "https://www.incometaxindia.gov.in/w/schedule-xv-2")
S_153 = ("Income Tax Department: section 153, deduction for interest on deposits (old 80TTA and 80TTB)",
         "https://www.incometaxindia.gov.in/w/section-153-86")
S_TDS = ("Income Tax Department: FAQs for senior citizens (TDS on interest, section 393)",
         "https://www.incometaxindia.gov.in/documents/d/guest/faqs-for-senior-citizens")


def tools(ui):
    E, fld, seg, sel, fs, opt = ui.E, ui.fld, ui.seg, ui.sel, ui.fs, ui.opt
    tool, brk = ui.tool, ui.brk
    rg = lambda: seg("regime", "Your tax regime", [("new", "New"), ("old", "Old")], "80C works only in the old regime", p="regime")
    pct = lambda k: f"{RATES[k]:g}%"
    q = QUARTER

    # ------------------------------------------------------------------ Sukanya Samriddhi
    ssy_form = (
        fs("Your deposits",
           fld("dep", "What you put in each year", "₹250 to ₹1.5 lakh in a tax year, for 15 years. Type 1.5l or 50k",
               "1,50,000")
           + fld("gage", "Her age when the account opens", "Under 10. Type 0 for a baby under one", "0")
           + seg("when", "When you pay in each year", [("apr", "By 5 April"), ("mon", "Monthly"), ("mar", "In March")],
                 "Money in by the 5th earns that month’s interest")
           + fld("rate", "Interest rate, % a year", f"{pct('ssy')} for {q}. It can change every quarter", pct("ssy")[:-1],
                 dec=True, val=f"{RATES['ssy']:g}"))
        + opt("Take some out for her education",
              fld("wd", "Amount to take out when she turns 18", "Up to half the balance at the end of the year before, "
                  "for her fees", "0"))
        + opt("The tax you save",
              rg() + fld("salary", "Your salary a year", "Before the standard deduction", "12,00,000", p="salary")
              + fld("c80", "Other 80C you already claim", "EPF, PPF, life cover, tuition fees, home-loan principal", "0"),
              small="Optional, old regime")
    )
    ssy_rules = ui.table(["Rule", "Sukanya Samriddhi"], cls="ssav-txt", rows=[
        ["Who can open it", "A parent or legal guardian, for a girl under 10, resident in India"],
        ["How many", "One account for each girl, and two girls in a family; three if twins or triplets are born second"],
        ["Deposits", "₹250 to ₹1.5 lakh in a tax year, in multiples of ₹50, for 15 years from opening"],
        ["Missed a year", "The account is in default; revive it within the 15 years by paying ₹50 for each year missed, "
                          "plus the missed deposits"],
        ["Interest", f"{pct('ssy')} a year for {q}, set every quarter; worked out monthly on the lowest balance "
                     "between the 5th and the month’s end, and added each March"],
        ["Maturity", "21 years from opening"],
        ["Taking money out", "Up to half the balance at the end of the year before, for her education, once she is 18 "
                             "or has passed Class 10; as a lump sum or up to once a year for five years"],
        ["Closing early", "For her marriage once she is 18 (from a month before to three months after), on death, or on "
                          "compassionate grounds"],
        ["Tax", "Deposits count for 80C (now section 123) in the old regime; the interest and the maturity amount are "
                "tax-free in both regimes"],
    ])
    ssy = dict(
        slug="sukanya-samriddhi-calculator", rates=True, group="schemes", also=["family"], order=30,
        next=[("new-baby-path", "New baby? The money things to do, in order", "en"), ("education-cost-planner", "What school or college will cost")],  # round-90
        name="Sukanya Samriddhi calculator",
        blurb="What your daughter gets at 21 from yearly deposits, year by year, with the 80C tax saving and a withdrawal at 18.",
        keywords=["ssy", "sukanya", "sukanya samriddhi yojana", "girl child", "daughter", "80c", "10(11a)", "post office"],
        h1="Sukanya Samriddhi calculator",
        lede="Type what you will put in each year for your daughter to see what the account pays when it matures, 21 years "
             "after it opens, tax-free. Add your salary to see what it saves in the old regime.",
        form=ssy_form, script="t/ssav-calc.js", data=DATA, css=CSS,
        example={"dep": "150000"},
        assume=f"Uses {pct('ssy')}, the rate for {q}, for all 21 years, and assumes the account opens at the start of "
               "tax year 2026-27.",
        related=["sukanya-samriddhi", "section-80c", "ppf", "nps-vatsalya", "choose-the-cheaper-regime"],
        who=["parent"],
        sections=[
            ("How it works", ui.steps([
                ("You pay in for 15 years", "Anything from ₹250 to ₹1.5 lakh in each tax year, in one go or in parts."),
                ("Interest is added every March", "It is worked out month by month on the lowest balance between the 5th "
                 "and the end of the month, so money paid in by the 5th earns interest for that month."),
                ("The account keeps growing for six more years", "After the 15th year you stop paying in, but the balance "
                 "earns interest until the account matures, 21 years after it opened."),
                ("Nothing is taxed", "The interest and the maturity amount are tax-free in both regimes. In the old regime "
                 "your deposits also come off your taxable income under 80C."),
            ])),
            ("A worked example", f"<p>You open an account for a newborn daughter and pay in ₹1,50,000 by 5 April every "
             f"year. At {pct('ssy')}:</p>" + ui.bullets([
                 "Year 1: ₹1,50,000 × 8.2% = ₹12,300 of interest, so the balance is ₹1,62,300.",
                 "Year 2: (₹1,62,300 + ₹1,50,000) × 8.2% = ₹25,609, so the balance is ₹3,37,909.",
                 "After 15 years of deposits the balance is ₹44,75,994.",
                 "Six more years of interest take it to ₹71,82,127 when she is 21. You put in ₹22,50,000; the other "
                 "₹49,32,127 is tax-free interest.",
                 "Pay the same ₹1 lakh a year in March instead of by 5 April and she gets ₹44,25,210 rather than "
                 "₹47,88,077: each March deposit misses a year of interest.",
             ]) + "<p>The rate is reset every quarter and applies to the whole balance, so treat the result as a "
                  "guide, not a promise.</p>"),
            ("The rules", ssy_rules),
            ("Mistakes to avoid", ui.bullets([
                "<b>Paying in March.</b> A deposit after 5 March earns nothing until April. Paying by 5 April earns a "
                "full year more on that money.",
                "<b>Missing the ₹250.</b> A year without it puts the account in default; reviving it costs ₹50 for each "
                "year missed, plus the deposits.",
                "<b>Counting on 80C in the new regime.</b> There is none; the tax-free interest still makes the account "
                "worth having in either regime.",
                "<b>Going over ₹1.5 lakh.</b> Anything above it in a tax year earns no interest and is returned. The "
                "limit is for the girl’s account, and your 80C limit of ₹1.5 lakh is shared with everything else.",
            ])),
            ("Questions", ui.faq([
                ("Who can open the account?", "A natural parent or a legal guardian, for a girl under 10 who lives in "
                 "India. Each girl can have one account, at a post office or an authorised bank."),
                ("Can she take money out before 21?", "Up to half the balance at the end of the year before, for her "
                 "education, once she turns 18 or passes Class 10, whichever comes first, and only as much as the fees "
                 "need. The account can also be closed for her marriage once she is 18."),
                ("Is the maturity amount taxed?", "No. The interest and the amount paid at maturity are tax-free in "
                 "both regimes, under Schedule II of the Income-tax Act, 2025 (section 10(11A) of the old Act)."),
                ("Who gets the 80C deduction?", "The parent or guardian who pays in claims it, in the old regime, "
                 "within the ₹1.5 lakh shared with EPF, PPF, life cover and the rest. See "
                 f"{tool('missing-tax-benefits', 'what you might be missing')}."),
                ("Sukanya Samriddhi or PPF?", f"Sukanya pays {pct('ssy')} against PPF’s {pct('ppf')} for {q}, both "
                 "tax-free, but only for a daughter and with the money locked until she is 18. Compare with the "
                 f"{tool('ppf-calculator', 'PPF calculator')} or plan for her goals with the "
                 f"{tool('goal-savings-calculator', 'goal savings calculator')}."),
            ])),
        ],
        sources=S_RATES + [
            ("National Savings Institute: Sukanya Samriddhi Account Scheme, 2019",
             "https://www.nsiindia.gov.in/InternalPage.aspx?Id_Pk=171"),
            ("Sukanya Samriddhi Account Scheme, 2019: withdrawal and interest rules, as reproduced",
             "https://taxguru.in/finance/sukanya-samriddhi-account-scheme-2019-detailed-analysis.html"),
            ("Income Tax Department: Schedule II, Income-tax Act, 2025 (exempt payments)",
             "https://wm.incometaxindia.gov.in/web/guest/w/schedule-ii-10"),
            S_123,
        ],
        verified=CHECKED,
    )

    # ------------------------------------------------------------------ SCSS
    scss_form = (
        fs("Your deposit",
           fld("amt", "Amount you put in", "₹1,000 to ₹30 lakh, in multiples of ₹1,000", "30,00,000")
           + fld("rate", "Interest rate, % a year", f"{pct('scss')} for accounts opened {q}; fixed for five years",
                 pct("scss")[:-1], dec=True, val=f"{RATES['scss']:g}")
           + seg("ext", "How long you keep it", [("5", "5 years"), ("8", "8 years"), ("11", "11 years")],
                 "Five years, then one or two extensions of three years each"))
        + fs("You",
             fld("age", "Your age", "On 31 March 2027", "60", p="age")
             + fld("salary", "Pension or salary a year", "Before the standard deduction", "0", p="salary")
             + fld("oint", "Other bank and post office interest a year", "FDs and savings accounts", "0")
             + fld("oinc", "Other income a year", "Rent after its 30% deduction, and anything else taxed at slab rates", "0")
             + rg())
        + opt("Old regime and TDS details",
              fld("c80", "Other 80C this year", "Life cover, PPF and the rest: ₹1.5 lakh in all", "0")
              + fld("same", "Other interest from the same post office or bank", "Counts towards the TDS limit", "0"))
    )
    scss_rules = ui.table(["Rule", "Senior Citizens’ Savings Scheme"], cls="ssav-txt", rows=[
        ["Who can open it", "A resident aged 60 or more; from 55 if you retired on superannuation or VRS, and from 50 if "
                            "you retired from the defence services (not civilian staff), within three months of "
                            "getting your retirement benefits and up to their amount; the spouse of a government "
                            "employee who died in service at 50 or older"],
        ["How much", "₹1,000 to ₹30 lakh across all your accounts, in multiples of ₹1,000; alone or jointly with your "
                     "spouse"],
        ["Interest", f"{pct('scss')} for accounts opened {q}, fixed for the term; paid every quarter, on the first "
                     "working day of April, July, October and January"],
        ["Term", "Five years; then extend for three years at a time, as often as you like, by applying within a year "
                 "of maturity. An extension earns the rate on the day the account matures"],
        ["Closing early", "Before a year: the interest paid is taken back. One to two years: 1.5% of the deposit is cut. "
                          "Two to five years: 1%. Extended account: 1% within a year of extending, nothing after"],
        ["Tax", "Deposit: 80C (now section 123), old regime. Interest: taxed at your slab rate; TDS at 10% above ₹1 lakh "
                "a year from one post office or bank (₹50,000 under 60); 80TTB (now section 153) up to ₹50,000 in the "
                "old regime"],
    ])
    scss = dict(
        slug="scss-calculator", rates=True, group="schemes", also=["family"], order=35,
        name="SCSS calculator",
        blurb="Quarterly income from the Senior Citizens’ Savings Scheme before and after tax, with TDS, 80C, 80TTB and early closure.",
        keywords=["scss", "senior citizen savings scheme", "senior citizens", "post office", "quarterly interest", "80ttb",
                  "15h", "form 121", "retirement"],
        h1="Senior Citizens’ Savings Scheme calculator",
        lede="See what SCSS pays you every quarter, what tax takes from it in your regime, whether TDS will be cut, and "
             "what closing early would cost.",
        form=scss_form, script="t/ssav-calc.js", data=DATA, css=CSS,
        example={"amt": "3000000", "age": "65", "salary": "600000"},
        assume=f"Uses {pct('scss')}, the rate for accounts opened {q}, four full quarters a year and the same income "
               "every year.",
        related=["senior-citizens-savings-scheme", "deposit-interest-for-seniors-80ttb",
                 "tds-on-interest-for-seniors-above-1-lakh", "form-15g-15h", "section-80c",
                 "higher-basic-exemption-for-seniors", "no-advance-tax-for-seniors"],
        who=["senior"],
        sections=[
            ("How it works", ui.steps([
                ("You put in a lump sum", "Up to ₹30 lakh across all your accounts, at a post office or a bank that "
                 "offers it. The rate on the day you open it stays for the five years."),
                ("Interest comes every quarter", "On the first working day of April, July, October and January, "
                 "straight to your savings account. Unclaimed interest earns nothing more."),
                ("Tax is on the interest", "It is added to your income and taxed at your slab rate. In the new regime, "
                 "income up to ₹12 lakh after the standard deduction is tax-free through the rebate."),
                ("At five years, take it back or extend", "Extend for three years at a time, as often as you like, by "
                 "applying within a year of maturity."),
            ])),
            ("A worked example", "<p>You are 65, with a pension of ₹6 lakh a year, and put ₹30 lakh into SCSS at "
             f"{pct('scss')}.</p>" + ui.bullets([
                 "Interest: ₹30,00,000 × 8.2% ÷ 4 = ₹61,500 a quarter, or ₹2,46,000 a year.",
                 "New regime: ₹6,00,000 − ₹75,000 standard deduction + ₹2,46,000 = ₹7,71,000 of taxable income. That is "
                 "under ₹12 lakh, so the rebate leaves no tax and you keep ₹61,500 a quarter.",
                 "But ₹2,46,000 is more than ₹1 lakh, so ₹24,600 of TDS is cut each year unless you give Form 121 (the "
                 "old 15H) at the start of the year. Your tax is nil, so you can.",
                 "Old regime: ₹6,00,000 − ₹50,000 = ₹5,50,000 costs ₹20,800 in tax. Add the interest and take off "
                 "₹50,000 under 80TTB: ₹7,46,000 costs ₹61,568. The interest costs ₹40,768 a year, leaving ₹51,308 a "
                 "quarter. 80C on the deposit saves ₹31,200 once, in the year you put it in.",
             ]) + "<p>Here the new regime is far cheaper. Check yours with the "
                  f"{tool('senior-citizen-tax-calculator', 'senior citizen tax calculator')}.</p>"),
            ("The rules", scss_rules),
            ("Mistakes to avoid", ui.bullets([
                "<b>Letting TDS run when your tax is nil.</b> Give Form 121 (the old 15H) to the post office or bank at "
                f"the start of each tax year. The {tool('form-15g-15h-checker', 'Form 15G and 15H checker')} helps.",
                "<b>Missing the three-month window.</b> If you retired between 55 and 60, open the account within three "
                "months of getting your retirement benefits, and keep the employer’s certificate.",
                "<b>Thinking TDS is the tax.</b> TDS is 10%; your tax may be more or less. Show all the interest in your "
                "return either way.",
                "<b>Closing in the first year.</b> All the interest paid so far is taken back.",
            ])),
            ("Questions", ui.faq([
                ("Can a husband and wife each put in ₹30 lakh?", "Yes. The limit is for each person across all their "
                 "accounts. A joint account counts against the first holder’s limit."),
                ("Does the rate change during the five years?", f"No. An account opened {q} earns {pct('scss')} for "
                 "the whole term. An extension earns the rate in force on the day the account matures."),
                ("Do I pay advance tax on SCSS interest?", "Not if you are a resident aged 60 or more with no business "
                 f"income: pay any tax due before you file. See {brk('no-advance-tax-for-seniors')}."),
                ("Does SCSS interest count for 80TTB?", "Yes. It is interest on a deposit with a post office or bank, so "
                 "a resident aged 60 or more can take up to ₹50,000 of all such interest off in the old regime."),
                ("SCSS or an FD?", "SCSS usually pays more than bank FDs for seniors and is backed by the government, "
                 f"but locks the money for five years. Compare with the {tool('fd-vs-debt-fund-calculator', 'FD vs debt fund calculator')} "
                 f"or the {tool('rbi-floating-rate-bonds-calculator', 'RBI floating rate bonds calculator')}."),
            ])),
        ],
        sources=S_RATES + [
            ("National Savings Institute: Senior Citizens’ Savings Scheme, 2019", "https://www.nsiindia.gov.in/InternalPage.aspx?Id_Pk=168"),
            ("Senior Citizens’ Savings (Fourth Amendment) Scheme, 2023: eligibility, extension and closure, as reproduced",
             "https://taxguru.in/finance/senior-citizens-savings-fourth-amendment-scheme-2023.html"),
            ("Senior Citizens’ Savings Scheme, 2019: premature closure and interest, as reproduced",
             "https://taxguru.in/finance/senior-citizens-savings-scheme-2019-detailed-analysis.html"),
            ("India Post SB Order 22/2023 on the 2023 amendments", "https://www.indiapost.gov.in/documents/posb/SB22_2023ECE_9187.pdf"),
            S_TDS, S_153, S_123,
        ],
        verified=CHECKED,
    )

    # ------------------------------------------------------------------ NSC
    years = [(str(y), f"{y}-{(y + 1) % 100:02d}") for y in range(2026, 2020, -1)]
    nsc_form = (
        fs("Your certificate",
           fld("amt", "Amount you invest", "From ₹1,000, in multiples of ₹100. No upper limit", "1,00,000")
           + fld("rate", "Interest rate, % a year", f"{pct('nsc')} for certificates bought {q}; fixed for five years",
                 pct("nsc")[:-1], dec=True, val=f"{RATES['nsc']:g}")
           + sel("yr", "Tax year you buy it", years, "Bought one earlier? Pick that year and the rate on your certificate",
                 pick="2026"))
        + fs("Your tax",
             rg() + fld("salary", "Your salary or pension a year", "Before the standard deduction", "12,00,000", p="salary")
             + fld("oinc", "Other income a year", "Other interest, rent after its 30% deduction, and the like", "0")
             + fld("c80", "Other 80C you claim each year", "EPF, PPF, life cover and the rest", "0")
             + fld("age", "Your age", "60 or more changes the old regime’s slabs", "35", p="age"))
    )
    nsc = dict(
        slug="nsc-calculator", rates=True, group="schemes", order=45,
        name="NSC calculator",
        blurb="National Savings Certificate: maturity value, the interest to declare each year, and the 80C on reinvested interest.",
        keywords=["nsc", "national savings certificate", "post office", "80c", "accrued interest", "reinvested interest"],
        h1="National Savings Certificate (NSC) calculator",
        lede="See what an NSC is worth after five years, the interest you must declare in each tax year even though "
             "nothing is paid out, and how much of it counts for 80C in the old regime.",
        form=nsc_form, script="t/ssav-calc.js", data=DATA, css=CSS,
        example={"amt": "100000"},
        assume="Counts each certificate year’s interest in the tax year that year ends in, at today’s income and "
               "2026-27 tax rules.",
        related=["nsc", "section-80c", "tax-saver-fd", "ppf", "check-ais-and-form-26as"],
        who=["salaried", "inv", "senior"],
        sections=[
            ("How it works", ui.steps([
                ("You buy a certificate", "At a post office, from ₹1,000 in multiples of ₹100, with no upper limit. The "
                 "rate on the day you buy stays for five years."),
                ("Interest is added, not paid", "At the end of each year the interest is added to the certificate. For "
                 "the first four years the scheme treats it as reinvested on your behalf."),
                ("You declare it every year", "The interest is taxable as income from other sources in the year it is "
                 "added, even though you receive nothing until maturity."),
                ("80C counts it twice over", "In the old regime, what you invest counts for 80C (now section 123) in "
                 "the year you buy, and each of the first four years’ interest counts again as a fresh investment. The "
                 "fifth year’s interest is taxed and doesn’t count."),
            ])),
            ("A worked example", f"<p>You invest ₹1,00,000 at {pct('nsc')} in 2026-27 and earn a salary of ₹15 lakh.</p>"
             + ui.table(["Tax year", "Interest to declare", "Counts for 80C"], [
                 ["2027-28", "₹7,700", "Yes"], ["2028-29", "₹8,293", "Yes"], ["2029-30", "₹8,931", "Yes"],
                 ["2030-31", "₹9,619", "Yes"], ["2031-32", "₹10,360", "No: final year"]])
             + ui.bullets([
                 "The certificate pays ₹1,44,903 in 2031-32: ₹1,00,000 × 1.077⁵.",
                 "Old regime, with no other 80C: the purchase saves ₹31,200 in 2026-27. In the next four years each "
                 "year’s interest is taxed but also deducted, so it costs nothing. Only the last ₹10,360 is taxed: "
                 "₹3,232 at 30% plus cess.",
                 "New regime: each year’s interest is taxed at 15% plus cess, ₹7,005 over the five years, and nothing "
                 "counts for 80C.",
             ])),
            ("The rules", ui.bullets([
                "Term: five years from the date you buy. It can be closed earlier only on the holder’s death, when a "
                "pledgee forfeits it, or on a court order.",
                f"Rate: {pct('nsc')} for certificates bought {q}, compounded yearly and fixed for the term.",
                "You can pledge it as security for a loan with a bank or another approved lender.",
                "Tax: the interest is taxable each year; there is no TDS exemption to rely on, so check your AIS. In the "
                "old regime the purchase and the first four years’ interest count for 80C, within ₹1.5 lakh in all.",
            ])),
            ("Mistakes to avoid", ui.bullets([
                "<b>Not declaring the interest.</b> Nothing is paid out, but the interest is income every year. "
                "Leaving it out until maturity bunches it into one year and can cost you a notice.",
                "<b>Forgetting the reinvested interest under 80C.</b> In the old regime, years one to four’s interest "
                "counts as a fresh investment if your ₹1.5 lakh isn’t already full.",
                "<b>Claiming 80C on the last year.</b> The fifth year’s interest is paid out at maturity, so it is "
                "taxed without a deduction.",
            ])),
            ("Questions", ui.faq([
                ("What interest do I show for 2026-27 on an NSC I bought earlier?", "Pick the year you bought it and the "
                 "rate printed on the certificate. The highlighted row in the table is 2026-27."),
                ("Is NSC better than a tax-saver FD?", "Both lock money for five years and both count for 80C in the "
                 f"old regime. NSC pays {pct('nsc')} for {q}; compare your bank’s rate with the "
                 f"{tool('tax-saver-fd-calculator', 'tax-saver FD calculator')}."),
                ("Is there TDS on NSC?", "The interest is taxable whether or not any tax is deducted, so declare it "
                 "yourself each year."),
                ("Can NRIs buy NSC?", "New certificates are for residents. If you became an NRI while holding one, it "
                 "runs to maturity; check with the post office."),
            ])),
        ],
        sources=S_RATES + [
            ("National Savings Certificates (VIII Issue) Scheme, 2019 (G.S.R. 919(E)), as reproduced",
             "https://taxguru.in/finance/national-savings-certificates-viii-issue-scheme-2019.html"),
            ("Income Tax Department: Circular No. 405 of 1985 on NSC interest deemed reinvested under 80C",
             "https://www.incometaxindia.gov.in/w/405-circular-no.-405-dated-15-01-1985"),
            ("Income Tax Department: Circular No. 15 of 2001", "https://wm.incometaxindia.gov.in/w/15-circular-no.-15-dated-12-12-2001"),
            S_123,
        ],
        verified=CHECKED,
    )

    # ------------------------------------------------------------------ KVP
    kvp_form = (
        fs("Your certificate",
           fld("amt", "Amount you invest", "From ₹1,000, in multiples of ₹100. No upper limit", "1,00,000")
           + fld("rate", "Interest rate, % a year", f"{pct('kvp')} for certificates bought {q}: it doubles in "
                 f"{KVP_MONTHS} months", pct("kvp")[:-1], dec=True, val=f"{RATES['kvp']:g}"))
        + fs("Your tax",
             seg("basis", "When you declare the interest", [("yr", "Each year"), ("end", "All at maturity")],
                 "Pick one way and keep to it")
             + rg() + fld("salary", "Your salary or pension a year", "Before the standard deduction", "12,00,000", p="salary")
             + fld("oinc", "Other income a year", "Other interest, rent after its 30% deduction, and the like", "0")
             + fld("ded", "Deductions you claim, old regime", "80C, 80D and the rest (now sections 123 to 154), in all", "0")
             + fld("age", "Your age", "60 or more changes the old regime’s slabs", "35", p="age"))
    )
    kvp = dict(
        slug="kvp-calculator", rates=True, group="schemes", order=55,
        name="Kisan Vikas Patra (KVP) calculator",
        blurb="When your KVP doubles, the interest year by year, and the tax if you declare it each year or all at maturity.",
        keywords=["kvp", "kisan vikas patra", "double money", "115 months", "post office", "accrual"],
        h1="Kisan Vikas Patra (KVP) calculator",
        lede="KVP doubles your money in a fixed number of months. See when, how the interest builds up, and what the tax "
             "comes to if you declare it every year or all at once when it matures.",
        form=kvp_form, script="t/ssav-calc.js", data=DATA, css=CSS,
        example={"amt": "100000"},
        assume="Spreads the interest year by year at the rate, compounding yearly, and uses today’s income and "
               "2026-27 tax rules for every year.",
        related=["choose-the-cheaper-regime", "rebate-87a-new-regime", "marginal-relief-12-lakh", "check-ais-and-form-26as"],
        who=["inv", "farmer"],
        sections=[
            ("How it works", ui.steps([
                ("You buy a certificate", "At a post office or an authorised bank, from ₹1,000 in multiples of ₹100, "
                 "with no upper limit."),
                ("It doubles in a fixed time", f"For certificates bought {q} the rate is {pct('kvp')} and the money "
                 f"doubles in {KVP_MONTHS} months, 9 years and 7 months. Both stay fixed until it matures."),
                ("No 80C", "Unlike NSC, KVP gets no deduction in either regime."),
                ("The interest is taxable", "Declare it each year as it builds up, or all of it in the year the "
                 "certificate matures or is cashed. Pick one way and keep to it."),
            ])),
            ("Each year or all at maturity?", "<p>Interest that builds up without being paid out can be declared as it "
             "accrues, each year, or when you receive it. The old Act (section 145) let income from other sources follow "
             "either method if you kept to it year after year. Which costs less depends on your income:</p>"
             + ui.bullets([
                 "<b>Each year</b> spreads about ₹7,500 to ₹13,400 a year on ₹1 lakh over ten tax years, so the interest "
                 "is taxed at your normal rate and often stays inside the new regime’s ₹12 lakh rebate.",
                 "<b>All at maturity</b> puts the whole ₹1 lakh into one year, which can push you into a higher slab or "
                 "past the rebate. It can suit you if you expect a much lower income in that year, such as after "
                 "retiring.",
             ]) + "<p>If you aren’t sure which you have been following, or want to change, ask a chartered accountant "
                  "first.</p>"),
            ("A worked example", f"<p>You invest ₹1,00,000 at {pct('kvp')}. It doubles to ₹2,00,000 in "
             f"{KVP_MONTHS} months.</p>" + ui.bullets([
                 "Year 1’s interest is ₹7,500; year 9’s is ₹13,376; the last seven months add ₹8,276 to reach exactly "
                 "₹2,00,000.",
                 "Salary ₹12 lakh, new regime: ₹11,25,000 of taxable income plus at most ₹13,376 a year stays under "
                 "₹12 lakh, so declaring it each year costs nothing.",
                 "Declared all at maturity, the ₹1,00,000 takes taxable income to ₹12,25,000. Marginal relief caps the "
                 "tax at the ₹25,000 above ₹12 lakh, plus cess: ₹26,000.",
                 "Salary ₹20 lakh, old regime: every rupee is taxed at 30% plus cess, so it is about ₹31,200 either way.",
             ])),
            ("The rules", ui.bullets([
                "Who: residents, alone or jointly, or for a minor. A certificate can be transferred to another person "
                "or pledged.",
                f"Rate and term: {pct('kvp')}, doubling in {KVP_MONTHS} months, for certificates bought {q}. Older "
                "certificates keep the rate and term printed on them.",
                "Cashing early: allowed after 2 years and 6 months, at a value from the post office’s table, and on the "
                "holder’s death, a pledgee’s forfeiture or a court order.",
                "Tax: no 80C; the interest is income from other sources.",
            ])),
            ("Questions", ui.faq([
                ("Is KVP tax-free?", "No. The interest is taxable; only the amount you invested comes back tax-free."),
                ("Does KVP count for 80C?", f"No. For 80C look at the {tool('nsc-calculator', 'NSC calculator')}, the "
                 f"{tool('tax-saver-fd-calculator', 'tax-saver FD calculator')} or the "
                 f"{tool('ppf-calculator', 'PPF calculator')}."),
                ("Why are my months different?", "The months to double are set with the rate. Certificates bought at "
                 "other rates double in a different number of months, printed on the certificate. If you type another "
                 "rate here we work out the months from it."),
                ("Is it worth it?", f"{pct('kvp')} before tax. Over nine and a half years, compare it with PPF’s "
                 f"{pct('ppf')} tax-free; use the {tool('inflation-calculator', 'inflation calculator')} to see what "
                 "the doubled sum will buy."),
            ])),
        ],
        sources=S_RATES + [
            ("National Savings Institute: Kisan Vikas Patra", "https://www.nsiindia.gov.in/InternalPage.aspx?Id_Pk=56"),
            ("Kisan Vikas Patra Scheme, 2019, as reproduced", "https://taxguru.in/finance/kisan-vikas-patra-scheme-2019-detailed-analysis.html"),
            ("India Post: savings schemes", "https://www.indiapost.gov.in/banking-services/savings"),
        ],
        verified=CHECKED,
    )

    # ------------------------------------------------------------------ Tax-saver FD
    fd_form = (
        fs("Your deposit",
           fld("amt", "Amount you deposit", "Up to ₹1.5 lakh a year", "1,50,000")
           + fld("rate", "Interest rate, % a year", f"Your bank’s five-year tax-saver rate. Post office: {pct('td5')}",
                 "6.5", dec=True)
           + sel("pay", "How the interest comes", [("cum", "Added every quarter (most banks)"),
                                                  ("q", "Paid out every quarter"),
                                                  ("po", "Post office five-year deposit")], pick="cum"))
        + fs("Your tax",
             rg() + fld("salary", "Your salary or pension a year", "Before the standard deduction", "12,00,000", p="salary")
             + fld("oinc", "Other income a year", "Rent after its 30% deduction, and the like", "0")
             + fld("c80", "Other 80C you claim", "EPF, PPF, life cover and the rest", "0")
             + fld("age", "Your age", "60 or more: TDS starts at ₹1 lakh, and 80TTB", "35", p="age"))
        + opt("Interest from other deposits",
              fld("oint", "Other bank and post office interest a year", "Counts for 80TTB if you are 60 or more", "0")
              + fld("same", "Other interest from the same bank", "Counts towards the TDS limit", "0"))
        + opt("Compare with ELSS",
              fld("elss", "Return you expect from an ELSS fund, % a year", "No fund promises a return: its value can fall",
                  "10", dec=True))
    )
    fd = dict(
        slug="tax-saver-fd-calculator", rates=True, group="schemes", order=50,
        name="Tax-saver FD calculator",
        blurb="A five-year tax-saver deposit after tax on the interest, with the 80C saving, TDS, and PPF and ELSS side by side.",
        keywords=["tax saver fd", "5 year fd", "fixed deposit", "80c", "tds", "post office time deposit", "bank fd"],
        h1="Tax-saver FD calculator",
        lede="A five-year tax-saver deposit counts for 80C in the old regime, but its interest is taxed every year. See "
             "what you keep after tax, and how that compares with PPF and an ELSS fund.",
        form=fd_form, script="t/ssav-calc.js", data=DATA, css=CSS,
        example={"amt": "150000", "rate": "6.5", "regime": "old", "salary": "1500000"},
        assume="Taxes the interest each year as it builds up, at today’s income and 2026-27 tax rules.",
        related=["tax-saver-fd", "section-80c", "tds-on-interest-for-seniors-above-1-lakh", "form-15g-15h",
                 "deposit-interest-for-seniors-80ttb", "ppf", "elss"],
        who=["salaried", "senior", "inv"],
        sections=[
            ("How it works", ui.steps([
                ("You deposit up to ₹1.5 lakh", "In a five-year tax-saver deposit at a bank, or a five-year time deposit "
                 "at the post office. It can’t be broken early or pledged for a loan."),
                ("80C saves tax once", "In the old regime the deposit comes off your taxable income in the year you make "
                 "it, within the ₹1.5 lakh shared with EPF, PPF, life cover and the rest. The new regime has no 80C."),
                ("The interest is taxed every year", "Whether it is paid out or added to the deposit, each year’s "
                 "interest is income from other sources, taxed at your slab rate."),
                ("TDS above the limit", "The bank deducts 10% TDS once your interest there passes ₹50,000 in a year, or "
                 "₹1 lakh if you are 60 or more (section 194A, now section 393)."),
            ])),
            ("A worked example", "<p>You earn ₹15 lakh, use the old regime, already have ₹50,000 of 80C, and put "
             "₹1,00,000 in a tax-saver FD at 7%, with interest added every quarter.</p>" + ui.bullets([
                 "It grows by (1 + 7% ÷ 4)⁴ − 1 = 7.19% a year, to ₹1,41,478 after five years.",
                 "80C: the ₹1,00,000 fills your limit and saves ₹31,200 in the year you deposit.",
                 "Tax on the interest at 30% plus cess: ₹2,242, ₹2,403, ₹2,576, ₹2,761 and ₹2,959, ₹12,941 in all.",
                 "You keep ₹1,28,537, about 4.94% a year after tax.",
                 f"The same ₹1,00,000 in PPF at {pct('ppf')} would be ₹1,40,912 after five years, tax-free, but PPF "
                 "runs for 15 years.",
             ])),
            ("Tax-saver FD, PPF or ELSS?", ui.table(["", "Tax-saver FD", "PPF", "ELSS"], cls="ssav-txt", rows=[
                ["80C, old regime", "Yes", "Yes", "Yes"],
                ["Return", "Fixed, your bank’s rate", f"{pct('ppf')} for {q}, set every quarter", "Not fixed: it moves with shares"],
                ["Tax on returns", "Interest taxed every year", "Tax-free", "Gains over ₹1.25 lakh a year taxed at 12.5%"],
                ["Locked in", "5 years", "15 years; part withdrawals from year 7", "3 years"],
            ]) + f"<p>All three get the same 80C, so what differs is the return after tax and how long the money is "
                 f"locked. See the {tool('ppf-calculator', 'PPF calculator')} and the "
                 f"{tool('elss-calculator', 'ELSS calculator')}.</p>"),
            ("Mistakes to avoid", ui.bullets([
                "<b>Opening one in the new regime.</b> There is no 80C, so you lock money for five years for nothing. "
                "An ordinary FD pays similar interest and can be broken.",
                "<b>Ignoring the interest until maturity.</b> It is taxable each year as it builds up, and banks deduct "
                "TDS on it each year. Check your AIS.",
                "<b>Opening it jointly and expecting both to claim.</b> Only the first holder gets the 80C deduction.",
                "<b>Not giving Form 121 when your tax is nil.</b> The old Forms 15G and 15H are now Form 121; give it to "
                "the bank at the start of the year to stop TDS.",
            ])),
            ("Questions", ui.faq([
                ("Can I break a tax-saver FD early?", "No, except on the holder’s death. It also can’t be pledged for "
                 "a loan."),
                ("Do seniors get a higher TDS limit?", "Yes: from April 2025, no TDS until a senior’s interest from one "
                 "bank passes ₹1 lakh in a year, against ₹50,000 for others."),
                ("Is the post office five-year deposit the same?", f"It also counts for 80C. It pays {pct('td5')} for "
                 f"{q}, worked out quarterly and paid yearly."),
                ("Which regime should I use?", f"Work out both with the {tool('old-vs-new', 'old vs new calculator')}. "
                 "80C helps only if the old regime is cheaper for you."),
            ])),
        ],
        sources=[S_RATES[0], S_RATES[1],
                 ("Bank Term Deposit Scheme, 2006 and section 80C deposits, as explained",
                  "https://taxguru.in/income-tax/investment-fixed-deposits-income-tax-deduction-aam-aadmi.html"),
                 S_TDS, S_153, S_123],
        verified=CHECKED,
    )
    return [ssy, scss, nsc, kvp, fd]
