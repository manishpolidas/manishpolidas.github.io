"""Professional tax planning, step 4: where to put your tax savings, for salaried people.

Limits come from this site's own data (data/savings.py, data/salary.py, data/home_invest.py) and tax.js (TB.tax.L): 80C ₹1.5 lakh, 80CCD(1B) ₹50,000,
employer NPS 14% (new) or 10% (old) of basic pay, 80D ₹25,000 or ₹50,000, long-term equity gains 12.5% over ₹1.25 lakh. Rates are assumptions the user edits.
Scripts: static/t/pro-invest.js (the sums, TB.pro.invest) and static/t/pro-invest-page.js (the form and the report)."""
import config as C
from tools._pro_steps import strip, CSS as STEPS_CSS
from tools.schemes_save import RATES as SRATES  # the small-savings rates the scheme pages use (config.RATE_QTR)

VERIFIED = "2026-12-12"


CSS = STEPS_CSS + ("@media print{.pro-strip{display:none}}"
       ".pi-mv{border-left:4px solid var(--rule);padding:.5rem .8rem;margin:.6rem 0;background:var(--face)}"
       ".pi-mv h4{margin:0 0 .2rem}.pi-mv p{margin:.25rem 0}.pi-mv .pi-s{font-weight:700}"
       ".pi-mv details{margin:.3rem 0}.pi-mv ul{margin:.2rem 0 .2rem 1.2rem}"
       ".pi-n{color:var(--muted)}")


def tools(ui):
    fld, seg, chk, fs, opt = ui.fld, ui.seg, ui.chk, ui.fs, ui.opt
    form = (
        strip("pro-investment-plan")
        + fs("Your pay, a year",
             fld("ctc", "Yearly pay package (CTC)", "Everything in the offer, bonus included", "30,00,000", p="salary")
             + fld("basic", "Basic pay with DA", "For the HRA and employer NPS limits", "0", p="basic")
             + fld("hra", "HRA you receive", "", "0", p="hra")
             + fld("epfEr", "Employer PF", "Part of the package, not paid to you", "0")
             + fld("enps", "Employer NPS you have now", "Part of the package, not paid to you", "0")
             + fld("gratuity", "Gratuity in the package", "Not paid out while you work", "0")
             + fld("epf", "Your own PF and VPF now", "Counts inside 80C", "0", p="epf"),
             "Gross pay used for tax = CTC less employer PF and gratuity; employer NPS above its limit stays taxable.")
        + fs("What you can invest",
             fld("invAmt", "Amount you can invest a year", "Money you can put away, after expenses", "3,00,000")
             + fld("invYears", "Years until you need it", "1 to 40; blank means 10", "10", dec=True)
             + seg("invRisk", "Risk you are comfortable with", [("mid", "Balanced"), ("low", "Low"), ("high", "High")])
             + seg("invLiq", "How soon you may need the money", [("mid", "Maybe"), ("low", "Not before the goal"), ("high", "Within a few years")])
             + fld("invDaughterAge", "Your daughter’s age, if you have one under 10", "Sukanya needs the account opened before she turns 10", "0", dec=True)
             + chk("invDaughter", "I have a daughter and want to consider Sukanya Samriddhi")
             + chk("invEnpsOk", "My employer lets me put part of my pay into NPS (employer NPS)", "Tax-free in both regimes within 14% or 10% of basic pay")
             + chk("invVpfOk", "My employer lets me add voluntary PF (VPF) through payroll")
             + chk("invHealthOk", "Include a health-cover top-up (80D) in the plan", "You pay the premium on top of the amount above"))
        + fs("What you already put in this year",
             fld("c80", "All other 80C", "PPF, ELSS, life insurance, FD, tuition; not your PF", "0", p="c80")
             + fld("invPpf", "of which PPF", "Counts against the ₹1.5 lakh a year PPF limit", "0")
             + fld("invElss", "of which ELSS", "", "0")
             + fld("invFd", "of which tax-saver FD", "", "0")
             + fld("invSsy", "of which Sukanya Samriddhi", "", "0")
             + fld("invLife", "of which life insurance premium", "Counts only up to 10% of the sum assured for newer policies", "0")
             + fld("nps1b", "Your own NPS (80CCD(1B))", "Up to ₹50,000", "0")
             + fld("homeInt", "Home-loan interest a year: your share", "Home you live in", "0", p="home")
             + fld("homePrin", "Home-loan principal a year: your share", "Uses 80C room", "0", p="prin")
             + fld("rent", "Rent paid a year", "", "0", p="rent")
             + seg("city", "City", [("metro", "8 big cities"), ("other", "Elsewhere")], "Big 8: Mumbai, Delhi, Kolkata, Chennai, Bengaluru, Hyderabad, Pune, Ahmedabad", p="city"))
        + fs("You",
             fld("age", "Your age", "Years; NPS is locked until 60", "35", p="age")
             + seg("regime", "Regime you use now", [("best", "Cheaper"), ("new", "New"), ("old", "Old")], p="regime")
             + fld("d80self", "Health premium: you, spouse and children", "Paid in the year", "0")
             + fld("d80par", "Health premium: your parents", "Paid in the year", "0")
             + chk("parSenior", "A parent is 60 or older"))
        + ui.opt("Change the returns this page assumes",
             fld("invREpf", "EPF and VPF, % a year", "Blank: 8.25", "8.25", dec=True)
             + fld("invRPpf", "PPF, % a year", f"Blank: {SRATES['ppf']:g}, the rate for {C.RATE_QTR['label']}", f"{SRATES['ppf']:g}", dec=True)
             + fld("invRSsy", "Sukanya Samriddhi, % a year", f"Blank: {SRATES['ssy']:g}, the rate for {C.RATE_QTR['label']}", f"{SRATES['ssy']:g}", dec=True)
             + fld("invRFd", "Tax-saver FD, % a year", "Blank: 7", "7", dec=True)
             + fld("invRElss", "ELSS and equity funds, % a year", "Blank: 10", "10", dec=True)
             + fld("invRNps", "NPS, % a year", "Blank: 9", "9", dec=True))
    )
    srcs = [
        ("Income-tax Act, 2025, as amended by the Finance Act, 2026 (PDF)", "https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf"),
        ("National Savings Institute: small savings schemes and interest rates", "https://www.nsiindia.gov.in/InternalPage.aspx?Id_Pk=55"),
        ("Pension Fund Regulatory and Development Authority", "https://www.pfrda.org.in/"),
        ("Report: government ratifies 8.25% EPF interest for 2025-26 (ThePrint, June 2026)", "https://theprint.in/economy/govt-ratifies-8-25-pc-epf-interest-rate-for-fy26-to-be-credited-this-month/2963099/"),
    ]
    return [dict(
        slug="pro-investment-plan",
        group="salary",
        order=47,
        name="Where to put your tax savings",
        title="Where to invest to save tax: PPF, NPS, ELSS plan",
        desc="Where to put your tax savings: EPF, PPF, ELSS, NPS, Sukanya and FD, cheapest tax room first, with tax "
             "saved, lock-in and after-tax value in either regime.",
        blurb="Where to put a yearly amount so it cuts the most tax, with lock-in, liquidity, tax on the returns and an after-tax value at your horizon.",
        keywords=["where to invest to save tax", "80c allocation", "ppf vs elss vs nps", "employer nps 80ccd(2)", "sukanya samriddhi", "tax saving investment plan",
                  "old regime break even", "80ccd(1b)", "tax saver fd", "salaried"],
        h1="Where to put your tax savings",
        lede="Step 4 of 8 in professional tax planning. Enter what you can invest each year, how long you can wait and how much risk you are comfortable with. "
             "You get the money spread over the options that cut tax, cheapest tax room first, in the regime that leaves you the lowest tax.",
        form=form,
        rates=True,  # the small-savings quarter note under the lede (build.py rate_note())
        data=dict(rates=dict(ppf=SRATES["ppf"], ssy=SRATES["ssy"])),  # read by static/t/pro-invest.js
        script="t/pro-invest-page.js",
        scripts=("t/struct-common.js", "t/pro-common.js", "t/pro-invest.js"),
        css=CSS,
        example={"ctc": "2400000", "basic": "960000", "hra": "384000", "epfEr": "115200", "epf": "115200", "rent": "300000", "city": "metro", "age": "34",
                 "invAmt": "300000", "invYears": "15", "invRisk": "mid", "invLiq": "mid", "invEnpsOk": True, "invDaughter": True, "invDaughterAge": "4", "regime": "best"},
        layout="stack",
        out_title="Your investment plan",
        empty="Enter your pay to see your plan.",
        sections=[
            ("How to read it", "<p>Every rupee you put into a tax-saving option cuts your tax by the same rate, so the order is decided by which room you can use and which "
             "lock-in you can live with. The plan first uses room that does not touch 80C (employer NPS, then your own NPS), then fills the ₹1.5 lakh of 80C in the order "
             "that suits your risk, liquidity and horizon, then places what is left for its return. Tax saved is worked by comparing your tax with and without each step. "
             "The value at the end is an illustration using the returns shown, which you can change; it is not a forecast. In the new regime only employer NPS cuts tax, "
             "so the rest of the money is placed for its returns alone.</p>"),
            ("The rules this page uses", ui.bullets([
                "<b>80C.</b> Up to ₹1.5 lakh a year in the old regime, shared by your own PF, PPF, ELSS, Sukanya, tax-saver FD, life insurance premium and home-loan principal. <i>Status: from this site’s savings pages, checked 2026-12-08.</i>",
                "<b>NPS.</b> Your own contribution up to ₹50,000 under 80CCD(1B) (now section 124) on top of 80C (section 123), old regime only. Employer NPS up to 14% of basic pay and DA in the new regime and 10% in the old, in both. "
                "Locked until 60. 60% of the corpus is tax-free; the tax on the rest is our reading. <i>Status: resolved on this site’s checks, 2026-12-10.</i>",
                "<b>PPF and Sukanya.</b> ₹1.5 lakh a year each at most; interest and maturity tax-free. Sukanya for a daughter under 10 at opening. "
                f"Rates ({SRATES['ppf']:g}% and {SRATES['ssy']:g}%) for {C.RATE_QTR['label']}, the same as on this site’s PPF and Sukanya pages; reset every quarter. <i>Status: rates confirmed from the NSI table, 2026-12-10.</i>",
                "<b>ELSS.</b> Three-year lock-in. Long-term equity gains above ₹1.25 lakh a year are taxed at 12.5%. <i>Status: from this site’s ELSS page; the ₹1.25 lakh is shared with all your other equity gains.</i>",
                "<b>Tax-saver FD.</b> Five years, interest taxed every year at your slab rate. <i>Status: from this site’s tax-saver FD page.</i>",
                "<b>VPF.</b> Counts for 80C as part of your PF. Interest is tax-free only while your own yearly PF deposits stay within ₹2.5 lakh (₹5 lakh with no employer share). <i>Status: not confirmed in this site’s data; check the Income Tax Department’s site.</i>",
                "<b>Life insurance and 80D.</b> Premiums count in 80C (now section 123) up to 10% of the sum assured for policies from April 2012; 80D (now section 126) is ₹25,000, or ₹50,000 at 60 and over, plus the same for parents. <i>Status: from this site’s life-insurance and health pages.</i>",
            ])),
            ("Questions", ui.faq([
                ("Is my data sent anywhere?", "No. The sums run in your browser. The figures are kept in this browser only, so the other planning pages can reuse them."),
                ("Why does the plan put money in an option with no tax saving?", "Because the tax rooms that fit your horizon, risk and liquidity are full, or because you use the new regime. The rest is placed for its return."),
                ("Are the after-tax values a forecast?", "No. They use the returns shown, which you can change, and today’s tax rates. A later-life tax rate may be lower or higher."),
            ])),
        ],
        sources=srcs,
        verified=VERIFIED,
        assume="Information, not advice. A planning aid based on what you type, on this site’s own data and on returns you can edit. "
               "Check each figure with the Income Tax Department’s portal and see a chartered accountant or a registered adviser before you invest.",
    )]
