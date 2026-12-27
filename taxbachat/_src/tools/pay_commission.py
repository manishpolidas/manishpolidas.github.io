"""8th Pay Commission what-if calculator and central pension DR calculator (round 86, English only). Scripts:
static/t/pay-commission.js and static/t/pension-dr.js, both with static/t/da-rates.js (the official rates by month).
Tests: tests/pay_commission.json, tests/pension_dr.json.

Everything official here was read on www.pib.gov.in on 27 December 2026 (quotes in VERIFY.md, round-86 block). No official fitment
factor, new DA or start date was found: they are visitor guesses, never preset. PIB gives the extra pension from age 80 only as a
range (20% to 100%), so the rate is a visitor field too. Recheck DA_NOW when the January 2027 instalment is announced."""

CPC, DR = "8th-pay-commission-salary-estimator", "central-pension-da-calculator"
VERIFIED = "2026-12-27"
READ = "27 December 2026"
DA_OLD, DA_NOW = 60, 63        # % of basic pay or pension from 1 January 2026 and 1 July 2026; also in static/t/da-rates.js

_P = "https://www.pib.gov.in/PressReleasePage.aspx?PRID="
SRC_DA = ("PIB, 28 October 2026: DA and DR up 3% over 60% from 1 July 2026", _P + "2329485")
SRC_DA_JAN = ("PIB, 18 April 2026: DA and DR up 2% over 58% from 1 January 2026", _P + "2253244")
SRC_TOR = ("PIB, 28 October 2025: terms of reference of the 8th Central Pay Commission", _P + "2183290")
SRC_SET = ("PIB, 8 January 2026: Department of Expenditure year-end note, the Commission is constituted", _P + "2212546")
SRC_MEMO = ("PIB, 5 March 2026: the Commission invites representations", _P + "2235767")
SRC_HRA = ("PIB, 28 June 2017: HRA rates for X, Y and Z cities", _P + "1494113")
SRC_DR24 = ("PIB, 30 October 2024: DR is paid on basic pension including additional pension", _P + "2069682")
SRC_80 = ("PIB, 19 December 2018: additional pension after 80 years of age", _P + "1556641")


def _cpc(ui):
    fld, seg, sel, fs, t = ui.fld, ui.seg, ui.sel, ui.fs, ui.tool
    form = (
        fs("Your pay today",
           fld("basic", "Basic pay a month, ₹", "From your payslip", "50,000")
           + fld("da", "DA you get now, %", f"{DA_NOW}% from 1 July 2026. Change it after a new announcement", str(DA_NOW), dec=True, val=str(DA_NOW))
           + sel("city", "HRA", [("x", "X city, 50 lakh people or more: 30%"), ("y", "Y city, 5 to 50 lakh: 20%"), ("z", "Z city, below 5 lakh: 10%"),
                                 ("none", "I don’t get HRA")], "None if you live in a government house", pick="x")
           + fld("oth", "Other allowances a month, ₹", "Optional. Kept the same in the what-if", "0"))
        + fs("Your guesses",
             fld("fit", "Fitment factor", "Your guess: new basic ÷ basic today. No official figure exists", "Your guess", dec=True)
             + fld("nda", "DA after the change, %", "Your guess. Type 0 if you think DA will start again from zero", "Your guess", dec=True)
             + fld("nhra", "HRA after the change, %", "Your guess. Blank keeps today’s rate", "", dec=True),
             note="None of these has been announced. Try a low, a middle and a high guess.")
        + ui.opt("Arrears and tax",
             ui.date("start", "New pay counts from", "Your guess")
             + ui.date("paid", "First month you are paid the new pay", "Your guess. Arrears cover the months before it")
             + ui.chk("hraarr", "Count HRA in the arrears too", "Last time, new pay and new allowances did not start together")
             + seg("rg", "Tax regime", [("new", "New"), ("old", "Old")], p="regime")
             + fld("ded", "Deductions, old regime, ₹", "For the year", "0"))
    )
    return dict(
        slug=CPC, group="salary", order=52, who=["govt", "salaried"],
        name="8th Pay Commission what-if calculator",
        blurb="A what-if, not an announcement: type your own guess of the fitment factor and DA to see the pay, arrears and tax it would mean.",
        keywords=["8th pay commission", "8th cpc", "8th pay commission salary calculator", "fitment factor", "8th pay commission arrears",
                  "central government salary", "new basic pay", "8th pay commission kab lagega", "8th cpc salary", "pay revision", "da merger"],
        h1="8th Pay Commission salary: a what-if calculator",
        title=f"8th Pay Commission what-if calculator, FY {ui.TAX_YEAR}",
        desc="8th Pay Commission what-if calculator, not an announcement: type your own guess of the fitment factor and DA to see pay, arrears and tax.",
        lede=f"<b>This is a what-if, not an announcement.</b> We found no official fitment factor, new DA or start date as of {READ}. "
             "You type your own guesses, and this page does the sums.",
        form=form,
        script="t/pay-commission.js", scripts=("t/biz-common.js", "t/da-rates.js"),
        example={"basic": "50000", "da": str(DA_NOW), "city": "x", "fit": "2", "nda": "0", "start": "2026-04-01", "paid": "2027-04-01", "rg": "new"},
        empty="Enter your basic pay and your own guesses.",
        out_title="Your what-if",
        rbar=True,
        next=[("salary-arrears-relief-calculator", "Got real arrears? Work out the relief"),
              (DR, "A pensioner at home? Pension with the current DR", "en"),
              ("in-hand-salary-calculator", "Your in-hand pay today")],
        assume="New basic is basic × your factor. Yearly increments, promotions, pay-level rounding and NPS cuts are left out. Tax uses the "
               f"{ui.TAX_YEAR} rates, even for a later year, with no other income.",
        small="Information, not advice. Not connected with the Pay Commission or any government office.",
        sections=[
            (f"What is official, as of {READ}", ui.bullets([
                "<b>It has been set up.</b> The government has constituted the 8th Central Pay Commission to review pay, allowances and pensions.",
                "<b>Its terms are approved.</b> The Cabinet did this on 28 October 2025. The Commission must make its recommendations within 18 months "
                "of being constituted, and may send interim reports.",
                "<b>It asked for views.</b> In March 2026 it invited employees, pensioners and unions to write in.",
                "<b>Report.</b> We found no PIB release saying that it has given its report, or that the government has accepted one.",
                "<b>Start date.</b> Not fixed in anything we read. PIB said only that, going by the usual ten-year gap, the effect “would normally be "
                "expected from 01.01.2026”.",
            ]) + "<p>We read these on the Press Information Bureau (PIB) site. We could not open the Commission’s own site, so check there or on PIB "
                 "for anything newer.</p>"),
            ("A worked example", "<p>Asha’s basic pay is ₹50,000 in an X city. She tries a factor of 2, with DA starting again from 0. We chose 2 because it "
             "is a round number, not because it is likely.</p>"
             + ui.table(["Part of pay", "Today", "Her what-if"], [
                 ["Basic pay", "₹50,000", "₹1,00,000"],
                 [f"DA: {DA_NOW}%, then 0%", "₹31,500", "₹0"],
                 ["HRA: 30%", "₹15,000", "₹30,000"],
                 ["Total a month", "₹96,500", "₹1,30,000"]])
             + "<p>Her basic doubles, but her pay goes up by ₹33,500, about 35%. That is because the DA she gets today is folded in.</p>"
             "<p>If the new pay counted for the 12 months from April 2026 to March 2027 and came only after that, her arrears of basic and DA would be "
             "₹2,26,500.</p>"),
            ("Why a big factor can mean a small rise", "<p>A factor is applied to basic pay alone. Today you already get DA on top. If DA starts again "
             f"from zero, a factor of {1 + DA_NOW / 100:.2f} would only give back your basic plus DA of today. Any real rise in these two comes from "
             "the part above that.</p>"),
            ("Common mistakes", ui.bullets([
                "<b>Treating a news figure as final.</b> A demand by a union or a guess in the news is not a decision.",
                "<b>Multiplying the whole salary.</b> The factor is for basic pay, not for DA, HRA or other allowances.",
                "<b>Spending arrears early.</b> There may be fewer months of arrears than you hope, or none.",
                "<b>Forgetting tax.</b> Arrears are taxed in the year you get them. Relief may cut that, but you must claim it.",
            ])),
            ("Questions", ui.faq([
                ("What is the fitment factor?", "The number your old basic pay is multiplied by to get the new one."),
                ("Will HRA be in the arrears?", "Nobody can say yet. After the 7th Pay Commission, new allowances counted only from 1 July 2017, "
                 "so we leave HRA out unless you tick the box."),
                ("What is the relief on arrears?", "When pay for earlier years comes late, section 157 (old section 89) can take off the extra tax. You file Form 39 "
                 f"to claim it. This page gives a rough figure; use the {t('salary-arrears-relief-calculator', 'arrears relief calculator')} for real arrears."),
                ("Does this work for state government staff?", "Not directly. States decide their own pay, DA and HRA."),
                ("Is anything I type sent anywhere?", "No. It is worked out in your browser. It may be kept on this device; Start again clears it."),
            ])),
        ],
        sources=[SRC_SET, SRC_TOR, SRC_MEMO, SRC_DA, SRC_DA_JAN, SRC_HRA], verified=VERIFIED,
    )


def _dr(ui):
    fld, seg, fs, t = ui.fld, ui.seg, ui.fs, ui.tool
    form = (
        fs("Your pension",
           seg("who", "Whose pension is it?", [("own", "My own pension"), ("family", "Family pension")])
           + fld("basic", "Basic pension a month, ₹", "Before DR, and before any cut for a lump sum you took", "30,000")
           + fld("cut", "Cut for the lump sum you took, a month, ₹", "Commutation. 0 if none, or if it has been restored", "0")
           + fld("age", "Your age", "The extra pension starts after 80", "70", p="age")
           + fld("extra", "Extra pension for age, %", "Only after 80. See your pension order or ask your bank", "", dec=True))
        + fs("Dearness relief (DR)",
             fld("dr", "DR now, %", f"{DA_NOW}% from 1 July 2026", str(DA_NOW), dec=True, val=str(DA_NOW))
             + fld("old", "DR before that, %", f"{DA_OLD}% until 30 June 2026", str(DA_OLD), dec=True, val=str(DA_OLD))
             + ui.date("start", "New DR counts from", "1 July 2026 for the present rate", val="2026-07-01")
             + ui.date("paid", "First month you got the new DR", "For arrears. Blank if you don’t need them"))
        + ui.opt("Tax",
             fld("inc", "Other income for the year, ₹", "Interest, rent and so on", "0")
             + seg("rg", "Tax regime", [("new", "New"), ("old", "Old")], p="regime")
             + fld("ded", "Deductions, old regime, ₹", "For the year", "0"))
    )
    return dict(
        slug=DR, group="salary", also=["family"], order=46, who=["senior", "govt"],
        name="Central pension DR calculator",
        blurb=f"Your central government pension with dearness relief at {DA_NOW}%, the extra pension after 80, DR arrears and the tax for the year.",
        keywords=["dearness relief", "pension da calculator", "dr arrears", "central government pension", "pension calculator", "dr rate july 2026",
                  "additional pension 80 years", "family pension dr", "pension kitni milegi", "da arrears pensioners", "63 percent dr"],
        h1="Central government pension calculator with DR",
        title=f"Central pension DR calculator, {DA_NOW}% DR, FY {ui.TAX_YEAR}",
        desc=f"Central pension DR calculator: monthly pension with {DA_NOW}% dearness relief, the extra after 80, DR arrears and the tax.",
        lede=f"Dearness relief (DR) is added to your basic pension to keep up with prices. It is {DA_NOW}% from 1 July 2026. Enter your basic pension to "
             "see what you should get each month and any arrears.",
        form=form,
        script="t/pension-dr.js", scripts=("t/biz-common.js", "t/da-rates.js"),
        example={"who": "own", "basic": "30000", "cut": "0", "age": "70", "dr": str(DA_NOW), "old": str(DA_OLD), "start": "2026-07-01",
                 "paid": "2026-11-01", "rg": "new"},
        empty="Enter your basic pension for one month.",
        out_title="Your monthly pension",
        rbar=True,
        next=[("commuted-pension-calculator", "Took a commuted pension lump sum? See the tax", "en"),
              ("retiree-monthly-income-planner", "Plan a monthly income from your savings", "en"),
              (CPC, "8th Pay Commission: try a what-if", "en"),
              ("family-pension-tax-calculator", "Family pension: work out the tax")],
        assume="DR is worked on the basic pension before the lump-sum cut, plus any extra pension for age. Medical allowance and bank rounding are left out. "
               "The tax takes twelve months at this pension, after the standard deduction.",
        small="Information, not advice. For central government pensions. State, bank and EPS pensions follow other rules. Not connected with any "
              "government office or bank.",
        sections=[
            ("A worked example", "<p>Mr Rao’s basic pension is ₹30,000. The new DR counts from 1 July 2026, but his bank first paid it in November.</p>"
             + ui.table(["Step", "Amount"], [
                 ["Basic pension", "₹30,000"],
                 [f"DR at {DA_NOW}%", "₹18,900"],
                 ["Pension a month", "₹48,900"],
                 [f"Rise from {DA_OLD}% to {DA_NOW}%", "₹900 a month"],
                 ["Arrears, July to October: 4 × ₹900", "₹3,600"]])
             + "<p>His neighbour is 82 and has the same basic pension. Her pension order gives her 20% extra. Her basic with the extra is ₹36,000, DR on it "
               "is ₹22,680, and she gets ₹58,680.</p>"),
            ("The official DR rates", ui.table(["From", "DR"], [
                ["1 July 2025", "58%"], ["1 January 2026", f"{DA_OLD}%"], ["1 July 2026", f"{DA_NOW}%"]])
             + f"<p>The Cabinet approved {DA_NOW}% on 28 October 2026, as a rise of 3% over {DA_OLD}%. Employees get DA at the same rate. We read this on the "
               f"Press Information Bureau (PIB) site on {READ}. When a new rate is announced, type it in and move the old one down.</p>"),
            ("The extra pension after 80", "<p>A central government pensioner gets an additional pension after completing 80 years. PIB puts it at “20% to "
             "100%”. It says family pension goes up by 20% to 100% too.</p>"
             "<p>The rate rises with age, but we could not open the official table of ages, so this page does not fill it in. Your pension order or "
             "your bank’s pension branch can tell you. DR is paid on this extra as well.</p>"),
            ("If your pension looks short", ui.steps([
                ("Check the basic", "Use the basic pension in your pension order, not the amount that reaches your bank."),
                ("Check the cut", "If you took a lump sum at retirement, a fixed amount is taken off each month. DR is usually still worked on the full "
                 "basic pension. We could not confirm this in an official text, so ask your bank."),
                ("Check your age", "Past 80? See if the extra has been added."),
                ("Ask in writing", "Write to your bank’s pension branch with the figures from this page, and ask for a pension slip."),
            ])),
            ("Questions", ui.faq([
                ("Is DR taxed?", "Yes. DR is part of your pension, and pension is taxed as salary. Tax on a family pension is worked out in another way: use the "
                 + t("family-pension-tax-calculator", "family pension tax calculator") + "."),
                ("What is the difference between DA and DR?", "DA is for people in service and DR is for pensioners. The rate is the same."),
                ("I turned 80 during the arrears months. What now?", "This page uses one age for all the months. Work out the months before and after "
                 "separately."),
                ("Will the 8th Pay Commission change my pension?", f"It has been asked to look at pensions, but we found no decision as of {READ}."),
                ("Is anything I type sent anywhere?", "No. It is worked out in your browser. It may be kept on this device; Start again clears it."),
            ])),
        ],
        sources=[SRC_DA, SRC_DA_JAN, SRC_DR24, SRC_80, SRC_TOR], verified=VERIFIED,
    )


def tools(ui):
    return [_cpc(ui), _dr(ui)]
