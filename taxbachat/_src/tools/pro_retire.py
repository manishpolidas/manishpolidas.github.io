"""Professional tax planning, step 7: retirement and the long-term plan, for salaried people.

Projects EPF/VPF, NPS and PPF to retirement year by year, applies the tax rules on the way and at exit, compares the regimes over the career
and ranks what to do now. Limits come from this site's own data (data/savings.py, data/extra.py, data/salary.py, tools/leaving.py) and tax.js (TB.tax.L).
Scripts: static/t/pro-retire.js (the sums, TB.pro.retire) and static/t/pro-retire-page.js (the form and the report)."""
import re
from pathlib import Path

VERIFIED = "2026-12-12"

STEPS = [("pro-salary-restructuring", "1 Restructure salary"), ("pro-monthly-tax-plan", "2 Month by month"),
         ("pro-family-multi-year-plan", "3 Family and 3 years"), ("pro-investment-plan", "4 Where to invest"),
         ("pro-other-income-plan", "5 Other income"), ("pro-life-events-plan", "6 Life events"),
         ("pro-retirement-plan", "7 Retirement"), ("professional-tax-planning", "8 Your full report")]
_HERE = Path(__file__).resolve().parent


def _built(slug):
    """A step is linked only when some tools module declares its slug."""
    needle = f'slug="{slug}"'
    return any(needle in f.read_text(encoding="utf-8") for f in _HERE.glob("*.py"))


def steps(base, cur="pro-retirement-plan"):
    out = []
    for slug, label in STEPS:
        if slug == cur:
            out.append(f'<a href="{base}{slug}/" aria-current="page">{label}</a>')
        elif _built(slug):
            out.append(f'<a href="{base}{slug}/">{label}</a>')
        else:
            out.append(label)
    return '<nav class="pro-steps" aria-label="Professional tax planning"><b>Professional tax planning:</b> ' + " · ".join(out) + "</nav>"


CSS = ("@media print{.pro-steps,.pro-strip{display:none}}.pro-steps{margin:0 0 1rem;padding:.5rem .8rem;border:1px solid var(--rule);background:var(--face);line-height:1.8}"
       ".pro-steps a{margin:0 .15rem}.pro-steps a[aria-current]{font-weight:700;text-decoration:none;color:var(--ink)}"
       ".rt-mv{border-left:4px solid var(--rule);padding:.5rem .8rem;margin:.6rem 0;background:var(--face)}"
       ".rt-mv h4{margin:0 0 .2rem}.rt-mv p{margin:.25rem 0}.rt-mv .rt-s{font-weight:700}.rt-mv details{margin:.3rem 0}.rt-mv ul{margin:.2rem 0 .2rem 1.2rem}"
       ".rt-n{color:var(--muted)}")


def tools(ui):
    fld, seg, chk, fs, opt = ui.fld, ui.seg, ui.chk, ui.fs, ui.opt
    form = (
        steps(ui.BASE)
        + fs("You and your retirement",
             fld("age", "Your age now", "Years", "35", p="age")
             + fld("retAge", "Age you plan to retire", "Years; blank means 60", "60", dec=True)
             + seg("retGov", "Employer type", [("private", "Private"), ("govt", "Government")], "Changes the exempt gratuity and leave rules and the NPS annuity minimum")
             + fld("payRise", "Expected pay rise a year, %", "Pay, EPF and employer NPS are assumed to grow with it", "8", dec=True)
             + seg("regime", "Regime you use now", [("best", "Cheaper"), ("new", "New"), ("old", "Old")], p="regime"))
        + fs("Your pay, a year",
             fld("ctc", "Yearly pay package (CTC)", "Everything in the offer, bonus included. Blank: tax moves are skipped", "30,00,000", p="salary")
             + fld("basic", "Basic pay with DA", "For the NPS limit", "0", p="basic")
             + fld("hra", "HRA you receive", "", "0", p="hra")
             + fld("epfEr", "Employer PF", "Part of the package, not paid to you", "0")
             + fld("enps", "Employer NPS", "Part of the package, not paid to you", "0")
             + fld("retSuper", "Employer superannuation fund", "A year, if any; counts toward the ₹7.5 lakh employer cap", "0")
             + fld("gratuity", "Gratuity in the package", "Not paid out while you work", "0")
             + fld("epf", "Your own PF and VPF a year", "Blank: same as employer PF", "0", p="epf")
             + fld("nps1b", "Your own NPS a year (80CCD(1B))", "Up to ₹50,000", "0")
             + fld("retPpf", "PPF deposit a year", "Up to ₹1.5 lakh", "0"))
        + fs("What you have saved now",
             fld("retEpfBal", "EPF and VPF balance", "From your passbook", "0")
             + fld("retNpsBal", "NPS balance", "Tier 1 only", "0")
             + fld("retPpfBal", "PPF balance", "", "0"))
        + fs("Assumed returns, a year (your own guesses)",
             fld("retRateEpf", "EPF and VPF, %", "Assumed 8.25% unless you change it; the rate is set each year by the government", "8.25", dec=True)
             + fld("retRateNps", "NPS, %", "Assumed 10%; not guaranteed and depends on the mix you choose", "10", dec=True)
             + fld("retRatePpf", "PPF, %", "Assumed 7.1%; reset every quarter", "7.1", dec=True)
             + fld("retRateAnn", "Annuity (pension) rate on the NPS annuity part, %", "Assumed 6%", "6", dec=True)
             + fld("retInfl", "Inflation, %", "Only for the figure in today's money; assumed 6%", "6", dec=True),
             "Every return here is an assumption, not a promise and not a forecast.")
        + fs("At exit",
             fld("retAnnuity", "Share of NPS used to buy an annuity, %", "At least 40% for government staff, 20% for others; blank means 40%", "40", dec=True)
             + fld("retService", "Years of service with this employer so far", "For gratuity and leave", "0", dec=True)
             + fld("retGrat", "Gratuity you expect, if your employer pays a set figure", "Blank: the legal formula", "0")
             + fld("retLeaveDays", "Leave at credit when you retire, days", "For leave encashment", "0", dec=True)
             + fld("retPension", "Other pension a month", "Employer pension, if any", "0")
             + fld("retCommuteLump", "Commuted pension lump sum you expect", "If you plan to commute part of a pension", "0")
             + fld("retCommutePct", "Share of pension commuted, %", "For example 33 or 50", "0", dec=True))
        + fs("Other claims you make now",
             fld("rent", "Rent paid a year", "", "0", p="rent")
             + seg("city", "City", [("metro", "8 big cities"), ("other", "Elsewhere")], p="city")
             + fld("c80", "Other 80C", "Life insurance, ELSS, tuition; not your PF or PPF", "0")
             + fld("d80self", "Health premium: you, spouse and children", "", "0")
             + fld("d80par", "Health premium: your parents", "", "0")
             + chk("parSenior", "A parent is 60 or older")
             + fld("homeInt", "Home-loan interest a year", "Home you live in", "0", p="home")
             + fld("homePrin", "Home-loan principal a year", "", "0", p="prin"),
             "These fixed rupee claims are assumed to stay the same over the years.")
    )
    srcs = [
        ("Income-tax Act, 2025 (Income Tax Department, PDF)", "https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf"),
        ("EPFO: member services", "https://www.epfindia.gov.in/"),
        ("PFRDA: National Pension System", "https://www.pfrda.org.in/"),
        ("National Savings Institute: interest rates", "https://www.nsiindia.gov.in/InternalPage.aspx?Id_Pk=178"),
    ]
    return [dict(
        slug="pro-retirement-plan",
        group="salary",
        order=48,
        name="Retirement and long-term tax plan",
        title="Retirement and long-term tax plan for salaried people",
        desc="Project your EPF, VPF, NPS and PPF to retirement, see the tax on the way and at exit, and compare the regimes over your career. Free, in your browser.",
        blurb="Year-by-year EPF, NPS and PPF projection, tax at exit on gratuity, leave and NPS, and whether the old regime keeps paying.",
        keywords=["retirement tax planning", "epf vpf interest taxable", "nps exit tax", "gratuity exemption", "leave encashment", "ppf vs vpf vs nps",
                  "employer nps", "7.5 lakh cap", "old vs new regime career", "salaried"],
        h1="Retirement and long-term tax plan",
        lede="Step 7 of 8 in professional tax planning. Enter your age, what you have saved and what you put in each year. You get a year-by-year projection of "
             "EPF and VPF, NPS and PPF, the tax on the way and at exit, which regime pays over your career, and what to do with the next rupee.",
        form=form,
        script="t/pro-retire-page.js",
        scripts=("t/struct-common.js", "t/pro-common.js", "t/pro-retire.js"),
        css=CSS,
        example={"ctc": "3000000", "basic": "1200000", "hra": "480000", "epfEr": "144000", "epf": "300000", "enps": "0", "age": "35", "retAge": "60", "payRise": "8",
                 "retEpfBal": "1500000", "retNpsBal": "400000", "retPpfBal": "500000", "retPpf": "100000", "nps1b": "0", "rent": "420000", "city": "metro",
                 "retService": "6", "retLeaveDays": "150", "retAnnuity": "40", "retGov": "private", "regime": "best"},
        layout="stack",
        out_title="Your retirement plan",
        empty="Enter your age and retirement age to see your plan.",
        sections=[
            ("How to read it", "<p>The table projects each account year by year from the balances and yearly amounts you enter. Pay, EPF and employer NPS grow by the pay rise you enter; "
             "your own NPS, PPF deposit and the other claims stay as entered. Returns are the rates you choose, and every one is labelled as assumed. "
             "Later years assume today’s slabs, limits and rebate: a budget can change any of them. Each move is worked out one after another, so the rupees in the list add up to the total.</p>"),
            ("The rules this page uses", ui.bullets([
                "<b>EPF and VPF interest.</b> Interest on your own contributions is tax-free only up to ₹2.5 lakh a year (₹5 lakh if your employer puts nothing in). Interest on the part above it is taxed every year as income. "
                "<i>Status: from this site’s provident-fund page, checked 2026-12-08.</i>",
                "<b>Employer cap.</b> Your employer’s EPF, NPS and superannuation payments together are tax-free only up to ₹7.5 lakh a year; the excess is taxed as salary. "
                "<i>Status: from this site’s employer-PF page.</i>",
                "<b>Employer NPS.</b> Deductible up to 14% of basic pay and DA (new regime) or 10% (old regime), within the ₹7.5 lakh cap. Your own NPS adds ₹50,000 in the old regime only. <i>Status: tax.js limits.</i>",
                "<b>NPS at exit.</b> Up to 60% of the corpus is tax-free; the annuity part pays a pension taxed as income. Government staff buy an annuity with at least 40%, others at least 20%. "
                "Cash above 60% is shown as taxed at slab rates, which is this site’s reading, not a published ruling. <i>Status: from this site’s NPS pages and its open-items list.</i>",
                "<b>Gratuity.</b> Tax-free in full for government staff; for private staff the least of ₹20 lakh over your career, 15 ÷ 26 × last monthly basic and DA × years, and what you receive. <i>Status: from this site’s gratuity page.</i>",
                "<b>Leave encashment.</b> Tax-free in full for government staff; for others the least of cash received, ₹25 lakh over your career, 10 months’ average salary and leave at credit counted at 30 days a year of service. <i>Status: from this site’s leave page.</i>",
                "<b>Commuted pension.</b> Tax-free in full for government staff; for others a third of the full commuted value if you also got gratuity, half if you did not. <i>Status: from this site’s commuted-pension page.</i>",
                "<b>EPF withdrawal.</b> Tax-free after five years of continuous service. Earlier, the balance can be taxable. <i>Status: general rule; confirm with EPFO or a chartered accountant.</i>",
            ])),
            ("Questions", ui.faq([
                ("Is my data sent anywhere?", "No. The sums run in your browser. The figures are kept in this browser only, so the other planning pages can reuse them."),
                ("Are the returns a forecast?", "No. They are the rates you type, with defaults we label as assumed. Real EPF, PPF and NPS returns differ and change."),
                ("Why is there no tax figure?", "Tax needs your pay package. Without it the page still projects the three accounts and the exit rules."),
            ])),
        ],
        sources=srcs,
        verified=VERIFIED,
        assume="Information, not advice, and not from the Income Tax Department or any official body. Returns are your assumptions. Later years assume today’s slabs and limits. "
               "Check each figure with the Income Tax Department’s portal and see a chartered accountant before you act.",
    )]
