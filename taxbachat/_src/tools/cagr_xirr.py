"""CAGR and XIRR calculator: the yearly return on an investment, from a start and an end value (CAGR) or from a list
of dated cash flows the user types or pastes (XIRR), with the absolute return and, optionally, an estimate of the tax
if the holding (listed shares or an equity-oriented fund) were sold, and the return after it.

CAGR = (end ÷ start)^(1 ÷ years) − 1, years = days ÷ 365 when dates are given. XIRR: the rate r with
Σ amount ÷ (1 + r)^(days ÷ 365) = 0 (Actual/365), by Newton's method with a scan and bisection as the fallback. The tax
view uses the site's equity rules (static/t/eq-common.js, TB.eq) and TB.tax, with the exemption from TB.tax.L.
Not a duplicate of sip-calculator (a SIP at an assumed return) or the capital gains calculators (tax from units and
NAVs); this one measures the return you actually got.

Script: static/t/cagr-xirr.js (uses static/t/eq-common.js). Tests: tests/cagr_xirr.json.
"""

from tools.equity import person
from tools.swp_tax import FA, EFILE

VERIFIED = "2026-12-23"

ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 2(101) (holding periods; page 20), "
       "section 196 (short-term gains on listed shares and equity funds, pages 220-221) and section 198 (long-term "
       "gains on them above the yearly exemption, page 222)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")

FLOWS_PH = "15-01-2024, -50000\n15-07-2024, -50000\n15-01-2026, 1,25,000"


def tools(ui):
    fld, seg, sel, date = ui.fld, ui.seg, ui.sel, ui.date
    form = (
        seg("mode", "What to work out", [("cagr", "CAGR: a start and an end value"), ("xirr", "XIRR: dated cash flows")],
            "CAGR for one amount in and one out; XIRR when money went in or came out more than once")
        + '<div id="cx-c">'
        + ui.fs("Start and end",
                fld("sv", "Value at the start", "What you put in, or what it was worth then", "1,00,000")
                + fld("ev", "Value at the end", "What it is worth now, or what you got back. 0 if nothing is left.", "2,00,000")
                + date("d1", "Start date", "Optional: with both dates the period is worked out to the day")
                + date("d2", "End date")
                + fld("yrs", "Or the number of years", "Used when the dates are blank. 2.5 for two and a half years.", "3",
                      dec=True))
        + "</div>"
        + '<div id="cx-x" hidden>'
        + ui.fs("Your cash flows",
                ui.area("flows", "One per line: date, amount",
                        "Money you put in is negative (-50000); money you got back, and what it is worth on the last "
                        "date, positive. Dates as 2025-01-15 or 15-01-2025. Up to 500 lines; pasting from a spreadsheet "
                        "works. Read in your browser only.", FLOWS_PH, rows=8))
        + "</div>"
        + ui.opt("Tax if you sell (an estimate)",
                 sel("ty", "What it is", [("none", "No tax view"), ("eqf", "Equity-oriented mutual fund"),
                                          ("shr", "Listed shares (STT paid)")],
                     "Shows the tax if everything were sold on the end date, and the return after it")
                 + person(ui, "Used only for the tax view."),
                 "Optional")
    )
    return [dict(
        slug="cagr-xirr-calculator",
        group="invest",
        also=["money"],
        order=14,
        name="CAGR and XIRR calculator",
        blurb="The yearly return you really got: CAGR from a start and end value, XIRR from dated cash flows you paste, "
              "and an after-tax estimate for shares and equity funds.",
        desc="CAGR and XIRR calculator: the yearly return you really got from start and end values or dated cash "
             "flows, and an after-tax estimate for shares and equity funds.",
        keywords=["cagr", "xirr", "irr", "annualised return", "annualized return", "rate of growth of an investment",
                  "absolute return", "mutual fund return", "sip return", "portfolio return", "return on investment",
                  "money-weighted return", "excel xirr", "compound annual growth"],
        h1="CAGR and XIRR calculator",
        lede="Work out the yearly return on an investment: CAGR when you have a start and an end value, XIRR when money "
             "went in or came out on different dates, as in a SIP. Optionally, see an estimate of the tax if you sold "
             "shares or an equity fund, and the return after it.",
        form=form,
        script="t/cagr-xirr.js",
        scripts=("t/eq-common.js",),
        layout="stack",
        example={"mode": "cagr", "sv": "100000", "ev": "200000", "yrs": "3"},
        empty="Enter a start and end value, or paste your cash flows, to see the return.",
        out_title="Your return",
        next=[("sip-calculator", "What a SIP could grow to"),
              ("mutual-fund-tax-calculator", "Tax on a redemption, from your units"),
              ("share-capital-gains-calculator", "Tax on shares you sold"),
              ("inflation-calculator", "What the return is worth after price rises")],
        related=["ltcg-exemption-on-shares", "long-term-holding-periods", "shares-bought-before-february-2018",
                 "harvest-long-term-gains"],
        assume="CAGR and XIRR count a year as 365 days, as spreadsheets do. The tax view takes everything as sold on the "
               "end date, each purchase grown at the XIRR to that date, your other income as entered and no other gains "
               "that year; it leaves out the 31 January 2018 rule, brokerage, loads and stamp duty.",
        small="A past return says nothing certain about the future. The tax figures are estimates. Information, not advice.",
        sections=[
            ("CAGR and XIRR, in brief", ui.steps([
                ("Absolute return", "What you gained as a share of what you put in, however long it took: ₹1,00,000 to "
                 "₹2,00,000 is 100%, in one year or in ten."),
                ("CAGR, compound annual growth rate", "The steady yearly rate that turns the start value into the end "
                 "value: (end ÷ start)<sup>1 ÷ years</sup> − 1. It suits one amount put in and one taken out."),
                ("XIRR, extended internal rate of return", "For money that went in or came out on many dates, as in a SIP, "
                 "XIRR finds the one yearly rate at which everything you put in, grown to each date, matches everything "
                 "you got back. It is what a spreadsheet’s XIRR function and most fund statements show."),
                ("How the rate is found", "There is no formula for XIRR, so the calculator tries rates: Newton’s method "
                 "from a 10% guess, and if that fails, a scan from −100% to 10,000% for a change of sign, narrowed by "
                 "halving the gap. Days are counted exactly, leap years included, and divided by 365."),
            ])),
            ("Worked examples", "<p><b>CAGR.</b> ₹1,00,000 grows to ₹2,00,000 in 3 years. The value doubled, so the "
             "absolute return is 100%, and the CAGR is 2<sup>1/3</sup> − 1 = 25.99% a year. With dates from 1 January "
             "2023 to 1 January 2026 the period is 1,096 days, one of them 29 February 2024, or 3.0027 years, so the "
             "CAGR is 25.97%.</p><p><b>XIRR.</b> You put ₹100 in on 1 January 2025 and get ₹110 back on 1 January 2026: "
             "365 days, so the XIRR is 10.00%. A longer one:</p>" + ui.table(
                 ["Date", "Amount"],
                 [["15 Jan 2024", "−₹10,000"], ["15 Apr 2024", "−₹10,000"], ["15 Jul 2024", "−₹10,000"],
                  ["15 Oct 2024", "−₹10,000"], ["15 Oct 2025, value", "₹45,000"]])
             + "<p>You put in ₹40,000 and have ₹45,000: an absolute return of 12.5%. The XIRR is 8.91% a year, because "
               "much of the money was in for only a year or so. If this were an equity fund sold on that last date, "
               "the October 2024 instalment is held exactly 12 months, so its gain of about ₹891 is short-term, taxed "
               "at 20% plus 4% cess, about ₹185 (to the rupee), with ₹20 lakh of other income in the new regime; the other "
               "instalments’ long-term gains of about ₹4,109 are inside the ₹1.25 lakh a year that is tax-free. After "
               "that tax the XIRR is 8.59%.</p>"),
            ("Typing or pasting the cash flows", ui.bullets([
                "One flow per line: the date, a comma (or a tab, from a spreadsheet), then the amount.",
                "Money you put in is negative; money you got back, dividends paid out to you, and what the holding is "
                "worth on the last date are positive.",
                "Dates as 2025-01-15 or 15-01-2025 (day first), or 15 Jan 2025. Amounts may have commas: -1,00,000.",
                "A heading line such as “Date, Amount” at the top is skipped. Flows on the same day are added together.",
                "What you paste stays in your browser and is not put in share links.",
            ])),
            ("When there is no answer", ui.bullets([
                "<b>One flow, or all on one side.</b> A return needs money put in and money back, or a value today.",
                "<b>Everything on one day.</b> No time passes, so there is no yearly rate.",
                "<b>Money in and out more than once.</b> Several rates can fit the same flows; the calculator says so "
                "and shows the one nearest 10%.",
                "<b>A few days.</b> A gain over a short time, scaled up to a year, can run to thousands of percent; "
                "above 10,000% a year the calculator says so instead of showing a figure.",
            ])),
            ("Questions", ui.faq([
                ("Why is my XIRR lower than my absolute return?",
                 "The absolute return is over the whole period; XIRR is a year’s. Over more than a year the XIRR is "
                 "smaller. In a SIP, each instalment is in for less time than the first, which the absolute return "
                 "ignores."),
                ("Is CAGR the same as XIRR?",
                 "For one amount in and one out, yes: both give the same yearly rate. With several amounts, only XIRR "
                 "accounts for when each went in."),
                ("Does the return include tax?",
                 "No, it is before tax. Choose listed shares or an equity fund under “Tax if you sell” for an "
                 "estimate of the tax and the return after it. For debt funds, gold or property, see the other "
                 f"capital gains calculators, such as the {ui.tool('mutual-fund-tax-calculator', 'mutual fund tax calculator')}."),
                ("Why does the result differ slightly from my fund statement?",
                 "Statements may count the value on a different date, include stamp duty or dividends differently, or "
                 "use another day count. A small difference is normal."),
            ])),
        ],
        sources=[ACT, FA, EFILE],
        verified=VERIFIED,
    )]
