"""More scheme calculators: ELSS, RBI Floating Rate Savings Bonds 2020 (Taxable) and the Atal Pension Yojana.

Scripts: static/t/smore-elss.js, smore-rfrb.js, smore-apy.js. Tests: tests/schemes_more_*.json.
Rates and charts live in the dicts below so an update is one edit here.
"""
import datetime
import config as C  # noqa: E402
from taxjs import F  # noqa: E402  Budget figures, read from static/tax.js
from tools.schemes_retire import PPF as _PPF  # noqa: E402  PPF's yearly maximum
from tools.schemes_save import DATA as _SAVE  # noqa: E402  the tax-saver FD's maximum for 80C

CHECKED = "2026-12-09"

# ELSS. ret: a sober default for the expected yearly return of an equity fund (not a forecast).
# c80, exempt and ltRate are TB.tax.L.c80, TB.tax.L.ltcgExempt and the 112A rate in TB.tax.SPECIAL (static/tax.js).
# ppfMax and fdMax cap each year's total in the PPF and tax-saver FD comparison (the scheme data, not a typed copy).
ELSS = dict(ret=10, ppf=7.1, fd=7.0, c80=F.L["c80"], exempt=F.L["ltcgExempt"], ltRate=F.special["ltcg112a"], lock=36,
            ppfMax=_PPF["max"], fdMax=_SAVE["fd"]["max"])

# RBI Floating Rate Savings Bonds, 2020 (Taxable). Coupon = NSC rate + 0.35%; NSC is 7.7% for the quarter in config.RATE_QTR
# (DEA memorandum of 31 December 2026), so the rule gives 8.05% for 1 January to 30 June 2027. RBI's own notice for this
# half-year was not read (1 January 2027: its press release page was blocked); the page says so. Reset each 1 January and 1 July.
RFRB = dict(rate=8.05, nsc=7.7, spread=0.35, min=1000, tenure=7, tds=0.10, fd=7.0, rate_for="1 January to 30 June 2027",
            lock=dict(a60=6, a70=5, a80=4))
# Round 61: the last day of RFRB["rate_for"], the half-year holding config.RATE_QTR (as tests/rate_quarter.py checks).
# From the day after, the page says the next coupon is not on the site yet.
RFRB_UNTIL = C.RATE_QTR["end"][:4] + ("-06-30" if int(C.RATE_QTR["end"][5:7]) <= 6 else "-12-31")
RFRB_NEXT = (datetime.date.fromisoformat(RFRB_UNTIL) + datetime.timedelta(days=1)).isoformat()

# Atal Pension Yojana: PFRDA's "Indicative monthly contribution under APY" chart (rupees a month).
# Each row: joining age, years of contribution, then the monthly contribution for a pension of 1,000 ... 5,000 a month.
APY = dict(
    pensions=[1000, 2000, 3000, 4000, 5000], corpus=[170000, 340000, 510000, 680000, 850000], c80=F.L["c80"],
    chart=[
        [18, 42, 42, 84, 126, 168, 210], [19, 41, 46, 92, 138, 183, 228], [20, 40, 50, 100, 150, 198, 248],
        [21, 39, 54, 108, 162, 215, 269], [22, 38, 59, 117, 177, 234, 292], [23, 37, 64, 127, 192, 254, 318],
        [24, 36, 70, 139, 208, 277, 346], [25, 35, 76, 151, 226, 301, 376], [26, 34, 82, 164, 246, 327, 409],
        [27, 33, 90, 178, 268, 356, 446], [28, 32, 97, 194, 292, 388, 485], [29, 31, 106, 212, 318, 423, 529],
        [30, 30, 116, 231, 347, 462, 577], [31, 29, 126, 252, 379, 504, 630], [32, 28, 138, 276, 414, 551, 689],
        [33, 27, 151, 302, 453, 602, 752], [34, 26, 165, 330, 495, 659, 824], [35, 25, 181, 362, 543, 722, 902],
        [36, 24, 198, 396, 594, 792, 990], [37, 23, 218, 436, 654, 870, 1087], [38, 22, 240, 480, 720, 957, 1196],
        [39, 21, 264, 528, 792, 1054, 1318], [40, 20, 291, 582, 873, 1164, 1454],
    ],
)

CSS = (".smore-h{font-size:15px;font-weight:600;margin:24px 0 0}"
       ".tt.smore-txt th,.tt.smore-txt td{text-align:left;white-space:normal}"
       ".tt.smore-txt td:first-child{width:30%;font-weight:600}"
       ".smore-note{color:var(--muted);font-size:13px}")

S_SCHEDULE = ("Income Tax Department: Schedule XV, the list for section 123 (old 80C)", "https://www.incometaxindia.gov.in/w/schedule-xv-2")
S_112A = ("Income Tax Department: tax rates, capital gains on listed equity and equity funds", "https://www.incometaxindia.gov.in/")
S_AMFI = ("AMFI: Association of Mutual Funds in India", "https://www.amfiindia.com/")
S_SEBI = ("SEBI: mutual fund regulations", "https://www.sebi.gov.in/")
S_RBI1 = ("RBI: Floating Rate Savings Bonds, 2020 (Taxable), operational guidelines of 2 April 2026",
          "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13365&Mode=0")
S_RBI2 = ("RBI: Floating Rate Savings Bonds, 2020 (Taxable), notification of 26 June 2020 (coupon, reset dates, who can invest)",
          "https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=11923&Mode=0")
S_RBI3 = ("RBI: Master Direction on the bonds (lock-in and penalty for senior citizens)",
          "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=11924")
S_PIB = ("PIB: Introduction of Floating Rate Savings Bonds, 2020 (Taxable)", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=1634663&reg=48&lang=2")
S_NSI = ("National Savings Institute: small savings interest rates", "https://www.nsiindia.gov.in/InternalPage.aspx?Id_Pk=132")
S_APY = ("PFRDA: Atal Pension Yojana (eligibility, income-tax payers excluded from 1 October 2022)",
         "https://www.pfrda.org.in/web/pfrda/schemes/atal-pension-yojana-apy")
S_CHART = ("PFRDA: Atal Pension Yojana, benefits and features, with the indicative monthly contribution chart",
           "https://www.pfrda.org.in/documents/33652/145099/17.pdf")
S_APYFAQ = ("PFRDA: Atal Pension Yojana FAQs", "https://www.pfrda.org.in/web/pfrda/w/faqs/atal-pension-yojana")
S_80CCD = ("Income Tax Department: section 80CCD (now section 124 of the Income-tax Act, 2025)", "https://wm.incometaxindia.gov.in/web/guest/w/section-80ccd-24")


def tools(ui):
    E, fld, seg, sel, chk, fs, opt = ui.E, ui.fld, ui.seg, ui.sel, ui.chk, ui.fs, ui.opt
    tool = ui.tool
    rg = lambda small="": seg("regime", "Your tax regime", [("new", "New"), ("old", "Old")], small, p="regime")
    tax_block = lambda extra="": (
        rg(extra) + fld("salary", "Your salary a year", "Before the standard deduction. Used to work out your tax", "12,00,000", p="salary")
        + fld("age", "Your age on 31 March", "", "30", p="age"))

    # ------------------------------------------------------------------ ELSS
    elss_form = (
        fs("What you invest",
           seg("mode", "How you invest", [("sip", "Monthly SIP"), ("lump", "Lump sum")])
           + fld("amt", "Amount", "Each month for a SIP, once for a lump sum. Type 10k or 5l", "10,000")
           + fld("sipYears", "SIP runs for (years)", "Leave as is for a lump sum", "5", dec=True, val="5")
           + fld("hold", "Sell everything after (years)", "Counted from your first instalment. Not before the last one unlocks", "10", dec=True, val="10")
           + fld("rate", "Expected return, % a year", f"{ELSS['ret']}% is a sober figure for an equity fund over many years. It is not a promise and can be negative",
                 "10", dec=True, val=str(ELSS["ret"])))
        + fs("Your tax",
             tax_block("80C works only in the old regime")
             + fld("c80", "Other 80C you already claim", "EPF, PPF, life cover, tuition fees, home-loan principal", "0")
             + fld("gains", "Other long-term equity gains in the year you sell", "Shares and equity funds. They use up the same ₹1.25 lakh exemption", "0"))
        + opt("Compare with",
              fld("pr", "PPF rate, % a year", f"7.1% for {C.RATE_QTR['label']}", "7.1", dec=True, val=str(ELSS["ppf"]))
              + fld("fr", "Tax-saver FD rate, % a year", "Five-year tax-saver deposits: ask your bank. Interest is taxed at your slab", "7", dec=True, val=str(ELSS["fd"])),
              small="Optional")
    )
    elss = dict(
        slug="elss-calculator", rates=True, group="schemes", also=["invest"], order=60,
        name="ELSS calculator",
        blurb="A SIP or lump sum in an ELSS fund: when each instalment unlocks, the 80C tax saved, the tax on gains, and PPF and a tax-saver FD alongside.",
        keywords=["elss", "tax saving mutual fund", "sip", "80c", "lock-in", "equity linked savings scheme", "3 year lock in", "123"],
        h1="ELSS calculator",
        lede="Type what you will invest, by SIP or lump sum, to see what it is worth when you sell, when each year’s money unlocks, "
             "what the 80C deduction saves you and how much tax the gains cost. The same money in PPF and a tax-saver FD sits alongside.",
        form=elss_form, script="t/smore-elss.js", data=ELSS, css=CSS, layout="stack",
        example={"mode": "sip", "amt": "12500", "sipYears": "5", "hold": "10", "regime": "old", "salary": "1500000"},
        assume="Assumes one steady yearly return for the fund, instalments on the first of each month starting in April, "
               "everything sold on the same day, your salary and 80C room unchanged each year, and long-term gains taxed at 12.5% plus 4% cess "
               "(surcharge ignored). Fund fees are taken as already in the return.",
        empty="Enter the amount you will invest to see the result.",
        related=["elss", "section-80c", "ppf", "ltcg-exemption-on-shares", "choose-the-cheaper-regime"],
        who=["salaried", "inv"],
        sections=[
            ("How it works", ui.steps([
                ("Each instalment is locked in for three years", "Under the ELSS rules, units can’t be sold or switched for three years from the date of each purchase. "
                 "In a SIP, each month’s instalment has its own date, so your money unlocks a month at a time, not all at once."),
                ("The fund grows at the return you type", "The calculator grows every instalment at your yearly return, month by month, until the day you sell."),
                ("80C cuts your tax, in the old regime only", f"Up to ₹1.5 lakh a year of ELSS counts for section 80C (now section 123), shared with EPF, PPF and the rest. "
                 f"The new regime has no 80C, so ELSS there gets no tax saving. See {ui.brk('section-80c')}."),
                ("Gains are taxed when you sell", "ELSS is an equity fund. After three years every sale is long-term: the first ₹1.25 lakh of long-term equity gains in a tax year is free, "
                 "and the rest is taxed at 12.5% plus 4% cess."),
            ])),
            ("A worked example", "<p>You put in ₹10,000 a month for 5 years (₹6,00,000), earn 10% a year and sell everything after 10 years.</p>" + ui.bullets([
                "The last instalment is made in month 60 and unlocks after month 96, so a sale at year 10 is allowed.",
                "The fund grows to about ₹12.4 lakh; the gain is about ₹6.4 lakh.",
                "The first ₹1.25 lakh is exempt; the rest of the gain is taxed at 12.5% plus cess, which is 13%.",
                "In the old regime ₹1.2 lakh a year goes into 80C. At a 30% slab with cess that is about ₹37,000 of tax saved each year.",
            ]) + "<p>Run your own numbers above: the figures there are worked out instalment by instalment.</p>"),
            ("How it compares with PPF and a tax-saver FD", "<p>All three count for 80C in the old regime, up to ₹1.5 lakh a year, so the tax saved on the way in is the same. What differs is risk and tax later.</p>"
             + ui.bullets([
                 f"<b>ELSS</b> has the shortest lock-in (three years) and the highest hoped-for return, and it can lose money. Gains are taxed at 13% above ₹1.25 lakh. See {tool('ppf-calculator', 'PPF calculator')} for the safe, tax-free alternative.",
                 f"<b>PPF</b> is tax-free and set by the government, but it holds your money for 15 years.",
                 f"<b>A tax-saver FD</b> is locked for five years and its interest is taxed at your slab every year. Use the {tool('tax-saver-fd-calculator', 'tax-saver FD calculator')} for detail."])),
            ("The rules", ui.table(["Rule", "What it says"], cls="smore-txt", rows=[
                ["Lock-in", "Three years from the date of each purchase. It also applies to units from a SIP, one instalment at a time."],
                ["80C limit", "Up to ₹1.5 lakh a year in the old regime, shared with PPF, EPF, life cover and others. Nothing in the new regime."],
                ["Gains tax", "Long-term (after a year, so always for ELSS): 12.5% on gains above ₹1.25 lakh a year, from 23 July 2024. The ₹1.25 lakh covers all your listed shares and equity funds together."],
                ["Dividends", "Dividend options pay out and are taxed at your slab; the lock-in still applies. The growth option avoids this."],
                ["Who", "Individuals and HUFs can claim 80C on ELSS."],
            ])),
            ("Mistakes to avoid", ui.bullets([
                "<b>Thinking the lock-in starts once.</b> In a SIP, the three years run for each instalment. Your last instalment unlocks three years after the last month you invest.",
                "<b>Counting on the return.</b> Equity funds can fall for years. The figure you type is an assumption.",
                "<b>Using up 80C twice.</b> Check what else you claim: EPF, PPF, life cover and tuition fees fill the same ₹1.5 lakh.",
                "<b>Forgetting the ₹1.25 lakh is shared.</b> Gains on other shares and funds in the same tax year use it up first. Type them in the box above.",
            ])),
            ("Questions", ui.faq([
                ("Can I take money out before three years?", "No. Units can’t be redeemed, switched or pledged during the lock-in."),
                ("Does the lock-in apply to a SIP as a whole?", "No, to each instalment. Instalments bought later unlock later."),
                ("Is ELSS worth it in the new regime?", "There is no 80C deduction in the new regime, so ELSS is then just an equity fund with a lock-in. Use "
                 f"the {tool('old-vs-new', 'old vs new regime calculator')} to see which regime suits you."),
                ("Is the return guaranteed?", "No. Past returns don’t predict future ones. The calculator uses a steady 10% a year by default only as an illustration."),
            ])),
        ],
        sources=[S_SCHEDULE, S_112A, S_AMFI, S_SEBI,
                 ("Income Tax Department: Finance Act, 2026 and Income-tax Act, 2025", "https://www.incometaxindia.gov.in/")],
        verified=CHECKED,
    )

    # ------------------------------------------------------------------ RBI Floating Rate Savings Bonds
    rfrb_form = (
        fs("Your investment",
           fld("amt", "Amount you invest", "From ₹1,000, in multiples of ₹1,000, with no upper limit. Type 5l or 10 lakh", "5,00,000")
           + fld("years", "Years you hold it", "7 for the full term. Fewer only for senior citizens after the lock-in", "7", dec=True, val="7")
           + fld("coupon", "Coupon, % a year", f"{RFRB['rate']}% for {RFRB['rate_for']} (NSC {RFRB['nsc']}% plus 0.35%). It resets every six months",
                 "8.05", dec=True, val=str(RFRB["rate"])))
        + fs("Your tax",
             tax_block() + "")
        + opt("Compare with a bank FD", fld("fd", "Bank FD rate, % a year", "A bank’s rate for a five or seven-year FD, interest paid out", "7", dec=True, val=str(RFRB["fd"])), small="Optional")
    )
    rfrb = dict(
        slug="rbi-floating-rate-bonds-calculator", rates=True, group="schemes", also=["money"], order=70,
        name="RBI floating rate savings bonds calculator",
        blurb="Half-yearly interest on the RBI Floating Rate Savings Bonds, 2020 (Taxable), after TDS and your slab, against a bank FD.",
        keywords=["frsb", "rbi bonds", "floating rate savings bond", "8.05", "rbi retail direct", "7 year bond", "senior citizen premature"],
        h1="RBI floating rate savings bonds calculator",
        lede=f"The RBI Floating Rate Savings Bonds, 2020 (Taxable) pay {RFRB['rate']}% a year for {RFRB['rate_for']}, in two payments a year. "
             "Type what you invest and your salary to see the interest you keep after tax, and what a bank FD would give.",
        form=rfrb_form, script="t/smore-rfrb.js", data=RFRB, css=CSS, layout="stack",
        example={"amt": "1000000", "years": "7", "salary": "1800000", "regime": "new"},
        assume=f"Assumes you buy on a coupon date, hold the full term unless you are a senior citizen redeeming early, and that the coupon stays at the rate you type. "
               "Tax is your slab tax with and without the interest. The bank FD is assumed to pay out its interest, so there is no compounding on either side.",
        empty="Enter the amount you will invest to see the result.",
        related=["tds-on-interest-for-seniors-above-1-lakh", "form-15g-15h", "deposit-interest-for-seniors-80ttb", "lower-tds-certificate"],
        who=["senior", "inv"],
        sections=[
            ("How it works", ui.steps([
                ("The rate is linked to the NSC", f"The coupon is the National Savings Certificate rate plus 0.35 percentage points. NSC was set at {RFRB['nsc']}% for {C.RATE_QTR['label']}, so the bond pays {RFRB['rate']}% for {RFRB['rate_for']}. We worked that out from the rule and have not read the RBI’s own notice for this half-year: check it before you invest."
                 + ui.until(RFRB_UNTIL, "", f" The coupon from {ui.date_words(RFRB_NEXT)} is set from the NSC rate on that day "
                            f"and is not on this site yet, so the figures here use {RFRB['rate']}%. Type the new rate in the coupon box once the RBI announces it.")),
                ("It resets twice a year", "The coupon is reset on 1 January and 1 July, from the NSC rate then. Interest is paid on the same two dates, with no compounding, so each payment is half of a year’s interest."),
                ("Seven years, then the money comes back", "The bonds are repayable seven years after issue. Interest stops at maturity."),
                ("Interest is taxed at your slab", "The interest is added to your income and taxed at your slab rate. The bank or post office deducts TDS before paying it, and you settle the rest in your return."),
            ])),
            ("A worked example", "<p>You put in ₹10,00,000 at 8.05%.</p>" + ui.bullets([
                "Each half-year: ₹10,00,000 × 8.05% ÷ 2 = ₹40,250, paid on 1 January and 1 July. That is ₹80,500 a year.",
                "At a 30% slab with 4% cess (31.2%) the tax is about ₹25,116, leaving ₹55,384 a year. At the 20% slab (20.8%) it is ₹16,744, leaving ₹63,756.",
                "If the NSC rate falls at a reset, later payments fall with it; if it rises, they rise."])),
            ("Premature redemption for senior citizens", ui.table(["Age on the day you redeem", "Lock-in"], cls="smore-txt", rows=[
                ["60 to under 70", "6 years from issue"], ["70 to under 80", "5 years from issue"], ["80 and above", "4 years from issue"]])
             + "<p>After the lock-in a senior citizen can redeem early. The RBI keeps back 50% of the interest due for the last six months as a penalty. "
               "Others can’t redeem early. The age test is on the day of redemption; for joint holders, one holder meeting it is enough. Part of one investment can’t be redeemed.</p>"),
            ("The rules", ui.table(["Rule", "What it says"], cls="smore-txt", rows=[
                ["Who can buy", "Resident individuals, alone or jointly, a minor through a parent or guardian, and HUFs. Not NRIs."],
                ["Amount", "From ₹1,000 in multiples of ₹1,000. No upper limit. Cash up to ₹20,000."],
                ["Interest", "Paid on 1 January and 1 July; no cumulative option. Rate = NSC rate + 0.35%, reset each half-year."],
                ["Form", "Held in a Bond Ledger Account, in electronic form. Not tradable; transferable only to a nominee or legal heir."],
                ["TDS", "Tax is deducted from the interest at source (10% a year is the usual rate for interest on securities). Form 15G or 15H can stop it if your income is below the taxable limit."],
            ])),
            ("Mistakes to avoid", ui.bullets([
                "<b>Treating it as tax-free.</b> Unlike the tax-free bonds, this interest is fully taxable.",
                f"<b>Ignoring TDS.</b> TDS of 10% may be less than your tax at the 20% or 30% slab. Pay the balance as advance tax or with your return. See {ui.brk('form-15g-15h')} if your income is low.",
                "<b>Assuming it is locked for seven years for everyone.</b> Only senior citizens can redeem early, after the lock-in and with the penalty.",
                "<b>Expecting the rate to stay.</b> The rate follows the NSC and can change on any 1 January or 1 July.",
            ])),
            ("Questions", ui.faq([
                ("Is the interest rate fixed?", "No. It is the NSC rate plus 0.35% and resets on 1 January and 1 July. The first coupon of the series, in January 2021, was 7.15%."),
                ("Where do I buy it?", "Through the receiving offices the RBI names, and online as its facilities roll out in 2026; the RBI’s operational guidelines of 2 April 2026 list the dates. Check the RBI’s page for where to apply."),
                ("Does the calculator work for a joint holding?", "It treats the whole interest as yours. For joint holders, split the amount between the people and run it for each."),
                ("How do I compare with an FD?", f"Use the box above for the FD rate. For the FD’s own maths, see the {tool('tax-saver-fd-calculator', 'tax-saver FD calculator')}."),
            ])),
        ],
        sources=[S_RBI1, S_RBI2, S_RBI3, S_PIB, S_NSI],
        verified=CHECKED,
    )

    # ------------------------------------------------------------------ Atal Pension Yojana
    chart_rows = [[str(r[0]), str(r[1])] + [f"{x:,}" for x in r[2:]] for r in APY["chart"]]
    apy_form = (
        fs("You and your pension",
           fld("join", "Your age when you join", "18 to 40. You pay until 60", "30", val="30")
           + sel("pension", "Monthly pension you want from 60", [(str(p), f"₹{p:,}") for p in APY["pensions"]], pick="5000")
           + seg("freq", "How you pay", [("m", "Monthly"), ("q", "Quarterly"), ("h", "Half-yearly")])
           + chk("taxpayer", "I am, or have ever been, an income-tax payer", "Not allowed to join from 1 October 2022")
           + chk("member", "I already have an APY account", "Joined before 1 October 2022"))
        + opt("The tax you save", tax_block("80CCD works only in the old regime")
              + fld("c80", "Other 80C and 80CCD(1) you already claim", "Within ₹1.5 lakh in all (now sections 123 and 124). APY goes under 80CCD(1B) first", "0"), small="Optional, old regime")
    )
    apy = dict(
        slug="atal-pension-yojana-calculator", group="schemes", also=["money"], order=80,
        name="Atal Pension Yojana calculator",
        blurb="What you pay for a guaranteed pension of ₹1,000 to ₹5,000 a month from 60, from PFRDA’s chart, and what comes back to your nominee.",
        keywords=["apy", "atal pension", "atal pension yojana chart", "guaranteed pension", "5000 pension", "unorganised sector", "80ccd"],
        h1="Atal Pension Yojana calculator",
        lede="Pick your age and the pension you want. This reads PFRDA’s contribution chart to show what you pay each month, "
             "how many years you pay until 60, the total, and what your nominee gets back.",
        form=apy_form, script="t/smore-apy.js", data=APY, css=CSS, layout="stack",
        example={"join": "25", "pension": "5000", "freq": "m"},
        assume="Uses PFRDA’s indicative monthly chart. For quarterly and half-yearly payment it multiplies the monthly figure by 3 or 6; "
               "your bank debits the amount from PFRDA’s own chart for that frequency, which can differ by a few rupees. Late-payment charges are not included.",
        empty="Enter your age to see what you pay.",
        related=["employer-nps-contribution", "section-80c", "tds-on-interest-for-seniors-above-1-lakh", "choose-the-cheaper-regime"],
        who=["salaried", "biz"],
        sections=[
            ("How it works", ui.steps([
                ("Pick a pension", "₹1,000, ₹2,000, ₹3,000, ₹4,000 or ₹5,000 a month, paid from age 60 for life. The Government of India guarantees it."),
                ("Pay until 60", "The earlier you join, the smaller your contribution. It is fixed by your age when you join and the pension you pick, and does not rise later."),
                ("Your spouse gets it after you", "After you, your spouse gets the same pension for life. After both have died, your nominee gets the corpus: ₹1.70 lakh for a ₹1,000 pension, up to ₹8.5 lakh for ₹5,000."),
                ("The money is collected by autodebit", "Your bank or post office savings account is debited on the due date. Keep the balance there."),
            ])),
            ("A worked example", "<p>You join at 30 for a pension of ₹5,000 a month.</p>" + ui.bullets([
                "PFRDA’s chart gives ₹577 a month.",
                "You pay for 60 − 30 = 30 years: ₹577 × 12 × 30 = ₹2,07,720.",
                "From 60 you get ₹5,000 × 12 = ₹60,000 a year, so you recover what you paid in about 3.5 years of pension.",
                "After you and your spouse have died, your nominee gets ₹8.5 lakh."])),
            ("Who can join", ui.table(["Rule", "What it says"], cls="smore-txt", rows=[
                ["Age", "18 to 40 on joining, so you pay for at least 20 years until 60."],
                ["Account", "A savings account at a bank or the Department of Posts, an Indian citizen."],
                ["Income-tax payers", "From 1 October 2022, anyone who is or has been an income-tax payer cannot join. Those who joined before that date can continue."],
                ["Government co-contribution", "50% of your contribution up to ₹1,000 a year was available only for people who joined by 31 December 2015, for five years. It no longer applies to new joiners."],
            ])),
            ("Tax", "<p>APY is a pension scheme notified under section 80CCD, so in the old regime your contribution is deducted as your own NPS is: "
                    "up to ₹50,000 a year under section 80CCD(1B), on top of the ₹1.5 lakh limit, and anything above that under section 80CCD(1), inside the ₹1.5 lakh limit shared with 80C. "
                    "The ₹50,000 is shared with your own NPS and NPS Vatsalya. "
                    "It is not deducted in the new regime. Anyone who pays income tax can’t join now, so the deduction matters mainly to people who joined before 1 October 2022. "
                    "The pension itself is taxed as income when you receive it. The corpus returned to the nominee is the nominee’s money, not income that year.</p>"),
            ("The monthly contribution chart", "<p class=\"smore-note\">PFRDA’s indicative monthly contribution chart, in rupees a month. Joining age, years of contribution, "
             "then the contribution for each pension.</p>" + ui.table(["Joining age", "Years paid", "₹1,000", "₹2,000", "₹3,000", "₹4,000", "₹5,000"], chart_rows)),
            ("Mistakes to avoid", ui.bullets([
                "<b>Missing payments.</b> A delayed instalment carries a charge that goes into your own pension corpus; an account whose payments stay missed can be closed. Check the exact charge and timing with your bank. Keep the balance in your account.",
                "<b>Joining when you pay tax.</b> It is not allowed now; an account opened this way can be closed.",
                "<b>Expecting the pension to rise with prices.</b> It is fixed in rupees. At 60 or later it buys less than the same sum buys today.",
                "<b>Leaving early.</b> Leaving before 60 returns only your own contributions with the interest earned, less charges; the government’s guarantee applies from 60.",
            ])),
            ("Questions", ui.faq([
                ("Can I change my pension amount?", "Yes, once a year, in April: you can switch to a higher or lower slab, and your contribution changes with it."),
                ("What if I die before 60?", "Your spouse can continue the account until you would have turned 60, or take out the money. Otherwise the money goes to your nominee."),
                ("Is it better than NPS?", f"APY gives a guaranteed amount and NPS gives a market-linked corpus. See the {tool('nps-calculator', 'NPS calculator')} for the other side."),
            ])),
        ],
        sources=[S_CHART, S_APY, S_APYFAQ, S_80CCD],
        verified=CHECKED,
    )
    return [elss, rfrb, apy]
