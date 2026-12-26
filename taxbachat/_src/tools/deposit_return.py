"""Deposit return calculator: what an FD, RD or post office deposit leaves after TDS and tax on the interest.
TDS and deduction figures follow tools/deposit_interest.py and tools/tds_tcs.py (int-bank, int-bank-senior).
Script: static/t/dep-return.js, after static/t/dep-common.js (shared with the FD and RD calculator). See _src/TOOLS.md."""

from tools.schemes_save import S_RATES  # the sources the tax-saver FD page cites for the post office deposit
from tools.fd_rd import bank_tds  # the bank TDS limits and rates, shared with the FD and RD calculator

VERIFIED = "2026-12-09"

SCHEMES = [("fdc", "Bank fixed deposit, cumulative (interest added to the deposit)"),
           ("fdp", "Bank fixed deposit, interest paid out every month"),
           ("rd", "Recurring deposit (a fixed amount every month)"),
           ("mis", "Post Office Monthly Income Scheme"),
           ("td", "Post Office Time Deposit (interest paid out yearly)")]


def tools(ui):
    fld, seg, sel, fs = ui.fld, ui.seg, ui.sel, ui.fs
    form = (
        fs("The deposit",
           sel("sch", "Scheme", SCHEMES, pick="fdc")
           + fld("amt", "Amount, or the monthly instalment for an RD", "₹ you deposit once, or each month for an RD", "1,00,000")
           + fld("rate", "Interest rate, % a year", "Enter the rate from your bank or the post office", "", dec=True)
           + sel("cmp", "Compounding (cumulative FD)", [("q", "Quarterly"), ("m", "Monthly"), ("y", "Yearly")], pick="q",
                 small="A Post Office Time Deposit is always worked out quarterly")
           + seg("tdre", "Time Deposit interest", [("paid", "Paid out each year (the scheme’s rule)"), ("re", "Reinvested by you (illustration)")],
                 "The post office pays the interest out once a year; the second option shows it as if you put it back at the same rate")
           + fld("yrs", "Tenure: years", "", "1")
           + fld("mon", "Tenure: months", "", "0"))
        + fs("You and your tax",
             seg("sen", "Your age on 31 March", [("n", "Under 60"), ("y", "60 to 79"), ("y80", "80 or over")], "60 or over raises the TDS limit and brings 80TTB")
             + seg("pan", "PAN given to the bank", [("y", "Yes, a valid PAN"), ("n", "No")], small="Without a valid PAN the TDS rate is higher")
             + seg("regime", "Tax regime", [("new", "New"), ("old", "Old")], p="regime")
             + fld("inc", "Your other taxable income in a year", "Salary, rent, pension and so on. 0 if none.", "6,00,000")
             + fld("infl", "Inflation, % a year (optional)", "To see the yield after inflation", "", dec=True))
    )
    srcs = [("Income-tax Act, 2025: section 393 (TDS on payments other than salary), on the Income Tax Department site",
             "https://www.incometaxindia.gov.in/w/section-393-6"),
            ("Income-tax Act, 2025, section 153: deduction for interest on deposits",
             "https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf"),
            S_RATES[0], S_RATES[1]]
    return [dict(
        slug="deposit-return-calculator",
        group="money", also=["filing"], order=48,
        name="FD, RD and Post Office deposit return after tax",
        blurb="Maturity value, interest year by year, TDS and tax on the interest, and what an FD, RD or post office deposit really earns after tax.",
        desc="FD, RD and Post Office deposit return after tax: maturity value, interest year by year, TDS and tax on "
             "the interest, and what each really earns.",
        keywords=["fd calculator", "rd calculator", "fixed deposit return", "recurring deposit", "post office mis", "post office time deposit",
                  "post tax return", "fd interest tax", "tds on fd", "maturity value", "real return", "inflation"],
        h1="FD, RD and Post Office deposit return after tax",
        lede="Enter the rate you were offered. You see the maturity value, the interest each year, the TDS a bank is likely to cut, "
             "the tax on the interest at your slab, and the yield you keep after tax and after inflation.",
        form=form,
        script="t/dep-return.js", scripts=("t/dep-common.js",), data=dict(tds=bank_tds()),
        example={"sch": "fdc", "amt": "500000", "rate": "7", "cmp": "q", "yrs": "3", "mon": "0", "sen": "n", "pan": "y", "regime": "new",
                 "inc": "1200000", "infl": "5"},
        empty="Enter the amount, the rate and the tenure to see the return.",
        out_title="Return after tax",
        related=["savings-interest-80tta", "deposit-interest-for-seniors-80ttb", "tds-on-interest-for-seniors-above-1-lakh", "form-15g-15h"],
        assume="Resident individual, all the interest from one bank or post office. The rate is the one you enter: nothing here is a current rate. "
               "Interest is taxed as it builds up each year of the deposit, at the slab for the tax year in the header, with the same other income every year. "
               "Your own return and the bank's certificate decide the real figures.",
        sections=[
            ("How this is worked out", ui.steps([
                ("Cumulative FD", "Maturity = amount × (1 + rate ÷ n)^(n × years), where n is 4 for quarterly, 12 for monthly and 1 for yearly compounding. "
                 "A part year uses a fractional power. Interest is maturity less the amount."),
                ("Post Office Time Deposit", "India Post’s rule for the scheme: interest is worked out quarterly and paid out once a year, so a year’s interest = "
                 "amount × ((1 + rate ÷ 4)^4 − 1) and the deposit itself does not grow. The same rule as the post office option on the "
                 + ui.tool("tax-saver-fd-calculator", "tax-saver FD calculator") + ". “Reinvested by you” shows the interest as if you put it back at the same rate, "
                 "compounded quarterly: an illustration, not what the post office does."),
                ("Interest paid out and the Monthly Income Scheme", "Simple interest, no compounding: a month's payout = amount × rate ÷ 12, "
                 "and the amount comes back at the end. Banks differ on how often they pay out; monthly is assumed here."),
                ("Recurring deposit", "Each monthly instalment is assumed to be deposited at the start of the month and compounded quarterly: "
                 "instalment × (1 + rate ÷ 4)^(months left ÷ 3), added over all instalments. Banks round and time this differently, so the passbook can differ a little."),
                ("Interest for each year", "Usual practice is that interest on a cumulative deposit is taxed every year as it accrues, not only at maturity. "
                 "Check this with your bank and in your return. Years here are years of the deposit, not tax years."),
                ("TDS at one bank", "TDS at 10% on a year's interest above ₹50,000 (₹1 lakh if you are 60 or over); 20% without a valid PAN. "
                 "It assumes this is your only deposit at that bank, which is rarely true: use the "
                 + ui.tool("deposit-interest-tax-calculator", "interest income and TDS planner") + " for all your accounts."),
                ("Tax on the interest", "Your tax for the year with the interest minus your tax without it, using the slabs, rebate and 4% cess for the tax year in the header. "
                 "In the old regime a senior citizen's interest gets the 80TTB deduction of up to ₹50,000; 80TTA does not cover FD or RD interest. "
                 "The new regime has neither."),
                ("After tax and after inflation", "Post-tax maturity = maturity less all the tax on the interest. Yield is the yearly rate that turns the amount into that. "
                 "For payouts it is simple interest after tax ÷ amount ÷ years. Real yield = (1 + post-tax yield) ÷ (1 + inflation) − 1."),
            ])),
            ("Before you rely on it", ui.bullets([
                "Post Office scheme limits and tenures change: check the current limits with India Post. For the Monthly Income Scheme "
                f"with this quarter’s rate and the single and joint caps, see the {ui.tool('post-office-mis-calculator', 'Post Office MIS calculator')}.",
                f"If your total tax will be nil, a declaration to the bank can stop TDS. See the {ui.tool('form-15g-15h-checker', 'Form 121 checker')}.",
                f"Compare with a debt fund: {ui.tool('fd-vs-debt-fund-calculator', 'FD or debt fund')}. For seniors: {ui.tool('scss-calculator', 'SCSS calculator')}. "
                f"Five-year tax-saver deposit: {ui.tool('tax-saver-fd-calculator', 'tax-saver FD calculator')}.",
                f"To see what a rupee is worth later: {ui.tool('inflation-calculator', 'inflation calculator')}.",
            ])),
            ("Questions", ui.faq([
                ("Is the interest taxed only when the FD matures?", "The usual practice is that it is taxed every year as it accrues, even on a cumulative deposit. Confirm with your bank and a tax professional."),
                ("Which rate should I enter?", "The rate your bank or the post office quotes for your scheme and tenure. This page shows no current rates."),
                ("Is my data sent anywhere?", "No. The sums run in your browser; nothing is uploaded."),
            ])),
        ],
        sources=srcs,
        verified=VERIFIED,
        css=".dr-t td:nth-child(n+2){text-align:right}",
    )]
