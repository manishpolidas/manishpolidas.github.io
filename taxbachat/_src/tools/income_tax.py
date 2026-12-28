"""Core income-tax calculators: the full income tax calculator (both regimes, every head of income), the advance
tax calculator and the interest calculator for 234A, 234B and 234C. Scripts: static/t/itax-*.js."""

import datetime

import config as C
from tools import _next_year as NY  # Budget day: next year's option and table; nothing until the block is filled

VERIFIED = "2026-12-09"

EFILE_FAQ = ("Income Tax Department e-filing portal: tax payments under the Income-tax Act, 2025 (sections 404, 408, "
             "424 and 425)", "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/tax-payments")
INT_FAQ = ("Income Tax Department: FAQs on interest under sections 423, 424, 425 and 426 of the Income-tax Act, 2025 "
           "(234A, 234B and 234C of the 1961 Act)",
           "https://www.incometaxindia.gov.in/documents/d/guest/faqs-on-interest-under-section-423-424-425-426")
MEMO = ("Memorandum explaining the Finance Bill, 2026 (Budget of 1 February 2026): changes from tax year 2026-27, "
        "among them the 31 August return date for business or professional income without an audit",
        "https://www.indiabudget.gov.in/doc/memo.pdf")
SLABS = ("e-filing portal, ITR-2 FAQs: new-regime slabs from nil to ₹4 lakh up to 30% above ₹24 lakh, and the "
         "rebate for taxable income up to ₹12 lakh", "https://www.incometax.gov.in/iec/foportal/help/all-topics/"
         "e-filing-services/itr-2/itr-2-faqs")
EPAY_FAQ = ("e-filing portal: e-Pay Tax FAQs (CRN valid 15 days; wrong payments; no refund under minor head 500)",
            "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/e-pay-tax-faq")
ITNS_FAQ = ("e-filing portal: create challan ITNS 280N FAQs (minor heads 100, 300, 400 and 500)",
            "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/create-challan-through-pan-login-itns280n-faq")
CHALLAN_FIX = ("e-filing portal: Challan Correction FAQs (assessment year within 7 days, head within 30 days, once per challan)", "https://www.incometax.gov.in/iec/foportal/help/ChallanCorrectionRequest-FAQ")
PAY_FAQ = ("e-filing portal: tax payments FAQs (choose AY 2026-27 for tax on 2025-26 income)", "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/tax-payments-faq")
# Plain checklist, not a form: see VERIFY.md, "Confirmed on the e-filing portal".
PAY_ONLINE = [
    "Use challan ITNS 280N in e-Pay Tax on the e-filing portal.",
    "Pick the right minor head: 100 for advance tax, 300 for self-assessment tax, 400 for tax on regular "
    "assessment, 500 for fees such as the late filing fee. Make one payment for each head.",
    "For tax on 2025-26 income, choose assessment year 2026-27.",
    "The CRN (the payment reference) is valid for 15 days. If you don’t pay by then, create a new one.",
    "A payment under the wrong head or year is not refunded through the portal: claim it as tax paid in your "
    "return, or ask your Assessing Officer to refund or adjust it.",
    "Paid under the wrong assessment year or head? You can fix it yourself with Challan Correction on the e-filing portal, once per challan: the assessment year within 7 days of payment, the major or minor head within 30 days (challans for AY 2020-21 onward, minor heads 100, 300 and 400). After that, ask your Assessing Officer (e-filing portal, Challan Correction FAQs).",
    "Fees paid under head 500 are not refundable.",
]

NEW_ACT = ("Income Tax Department e-filing portal: objective and scope of the Income-tax Act, 2025 (tax year, "
           "section 202 for the new regime, section 58 for presumptive tax)",
           "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/objective-and-scope-new-act")
CIRC_7 = ("CBDT Circular No. 07/2026, 28 September 2026: return due date for tax year 2025-26 (assessment year "
          "2026-27) moved from 31 October to 21 November 2026 for people whose accounts need an audit",
          "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-09/Circular-7-2026.pdf")


def _itax(ui):
    E, fld, seg, sel, chk = ui.E, ui.fld, ui.seg, ui.sel, ui.chk
    years = [("2026-27", "2026-27"), ("2025-26", "2025-26"), ("2024-25", "2024-25"), ("2023-24", "2023-24")]
    hra = ui.tool("hra-calculator", "HRA calculator")
    form = NY.with_year(
        # round 90: salary alone gives the answer. The year, age and residence are folded after it (tools.js opens a
        # fold that holds a saved, shared or profile figure); ids and defaults are unchanged.
        ui.fs("Salary",
                fld("salary", "Gross salary for the year", "Before allowances and deductions come off. Form 16 shows "
                    "it (Form 130 from 2026-27). A pension counts here too.", "15,00,000", p="salary"))
        + ui.opt("You and the year",
              sel("year", "Tax year", years, "1 April to 31 March. Tax year 2026-27 is filed in 2027.", pick="2026-27")
              + fld("age", "Your age on 31 March", "60 and 80 change the old regime", "35", p="age")
              + seg("res", "Where you live for tax", [("res", "Resident"), ("nr", "Non-resident")], p="res"),
              "Open if you are 60 or older, a non-resident, or want another year")
        + ui.opt("Allowances, professional tax and employer NPS",
                 fld("hraex", "HRA exemption", f"The tax-free part of your HRA, old regime only. The {hra} works "
                     "it out.")
                 + fld("lta", "Leave travel allowance (LTA)", "The tax-free fare for trips in India, old regime only")
                 + fld("oexempt", "Other tax-free allowances", "Children’s education, hostel and the like, old regime only")
                 + fld("pt", "Professional tax", "Up to ₹2,500 a year, old regime only")
                 + fld("enps", "Your employer’s NPS contribution", "80CCD(2), now section 124: allowed in both regimes. "
                       "It should be part of your gross salary.")
                 + fld("basic", "Basic pay plus DA for the year", "Caps employer NPS at 14% of it in the new regime and "
                       "10% in the old (14% for government staff). Blank: no cap.", p="basic")
                 + seg("emp", "Your employer", [("pvt", "Private or other"), ("govt", "Government")]))
        + ui.opt("Your home loan, and rent you receive",
                 fld("home", "Home-loan interest on the home you live in", "Old regime only, up to ₹2 lakh. The new "
                     "regime allows nothing for it.", p="home")
                 + fld("lrent", "Rent you receive from a let-out home", "For the year")
                 + fld("mtax", "Municipal tax you paid on it")
                 + fld("lint", "Home-loan interest on the let-out home", "Comes off in full in both regimes. A loss cuts "
                       "other income only in the old regime, by up to ₹2 lakh."))
        + ui.opt("Interest, dividends and other income",
                 fld("sav", "Savings account interest", "In the old regime 80TTA takes up to ₹10,000 off, or 80TTB "
                     "(both now section 153) up to ₹50,000 with deposit interest if you’re a resident aged 60 or more")
                 + fld("fd", "Interest on FDs, RDs and bonds", "From banks, the post office and companies")
                 + fld("div", "Dividends", "Taxed at your slab rate")
                 + fld("fpen", "Family pension", "Paid to the family after an employee dies. A third comes off, up to "
                       "₹25,000 in the new regime and ₹15,000 in the old.")
                 + fld("oth", "Any other income", "Taxed at your slab rate: gifts over ₹50,000 from non-relatives, "
                       "interest on a refund and the like"))
        + ui.opt("Capital gains, crypto and winnings",
                 fld("stcg111a", "Short-term gains on listed shares and equity funds", "Held 12 months or less: 20%")
                 + fld("ltcg112a", "Long-term gains on listed shares and equity funds", "Held longer: ₹1.25 lakh a year "
                       "is tax-free, then 12.5%")
                 # round 116 J3: static/t/give-back.js brings the gains back into the boxes (as it does for HRA, whose hint has the link)
                 + '<p class="small">' + ui.tool("share-capital-gains-calculator", "Work it out from your share sales") + "</p>"
                 + fld("ltcg112", "Other long-term gains", "Property, gold, unlisted shares: 12.5% without indexation")
                 + fld("ltcg112idx", "Long-term gains with indexation", "Land or buildings bought before 23 July 2024, "
                       "if 20% on the indexed gain is less (residents only)")
                 + fld("stcgslab", "Other short-term gains", "Debt funds, gold, property held 24 months or less: taxed "
                       "at your slab rate")
                 + fld("vda", "Crypto and other virtual digital assets", "30% on the gain, and no losses set off")
                 + fld("lottery", "Lottery, game-show and online-game winnings", "30%, with no tax-free amount"),
                 "Optional. Enter gains after this year’s losses.")
        + ui.opt("Business or profession",
                 fld("biz", "Profit from business or profession", "After expenses, or your presumptive profit: 6% or 8% "
                     "of turnover under 44AD, half your receipts under 44ADA"))
        + ui.opt("Deductions",
                 fld("c80", "80C, now section 123", "EPF, PPF, ELSS, life cover, tuition fees, home-loan principal and "
                     "more: up to ₹1.5 lakh")
                 + fld("nps1b", "Your own NPS, 80CCD(1B)", "Up to ₹50,000 more. Above that it counts under 80CCD(1), within the ₹1.5 lakh 80C limit")
                 + fld("d80", "Health insurance for you and your family, 80D", "Up to ₹25,000, or ₹50,000 if you or "
                       "your spouse is 60 or older")
                 + chk("spsen", "Spouse 60 or older", "Raises the limit for you and your family to ₹50,000")
                 + fld("d80p", "Health insurance for your parents, 80D", "Up to ₹25,000, or ₹50,000 if a parent is 60 "
                       "or older")
                 + chk("parsen", "A parent is 60 or older")
                 + fld("e80", "Education-loan interest, 80E", "No limit")
                 + fld("g80", "Donations you can deduct, 80G", "The deductible part, after the 50% or 100% rule and "
                       "its limits")
                 + fld("odd", "Other old-regime deductions", "80DD, 80DDB, 80U, 80EEA, 80EEB, 80GG, 80GGC and the rest (now sections 123 to 154)")
                 + fld("dboth", "Deductions both regimes allow", "Agniveer Corpus Fund (80CCH) and new employees "
                       "(80JJAA). Employer NPS goes under salary. "
                       '<span lang="en-IN">Only the Government’s Agniveer contribution goes here. Your own is for the old regime only: put it in the box above.</span>'),
                 "Optional. All but the last are for the old regime only. 80TTA and 80TTB are worked out from your "
                 "interest.")
        + ui.opt("Tax you’ve already paid",
                 fld("tds", "TDS", "On salary, from Form 16 (Form 130), and on interest, rent and the rest, from Form "
                     "26AS or the AIS")
                 + fld("tcs", "TCS", "Collected on money sent abroad, foreign tours, a car over ₹10 lakh and the like")
                 + fld("adv", "Advance tax and self-assessment tax"))
    )
    def rule(what, new, old):
        return f"<b>{what}.</b> New regime: {new}. Old regime: {old}."
    rules = ui.bullets([
        rule("Standard deduction on salary or pension", "₹75,000", "₹50,000"),
        rule("Employer’s NPS, 80CCD(2), now 124", "up to 14% of basic pay and DA", "up to 10% (14% for government staff)"),
        rule("HRA, LTA and other allowances", "taxed", "tax-free within their limits"),
        rule("Professional tax", "taxed", "up to ₹2,500 comes off"),
        rule("Interest on the home you live in, 24(b), now 22", "nothing", "up to ₹2 lakh"),
        rule("A let-out home: 30% off the rent and all the interest", "yes, but a loss can’t cut other income",
             "yes, and a loss cuts other income by up to ₹2 lakh"),
        rule("80C, 80CCD(1B), 80D, 80E, 80G, 80TTA, 80TTB, now 123 to 153", "none of them", "yes, within their limits"),
        rule("Family pension", "a third off, up to ₹25,000", "a third off, up to ₹15,000"),
        rule("Rebate, 87A, now 156 (residents)", "nil tax up to ₹12 lakh of taxable income; just above it, tax "
             "can’t exceed the income over ₹12 lakh", "nil tax up to ₹5 lakh; one rupee over and the full tax "
             "is due, with no relief"),
        rule("Tax-free slab", "₹4 lakh at any age", "₹2.5 lakh; ₹3 lakh at 60, ₹5 lakh at 80 (residents)"),
        rule("Highest surcharge", "25%", "37%, above ₹5 crore"),
    ])
    example = ui.steps([
        ("Her income", "Priya, 34, earns a gross salary of ₹18 lakh, with ₹1,20,000 of HRA exemption and ₹2,500 of "
                       "professional tax. She has ₹40,000 of FD interest, pays ₹2 lakh of interest on the flat she "
                       "lives in, and claims ₹1.5 lakh under 80C and ₹25,000 under 80D. Her employer cut ₹1,40,000 TDS."),
        ("New regime", "₹18,00,000 − ₹75,000 standard deduction + ₹40,000 interest = ₹17,65,000. Tax: ₹20,000 + "
                       "₹40,000 + ₹60,000 on the slabs to ₹16 lakh, and 20% of ₹1,65,000 = ₹33,000, so ₹1,53,000. "
                       "With 4% cess: <strong>₹1,59,120</strong>."),
        ("Old regime", "₹18,00,000 − ₹1,20,000 HRA − ₹2,500 professional tax − ₹50,000 = ₹16,27,500. Less ₹2 lakh "
                       "home-loan interest, plus ₹40,000 interest, less ₹1,75,000 of deductions = ₹12,92,500. Tax: "
                       "₹12,500 + ₹1,00,000 + 30% of ₹2,92,500 = ₹2,00,250. With cess: <strong>₹2,08,260</strong>."),
        ("Why the new regime wins", "Her old-regime deductions and exemptions come to ₹4,97,500. At her income the "
                                    "old regime would win only once they passed ₹6,55,000: ₹1,57,500 more."),
        ("What’s left to pay", "₹1,59,120 − ₹1,40,000 TDS = ₹19,120, paid as self-assessment tax before she files."),
    ])
    return dict(
        slug="income-tax-calculator", rbar=True,
        group="tax",
        order=5,
        name="Income tax calculator",
        blurb="Your tax in both regimes from every kind of income, which regime wins and why, and what’s left to pay.",
        keywords=["income tax", "tax calculator", "old regime", "new regime", "salary", "capital gains", "refund",
                  "tax payable", "80c", "hra", "house property", "2026-27", "itr"],
        h1="Income tax calculator",
        lede="Add your salary and any other income, and see your tax for the year in the new and old regimes side by "
             "side: which one costs less, why, and what you still owe after TDS. Covers 2023-24 to 2026-27.",
        form=form,
        scripts=["t/itax-lib.js", "t/give-back.js"],
        script="t/itax-income.js",
        example={"salary": "1800000", "hraex": "120000", "pt": "2500", "home": "200000", "fd": "40000",
                 "c80": "150000", "d80": "25000", "tds": "140000"},
        layout="stack",
        assume="For an individual, with figures for the whole year. Gains are after this year’s losses. Interest "
               "for paying late, losses brought forward, agricultural income and the ₹7.5 lakh ceiling on employer "
               "retirement contributions are left out.",
        next=[("tax-saving-plan", "Plan your tax saving"), ("which-itr-form", "Which ITR form?"), ("advance-tax-calculator", "Work out your advance tax")],
        related=["choose-the-cheaper-regime", "standard-deduction", "rebate-87a-new-regime", "hra-exemption",
                 "section-80c", "employer-nps-contribution", "home-loan-interest-24b",
                 "house-property-loss-against-salary", "savings-interest-80tta", "ltcg-exemption-on-shares",
                 "file-on-time-to-keep-old-regime", "check-ais-and-form-26as"],
        sections=[
            ("How it works", ui.steps([
                ("Add up your income, head by head", "Salary, house property, interest and other sources, capital "
                 "gains, and business or profession. Each has its own rules for what comes off."),
                ("Take off what each regime allows", "The new regime allows the ₹75,000 standard deduction and your "
                 "employer’s NPS contribution. The old regime allows ₹50,000, plus HRA, 80C, 80D, home-loan interest "
                 "and the rest."),
                ("Work out the tax", "Slab rates on ordinary income, special rates on gains, crypto and winnings, "
                 "then the rebate, any surcharge, and 4% cess."),
                ("Compare and choose", "The new regime is the default. With no business income you can pick the old "
                 "one each year, in a return filed by the due date."),
                ("Take off what you’ve paid", "TDS, TCS and advance tax. What’s left is due before you file; if "
                 "you’ve paid more, the rest comes back as a refund."),
            ])),
        ] + NY.section(ui) + [
            ("A worked example", example),
            ("What each regime allows", f"<p>Section numbers are from the Income-tax Act, 1961, with the new numbers "
             f"in the Income-tax Act, 2025 where they help.</p>{rules}"),
            ("Common mistakes", ui.bullets([
                "<b>Using take-home pay.</b> Start from gross salary: the figure before TDS, PF and allowances come "
                "off.",
                "<b>Leaving out interest.</b> Savings and FD interest is taxed every year, whether or not the bank "
                "cut TDS. Check the AIS.",
                "<b>Claiming 80TTA on FD interest.</b> 80TTA is for savings accounts only. At 60, residents get "
                "80TTB, which covers deposits too.",
                "<b>Counting your employer’s PF in 80C.</b> Only your own contribution counts.",
                "<b>Expecting HRA or 80C in the new regime.</b> They count only in the old one.",
                "<b>Thinking ₹12 lakh is always tax-free.</b> The rebate doesn’t cover gains taxed at special rates, "
                "and non-residents don’t get it.",
                "<b>Filing late.</b> With no business income, a late return is taxed in the new regime, so the old "
                "regime’s deductions are lost.",
            ])),
            ("Questions", ui.faq([
                ("Which regime should I choose?", "The one with less tax: the calculator shows both and says why one "
                 "wins. With salary and no business income you can choose afresh each year in your return, whatever "
                 "you told your employer."),
                ("How much do I need to claim for the old regime to win?", "It depends on your income. The calculator "
                 "works out the point at which the two cost the same, for your numbers, and how far you are from it."),
                ("Why isn’t my tax nil when my taxable income is under ₹12 lakh?", "The rebate covers tax at slab "
                 "rates only, not tax on capital gains at special rates, crypto or winnings, and only for residents."),
                ("Do I need to pay advance tax?", "If the tax left after TDS and TCS is ₹10,000 or more, yes, in "
                 f"instalments through the year. The {ui.tool('advance-tax-calculator', 'advance tax calculator')} "
                 "works out what’s due when."),
                ("What does this calculator leave out?", "Losses brought forward from earlier years, agricultural "
                 "income, income of your spouse or child added to yours, relief for salary arrears and foreign tax "
                 f"credit, and interest for paying late (see the {ui.tool('interest-234-calculator', 'interest calculator')})."),
                ("When should I see a chartered accountant?", "If you run a business or profession with books, have "
                 "foreign income or assets, large capital gains or losses, are a non-resident using a tax treaty, or "
                 "have a notice from the department."),
            ])),
            ("Related calculators", ui.bullets([
                ui.tool("old-vs-new", "Old vs new regime calculator") + ": salary only, with the break-even table",
                ui.tool("income-tax-slab-calculator", "Income tax slab calculator") + ": your tax slab by slab",
                ui.tool("salary-simulator", "Salary tax-saving simulator") + ": the most you can save on a salary",
                ui.tool("advance-tax-calculator", "Advance tax calculator") + ": what to pay by each due date",
                ui.tool("refund-estimator", "Refund estimator") + " and " + ui.tool("which-itr-form", "which ITR form"),
                ui.tool("share-capital-gains-calculator", "Share capital gains calculator") + " and "
                + ui.tool("home-loan-tax-calculator", "home loan tax calculator"),
            ])),
        ],
        sources=[SLABS, MEMO, EFILE_FAQ, NEW_ACT, C.NPS_80CCE],
        verified=VERIFIED,
    )


def _you(ui, small=""):
    return (ui.fld("age", "Your age on 31 March", small or "Residents 60 or older with no business income pay no advance "
                   "tax", "40", p="age")
            + ui.seg("res", "Where you live for tax", [("res", "Resident"), ("nr", "Non-resident")], p="res")
            + ui.sel("bt", "Income from a business or profession", [("no", "No"), ("yes", "Yes"),
                     ("pres", "Yes, presumptive")], "Presumptive means 44AD or 44ADA (now section 58): all of it is paid in one go by "
                     "15 March"))


INSTALMENTS = [["15 June", "15%", "12%", "3 months"], ["15 September", "45%", "36%", "3 months"],
               ["15 December", "75%", "75%", "3 months"], ["15 March", "100%", "100%", "1 month"]]


# Round 63: a gain, dividend or winnings late in the year. A collapsed panel with its own inputs (lg_*), worked out
# by static/t/itax-advance.js with the interest calculator's rule for later gains (TB.itax.i234c, `later`). Section
# 425(4) of the Income-tax Act, 2025, Gazette p. 448 (not changed by the Finance Act, 2026, which amends only 425(5)(f)).
LATE_KINDS = [("eq_st", "Short-term gain on listed shares or equity funds"),
              ("eq_lt", "Long-term gain on listed shares or equity funds"),
              ("lt", "Long-term gain on property, gold or other assets"),
              ("st", "Other short-term gain, taxed at your slab rate"),
              ("div", "Dividend"),
              ("win", "Lottery, game-show, puzzle, race or betting winnings")]


def _late_gain(ui):
    fld = ui.fld
    tops = [(str(p), f"{p}%") for p in range(30, -1, -5)]
    # In English on every language version for now (lang="en-IN": read as English, not counted as untranslated).
    return '<div lang="en-IN">' + ui.opt(
        "A gain or dividend after 15 December",
        '<p class="small">Sold shares or property, won a prize or got a dividend late in the year? See the advance '
        "tax to pay on it, and by when, so no interest for deferring advance tax is charged on it.</p>"
        + ui.sel("lg_kind", "What it is", LATE_KINDS)
        + fld("lg_amt", "The amount", "The gain, not the sale price; or the dividend or winnings")
        + ui.date("lg_date", "Date you received it", "Blank: today")
        + fld("lg_tds", "TDS on it", "Tax already deducted from it, such as on winnings. Blank: none")
        + ui.sel("lg_rate", "Your top slab rate", tops, "Only for a dividend or other short-term gain, when you typed in "
                 "your tax. From your income, the tax on it is worked out exactly.", pick="30")
        + '<div id="lgout" class="lgout" aria-live="polite" hidden></div>'
        + '<p class="small">Section 425(4) of the Income-tax Act, 2025 (234C of the 1961 Act): no interest for a '
          "shortfall from capital gains, winnings under section 2(49)(n), dividends or new business income if the tax on "
          "it is paid “in any of the remaining instalments of advance tax, if any, or by the 31st day of March of the tax "
          "year” (Gazette of India, p. 448).</p>",
        # round-100 G9: the date moves on by itself after 15 March and after 31 March
        "Optional" + ui.until(C.DEADLINES["mar15"]["iso"], ": what to pay by 15 March")
        + f'<span data-from="{_after(C.DEADLINES["mar15"]["iso"])}" data-until="{C.DEADLINES["mar31"]["iso"]}" hidden>: what to pay by 31 March</span>') + "</div>"


# ---- BEGIN round-100 G9: one easy question first. It only picks which boxes show (static/t/itax-advance.js show()); no sum
# reads it. In English only: a page in another language hides it and keeps every box in view, as before. A box that holds a
# figure always shows. The dates: section 408(1), "The whole amount of such advance tax" on or before 15 March; 408(3), an
# amount paid "on or before the 31st March, shall be treated as advance tax paid during the financial year" (Gazette p. 434).
def _after(iso):
    return (datetime.date.fromisoformat(iso) + datetime.timedelta(days=1)).isoformat()


def _aim(ui):
    m15, m31 = C.DEADLINES["mar15"], C.DEADLINES["mar31"]
    small = (ui.until(m15["iso"], f"All of the year’s advance tax is due by {m15['long']}")
             + f'<span data-from="{_after(m15["iso"])}" data-until="{m31["iso"]}" hidden>15 March has passed. Tax paid by {m31["long"]} still counts as advance tax</span>'
             + f'<span data-from="{_after(m31["iso"])}" hidden>Tax year {C.TAX_YEAR} has ended. What is left is now paid as self-assessment tax</span>')
    return ('<div data-aim-q lang="en-IN">'
            + ui.seg("aim", "What do you want to know?", [("pay", "What to pay now"), ("late", "I missed a date"), ("gain", "I made a late gain")],
                     small).replace(' data-seg=', ' data-nosave data-seg=')  # asked afresh each visit
            + "</div>")


def _if(when, inner):
    return f'<div data-aim="{when}">{inner}</div>'
# ---- END round-100 G9


def _advance(ui):
    fld, seg = ui.fld, ui.seg
    form = (
        _aim(ui)  # round-100 G9
        + ui.fs("Your tax for the year",
              seg("how", "Your tax", [("tax", "I know it"), ("inc", "From my income")])
              + '<div id="itax-tq">'
              + fld("tax", "Your tax for the year", "With surcharge and 4% cess, before TDS. The income tax calculator "
                    "works it out.", "2,50,000")
              + '</div><div id="itax-iq" hidden>'
              + seg("regime", "Regime", [("new", "New"), ("old", "Old")], p="regime")
              + fld("salary", "Gross salary", "For the year", p="salary")
              + fld("biz", "Profit from business or profession", "After expenses, or your presumptive profit")
              + fld("other", "Interest, rent and other income", "Rent after its 30% deduction")
              + fld("ded", "Deductions", "Old regime: 80C, 80D, home-loan interest and the rest (now sections 22 and "
                    "123 to 154). Either regime: your employer’s NPS.")
              # round 89: the rarer kinds of income are folded away (tools.js opens a fold that holds a saved or shared figure)
              + ui.opt("Capital gains, crypto and winnings", fld("div", "Dividends")
              + fld("stcg111a", "Short-term gains on shares and equity funds", "20%")
              + fld("ltcg112a", "Long-term gains on shares and equity funds", "12.5% over ₹1.25 lakh")
              + fld("ltcg112", "Other long-term gains", "12.5%")
              + fld("ltcg112idx", "Long-term gain on land or a building, taxed at 20% with indexation",
                    "Bought before 23 July 2024, if 20% on the indexed gain is less (residents only). Enter that gain "
                    "here, not in the 12.5% box.")
              + fld("vda", "Crypto gains and winnings", "30%"))
              + "</div>")
        + ui.fs("TDS and TCS",
                fld("tds", "TDS and TCS for the whole year", "What your employer, bank and others deduct or collect. "
                    "It comes off before advance tax."))
        # round 89: one total is enough for the next payment; the dated boxes, folded, win over it when filled.
        + _if("pay|gain", ui.fs("Advance tax you’ve paid",
                fld("paid", "Paid so far", '<span lang="en-IN">All your advance tax payments for 2026-27, added up. '
                    "Blank: none</span>")))
        + ui.opt("You", _you(ui), "Residents 60 or older with no business income pay no advance tax")
        + _if("late", ui.opt("Advance tax you’ve paid", '<p class="small" lang="en-IN">Optional: gives the exact interest for a late '
                 "payment. If you fill any box here, these are used in place of the total above.</p>"
                + fld("p1", "By 15 June 2026") + fld("p2", "16 June to 15 September 2026")
                + fld("p3", "16 September to 15 December 2026") + fld("p4", "16 December 2026 to 15 March 2027")
                + fld("p5", "16 to 31 March 2027"),
                "Put each payment in the window you made it in. Leave the rest blank."))
        + _if("gain", _late_gain(ui))
    )
    sched = ui.table(["Pay by", "Share of the year’s advance tax, in all", "No interest if you’ve paid at least",
                      "Interest on a shortfall"], INSTALMENTS)
    return dict(
        slug="advance-tax-calculator", rbar=True,
        group="tax",
        also=["business", "invest"],
        order=10,
        name="Advance tax calculator",
        blurb="What to pay by 15 June, September, December and March, what you’re short and the interest it costs.",
        keywords=["advance tax", "234c", "234b", "instalment", "15 december", "15 march", "self assessment",
                  "freelancer", "capital gains", "due date", "425", "408"],
        h1="Advance tax calculator",
        lede="Enter your tax for the year, or your income, and what you’ve paid so far. See what’s due by the next "
             "date, what you were short at the dates gone by and the interest that costs, and put the dates in your "
             "calendar. For tax year 2026-27.",
        form=form,
        scripts=["t/itax-lib.js"],
        script="t/itax-advance.js",
        example={"tax": "250000", "tds": "100000", "p1": "22500"},
        assume="Assumes your estimate of the year’s tax is right; if your income changes, work it out again and adjust "
               "the next instalment.",
        css=".itax-cal{margin:16px 0 0}.itax-cal small{display:block;margin-top:6px;font-size:13px;color:var(--muted)}"
            ".lgout{margin:12px 0;padding:12px 14px;border:1px solid var(--line);border-radius:var(--r)}.lgout p{margin:6px 0}"
            ".lgout dl{margin:8px 0}",
        next=[("advance-tax-payment-log", "Log your advance tax payments"), ("interest-234-calculator", "Interest for paying late"), ("income-tax-calculator", "Income tax calculator")],
        related=["advance-tax", "advance-tax-by-15-march", "no-advance-tax-for-seniors",
                 "one-advance-tax-payment-for-presumptive-tax", "pay-self-assessment-tax-before-filing",
                 "presumptive-tax-for-professionals"],
        sections=[
            ("How it works", ui.steps([
                ("Work out the year’s tax", "From all your income: salary, business, interest, rent and capital "
                 "gains. Then take off the TDS and TCS you expect for the whole year."),
                ("Check you need to pay", "Advance tax is due only if what’s left is ₹10,000 or more. Residents aged "
                 "60 or more with no business or professional income don’t pay it at all."),
                ("Pay in instalments", "15% of it by 15 June, 45% by 15 September, 75% by 15 December and all of it "
                 "by 15 March, each counting what you’ve paid before."),
                ("See what a shortfall costs", "Interest of 1% a month for three months on what you were short at each "
                 "of the first three dates, and for one month at 15 March."),
            ])),
            ("The rules for 2026-27", sched + ui.bullets([
                "<b>Who pays.</b> Anyone whose tax for the year, less TDS and TCS, is ₹10,000 or more: section 208 of "
                "the 1961 Act, now section 404 of the Income-tax Act, 2025. The e-filing portal says the threshold "
                "hasn’t changed.",
                "<b>The dates.</b> 15 June 2026, 15 September 2026, 15 December 2026 and 15 March 2027, under section "
                "211, now 408.",
                "<b>Presumptive income.</b> With income under 44AD or 44ADA (now section 58), all of it is due in one "
                "go by 15 March 2027 (section 408(2)).",
                "<b>Seniors.</b> A resident aged 60 or more at any time in the year, with no business or professional "
                "income, pays no advance tax.",
                "<b>Late in March.</b> Tax paid by 31 March still counts as advance tax for the 90% test, though 1% "
                "interest for the March instalment still applies.",
                "<b>Gains and windfalls.</b> Tax on capital gains, dividends, lottery or online-game winnings, or new "
                "business income, can go in the instalments after it arises, with no interest for the earlier dates.",
                "<b>Interest.</b> Short instalments cost interest under 234C (now 425). Under 90% paid by 31 March, "
                "234B (now 424) adds 1% a month from 1 April until you pay. Work out both with the "
                + ui.tool("interest-234-calculator", "interest calculator") + ".",
            ])),
            ("How to pay tax online", ui.bullets(PAY_ONLINE) + "<p class=\"small\">From the e-filing portal’s FAQs on e-Pay "
             "Tax, challan ITNS 280N, tax payments and Challan Correction, read 17 December 2026. Listed under sources below.</p>"),
            ("A worked example", ui.steps([
                ("The year’s tax", "Meera’s tax for 2026-27 comes to ₹2,50,000. Her employer will deduct ₹1,00,000 as "
                 "TDS on salary; the rest is tax on rent and capital gains. So ₹1,50,000 is due as advance tax."),
                ("The instalments", "₹22,500 by 15 June (15%), ₹67,500 by 15 September, ₹1,12,500 by 15 December and "
                 "₹1,50,000 by 15 March, in all."),
                ("What she paid", "₹22,500 in June, and nothing since. At 15 September she had paid 15%, under the 36% "
                 "that avoids interest, so she was ₹45,000 short: ₹45,000 × 1% × 3 = ₹1,350 of interest."),
                ("What’s next", "To reach 75% by 15 December she pays ₹90,000, then ₹37,500 by 15 March."),
            ])),
            ("Questions", ui.faq([
                ("My employer deducts TDS. Do I still need to pay advance tax?", "Only if your tax for the year, less "
                 "all TDS and TCS, is ₹10,000 or more: usually because of interest, rent, capital gains or freelance "
                 "income your employer doesn’t know about. You can also ask your employer to deduct more instead."),
                ("Do I pay advance tax on capital gains?", "Yes. Pay the tax on a gain in the next instalment after you "
                 "make it; if it comes after 15 March, by 31 March."),
                ("What if my income changes during the year?", "Work out the year’s tax again and pay the new share by "
                 "the next date. Interest for earlier dates is worked out on the tax you finally owe, so paying a "
                 "little extra early is the safe side."),
                ("I missed a date. What now?", "Pay as soon as you can. The interest for a missed instalment is fixed "
                 "at three months whatever day you pay, so catch up by the next date to keep the next one from adding "
                 "more."),
                ("How do I pay?", "Through e-Pay Tax on the e-filing portal, choosing advance tax and tax year 2026-27. "
                 "Keep the challan: you enter it in your return."),
            ])),
        ],
        sources=[EFILE_FAQ, INT_FAQ, EPAY_FAQ, ITNS_FAQ, PAY_FAQ, CHALLAN_FIX, NEW_ACT],
        verified=VERIFIED,
    )


def _interest(ui):
    fld, seg, sel, date = ui.fld, ui.seg, ui.sel, ui.date
    later = lambda i, w: fld(f"g{i}", f"Tax on those that came {w}")
    # round-110 I23: the tax, the TDS and the filing date; what was paid, and when, is folded with what we assume. Every box keeps
    # its name and default, and a fold that holds a figure opens by itself (openFilled in static/tools.js).
    form = (
        ui.fs("Your tax",
              sel("year", "Tax year", [("2026-27", "2026-27"), ("2025-26", "2025-26")], "Tax year 2026-27 is filed in 2027",
                  pick="2026-27")
              + fld("tax", "Total tax for the year", "The total tax in your return, or from the income tax calculator: after the "
                    "rebate, with surcharge and 4% cess", "1,50,000")
              + fld("tds", "Tax already deducted (TDS and TCS)", "From Form 26AS or the AIS. Add any relief for "
                    "salary arrears or foreign tax")
              + date("filed", "Date you filed, or will file", "Blank: on the due date"))
        + ui.opt("Advance tax you paid, by date",
                "<p>Put each payment in the window you made it in. Leave the rest blank.</p>"
                + fld("p1", "By 15 June") + fld("p2", "16 June to 15 September") + fld("p3", "16 September to 15 December")
                + fld("p4", "16 December to 15 March") + fld("p5", "16 to 31 March"),
                "We count none unless you add it")
        + ui.opt("Tax you paid after 31 March, and your due date",
                fld("sat", "Self-assessment tax you paid", "The tax part only, not interest or fee")
                + date("satd", "Date you paid it", "Blank: the day you file")
                + date("due", "Due date of your return", "Blank: 31 July after the year, or 31 August if you have "
                       "business income (set under Age, residence and business, below) and no audit. With an audit, 31 October "
                       "(21 November 2026 for 2025-26)."),
                "We count none, and the usual due date")
        + ui.opt("Age, residence and business", _you(ui, "Residents 60 or older with no business income owe no 234B or 234C"),
                 "Seniors and presumptive income pay less")
        + ui.opt("Gains, dividends or winnings later in the year",
                 later(2, "16 June to 15 September") + later(3, "16 September to 15 December")
                 + later(4, "16 December to 15 March") + later(5, "16 to 31 March"),
                 "Optional. No 234C on tax on capital gains, dividends, lottery or online-game winnings, or new "
                 "business income, for the instalments before it came, if you paid it in a later one or by 31 March.")
    )
    kinds = ui.table(
        ["Interest for", "When it applies", "On what", "For how long"],
        [["Filing late: 234A, now 423", "You file after the due date", "Tax still unpaid on the due date",
          "From the day after the due date to the day you file"],
         ["Too little advance tax: 234B, now 424", "Advance tax paid by 31 March is under 90% of the tax after TDS and TCS",
          "The tax after TDS, TCS and advance tax", "From 1 April to the day you pay it"],
         ["Late instalments: 234C, now 425", "Paid less than 12%, 36%, 75% or 100% of the tax after TDS and TCS by 15 June, "
          "September, December or March", "The shortfall against 15%, 45%, 75% or 100%",
          "Three months for each of the first three dates, one for March"]])
    return dict(
        slug="interest-234-calculator",
        group="tax",
        also=["filing"],
        order=15,
        name="Interest calculator: 234A, 234B and 234C",
        blurb="The interest for filing late, paying under 90% as advance tax and short instalments, from your dates.",
        keywords=["234a", "234b", "234c", "423", "424", "425", "interest", "late return", "belated return",
                  "advance tax", "self assessment tax", "penalty"],
        h1="Interest on late tax: 234A, 234B and 234C (now 423, 424 and 425)",
        lede="Enter your tax, your TDS and the day you file. See the interest for filing late, for too little advance tax and "
             "for late instalments, and how to stop it growing.",
        form=form,
        scripts=["t/itax-lib.js"],
        script="t/itax-234.js",
        example={"tax": "200000", "tds": "50000", "filed": "2027-10-15"},
        assume="Assumes one self-assessment payment and that the tax you enter is the tax on the income in your return.",
        related=["pay-self-assessment-tax-before-filing", "advance-tax", "advance-tax-by-15-march",
                 "belated-return-2025-26", "no-advance-tax-for-seniors", "one-advance-tax-payment-for-presumptive-tax"],
        sections=[
            ("The three kinds of interest", kinds + "<p>Each is simple interest at 1% a month. They add up: a late "
             "return with too little advance tax pays 234A and 234B for the same months. For tax year 2026-27 they are "
             "sections 423, 424 and 425 of the Income-tax Act, 2025; for 2025-26, sections 234A, 234B and 234C of the "
             "1961 Act.</p>"),
            ("Counting months and rounding", ui.bullets([
                "<b>Part of a month is a whole month.</b> Due 31 July and filed on 1 August is one month; filed on 1 "
                "September, two.",
                "<b>234B starts on 1 April.</b> Paid on 31 July, that’s four months; on 1 August, five.",
                "<b>Amounts are rounded down to ₹100</b> before the 1% is worked out, so ₹22,599 counts as ₹22,500.",
                "<b>The 12% and 36% rule.</b> If you paid at least 12% by 15 June, or 36% by 15 September, there’s no "
                "interest for that date. Below it, interest is on the full gap to 15% or 45%.",
                "<b>Tax paid by the due date</b> stops 234A here, even if you file late. 234B stops on the day you pay. Section 423(4)(d) lists "
                "advance tax, TDS, TCS and tax reliefs as tax paid, and does not name self-assessment tax, so the department’s 234A could be higher.",
            ])),
            ("A worked example", ui.steps([
                ("The tax", "Arjun’s tax for 2026-27 is ₹1,00,000, with no TDS and no advance tax. He pays ₹60,000 on "
                 "31 July 2027, the due date, and files on 31 December 2027 with the rest."),
                ("234C", "₹15,000 × 3% + ₹45,000 × 3% + ₹75,000 × 3% + ₹1,00,000 × 1% = ₹450 + ₹1,350 + ₹2,250 + "
                 "₹1,000 = ₹5,050."),
                ("234B", "₹1,00,000 × 1% × 4 months (April to July) = ₹4,000, then ₹40,000 × 1% × 5 months (August to "
                 "December) = ₹2,000: ₹6,000."),
                ("234A", "₹40,000 was still unpaid on 31 July, the due date. ₹40,000 × 1% × 5 months (August to December) = ₹2,000."),
                ("In all", "₹13,050 of interest, plus the late fee under 234F (now section 428)."),
            ])),
            ("How to stop the interest growing", ui.bullets([
                "Pay what’s left as soon as you know it: 234B grows every month until you do.",
                "Pay in full by the due date even if you can’t file yet: that should stop 234A.",
                "Catch up a missed instalment by the next date, so the next one isn’t short too.",
                "Check the TDS and TCS in Form 26AS and the AIS: credit you’ve missed lowers all three.",
                "Seniors without business income owe no 234B or 234C: tell the department your age in the return.",
            ])),
            ("Questions", ui.faq([
                ("Is this a penalty?", "No. It’s interest for having the government’s money late, at 1% a month. "
                 f"The late fee under 234F is separate: see the "
                 f"{ui.tool('late-filing-fee-calculator', 'late filing fee calculator')}."),
                ("I’m salaried. Can this apply to me?", "Yes, if tax beyond your TDS, on interest, rent or gains, came "
                 "to ₹10,000 or more and you didn’t pay advance tax. The "
                 f"{ui.tool('advance-tax-calculator', 'advance tax calculator')} plans this year’s."),
                ("How do I pay the interest?", "With your self-assessment tax, through e-Pay Tax on the e-filing "
                 "portal. The challan has separate boxes for tax, interest and fee."),
                ("The department’s figure is different. Why?", "It works interest to the date it processes your "
                 "return if tax is still unpaid, and it applies each payment to fee and interest first. A small "
                 "difference is normal; a big one is worth a rectification request."),
                ("When should I see a chartered accountant?", "For an updated return, a reassessment, income from a "
                 "partnership firm, or several payments on different dates you want worked exactly."),
            ])),
        ],
        sources=[INT_FAQ, EFILE_FAQ, MEMO, CIRC_7, NEW_ACT],
        verified=VERIFIED,
    )


def tools(ui):
    return [_itax(ui), _advance(ui), _interest(ui)]
