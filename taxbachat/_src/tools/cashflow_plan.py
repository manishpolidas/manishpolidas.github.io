"""Business cash-flow planner: month by month, how much of what a freelancer or small business receives is not theirs to
spend (GST collected, income tax owed less TDS already deducted), the advance tax dates and a lower-TDS worksheet.
Script: static/t/biz-cashflow.js, with t/biz-common.js (advance tax timetable, basic helpers). Figures are reused from
tools/business_tax.py (presumptive profit, limits) and tools/gst_basics.py (registration limits, rates). See _src/TOOLS.md."""

from tools import business_tax as BT
from tools import gst_basics as GB

VERIFIED = "2026-12-15"

MONTHS = ["April", "May", "June", "July", "August", "September", "October", "November", "December", "January",
          "February", "March"]

S_F128 = ("Form 128 FAQs (Income Tax Department, PDF)", "https://www.incometaxindia.gov.in/documents/d/guest/form-128-faqs")
S_395 = ("Income-tax Act, 2025, section 395 (Income Tax Department, PDF)",
         "https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf")


def tools(ui):
    fld, seg, sel, fs, opt = ui.fld, ui.seg, ui.sel, ui.fs, ui.opt
    tool = ui.tool
    states = [("", "Pick your state")] + sorted(ui.C.STATES.items(), key=lambda x: x[1])
    data = dict(groups=GB.GROUPS, states=dict(ui.C.STATES))

    def k(kinds, inner):
        return f'<div class="biz-k" data-k="{kinds}">{inner}</div>'

    months = "".join(fld(f"m{i + 1}", m, "", "", dec=False) for i, m in enumerate(MONTHS))
    row = (fld("cname_{i}", "Client", "Name, for your own worksheet", "Client name", kind="text")
           + fld("ctan_{i}", "Client’s TAN", "Optional; ten characters, on their invoice or TDS certificate", "", kind="text")
           + fld("cfee_{i}", "Fees you expect from them this year", "Before GST and TDS", "")
           + fld("crate_{i}", "TDS rate they deduct, %", "Blank uses the rate chosen above", "", dec=True))
    form = (
        fs("Your work",
           seg("kind", "What you do", [("prof", "Profession or freelance work"), ("biz", "Business")],
               "Profession: the listed professions of the presumptive scheme, such as IT, law, medicine, engineering, "
               "accountancy")
           + seg("books", "How you file", [("pres", "Presumptive scheme, no books"), ("reg", "Regular books")],
                 "Presumptive: 50% of receipts for a profession, 6% or 8% for a business (section 58)")
           + k("reg", fld("exp", "Business expenses for the year", "Rent, salaries, software and the rest, for regular books", "5,00,000"))
           + fld("cashr", "Share of receipts that comes in cash, %", "Over 5% lowers the presumptive limit", "0", dec=True)
           + seg("regime", "Regime", [("new", "New"), ("old", "Old")], p="regime")
           + fld("oth", "Other income for the year", "Interest, rent after its 30% deduction, and the rest")
           + fld("ded", "Deductions, old regime only", "80C, 80D and the rest (now sections 123 to 154)"))
        + fs("What you receive, before GST and TDS",
             fld("avg", "Average a month", "Fills all 12 months. Leave blank if you fill the months below", "1,66,667")
             + f'<details class="opt2"><summary>Or enter each month <small>Optional</small></summary>{months}</details>')
        + fs("TDS your clients deduct",
             seg("tdsr", "Rate", [("10", "10%"), ("2", "2%"), ("0", "None")],
                 "10% on professional fees, 2% on technical services. Section 194J, now section 393"))
        + fs("GST",
             seg("gst", "Are you registered for GST?", [("no", "No"), ("yes", "Yes")])
             + seg("sup", "What you supply", [("svc", "Services"), ("goods", "Goods")],
                   "Sets the registration limit used for the warning")
             + sel("state", "Your state, for the registration limit", states, p="state")
             + k("yes", sel("grate", "GST rate on your fees", GB.RATES[:7], pick="18")
                 + fld("gin", "Input GST you pay on purchases, a month", "GST on your own bills, which you can set off", ""))
             )
        + ui.rep("cl", "Clients, for the lower TDS worksheet", row, label="Client", add="Add a client", least=1, most=30,
                 note="Optional. Lists each client with the fees you expect and the TDS they deduct.")
    )
    css = (".biz-k[hidden]{display:none!important}"
           ".cf-ws{margin-top:18px}.cf-ws h3{font-size:16px;margin:0 0 6px}"
           ".cf-ws table{border-collapse:collapse;width:100%}"
           ".cf-ws th,.cf-ws td{border:1px solid var(--hair);padding:6px 8px;text-align:left;font-size:14px}"
           ".cf-ws td.n,.cf-ws th.n{text-align:right}"
           ".cf-pan{margin-top:18px;padding:12px 14px;border:1px solid var(--hair);border-radius:var(--r)}"
           ".cf-pan h3{margin:0 0 6px;font-size:16px}.cf-pan p{margin:6px 0}"
           "@media print{.cf-ws{break-inside:avoid}}")

    t = dict(
        slug="business-cash-flow-planner",
        group="business",
        also=["tax"],
        order=15,
        name="Freelancer and small business tax set-aside planner",
        blurb="Month by month, how much of what you receive is GST and tax, not yours to spend, with advance tax dates and a lower TDS check.",
        desc="Freelancer and small business tax set-aside planner: the GST and tax in what you receive each month, "
             "advance tax dates and a lower TDS check.",
        keywords=["tax set aside", "cash flow", "freelancer", "gst collected", "advance tax dates", "tds", "lower tds certificate",
                  "form 128", "safe to spend", "small business", "44ada", "monthly"],
        who=["biz"],
        h1="Freelancer and small business tax set-aside planner",
        lede="Enter what you expect to receive each month. See the GST you collect, the income tax you will owe less the "
             "TDS your clients already deduct, what is safe to spend, the advance tax dates, and whether asking clients "
             "to deduct less TDS is worth a look.",
        form=form,
        script="t/biz-cashflow.js",
        scripts=("t/biz-common.js",),
        css=css,
        data=data,
        layout="stack",
        out_title="Your month-by-month plan",
        empty="Enter what you receive each month, or an average, to see the plan.",
        example={"kind": "prof", "books": "pres", "regime": "new", "avg": "166667", "tdsr": "10", "gst": "no",
                 "cname_1": "Studio client", "cfee_1": "2000000", "crate_1": "10"},
        related=["presumptive-tax-for-professionals", "one-advance-tax-payment-for-presumptive-tax", "lower-tds-certificate",
                 "gst-registration-threshold", "claim-a-tds-refund"],
        assume="Assumes you are a resident individual, that receipts are for the tax year shown above and before GST, and that "
               "your fees fall evenly into the tax each month. It sets aside tax in proportion to receipts.",
        sections=[
            ("How this is worked out", ui.steps([
                ("Your profit", "Under the presumptive scheme (section 58, the old 44ADA and 44AD) the profit is 50% of "
                 "receipts for a profession, or 6% of what comes in digitally and 8% of cash for a business. With regular "
                 "books it is receipts less your expenses. The same figures as the "
                 f"{tool('freelancer-tax-calculator', 'freelancer tax calculator')} and the "
                 f"{tool('presumptive-tax-calculator', 'presumptive tax calculator')}."),
                ("Your tax for the year", "Your profit and other income go through the site’s tax engine, in the regime "
                 "you pick, including the rebate in the new regime."),
                ("TDS deducted", "Each month’s fees times the TDS rate your clients deduct. It is a credit against your tax, "
                 "not extra tax."),
                ("Set aside each month", "The year’s tax is shared across months in proportion to receipts, less that month’s "
                 "TDS. Months with no receipts set nothing aside."),
                ("GST", "If you are registered, GST you collect is receipts times your rate; you pay it to the government "
                 "less the input GST you paid on purchases. It is never your income. See the "
                 f"{tool('gst-calculator', 'GST calculator')} and the "
                 f"{tool('gst-due-dates', 'GST due dates')}."),
                ("Safe to spend", "Fees less TDS less the tax set aside. GST is left out because you collect it and pay it on; "
                 "the input GST you pay on purchases is already out of your pocket."),
                ("Advance tax", "Tax after TDS is paid in instalments of 15%, 45%, 75% and 100% by 15 June, 15 September, "
                 "15 December and 15 March, or in one go by 15 March on the presumptive scheme, and only if it is ₹10,000 or more. "
                 f"See the {tool('advance-tax-calculator', 'advance tax calculator')}."),
            ])),
            ("A worked example", "<p>A freelance designer expects ₹20 lakh of fees in a year, spread evenly, on the presumptive "
             "scheme in the new regime. Profit taken is ₹10,00,000, which carries no tax after the rebate. Clients deduct 10% TDS, "
             "₹2,00,000 in all, so the whole ₹2,00,000 is TDS in excess of the tax. Nothing needs setting aside; the "
             "excess stays with the tax department until the refund after the return. That is the case where "
             "a lower TDS certificate may help.</p>"),
            ("Things to watch", ui.bullets([
                "<b>GST registration.</b> Services fees over the registration limit in a year need registration within 30 days of "
                "crossing it. The planner flags the month in which your running total crosses it. Confirm your state’s limit "
                f"with the {tool('gst-registration-checker', 'GST registration checker')}.",
                "<b>TDS is not tax.</b> If clients deduct more than your tax, the excess comes back only as a refund after you "
                "file. If they deduct less, you pay the rest as advance tax.",
                "<b>The rules change.</b> Figures on this page follow the site’s own data; confirm limits and dates for your "
                "situation with a CA or the official portals.",
            ])),
            ("Questions", ui.faq([
                ("Is GST part of my income?", "No. GST you collect is owed to the government, less the input GST you paid. "
                 "Your income tax is on your fees, not on the GST."),
                ("What is a lower TDS certificate?", "A certificate, applied for on TRACES in Form 128 (it replaced Form 13 "
                 "from April 2026), that tells named clients to deduct less or nothing. The Finance Act, 2026 added a simpler "
                 "route for small taxpayers, subject to conditions set in the rules. Apply early in the year and list each client "
                 "with their TAN and the amount you expect."),
                ("Does this file anything for me?", "No. It is a planning aid for information only, not advice, and it is "
                 "not connected with the Income Tax Department or any official body. Your return and GST returns are filed on "
                 "the official portals."),
            ])),
        ],
        sources=[BT.S_58, BT.S_58B, BT.S_FAQ, GB.S_GUIDE, GB.S_22, GB.S_PORTAL, S_F128, S_395],
        verified=VERIFIED,
    )
    return [t]
