"""FD and RD calculator: maturity, interest in each tax year (split at 31 March), bank TDS, tax at your slab and the
return after tax, for a fixed deposit (cumulative or payout) or a recurring deposit.
Script: static/t/fd-rd.js, after static/t/dep-common.js (TB.dep), which it shares with the deposit return calculator
(tools/deposit_return.py). The TDS limits and rates are the TDS rate finder's rows int-bank and int-bank-senior
(tools/tds_tcs.py), passed in the page data by bank_tds(). See _src/TOOLS.md.

Checked in the Income-tax Act, 2025 as published in the Gazette (egazette 2025/265620.pdf):
- section 393(1), Table serial 5(ii), Gazette page 400: interest other than on securities from a bank, a co-operative bank
  or a post office scheme: "Threshold limit: (a) ₹ 1,00,000 in the case of a senior citizen; (b) ₹ 50,000 in case of
  person other than senior citizen"; 393(1)(c): deducted "at the time of credit of such income or sum to the account of
  the payee or at the time of its payment ..., whichever is earlier".
- section 393(6), Gazette page 416: no deduction if the person gives "a written declaration ... that the tax on such
  person's estimated total income of the tax year ... shall be nil" (Table item 1(e): interest under 393(1) Sl. No. 5).
  The e-filing portal's Income Tax Forms FAQs 11 and 12 say this is Form 121 from tax year 2026-27 (old 15G and 15H).
- section 276(1), Gazette page 314: income from other sources "shall ... be computed as per either cash or mercantile
  system of accounting regularly employed by the assessee" (why yearly taxation of accrued interest is the usual practice,
  not the only possible one).
- section 153(2)(b), Gazette page 185: a senior citizen's deduction for interest on deposits "in any account, including
  time deposits", up to the cap in TB.tax.L.ttb; 153(2)(a) covers savings accounts only.
"""

VERIFIED = "2026-12-23"

ACT = "https://egazette.gov.in/WriteReadData/2025/265620.pdf"


def bank_tds():
    """The bank-interest rows of the TDS rate finder: {id: {thr, rate, np}} for int-bank and int-bank-senior."""
    from tools.tds_tcs import _rows
    return {r["id"]: dict(thr=r["thr"], rate=r["rate"], np=r["np"]) for r in _rows() if r["id"] in ("int-bank", "int-bank-senior")}


CMP = [("q", "Quarterly (most banks)"), ("m", "Monthly"), ("h", "Half-yearly"), ("y", "Yearly"), ("s", "Simple interest, no compounding")]


def tools(ui):
    fld, seg, sel, fs = ui.fld, ui.seg, ui.sel, ui.fs
    form = (
        # round-107 H23: amount, rate and years first, the rest folded. Every box keeps its name, default and words; a fold with a
        # figure in it opens by itself (openFilled in static/tools.js).
        fs("The deposit",
           seg("mode", "Deposit", [("fd", "Fixed deposit (FD)"), ("rd", "Recurring deposit (RD)")])
           + fld("amt", "Amount, or the monthly instalment for an RD", "₹ you put in once, or each month for an RD", "1,00,000")
           + fld("rate", "Interest rate, % a year", "The rate your bank quotes for this tenure", "", dec=True)
           + fld("yrs", "Tenure: years", "For a tenure in months or days, open the next section", "1"))
        + ui.opt("Months, days, opening date or payout",
                 fld("mon", "Tenure: months", "", "0")
                 + fld("days", "Tenure: days (FD only)", "An RD runs in whole months", "0")
                 + ui.date("start", "Date you open it", "Sets the split into tax years. Blank: 1 April of the tax year in the header")
                 + seg("pay", "FD interest", [("cum", "Added to the deposit (cumulative)"), ("out", "Paid out to you (payout)")],
                       "A payout FD pays simple interest as often as the compounding choice below: monthly, quarterly and so on")
                 + sel("cmp", "Compounding", CMP, "Quarterly is the common bank method for FDs and RDs. Change it if your bank says otherwise", pick="q"),
                 "Also compounding")
        + ui.opt("Your tax and the bank’s TDS",
                 fld("inc", "Your other taxable income in a year", "Salary after the standard deduction, pension, rent and so on. 0 if none.", "6,00,000")
                 + seg("sen", "Your age on 31 March", [("n", "Under 60"), ("y", "60 to 79"), ("y80", "80 or over")],
                       "60 or over raises the bank’s TDS limit and, in the old regime, brings the 80TTB deduction")
                 + seg("regime", "Tax regime", [("new", "New"), ("old", "Old")], p="regime")
                 + seg("pan", "PAN given to the bank", [("y", "Yes, a valid PAN"), ("n", "No")], "Without a valid PAN the bank deducts TDS at a higher rate"),
                 "Income, age, regime, PAN")
        + '<p class="small" id="fr-tip" hidden></p>'
    )
    srcs = [
        ("Income-tax Act, 2025 (Gazette): section 393(1), Table serial 5(ii), page 400, TDS on bank and post office interest and its "
         "limits; section 393(6), page 416, the nil-tax declaration; section 276(1), page 314, cash or mercantile basis; "
         "section 153(2)(b), page 185, the senior citizen’s deduction", ACT),
        ("e-Filing portal: Income Tax Forms FAQs 11 and 12 (Form 121 replaces Forms 15G and 15H from tax year 2026-27, under section 393(6))",
         "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/income-tax-forms"),
    ]
    T = bank_tds()
    lo, hi = ui.inr(T["int-bank"]["thr"]), ui.inr(T["int-bank-senior"]["thr"])
    r10, r20 = f'{T["int-bank"]["rate"]:.0%}', f'{T["int-bank"]["np"]:.0%}'
    return [dict(
        slug="fd-rd-calculator",
        group="money", also=["schemes"], order=47,
        name="FD and RD calculator with tax",
        blurb="FD or RD maturity, the interest in each tax year, the bank’s TDS, tax at your slab and the return you keep after tax.",
        keywords=["fd calculator", "rd calculator", "fixed deposit calculator", "recurring deposit calculator", "fd maturity",
                  "rd maturity", "fd interest tax", "tds on fd", "quarterly compounding", "fd payout", "post tax return", "form 121", "15g", "15h"],
        h1="FD and RD calculator: maturity, TDS and tax",
        lede="Enter the deposit, the rate and the years to see the maturity value and the interest. Add your income and age to see the "
             "bank’s TDS, the tax at your slab and the yearly return you keep after tax.",
        form=form,
        script="t/fd-rd.js", scripts=("t/dep-common.js",), data=dict(tds=T),
        example={"mode": "fd", "amt": "500000", "rate": "7", "yrs": "2", "start": "2026-10-01", "cmp": "q",
                 "pay": "cum", "sen": "n", "inc": "1200000", "regime": "new", "pan": "y"},
        empty="Enter the amount, the rate and the tenure to see the maturity and the tax.",
        out_title="Maturity and tax",
        related=["deposit-interest-for-seniors-80ttb", "tds-on-interest-for-seniors-above-1-lakh", "form-15g-15h"],
        next=[("deposit-interest-tax-calculator", "All your interest across banks"), ("fd-vs-debt-fund-calculator", "FD or debt fund"),
              ("form-15g-15h-checker", "Form 121 checker"),
              ("fd-break-or-loan-calculator", "Need the money early? Break the FD or take a loan", "en")],  # round-84 fd-break-or-loan-calculator
        assume="Resident individual; this is your only deposit at that bank. The rate is the one you enter: nothing here is a current rate. "
               "The same other income every year; tax for a year the site has no slabs for uses the latest year’s slabs. "
               "Your bank’s certificate, your AIS and your return decide the real figures.",
        sections=[
            ("How this is worked out", ui.steps([
                ("Fixed deposit", "Whole compounding periods are compounded and any days left over earn simple interest, the method most "
                 "banks use: maturity = amount × (1 + rate ÷ n)^(whole periods) × (1 + rate × the part period in years), where n is 4 for "
                 "quarterly, 12 monthly, 2 half-yearly and 1 yearly. ₹1,00,000 at 7% for a year is ₹1,07,186 quarterly and ₹1,07,000 yearly. "
                 "Days count as 1/365 of a year. Banks differ on leap years and rounding, so the bank’s figure can be a few rupees off."),
                ("Payout FD", "Interest is simple and paid out, so the deposit does not grow: each payout = amount × rate ÷ n. Some banks "
                 "pay a slightly smaller, discounted amount on a monthly payout; check yours."),
                ("Recurring deposit", "Each instalment is assumed paid at the start of its month and compounded quarterly, the common bank method: "
                 "maturity = the sum of instalment × (1 + rate ÷ 4)^(months left ÷ 3). You can change the compounding. At 0% you get back "
                 "exactly what you put in."),
                ("Interest in each tax year", "A tax year runs from 1 April to 31 March. The interest that builds up in each one, the value "
                 "on 31 March less the value at the start, is that year’s income, even on a cumulative deposit you cannot touch until maturity. "
                 "That is the usual practice and how banks deduct TDS: section 393(1) of the Income-tax Act, 2025 has TDS deducted when "
                 "interest is credited, and banks credit cumulative interest each year. The Act allows income from other sources on a cash or "
                 "mercantile basis regularly followed (section 276(1)); paying all the tax at maturity is a choice to discuss with a tax professional."),
                ("TDS by the bank", f"TDS at {r10} on a tax year’s interest from one bank once it is above {lo} ({hi} if you are 60 or over), "
                 f"on the whole amount; {r20} without a valid PAN. The limit counts all your deposits at that bank together, so this "
                 "page’s TDS is a floor. " + ui.tool("tds-rate-finder", "TDS rate finder") + " has the same limits."),
                ("Tax on the interest", "Your tax for the year with the interest less your tax without it, using the slabs, rebate, "
                 "surcharge and 4% cess. In the old regime a senior citizen’s deposit interest gets the 80TTB deduction (section 153 of "
                 "the 2025 Act); 80TTA covers savings accounts, not FDs or RDs. The new regime has neither. TDS is part of this tax, "
                 "not on top of it: you claim it in your return."),
                ("Return after tax", "For a cumulative FD, the yearly compound rate that turns the amount into the maturity less all the tax. "
                 "For a payout FD, interest after tax ÷ amount ÷ years. For an RD, the yearly rate on the monthly instalments that gives the "
                 "after-tax maturity."),
            ])),
            ("Form 121: stopping TDS when your tax is nil", ui.bullets([
                "If your tax for the whole year, the interest included, will be nil, you can give the bank a declaration under section "
                "393(6) so it does not deduct TDS. From tax year 2026-27 that declaration is Form 121, which replaces Form 15G (under 60) "
                "and Form 15H (60 or over). Under 60, there is a second test: the interest and similar income it covers must also be within the "
                "basic exemption limit, even if the rebate makes your tax nil.",
                "This page marks each tax year in which your total tax works out to nil. Eligibility has more conditions than that: "
                f"check them in the {ui.tool('form-15g-15h-checker', 'Form 121 checker')}.",
                "A false declaration is an offence. If tax is due, let TDS be deducted, or pay the rest as advance tax or with your return.",
            ])),
            ("Before you rely on it", ui.bullets([
                f"Interest from savings accounts and other FDs counts too: add it all in the {ui.tool('deposit-interest-tax-calculator', 'interest income and TDS planner')}.",
                f"Post office deposits and the Monthly Income Scheme: {ui.tool('deposit-return-calculator', 'deposit return calculator')}. "
                f"A five-year tax-saver FD with the 80C deduction (now section 123): {ui.tool('tax-saver-fd-calculator', 'tax-saver FD calculator')}.",
                f"Against a debt or arbitrage fund: {ui.tool('fd-vs-debt-fund-calculator', 'FD or debt fund calculator')}.",
                "Breaking an FD early usually costs a penalty on the rate. Compare it with a loan: "
                + ui.tool("fd-break-or-loan-calculator", "break FD or take a loan calculator") + ".",  # round-84
            ])),
            ("Questions", ui.faq([
                ("Is FD interest taxed only when the FD matures?", "Usually no. The interest that builds up each tax year is taxed in that "
                 "year, even on a cumulative FD, and the bank deducts TDS on it each year. The Act lets income from other sources follow a "
                 "cash or mercantile basis you regularly use, so ask a tax professional before you leave it all for the year of maturity."),
                ("Does TDS mean my tax on the interest is paid?", f"Not always. TDS is {r10}; if your slab is higher, you pay the rest. "
                 "If your slab is lower or your tax is nil, the extra TDS comes back as a refund when you file."),
                ("Why is my RD maturity a little different from the bank’s?", "Banks round each quarter’s interest and count days in their "
                 "own way. The method here is the common one; the gap is usually a few rupees."),
                ("Is my data sent anywhere?", "No. The sums run in your browser; nothing is uploaded."),
            ])),
        ],
        sources=srcs,
        verified=VERIFIED,
        css=".fr-t td:nth-child(n+2){text-align:end}",
    )]
