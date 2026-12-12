"""Professional tax planning, part 6: life events, for salaried people.

Limits come from this site's own data and tax.js (TB.tax.L): 80D ₹25,000 or ₹50,000 for a senior, 80DDB ₹40,000 or ₹1 lakh (data/health_family.py),
80C ₹1.5 lakh, home-loan interest ₹2 lakh, gratuity ₹20 lakh and leave encashment ₹25 lakh (tools/leaving.py), 80EEA closed for new loans (data/more.py),
EPF before five years (data/savings.py), the 182, 120 and 60-day tests (tools/nri_status.py).
Scripts: static/t/pro-events.js (the sums, TB.pro.events) and static/t/pro-events-page.js (the form and the report)."""
import os, re

VERIFIED = "2026-12-12"
_HERE = os.path.dirname(os.path.abspath(__file__))
STEPS = [("pro-salary-restructuring", "1 Restructure salary"), ("pro-monthly-tax-plan", "2 Month by month"),
         ("pro-family-multi-year-plan", "3 Family and 3 years"), ("pro-investment-plan", "4 Where to invest"),
         ("pro-other-income-plan", "5 Other income"), ("pro-life-events-plan", "6 Life events"),
         ("pro-retirement-plan", "7 Retirement"), ("professional-tax-planning", "8 Your full report")]
CURRENT = "pro-life-events-plan"


def _slugs():
    src = ""
    for f in os.listdir(_HERE):
        if f.endswith(".py"):
            with open(os.path.join(_HERE, f), encoding="utf-8") as h:
                src += h.read()
    return set(re.findall(r'slug="([a-z0-9-]+)"', src))


def steps(base):
    have, out = _slugs(), []
    for slug, label in STEPS:
        if slug == CURRENT:
            out.append(f'<a href="{base}{slug}/" aria-current="page">{label}</a>')
        elif slug in have:
            out.append(f'<a href="{base}{slug}/">{label}</a>')
        else:
            out.append(f"<span>{label}</span>")
    return '<nav class="pro-steps" aria-label="Professional tax planning"><b>Professional tax planning:</b> ' + " · ".join(out) + "</nav>"


CSS = ("@media print{.pro-steps,.pro-strip{display:none}}.pro-steps{margin:0 0 1rem;padding:.5rem .8rem;border:1px solid var(--rule);background:var(--face);line-height:1.8}"
       ".pro-steps a{margin:0 .15rem}.pro-steps a[aria-current]{font-weight:700;text-decoration:none;color:var(--ink)}.pro-steps span{margin:0 .15rem;color:var(--muted)}"
       ".pe-mv{border-left:4px solid var(--rule);padding:.5rem .8rem;margin:.6rem 0;background:var(--face)}"
       ".pe-mv h4{margin:0 0 .2rem}.pe-mv p{margin:.25rem 0}.pe-mv .pe-s{font-weight:700}"
       ".pe-mv details{margin:.3rem 0}.pe-mv ul{margin:.2rem 0 .2rem 1.2rem}.pe-n{color:var(--muted)}")


def tools(ui):
    fld, seg, chk, fs, tl = ui.fld, ui.seg, ui.chk, ui.fs, ui.tool
    form = (
        steps(ui.BASE)
        + fs("Your pay, a year",
             fld("ctc", "Yearly pay package (CTC)", "Everything in the offer, bonus included. After a job switch, the new employer's package", "30,00,000", p="salary")
             + fld("basic", "Basic pay with DA", "For the HRA and employer NPS limits", "0", p="basic")
             + fld("hra", "HRA you receive", "", "0", p="hra")
             + fld("epfEr", "Employer PF", "Part of the package, not paid to you", "0")
             + fld("enps", "Employer NPS", "Part of the package, not paid to you", "0")
             + fld("gratuity", "Gratuity in the package", "Not paid out while you work", "0")
             + fld("epf", "Your own PF and VPF", "", "0", p="epf"),
             "Gross pay used for tax = CTC less employer PF, employer NPS above its limit stays taxable, and gratuity.")
        + fs("Rent, you and your claims",
             fld("rent", "Rent paid a year", "Before any move", "0", p="rent")
             + seg("city", "City you live in now", [("metro", "8 big cities"), ("other", "Elsewhere")], p="city")
             + fld("age", "Your age", "Years", "35", p="age")
             + seg("regime", "Regime you use now", [("best", "Cheaper"), ("new", "New"), ("old", "Old")], p="regime")
             + fld("d80self", "Health premium: you, spouse and children", "Paid in the year", "0")
             + fld("d80par", "Health premium: your parents", "Paid in the year", "0")
             + chk("parSenior", "A parent is 60 or older")
             + fld("c80", "Other 80C", "PPF, ELSS, life insurance, tuition; not your PF", "0")
             + fld("nps1b", "Your own NPS (80CCD(1B))", "Up to ₹50,000", "0")
             + fld("homeInt", "Home-loan interest a year (a home you already have)", "Your share, the part you claim", "0", p="home")
             + fld("homePrin", "Home-loan principal a year (a home you already have)", "Your share, the part you claim", "0", p="prin"),
             "Tick the events below that are planned or have happened this tax year. Events that are not ticked are ignored.")
        + fs("Job switch in the middle of the year",
             chk("evJob", "I am changing, or changed, my employer this year")
             + fld("evJobMonths", "Months with the old employer this year", "1 to 11", "6", dec=True)
             + fld("evJobPrev", "Salary the old employer paid you this year", "Blank: the same rate as the package above for those months", "0")
             + chk("evJobDecl", "I gave (or will give) the new employer my previous salary and tax details",
                   "Without them each employer deducts tax as if it were your only job")
             + fld("evJobSign", "Joining bonus", "On top of the package above", "0")
             + chk("evJobClaw", "The joining bonus has to be repaid if I leave within a set time")
             + fld("evJobNotice", "Notice pay you pay the old employer", "Recovered from your final settlement", "0"))
        + fs("Bonus or increment timing",
             chk("evBonus", "A bonus or increment is due, or could move between years")
             + fld("evBonusAmt", "Bonus or incentive, on top of the package above", "", "0")
             + chk("evBonusFlex", "I can choose whether it is paid this year or next")
             + fld("evBonusRise", "Pay rise next year, %", "Used for next year's pay", "10", dec=True)
             + fld("evBonusMonth", "Month the rise starts this year", "1 = April, 4 = July, 10 = January; blank: no rise this year", "0", dec=True))
        + fs("Moving to another city",
             chk("evMove", "I am moving to another city")
             + fld("evMoveMonths", "Months in the new city this year", "1 to 11", "6", dec=True)
             + fld("evMoveRent", "Rent in the new city, a year", "The yearly figure, even if you pay it for fewer months", "0")
             + seg("evMoveCity", "New city", [("metro", "8 big cities"), ("other", "Elsewhere")]))
        + fs("Marriage",
             chk("evMarry", "I am getting, or got, married this year")
             + fld("evMarryInc", "Your spouse’s income a year", "Blank or 0 if none", "0")
             + fld("evMarryAge", "Your spouse’s age", "", "30"))
        + fs("New child",
             chk("evChild", "A child is born, or comes into the family, this year")
             + chk("evChildGirl", "A daughter under 10 (Sukanya Samriddhi can be opened)")
             + fld("evChildSsy", "Sukanya Samriddhi deposit this year", "₹250 to ₹1.5 lakh a year. Blank: fill your 80C room", "0"))
        + fs("Buying a home",
             chk("evHome", "I am buying a home with a loan this year")
             + fld("evHomeLoan", "Loan amount", "", "0")
             + fld("evHomeRate", "Interest rate, % a year", "", "8.5", dec=True)
             + fld("evHomeTenure", "Loan term, years", "", "20", dec=True)
             + fld("evHomeMonths", "Months of EMI paid this year", "0 to 12", "6", dec=True)
             + chk("evHomeDone", "The home is finished and in my name this year", "Interest before possession is claimed in five equal parts from the year it is finished")
             + fld("evHomeRentMonths", "Months you still pay rent this year", "0 to 12; blank means all 12", "12", dec=True)
             + fld("evHomeStamp", "Stamp duty and registration paid this year", "Counts inside your 80C limit in the old regime", "0"))
        + fs("Parents moving in, or needing care",
             chk("evPar", "My parents are moving in, or need medical care")
             + fld("evParPrem", "Health premium you will pay for your parents this year", "Blank: the full limit", "0")
             + fld("evParDdb", "Treatment cost of a listed serious disease this year", "Cancer, kidney failure, neurological diseases and the like, for a dependent parent", "0")
             + fld("evParRecv", "Of that, paid back by insurance or your employer", "", "0"))
        + fs("Leaving a job or a sabbatical",
             chk("evLeave", "I am leaving a job, or taking a break, this year")
             + fld("evLeaveMonths", "Months you are paid this year", "0 to 12", "6", dec=True)
             + fld("evLeaveGrat", "Gratuity received", "", "0")
             + fld("evLeaveYears", "Years of service counted for gratuity", "Completed years, a part year over 6 months counts as a full year", "0", dec=True)
             + fld("evLeaveBasic", "Last monthly basic pay with DA", "", "0")
             + chk("evLeaveCovered", "My employer is covered by the gratuity law", "Most private employers with 10 or more staff are")
             + fld("evLeaveLeave", "Leave encashment received", "", "0")
             + fld("evLeaveEpf", "Provident fund taken out", "Your whole payout", "0")
             + fld("evLeaveEpfTax", "Of that, employer share and interest", "The part that is taxed if you have under 5 years of service", "0")
             + fld("evLeaveEpfYears", "Years of continuous service for the PF", "Counting earlier jobs whose PF you transferred", "0", dec=True)
             + fld("evLeaveArr", "Arrears (back pay) paid to you this year", "For an earlier year", "0")
             + fld("evLeaveArrInc", "Your taxable income in that earlier year", "Without the arrears. Needs the year before this one to be 2024-25 or later", "0"))
        + fs("Moving abroad",
             chk("evAbroad", "I am moving, or moved, abroad this year")
             + fld("evAbroadMonths", "Months you were in India this tax year", "0 to 12; your salary for these months is Indian salary", "6", dec=True)
             + fld("evAbroadDays", "Days in India this tax year", "1 April to 31 March", "180", dec=True)
             + fld("evAbroadPrior", "Days in India in the four years before", "Add up all four", "1,460", dec=True)
             + chk("evAbroadCit", "I am an Indian citizen leaving India for work abroad")
             + fld("evAbroadFor", "Salary you earn abroad this year", "In rupees; taxed in India only if you stay resident", "0"))
    )
    srcs = [
        ("Income-tax Act, 2025, sections 19, 126, 128 and the other sections named on each card (Income Tax Department, PDF)",
         "https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf"),
        ("Deductions for salaried individuals (e-filing portal)", "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-1"),
        ("EPFO: member services (the PF withdrawal and transfer rules)", "https://www.epfindia.gov.in/"),
    ]
    return [dict(
        slug="pro-life-events-plan",
        group="salary",
        order=48,
        name="Life events tax plan",
        title="Life events tax plan for salaried people",
        desc="See the tax effect of a job switch, bonus timing, a move, marriage, a child, a home, parents' care, leaving a job or going abroad, with actions ranked in rupees.",
        blurb="Tick the events that happened or are planned this year and see the tax change in rupees, the papers to keep, the dates and the risks.",
        keywords=["life events tax", "job change tax", "two employers", "joining bonus clawback", "bonus timing", "hra city move", "marriage tax", "new baby tax",
                  "home loan and hra", "parents 80d", "80ddb", "gratuity leave encashment", "epf withdrawal tax", "section 89 relief", "moving abroad residential status", "salaried"],
        h1="Life events tax plan",
        lede="Step 6 in professional tax planning. Tick the events that are planned or have happened this year and fill in a few figures. For each you get the "
             "tax change in rupees, the papers to keep, the dates and the risks, and the actions ranked by rupees saved.",
        form=form,
        script="t/pro-events-page.js",
        scripts=("t/struct-common.js", "t/pro-common.js", "t/pro-events.js"),
        css=CSS,
        example={"ctc": "2400000", "basic": "960000", "hra": "384000", "epfEr": "115200", "epf": "115200", "rent": "360000", "city": "metro", "age": "33",
                 "d80self": "0", "d80par": "0", "parSenior": True, "c80": "20000",
                 "evJob": True, "evJobMonths": "6", "evJobPrev": "900000", "evJobSign": "300000", "evJobClaw": True,
                 "evChild": True, "evChildGirl": True, "evChildSsy": "100000",
                 "evHome": True, "evHomeLoan": "7500000", "evHomeRate": "8.5", "evHomeTenure": "20", "evHomeMonths": "6", "evHomeDone": True, "evHomeRentMonths": "6", "evHomeStamp": "0",
                 "evPar": True, "evParPrem": "50000"},
        layout="stack",
        out_title="Your life events plan",
        empty="Enter your pay and tick an event to see your plan.",
        sections=[
            ("How to read it", "<p>Each ticked event gets a card with the tax change this year: your tax with the event less your tax without it, with nothing else changed. "
             "A plus sign means more tax. The actions are ranked by rupees saved; moves overlap, so the plan is worked out with every useful action switched on together and "
             "the savings are scaled to add up to that. A move that would cost more is not recommended and is shown as costing more. Most deductions work only in the old "
             "regime, so each is worth something only when that regime is the cheaper one for you after the event.</p>"),
            ("The rules this page uses", ui.bullets([
                "<b>Two employers.</b> You get one standard deduction and one rebate for the year, on the total. Each employer deducts tax as if it were your only job unless you give it the previous "
                "salary and tax details. The shortfall is paid when you file. See the " + tl("two-employers-tax-calculator", "two employers calculator") + ". <i>Status: from this site’s own page; the current form number for the details is not in this site’s data, so ask HR.</i>",
                "<b>HRA after a move.</b> HRA is the least of the HRA received, rent less 10% of basic pay, and 50% (8 big cities) or 40% of basic pay, worked month by month for each city. "
                "See the " + tl("hra-calculator", "HRA calculator") + ". <i>Status: from this site’s HRA page.</i>",
                "<b>Home loan.</b> Interest up to ₹2 lakh on a home you live in, principal and stamp duty inside the ₹1.5 lakh 80C limit, old regime only. HRA and a loan can both be claimed if you really "
                "live in the rented home. The first-time-buyer deductions (80EE and 80EEA) are closed for new loans. See " + tl("hra-and-home-loan-together", "HRA and a home loan together") + ". "
                "<i>Status: from this site’s home pages; stamp duty inside 80C is stated from the Act as commonly understood and is not in this site’s data, so confirm it.</i>",
                "<b>Gratuity and leave.</b> Gratuity is tax-free up to the least of ₹20 lakh over your career, 15 ÷ 26 × last basic × years, and what you received. Leave encashment on leaving is tax-free up to the least of the cash, "
                "₹25 lakh over your career and 10 months’ average pay. See the " + tl("gratuity-calculator", "gratuity") + " and " + tl("leave-encashment-calculator", "leave encashment") + " calculators. <i>Status: from this site’s calculators; the leave-day cap is not worked here.</i>",
                "<b>PF before five years.</b> The employer’s share and the interest are taxed, and 10% TDS applies on ₹50,000 or more. Moving the PF to the new employer keeps service continuous. <i>Status: from this site’s PF page.</i>",
                "<b>Arrears.</b> Relief for back pay is worked here before the dedicated calculator’s exact method, with cess. See the " + tl("salary-arrears-relief-calculator", "arrears relief calculator") + " for Form 10E style numbers.",
                "<b>Residence.</b> 182 days makes you resident; 60 days plus 365 in the four years before also does, except for a citizen leaving for work abroad (182 only). See the " + tl("residential-status-calculator", "residential status calculator") + ". "
                "<i>Status: from this site’s page; the 120-day and deemed-resident rules are not worked here.</i>",
            ])),
            ("Questions", ui.faq([
                ("Is my data sent anywhere?", "No. The sums run in your browser. The figures are kept in this browser only, so the other planning pages can reuse them."),
                ("Why is an action worth nothing?", "Because the new regime is cheaper for you after the event, or because the limit is already used. Both are shown."),
                ("Where is the spouse and family planning?", "On " + tl("pro-family-multi-year-plan", "the family and 3-year step") + ", which splits rent, loans and health cover across the household."),
            ])),
        ],
        sources=srcs,
        verified=VERIFIED,
        assume="Information, not advice. A planning aid based on what you type and on this site’s own data, assuming today’s slabs and limits. "
               "Check each figure with the Income Tax Department’s portal and see a chartered accountant before you act.",
    )]
