"""Retirement savings schemes: PPF, EPF (with EPS), NPS and NPS Vatsalya. See _src/TOOLS.md.

Rates and limits live in the dicts below, each with the period it applies to, so a quarterly or yearly
update is one edit here. The scripts read them from the page (TB.T.data()), and the form defaults use them too.
"""
import datetime
import config as C  # noqa: E402
from taxjs import F  # noqa: E402  Budget figures, read from static/tax.js

CHECKED = "2026-12-09"

# Public Provident Fund. The rate is set every quarter by the Ministry of Finance.
PPF = dict(
    rate=7.1, rate_for=C.RATE_QTR["span"],
    next="The rate for January to March 2027 is due by 31 December 2026.",
    next_until=C.RATE_QTR["end"],  # the "next" sentence is shown up to this day, India time (data-until; sret-ppf.js)
    min=500, max=150000, now=2026,  # now: the tax year (by its first calendar year) the projection starts in
)
# The "next" sentence on the page, built hidden and shown by site.js up to PPF["next_until"], India time; removed after.
NEXT = f' <span data-until="{PPF["next_until"]}" hidden>{PPF["next"]}</span>'
# Round 61: from the day after PPF["next_until"] until RATE_QTR is moved on, say the next rate is not on the site yet.
NEXT += (f'<span data-from="{(datetime.date.fromisoformat(PPF["next_until"]) + datetime.timedelta(days=1)).isoformat()}" '
         'hidden> The rate for the next quarter is not on this site yet: check India Post or the National Savings '
         'Institute.</span>')
# Employees' Provident Fund and the Employees' Pension Scheme.
EPF = dict(
    rate=8.25, rate_for="2025-26",
    ceil=25000, ceil_from="17 September 2026", old_ceil=15000,
    ee=0.12, er=0.12, eps=0.0833,
    thr=250000, thr2=500000,  # yearly own contributions whose interest stays tax-free (₹5 lakh with no employer share)
    cap=750000,  # employer EPF, NPS and superannuation together, a year
    min_pension=1000, eps_age=58, eps_min_years=10, bonus_after=20,
)
# National Pension System, Tier I. b1 and c80 are TB.tax.L.nps1b and TB.tax.L.c80 (static/tax.js).
NPS = dict(
    lump_max=dict(pvt=0.8, self=0.8, govt=0.6), tax_free=0.6, small=800000,
    b1=F.L["nps1b"], c80=F.L["c80"], ccd1=dict(pvt=0.10, govt=0.10, self=0.20),
    ccd2=dict(new=0.14, old_pvt=0.10, old_govt=0.14), cap=750000,
    exit_from="December 2025",
)
# NPS Vatsalya, for children under 18.
VATSALYA = dict(min=250, small=800000, lump_max=0.8, b1=F.L["nps1b"], wd=0.25, wd_after=3)

GOV = "https://www.pib.gov.in/PressReleasePage.aspx?PRID="


def _ppf_apr(dep, years, rate):
    """Balance after `years` tax years of `dep` paid by 5 April, interest added each 31 March (as sret-ppf.js)."""
    b, out = 0, []
    for _ in range(years):
        i = round((b + dep) * rate / 100)
        b = b + dep + i
        out.append((i, b))
    return out


def _years():
    now = PPF["now"]
    lab = lambda y: f"{y}-{str(y + 1)[2:]}"
    opts = [(str(now), lab(now)), (str(now + 1), lab(now + 1))]
    return opts + [(str(y), lab(y)) for y in range(now - 1, now - 16, -1)]


MONTHS = [("4", "April"), ("5", "May"), ("6", "June"), ("7", "July"), ("8", "August"), ("9", "September"),
          ("10", "October"), ("11", "November"), ("12", "December"), ("1", "January"), ("2", "February"), ("3", "March")]


def _ppf(ui):
    fld, seg, sel = ui.fld, ui.seg, ui.sel
    r = PPF["rate"]
    ex = _ppf_apr(150000, 16, r)
    final, total_int = ex[-1][1], ex[-1][1] - 150000 * 16
    late = _ppf_apr(150000, 15, r)[-1][1] + 150000
    form = (
        ui.fs("Your deposits",
              fld("dep", "Deposit each year", "From ₹500 to ₹1,50,000 in a tax year, April to March", "1,50,000")
              + seg("when", "When you pay it in", [("apr", "By 5 April"), ("mon", "Monthly"), ("mar", "Late March")],
                    "Money in by the 5th of a month earns interest for that month. Monthly: a twelfth by each 5th")
              + fld("rate", "Interest rate, % a year", f"{r}% for {PPF['rate_for']}. It can change every quarter",
                    str(r), dec=True, val=str(r)))
        + ui.fs("Your account",
                sel("open", "Tax year you open it, or opened it", _years(), "2026-27 is the year from April 2026. Pick an earlier year for an account you already have", pick=str(PPF["now"]))
                + sel("omon", "Month you open it", MONTHS, "Changes only the first year", pick="4")
                + fld("bal", "Balance on 1 April 2026", "Only for an account opened before this tax year: see your "
                      "passbook. It includes the interest added on 31 March")
                + sel("keep", "How long you keep it", [("0", "At maturity"), ("5", "+5 years"), ("10", "+10 years"),
                                                       ("15", "+15 years"), ("20", "+20 years")],
                      "Maturity is after 15 full tax years; you can extend in blocks of five")
                + seg("ext", "In the extra years", [("dep", "Keep depositing"), ("none", "Stop depositing")],
                      "Only matters if you extend"))
        + ui.opt("Tax you save this year",
                 seg("regime", "Your regime", [("new", "New"), ("old", "Old")], p="regime")
                 + fld("salary", "Gross salary a year", "To work out the tax your deposit saves", p="salary")
                 + fld("c80", "Other 80C this year", "Your EPF, life cover, ELSS, children’s tuition fees, home-loan "
                       "principal"))
    )
    rules = ui.bullets([
        "<b>Deposits.</b> At least ₹500 and at most ₹1,50,000 in a tax year, in multiples of ₹50, in one go or in "
        "parts. Deposits above ₹1,50,000 earn no interest and get no deduction.",
        "<b>One account each.</b> You can also open one as guardian for each minor child, but what you put in your "
        "own and your children’s accounts shares the same ₹1,50,000.",
        "<b>Miss a year and it lapses.</b> An account that doesn’t get the ₹500 minimum is discontinued. To revive it "
        "before maturity, pay ₹500 for each year missed plus a ₹50 fee. The scheme text doesn’t make clear whether the fee is paid once or for each year; ask your post office or bank.",
        "<b>Loans in years 3 to 6.</b> From the third tax year (counting the year you open it as the first) to the "
        "sixth, you can borrow up to 25% of the balance at the end of the second year before the year you borrow. "
        "Repay the loan within 36 months, then interest at 1% a year; if it isn’t repaid in 36 months, the interest "
        "is 6% a year. One loan at a time.",
        "<b>Withdrawals from year 7.</b> Once a tax year, up to half of the lower of two balances: the one at the end "
        "of the fourth year before, and the one at the end of last year.",
        "<b>Maturity and extensions.</b> It matures at the end of the 15th full tax year after the year you open it. "
        "You can then keep it for five years at a time, as often as you like. Without deposits, you can take out any "
        "amount once a year. With deposits (you must ask for this within a year of maturity), you can take out up to "
        "60% of the balance at the start of each five-year block, once a year.",
        "<b>Closing early.</b> After five full years, only for treatment of a serious illness in the family, higher "
        "education, or a change in your residency, and the interest is cut by 1% a year for the whole period.",
    ])
    return dict(
        slug="ppf-calculator", rates=True,
        next=[("tax-saving-plan", "Plan your tax saving"), ("deduction-checker", "Check which deductions you can claim")],
        group="schemes",
        layout="stack",
        order=10,
        name="PPF calculator",
        blurb="What your PPF grows to by maturity and with extensions, year by year, and what paying by 5 April adds.",
        keywords=["public provident fund", "ppf interest", "ppf maturity", "ppf extension", "ppf loan",
                  "ppf withdrawal", "80c", "7.1%", "post office", "tax-free"],
        h1="PPF calculator",
        lede="Type what you put into your Public Provident Fund each year to see what it grows to, tax-free, when it "
             "matures and if you extend it, year by year, with the loans and withdrawals you could take along the way.",
        form=form,
        script="t/sret-ppf.js",
        example={"dep": "150000"},
        out_title="Your PPF",
        empty="Enter what you will deposit each year.",
        assume=f"Assumes {r}% a year throughout, deposits made on time each year and nothing borrowed or withdrawn.",
        related=["ppf", "section-80c", "sukanya-samriddhi", "nsc", "elss"],
        who=["salaried", "biz", "parent", "inv"],
        data=dict(PPF),
        sections=[
            ("How PPF interest works", ui.steps([
                ("Worked out every month", f"Each month earns {r}% ÷ 12 on the lowest balance between the close of the "
                 "5th and the end of the month. Money that arrives on the 6th misses that month."),
                ("Added once a year", "The year’s interest is credited on 31 March. From April it earns interest too, so "
                 "the account compounds once a year."),
                ("Runs 15 full years", "The account matures at the end of the 15th full tax year after the year you open "
                 "it. Open it in April and that is 16 tax years, with 16 deposits."),
                ("Then five years at a time", "You can extend it in blocks of five years, with or without new "
                 "deposits, for as long as you like. The interest stays tax-free."),
                ("The rate can change each quarter", f"The government sets it every quarter. It was set at {r}% for "
                 f"{PPF['rate_for']}, as it has been every quarter since April 2020.{NEXT}"),
            ])),
            ("A worked example", f"<p>Open an account in April and put in ₹1,50,000 by 5 April every year at {r}%:</p>"
             + ui.table(["Year", "Balance after the deposit", f"Interest at {r}%", "Balance on 31 March"], [
                 ["1", "₹1,50,000", ui.inr(ex[0][0]), ui.inr(ex[0][1])],
                 ["2", ui.inr(ex[0][1] + 150000), ui.inr(ex[1][0]), ui.inr(ex[1][1])],
                 ["3", ui.inr(ex[1][1] + 150000), ui.inr(ex[2][0]), ui.inr(ex[2][1])],
                 ["16", ui.inr(ex[14][1] + 150000), ui.inr(ex[15][0]), ui.inr(final)]])
             + f"<p>After 16 deposits, ₹24 lakh in all, the account holds <b>{ui.inr(final)}</b>: "
               f"{ui.inr(total_int)} of it is interest, and none of it is taxed. Pay each year’s ₹1,50,000 in late March "
               f"instead and you end with {ui.inr(late)}, {ui.inr(final - late)} less, because each deposit misses a "
               f"year of interest.</p>"),
            ("Why the 5th of the month matters", ui.bullets([
                f"₹1,50,000 paid in on 5 April earns 12 months of interest in its first year: {ui.inr(ex[0][0])}.",
                f"Paid on 6 April it misses April and earns 11 months: {ui.inr(round(150000 * r / 100 * 11 / 12))}.",
                "Paid in late March, it earns nothing until the next year, though it still counts for that year’s 80C.",
                "If you pay monthly, pay by the 5th. A standing instruction for the 1st to the 4th does it for you.",
            ])),
            ("The rules", rules),
            ("Tax", ui.bullets([
                "<b>Deposits</b> come off your income under section 80C (now section 123) in the old regime, within "
                "the ₹1,50,000 limit you share with EPF, ELSS, life cover, tuition fees and home-loan principal. "
                "Deposits in your spouse’s or children’s accounts count for you too, within the same limit.",
                "<b>Interest</b> is tax-free in both regimes: section 10(11) of the old Act, Schedule II of the "
                "Income-tax Act, 2025. Show it as exempt income in your return.",
                "<b>The maturity amount</b> and withdrawals are tax-free too.",
                "<b>The new regime</b> gives no deduction for deposits, but the tax-free interest still makes PPF "
                "worth more than a taxed deposit at the same rate.",
            ])),
            ("Common mistakes", ui.bullets([
                "Paying the yearly deposit after the 5th of April, or on the last day of March, and losing interest "
                "on it.",
                "Putting more than ₹1,50,000 into your own and a child’s accounts together. The extra earns nothing.",
                "Letting the account lapse by missing the ₹500 minimum in a year.",
                "Meaning to keep depositing after maturity but not asking for an extension with deposits within a "
                "year. Without that request the account carries on without deposits.",
                f"Comparing PPF with a fixed deposit at the same rate. A taxed deposit needs a much higher rate to "
                f"match {r}% tax-free; the calculator shows it once you enter your salary.",
            ])),
            ("Questions", ui.faq([
                ("Is PPF interest taxable in the new regime?", "No. The interest and the maturity amount are tax-free "
                 "in both regimes. Only the deduction for deposits is old-regime only."),
                ("What is the PPF rate for January to March 2027?", NEXT.lstrip() + " The government has kept it at "
                 f"{r}% every quarter since April 2020, but it can change."),
                ("Can I have two PPF accounts?", "No, one each. A second account opened by mistake earns no interest "
                 "unless it is merged into the first. You can run a separate one for a minor child as guardian."),
                ("Does the year I open the account count?", "Not towards the 15 years. The account runs for the rest "
                 "of the year you open it and then 15 full tax years, so opening it in April gets you the most "
                 "deposits."),
                ("Can I borrow and withdraw at the same time?", "Loans are for years 3 to 6 and withdrawals start in "
                 "year 7, so they don’t overlap. A new loan needs the last one repaid."),
                ("What happens after it matures if I do nothing?", "It carries on, without deposits, earning interest "
                 "at the PPF rate, and you can take money out once a year. You can close it whenever you like."),
            ])),
        ],
        sources=[
            ("Ministry of Finance, Department of Economic Affairs: small savings rates by quarter, including " +
             C.RATE_QTR["label"], "https://dea.gov.in/budget-division/475"),
            ("Public Provident Fund Scheme, 2019 (G.S.R. 915(E), 12 December 2019), India Post",
             "https://www.indiapost.gov.in/documents/offerings/schemesandservices/posb/PublicProvidentFundScheme2019English.pdf"),
            ("Income Tax Department: section navigator, 10(11) to Schedule II of the Income-tax Act, 2025",
             "https://www.incometaxindia.gov.in/documents/20117/43138/new-income-tax-bill-2025-navigator.pdf"),
            ("Income Tax Department: Schedule II, Income-tax Act, 2025",
             "https://www.incometaxindia.gov.in/documents/20117/42998/SCH-II_2025-11-02_04-43-50_0debac_en.pdf/ef97793c-f9ad-9b7c-63d0-d280a98af0bc?version=1.0&t=1774339502671"),
        ],
        verified=CHECKED,
    )


def _epf(ui):
    fld, seg = ui.fld, ui.seg
    e = EPF
    r = e["rate"]
    # round-109 H34: pay, age and balance first, the rest folded. Every box keeps its name and default; a fold with a figure in it
    # opens by itself (openFilled in static/tools.js).
    form = (
        ui.fs("Your PF today",
              fld("basic", "Basic pay and DA, a year", "From your payslip: monthly basic and DA × 12", "6,00,000", p="basic")
              + fld("age", "Your age", "", "30", dec=True, p="age")
              + fld("bal", "EPF balance now", "Optional: yours and your employer’s, from the EPF passbook"))
        + ui.opt("Retirement age, pay rise and interest rate",
              fld("ret", "Age you retire", "EPF retirement is usually at 58; some employers keep you to 60", "58",
                    dec=True, val="58")
              + fld("grow", "Pay rise each year, %", "Average over your career", "5", dec=True, val="5")
              + fld("rate", f"EPF interest rate, % (declared for {e['rate_for']})",
                    f"The latest declared rate we know of. The rate for {C.TAX_YEAR} is not on this site yet. Change it to try another", str(r),
                    dec=True, val=str(r)),
              f"We assume 58, 5% and {r}%")
        + ui.opt("How PF is paid, and extra PF (VPF)",
                seg("base", "Your employer pays PF on", [("full", "Full basic"), ("cap", "Capped wages")],
                    f"Capped: wages up to ₹{e['ceil']:,} a month, the ceiling from {e['ceil_from']}")
                + seg("eps", "In the pension scheme (EPS)?", [("yes", "Yes"), ("no", "No")],
                      "No if you first joined PF after 1 September 2014 earning above ₹15,000 a month and still earn "
                      f"above ₹{e['ceil']:,}")
                + fld("vpf", "Voluntary PF (VPF), % of basic", "Extra you choose to put in through payroll", "0", dec=True),
                "We assume PF on full basic, no VPF")
        + ui.opt("EPS pension",
                 fld("epsy", "Years in EPS so far", "Your service in the pension scheme, across jobs", "0", dec=True))
        # ---- BEGIN round-88 epf-calculator: before and after the ceiling (static/t/sret-epf.js ceilDiff)
        + '<div lang="en-IN">' + ui.opt(
            f"What did the ₹{e['ceil']:,} ceiling change for you?",
            ui.sel("cwas", f"Your PF before {e['ceil_from']}",
                   [("", "Choose"), ("cap", f"Paid on ₹{e['old_ceil']:,} only"), ("full", "Paid on my full basic"),
                    ("none", f"I was not in PF, because I earned over ₹{e['old_ceil']:,}")],
                   f"Look at a payslip from August 2026. PF of ₹{round(e['old_ceil'] * e['ee']):,} means it was paid on ₹{e['old_ceil']:,}")
            + ui.chk("cctc", "My employer’s PF is inside my CTC", "Then a bigger employer share also comes out of your pay"),
            "Optional: before and after") + "</div>"
        # ---- END round-88 epf-calculator
        + ui.opt("Tax",
                 ui.chk("noer", "My employer puts nothing into this fund", "Then the interest stays tax-free up to ₹5 lakh a year of your own contributions, not ₹2.5 lakh. Check with your payroll team")
                 + seg("regime", "Your regime", [("new", "New"), ("old", "Old")], p="regime")
                 + fld("salary", "Gross salary a year", "To put a figure on the tax", p="salary")
                 + fld("enps", "Employer’s NPS and superannuation, a year", "They share the ₹7.5 lakh limit with "
                       "your employer’s PF"))
    )
    return dict(
        slug="epf-calculator",
        next=[("epf-withdrawal-tax-calculator", "Tax on an EPF withdrawal"), ("tax-saving-plan", "Plan your tax saving"),
              ("epf-passbook-reconciler", "Is your PF reaching the passbook? Reconcile it", "en")],  # round-69 epf-passbook-reconciler
        group="schemes",
        layout="stack",
        also=["salary"],
        order=12,
        name="EPF calculator",
        blurb="Your provident fund at retirement and your EPS pension, with the new ₹25,000 wage ceiling and the "
              "tax rules.",
        keywords=["provident fund", "pf", "epf", "vpf", "eps", "pension", "uan", "epf interest", "8.25%",
                  "wage ceiling", "25000", "employer contribution", "7.5 lakh"],
        h1="EPF calculator",
        lede="Enter your basic pay and age to see what your Employees’ Provident Fund grows to by retirement, year by "
             "year, the pension the Employees’ Pension Scheme should pay, and whether any of the interest is taxed.",
        form=form,
        scripts=("t/grow-lib.js",),
        script="t/sret-epf.js",
        example={"basic": "600000", "age": "30"},
        out_title="Your EPF and pension",
        empty="Enter your basic pay and age.",
        assume=f"Assumes {r}% interest every year, the same pay rise each year and the ₹{e['ceil']:,} wage ceiling "
               f"from now on. The rate is the one declared for {e['rate_for']}.",
        related=["epf-and-vpf", "employer-pf-contribution", "epf-withdrawal-after-five-years",
                 "transfer-epf-when-changing-jobs", "section-80c", "gratuity"],
        who=["salaried", "govt"],
        data=dict(e),
        sections=[
            ("How your EPF builds up", ui.steps([
                ("You put in 12%", "Of your basic pay and dearness allowance (DA), every month, through payroll. You "
                 "can add more as voluntary PF (VPF); your employer doesn’t match it."),
                ("Your employer puts in 12%", f"If you are in the pension scheme, 8.33% of your wages up to "
                 f"₹{e['ceil']:,} a month (at most ₹2,083) goes to the Employees’ Pension Scheme (EPS). The rest of "
                 "the 12% goes to your EPF."),
                ("Interest every year", f"EPFO declares a rate for each year after it ends: {r}% for {e['rate_for']}. "
                 "It is worked out on the monthly balance and added at the end of the year, so it compounds yearly."),
                ("Tax-free at the end", "After five years of continuous service, the whole balance comes out "
                 "tax-free. EPS pays a monthly pension from 58 instead of a lump sum."),
            ])),
            (f"The ₹{e['ceil']:,} wage ceiling", ui.bullets([
                f"From <b>{e['ceil_from']}</b> the wage ceiling is ₹{e['ceil']:,} a month, up from ₹15,000, the first "
                "rise since 2014. It is notified under the Code on Social Security, 2020.",
                f"It sets the most that goes to EPS: 8.33% of ₹{e['ceil']:,}, about ₹2,083 a month, up from ₹1,250. "
                "That money leaves your EPF balance, so a bigger EPS share means a slightly smaller EPF lump sum.",
                f"Employers can still pay PF on your wages up to the ceiling only, or on your full basic pay. Check your "
                f"payslip: 12% of ₹{e['ceil']:,} is ₹3,000 a month.",
                f"People earning up to ₹{e['ceil']:,} a month who weren’t in EPS have been brought into it. If you "
                "joined PF after 1 September 2014 earning more than ₹15,000 and now earn more than "
                f"₹{e['ceil']:,}, you stay out of EPS, and your employer’s whole 12% goes to EPF.",
                # round-88
                f"<b>Example: basic of ₹30,000, PF paid on ₹{e['old_ceil']:,} until now.</b> Your own PF goes from ₹1,800 to ₹3,000 a month, so ₹1,200 "
                "less reaches your bank before tax. With your employer’s share, ₹2,400 more a month is saved: ₹1,567 to PF and ₹833 to the pension scheme. "
                "Open “What did the ceiling change for you?” above for your own figures.",
            ])),
            ("Your EPS pension", ui.bullets([
                "<b>The formula:</b> pensionable salary × years of service ÷ 70, as a monthly pension (as last notified under the 1995 scheme; check the current formula with EPFO). Pensionable "
                f"salary is your average wage over the last 60 months, capped at the ceiling.",
                "<b>Ten years</b> of EPS service is the least for a pension. With less, you get a lump sum "
                "(the withdrawal benefit) when you leave.",
                "<b>Two years are added</b> to your service once it reaches 20 years. This was the old scheme’s rule; we could not confirm it for the 2026 scheme.",
                "<b>At 58.</b> EPS membership ends at 58. You can take a reduced pension from 50 (4% less for each "
                "year short of 58), or put it off to 60 (4% more a year). These are also the old scheme’s figures, so check them with EPFO. The "
                + ui.tool("eps-pension-calculator", "EPS pension calculator") + " lets you change the cut.",
                f"<b>At least ₹{e['min_pension']:,} a month</b> as last notified (check the current figure with EPFO), and it isn’t raised with inflation.",
                "<b>New scheme, open question.</b> The Employees’ Pension Scheme, 2026 replaced the 1995 scheme in June "
                f"2026, and the ceiling rose in September. When it last rose, in 2014, service before the change was "
                "valued at the old ceiling. We couldn’t confirm how the 2026 rules value your years before "
                f"{e['ceil_from']}, so the calculator shows a range when it matters. Ask EPFO for your own figure.",
            ])),
            ("Tax on EPF", ui.bullets([
                "Withdrawing before five years? See the tax and TDS with the " + ui.tool("epf-withdrawal-tax-calculator", "EPF withdrawal tax calculator") + ".",
                "<b>Your share</b>, EPF and VPF, counts for section 80C (now section 123) in the old regime, within "
                "₹1,50,000.",
                f"<b>Interest</b> is tax-free on your own contributions up to ₹2,50,000 a year (₹5,00,000 if your "
                "employer puts nothing in, as in GPF). Interest on the part above is taxed each year at your slab "
                "rate as other income, under section 10(11) and 10(12) of the old Act and rule 9D.",
                f"<b>Your employer’s share</b> isn’t taxed as long as its EPF, NPS and superannuation payments for "
                f"you stay within ₹7,50,000 a year (section 17(1)(h) of the Income-tax Act, 2025). Above that, the "
                "excess and its returns are taxed as a perk. Budget 2026 dropped the older test of 12% of salary "
                "for this.",
                "<b>Withdrawals after five years</b> of continuous service, counting earlier jobs whose PF you "
                "transferred, are tax-free.",
                "<b>Withdrawals before five years</b> are taxed: your employer’s share and its interest as salary, "
                "interest on your share as other income, and your own share too if you claimed 80C on it. EPFO cuts "
                "TDS of 10% when the payout is ₹50,000 or more (more without PAN). If your total tax will be nil, a "
                "Form 121 declaration (the old 15G or 15H) stops the TDS.",
                "<b>Exceptions:</b> leaving early because of ill-health, your employer’s business closing or other "
                "reasons outside your control keeps it tax-free.",
            ])),
            ("A worked example", ui.steps([
                ("Basic and DA of ₹50,000 a month", "You put in 12%, ₹6,000. Your employer’s 12% is ₹6,000 too: "
                 "₹2,083 to EPS (8.33% of ₹25,000) and ₹3,917 to EPF."),
                ("₹9,917 a month into EPF", "₹1,19,004 over the year."),
                ("Interest for the year", f"Each month’s money earns {r}% ÷ 12 from the month after it goes in: "
                 f"₹9,917 × 66 months × {r}% ÷ 12 = ₹4,500."),
                ("End of the first year", "₹1,23,504, all of it tax-free if you stay five years or more."),
            ])),
            ("Common mistakes", ui.bullets([
                "Withdrawing your PF when you change jobs. Transfer it instead: it keeps the five-year count going "
                "and keeps compounding.",
                "Holding two UANs, which splits your service record. Ask EPFO to merge them.",
                "Putting so much into VPF that your own contributions pass ₹2,50,000 a year. The interest on the "
                "excess is taxed every year.",
                "Expecting a large EPS pension. Even 35 years at the ₹25,000 ceiling gives about ₹12,500 a month, "
                "fixed for life.",
                "Assuming the rate is fixed. EPFO declares it each year; it has been 8.25% for the last three years.",
            ])),
            ("Questions", ui.faq([
                ("What is the EPF interest rate for 2026-27?", "It isn’t declared yet. EPFO’s board recommends a "
                 "rate after the year ends, usually in February or March, and it is credited once the Finance "
                 f"Ministry agrees. {r}% was the rate for 2023-24, 2024-25 and 2025-26."),
                ("Does my employer’s EPS share come back to me?", "As a pension from 58 if you have ten years in "
                 "EPS, or as a lump sum withdrawal benefit if you leave with less. It doesn’t earn EPF interest."),
                ("Is VPF worth it?", f"It earns the EPF rate, {r}% last year, tax-free on your own contributions up "
                 "to ₹2,50,000 a year, and counts for 80C in the old regime. The catch: you can’t take it out freely "
                 "while you work."),
                ("Can I take money out while I work?", "Only as set advances, for things like illness, a home, "
                 "education or marriage, under EPFO’s rules. Those aren’t taxed."),
                ("What if I retire at 60?", "EPS stops at 58; from then your employer’s whole 12% goes to EPF. The "
                 "calculator does this for you."),
            ])),
        ],
        sources=[
            ("PIB: CBT recommends 8.25% EPF interest for 2025-26 (239th meeting)", GOV + "2234502"),
            ("PIB: Cabinet approves EPFO wage ceiling of ₹25,000 a month", GOV + "2310811"),
            ("PIB: Statutory wage ceiling under EPF raised to ₹25,000 a month", GOV + "2313790"),
            ("PIB: what the new ceiling changes for contributions, enrolment and EPS", GOV + "2314111"),  # round-88
            ("EPFO: Handbook on the Employees’ Pension Scheme",
             "https://www.epfindia.gov.in/site_docs/PDFs/EPFO_Rules-Regulations_PDFs/Handbook_EPS1995.pdf"),
            ("EPFO: frequently asked questions on pension", "https://www.epfindia.gov.in/site_en/FAQ.php"),
            ("PIB: EPFO on the Budget 2026 changes to income tax on provident funds", GOV + "2222490"),
            ("Income Tax Department: taxability of retirement benefits",
             "https://incometaxindia.gov.in/tutorials/77.taxability-of-retirement-benefits.pdf"),
        ],
        verified=CHECKED,
    )


def _nps(ui):
    fld, seg, sel = ui.fld, ui.seg, ui.sel
    n = NPS
    form = (
        # round-111 I37: age, the monthly amount (new box: mon) and the balance; the rest is folded, each fold saying what is
        # counted. Every older box keeps its name and default (own is still a year's amount, so old links give the same
        # figures), and a fold that holds a figure of your own opens by itself (openFilled in static/tools.js).
        ui.fs("You and your NPS",
              fld("age", "Your age", "", "30", dec=True, p="age")
              + fld("mon", "You put in each month", "Your own money, not your employer’s", "5,000")
              + fld("bal", "NPS balance now", "Optional, from your statement"))
        + ui.opt("Employer’s share, yearly amounts, yearly increase",
              fld("emp", "Your employer’s contribution, a year", "Corporate NPS through your employer", "0")
              + fld("own", "Your own contribution by the year", "If you pay yearly, or on top of the monthly amount: it is added. "
                    "₹50,000 of your own money a year fills the extra 80CCD(1B) deduction", "50,000")
              + fld("step", "Increase each year, %", "As your pay rises", "5", dec=True, val="5"),
              "We raise the amount 5% a year")
        + ui.opt("Returns and inflation",
                fld("eq", "Share in equity, %", "The share of your money in shares; the rest is in bonds", "50", dec=True, val="50")
                + fld("req", "Equity return, % a year", "A long-run guess, not a promise", "10", dec=True, val="10")
                + fld("rdebt", "Bond and government security return, % a year", "", "7", dec=True, val="7")
                + fld("band", "Width of the range, points either side", "How far below and above these returns the pension range goes", "2",
                      dec=True, val="2")
                + fld("inf", "Inflation, % a year", "To show your pension in today’s money", "6", dec=True, val="6"),
                "Half in shares at 10%, half in bonds at 7%, prices up 6%: guesses to change")
        + ui.opt("When you leave: age, lump sum, pension rate",
                sel("who", "You are", [("pvt", "Private job"), ("govt", "Government"), ("self", "Self-employed")],
                    "Government staff keep the older 60% limit on the lump sum", pick="pvt")
                + fld("exit", "Age you leave NPS", "Normal exit is at 60; you can stay invested up to 85", "60", dec=True,
                      val="60")
                + sel("lump", "Lump sum you take", [("60", "60%, tax-free"), ("80", "80%, the most"),
                                                   ("100", "100%, to ₹8 lakh"), ("40", "40%"), ("20", "20%"),
                                                   ("0", "None")], "60% is the most that is tax-free. Government "
                      "staff: at most 60%", pick="60")
                + fld("ann", "Annuity rate, % a year", "What an insurer pays for life on what you put in; compare "
                      "quotes when you retire", "6", dec=True, val="6"),
                "At 60, 60% as a lump sum, pension at 6% of the rest")
        + ui.opt("Tax you save this year",
                 seg("regime", "Your regime", [("new", "New"), ("old", "Old")], p="regime")
                 + fld("salary", "Gross salary a year", "Including your employer’s NPS. Self-employed: your income",
                       p="salary")
                 + fld("basic", "Basic pay and DA, a year", "Blank: half your salary", "auto", p="basic")
                 + fld("c80", "Other 80C this year", "EPF, PPF, life cover, ELSS, tuition fees")
                 + fld("epfemp", "Employer’s EPF and superannuation, a year", "For the ₹7.5 lakh limit"))
    )
    return dict(
        slug="nps-calculator", rbar=True,
        next=[("tax-saving-plan", "Plan your tax saving"), ("deduction-checker", "Check which deductions you can claim"),
              ("retirement-corpus-calculator", "Will it be enough to retire on?"),
              ("pension-scheme-exit-tax-checker", "Leaving NPS? Tax on the exit, early exit or a nominee's claim", "en")],  # round-73 pension-scheme-exit-tax-checker
        group="schemes",
        layout="stack",
        also=["salary"],
        order=14,
        name="NPS calculator",
        blurb="Your NPS at 60, the lump sum and the pension it buys under the new exit rules, and the tax you save "
              "now.",
        keywords=["national pension system", "nps", "80ccd", "80ccd(1b)", "80ccd(2)", "annuity", "tier 1", "tier ii",
                  "ups", "unified pension scheme", "pension", "corporate nps", "lump sum"],
        h1="NPS calculator",
        lede="Enter your age and what you put into the National Pension System each month. See the monthly pension as a range, "
             "then your NPS at 60, the lump sum under PFRDA’s new exit rules, and the tax you save this year.",
        form=form,
        scripts=("t/grow-lib.js",),
        script="t/sret-nps.js",
        example={"age": "30", "mon": "5000"},
        out_title="Your NPS",
        empty="Enter your age and what you put into NPS each month.",
        assume="Assumes the returns and the yearly increase you enter, the same mix all the way, a twelfth of each "
               "year's contributions put in at the end of each month and grown month by month, and no partial "
               "withdrawals.",
        related=["nps-extra-50000", "employer-nps-contribution", "nps-lump-sum-at-60", "nps-partial-withdrawal",
                 "section-80c", "employer-pf-contribution"],
        who=["salaried", "govt", "biz"],
        data=dict(n),
        sections=[
            ("How NPS works", ui.steps([
                ("Tier I is the pension account", "What you and your employer put in is invested in equity, "
                 "corporate bonds and government securities, in the mix you choose (Active choice) or one that gets "
                 "safer as you age (Auto choice). It is locked in until 60, apart from partial withdrawals."),
                ("At 60, take a lump sum", f"Since {n['exit_from']}, PFRDA lets non-government subscribers take up "
                 "to 80% as a lump sum. At least 20% must buy an annuity, a pension for life from an insurer. "
                 "Government subscribers keep the older rule: up to 60% as a lump sum, at least 40% for the "
                 "annuity."),
                ("Small balances", "If the corpus is ₹8 lakh or less, all of it can come out as a lump sum (or in "
                 "instalments), for government subscribers too. From ₹8 lakh to ₹12 lakh you can take up to ₹6 lakh "
                 "as a lump sum and draw the rest in instalments over at least six years, or buy an annuity with it; "
                 "or use the usual split."),
                ("Or wait", "You can stay invested, or put off the lump sum and the annuity, up to 85."),
            ])),
            ("Tax benefits while you save", ui.table(
                ["Section", "What counts", "Limit", "Regime"], [
                    ["80CCD(1), now 124", "Your own contribution", "10% of basic and DA (20% of income if "
                     "self-employed), inside the ₹1.5 lakh 80C limit", "Old"],
                    ["80CCD(1B), now 124", "Your own contribution, on top of 80C", "₹50,000, shared with NPS Vatsalya "
                     "for your children", "Old"],
                    ["80CCD(2), now 124", "Your employer’s contribution", "14% of basic and DA in the new regime; "
                     "10% in the old (14% for government staff)", "Both"],
                ]) + "<p>Your employer’s NPS, EPF and superannuation together above ₹7,50,000 a year are taxed as "
                     "a perk. Tier II, the account you can withdraw from at any time, gives no deduction for most "
                     "people (central government staff get 80C, now section 123, on it with a three-year lock-in).</p>"),
            ("Tax when you take it out", ui.bullets([
                "<b>Up to 60% of the corpus</b> taken as a lump sum is tax-free in both regimes (Schedule II, table, item 6 "
                "of the Income-tax Act, 2025; section 10(12A) of the old Act).",
                "<b>Above 60%.</b> The 80% option came from PFRDA, not the Income-tax Act, so as we read the law the "
                "part of a lump sum above 60% of the corpus is taxed at your slab rate. Check before you exit, in "
                "case the law changes.",
                "<b>The annuity</b> you buy isn’t taxed when you buy it, but the pension it pays is taxed every year "
                "as income.",
                "<b>Partial withdrawals</b> of up to 25% of your own contributions, for reasons such as a child’s "
                "education or marriage, a first home or illness, are tax-free for employees (section 10(12B) of the old Act; now Schedule III). For the self-employed the Act does not clearly say so.",
            ])),
            ("A worked example", ui.steps([
                ("₹5,000 a month from age 30 to 60", "₹60,000 in the first year, rising 5% a year: ₹39,86,331 paid in over 30 years."),
                ("Half in shares, half in bonds", "The boxes start at 10% for shares and 7% for bonds, so 8.5% a year on average. These are "
                 "guesses, so the result also shows 6.5% and 10.5%."),
                ("The pension", "With 60% taken as a lump sum and a pension rate of 6% on the rest: ₹18,880 a month at 6.5% a "
                 "year, ₹25,763 at 8.5% and ₹35,806 at 10.5%."),
                ("In today’s money", "Prices rising 6% a year for 30 years cut ₹25,763 to what ₹4,486 buys today."),
            ])),
            ("The Unified Pension Scheme", "<p>Central government employees who joined NPS could choose the Unified "
             "Pension Scheme (UPS), which started on 1 April 2025; the last date to opt in was 30 November 2025. It "
             "promises an assured payout of 50% of the average basic pay of the last 12 months after 25 years of "
             "service, less for shorter service down to 10 years, with at least ₹10,000 a month after 10 years. "
             "This calculator is for regular NPS; UPS payouts follow their own formula. A one-time switch back from "
             "UPS to NPS is allowed under conditions.</p>"),
            ("Common mistakes", ui.bullets([
                "Claiming 80CCD(1B) on a Tier II contribution. Only Tier I counts.",
                "Forgetting that a child’s NPS Vatsalya shares your ₹50,000 under 80CCD(1B).",
                "Taking 80% as a lump sum without noticing that the part above 60% is taxed.",
                "Putting all of your retirement money into equity right up to 60. Many people move to safer funds "
                "from their 50s, which Auto choice does on its own.",
                "Asking your employer for corporate NPS above 10% of basic in the old regime, when the deduction is "
                "capped at 10% for private-sector staff.",
            ])),
            ("Questions", ui.faq([
                ("Can I take 100% of my NPS at 60?", "Only if your corpus is ₹8 lakh or less. Otherwise at least 20% "
                 "(40% for government staff) must buy an annuity, except that from ₹8 lakh to ₹12 lakh you can "
                 "instead take ₹6 lakh and draw the rest in instalments over at least six years. And only 60% of "
                 "the corpus is tax-free."),
                ("Is the employer’s NPS contribution allowed in the new regime?", "Yes, up to 14% of basic and DA, "
                 "for any employer. It is one of the few deductions the new regime keeps."),
                ("What return should I assume?", "Nobody knows, and this page can’t tell you. The boxes start at 10% for shares and "
                 "7% for bonds only to show how the sum works. Put in your own figures, try lower ones, and plan on the low end of the range."),
                ("Can I leave before 60?", "Yes. If you are not a government subscriber, a normal exit is open after 15 years in "
                 "NPS or at 60, whichever comes first (PFRDA’s change of December 2025). "
                 "Leave before that and the rules are stricter: at least 80% of the money must buy an annuity, unless the account is "
                 "small. This calculator works out exit at 60 or later."),
                ("Can I keep contributing after 60?", "Yes, you can stay in NPS and keep investing up to 85."),
            ])),
        ],
        sources=[
            ("Ministry of Finance (PIB), 19 December 2025: key amendments in the PFRDA (Exits and Withdrawals under the "
             "NPS) Regulations, 2015", GOV + "2206763"),
            ("Finance Bill, 2026 as introduced: no change to the NPS exemption in the Income-tax Act; Schedule XI "
             "changes for provident funds", "https://www.indiabudget.gov.in/doc/finance_bill.pdf"),
            ("PFRDA: Unified Pension Scheme", "https://www.pfrda.org.in/schemes/national-pension-system/unified-pension-scheme"),
            ("PFRDA: NPS Vatsalya, tax table: lump sum up to 60% exempt under Schedule II (S. No. 6) of the "
             "Income-tax Act, 2025", "https://www.pfrda.org.in/schemes/national-pension-system/nps-vatsalya"),
            ("PIB: last date to opt for UPS, 30 November 2025", GOV + "2193997"),
            ("Income Tax Department: taxability of retirement benefits",
             "https://incometaxindia.gov.in/tutorials/77.taxability-of-retirement-benefits.pdf"),
        ],
        verified=CHECKED,
    )


def _vatsalya(ui):
    fld, seg = ui.fld, ui.seg
    w = VATSALYA
    form = (
        ui.fs("Your child’s account",
              fld("cage", "Your child’s age now", "Under 18", "3", dec=True)
              + fld("amt", "You put in each year", f"At least ₹{w['min']} a year; no upper limit", "50,000")
              + fld("step", "Increase each year, %", "", "0", dec=True)
              + fld("bal", "Balance now", "Optional, for an account you already have"))
        + ui.fs("How it is invested",
                fld("eq", "Share in equity, %", "Pick the choice you made when you opened it", "50", dec=True, val="50")
                + fld("req", "Equity return, % a year", "A long-run guess, not a promise", "10", dec=True, val="10")
                + fld("rdebt", "Bond and government security return, % a year", "", "7", dec=True, val="7")
                + fld("ann", "Annuity rate, % a year", "Only if your child exits at 18 with over ₹8 lakh", "6",
                      dec=True, val="6"))
        + ui.opt("Tax you save this year",
                 seg("regime", "Your regime", [("new", "New"), ("old", "Old")], p="regime")
                 + fld("salary", "Your gross salary a year", "", p="salary")
                 + fld("own1b", "Your own NPS under 80CCD(1B) this year", "It shares the ₹50,000 limit")
                 + fld("oded", "Your other deductions", "80C, 80D and the rest (now sections 123 to 154), to place you in the right slab"))
    )
    return dict(
        slug="nps-vatsalya-calculator",
        next=[("new-baby-path", "New baby? The money things to do, in order", "en"), ("education-cost-planner", "What school or college will cost")],  # round-90
        group="schemes",
        layout="stack",
        also=["family"],
        order=16,
        name="NPS Vatsalya calculator",
        blurb="What a child’s NPS Vatsalya account grows to by 18, the choices then, and the tax a parent saves.",
        keywords=["nps vatsalya", "nps for children", "child pension", "minor", "80ccd(1b)", "children’s nps",
                  "vatsalya"],
        h1="NPS Vatsalya calculator",
        lede="Type your child’s age and what you will put in each year to see what their NPS Vatsalya account grows "
             "to by 18, what it could become if left alone until 60, and the tax your contributions save.",
        form=form,
        script="t/sret-nvat.js",
        example={"cage": "3", "amt": "50000"},
        out_title="Your child’s NPS",
        empty="Enter your child’s age and what you will put in each year.",
        assume="Assumes the returns you enter, contributions spread evenly over each year, and no withdrawals.",
        related=["nps-vatsalya", "nps-extra-50000", "sukanya-samriddhi", "ppf"],
        who=["parent"],
        data=dict(w),
        sections=[
            ("How NPS Vatsalya works", ui.steps([
                ("Open it for a child under 18", "A parent or guardian opens it online or at a bank or post office, "
                 "with the child’s birth certificate. The child owns the account; you run it until 18."),
                ("Put in what you like", f"At least ₹{w['min']} to open it and ₹{w['min']} in each financial year "
                 "(later payments can be as small as ₹10), with no upper limit. Grandparents, relatives and friends "
                 "can pay in too."),
                ("It is invested like NPS", "In equity, corporate bonds and government securities, in a mix you "
                 "choose or a default one."),
                ("At 18, three choices", "Your child does fresh KYC and takes over the account, and can carry on in "
                 "NPS Vatsalya until 21, move the whole corpus to a regular NPS account, or exit. On exit, a corpus "
                 "of ₹8 lakh or less can all come out as a lump sum; above ₹8 lakh, up to 80% can, and at least 20% "
                 "must buy an annuity. If no choice is made by 21, the account moves to a higher-equity scheme of the "
                 "same pension fund."),
            ])),
            ("Taking money out early", ui.bullets([
                "After three years from opening, you can take out up to 25% of what you have put in, not counting "
                "returns.",
                "Only for the child’s education, treatment of a specified illness, or a disability of more than 75%.",
                "At most twice before 18, and two more times between 18 and 21 once the child’s own KYC is done.",
            ])),
            ("Tax for parents", ui.bullets([
                "Since tax year 2025-26, what you put into your child’s NPS Vatsalya counts under section 80CCD(1B) "
                "(now section 124(4)), in the old regime.",
                "The limit is the same ₹50,000 you have for your own NPS: the two share it. If your own NPS already "
                "uses ₹50,000, Vatsalya saves you no more tax.",
                "The new regime gives no deduction for it.",
                "<b>Taking money out.</b> PFRDA’s table says a partial withdrawal of up to 25% of your own "
                "contributions is exempt (Schedule III of the Income-tax Act, 2025, which replaces section "
                "10(12BA)); a lump sum on exit up to 60% of the corpus is exempt (Schedule II, serial 6); the part "
                "used to buy an annuity is exempt when bought (section 124(9)); and what a parent receives if the "
                "child dies is not the parent’s income. It doesn’t say how any lump sum above 60% is taxed, so ask "
                "a chartered accountant before an exit.",
            ])),
            ("A worked example", ui.steps([
                ("₹50,000 a year from age 3", "15 years to 18, so ₹7.5 lakh in all."),
                ("Half in equity at 10%, half in bonds at 7%", "8.5% a year on average, worked month by month."),
                ("At 18", "Enter these numbers above to see the corpus and what it becomes if left until 60. Because "
                 "the money has 42 more years to grow, small sums now become large ones later."),
            ])),
            ("Common mistakes", ui.bullets([
                "Expecting a deduction on top of your own ₹50,000 NPS deduction. It is the same ₹50,000.",
                "Treating it as a fund for college. Only 25% of what you put in can come out early, and only for set "
                "reasons; Sukanya Samriddhi or a mutual fund is more flexible for that.",
                f"Missing the ₹{w['min']} yearly minimum. The account doesn’t close by itself, but ask your provider "
                "what it needs to stay in order.",
                "Not doing the child’s own KYC at 18, which the account needs before anything can be withdrawn.",
            ])),
            ("Questions", ui.faq([
                ("What is the minimum for NPS Vatsalya?", f"₹{w['min']} to open it and ₹{w['min']} in each financial "
                 "year after that, under PFRDA’s 2025 guidelines. Some older pages still say ₹1,000, which was the "
                 "figure at the launch in September 2024."),
                ("Can both parents claim a deduction?", "Each parent has their own ₹50,000 under 80CCD(1B), shared "
                 "with their own NPS. A parent claims for what they themselves put in."),
                ("What happens at 18?", "The child does fresh KYC, then can carry on in NPS Vatsalya until 21, move "
                 "to a regular NPS account, or exit: all of it if ₹8 lakh or less, otherwise up to 80% as a lump sum "
                 "and at least 20% into an annuity."),
                ("Is it better than Sukanya Samriddhi?", "They do different jobs. Sukanya pays a fixed, tax-free "
                 "rate and can pay for education or marriage; Vatsalya is a long-term pension pot invested partly in "
                 "equity."),
            ])),
        ],
        sources=[
            ("PFRDA: NPS Vatsalya (contribution, withdrawals, choices at 18 and the tax table)",
             "https://www.pfrda.org.in/schemes/national-pension-system/nps-vatsalya"),
            ("PIB: PFRDA issues NPS Vatsalya Scheme Guidelines 2025", GOV + "2214246"),
            ("NPS Trust: NPS Vatsalya FAQs, updated 16 June 2026",
             "https://npstrust.org.in/sites/default/files/inline-files/FAQs_NPS_Vatsalya_updated_16_06_2026.pdf"),
            ("Budget speech 2025-26: NPS Vatsalya under 80CCD(1B) (now section 124 of the Income-tax Act, 2025)", "https://www.indiabudget.gov.in/"),
        ],
        verified=CHECKED,
    )


def tools(ui):
    return [_ppf(ui), _epf(ui), _nps(ui), _vatsalya(ui)]
