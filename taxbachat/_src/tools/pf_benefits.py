"""EPS pension calculator and EDLI death insurance calculator (round 85, English only). Scripts: static/t/eps-pension.js,
static/t/edli-cover.js. Tests: tests/eps_pension.json, tests/edli_cover.json.

Read on PIB (www.pib.gov.in) on 27 December 2026; PRID numbers are press release ids, relid the older ones:
  - 2330727 (31 Oct 2026): "The new EPS 2026 under the Code replaced the erstwhile Employees' Pension Scheme, 1995"; EDLI 2026
    replaced the 1976 scheme and "offers insurance benefits of up to ₹7 lakh".
  - 2002649 (5 Feb 2024): member's pension = "Pensionable Service X Pensionable Salary" / 70 (EPS, 1995).
  - relid 119902: "average of last sixty months' wages"; minimum pension Rs 1,000. relid 124740 (10 Aug 2015): "pro-rata basis for
    service at wage ceiling of Rs. 6,500/- per month upto 31.08.2014 and Rs. 15,000/- per month thereafter".
  - 2179689 (15 Oct 2025): "a member must complete at least 10 years of EPS membership"; 2109829: pension at 58, early from 50.
  - relid 155874 (2016): deferment "from 58 year to 60 year with 4% per year incentive".
  - 2029381 (28 Jun 2024): lump sum by completed months; 2 years 5 months at 15,000 = Rs 36,000.
  - 2314111 (Sep 2026): EPS contribution "calculated at 8.33% of ₹25,000 ... subject to the applicable ... scheme rules".
  - 1722880, 1786556, 2079391, 2106914: EDLI limits and the 2025 board decisions (Rs 50,000, two-month gap, six months).
NOT read (the Gazette, EPFO and labour ministry sites could not be opened): the text of the three 2026 schemes and of any later
amendment. So these are said on the pages to be unconfirmed: the cut for an early pension, the 2 bonus years, how service on each
side of 17 September 2026 is valued, the lump-sum table, and the EDLI working (35 times wages plus half the average balance)."""
from tools.schemes_retire import EPF, GOV

EPS, EDLI = "eps-pension-calculator", "edli-death-insurance-calculator"
VERIFIED = "2026-12-27"
OLD_GOV = "https://www.pib.gov.in/newsite/PrintRelease.aspx?relid="

P = dict(
    ceil=EPF["ceil"], mid=EPF["old_ceil"], old=6500,        # wage ceilings: now, from 1 Sep 2014, before that
    minp=EPF["min_pension"], age=EPF["eps_age"], years=EPF["eps_min_years"],
    early=50, last=60, up=4,                                 # first age, last age, % more for each year put off
    cut=4,                                                   # % less for each year early: NOT confirmed, the visitor can change it
    lump_m=29, lump_w=15000, lump=36000,                     # the one lump-sum example PIB gives (2029381)
    bonus=2, bonus_after=EPF["bonus_after"],                 # NOT confirmed, shown only as an extra line
)
I = dict(
    floor=250000, top=700000, top_old=600000, short=50000,
    ceil=EPF["ceil"], mid=EPF["old_ceil"],
    times=35, half=0.5, bal_max=175000,                      # the usual working: NOT confirmed
)
SCHEMES = ("Press Information Bureau, 31 October 2026: the new provident fund, pension and insurance schemes of 2026", GOV + "2330727")
CEILING = ("Press Information Bureau, September 2026: the EPFO wage ceiling goes from ₹15,000 to ₹25,000 a month", GOV + "2314111")


def tools(ui):
    fld, seg, sel, fs, opt, t = ui.fld, ui.seg, ui.sel, ui.fs, ui.opt, ui.tool

    eps_form = (
        fs("Your pension service",
           fld("yrs", "Years in the pension scheme", "All PF jobs added up, if you moved your PF each time. Your passbook shows a pension column",
               "20")
           + fld("mos", "And extra months", "0 to 11", "0")
           + fld("brk", "Months to take off for breaks", "Months inside those years with no PF paid, such as a gap between jobs", "0"))
        + fs("Your pay and your age",
             fld("wage", "Average basic pay and DA, a month", "Over your last 60 months in the job. Not your full salary", "15,000")
             + fld("start", "Age you want the pension to start", f"From {P['early']} to {P['last']}. The normal age is {P['age']}", str(P["age"])))
        + opt("Long service, or working after September 2026",
              fld("old", "Years before 1 September 2014", "Part of the years above. The pay limit then was ₹6,500", "0", dec=True)
              + fld("late", "Years from 17 September 2026", "Part of the years above. The PF pay limit is now ₹25,000", "0", dec=True)
              + fld("cut", "Cut for each year you start early, %", f"We could not confirm this figure. Blank uses {P['cut']}%", str(P["cut"]), dec=True))
    )
    eps = dict(
        slug=EPS, group="schemes", also=["salary"], order=14, who=["salaried", "senior"],
        name="EPS pension calculator",
        blurb="How much monthly pension your PF job will give you, what you lose by starting early, and what happens with less than "
              "10 years.",
        keywords=["eps pension", "pf pension", "employees pension scheme", "eps 95", "eps 2026", "early pension at 50", "pension after 10 years",
                  "pensionable salary", "eps withdrawal", "pension kitni milegi"],
        h1="EPS pension calculator",
        title="EPS pension calculator: your monthly PF pension",
        desc="EPS pension calculator: your monthly PF pension from your years of service and pay, the cut for starting early, and the lump "
             "sum under 10 years.",
        lede="Part of what your employer pays into PF goes to a pension scheme called EPS. Enter your years and your average basic pay to "
             "see the pension you may get each month.",
        form=eps_form, script="t/eps-pension.js", data=dict(P),
        example={"yrs": "20", "wage": "15000", "start": "58"},
        empty="Enter your years in the pension scheme and your average basic pay.",
        out_title="Your pension", rbar=True,
        next=[(EDLI, "If a PF member dies: the insurance for the family", "en"),
              ("epf-calculator", "Your PF lump sum at retirement"),
              ("pf-early-withdrawal-recompute", "Taking PF out before five years? The tax", "en")],
        assume="An estimate, not EPFO’s figure. It uses the formula the government published for the 1995 scheme. We could not open the text "
               "of the 2026 scheme to check it is unchanged. It leaves out service before November 1995 and any pension on higher pay.",
        small="Information, not advice. Not connected with EPFO.",
        sections=[
            ("A worked example", ui.table(["Step", "Amount"], [
                ["Meena’s average basic pay and DA", "₹15,000"],
                ["Years in the pension scheme", "20"],
                ["₹15,000 × 20 ÷ 70", "₹4,286 a month from 58"],
                ["If she starts at 55 instead: 3 years × 4% = 12% less", "₹3,771 a month"]])
             + "<p>All her service here is after 1 September 2014, or she typed no earlier years. The 4% cut is the figure we could not confirm.</p>"),
            ("Which rule covers which years", ui.table(["Your service", "Pay limit for the pension", "How sure are we?"], [
                ["Up to 31 August 2014", "₹6,500 a month", "Confirmed: a government release of August 2015"],
                ["1 September 2014 to 16 September 2026", "₹15,000 a month", "Confirmed: the same release"],
                ["From 17 September 2026", "₹15,000 or ₹25,000 a month", "Not settled: see below"]])
             + "<p>The PF pay limit rose to ₹25,000 on 17 September 2026. An EPFO press note says the pension contribution is then worked out on "
               "₹25,000, “subject to” the scheme rules. News reports also speak of an October 2026 change to the pension scheme that names "
               "₹15,000. We could not open that notice, so for years after 17 September 2026 this page shows both figures.</p>"),
            ("Who gets a pension, and who gets a lump sum", ui.bullets([
                f"<b>{P['years']} years or more</b> of service with contributions: a monthly pension, normally from {P['age']}.",
                f"<b>Less than {P['years']} years:</b> no monthly pension. You can take a lump sum, or keep your service and add to it in your next job.",
                "<b>The lump sum</b> depends on your completed months and your pay. The official table could not be opened. The government’s own "
                "example is ₹36,000 for 2 years 5 months at ₹15,000, and our rough figure is scaled from that one example.",
                "<b>Wait before you take it.</b> In October 2025 EPFO’s board agreed to a 36-month wait after leaving, in place of 2 months. "
                "Check what applies on your date.",
            ])),
            ("Starting early or late", ui.bullets([
                f"<b>Early, from {P['early']}.</b> The pension is cut for good for each year before {P['age']}. The rate most people quote is "
                f"{P['cut']}% a year. We could not confirm it for the 2026 scheme, so you can change it in the form.",
                f"<b>Later, up to {P['last']}.</b> A 2016 government review says the pension grows {P['up']}% for each year you put it off after {P['age']}.",
                f"<b>Least pension.</b> ₹{P['minp']:,} a month was the least under the 1995 scheme. We use it from {P['age']} on.",
            ])),
            ("Before you rely on this", ui.bullets([
                "Check that every old job’s PF was moved to your present account. Service that was not moved, or was paid out, may not count. The "
                + t("epf-passbook-reconciler", "passbook reconciler") + " helps you find gaps.",
                f"With {P['bonus_after']} years or more, people often speak of {P['bonus']} extra years being added. We could not confirm it, so it is a "
                "separate line in the working and not in the main figure.",
                "Ask EPFO for your own figure before you leave a job or choose an early pension. The choice is hard to undo.",
            ])),
            ("Questions", ui.faq([
                ("Does the pension go up each year?", "The government has said the 1995 scheme has no dearness allowance. So plan for the same amount "
                 "each month."),
                ("Is the pension taxed?", "A pension from past work is generally taxed as income. Use the "
                 + t("salary-simulator", "salary simulator") + " to see your tax."),
                ("Do I lose my PF money if I take the pension?", "No. The PF balance is separate and is paid to you as a lump sum."),
                ("Is anything I type sent anywhere?", "No. It is worked out in your browser. It may be kept on this device so you can come back to it; "
                 "Start again clears it."),
            ])),
        ],
        sources=[SCHEMES, CEILING,
                 ("Press Information Bureau, 5 February 2024: the pension formula", GOV + "2002649"),
                 ("Press Information Bureau, 10 August 2015: the 60-month average and the ₹6,500 and ₹15,000 periods", OLD_GOV + "124740"),
                 ("Press Information Bureau, 15 October 2025: ten years for a pension", GOV + "2179689"),
                 ("Press Information Bureau, 10 March 2025: the kinds of pension", GOV + "2109829"),
                 ("Press Information Bureau, 28 June 2024: the lump sum by completed months", GOV + "2029381"),
                 ("Labour ministry year-end review 2016: putting the pension off to 60", OLD_GOV + "155874")],
        verified=VERIFIED,
    )

    edli_form = (
        fs("About the PF member",
           sel("when", "When did the death happen?", [
               ("now", "17 September 2026 or later"), ("mid", "28 February 2025 to 16 September 2026"),
               ("y21", "28 April 2021 to 27 February 2025"), ("y20", "15 February 2020 to 27 April 2021"), ("old", "Before 15 February 2020")],
               "The limits were different at different times")
           + seg("job", "Was the member still in the job?", [("in", "Yes, PF was being paid"), ("gap", "On the rolls, PF had stopped"), ("left", "No, had left")])
           + '<div class="biz-k" data-k="gap">'
           + fld("stop", "Months since the last PF payment", "Count from the last month that was paid", "3") + "</div>"
           + seg("svc", "Had the 12 months before the death been in PF jobs?", [("yes", "Yes, all 12"), ("no", "No, less")],
                 "Two or more employers can count together"))
        + fs("Pay and PF balance",
             fld("wage", "Average basic pay and DA, a month", "Over the last 12 months. Used only for our estimate", "15,000")
             + fld("bal", "Average PF balance over those 12 months", "From the passbook. A rough figure is fine", "2,00,000")
             + fld("pf", "PF balance now", "Optional. The family gets this too", "3,00,000"))
    )
    edli = dict(
        slug=EDLI, group="family", also=["salary"], order=38, who=["salaried"],
        name="EDLI death insurance calculator",
        blurb="A PF member has died: how much insurance the family can claim, what else is due from PF, and the papers to collect.",
        keywords=["edli", "pf death claim", "pf insurance amount", "employees deposit linked insurance", "7 lakh insurance pf", "pf member died",
                  "nominee pf claim", "edli 2026", "pf death insurance", "form 20 pf"],
        h1="EDLI death insurance calculator",
        title="EDLI calculator: PF insurance when a member dies",
        desc="EDLI death insurance calculator: how much PF insurance a family can claim when a working member dies, and the PF and pension "
             "claims to make.",
        lede="Most people with a PF account have free life insurance through it, called EDLI. If a member has died, enter a few facts to see "
             "what the family can claim. Leave blank anything you don’t know.",
        form=edli_form, script="t/edli-cover.js", scripts=("t/biz-common.js",), data=dict(I),
        css=".biz-k[hidden]{display:none!important}",
        example={"when": "now", "job": "in", "svc": "yes", "wage": "12000", "bal": "200000", "pf": "300000"},
        empty="Choose when the death happened and add the pay or PF balance.",
        out_title="What the family can claim", rbar=True,
        next=[("death-in-family-path", "The whole list: what to do after a death, in order", "en"),  # round-90
              ("death-benefits-to-family-tax-sorter", "Which of the money is taxed, and in whose return", "en"),
              (EPS, "How the PF pension is worked out", "en"),
              ("tax-after-a-death", "The person’s last tax return, step by step")],
        assume="The limits come from government releases. The estimate between them uses a working we could not confirm, and we could not open the "
               "text of the 2026 insurance scheme. EPFO decides the amount. A company with its own group cover in place of EDLI may pay differently.",
        small="Information, not advice. Not connected with EPFO.",
        sections=[
            ("A worked example", "<p>Suresh died while working, after five years in his job. The death was after 17 September 2026.</p>"
             + ui.table(["Step", "Amount"], [
                 ["35 × average basic pay of ₹12,000", "₹4,20,000"],
                 ["Half of the average PF balance of ₹2,00,000", "₹1,00,000"],
                 ["Our estimate of the insurance", "₹5,20,000"],
                 ["The limits", "₹2,50,000 to ₹7,00,000"],
                 ["PF balance, paid as well", "₹3,00,000"]])
             + "<p>The limits come from government releases. The first three lines are the usual working, which we could not confirm.</p>"),
            ("Which limits cover which dates", ui.table(["Date of death", "At least", "At most"], [
                ["15 February 2020 to 27 April 2021", "₹2,50,000", "₹6,00,000"],
                ["28 April 2021 onwards", "₹2,50,000", "₹7,00,000"]])
             + "<p>These are for a member with 12 months of unbroken PF service. The insurance scheme of 1976 was replaced by a new one in 2026. "
               "The government’s note of 31 October 2026 says the new scheme pays up to ₹7 lakh. We found the ₹2.5 lakh lower limit only in "
               "releases about the older scheme, so ask EPFO to confirm it.</p>"),
            ("If there was a gap or a short job", ui.bullets([
                "<b>Less than 12 months.</b> On 28 February 2025 EPFO’s board agreed to pay at least ₹50,000. It can be more if the PF balance "
                "was bigger.",
                "<b>A gap of up to two months</b> between two jobs is treated as unbroken service, by the same decision.",
                "<b>PF had stopped.</b> The family can still claim if the death was within six months of the last contribution and the name was "
                "still on the employer’s rolls, by the same decision.",
                "We could not confirm the exact day these three changes began. If a claim is refused on one of these points, ask for the reason in writing.",
            ])),
            ("Three separate claims", ui.bullets([
                "<b>Insurance (EDLI).</b> One lump sum. The member paid nothing for it.",
                "<b>The PF balance.</b> All of it, with interest, to the person named as nominee, or to the family.",
                "<b>Monthly pension (EPS).</b> For the widow or widower, and for up to two children at a time until 25. If there is no such "
                "family, a nominee or a dependent parent may get it. Ask EPFO how much service it needs.",
            ])),
            ("Papers to collect", "<p>This is a practical list, not an official one. EPFO’s claim form will name what it needs.</p>" + ui.bullets([
                "Death certificate.",
                "The member’s PF number (UAN) and the employer’s name.",
                "Identity proof and Aadhaar of each person claiming.",
                "Bank account details of each person claiming.",
                "Proof of relationship, and birth certificates for children.",
                "If nobody was named as nominee: a family list or legal-heir paper. Ask EPFO which one it accepts.",
                "For a child: a bank account in the child’s own name. The labour ministry said in 2025 that a guardianship certificate is then not needed.",
            ]) + "<p>Start with the employer’s HR team, who normally sign the claim. If they do not help, go to the nearest EPFO office. "
                 "Nobody needs to pay an agent to claim.</p>"),
            ("Questions", ui.faq([
                ("Did the member have to sign up for this insurance?", "No. It comes with the PF account, and the member pays no premium."),
                ("What if the member died away from work?", "The government’s releases speak of death while in service. They don’t say it must happen at work. If you are unsure, make the claim and let EPFO decide."),
                ("Is the money taxed?", "It depends on which payment it is. The " + t("death-benefits-to-family-tax-sorter", "death benefits tax sorter")
                 + " goes through the common ones."),
                ("Is anything I type sent anywhere?", "No. It is worked out in your browser. It may be kept on this device so you can come back to it; "
                 "Start again clears it."),
            ])),
        ],
        sources=[SCHEMES, CEILING,
                 ("Press Information Bureau, 30 May 2021: the ₹2.5 lakh and ₹7 lakh limits", GOV + "1722880"),
                 ("Labour ministry year-end review 2021: ₹6 lakh before 28 April 2021, ₹7 lakh after", GOV + "1786556"),
                 ("Press Information Bureau, 30 November 2024: the limits continued from 28 April 2024", GOV + "2079391"),
                 ("Press Information Bureau, 28 February 2025: ₹50,000, the two-month gap and the six-month rule", GOV + "2106914"),
                 ("Press Information Bureau, 10 March 2025: pension for the family", GOV + "2109829"),
                 ("Labour ministry year-end review 2025: death claims for children", GOV + "2209767")],
        verified=VERIFIED,
    )
    return [eps, edli]
