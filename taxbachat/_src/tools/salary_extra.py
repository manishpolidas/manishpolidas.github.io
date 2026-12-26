"""Two salary tools: the relocation allowance calculator and the IT employee tax planner.

Law checked on 2026-12-10 against the Income-tax Act, 2025, the Finance Act, 2026 and the Income-tax Rules, 2026
(Notification No. 22/2026, 20 March 2026). The Income Tax Department's own pages refuse automated fetches, so rule
numbers come from the break data in data/salary.py, the search listing of rule 280, and taxguru's copy of the rules.
Scripts: static/t/sx-*.js."""

VERIFIED = "2026-12-10"

ACT = ("Income-tax Act, 2025, Gazette of India, 21 August 2025 (copy of the gazette)",
       "https://taxguru.in/wp-content/uploads/2025/08/Income-Tax-Act-2025.pdf")
RULES = ("Income-tax Rules, 2026: Notification No. 22/2026, G.S.R. 198(E), 20 March 2026",
         "https://www.incometaxindia.gov.in/w/notification-no.-22/2026-f.-no.-370142/41/2025-tpl-/-g.s.r.-198-e-")
RULES_TEXT = ("Text of the notified Income-tax Rules, 2026",
              "https://taxguru.in/income-tax/cbdt-notifies-income-tax-rules-2026-income-tax-forms.html")
R280 = ("Rule 280: allowances exempt under Schedule III items 12 and 13", "https://www.incometaxindia.gov.in/w/rule-280-1")
R15 = ("Rule 15: valuation of perquisites", "https://www.incometaxindia.gov.in/w/rule-15-23")
R279 = ("Rule 279: HRA limits for Schedule III item 11", "https://www.incometaxindia.gov.in/w/rule-279-1")
S392 = ("Income-tax Act, 2025, section 392: tax deducted from salary", "https://www.incometaxindia.gov.in/w/section-392-6")
EFILE = ("e-Filing portal: salaried individuals, deductions and house property loss",
         "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-1")

CSS = (".sx-h{font-size:1em;margin:1.2em 0 .4em}.sx-acts{padding-left:1.2em;margin:.4em 0}.sx-acts li{margin:.5em 0}"
       ".sx-l{display:block;font-size:.9em;color:var(--muted)}.sx-l a{color:var(--accText)}")


def tools(ui):
    fld, seg, sel, chk = ui.fld, ui.seg, ui.sel, ui.chk
    inr = ui.inr

    # ------------------------------------------------------------------ relocation allowance
    rform = (
        ui.fs("Your move",
              seg("kind", "What kind of move", [("transfer", "My employer transferred me"), ("join", "Moving for a new job")],
                  "The tax-free rules are written for transfers")
              + seg("mode", "How the costs were paid", [("direct", "Employer paid directly"), ("bills", "Reimbursed against bills"), ("cash", "Cash allowance")])
              + chk("bills", "I have bills and tickets for the moving costs", "Only matters for a cash allowance", on=True))
        + ui.fs("Moving costs",
                fld("travel", "Travel and fares for you and family", "Flights, trains, taxi to the new city", "40,000")
                + fld("goods", "Packing, moving and unpacking goods", "Packers and movers, transport", "60,000")
                + fld("insur", "Insurance of goods in transit", "", "5,000")
                + fld("hotel", "Temporary hotel stay: total cost", "", "90,000")
                + fld("hotel_days", "Days in the hotel", "", "10", dec=True))
        + ui.fs("Other parts of the package",
                fld("lump", "Lump-sum relocation or settling-in allowance", "", "1,00,000")
                + fld("lump_spent", "Part of it you spent on the move, with bills", "Blank means none", "0")
                + fld("brok", "Brokerage for your new rented home, paid by your employer", "", "0")
                + fld("deposit", "Rent deposit paid by your employer", "A deposit you will get back or repay", "0")
                + fld("rate", "SBI lending rate for the deposit, % a year", "Take it from SBI’s site for 1 April 2026. Blank: interest not counted", "", dec=True)
                + fld("deposit_months", "Months the deposit stays with you this tax year", "Blank means 12", "12", dec=True)
                + fld("bonus", "Joining or relocation bonus paid with it", "", "0")
                + fld("repaid", "Of that bonus, the part you repay in the same tax year", "For the early-exit case; blank means none", "0"))
        + ui.fs("For the extra tax",
                seg("regime", "Regime", [("new", "New"), ("old", "Old")], p="regime")
                + fld("salary", "Your gross salary a year", "Before this package; blank skips the tax", "18,00,000", p="salary")
                + fld("ded", "Old regime deductions", "80C, 80D and the rest (now sections 123 to 154). Old regime only", "0")
                + fld("age", "Your age on 31 March", "", "30", p="age"))
    )
    reloc = dict(
        slug="relocation-allowance-calculator", group="salary", order=22,
        name="Relocation allowance calculator",
        blurb="Which parts of a transfer or relocation package are tax-free and which are taxed, the extra tax, and what to keep if you leave early.",
        keywords=["relocation", "transfer allowance", "joining bonus", "clawback", "relocation bonus", "moving expenses", "packers and movers",
                  "temporary accommodation", "settling in allowance", "brokerage", "rule 280"],
        h1="Relocation allowance calculator",
        lede="Enter the parts of your relocation or transfer package. Each one is marked tax-free or taxable, with the reason and the rule, "
             "and you see the extra tax it adds for 2026-27.",
        form=rform, script="t/sx-reloc.js", css=CSS, layout="stack",
        example={"kind": "transfer", "mode": "bills", "travel": "40000", "goods": "60000", "insur": "5000", "hotel": "90000", "hotel_days": "10",
                 "lump": "100000", "lump_spent": "0", "bonus": "200000", "salary": "1800000", "regime": "new"},
        related=["travel-and-daily-allowances-for-work", "housing-from-your-employer", "interest-free-loans-from-your-employer", "restructure-your-ctc"],
        who=["salaried"],
        out_title="Your relocation package, 2026-27",
        empty="Enter the parts of your package to see what is taxable.",
        assume="It treats the amounts as paid in the tax year, for a resident with your gross salary and no other change. A transfer is a move your employer orders for "
               "your current job; a move for a new job is treated cautiously as taxable. It works your tax with and without the taxable part.",
        sections=[
            ("How each part is treated", ui.table(
                ["Part of the package", "Treatment", "Why"],
                [["Fares, goods moved, transit insurance", "Tax-free on a transfer, to the extent actually spent", "Allowance to meet the cost of transfer, travel and moving goods: Schedule III of the Income-tax Act, 2025 with rule 280 (was section 10(14) and rule 2BB). Kept in the new regime too."],
                 ["Hotel on arrival", "Tax-free for 15 days or less on a transfer; longer, the whole stay is valued", "Rule 15: the lower of the bill and 24% of salary for the days"],
                 ["Lump-sum allowance", "Taxable, except what you spend on the move and can show bills for", "An allowance not spent on the move is salary"],
                 ["Brokerage", "Taxable", "Your employer is paying your personal expense, a perquisite"],
                 ["Rent deposit", "Only the notional interest is taxed", "Treated as an interest-free loan, at the SBI rate; not valued while your loans from the employer total ₹2 lakh or less (rule 15)"],
                 ["Joining bonus", "Taxable", "It is salary, however it is paid"]])),
            ("Worked example", "<p>You are transferred, on a salary of ₹18 lakh in the new regime. Your employer pays ₹40,000 of fares, ₹60,000 for movers and ₹5,000 for insurance against bills, "
             "a hotel for 10 days at ₹90,000, a ₹1 lakh lump sum with no bills and a ₹2 lakh bonus. Fares, goods and insurance (₹1,05,000) and the 10-day hotel (₹90,000) are tax-free. "
             "The lump sum and the bonus (₹3 lakh) are taxable. Taxable income goes from ₹17.25 lakh to ₹20.25 lakh: ₹2.75 lakh at 20% and ₹25,000 at 25% is ₹61,250, plus 4% cess, ₹63,700.</p>"),
            ("Leaving early: the clawback", ui.bullets([
                "Joining and relocation bonuses usually carry a clause: leave within 12 or 24 months and you repay all or part.",
                "Tax was deducted when you got the bonus. If you repay it in the same tax year, your employer can reduce your salary and TDS. Put the repaid amount in the calculator to see the tax saved.",
                "If you repay it in a later year, there is no simple provision that hands back the tax. Keep the repayment receipt, check whether you repay the gross or the after-tax amount, and ask a chartered accountant before you claim anything.",
                "Read the clause on pro-rata repayment before you accept."])),
            ("Common mistakes", ui.bullets([
                "Treating a cash allowance as tax-free without bills. The exemption covers only what you actually spent.",
                "Staying in the hotel for 16 days. The 15-day relief goes for the whole stay.",
                "Assuming a move for a new job is a transfer. It isn’t, and payroll practice varies.",
                "Forgetting that brokerage and deposits paid by the employer appear in Form 130 as perquisites."])),
            ("Questions", ui.faq([
                ("Does the exemption depend on the regime?", "The transfer and travel allowances in Schedule III items 12 and 13 are kept in the new regime, so the exemption is the same in both. The regime changes only the tax on what is taxable."),
                ("Can my employer pay the movers directly?", "Yes. Expenses on transfer paid to vendors are not a perquisite. Keep the invoices anyway."),
                ("What if my employer taxed all of it?", "Ask payroll for the bills to be considered before the year-end. If it still taxes them, claim the exempt part in your return and keep the bills."),
            ])),
            ("What to check", "<p>Rule numbers here come from the Income-tax Rules, 2026 as listed under sources. The Income Tax Department’s pages could not be opened by this site’s checks, so "
             "confirm the hotel relief for 15 days and the treatment of a move for a new job against the notified rules, or with a chartered accountant, for a large package.</p>"),
        ],
        sources=[ACT, RULES, RULES_TEXT, R280, R15, S392],
        verified=VERIFIED,
    )

    # ------------------------------------------------------------------ IT employee tax planner
    pform = (
        ui.fs("Your pay for 2026-27",
              fld("fixed", "Fixed pay a year", "Gross salary before bonus and stock, with your employer’s NPS inside it", "30,00,000", p="salary")
              + fld("bonus", "Variable bonus", "What you expect to be paid", "3,00,000")
              + fld("rsu", "RSUs vesting: value at vest", "Share price on each vest date times shares", "8,00,000")
              + fld("esop", "ESOP exercise perquisite", "Market value at exercise less the price you paid", "0")
              + fld("age", "Your age on 31 March", "", "30", p="age"))
        + ui.fs("Provident fund and NPS",
                fld("basic", "Basic pay a year", "Blank means 40% of fixed pay", "12,00,000", p="basic")
                + fld("epf", "Your PF a year", "Employee share", "1,44,000", p="epf")
                + fld("epfer", "Employer’s PF a year", "", "1,44,000")
                + fld("enps", "Employer’s NPS a year", "", "0"))
        + ui.fs("Rent and home loan",
                fld("hra", "HRA a year", "", "5,00,000", p="hra")
                + fld("rent", "Rent you pay a year", "", "4,20,000", p="rent")
                + seg("city", "Where you rent", [("metro", "8 big cities"), ("other", "Elsewhere")], "Mumbai, Delhi, Kolkata, Chennai, Bengaluru, Hyderabad, Pune, Ahmedabad: 50% of basic; elsewhere 40%", p="city")
                + fld("home", "Home-loan interest a year", "Home you live in", "0", p="home"))
        + ui.fs("Deductions and other income",
                fld("c80", "Other 80C investments", "PPF, ELSS, life insurance, children’s tuition: not your PF", "0")
                + fld("d80", "Health insurance premiums (80D): you and family", "Counted up to ₹25,000 (₹50,000 if you are 60 or older)", "0")
                + fld("d80p", "Health insurance premiums (80D): your parents", "Counted up to ₹25,000 (₹50,000 if a parent is 60 or older)", "0")
                + seg("parsen", "Is a parent 60 or older?", [("no", "No"), ("yes", "Yes")])
                + fld("other", "Other income", "Interest, rent after 30%, at slab rates", "0"))
    )
    plan = dict(
        slug="it-employee-tax-planner", group="salary", also=["invest"], order=24,
        name="IT employee tax planner",
        blurb="Fixed pay, bonus, RSUs, ESOPs, PF, NPS, HRA and a home loan in one place: tax in both regimes, monthly TDS and the next steps ranked by saving.",
        desc="IT employee tax planner: fixed pay, bonus, RSUs, ESOPs, PF, NPS, HRA and a home loan in one place, tax "
             "in both regimes, monthly TDS and next steps by saving.",
        keywords=["it employee", "software engineer", "rsu", "esop", "variable pay", "tax planning", "tds", "7.5 lakh cap", "employer pf", "employer nps", "tech"],
        h1="IT employee tax planner",
        lede="For a salaried tech worker with a bonus and stock. Enter the year’s pay and your deductions to see the tax in both regimes, the TDS to expect, "
             "what stock adds, and what to do next.",
        form=pform, script="t/sx-itplan.js", css=CSS, layout="stack",
        example={"fixed": "3000000", "bonus": "300000", "rsu": "800000", "basic": "1200000", "epf": "144000", "epfer": "144000", "hra": "500000", "rent": "420000", "city": "metro"},
        related=["employer-nps-contribution", "employer-pf-contribution", "hra-exemption", "section-80c", "health-insurance-80d", "home-loan-interest-24b",
                 "restructure-your-ctc", "choose-the-cheaper-regime", "esop-tax-deferral-at-startups", "foreign-tax-credit-on-rsus"],
        who=["salaried", "highearner"],
        out_title="Your tax plan, 2026-27",
        empty="Enter your fixed pay to see your plan.",
        assume="Tax year 2026-27, a resident, with RSU and ESOP value taxed as salary in the year they vest or are exercised. Employer PF, NPS and superannuation above ₹7.5 lakh are taxed "
               "as a perk (the interest on the excess is left out). NPS counts as part of fixed pay, then comes off as a deduction up to 14% of basic in the new regime, 10% in the old. "
               "Home-loan interest is for a home you live in, old regime only, up to ₹2 lakh. Capital gains on shares you sell later are not included.",
        sections=[
            ("How it works", ui.steps([
                ("Add the pay", "Fixed pay, bonus, RSU value at vest and the ESOP perquisite are all salary. Employer PF and NPS above ₹7.5 lakh a year are added too."),
                ("Run both regimes", "The new regime takes the ₹75,000 standard deduction and the employer NPS deduction. The old regime adds the HRA exemption, 80C, 80D (now sections 123 and 126) and home-loan interest."),
                ("Estimate TDS", "Your employer spreads the tax on fixed pay over the months and adds the extra when the bonus, vest or exercise lands. Under section 392 of the Act it works from your declarations."),
                ("Rank the next steps", "Each step is worked on your own numbers, in the regime that costs less.")])),
            ("Worked example", "<p>Fixed pay ₹30 lakh, a ₹3 lakh bonus and ₹8 lakh of RSUs make ₹41 lakh of salary. In the new regime, after the ₹75,000 standard deduction, taxable income is ₹40,25,000: "
             "₹20,000 + ₹40,000 + ₹60,000 + ₹80,000 + ₹1,00,000 for the slabs up to ₹24 lakh, then 30% on ₹16,25,000, which is ₹4,87,500, so ₹7,87,500 plus 4% cess, ₹8,19,000. "
             "The old regime depends on your HRA and deductions, and the page shows which wins.</p>"),
            ("The ₹7.5 lakh cap", "<p>What your employer puts into EPF, NPS and superannuation together is tax-free only up to ₹7.5 lakh a year. The excess is taxed as a perquisite, "
             "and so is the interest or return on it. Most people are far below it. It matters for high earners with large PF and NPS.</p>"),
            ("Common mistakes", ui.bullets([
                "Counting RSUs at the grant value. Tax is on the market value on the vest date.",
                "Forgetting that RSU and ESOP tax is taken by selling shares, so your payslip shows lower stock than you expect.",
                "Claiming HRA and rent in the new regime. It has no HRA exemption.",
                "Choosing a regime in April and never checking after the bonus and vests are known. You can change at filing."])),
            ("Questions", ui.faq([
                ("Can I switch regimes during the year?", "You tell your employer which regime to use for TDS and can change it. When you file your return you can pick either, if you have no business income."),
                ("Are RSUs taxed twice?", "Once as salary at vest. When you sell, the gain above the vest value is capital gains. See the " + ui.tool("rsu-tax-calculator", "RSU tax calculator") + "."),
                ("Where do foreign RSUs go?", "They are salary here as well; the foreign tax credit needs Form 67 for 2025-26 and earlier (Form 44 replaces it from 2026-27, rule 76). See the break on foreign tax credit for RSUs."),
            ])),
        ],
        sources=[ACT, RULES, RULES_TEXT, R15, R279, S392, EFILE],
        verified=VERIFIED,
    )
    return [reloc, plan]
