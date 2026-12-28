"""Gig worker earnings calculator (round 84, English only): what a delivery or cab-app worker really keeps for each hour after
fuel, fees, repairs, rent or EMI, and the income tax to set aside. Script: static/t/gig-earn.js. Tests: tests/gig_earnings.json.

No app, fuel price or fee is preset: every figure is the visitor's. Tax is TB.tax.both on the year's actual profit.

Read on 27 December 2026 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - section 34(1) (page 58): "Any expenditure (not being ... in the nature of capital expenditure or personal expenses of the
    assessee), laid out or expended wholly and exclusively for the purposes of the business or profession shall be allowed".
  - section 58(2) Table Sl. No. 1 (page 89): 6% or 8% of turnover, or the profit "claimed to have been actually earned, whichever
    is higher"; 58(11)(a) (page 91): an "eligible assessee" is one who "does not earn any income in the nature of commission or
    brokerage" and "does not carry on any agency business". The Finance Act, 2026 omits only 58(11)(a)(i).
Not confirmed, so not used and said on the page: whether app work is commission or agency income, which decides if the
presumptive scheme is open. The gig worker part of the Code on Social Security, 2020 is on tools/gig_security.py (round 115)."""

SLUG = "gig-worker-earnings-calculator"
VERIFIED = "2026-12-27"
ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 34(1), business costs (page 58), and section 58(2) and "
       "(11), the presumptive scheme and who is left out (pages 89 to 91)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")


def tools(ui):
    fld, seg, fs, opt, t = ui.fld, ui.seg, ui.fs, ui.opt, ui.tool

    def k(kind, inner):
        return f'<div class="biz-k" data-k="{kind}">{inner}</div>'

    form = (
        fs("What comes in, in a normal month",
           fld("pay", "Paid to you by the apps", "Orders, trips and incentives that reached your bank. Paid weekly? Add up the month",
               "32,000")
           + fld("tips", "Tips and cash you keep", "Leave out cash you hand back to the app", "1,000"))
        + fs("Your time",
             fld("hrs", "Hours in the month", "All the time you are out, waiting for orders included", "240", dec=True)
             + fld("ord", "Orders or trips in the month", "Optional: shows what you keep on each one", "800", dec=True))
        + fs("Fuel or charging",
             seg("fuelm", "How do you want to enter it?", [("km", "From km driven"), ("bill", "My monthly bill")])
             + k("km", fld("km", "Km in the month", "Count empty km too: to the pickup, and home", "2,500", dec=True)
                 + fld("kmpl", "Km you get from one litre", "For CNG, from one kg. For electric, from one unit of charge", "50", dec=True)
                 + fld("lp", "Price of one litre, ₹", "Or one kg of CNG, or one unit of charge", "100", dec=True))
             + k("bill", fld("fuel", "Fuel or charging bill for the month", "Only for work", "5,000")))
        + fs("Other costs, a month",
             fld("rep", "Repairs, service and tyres", "Had one big repair? Divide it by 12", "1,200")
             + fld("emi", "Vehicle loan EMI", "Leave blank if you have none", "3,000")
             + fld("rent", "Vehicle rent", "If you hire the bike, scooter or cab", "0")
             + fld("fees", "App fees you pay yourself", "Daily access fee, bag, uniform. Not what the app already took out", "300")
             + fld("oth", "Phone, insurance, parking and other", "The work share only. Yearly insurance: divide by 12", "500"))
        + opt("For the tax set-aside",
              fld("mon", "Months you will do this in the tax year", "April to March. Blank: 12", "12")
              + fld("sal", "Salary from another job, for the year", "Before tax. Its own tax is left out of this result", p="salary")
              + fld("other", "Other income for the year", "Interest, rent and the rest")
              + fld("tds", "Tax the apps already cut, a month", "Shown as TDS in your payout statement. Blank if none")
              + fld("age", "Your age on 31 March 2027", "Blank counts as under 60", "30", p="age"))
    )
    return [dict(
        slug=SLUG, group="business", also=["money"], order=46, who=["biz"],
        name="Gig worker earnings calculator",
        blurb="For delivery riders and cab drivers: what you really earn an hour after fuel, repairs, EMI and fees, and what to "
              "set aside for tax.",
        keywords=["gig worker", "delivery boy earning", "delivery partner income", "cab driver earning", "real earning after petrol",
                  "rider income per hour", "food delivery earnings", "bike taxi", "app driver", "platform worker", "earning per hour"],
        h1="Gig worker earnings calculator",
        title=f"Gig worker earnings calculator: real pay per hour, FY {ui.TAX_YEAR}",
        desc=f"Gig worker earnings calculator for FY {ui.TAX_YEAR}: what a delivery rider or cab driver keeps per hour after fuel, "
             "EMI, repairs, fees and tax.",
        lede="Ride or drive for a delivery or cab app? Enter one normal month: what the apps paid, your hours and your costs. See "
             "what you really earn for each hour, and how much to keep aside for income tax.",
        form=form,
        script="t/gig-earn.js", scripts=("t/biz-common.js",),
        css=".biz-k[hidden]{display:none!important}",
        example={"pay": "32000", "tips": "1000", "hrs": "240", "ord": "800", "fuelm": "km", "km": "2500", "kmpl": "50", "lp": "100",
                 "rep": "1200", "emi": "3000", "fees": "300", "oth": "500"},
        empty="Enter what the apps paid you in a normal month.",
        out_title="What you really earn",
        rbar=True,
        next=[("gig-social-security-checker", "Can you register for gig worker social security?", "en"),  # round-115
              ("vehicle-total-cost-of-ownership", "What your vehicle costs over the years"),
              ("presumptive-tax-calculator", "Tax on a small business, the simpler scheme"),
              ("freelancer-tax-set-aside", "Paid fee by fee? Keep a set-aside ledger", "en"),
              ("shop-price-margin-calculator", "Sell things too? Set your price", "en")],
        assume="Assumes every month you work is like this one. For tax, you are a resident individual taxed on actual profit, in the "
               "regime that costs less, with no other deductions. The EMI and the wear on your own vehicle are not taken off for tax.",
        small="Information, not advice. Not connected with any app or company. Every price and fee here is the one you typed.",
        sections=[
            ("A worked example", "<p>Imran delivers food on his motorcycle. These are example figures, not what any app pays.</p>"
             + ui.table(["One month", "Amount"], [
                 ["Paid by the apps ₹32,000, tips ₹1,000", "₹33,000"],
                 ["Petrol: 2,500 km ÷ 50 km a litre × ₹100", "−₹5,000"],
                 ["Repairs ₹1,200, EMI ₹3,000, app fees ₹300, phone ₹500", "−₹5,000"],
                 ["Left after costs", "₹23,000"],
                 ["Income tax to set aside", "₹0"]])
             + "<p>He is out for 240 hours, so he earns about ₹96 an hour (₹23,000 ÷ 240). Before costs it looked like ₹138. On 800 "
               "orders he keeps about ₹29 each. His year’s profit for tax is ₹3,12,000, and with no other income there is no tax on it.</p>"),
            ("How the tax set-aside works", ui.steps([
                ("Profit for the year", "Money in, less your running costs, for the months you work. Work costs come off your income; "
                 "personal costs do not (section 34 of the Income-tax Act, 2025)."),
                ("Tax this work adds", "The tax with this work, less the tax you would pay without it. If you have a salary too, this "
                 "work is taxed on top of it."),
                ("Each month", "That tax divided by the months you work, less any tax the apps already cut."),
            ])),
            ("What the tax figure leaves out", ui.bullets([
                "<b>Your EMI.</b> It lowers what you keep, but the loan amount you repay is not a cost for tax. The interest part, and "
                "a yearly amount for the vehicle losing value, may be. We leave both out, so your real tax can be lower.",
                "<b>The simpler scheme for small businesses.</b> Section 58 (old 44AD) lets some small businesses be taxed on a fixed "
                "share of what they receive. It leaves out people who earn commission or run an agency, and we found nothing that says "
                "whether app work counts as that. So this page does not use it. Ask a tax professional, and see the "
                f"{t('presumptive-tax-calculator', 'presumptive tax calculator')}.",
                "<b>If you are on the app company’s payroll</b> and get a salary slip, your pay is salary, not business income. Use the "
                f"{t('salary-simulator', 'salary simulator')} for the tax.",
            ])),
            ("Ways to earn more for each hour", ui.bullets([
                "Try the page with only your busy hours. Fewer hours with less waiting can pay more for each hour.",
                "Count your empty km for a week. They burn petrol and pay nothing.",
                "Put a little aside each month for tyres, service and the next vehicle. They come, even if not this month.",
            ])),
            ("Questions", ui.faq([
                ("Why is my real hourly pay so much lower than the app shows?", "The app shows what it pays. It does not take off your "
                 "petrol, repairs, EMI or the time you wait between orders."),
                ("Should I count waiting time?", "Yes. If you are out and ready for orders, that is time you can’t use for other work."),
                ("Are there government benefits for gig workers?", "The Code on Social Security, 2020 speaks of schemes for gig and "
                 "platform workers. Registration is open, but we found no notice that the new benefits have started. See the "
                 f"{t('gig-social-security-checker', 'gig worker social security check')}."),  # round-115
                ("Is anything I type sent anywhere?", "No. It is worked out in your browser. It may be kept on this device so you can "
                 "come back to it; Start again clears it."),
            ])),
        ],
        sources=[ACT], verified=VERIFIED,
    )]
