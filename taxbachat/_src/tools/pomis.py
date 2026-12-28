"""Post Office Monthly Income Scheme (POMIS) calculator: the monthly payout, the five-year total, the deposit caps for
a single and a joint account, the tax on the interest at your slab and whether the post office will cut TDS.

The rate and the caps are not typed here: they come from tools/schemes_save.py (RATES["mis"] and DATA["mis"]), the
small-savings table every scheme page reads, for the quarter in config.RATE_QTR. TDS limits are DATA["tds"].
Script: static/t/pomis.js. Tests: tests/pomis.json. See _src/TOOLS.md."""
from tools.schemes_save import DATA as SAVE, RATES, S_RATES, S_TDS, S_153, QUARTER

VERIFIED = "2026-12-22"
MIS = SAVE["mis"]

S_NSI = ("National Savings Institute: National Savings (Monthly Income Account) Scheme (deposits, maturity, closing early)",
         "https://www.nsiindia.gov.in/InternalPage.aspx?Id_Pk=57")
S_CAP = ("National Savings (Monthly Income Account) (Amendment) Scheme, 2023, G.S.R. 239(E) of 31 March 2023: limits "
         "raised to ₹9 lakh and ₹15 lakh, as reproduced",
         "https://taxguru.in/finance/national-savings-monthly-income-account-amendment-scheme-2023.html")


def tools(ui):
    fld, seg, fs, opt, tool, brk = ui.fld, ui.seg, ui.fs, ui.opt, ui.tool, ui.brk
    rate = RATES["mis"]
    pct = f"{rate:g}%"
    single, joint, lo = MIS["single"], MIS["joint"], MIS["min"]
    q = QUARTER
    lk = ui.lakh

    form = (
        fs("Your deposit",
           fld("amt", "Amount you put in", f"₹{lo:,} upwards in multiples of ₹1,000; up to {lk(single)} alone or "
               f"{lk(joint)} in a joint account. Type 9l or 5,00,000", "9,00,000")
           + seg("acct", "Account", [("1", "Single"), ("2", "Joint, two adults"), ("3", "Joint, three adults")],
                 "The cap is across all your Monthly Income accounts")
           + fld("rate", "Interest rate, % a year", f"{pct} for accounts opened {q}; fixed for the five years",
                 f"{rate:g}", dec=True, val=f"{rate:g}"))
        + fs("You and your tax",
             seg("sen", "Your age on 31 March 2027", [("n", "Under 60"), ("y", "60 to 79"), ("y80", "80 or over")],
                 "60 or over raises the TDS limit and, in the old regime, brings 80TTB")
             + seg("regime", "Your tax regime", [("new", "New"), ("old", "Old")], p="regime")
             + fld("salary", "Salary or pension a year", "Before the standard deduction. 0 if none", "0", p="salary")
             + fld("oinc", "Other income a year", "Other interest, rent after its 30% deduction, anything taxed at slab "
                   "rates", "0"))
        + opt("TDS details",
              seg("pan", "PAN given to the post office", [("y", "Yes"), ("n", "No")],
                  "Without a valid PAN the TDS rate is 20%")
              + fld("same", "Other interest a year from the same post office", "Savings account, time deposits, SCSS: "
                    "it counts towards the TDS limit", "0"))
    )

    rules = ui.table(["Rule", "Post Office Monthly Income Scheme"], cls="pm-txt", rows=[
        ["Deposit", f"One lump sum, ₹{lo:,} upwards in multiples of ₹1,000"],
        ["Most you can put in", f"{lk(single)} in a single account and {lk(joint)} in a joint account, across all your "
                                "Monthly Income accounts; you may hold more than one account within the cap"],
        ["Interest", f"{pct} a year for accounts opened {q}, paid every month; simple interest, not compounded"],
        ["Term", "Matures in five years; the deposit comes back then"],
        ["Closing early", "Not in the first year. After one year and before three years, 2% of the deposit is cut; "
                          "after three years, 1%"],
        ["Tax", "No 80C (now section 123) on the deposit. Interest is taxed at your slab rate every year; TDS at 10% "
                "on interest above ₹50,000 a year from one post office (₹1 lakh at 60 or over), 20% without a PAN; "
                "80TTB (now section 153) up to ₹50,000 at 60 or over, old regime only"],
    ])

    m9 = round(single * rate / 100 / 12)
    tx9 = round(m9 * 12 * 0.15 * 1.04)  # all of it in the 12-16 lakh slab at 15%, plus 4% cess
    return [dict(
        slug="post-office-mis-calculator", rates=True, group="schemes", also=["money"], order=57,
        name="Post Office Monthly Income Scheme calculator",
        blurb="Monthly payout and five-year interest from POMIS, the single and joint caps, the tax on the interest at "
              "your slab and the TDS.",
        desc="Post Office Monthly Income Scheme calculator: monthly payout and five-year interest, the single and "
             "joint caps, tax on the interest at your slab and the TDS.",
        keywords=["pomis", "post office mis", "monthly income scheme", "post office monthly income", "mis calculator",
                  "monthly interest", "joint account", "tds on post office interest", "80ttb", "small savings"],
        h1="Post Office Monthly Income Scheme calculator",
        lede="See what the Monthly Income Scheme pays you every month, what it adds up to over five years, how much "
             "you can put in alone or jointly, and what tax and TDS take from the interest.",
        form=form, script="t/pomis.js", data=dict(SAVE, rate=rate),
        example={"amt": "900000", "acct": "1", "sen": "n", "regime": "new", "salary": "0", "oinc": "1500000"},
        empty="Enter the amount you put in to see the monthly payout.",
        out_title="Your monthly income",
        assume=f"Uses {pct}, the rate for accounts opened {q}, unless you type another. Twelve full months of "
               "interest a year, the same income every year, and all the interest taxed in your hands (in a joint "
               "account, your share of the money). Tax is at the 2026-27 slabs every year.",
        related=["deposit-interest-for-seniors-80ttb", "tds-on-interest-for-seniors-above-1-lakh", "form-15g-15h",
                 "higher-basic-exemption-for-seniors"],
        next=[("deposit-return-calculator", "Compare with an FD or a Time Deposit"),
              ("scss-calculator", "At 60 or over: the SCSS calculator"),
              ("retiree-monthly-income-planner", "Mix it with SCSS, bonds and FDs: income month by month", "en"),  # round-85
              ("scss-maturity-choices", "SCSS account maturing? Your choices and dates", "en"),  # round-108
              ("form-15g-15h-checker", "Stop TDS if your tax is nil")],
        who=["senior"],
        sections=[
            ("How this is worked out", ui.steps([
                ("The deposit", f"What you enter, up to the cap: {lk(single)} for a single account, {lk(joint)} for a "
                 "joint one. Anything above the cap cannot go in, so it is left out of the sums."),
                ("The monthly payout", "Deposit × rate ÷ 12, rounded to the rupee. No compounding: the interest is "
                 "paid out, usually into your post office savings account."),
                ("A year and five years", "Twelve payouts a year; sixty over the five-year term. The deposit comes "
                 "back at the end."),
                ("Your share", "In a joint account, interest is taxed in the hands of whoever’s money it is. We take "
                 "equal shares (half with two adults, a third with three) and work out the tax on your share."),
                ("Tax on the interest", "Your tax for the year with the interest less your tax without it, through "
                 "the site’s 2026-27 tax engine: slabs, rebate, surcharge and 4% cess. Salary or pension gets the "
                 "standard deduction. At 60 or over in the old regime, 80TTB takes up to ₹50,000 of the interest off."),
                ("TDS", "10% of a year’s interest (20% without a PAN) if your interest from that post office, this "
                 "account plus the other interest you enter, is above ₹50,000 (₹1 lakh at 60 or over)."),
            ])),
            ("A worked example", f"<p>You put {lk(single)} into a single account at {pct}.</p>" + ui.bullets([
                f"Each month: ₹9,00,000 × {pct} ÷ 12 = {ui.inr(m9)}.",
                f"A year: {ui.inr(m9 * 12)}. Five years: {ui.inr(m9 * 60)}, and your ₹9 lakh back.",
                "With ₹15 lakh of other income in the new regime, the interest is taxed at 15% plus 4% cess: about "
                f"{ui.inr(tx9)} a year, so you keep about {ui.inr(m9 - round(tx9 / 12))} a month.",
                f"The year’s interest is above ₹50,000, so the post office cuts 10%, {ui.inr(round(m9 * 12 * 0.1))} a year, "
                "before you are 60.",
            ])),
            ("The rules", rules),
            ("Before you rely on it", ui.bullets([
                "The rate is reset every quarter for new accounts; an account keeps the rate it opened with.",
                "TDS is not the tax. Your tax may be more or less; show all the interest in your return either way. "
                f"If your tax will be nil, a declaration stops the TDS: see the {tool('form-15g-15h-checker', 'Form 121 checker')}.",
                "Interest is taxed each year it is paid, whether or not TDS is cut and whether or not you spend it.",
                f"For a bank FD or a Time Deposit, use the {tool('deposit-return-calculator', 'deposit return calculator')}; "
                f"at 60 or over, compare with the {tool('scss-calculator', 'SCSS calculator')}.",
            ])),
            ("Questions", ui.faq([
                ("Does the Monthly Income Scheme save tax?", "No. There is no 80C deduction on the deposit, and the "
                 "interest is fully taxable at your slab rate. In the new regime, income up to ₹12 lakh is tax-free "
                 "through the rebate, so a small pension plus this interest often pays nothing."),
                ("Can a husband and wife put in more?", f"Each can hold {lk(single)} alone, or together {lk(joint)} "
                 "in a joint account. The cap counts all of a person’s Monthly Income accounts."),
                ("What if I close it early?", "Not in the first year. Between one and three years, 2% of the deposit "
                 "is taken off what you get back; after three years, 1%."),
                ("Does the interest count for 80TTB?", "Yes, at 60 or over, in the old regime: it is interest on a "
                 f"post office deposit. See {brk('deposit-interest-for-seniors-80ttb')}."),
                ("Is my data sent anywhere?", "No. The sums run in your browser; nothing is uploaded."),
            ])),
        ],
        sources=S_RATES + [S_NSI, S_CAP, S_TDS, S_153],
        verified=VERIFIED,
        css=(".tt.pm-txt th,.tt.pm-txt td{text-align:left;white-space:normal}"
             ".tt.pm-txt td:first-child{width:26%;font-weight:600}"),
    )]
