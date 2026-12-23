"""Freelancer rate calculator: from the take-home a freelancer wants for a year back to the fee to charge an hour, a day,
a month and a year. Script: static/t/biz-rate.js, with t/biz-common.js (TB.biz.freelance, the engine the freelancer tax
calculator uses too) and t/audit-rule.js (TB.auditRule, the 50% scheme's limits and the audit test). See _src/TOOLS.md.

Read on 2026-12-23 in the Gazette text of the Income-tax Act, 2025 (Gazette of India, 21 August 2025):
  - section 58(2), Table Sl. No. 3, Gazette page 90: "Specified profession as referred to in section 62(4)" ...
    "(a) Does not exceed fifty lakh rupees; or (b) does not exceed seventy-five lakh rupees, where the amount or
    aggregate of amounts received in cash does not exceed 5% of the gross receipts" ... "50% of the gross receipts or
    profit claimed to have been actually earned, whichever is higher." The Finance Act, 2026 (section 40) omits only
    58(11)(a)(i), so this is unchanged.
  - section 58(3), Gazette page 90: an assessee who claims profits "lower than the profits or gains computed in the
    manner mentioned in column E" and "whose total income exceeds the maximum amount which is not chargeable to tax"
    shall "keep and maintain such books of account ... (section 62)" and "get the accounts audited ... (section 63)".
  - section 404, Gazette page 432: advance tax is payable "where the amount of such tax payable during that year ... is
    ₹10000 or more".
  - section 408(1) and (2), Gazette page 434: four instalments, 15%, 45%, 75% and the whole by 15 June, September,
    December and March; "An assessee, who declares profits and gains as per the provisions of section 58(2) (Table: Sl.
    No. 1 or 3), shall pay the whole amount of advance tax ... on or before the 15th March."
GST: the 18% rate for most professional services and the ₹20 lakh (₹10 lakh in four states) registration limit for
services are the figures the site's GST pages use (tools/gst_basics.py). The CBIC rate page and the GST portal's help
page load their figures by script and could not be read here on 2026-12-23, so the page says to check the rate."""

from tools import business_tax as BT
from tools import gst_basics as GB

VERIFIED = "2026-12-23"

ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 58(2) Table Sl. No. 3 and 58(3) (Gazette page 90), "
       "section 404 (Gazette page 432) and section 408 (Gazette page 434)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")


def tools(ui):
    fld, seg, sel, fs, opt = ui.fld, ui.seg, ui.sel, ui.fs, ui.opt
    tool = ui.tool
    states = [("", "Pick your state")] + sorted(ui.C.STATES.items(), key=lambda x: x[1])

    def k(kinds, inner):
        return f'<div class="biz-k" data-k="{kinds}">{inner}</div>'

    form = (
        fs("What you want to keep",
           fld("want", "Take-home you want for the year", "After income tax and your business costs, before any GST", "25,00,000")
           + fld("cost", "Business costs for the year", "Work share of rent, internet, software, equipment, travel, an "
                 "accountant. Leave blank if none", "2,00,000"))
        + fs("Your working year",
             fld("days", "Billable days a year", "Days you can bill, after weekends, holidays, leave, sick days and time "
                 "spent finding work. Blank: 200", "200")
             + fld("hrs", "Billable hours a day", "Hours you can charge for, not hours at the desk. Blank: 6", "6", dec=True))
        + fs("How you are taxed",
             seg("route", "Tax route", [("pres", "50% scheme"), ("books", "Actual profit")],
                 "50% scheme: half your fees are taxed and no books are needed; for listed professions such as IT, "
                 "engineering, law, medicine, accountancy and technical consultancy (section 58, the old 44ADA). Actual "
                 "profit: fees less your costs, with books")
             + seg("regime", "Regime", [("best", "The cheaper one"), ("new", "New"), ("old", "Old")])
             + seg("tdsr", "TDS your Indian clients cut", [("10", "10%"), ("2", "2%"), ("0", "None")],
                   "10% on professional fees, 2% on technical services (section 393, the old 194J). Pick None for "
                   "foreign clients"))
        + fs("GST",
             seg("gst", "Are you registered for GST?", [("no", "No"), ("yes", "Yes")])
             + k("yes", fld("grate", "GST rate on your fee, %", "18% for most professional services; check yours. "
                            "Blank: 18", "18", dec=True))
             + sel("state", "Your state, for the registration limit", states, p="state"))
        + opt("Other income, deductions and more",
              fld("intr", "Other income for the year", "Interest, rent after its 30% deduction, and the rest. The "
                  "take-home above is from freelancing only")
              + fld("ded", "Deductions, old regime only", "80C, 80D and the rest (now sections 123 to 154)")
              + fld("age", "Your age on 31 March 2027", "Over 60 or 80 changes the old regime only", "30", p="age")
              + fld("cashp", "Share of fees received in cash, %", "Over 5% lowers the 50% scheme’s limit from ₹75 lakh "
                    "to ₹50 lakh", "0", dec=True))
    )
    css = ".biz-k[hidden]{display:none!important}"

    return [dict(
        slug="freelancer-rate-calculator",
        group="business", also=["tax"], order=11,
        name="Freelancer rate calculator",
        title="Freelancer rate calculator: the hourly, daily and monthly fee for your take-home",
        desc="Work back from the take-home you want to the fee to charge an hour, a day and a month, after costs and income tax.",
        blurb="From the take-home you want to the fee to charge an hour, a day and a month, after costs and income tax.",
        keywords=["freelance rate", "hourly rate", "day rate", "consultant fee", "how much to charge", "freelancer pricing",
                  "44ada", "take-home", "billable hours", "gst on fees", "rate card"],
        who=["biz"],
        h1="Freelancer rate calculator",
        lede="Enter the take-home you want for a year, your business costs and the days and hours you can bill. See the fee "
             "to charge an hour, a day and a month so that, after income tax on the 50% presumptive scheme or your actual "
             "profit, you keep what you wanted, with GST on top if you are registered.",
        form=form,
        script="t/biz-rate.js",
        scripts=("t/biz-common.js", "t/audit-rule.js"),
        css=css,
        data=dict(ne4=GB.GROUPS["ne4"]),
        out_title="What to charge",
        empty="Enter the take-home you want for a year to see the fee to charge.",
        example={"want": "2500000", "cost": "200000", "days": "200", "hrs": "6", "route": "pres", "regime": "best",
                 "tdsr": "10", "gst": "no"},
        rbar=True,
        next=[("freelancer-tax-calculator", "Check the tax on this fee"), ("business-cash-flow-planner", "Plan the tax to set aside each month"),
              ("advance-tax-calculator", "Work out your advance tax")],
        related=["presumptive-tax-for-professionals", "home-office-costs-for-freelancers", "one-advance-tax-payment-for-presumptive-tax",
                 "gst-registration-threshold", "export-services-under-lut", "lower-tds-certificate"],
        assume="Assumes you are a resident individual, that the take-home, costs and fees are for tax year 2026-27, and that "
               "every billable hour is paid. Take-home is your fees less your costs and the income tax your fees add; GST "
               "is not part of it. TDS is a credit, not a cost.",
        sections=[
            ("How the fee is found", ui.steps([
                ("Tax on any fee", "For a fee, the page works out your profit on the route you pick (half the fee on the 50% "
                 "scheme, or the fee less your costs) and the income tax on it in the regime you pick, with the same engine "
                 f"as the {tool('freelancer-tax-calculator', 'freelancer tax calculator')}, including the ₹12 lakh rebate in "
                 "the new regime and marginal relief."),
                ("Take-home", "The fee less your costs less that tax. If you have other income, only the extra tax your fees "
                 "add is counted."),
                ("Working backwards", "It tries fees from nothing upwards, halving the gap each time (bisection), until it "
                 "finds the smallest whole-rupee fee that leaves your take-home. Enter that fee in the freelancer tax "
                 "calculator and you get the same take-home."),
                ("Per hour, day and month", "The yearly fee divided by your billable hours, days and 12, rounded up to the rupee."),
                ("GST and TDS", "If you are registered, GST goes on top of the fee, and the client pays it. TDS your Indian "
                 "clients cut is part of your fee, paid to the government for you: it counts against your tax."),
            ])),
            ("A worked example", "<p>Ravi, a software consultant, wants ₹25 lakh a year after tax, and his work costs ₹2 "
             "lakh a year. He can bill 200 days of 6 hours, 1,200 hours a year, and uses the 50% scheme in the new regime.</p>" + ui.table(
                ["Step", "Amount"],
                [["Fee for the year", "₹27,93,059"], ["Profit taxed: half the fee, rounded", "₹13,96,530"],
                 ["Tax: 5% of ₹4 lakh + 10% of ₹4 lakh + 15% of ₹1,96,530", "₹89,480"], ["Plus 4% cess", "₹93,059 in all"],
                 ["Take-home: ₹27,93,059 − ₹2,00,000 − ₹93,059", "₹25,00,000"]]) +
             "<p>So he charges ₹2,328 an hour (₹27,93,059 ÷ 1,200, rounded up), ₹13,966 a day or ₹2,32,755 a month. On his "
             "actual profit he would need ₹31,98,837, because all of it less his ₹2 lakh of costs would be taxed. His "
             "Indian clients’ 10% TDS, ₹2,79,306, is more than his tax, so the difference comes back as a refund. His fees "
             "are over ₹20 lakh, so he must register for GST, and then adds GST to the fee for Indian clients.</p>"),
            ("Things to know", ui.bullets([
                "<b>The 50% scheme.</b> Half your fees are taken as profit and no books are needed, if you are in a listed "
                "profession and your fees are up to ₹75 lakh with no more than 5% in cash, or ₹50 lakh otherwise (section "
                "58(2)). Over the limit, your actual profit is taxed, so the page switches to it and says so.",
                "<b>Declaring less than 50%.</b> Within the scheme’s limit, declaring an actual profit under half your fees "
                "with income above the basic exemption needs books and a tax audit (section 58(3)). Over ₹50 lakh of fees, "
                f"an audit is needed unless you declare 50% under the scheme. See the {tool('tax-audit-checker', 'tax audit checker')}.",
                "<b>Advance tax.</b> If your tax after TDS is ₹10,000 or more (section 404), pay it in advance: all by 15 "
                "March on the 50% scheme (section 408(2)), or 15%, 45%, 75% and 100% by 15 June, September, December and "
                "March on actual profit.",
                "<b>GST.</b> Services over ₹20 lakh a year (₹10 lakh in Manipur, Mizoram, Nagaland and Tripura; confirm "
                "your state’s limit on the GST portal) need registration, foreign fees included. GST is then charged on "
                "top for Indian clients, usually at 18% for professional services; check the rate for your service. "
                "Exports can be billed without GST under a Letter of Undertaking: see the "
                f"{tool('gst-export-checker', 'GST export checker')}.",
                "<b>Billable time.</b> Days off, admin and finding clients are not billable. If you can bill 6 hours on 200 "
                "days, that is 1,200 hours a year, not 2,000.",
            ])),
            ("Questions", ui.faq([
                ("Why is the fee for the 50% scheme lower?", "Because only half of it is taxed, whatever your real costs. "
                 "Unless your costs are more than half your fees, the scheme leaves more for the same fee."),
                ("Does GST change my take-home?", "No. GST you collect goes to the government, less the GST you paid on "
                 "work purchases. It is never part of your fee or your income."),
                ("What if my target can’t be reached?", "The page says so if no fee up to ₹1,000 crore a year would leave "
                 "it. For any ordinary target a fee exists: tax never takes all of an extra rupee."),
                ("Is this advice?", "No. It is for information only, not connected with the Income Tax Department or the "
                 "GST authorities. Ask a chartered accountant about your own case."),
            ])),
        ],
        sources=[ACT, BT.S_EFILE],
        verified=VERIFIED,
    )]
