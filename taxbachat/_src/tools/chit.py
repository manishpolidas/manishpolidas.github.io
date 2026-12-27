"""Chit fund calculators: the effective rate of a chit for each month you take the pot, and a take-now-or-wait check."""

SOURCES = [
    ("Chit Funds Act, 1982, section 21 on India Code: commission up to seven per cent of the gross chit amount, from 1 January 2020",
     "https://indiacode.gov.in/handle/123456789/526348"),
    ("Chit Funds Act, 1982 on India Code", "https://www.indiacode.nic.in/"),
    ("The Chit Funds (Amendment) Bill, 2019: PRS Legislative Research (passed 2019; foreman’s commission cap raised from 5% to 7%)",
     "https://prsindia.org/billtrack/the-chit-funds-amendment-bill-2019"),
    ("Chit Funds (Amendment) Bill, 2019 as introduced in Lok Sabha, text on TaxGuru",
     "https://taxguru.in/corporate-law/chit-funds-amendment-bill-2019-introduced-lok-sabha.html"),
]
VERIFIED = "2026-12-10"
LAW = ("Chit funds are run by a foreman under the Chit Funds Act, 1982 and are registered with the state’s Registrar of Chits; "
       "the RBI does not regulate them. The Chit Funds (Amendment) Act, 2019 raised the foreman’s commission cap from 5% to 7% "
       "of the chit value, from 1 January 2020 (section 21(1)(b)).")


def tools(ui):
    fld, seg, sel, chk, area, fs = ui.fld, ui.seg, ui.sel, ui.chk, ui.area, ui.fs
    guide = ui.tool("chit-fund-tax-guide", "chit fund tax guide")
    safety = ui.tool("chit-fund-safety-checklist", "chit fund safety checklist")

    ret_form = (
        fs("The chit",
           fld("chit", "Chit value", "The pot, before any discount", "10,00,000", val="10,00,000")
           + fld("members", "Members", "Also the number of months", "40", val="40")
           + fld("comm", "Foreman’s commission, % of chit value", "The Act caps it at 7% (5% before 2020); check your agreement", "5", dec=True, val="5")
           + fld("take", "Month you take the pot", "Change this to see every month’s rate", "10", val="10"))
        + fs("What people bid",
             seg("pat", "Monthly discount pattern", [("flat", "Same every month"), ("fall", "Falling"), ("list", "My own list")], pick=1)
             + fld("d1", "Discount in month 1, %", "Of the chit value. For “same every month”, this is the discount", "20", dec=True, val="20")
             + fld("dn", "Discount in the last month, %", "Only for “falling”. Falls evenly from month 1", "5", dec=True, val="5")
             + area("dlist", "Or paste each month’s discount in %", "For “my own list”: 20, 18, 15 and so on. If it is shorter than the "
                    "number of months, the last value is repeated.", "20, 18, 16, 14, 12", rows=3)
             + seg("mode", "What happens to the dividend", [("next", "Cuts next month’s instalment"), ("same", "Cuts this month’s")], pick=0)
             + chk("nodiv", "No dividend once you have taken the pot", "Some chits make prized members pay in full"))
        + fs("Compare with",
             fld("fdr", "FD interest rate, % a year", "", "7", dec=True, val="7")
             + fld("loanr", "Personal loan rate, % a year", "", "14", dec=True, val="14")
             + fld("salary", "Your salary a year (optional)", "Used to take your tax off the FD interest", "0", p="salary")
             + seg("regime", "Tax regime", [("new", "New"), ("old", "Old")], p="regime")
             + fld("age", "Your age", "", "30", p="age"))
    )
    bid_form = (
        fs("The chit",
           fld("chit", "Chit value", "", "10,00,000", val="10,00,000")
           + fld("members", "Members", "Also the number of months", "40", val="40")
           + fld("month", "Current month", "The month being auctioned now", "10", val="10")
           + fld("disc", "Discount on offer now, % of chit value", "The bid in this month’s auction", "20", dec=True, val="20")
           + fld("comm", "Foreman’s commission, %", "", "5", dec=True, val="5")
           + fld("paid", "Instalments paid before this month", "Total, after dividends", "0"))
        + fs("What you expect",
             fld("last", "Discount in the last month, %", "Usually the lowest. 0 if the last member gets the full pot", "0", dec=True, val="0")
             + fld("div", "Dividend you expect each month, ₹", "Leave blank to use this month’s discount less the commission, shared equally", "")
             + fld("loanr", "Gold loan or personal loan rate, % a year", "What you would pay for cash from somewhere else", "12", dec=True, val="12"))
    )
    rel = ["chit-fund-gain-reporting"]
    how_ret = ui.steps([
        ("Each month everyone pays an instalment", "Chit value divided by members. A ₹10 lakh chit with 40 members is ₹25,000 a month."),
        ("One member takes the pot", "The member who bids the biggest discount gets the chit value less that discount."),
        ("The discount is shared", "The foreman keeps the commission. The rest, the dividend, is split among members and cuts what they pay."),
        ("We find the rate", "We list what you pay and receive each month, then find the monthly rate at which they balance (the internal rate of return, or IRR). "
         "Yearly: (1 + monthly rate) to the power 12, less 1. The nominal rate is the monthly rate times 12."),
    ])
    return [
        dict(
            slug="chit-fund-return-calculator", group="money", also=["invest"], order=60,
            name="Chit fund return calculator",
            blurb="The effective yearly rate of a chit for every month you could take the pot: borrowing cost early, return late.",
            keywords=["chit", "chitty", "kuri", "chit fund", "irr", "foreman", "dividend", "auction", "bid"],
            h1="Chit fund return calculator",
            lede="See what a chit really costs or earns you. Enter the chit and how people bid, and the chart shows the yearly rate for each month you might take the pot.",
            form=ret_form, script="t/chit-return.js", scripts=["t/chit-core.js"],
            example={"chit": "1000000", "members": "40", "comm": "5", "take": "10", "pat": "fall", "d1": "20", "dn": "5", "mode": "next", "fdr": "7", "loanr": "14", "salary": "1500000"},
            out_title="What it costs or earns", empty="Enter the chit details to see the result.", layout="stack",
            assume="Everyone pays the same instalment every month for as many months as there are members. The dividend is shared equally. "
                   "Bids follow the pattern you enter. Tax on dividends or on the gain is not included.",
            sections=[
                ("How it works", how_ret),
                ("Why the month matters", "<p>Take the pot early and you receive money before you have paid most of it in, so the rate is the cost of borrowing "
                 "from the chit. Take it late and you have paid in first, so it is the return on a saving. With a flat discount and no commission "
                 "the two are close to zero; the commission and falling bids are what move the rate.</p>"),
                ("The law in short", f"<p>{LAW}</p><p>Read the {guide} for how dividends and gains are taxed and the {safety} before you join one.</p>"),
                ("Questions", ui.faq([
                    ("Is the dividend taxable?", f"That depends on your facts and is beyond what this calculator does. The {guide} explains it. See a chartered accountant if the amounts are large."),
                    ("Why does a negative rate show?", "If you take the pot very late and bids are low, the commission can leave you with less than you paid in, so the effective rate is below zero."),
                    ("What if my chit does not auction every month?", "This tool assumes a monthly auction. For fixed-instalment chits, enter the discounts as a list and check the foreman’s statement."),
                ])),
            ],
            related=rel, sources=SOURCES, verified=VERIFIED, who=["salaried", "inv"],
        ),
        dict(
            slug="chit-bid-decision", group="money", also=["invest"], order=61,
            name="Chit bid decision: take the pot now or wait?",
            blurb="At month m, with this bid on offer: the cost of taking the pot now against waiting, and against a gold or personal loan.",
            keywords=["chit", "bid", "auction", "kuri", "take the pot", "gold loan", "chit fund"],
            h1="Chit bid decision",
            lede="You are partway through a chit and a discount is on offer. See what taking the pot now costs in yearly terms, compared with waiting and with a gold loan or personal loan.",
            form=bid_form, script="t/chit-bid.js", scripts=["t/chit-core.js"],
            example={"chit": "120000", "members": "12", "month": "6", "disc": "20", "comm": "5", "paid": "42500", "last": "5", "loanr": "14"},
            out_title="Now or later", empty="Enter the chit details to see the result.", layout="stack",
            assume="Remaining instalments stay the same each month, after a dividend that repeats. The pot in the last month is the chit value less the discount you enter.",
            sections=[
                ("How it works", ui.steps([
                    ("Pot now", "The chit value less the discount on offer. That is what you would receive this month."),
                    ("Pot later", "What you would get in the last month if you wait, usually with a lower discount."),
                    ("Cost of taking it now", "The yearly rate that turns the pot now into the pot later over the months left. It is what you give up by not waiting."),
                    ("Compare", "If you need cash, compare that rate with a gold loan or personal loan. If you don’t, waiting earns that rate."),
                ])),
                ("The law in short", f"<p>{LAW}</p><p>The {safety} lists what to check about the foreman and the other members.</p>"),
                ("Questions", ui.faq([
                    ("What if the foreman defaults?", "Then the maths here does not hold. Taking the pot early also takes the risk of the other members’ later instalments off you, and a security or guarantor is usually needed."),
                    ("What if I want it for something at a fixed date?", "Compare the figures with that date in mind. The tool does not know when you need the money."),
                ])),
            ],
            related=rel, sources=SOURCES, verified=VERIFIED, who=["salaried", "inv"],
        ),
    ]
