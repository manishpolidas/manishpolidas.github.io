"""Salary and pay calculators: in-hand salary, bonus tax, salary hike, job offers, first job.

One shared script (t/pay-core.js) does the CTC, professional tax, HRA and tax sums; each page has its own
script (t/pay-*.js) that chooses what to ask and show. The professional tax table below is the only copy.
"""
import config as C
from tools import _next_year as NY  # Budget day: the hike page names next year's rates once the block is filled

VERIFIED = "2026-12-09"

# Professional tax by state, for a salaried person. k: "m" slabs on monthly pay, "h" on half-yearly pay (pay x 6),
# "a" on yearly pay, "none" no tax, "ask" no table built. s: [upper limit or None, amount, February amount].
# For "m" the amount is a month; for "h" a half-year; for "a" a year. ok: 1 when the slab matches the state's
# own published schedule as far as we could check; 0 when it comes from published tables we could not match to
# the state's notification (the page says so). Article 276 of the Constitution caps the tax at Rs 2,500 a year.
PT = {
    "MH": dict(k="m", ok=1, w=25000, s=[[7500, 0], [10000, 175], [None, 200, 300]]),
    "KA": dict(k="m", ok=1, s=[[25000, 0], [None, 200, 300]]),
    "WB": dict(k="m", ok=1, s=[[10000, 0], [15000, 110], [25000, 130], [40000, 150], [None, 200]]),
    "AP": dict(k="m", ok=1, s=[[15000, 0], [20000, 150], [None, 200]]),
    "TG": dict(k="m", ok=1, s=[[15000, 0], [20000, 150], [None, 200]]),
    "GJ": dict(k="m", ok=0, s=[[12000, 0], [None, 200]]),
    "AS": dict(k="m", ok=0, s=[[15000, 0], [25000, 180], [None, 208]]),
    "TR": dict(k="m", ok=0, s=[[7500, 0], [15000, 150], [None, 208]]),
    "SK": dict(k="m", ok=0, s=[[20000, 0], [30000, 125], [40000, 150], [None, 200]]),
    "MN": dict(k="m", ok=0, s=[[4250, 0], [6250, 100], [8333, 166], [None, 208]]),
    "NL": dict(k="m", ok=0, s=[[4000, 0], [5000, 35], [7000, 75], [9000, 110], [12000, 180], [None, 208]]),
    "TN": dict(k="h", ok=1, s=[[21000, 0], [30000, 135], [45000, 315], [60000, 690], [75000, 1025], [None, 1250]]),
    "KL": dict(k="h", ok=0, s=[[11999, 0], [17999, 120], [29999, 180], [44999, 300], [59999, 450], [74999, 600],
                              [99999, 750], [124999, 1000], [None, 1250]]),
    "PY": dict(k="h", ok=0, s=[[99999, 0], [200000, 250], [300000, 500], [400000, 750], [500000, 1000], [None, 1250]]),
    "MP": dict(k="a", ok=0, s=[[225000, 0], [300000, 1500], [400000, 2000], [None, 2500]]),
    "BR": dict(k="a", ok=0, s=[[300000, 0], [500000, 1000], [1000000, 2000], [None, 2500]]),
    "JH": dict(k="a", ok=0, s=[[300000, 0], [500000, 1200], [800000, 1800], [1000000, 2100], [None, 2500]]),
}
NO_PT = {"AN": "", "CH": "", "CT": "Exempted in 2011", "DH": "", "DL": "", "HR": "", "HP": "", "JK": "",
         "LD": "", "OR": "Abolished from 1 April 2026", "RJ": "", "UP": "", "UT": ""}
ASK = ["AR", "GA", "LA", "ML", "MZ", "PB"]
ASK_NOTE = {"GA": "Sources disagree on whether Goa levies it (some list ₹150 to ₹200 a month); check your payslip.",
            "ML": "The state page lists up to ₹2,500 a year; check your payslip.",
            "MZ": "The state page lists up to ₹2,500 a year; check your payslip.",
            "PB": "Punjab's State Development Tax is up to ₹200 a month; check your payslip."}


def _pt_data(states):
    d = {}
    for code in states:
        if code in PT:
            d[code] = PT[code]
        elif code in NO_PT:
            d[code] = dict(k="none", ok=1, n=NO_PT[code])
        else:
            d[code] = dict(k="ask", ok=0)
    return d


def _top(s):
    """Most a year under a state's slabs."""
    last = s["s"][-1]
    if s["k"] == "m":
        return last[1] * 11 + last[2] if len(last) > 2 else last[1] * 12
    if s["k"] == "h":
        return last[1] * 2
    return last[1]


# ---- BEGIN seo-tech T6: the slab wording, shared with the state pages (build.py state_pt_html)
def pt_slab_text(s, money):
    """The slabs of one state (a PT row) in words; money(n) writes an amount."""
    out, prev = [], 0
    unit = {"m": "a month", "h": "every six months", "a": "a year"}[s["k"]]
    basis = {"m": "monthly pay", "h": "pay over six months", "a": "yearly pay"}[s["k"]]
    for row in s["s"]:
        top, amt = row[0], row[1]
        if top is None:
            span = f"above {money(prev)}"
        elif prev == 0:
            span = f"up to {money(top)}"
        else:
            span = f"{money(prev + 1)} to {money(top)}"
        what = "nil" if amt == 0 else f"{money(amt)} {unit}"
        if len(row) > 2:
            what += f" ({money(row[2])} in February)"
        out.append(f"{span}: {what}")
        if top is not None:
            prev = top
    return f"On {basis}: " + "; ".join(out)
# ---- END


def tools(ui):
    E, fld, seg, sel, chk, fs, opt = ui.E, ui.fld, ui.seg, ui.sel, ui.chk, ui.fs, ui.opt
    inr, table, bullets, steps, faq, tool = ui.inr, ui.table, ui.bullets, ui.steps, ui.faq, ui.tool
    STATES = ui.C.STATES
    names = dict(sorted(STATES.items(), key=lambda kv: kv[1]))
    data = dict(pt=_pt_data(STATES), names=names)
    state_opts = [("", "Choose your state")] + list(names.items())

    def money(n):
        return inr(n, True)

    def slab_text(s):
        """The slabs of one state in words, for the table on the page."""
        return pt_slab_text(s, money)   # seo-tech T6: one copy, also on the state pages

    def pt_rows():
        rows = []
        for code, name in names.items():
            if code in PT:
                s = PT[code]
                extra = " Women earning up to ₹25,000 a month pay nothing." if code == "MH" else ""
                rows.append([name, slab_text(s) + "." + extra, money(_top(s)),
                             "Checked" if s["ok"] else "Check your payslip"])
            elif code in NO_PT:
                rows.append([name, "No professional tax" + (f" ({NO_PT[code].lower()})" if NO_PT[code] else "") + ".", "Nil",
                             "Checked" if code != "OR" else "Check your payslip"])
            else:
                rows.append([name, "Not built here: type the figure from your payslip. " + ASK_NOTE.get(code, "") if code in ASK_NOTE else "Not built here: type the figure from your payslip.", "Not built", "Check your payslip"])
        return table(["State or union territory", "What it takes", "Most a year", "Status"], rows)

    # ------------------------------------------------------------------ shared form parts
    def where_fields(rent_label="Rent you pay a year", state=True):
        return ((sel("state", "Your state", state_opts, "For professional tax. Profile: state", p="state") if state else "")
                + seg("city", "Where you live", [("metro", "Big 8 city"), ("other", "Elsewhere")],
                      "Big 8: Mumbai, Delhi, Kolkata, Chennai, Bengaluru, Hyderabad, Pune, Ahmedabad", p="city", pick=1)
                + fld("rent", rent_label, "Monthly rent × 12. Matters only in the old regime", "0", p="rent"))

    pay_sources = [
        ("PIB: EPFO wage ceiling raised from ₹15,000 to ₹25,000 (notification S.O. 5109(E), 17 September 2026)",
         "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2313829&reg=48&lang=2"),
        ("EPFO: contribution rates and the Employees’ Provident Fund scheme", "https://www.epfindia.gov.in/"),
        ("Ministry of Labour and Employment: FAQs on the four labour codes (wages, gratuity)",
         "https://labour.gov.in/en/faqs-labour-codes"),
        ("Income-tax Act, 2025, section 19: deductions from salaries (standard deduction, professional tax)",
         "https://wm.incometaxindia.gov.in/w/section-19-206"),
        ("Income-tax Act, 2025, section 392: tax deducted from salary (was section 192)",
         "https://www.incometaxindia.gov.in/w/section-392-6"),
        ("Income-tax Rules, 2026, rule 279: house rent allowance", "https://wm.incometaxindia.gov.in/web/guest/w/rule-279-1"),
        ("Income-tax Act, 2025 as amended by the Finance Act, 2026 (PDF): employer PF and NPS limit of ₹7.5 lakh",
         "https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf"),
        ("Income-tax e-filing portal: tax slabs and the 87A rebate", "https://www.incometax.gov.in/iec/foportal/"),
        ("Maharashtra Goods and Services Tax Department: professional tax", "https://mahagst.gov.in/"),
        ("Karnataka Commercial Taxes Department: professional tax", "https://ctax.kar.nic.in/"),
        ("West Bengal Directorate of Commercial Taxes: professional tax", "https://www.wbcomtax.gov.in/"),
        ("Commercial Tax Department, Gujarat: professional tax", "https://commercialtax.gujarat.gov.in/"),
        ("Greater Chennai Corporation: professional tax", "https://chennaicorporation.gov.in/"),
    ]

    # ================================================================== 1. In-hand salary
    # round-99 G3: CTC and state first; every other box, unchanged in name, default and hint, is under "More detail" (tools.js
    # opens it when a link, saved inputs or the profile fill any of it).
    inhand_form = (
        fs("Your pay",
           fld("ctc", "Annual CTC", "Cost to company: the total your offer letter says, for a year", "12,00,000", p="salary")
           + sel("state", "Your state", state_opts, "For professional tax. Profile: state", p="state"))
        + opt("More detail",
              fld("varT", "Variable pay inside that CTC", "Bonus or incentive at its target. Kept out of the monthly figure")
              + fld("varPct", "Share of the variable pay you expect to get", "A percentage. Blank means all of it", "100", dec=True)
              + fs("How your CTC is split",
                   fld("basicPct", "Basic pay as a share of CTC", "A percentage. Blank means 50%", "50", dec=True)
                   + fld("basic", "Basic pay a year, if you know it", "Overrides the share above", "0", p="basic")
                   + fld("hraPct", "HRA as a share of basic pay", "Blank means 50% in the big 8 cities and 40% elsewhere", "auto", dec=True)
                   + chk("pfIn", "My CTC includes my employer’s PF", "12% of basic pay, or of the wage ceiling", on=True)
                   + chk("gratIn", "My CTC includes gratuity", "4.81% of basic pay, set aside by your employer", on=True)
                   + seg("pf", "Your PF is worked on", [("full", "Full basic pay"), ("cap", "Wage ceiling only")],
                         "Many employers pay 12% on the ceiling, ₹25,000 a month, and no more")
                   + fld("ceil", "EPF wage ceiling a month", "₹25,000 since 17 September 2026. Type 15,000 if your employer still uses the old one", "25,000"))
              + fs("Where you live", where_fields(state=False)
                   + seg("regime", "Regime used for the headline", [("new", "New"), ("old", "Old")], "Both are shown below", p="regime"))
              + fld("ptx", "Professional tax a year, from your payslip", "Overrides the table. Type 0 if you pay none", "0")
              + chk("woman", "I am a woman", "Maharashtra charges women nothing up to ₹25,000 a month")
              + fld("other80c", "Other 80C savings a year", "PPF, ELSS, life cover. Your own PF already counts. Old regime only. 80C is now section 123")
              + fld("dedOther", "Other old-regime deductions a year", "80D health insurance, home-loan interest, NPS 80CCD(1B); now sections 126, 22 and 124"),
              'Variable pay, basic pay, PF, rent or the old regime. Open it if any of these apply')
        # ---- BEGIN round-87: one short month (English on every language page; static/t/pay-inhand.js shortMonth)
        + '<div lang="en-IN">' + opt(
            "This month: unpaid leave, or you just joined",
            seg("lopK", "What happened", [("leave", "Unpaid leave"), ("join", "I joined this month")])
            + sel("lopM", "Which month", [("", "Choose")] + [(str(i), f"{n} {2026 if i < 9 else 2027}") for i, n in enumerate(
                ["April", "May", "June", "July", "August", "September", "October", "November", "December", "January", "February", "March"])],
                "The tax depends on how many months are left")
            + fld("lopD", "Days not paid", "Days of unpaid leave, or days in the month before you started. A half day is 0.5. Type 0 if you joined on the first", "2", dec=True)
            + seg("lopB", "Divide the month’s pay by", [("cal", "Days in the month"), ("30", "30"), ("26", "26")],
                  "Your appointment letter may say. With 26, leave weekly offs out of the days not paid")
            + '<p class="small">Two unpaid days in a 30-day month cut your fixed pay by 2 ÷ 30. PF falls with it. Tax for the whole year is worked out again and '
              "spread over the months left: section 392(5) of the Income-tax Act, 2025 lets your employer raise or lower a month’s cut “for adjusting any excess or "
              "deficiency” in earlier months (Gazette page 397).</p>",
            "Optional: see one short month") + "</div>"
        # ---- END round-87
    )

    ex_gross = 1099140
    inhand = dict(
        slug="in-hand-salary-calculator", rbar=True, group="salary", order=5,
        name="In-hand salary calculator",
        blurb="Your yearly CTC turned into monthly take-home: PF, gratuity, professional tax and income tax taken off, in both regimes.",
        keywords=["take home", "net salary", "ctc to in hand", "ctc", "salary after tax", "pf", "gratuity", "professional tax",
                  "tds", "monthly salary", "payslip"],
        h1="In-hand salary calculator",
        lede="Type your yearly CTC to see what reaches your bank account each month. The sum takes out your employer’s PF and "
             "gratuity, your own PF, professional tax for your state and the income tax your employer will cut, in the new "
             "and the old regime.",
        form=inhand_form, script="t/pay-inhand.js", scripts=("t/pay-core.js",),
        example={"ctc": "1200000", "state": "KA", "regime": "new"},
        data=data,
        who=["salaried", "student"],
        next=[("payslip-checker", "Compare with my payslip"),  # round 116 J18: static/t/pay-inhand.js adds the month's figures
              ("salary-structure-optimiser", "Get more in hand from the same CTC"), ("old-vs-new", "Old regime or new?"), ("hra-calculator", "Work out your HRA exemption"),
              ("payslip-xray", "Payslip X-ray: will March bring a TDS shock?", "en"),  # round-66 payslip-xray
              ("tds-rest-of-year-calculator", "Pay dropped in January to March? See the tax left to cut", "en"),  # round-92 in-hand-salary-calculator
              ("ctc-offer-optimiser", "New offer? Ask HR for a tax-smart CTC", "en")],  # round-66 ctc-offer-optimiser
        related=["standard-deduction", "employer-pf-contribution", "epf-and-vpf", "professional-tax-deduction", "hra-exemption",
                 "gratuity", "restructure-your-ctc", "choose-the-cheaper-regime", "rebate-87a-new-regime"],
        out_title="Your take-home, tax year 2026-27",
        empty="Enter your yearly CTC to see your monthly take-home.",
        assume="Your tax is the year’s tax split evenly over 12 months, on fixed pay only, with the standard deduction. "
               "It assumes you are a resident, under 60, with no income besides this job. In the old regime it uses the HRA "
               "exemption from your rent, 80C up to ₹1.5 lakh and the other deductions you type. Your own payslip is the final word.",
        sections=[
            ("How your CTC becomes your take-home", steps([
                ("Take the CTC apart", "CTC is what your employer spends on you. It includes money you never see in the bank: "
                 "the employer’s PF (12% of basic pay, or of the wage ceiling if your employer caps it), gratuity set aside "
                 "(4.81% of basic pay) and variable pay that comes later. What is left is your fixed pay."),
                ("Split fixed pay into basic, HRA and special allowance", "Basic pay is a share of CTC, 50% unless you change it. "
                 "HRA is 40% or 50% of basic. The special allowance is whatever remains."),
                ("Take off what comes out of your pay", "Your own PF is 12% of basic pay (or of the ceiling). Professional tax is "
                 "set by your state. Then comes tax deducted at source (TDS) under section 392 of the Income-tax Act, 2025, which "
                 "your employer works out for the whole year and cuts in twelve equal parts."),
                ("Keep variable pay apart", "Variable pay is taxed when it is paid, so the monthly figure leaves it out. The extra "
                 "tax on it is shown separately."),
            ])
             # ---- BEGIN round-92 in-hand-salary-calculator: why one month is lower
             + '<div lang="en-IN"><p><b>Why is my March salary so much less?</b> Put your last two payslips side by side.</p>'
             + ui.bullets([
                 "<b>Pay before cuts is the same, but income tax is higher.</b> Your employer is probably catching up on tax for the whole year, often after a "
                 "bonus or missing proofs. The " + tool("tds-rest-of-year-calculator", "TDS for the rest of the year calculator")
                 + " shows the tax left and the cut each month to March. The " + tool("payslip-xray", "Payslip X-ray")
                 + " estimates the year’s tax from one payslip and lists what to ask payroll.",
                 "<b>Pay before cuts is lower.</b> Look for unpaid leave, or a bonus or arrears that came only in the earlier month.",
                 "<b>Another cut is higher.</b> Look at PF, professional tax, and any loan or advance being recovered."])
             + "<p>A catch-up for this tax year ends with March. From April the cut is worked out afresh on the new year’s pay.</p></div>"
             # ---- END round-92 in-hand-salary-calculator
             ),
            ("A worked example", f"<p>CTC ₹12,00,000, basic pay 50% (₹6,00,000), PF on full basic pay, no variable pay, living in "
             f"Karnataka. Your employer’s PF is 12% of ₹6,00,000, which is ₹72,000. Gratuity is 4.81% of ₹6,00,000, which is "
             f"₹28,860. Fixed pay is ₹12,00,000 − ₹72,000 − ₹28,860 = {money(ex_gross)}.</p>"
             "<p><b>New regime.</b> Take off the ₹75,000 standard deduction: taxable income ₹10,24,140. Slab tax is ₹20,000 "
             "on ₹4 lakh to ₹8 lakh plus 10% of ₹2,24,140, ₹22,414, in all ₹42,414. The rebate wipes it out because income is "
             "under ₹12 lakh, so TDS is nil. Take-home each month is (₹10,99,140 − ₹72,000 PF − ₹2,500 professional tax) ÷ 12 = "
             "<b>₹85,387</b>.</p>"
             "<p><b>Old regime, no rent claimed.</b> After the ₹50,000 standard deduction, ₹72,000 under 80C (your PF) and "
             "₹2,500 of professional tax, taxable income is ₹9,74,640. Tax is ₹12,500 on ₹2.5 lakh to ₹5 lakh plus 20% of "
             "₹4,74,640, ₹94,928, so ₹1,07,428, and ₹4,297 of cess: ₹1,11,725 in all. Take-home is "
             "(₹10,99,140 − ₹72,000 − ₹2,500 − ₹1,11,725) ÷ 12 = <b>₹76,076</b> a month. Paying rent and claiming HRA would "
             "narrow the gap.</p>"
             # ---- BEGIN round-87
             '<div lang="en-IN"><p><b>The same pay with two unpaid days in June.</b> Fixed pay is ₹91,595 a month. June has 30 days, so 28 ÷ 30 of it is '
             "₹85,489. PF is ₹5,600 and professional tax ₹208. No tax is due, so <b>₹79,680</b> reaches the bank, ₹5,706 less than usual.</p></div>"
             # ---- END round-87
             ),
            ("The wage ceiling and your PF", ui.bullets([
                "<b>The ceiling is now ₹25,000 a month.</b> The Ministry of Labour set it on 17 September 2026 (notification "
                "S.O. 5109(E)), up from ₹15,000. If your employer pays PF only on the ceiling, its 12% share can now be up to "
                "₹3,000 a month, up from ₹1,800, and so can yours.",
                "<b>Payroll can lag.</b> Employers changed their systems at different times. If your payslip still shows PF on "
                "₹15,000, type 15,000 under ‘EPF wage ceiling’ to match it.",
                "<b>Basic pay is usually half of CTC.</b> The four labour codes, in force from 21 November 2025, count basic pay "
                "plus allowances above half of total pay as wages for PF and gratuity. That is why 50% is the default.",
                "<b>Employer PF is not taxed</b> as long as your employer’s PF, NPS and superannuation payments together stay "
                "within ₹7.5 lakh a year. The part above that is added to your salary.",
                "<b>Your own PF</b> counts under section 80C (now section 123) in the old regime, not in the new regime.",
            ])),
            ("Professional tax by state", "<p>Professional tax is charged by the state, at most ₹2,500 a year. Your employer "
             "cuts it from your pay. It comes off your taxable salary in the old regime only. The table shows what each state "
             "takes from a salaried person. Where the status says ‘Check your payslip’, the slab comes from published "
             "tables that we could not match to the state’s own notification: use your payslip.</p>" + pt_rows()),
            ("Common mistakes", ui.bullets([
                "Dividing CTC by 12 and calling it salary. PF and gratuity alone can be about 8% of a CTC, before variable pay and tax.",
                "Counting variable pay in the monthly figure. It arrives later and is taxed when it does.",
                "Forgetting professional tax, or counting it where your state has none.",
                "Assuming the tax is nil because income is under ₹12 lakh. That is true of taxable income in the new regime: "
                "after the ₹75,000 standard deduction, salary up to ₹12.75 lakh pays no tax.",
                "Comparing regimes without HRA, 80C and the other deductions you really claim. The old regime only wins "
                "when they are large.",
            ])),
            ("Questions", faq([
                ("Why is my take-home less than CTC divided by 12?", "CTC includes your employer’s PF and gratuity, your own PF "
                 "comes out of your pay, then comes professional tax and tax deducted at source. Variable pay is paid separately."),
                ("Is the employer’s PF part of my take-home?", "No. It goes into your PF account and you get it, with "
                 "interest, when you withdraw. If your CTC does not include it, untick the box and the calculator treats it as extra."),
                ("What is gratuity doing in my CTC?", "Gratuity is a lump sum your employer pays when you leave after "
                 "five years of service. Many employers count a yearly provision for it, 15 days’ wages for each year, in your "
                 "CTC. You do not get it monthly."),
                ("Which regime does my employer use?", "The new regime, unless you tell your employer you want the old one "
                 "and give the details of your rent and savings. You can switch again when you file your return."),
                ("Why does my payslip show a different tax figure?", "Employers estimate your year’s income and spread the tax. "
                 "If you declare more savings, change jobs or get a bonus, the monthly figure moves. Check it against the "
                 f"{tool('payslip-checker', 'payslip checker')}."),
            ])),
            ("More calculators for your pay", ui.bullets([
                f"{tool('salary-simulator', 'Salary simulator')}: try different mixes of pay.",
                f"{tool('hra-calculator', 'HRA calculator')}: the tax-free part of your house rent allowance.",
                f"{tool('salary-structure-optimiser', 'Salary structure optimiser')}: ways to cut tax through your CTC.",
                f"{tool('old-vs-new', 'Old vs new regime')}: which one costs you less.",
                f"{tool('epf-calculator', 'EPF calculator')}: what your PF grows to.",
            ])),
        ],
        sources=pay_sources, verified=VERIFIED,
    )

    # ================================================================== 2. Bonus tax
    _y1 = int(C.TAX_YEAR[:4]) + 1   # round-103 G23
    bonus_form = (
        fs("Your pay and the bonus",
           fld("salary", "Yearly salary before the bonus", "Gross a year, the pay in your offer letter, not the take-home", "15,00,000", p="salary")
           + fld("bonus", "The bonus", "Before tax", "2,00,000")
           # round-103 G23: which tax year. English on every language's page; "now" is this page's usual answer.
           + '<div lang="en-IN">'
           + seg("paid", "Which month is it paid?", [("now", f"March {_y1} or before"), ("next", f"April {_y1} or after")],
                 f"This picks the tax year. If it was due by March {_y1} but comes later, choose March")
           + f'<p class="small" id="bx27t" hidden>For “Yearly salary”, use your pay from April {_y1} to March {_y1 + 1}. If you '
             f'picked the old regime, use your age on 31 March {_y1 + 1}.</p></div>'
           + seg("regime", "Your regime", [("new", "New"), ("old", "Old")], "Both are compared in the result", p="regime"))
        # round-103 G23: folded, as both boxes may stay blank; tools.js opens it when one holds a figure
        + opt("Part of it as employer NPS?",
              "<p>Some employers let you move part of a bonus into your NPS account, which comes off your taxable income.</p>"
              + fld("nps", "Amount to take as employer NPS", "Leave blank to see what you could save", "0")
              + fld("basic", "Basic pay plus DA a year", "Sets the NPS limit. Blank means half your salary", "auto", p="basic"),
              "Optional")
        + opt("More detail",
              fld("ded", "Old-regime deductions and exemptions a year", "80C, 80D (now sections 123 and 126), HRA exemption, home-loan interest: all together. Old regime only", "0")
              + fld("enps", "Employer NPS you already get a year", "Already inside your salary figure", "0")
              + chk("govt", "I work for the government", "Employer NPS counts up to 14% of basic in the old regime too")
              + fld("age", "Your age on 31 March 2027", "60 or more changes the old regime only", "30", p="age"),
              "Optional")
    )
    bonus = dict(
        slug="bonus-tax-calculator", group="salary", order=14,
        name="Bonus tax calculator",
        blurb="Tax on a bonus, what you keep, the TDS your bonus month will show and what an employer NPS contribution saves.",
        keywords=["bonus", "variable pay", "incentive", "performance bonus", "diwali bonus", "tds on bonus", "bonus month", "bonus in april", "retention bonus", "joining bonus"],
        h1="Bonus tax calculator",
        lede="A bonus has no tax rate of its own: it is added to your salary and taxed at the rate your income reaches. "
             "Type your salary and your bonus to see the tax on it, the cash you keep and the TDS on your bonus month’s payslip.",
        form=bonus_form, script="t/pay-bonus.js", scripts=("t/pay-core.js",),
        example={"salary": "1500000", "bonus": "200000", "regime": "new"},
        who=["salaried", "highearner"],
        next=[("employer-nps-calculator", "Take part of the bonus as employer NPS"), ("tax-saving-plan", "Plan your tax saving"), ("in-hand-salary-calculator", "Your monthly in-hand salary"),
              ("statutory-bonus-calculator", "The yearly bonus the wages law gives you", "en")],  # round-85 statutory-bonus-calculator
        related=["employer-nps-contribution", "marginal-relief-12-lakh", "rebate-87a-new-regime", "choose-the-cheaper-regime", "restructure-your-ctc",
                 "standard-deduction"],
        out_title="Tax on your bonus, 2026-27",
        empty="Enter your salary and your bonus to see what you keep.",
        assume="It treats the bonus as salary in the year you get it, for a resident with no other income. Tax is worked on your "
               "salary with and without the bonus and the difference is the tax on the bonus, with cess. TDS is that difference plus "
               "a twelfth of the year’s tax before the bonus. Deductions are the ones you type.",
        sections=[
            ("How a bonus is taxed", steps([
                ("It is salary", "A bonus, incentive or Diwali gift in cash is part of your salary. There is no flat rate and no separate slab."),
                ("It stacks on top of your pay", "The tax on the bonus is the tax on salary plus bonus, minus the tax on salary alone. So the bonus is taxed "
                 "at the rates of the slabs it lands in, which is why a big bonus is taxed more heavily than a small one."),
                ("Your employer cuts TDS in the month it pays", "Under section 392 of the Income-tax Act, 2025 your employer estimates your income for the year, "
                 "including the bonus, and deducts the extra tax. Many deduct it all in the bonus month; some spread it over the months left."),
                ("The year’s tax settles it", "If TDS was too high or too low, your return fixes it: a refund, or tax to pay."),
            ])),
            ("A worked example", "<p>Salary ₹15,00,000 and a bonus of ₹2,00,000 in the new regime. Salary alone: after the ₹75,000 standard deduction, "
             "taxable income is ₹14,25,000. Tax is ₹20,000 + ₹40,000 + 15% of ₹2,25,000 (₹33,750) = ₹93,750, and cess of 4% makes it ₹97,500. "
             "That is ₹8,125 of TDS a month.</p>"
             "<p>With the bonus, taxable income is ₹16,25,000. Tax is ₹20,000 + ₹40,000 + ₹60,000 on ₹12 lakh to ₹16 lakh + 20% of ₹25,000 "
             "(₹5,000) = ₹1,25,000, and cess makes it ₹1,30,000. The tax on the bonus is ₹1,30,000 − ₹97,500 = <b>₹32,500</b>, which is 16.25%: "
             "the first ₹1,75,000 is taxed at 15% plus cess (15.6%, ₹27,300) and the last ₹25,000 crosses into the 20% slab (20.8%, ₹5,200). "
             "You keep ₹1,67,500, and the bonus month’s payslip shows about ₹8,125 + ₹32,500 = ₹40,625 of TDS.</p>"),
            ("A bonus paid in April or later", f"<p>A bonus paid from April {_y1} counts in the next tax year, {C.ay_old()[3:]}, not in "
             f"{C.TAX_YEAR}. Salary is taxed in the year it is due or paid, whichever comes first (section 15 of the Income-tax Act, 2025). So a bonus that "
             f"was due in March but came in April still counts in {C.TAX_YEAR}. The rates for a year are settled only when its Budget becomes law. "
             "Until then this page works out an April bonus as an estimate and says which rates it used.</p>"),
            ("Lines a bonus can cross", ui.bullets([
                "<b>The ₹12 lakh rebate line (new regime).</b> Taxable income up to ₹12 lakh pays no tax. Above it, marginal relief caps the tax at the income "
                "over ₹12 lakh, until about ₹12.7 lakh. In that stretch almost every extra rupee goes in tax: the tax rises ₹1.04 for each ₹1 "
                "(the ₹1 plus 4% cess), so a bonus that lands there keeps nothing of that slice. A salary of ₹12 lakh and a bonus of ₹1 lakh pays "
                "₹26,000 of tax: the first ₹75,000 is free and the last ₹25,000 is taxed at 104%.",
                "<b>A new slab.</b> Each slab is taxed at its own rate, so only the part of the bonus above the line pays the higher rate.",
                "<b>Surcharge lines.</b> Above ₹50 lakh of income, 10% is added to the tax (15% above ₹1 crore, 25% above ₹2 crore, and 37% above ₹5 crore "
                "in the old regime only). Marginal relief limits the extra tax to the extra income, so for a stretch past each line the bonus is taxed "
                "at 104%. Salary ₹49 lakh with a ₹5 lakh bonus pays ₹2,78,460 on it, 55.7%.",
            ])),
            ("Taking part of a bonus as employer NPS", "<p>If your employer allows it, you can ask for part of a bonus to go into your NPS account as an employer "
             "contribution. The amount is not taxed as salary, up to 14% of your basic pay and DA a year in the new regime (the old regime allows 10%, "
             "or 14% for government staff). It counts on top of the ₹1.5 lakh under 80C (now section 123) and the ₹50,000 for your own NPS. You lose the cash today: "
             "the money is locked until 60 apart from limited withdrawals, and part of what you take out later is taxed. Employer money into EPF, NPS "
             "and superannuation above ₹7.5 lakh a year in total is taxed as salary.</p>"
             f"<p>See the {tool('employer-nps-calculator', 'employer NPS calculator')} for the long-run picture.</p>"),
            ("Common mistakes", ui.bullets([
                "Thinking a bonus is taxed at a flat rate, such as 10% or 30%. It is taxed at the rates of the slabs your income reaches.",
                "Reading TDS on the payslip as the final tax. It is an estimate, settled when you file.",
                "Forgetting that a bonus can push you over the ₹12 lakh line and use up the rebate.",
                "Counting a bonus in the wrong year. Salary is taxed when it is paid or falls due, whichever is earlier.",
                "Taking too much as NPS and then needing the cash: that money is locked.",
            ])),
            ("Questions", faq([
                ("Is a bonus taxed more than my salary?", "No. It is taxed at the same slab rates. It feels heavier because it sits on top of your salary, "
                 "so all of it is taxed at your highest slab."),
                ("Why was so much TDS cut on my bonus?", "Your employer deducts the extra tax at once, at the rate of your top slab. If it was more "
                 "than the real tax, you get the rest back as a refund after you file."),
                ("Is a joining bonus or a retention bonus taxed the same way?", "Yes: both are salary when you receive them. A joining bonus you "
                 f"may have to pay back is covered in the {tool('compare-job-offers', 'job offer comparison')}."),
                ("Is a bonus in kind, like a gift voucher, taxed?", "Gifts and vouchers from your employer are tax-free if they total less than ₹15,000 a year. "
                 "At ₹15,000 or more, the whole amount is taxed. See the break on " + ui.brk("gifts-from-your-employer", "employer gifts") + "."),
            ])),
        ],
        sources=pay_sources[3:5] + pay_sources[6:8] + [
            ("Income-tax Act, 2025, section 124: contributions to the pension scheme", "https://www.incometaxindia.gov.in/w/section-124-98"),
            ("PFRDA: National Pension System", "https://www.pfrda.org.in/")],
        verified=VERIFIED,
    )

    # ================================================================== 3. Salary hike
    # round-94 F23: four boxes first; the rest, unchanged in name and default, is under "More detail" (tools.js opens it
    # when a link, saved inputs or the profile fill any of it). pay-hike.js hides the hike box that is not in use.
    hike_form = (
        fs("Your pay and the hike",
           fld("ctc", "Current yearly CTC", "The total your employer spends on you in a year", "12,00,000", p="salary")
           + seg("mode", "The hike is given as", [("pct", "A percentage"), ("ctc", "A new CTC")])
           + fld("pct", "Hike, in per cent", "For example 10 for 10%. A minus sign is not needed for a cut: use the new CTC", "10", dec=True)
           + fld("newCtc", "New yearly CTC", "Used when you choose ‘A new CTC’", "13,20,000")
           + sel("state", "Your state", state_opts, "For professional tax. Profile: state", p="state"))
        + opt("More detail",
              fld("basicPct", "Basic pay as a share of CTC", "A percentage. Blank means 50%", "50", dec=True)
              + seg("pf", "Your PF is worked on", [("full", "Full basic pay"), ("cap", "Wage ceiling only")],
                    "The ceiling is ₹25,000 a month since 17 September 2026")
              + where_fields(state=False)
              + seg("regime", "Regime used for the headline", [("new", "New"), ("old", "Old")], "Both are shown below", p="regime")
              + fld("hraPct", "HRA as a share of basic pay", "Blank means 50% in the big 8 cities and 40% elsewhere", "auto", dec=True)
              + fld("ptx", "Professional tax a year, from your payslip", "Overrides the table", "0")
              + chk("woman", "I am a woman", "Maharashtra charges women nothing up to ₹25,000 a month")
              + fld("other80c", "Other 80C savings a year", "Your own PF already counts. Old regime only. 80C is now section 123")
              + fld("dedOther", "Other old-regime deductions a year", "80D, home-loan interest, NPS 80CCD(1B); now sections 126, 22 and 124"),
              "Optional")
    )
    # round-99 G15: true before and after Budget day, so it needs no date switch; the lines under the answer (pay-hike.js
    # april) say which rates they use. Once the BUDGET block of static/tax.js is filled, this names the year's rates.
    ny = NY.label()
    APRIL_FAQ = ((f"The rates for tax year {ny}. The April lines under the answer use them, and the rest of the answer uses the rates of the tax year shown with it."
                  if ny else "The rates for tax year 2027-28, which the February 2027 Budget sets. Until this page has them it uses the rates of the "
                  "tax year shown with the result and says so.") + " Check your TDS again after the Budget.")
    hike = dict(
        slug="salary-hike-calculator", rbar=True, group="salary", order=16,
        name="Salary hike calculator",
        blurb="What a raise really adds to your monthly take-home after PF, professional tax and income tax, and whether it crosses the ₹12 lakh line.",
        keywords=["hike", "raise", "increment", "appraisal", "april appraisal", "salary increase", "pay rise", "ctc hike", "revised ctc", "new ctc"],
        h1="Salary hike calculator",
        lede="Type your CTC and the hike, as a percentage or a new CTC. You will see your new monthly in-hand pay, how much it really rises, "
             "the TDS each month for an April 2027 hike, and whether you cross the ₹12 lakh line where the rebate fades out.",
        form=hike_form, css=".hk27,.hk27>span{display:block}.hk27>span{margin-block-start:.45rem}", script="t/pay-hike.js", scripts=("t/pay-core.js",),
        example={"ctc": "1300000", "mode": "ctc", "newCtc": "1400000", "state": "DL", "regime": "new"},
        data=data,
        who=["salaried"],
        next=[("in-hand-salary-calculator", "Your new in-hand salary"), ("compare-job-offers", "Compare job offers"), ("old-vs-new", "Old regime or new?")],
        related=["marginal-relief-12-lakh", "rebate-87a-new-regime", "choose-the-cheaper-regime", "employer-pf-contribution", "standard-deduction",
                 "restructure-your-ctc"],
        out_title="What your hike adds, 2026-27",
        empty="Enter your CTC and the hike to see what you keep.",
        assume="Basic pay stays the same share of CTC, the hike is all fixed pay, and PF, gratuity and professional tax are worked the same "
               "way before and after. Tax is for a resident with no other income, spread evenly over twelve months. In the old regime it "
               "includes the HRA exemption from the rent you enter.",
        sections=[
            ("How it works", steps([
                ("Work out your pay before and after", "From each CTC we take out the employer’s PF and gratuity to get the fixed pay you receive, then "
                 "your own PF and professional tax. The same split of basic pay is used both times."),
                ("Tax both versions", "Income tax comes from the same slabs, rebate, surcharge and cess as the rest of this site, in the new and the old regime."),
                ("Subtract", "The difference in take-home is what the hike is worth to you. Dividing the extra tax by the extra pay gives the tax rate "
                 "on the hike."),
            ])),
            ("A worked example", "<p>CTC ₹13,00,000 to ₹14,00,000, new regime, PF on full basic pay, living in Delhi (no professional tax). "
             "Before: basic ₹6,50,000, employer PF ₹78,000, gratuity ₹31,265, so fixed pay is ₹11,90,735. After the standard deduction, taxable income "
             "is ₹11,15,735, under ₹12 lakh, so tax is nil. In hand is (₹11,90,735 − ₹78,000) ÷ 12 = ₹92,728 a month.</p>"
             "<p>After: basic ₹7,00,000, employer PF ₹84,000, gratuity ₹33,670, fixed pay ₹12,82,330. Taxable income is ₹12,07,330, ₹7,330 over the line. "
             "Slab tax would be about ₹61,100, but marginal relief caps it at ₹7,330, and cess makes it ₹7,623. In hand is (₹12,82,330 − ₹84,000 − ₹7,623) ÷ 12 "
             "= ₹99,226 a month, which is <b>₹6,498 more</b> than before. The hike crossed the ₹12 lakh line, yet the tax on the extra pay is only 8.3%, because "
             "marginal relief smooths the step.</p>"),
            ("Why a hike is worth less than it looks", ui.bullets([
                "<b>CTC is not pay.</b> Some of any hike in CTC goes to your employer’s PF and gratuity, because they are a share of basic pay.",
                "<b>Your PF grows with basic pay.</b> A 12% PF on the extra basic pay comes out of your take-home. It is your money, kept in your PF account.",
                "<b>The next slab.</b> The part of your income above a slab line is taxed at the next rate: 5%, 10%, 15%, 20%, 25% and 30% in the new regime.",
                "<b>The ₹12 lakh line.</b> In the new regime a resident with taxable income up to ₹12 lakh pays nothing. Just above it, marginal relief caps "
                "the tax at the income over ₹12 lakh, which fades out at about ₹12.7 lakh. In that stretch the tax on extra pay is very high, "
                "then it falls back to the slab rate.",
                "<b>Professional tax.</b> A few states charge more once pay crosses a line, for example Karnataka above ₹25,000 a month.",
            ])),
            ("Common mistakes", ui.bullets([
                "Taking a hike in CTC as a hike in take-home. Compare the monthly in-hand figure before and after.",
                "Comparing a percentage hike with your old take-home instead of your old CTC.",
                "Forgetting that variable pay is part of CTC. If it is a large part, the fixed hike is smaller than the headline.",
                f"Not checking the other regime. With a large HRA claim and 80C the old regime can win; see the {tool('old-vs-new', 'old vs new regime calculator')}.",
            ])),
            ("Questions", faq([
                ("How much hike do I need to beat inflation?", "Compare the take-home hike, not the CTC hike. If prices rise 5% a year, your monthly in-hand "
                 "must rise by 5% just to stand still."),
                ("Is a hike taxed more than my existing salary?", "Only because it sits on top of it, so it is taxed at your highest slab. "
                 "The tax rate shown is the average on the extra pay."),
                ("Will my employer cut more TDS after the hike?", "Yes. Your employer re-estimates your year’s income and spreads the extra tax "
                 "over the months left. If the hike starts mid-year, only part of the year’s extra pay is taxed this tax year."),
                ("My hike starts in April 2027. Which tax rates apply?", APRIL_FAQ),
                ("Does the same hike help more in the old regime?", "Only if you have deductions and exemptions to claim. The result shows both so you can see."),
            ])),
            ("Related calculators", ui.bullets([
                f"{tool('in-hand-salary-calculator', 'In-hand salary calculator')}: the full monthly breakdown for one CTC.",
                f"{tool('compare-job-offers', 'Compare job offers')}: weigh a new offer against your current pay.",
                f"{tool('bonus-tax-calculator', 'Bonus tax calculator')}: the tax on a bonus.",
                f"{tool('marginal-relief-calculator', 'Marginal relief calculator')}: the ₹12 lakh line in detail.",
            ])),
        ],
        sources=pay_sources[3:8] + pay_sources[0:2],
        verified=VERIFIED,
    )

    # ================================================================== 4. Compare job offers
    offer_row = (
        # round-108 H31: name, fixed and variable pay first, the rest folded. Every box keeps its name, default and words; a fold
        # with a figure in it opens by itself (openFilled in static/tools.js).
        fld("name_{i}", "Name", "Company or role", "Company A", kind="text")
        + fld("fixed_{i}", "Fixed pay a year", "The offer’s CTC without variable pay, including employer PF and gratuity", "12,00,000")
        + fld("vr_{i}", "Variable pay a year, at target", "Bonus or incentive. Counted in full unless you change that below", "0")
        + opt("Joining bonus, stock, benefits and PF",
              fld("pay_{i}", "Share of variable pay you expect", "A percentage. Blank means all of it", "100", dec=True)
              + fld("join_{i}", "Joining bonus", "Paid once, in your first year", "0")
              + fld("claw_{i}", "Months you must stay or repay it", "Zero if there is no clawback", "0", dec=True)
              + fld("stock_{i}", "Stock grants a year, as you value them", "What vests each year, at a value you believe, not the headline", "0")
              + fld("ben_{i}", "Benefits a year", "Insurance, meal card, phone and similar: what they are worth to you", "0")
              + seg("pf_{i}", "PF is worked on", [("full", "Full basic pay"), ("cap", "Wage ceiling only")]),
              "Also how much of the variable pay you expect")
        + opt("City, state and rent",
              sel("state_{i}", "State", state_opts, "For professional tax")
              + seg("city_{i}", "City", [("metro", "Big 8 city"), ("other", "Elsewhere")], "Big 8: Mumbai, Delhi, Kolkata, Chennai, Bengaluru, Hyderabad, Pune, Ahmedabad", pick=1)
              + fld("rent_{i}", "Rent you would pay a year", "Matters only in the old regime", "0"),
              "Optional")
        # ---- BEGIN round-87: money left after costs (English on every language page; static/t/pay-offers.js costsHtml)
        + '<div lang="en-IN">' + opt(
            "Rent, travel, notice buyout and payback",
            fld("rm_{i}", "Rent you would pay a month", "With society charges. Blank: the yearly rent above, if typed", "25,000")
            + fld("cm_{i}", "Travel to work a month", "Fuel, cab, metro or bus", "4,000")
            + fld("bo_{i}", "Notice buyout you would pay", "To leave your present job early. Paid once", "0")
            + fld("br_{i}", "Buyout the new employer refunds", "The amount before tax. It is taxed as salary", "0")
            + fld("cb_{i}", "Amount to pay back if you leave early", "From the offer letter. Blank: the whole joining bonus, if you typed months to stay", "0"),
            "Optional: money left each month") + "</div>"
        # ---- END round-87
    )
    offers_form = (
        ui.rep("offers", "Your offers", offer_row, label="Offer", add="Add a third offer", least=2, most=3,
               note="Type each offer’s figures as a year. Leave out what an offer does not have.")
        + fs("How to compare",
             seg("regime", "Regime", [("new", "New"), ("old", "Old")], "The tax is worked in this regime", p="regime"))
        + opt("Basic pay, and what the CTC includes",
              fld("basicPct", "Basic pay as a share of fixed pay", "A percentage. Blank means 50%", "50", dec=True)
              + chk("incl", "Fixed pay is a CTC that includes employer PF and gratuity", "Untick if the offer’s fixed pay is what you are paid and PF comes on top", on=True),
              "We take basic as 50%")
        + opt("Deductions in the old regime",
              fld("other80c", "Other 80C savings a year", "Your own PF already counts. 80C is now section 123")
              + fld("dedOther", "Other deductions a year", "80D, home-loan interest, NPS 80CCD(1B); now sections 126, 22 and 124"), "Optional")
    )
    offers = dict(
        slug="compare-job-offers", rbar=True, group="salary", order=17, layout="stack",
        name="Compare job offers",
        blurb="Two or three offers side by side: take-home a month and a year after tax, with variable pay, joining bonus, stock and benefits, first year and later years.",
        desc="Compare job offers, two or three side by side: take-home a month and a year after tax, with variable "
             "pay, joining bonus, stock and benefits, year one and later.",
        keywords=["job offer", "compare offers", "offer letter", "joining bonus", "clawback", "stock", "rsu", "variable pay", "ctc", "which job"],
        h1="Compare job offers",
        lede="Type the fixed and variable pay of two or three offers to see which one leaves you more after PF and tax. Open the other "
             "sections for a joining bonus, stock, benefits, rent or PF. The first year is shown apart from the years after.",
        form=offers_form, script="t/pay-offers.js", scripts=("t/pay-core.js",),
        example={"name_1": "Company A", "fixed_1": "3000000", "name_2": "Company B", "fixed_2": "2500000", "vr_2": "500000", "stock_2": "500000", "regime": "new"},
        data=data,
        who=["salaried", "student"],
        related=["restructure-your-ctc", "employer-pf-contribution", "employer-group-health-insurance", "meal-vouchers", "choose-the-cheaper-regime", "hra-exemption"],
        out_title="Your offers, tax year 2026-27",
        empty="Enter the fixed pay of two offers to compare them.",
        assume="Each offer is a full year at that pay for a resident with no other income, in the regime you pick, with the same basic share. Variable pay "
               "is counted at the payout you type. Stock is taxed as salary when it vests and its value is your own figure. Benefits are counted at "
               "the value you give. The first year adds the joining bonus after tax, as if you stay long enough to keep it.",
        sections=[
            ("How it works", steps([
                ("Each offer gets its own year", "Fixed pay and variable pay at your expected payout are turned into take-home the way the "
                 f"{tool('in-hand-salary-calculator', 'in-hand salary calculator')} does: PF, professional tax for the state, HRA in the old regime, tax from the slabs."),
                ("Stock and the joining bonus go on top", "Stock that vests and a joining bonus are salary in the year you get them, so they are taxed at your top slab. "
                 "The calculator taxes them as an addition to the rest of that year’s pay."),
                ("Total value", "Cash after tax, plus stock after tax, plus the benefits you list. The offer with the higher total in later years wins; the first year is shown apart."),
            ])),
            ("What to weigh besides the total", ui.bullets([
                "<b>How much is guaranteed.</b> Fixed pay arrives every month. Variable pay depends on the company and you; stock depends on the share price and on you staying until it vests.",
                "<b>The clawback.</b> A joining bonus often has to be repaid, in full or in part, if you leave within a year or two. Count it only if you intend to stay.",
                "<b>PF on the ceiling.</b> An employer that pays PF only on the wage ceiling (₹25,000 a month since 17 September 2026) gives you more cash now and less in your PF account.",
                "<b>The city.</b> Rent and professional tax change by city, and in the old regime so does the HRA exemption.",
                "<b>Benefits.</b> Health cover for your family, a meal card and a phone allowance are worth what you would otherwise pay for them. Meal vouchers are tax-free up to ₹200 a meal.",
            ])),
            ("A worked example", "<p>Offer A pays a fixed ₹12,00,000. Offer B pays a fixed ₹10,00,000 and ₹2,00,000 of variable pay, of which you expect half, plus "
             "₹1,00,000 a year of stock and ₹50,000 of benefits. Both are in Delhi, new regime, PF on full basic pay at 50% of fixed pay.</p>"
             "<p>A: basic ₹6,00,000, employer PF ₹72,000, gratuity ₹28,860, fixed pay received ₹10,99,140. After your PF of ₹72,000 and no tax (taxable "
             "₹10,24,140 is under ₹12 lakh), cash is ₹10,27,140 a year, ₹85,595 a month. B: basic ₹5,00,000, PF ₹60,000, gratuity ₹24,050, fixed pay received "
             "₹9,15,950 plus ₹1,00,000 of expected variable pay. After your PF of ₹60,000, cash is ₹9,55,950 and no tax is due, so the ₹1,00,000 of stock is kept in full. "
             "B’s total is ₹9,55,950 + ₹1,00,000 + ₹50,000 = ₹11,05,950, which beats A’s ₹10,27,140 by ₹78,810 a year. But A pays ₹85,595 every month, B’s fixed pay "
             "in hand is ₹71,329, and B’s lead rests on variable pay and stock.</p>"
             # ---- BEGIN round-87
             '<div lang="en-IN"><p><b>A bigger salary in a dearer city.</b> Bengaluru offers a fixed ₹18,00,000 and Indore ₹14,00,000. Cash in hand is ₹1,18,126 and '
             "₹99,017 a month in the new regime. Say rent and travel are ₹40,000 a month in Bengaluru and ₹14,000 in Indore. Bengaluru leaves ₹78,126 and "
             "Indore ₹85,017, so the smaller salary leaves ₹6,891 a month more. The rents here are made up: type your own.</p></div>"
             # ---- END round-87
             ),
            ("Common mistakes", ui.bullets([
                "Comparing CTC figures when one includes employer PF and gratuity and the other does not.",
                "Counting variable pay at 100% when the company has paid out less in past years.",
                "Counting stock at its grant value, not at what you could realistically sell it for.",
                "Ignoring the clawback on a joining bonus, and the notice period you may have to serve.",
                "Forgetting that a higher city rent can eat a higher salary.",
            ])),
            ("Questions", faq([
                ("Are RSUs taxed when they vest?", "Yes. The value on the day they vest is salary, taxed at slab rates, and your employer cuts TDS on it. Gains on the shares after that are capital gains. "
                 f"The {tool('rsu-tax-calculator', 'RSU tax calculator')} goes into this."),
                ("Which regime should I pick for comparing?", "Use the one you expect to file in. If you have rent to claim, 80C and home-loan interest, try both: the old regime can change which offer wins."),
                ("What if an offer’s fixed pay does not include PF and gratuity?", "Untick the box. Then the fixed pay is treated as what you are paid and the PF is on top."),
                ("Is a joining bonus taxed?", "Yes, as salary in the year you get it. If you repay it later, ask your employer how the tax is handled and see a chartered accountant."),
            ])),
            ("Related calculators", ui.bullets([
                f"{tool('in-hand-salary-calculator', 'In-hand salary calculator')}: one offer in full.",
                f"{tool('salary-slip-decoder', 'Salary slip and offer letter decoder')}: read an offer letter or payslip into figures first.",
                f"{tool('salary-hike-calculator', 'Salary hike calculator')}: your own raise.",
                f"{tool('esop-tax-calculator', 'ESOP tax calculator')} and {tool('rsu-tax-calculator', 'RSU tax calculator')}: stock in detail.",
            ])),
        ],
        sources=pay_sources[0:8],
        verified=VERIFIED,
    )

    # ================================================================== 5. First job
    month_opts = [(str(i), name + (" 2026" if i < 9 else " 2027")) for i, name in enumerate(
        ["April", "May", "June", "July", "August", "September", "October", "November", "December", "January", "February", "March"])]
    first_form = (
        fs("Your first job",
           fld("ctc", "Yearly CTC from your offer letter", "The total for a full year", "6,00,000", p="salary")
           + sel("month", "Month you joined, in tax year 2026-27", month_opts, "April 2026 to March 2027", pick="3")
           # round-103: April 2027 to March 2028 are added by pay-first.js months(), below these twelve
           + '<p class="small" lang="en-IN">Joining from April 2027? Those months are at the end of the list. The answer says which year’s rates it uses.</p>'
           + fld("join", "Joining bonus", "Paid in this tax year, if any", "0")
           + fld("other", "Other income this year", "An internship stipend or interest, before or alongside the job", "0")
           + sel("state", "Your state", state_opts, "For professional tax", p="state")
           + seg("regime", "Regime", [("new", "New"), ("old", "Old")], "Your employer uses the new regime unless you tell it otherwise", p="regime"))
        + opt("More detail",
              fld("basicPct", "Basic pay as a share of CTC", "A percentage. Blank means 50%", "50", dec=True)
              + seg("pf", "Your PF is worked on", [("full", "Full basic pay"), ("cap", "Wage ceiling only")])
              + seg("city", "Where you live", [("metro", "Big 8 city"), ("other", "Elsewhere")], "Big 8: Mumbai, Delhi, Kolkata, Chennai, Bengaluru, Hyderabad, Pune, Ahmedabad", p="city", pick=1)
              + fld("rent", "Rent you pay a year", "Old regime only", "0", p="rent")
              + fld("other80c", "Other 80C savings a year", "Your own PF already counts. Old regime only. 80C is now section 123")
              + fld("dedOther", "Other old-regime deductions a year", "80D, education-loan interest (now sections 126 and 129)"), "Optional")
    )
    first = dict(
        slug="first-job-tax-calculator", group="salary", order=18,
        name="First job tax calculator",
        blurb="Joined this year? See the salary you earn in tax year 2026-27, the tax (often nil), the TDS your employer should cut and whether to file a return.",
        keywords=["first job", "fresher", "new joinee", "joined this year", "part year salary", "campus", "graduate", "do i need to file itr", "form 16"],
        h1="First job tax calculator",
        lede="Type your CTC and the month you joined. You will see the salary you earn this tax year, the tax on it, which is often nil, "
             "the TDS your employer should cut, and whether you should file a return anyway.",
        form=first_form, script="t/pay-first.js", scripts=("t/pay-core.js",),
        example={"ctc": "600000", "month": "3", "state": "DL", "regime": "new"},
        data=data,
        who=["student", "salaried"],
        related=["standard-deduction", "rebate-87a-new-regime", "claim-a-tds-refund", "check-ais-and-form-26as", "choose-the-cheaper-regime",
                 "epf-and-vpf", "file-on-time-to-keep-old-regime"],
        out_title="Your first tax year, 2026-27",
        empty="Enter your CTC and the month you joined.",
        assume="You join on the first of the month you pick and stay to 31 March 2027, earn only this salary (plus what you type), and are a resident under 60. "
               "A CTC is taken to include your employer’s PF and gratuity. Tax is worked on the salary earned in the months you work.",
        sections=[
            ("How it works", steps([
                ("Count your months", "Tax year 2026-27 runs from 1 April 2026 to 31 March 2027. If you joined in July you work 9 months of it, so only 9 months of pay are taxed this year."),
                ("Turn the CTC into pay", "The employer’s PF and gratuity come out of the CTC to give fixed pay. Part-year pay is the fixed pay for the months you work."),
                ("Tax that pay", "The standard deduction of ₹75,000 (₹50,000 in the old regime) comes off, and the slabs and rebate do the rest. In the new regime a resident pays no tax up to ₹12 lakh of taxable income."),
                ("TDS and the return", "Your employer cuts tax at source (TDS) under section 392 of the Income-tax Act, 2025 over the months you work. The return then settles the year."),
            ])),
            ("A worked example", "<p>CTC ₹6,00,000, joined in July 2026, new regime, living in Delhi. Employer’s PF is 12% of basic pay ₹3,00,000, which is ₹36,000, and gratuity is "
             "4.81% of basic pay, ₹14,430, so fixed pay is ₹6,00,000 − ₹36,000 − ₹14,430 = ₹5,49,570 a year. You work 9 months, so you earn "
             "₹5,49,570 × 9 ÷ 12 = ₹4,12,178. After the ₹75,000 standard deduction, taxable income is ₹3,37,178. That is under ₹4 lakh, "
             "so there is no tax, and no return is compulsory. Filing is still worth it, for the reasons below.</p>"
             "<p>In the old regime, the same pay leaves ₹3,62,178 after the ₹50,000 standard deduction, which is over the old regime’s ₹2.5 lakh limit. "
             "Tax is nil after the rebate, but a return is compulsory.</p>"),
            ("Should you file a return if you owe nothing?", ui.bullets([
                "<b>You must</b> if your income before deductions is above the basic exemption: ₹4 lakh in the new regime or ₹2.5 lakh in the old regime.",
                "<b>You should</b> if any TDS was cut. Only a return gets it back as a refund. See the break on " + ui.brk("claim-a-tds-refund", "claiming a TDS refund") + ".",
                "<b>You should</b> for proof of income. Visa officers, banks and landlords ask for ITRs; a return is accepted when payslips are not.",
                "<b>You build a record.</b> A filed return helps with a loan, a visa or a later refund, whatever it says this year.",
            ])),
            ("Your starter checklist", ui.bullets([
                "Get a PAN and link it to Aadhaar. Without a PAN your employer must deduct tax at a much higher rate.",
                "Activate your UAN, the number for your PF account, and use the same one for every job.",
                "Decide the regime and tell payroll early: the new regime is the default; to use the old one give your employer your investment declaration, Form 124 (it replaced Form 12BB).",
                "Keep rent receipts, insurance premiums and investment proofs if you will claim them.",
                "After March, collect Form 130 (formerly Form 16) and check it against your AIS (Annual Information Statement) in the e-filing portal.",
                ui.until("2027-07-31", "File your return by 31 July 2027.",
                         "The due date, 31 July 2027, has passed: a late return can still be filed by 31 December 2027, "
                         "with a fee.")
                + f" See the {tool('pan-aadhaar-link-guide', 'PAN and Aadhaar guide')} for the link.",
            ])),
            ("Common mistakes", ui.bullets([
                "Believing that no tax means no return. Check the limit, and file if TDS was cut.",
                "Working the tax on a full year of CTC. Only the months you work this year count.",
                "Not telling payroll your PAN, or giving a wrong one.",
                "Ignoring professional tax: your state may take it from your pay.",
                "Missing an old employer’s pay. If you worked elsewhere this year, use the " + tool("two-employers-tax-calculator", "two employers calculator") + ".",
            ])),
            ("Questions", faq([
                ("My employer cut TDS even though my income is low. What now?", "Ask payroll to check that it is using the new regime and has applied the rebate. Whatever stays cut comes back as a refund when you file your return."),
                ("Which regime should a fresher choose?", "Usually the new one: with few deductions the new regime’s ₹12 lakh no-tax limit wins. The old regime helps only with large HRA, 80C and loan claims."),
                ("Do I need Form 130?", "It is the certificate of your salary and tax deducted, and it makes filing easy. If your employer cut no tax you may get one all the same."),
                ("Does the ₹12 lakh limit apply to part of a year?", "It applies to your taxable income for the year. A part year’s pay is lower, so you are even more likely to be under it."),
            ])),
            ("More", ui.bullets([
                f"{tool('in-hand-salary-calculator', 'In-hand salary calculator')}: your monthly take-home.",
                f"{tool('which-itr-form', 'Which ITR form')}: pick your form.",
                f"{tool('pre-filing-checklist', 'Pre-filing checklist')}: before you file.",
            ])),
        ],
        sources=pay_sources[3:8] + pay_sources[0:2],
        verified=VERIFIED,
    )

    return [inhand, bonus, hike, offers, first]
