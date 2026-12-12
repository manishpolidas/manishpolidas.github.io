"""Professional tax planning, step 5: other income and capital gains, for salaried people.

Rates and limits come from this site's own data and tax.js (TB.tax, TB.tax.L): 20% on short-term gains on listed shares and equity funds,
12.5% on long-term gains with the first ₹1.25 lakh a year of listed shares and equity funds tax-free, 30% on crypto, 80TTA ₹10,000 and 80TTB ₹50,000
(old regime), the ₹10,000 advance tax threshold, Form 121 (the old 15G and 15H), the 50% presumptive scheme for listed professions.
Scripts: static/t/pro-income.js (the sums, TB.pro.income) and static/t/pro-income-page.js (the form and the report)."""
from pathlib import Path

VERIFIED = "2026-12-12"
SELF = "pro_income.py"

STEPS = [("pro-salary-restructuring", "1 Restructure salary"), ("pro-monthly-tax-plan", "2 Month by month"),
         ("pro-family-multi-year-plan", "3 Family and 3 years"), ("pro-investment-plan", "4 Where to invest"),
         ("pro-other-income-plan", "5 Other income"), ("pro-life-events-plan", "6 Life events"),
         ("pro-retirement-plan", "7 Retirement"), ("professional-tax-planning", "8 Your full report")]


def _exists(slug):
    """A step is linked only when its module is in this tree, so no link points at a page that is not built."""
    needle = 'slug="' + slug + '"'
    return any(needle in f.read_text(encoding="utf-8") for f in Path(__file__).parent.glob("*.py"))


def steps(base, current="pro-other-income-plan"):
    parts = []
    for slug, label in STEPS:
        if slug == current:
            parts.append(f'<a href="{base}{slug}/" aria-current="page">{label}</a>')
        elif _exists(slug):
            parts.append(f'<a href="{base}{slug}/">{label}</a>')
        else:
            parts.append(f"<span>{label}</span>")
    return '<nav class="pro-steps" aria-label="Professional tax planning"><b>Professional tax planning:</b> ' + " · ".join(parts) + "</nav>"


CSS = ("@media print{.pro-steps,.pro-strip{display:none}}.pro-steps{margin:0 0 1rem;padding:.5rem .8rem;border:1px solid var(--rule);background:var(--face);line-height:1.8}"
       ".pro-steps a{margin:0 .15rem}.pro-steps a[aria-current]{font-weight:700;text-decoration:none;color:var(--ink)}.pro-steps span{margin:0 .15rem;color:var(--muted)}"
       ".pi-mv{border-left:4px solid var(--rule);padding:.5rem .8rem;margin:.6rem 0;background:var(--face)}"
       ".pi-mv h4{margin:0 0 .2rem}.pi-mv p{margin:.25rem 0}.pi-mv .pi-s{font-weight:700}.pi-mv details{margin:.3rem 0}.pi-mv ul{margin:.2rem 0 .2rem 1.2rem}"
       ".pi-n{color:var(--muted)}.pi-warn{border:1px solid var(--rule);border-left:4px solid var(--ink);padding:.5rem .8rem;margin:.6rem 0}")


def tools(ui):
    fld, seg, chk, fs, opt = ui.fld, ui.seg, ui.chk, ui.fs, ui.opt
    form = (
        steps(ui.BASE)
        + fs("Your pay, a year",
             fld("ctc", "Yearly pay package (CTC)", "Everything in the offer, bonus included. Blank: no salary", "30,00,000", p="salary")
             + fld("basic", "Basic pay with DA", "For the HRA and employer NPS limits", "0", p="basic")
             + fld("hra", "HRA you receive", "", "0", p="hra")
             + fld("epfEr", "Employer PF", "Part of the package, not paid to you", "0")
             + fld("enps", "Employer NPS", "Part of the package, not paid to you", "0")
             + fld("gratuity", "Gratuity in the package", "Not paid out while you work", "0")
             + fld("epf", "Your own PF and VPF", "", "0", p="epf")
             + fld("rent", "Rent you pay a year", "", "0", p="rent")
             + seg("city", "City", [("metro", "8 big cities"), ("other", "Elsewhere")], p="city")
             + fld("age", "Your age", "Years", "35", p="age")
             + seg("regime", "Regime you use now", [("best", "Cheaper"), ("new", "New"), ("old", "Old")], p="regime"),
             "Your salary sets the slab your other income is added to. Old-regime claims below are used only if the old regime is the one used.")
        + fs("Old-regime claims",
             fld("d80self", "Health premium: you, spouse and children", "Paid in the year", "0")
             + fld("d80par", "Health premium: your parents", "Paid in the year", "0")
             + chk("parSenior", "A parent is 60 or older")
             + fld("c80", "Other 80C", "PPF, ELSS, life insurance, tuition; not your PF", "0")
             + fld("nps1b", "Your own NPS (80CCD(1B))", "Up to ₹50,000", "0")
             + fld("homeInt", "Home-loan interest a year: your share", "Home you live in", "0", p="home")
             + fld("homePrin", "Home-loan principal a year: your share", "", "0", p="prin"))
        + fs("Interest and dividends, a year",
             fld("oiSav", "Savings-account interest", "All your savings accounts", "0")
             + fld("oiFd", "FD, RD and other deposit interest", "Bank, post office, company deposits", "0")
             + fld("oiFdTds", "TDS the bank has deducted on interest", "From Form 26AS or the bank’s certificate", "0")
             + fld("oiDiv", "Dividends", "From Indian shares and funds", "0")
             + fld("oiDivTds", "TDS on dividends", "10% once a company pays over the yearly limit", "0"))
        + fs("Rent you receive",
             fld("oiRent", "Rent received a year", "From a home you let out", "0")
             + fld("oiMuni", "Municipal tax you paid on it", "Only what you actually paid", "0")
             + fld("oiRentInt", "Loan interest on that home", "A home loan taken for the let-out home", "0"))
        + fs("Shares and equity funds, sold this year",
             fld("oiEqSt", "Short-term gains", "Held 12 months or less. Sale price less cost, summed", "0")
             + fld("oiEqLt", "Long-term gains", "Held more than 12 months", "0")
             + fld("oiEqUnreal", "Long-term gain still unsold in your holdings", "Optional. To test booking gains before 31 March", "0")
             + fld("oiHoldGain", "A sale you are still planning: the gain", "Optional. With both dates below, tests if waiting turns it long-term", "0")
             + ui.date("oiHoldBuy", "That holding was bought on", "Optional")
             + ui.date("oiHoldSell", "You plan to sell it on", "Optional"))
        + fs("Other gains and losses, sold this year",
             fld("oiOtherSt", "Short-term gains on other assets", "Debt funds bought after 1 April 2023, bonds, and anything else taxed at slab rates", "0")
             + fld("oiOtherLt", "Long-term gains on other assets", "Gold, property, unlisted or foreign shares: 12.5%", "0")
             + fld("oiStLoss", "Short-term capital loss", "Losses already sold at a loss, as a positive number", "0")
             + fld("oiLtLoss", "Long-term capital loss", "Sets off long-term gains only", "0")
             + fld("oiLossBook", "Loss you could still book before 31 March", "Optional. Holdings that are down, not yet sold", "0"))
        + fs("ESOP or RSU",
             fld("oiEsopPerq", "Value at vest or exercise, less the price you paid", "Taxed as salary. Blank if none this year", "0")
             + chk("oiEsopIn", "That value is already in the pay entered above", "Tick if your Form 16 salary already shows it, so it is not counted twice")
             + fld("oiEsopGain", "Gain on shares you sold: sale price less value at vest", "Blank if you have not sold", "0")
             + seg("oiEsopKind", "Those shares were", [("ltl", "Listed Indian, over 12 months"), ("stl", "Listed Indian, 12 months or less"),
                                                          ("lto", "Foreign or unlisted, over 24 months"), ("sto", "Foreign or unlisted, 24 months or less")]))
        + fs("Freelance or side income",
             fld("oiFee", "Receipts for the year", "What clients paid or owe you", "0")
             + fld("oiFeeCost", "Costs you can show", "Blank: none", "0")
             + fld("oiFeeTds", "TDS clients deducted", "", "0")
             + seg("oiFeeProf", "Is it a listed profession?", [("yes", "Yes"), ("no", "No")], small="Tech, design, consulting, medical, legal and the like can use the 50% scheme"))
        + fs("Crypto",
             fld("oiVda", "Profit on crypto and other virtual digital assets", "Cost of buying only is deducted. Add up the profitable sales", "0")
             + fld("oiVdaLoss", "Losses on crypto", "For information: they save no tax", "0")
             + fld("oiVdaTds", "TDS deducted on crypto sales", "1% at source", "0"))
    )
    srcs = [
        ("Income-tax Act, 2025, as amended by the Finance Act, 2026 (Income Tax Department, PDF)",
         "https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf"),
        ("Which ITR form to file (e-filing portal)", "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-1"),
        ("Advance tax (e-filing portal)", "https://www.incometax.gov.in/iec/foportal/"),
    ]
    return [dict(
        slug="pro-other-income-plan",
        group="salary",
        also=["tax"],
        order=47,
        name="Other income and capital gains plan",
        title="Other income and capital gains tax plan",
        desc="Work out the tax on interest, rent, dividends, share gains, ESOPs, freelance and crypto, with advance tax dates, your ITR form and moves that cut it.",
        blurb="Tax with and without each kind of other income, advance tax dates, the ITR form it needs, and the moves that cut it, ranked by rupees.",
        keywords=["capital gains tax planning", "ltcg harvesting", "advance tax on other income", "esop rsu tax", "rent received tax", "fd interest tax", "freelance 44ada",
                  "crypto tax", "80tta", "80ttb", "itr form", "salaried"],
        h1="Other income and capital gains plan",
        lede="Step 5 of 8 in professional tax planning. Enter what you earn besides your salary: interest, dividends, rent, share and fund gains, ESOP or RSU, freelance work "
             "and crypto. You get the tax each one adds, how it is taxed, advance tax dates, the ITR form it needs, and the moves that cut it, ranked by rupees.",
        form=form,
        script="t/pro-income-page.js",
        scripts=("t/struct-common.js", "t/pro-common.js", "t/pro-income.js"),
        css=CSS,
        example={"ctc": "2400000", "basic": "960000", "hra": "384000", "epfEr": "115200", "epf": "115200", "rent": "300000", "city": "metro", "age": "34",
                 "oiSav": "30000", "oiFd": "180000", "oiFdTds": "18000", "oiDiv": "40000", "oiRent": "240000", "oiMuni": "12000", "oiEqSt": "80000", "oiEqLt": "210000",
                 "oiEqUnreal": "150000", "oiStLoss": "20000", "oiFee": "400000", "oiFeeCost": "60000", "oiVda": "50000", "oiVdaTds": "500"},
        layout="stack",
        out_title="Your other income plan",
        empty="Enter your pay, or any other income, to see your plan.",
        sections=[
            ("How to read it", "<p>Your salary is worked first, then each other income in its own bucket. “With and without” takes one kind of income out and recomputes the whole "
             "year’s tax, so the difference is the tax that income adds, including any change of slab, rebate or surcharge. The moves are worked one after another on the same figures, "
             "so their rupees add up. Moves that pay only in later years, like booking gains tax-free now, are marked and counted apart from this year’s tax.</p>"),
            ("How each income is taxed", ui.bullets([
                "<b>Savings and FD interest.</b> Added to income and taxed at slab rates. Up to ₹10,000 of savings-account interest comes off under 80TTA, or up to ₹50,000 of deposit interest from age 60 under 80TTB, in the old regime only. <i>Status: this site’s savings pages, checked 2026-12-08.</i>",
                "<b>Dividends.</b> Added to income at slab rates; no deduction for interest paid on money borrowed to invest is assumed. <i>Status: this site’s dividend calculator.</i>",
                "<b>Rent received.</b> Rent less municipal tax paid, less a flat 30% for repairs, less loan interest. A loss comes off other income only in the old regime, up to ₹2 lakh a year. <i>Status: this site’s house-property pages.</i>",
                "<b>Listed shares and equity funds.</b> Short-term gains (12 months or less) at 20%. Long-term gains at 12.5% over ₹1.25 lakh a year, which is tax-free. These rates are for sales from 23 July 2024. <i>Status: tax.js and this site’s capital gains pages.</i>",
                "<b>Other assets.</b> Long-term gains at 12.5%; short-term gains and debt funds bought after 1 April 2023 at slab rates. <i>Status: this site’s capital gains pages; confirm the type of fund with the factsheet.</i>",
                "<b>ESOP or RSU.</b> The value at vest or exercise, less what you paid, is salary and is already in Form 16. The sale later is a capital gain on the sale price less that value. Foreign shares are long-term after 24 months. Some start-up employees can defer the tax. <i>Status: this site’s ESOP calculator.</i>",
                "<b>Freelance income.</b> Profit is receipts less costs. A listed profession can instead report 50% of receipts (section 44ADA, now section 58) with no books; the limit used here is ₹50 lakh of receipts. <i>Status: this site’s freelancer pages; ₹75 lakh with 5% or less in cash is not assumed.</i>",
                "<b>Crypto.</b> 30% flat on the gain after the cost of buying, no other cost, no set-off of losses, no carry forward, and 1% TDS at source. <i>Status: this site’s crypto calculator.</i>",
            ])),
            ("Questions", ui.faq([
                ("Is my data sent anywhere?", "No. The sums run in your browser. The figures are kept in this browser only, so the other planning pages can reuse them."),
                ("Does the ESOP value get counted twice?", "Only if you enter it here and your pay already includes it. Tick the box that says it is already in your pay, and it is counted once, as salary."),
                ("Why is a move worth nothing?", "Because the new regime is cheaper for you, because the limit is already used, or because the tax it would save is nil."),
            ])),
        ],
        sources=srcs,
        verified=VERIFIED,
        assume="Information, not advice. A planning aid based on what you type and on this site’s own data. Rates apply to sales from 23 July 2024. "
               "Check each figure with the Income Tax Department’s portal and see a chartered accountant before you act.",
    )]
