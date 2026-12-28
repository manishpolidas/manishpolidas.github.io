"""Two high-intent tools: the old vs new regime breakeven finder and the last-minute tax saver before 31 March."""
import config as C

SRC = [("Income Tax Department: tax slabs, rebate and deductions for individuals", "https://incometaxindia.gov.in/"),
       ("Union Budget 2026-27: Finance Bill and Memorandum", "https://www.indiabudget.gov.in/"),
       ("Income-tax Act, 2025 on India Code", "https://www.indiacode.nic.in/"),
       ("NPS Trust and PFRDA: tier I contributions and tax benefits", "https://www.pfrda.org.in/"),
       ("EPFO: employee contribution of 12%", "https://www.epfindia.gov.in/"),
       C.NPS_80CCE]


def tools(ui):
    fld, seg, sel, chk = ui.fld, ui.seg, ui.sel, ui.chk
    css = (".qw-h{margin:1.2em 0 .3em;font-size:1em}.qw-s{margin:0 0 .5em;color:var(--muted)}.qw-cd{margin:.6em 0}"
           ".qw-btns{display:flex;flex-wrap:wrap;gap:.5rem}.qw-btns .btn{min-height:40px}")

    breakeven = dict(
        slug="regime-breakeven-finder", group="salary", also=["tax"], order=12,
        name="Old vs new regime breakeven finder",
        blurb="The one number to beat: how much old-regime deductions you need before the old regime costs less than the new.",
        keywords=["breakeven", "old vs new", "which regime", "deductions needed", "80c", "hra", "magic number", "2026-27"],
        title="Breakeven deductions for the old regime",
        h1="Breakeven finder: the deductions at which the old regime wins",
        lede="Type your salary. The page finds the total old-regime deductions, beyond the standard deduction, at which "
             "both regimes cost the same, and shows how a typical person could reach it.",
        form=(ui.fs("Your pay",
                    fld("sal", "Gross salary for the year", "Before any deduction, from your payslip or Form 130 (Form 16)",
                        "15,00,000", p="salary")
                    + seg("age", "Your age on 31 March 2027", [("30", "Under 60"), ("60", "60 to 79"), ("80", "80 or more")],
                          small="Seniors get a higher old-regime exemption and a ₹50,000 health limit")
                    + ui.opt("Rent, basic pay and employer NPS",
                             seg("city", "Where you rent", [("metro", "8 big cities"), ("other", "Elsewhere")], p="city",
                                 small="Mumbai, Delhi, Kolkata, Chennai, Bengaluru, Hyderabad, Pune, Ahmedabad: 50% of basic; elsewhere 40%")
                             + fld("rent", "Monthly rent", "Leave blank if you do not pay rent", "20,000")
                             + fld("bp", "Basic pay as a share of salary, %", "Usually 40 to 50", "50", dec=True, val="50")
                             + fld("enps", "Employer NPS a year", "Your employer’s own contribution to your NPS, if any", "0")
                             + chk("psen", "A parent is 60 or older", "Lifts the parents’ health limit to ₹50,000")))),
        script="t/qw-breakeven.js", scripts=["t/qw-common.js"],
        example={"sal": "1800000", "age": "30", "rent": "25000", "city": "metro"},
        css=css,
        related=["choose-the-cheaper-regime", "section-80c", "health-insurance-80d", "nps-extra-50000", "hra-exemption",
                 "home-loan-interest-24b", "standard-deduction"],
        sections=[
            ("In short", "<p>For a salaried resident under 60 with no rent and no employer NPS: up to a salary of ₹12.75 lakh the new regime has no tax, so there is no breakeven. At ₹15 lakh the old regime needs ₹5,43,748 of deductions beyond the standard deduction to match the new regime; at ₹18 lakh, ₹6,41,666; at ₹20 lakh, ₹7,08,332; and from ₹25 lakh upwards about ₹8 lakh. The usual 80C and 80D (now sections 123 and 126) come to ₹1,75,000, so most people at these salaries are better off in the new regime unless they also have HRA, a home loan and NPS.</p>"),
            ("How the breakeven works", ui.bullets([
                "The new regime has lower rates and a ₹75,000 standard deduction but allows almost no other deductions. "
                "The old regime has higher rates and a ₹50,000 standard deduction, but lets you deduct 80C, 80D, HRA, "
                "home-loan interest and more.",
                "The page computes the new-regime tax, then raises the old-regime deductions rupee by rupee (by bisection) "
                "until the old regime’s tax drops to the same figure. That deduction is your breakeven. Both sides use the "
                "same tax engine: rebate, surcharge, marginal relief and 4% cess.",
                "If your new-regime tax is nil (taxable income up to ₹12 lakh, a salary up to ₹12.75 lakh), there is "
                "nothing to beat and the new regime wins whatever you claim."])),
            ("What counts toward the breakeven", ui.table(
                ["Deduction", "Most you can claim"],
                [["HRA exemption (least of HRA, rent over 10% of basic, 50% or 40% of basic)", "Depends on rent"],
                 ["80C, now section 123", "₹1,50,000"], ["80D for you: ₹25,000, or ₹50,000 at 60 or older", "₹25,000 to ₹50,000"],
                 ["80D for parents: ₹25,000, or ₹50,000 if a parent is 60 or older", "₹25,000 to ₹50,000"],
                 ["NPS you pay yourself, 80CCD(1B), now 124", "₹50,000"],
                 ["Employer NPS, 80CCD(2), now 124: 10% of basic in the old regime, 14% in the new", "10% of basic"],
                 ["Home-loan interest on a self-occupied house, section 24(b), now 22", "₹2,00,000"]])),
            ("Questions", ui.faq([
                ("Is the breakeven the same for everyone at my salary?", "No. It depends on your age band and employer NPS, "
                 "and the table by salary leaves rent out. Use the form for your own figure."),
                ("Should I buy insurance or lock money away to reach it?", "No. Count only what you would pay anyway: "
                 "EPF, rent, a home loan, a health premium you need. A deduction costs you the money it asks for."),
                ("My salary is ₹12 lakh. Why no breakeven?", "At that salary your new-regime taxable income is ₹11.25 lakh, "
                 "inside the ₹12 lakh rebate limit, so the new-regime tax is nil. See the "
                 + ui.tool("income-tax-slab-calculator", "slab calculator") + " for how the rebate works."),
                ("Where do I go next?", "Compare both regimes on your full numbers with the " + ui.tool("old-vs-new", "old vs new regime calculator")
                 + ", build your pay with the " + ui.tool("salary-simulator", "salary simulator") + ", or work out which deductions to claim with the "
                 + ui.tool("tax-saving-plan", "tax-saving plan") + ".")])),
        ],
        sources=SRC, verified="2026-12-10",
        assume="Resident individual with salary income only, tax year 2026-27. HRA is assumed to be the full 50% or 40% of basic. "
               "Other income, capital gains and other deductions (education loan, donations) are left out.",
        who=[],
    )

    march = dict(
        slug="march-tax-saver", rbar=True, group="salary", also=["tax"], order=14,
        name="Last-minute tax saver before 31 March",
        blurb="How much room is left in 80C, 80D and NPS, the tax you lose by leaving it unused, and whether it is worth filling.",
        keywords=["31 march", "last minute", "tax saving", "80c", "elss", "ppf", "nps", "80d", "countdown", "reminder"],
        h1="Last-minute tax saver before 31 March",
        lede="See how much more you can put in, the tax it saves, and whether it is worth it at all.",
        # round-98 G6: one question first, shared by the three January pages. In English only: a page in another language keeps
        # every box in view, as before (static/t/jan-path.js). Extra cash shows only once it could save tax (qw-march.js).
        form=('<div class="jp-if" data-if="ask" data-en lang="en-IN">'
              + seg("need", "What do you want to sort out?", [("save", "Save tax by 31 March"), ("pay", "My pay is lower"), ("proof", "Payroll wants proofs")]).replace(' data-seg=', ' data-nosave data-seg=')  # asked afresh each visit
              + "</div>"
              + '<div class="jp-if" data-if="save">' + ui.fs("Your income",
                    fld("sal", "Gross salary for the year", "Before any deduction", "15,00,000", p="salary")
                    # round 89: what you can put in now. In English on every language version (lang="en-IN").
                    + '<div class="jp-if" data-if="cash" hidden lang="en-IN">' + fld("cash", "Money you can put in before 31 March", "Optional. Gives you one amount, the tax it saves "
                          "and dates to pay by") + "</div>")
              + "</div>" + '<div class="jp-if" data-if="save">' + ui.fs("Already invested for 2026-27",
                      fld("basic", "Basic pay for the year", "Your EPF is taken as 12% of this unless you type it below", "6,00,000", p="basic")
                      + fld("c80", "Other 80C: PPF, ELSS, life insurance, tax-saver FD, tuition fees", "Paid so far this year", "0"))
              # round 89: folded; tools.js opens it when it holds a saved, shared or profile figure
              + "</div>" + '<div class="jp-if" data-if="save">' + ui.opt("Other deductions",
                      fld("epf", "Your EPF for the year", "Your own share, from the payslip", "0", p="epf")
                      + fld("d80s", "80D premium paid for you and family", "Paid so far, not in cash", "0")
                      + fld("d80p", "80D premium paid for your parents", "Paid so far", "0")
                      + chk("par", "I can pay a health premium for my parents", "Counts the parents’ limit as room")
                      + chk("psen", "A parent is 60 or older", "Lifts their limit to ₹50,000")
                      + fld("nps", "NPS you paid yourself, 80CCD(1B)", "Tier I, over and above 80C; above ₹50,000 it counts under 80CCD(1), within the 80C limit (now sections 124 and 123)", "0")
                      + fld("home", "Home-loan interest paid", "Self-occupied house, up to ₹2 lakh counts", "0", p="home")
                      + fld("other", "Other old-regime deductions you already have", "HRA exemption, employer NPS, education loan interest", "0")
                      + seg("regime", "Regime you plan to use", [("new", "New"), ("old", "Old")], p="regime", small="The page compares both anyway")
                      + fld("age", "Your age on 31 March 2027", "60 or more lifts your 80D (now section 126) limit to ₹50,000", "30", p="age"),
                      '<span lang="en-IN">HRA, home loan, health premium, NPS, age. Any of these can change the answer</span>') + "</div>"),
        script="t/qw-march.js", scripts=["t/qw-common.js", "t/jan-path.js"],
        next=[("paid-by-31-march-checker", "Paying near 31 March? See if it counts", "en"),
              ("tds-rest-of-year-calculator", "TDS on your January to March payslips"),
              ("year-end-31-march-planner", "Year-end planner: your dated tax actions before 31 March", "en")],  # round-69 year-end-31-march-planner   # "en": that page is English only
        example={"sal": "1500000", "regime": "old", "age": "30", "basic": "600000", "c80": "20000", "par": "true"},
        css=css,
        related=["section-80c", "health-insurance-80d", "parents-health-insurance-80d", "nps-extra-50000", "choose-the-cheaper-regime"],
        sections=[
            ("How to read the result", ui.bullets([
                "<b>Room left</b> is each limit minus what you have already paid: ₹1.5 lakh for 80C (your EPF counts), ₹25,000 for 80D "
                "(₹50,000 at 60 or older), the same for your parents, and ₹50,000 for NPS under 80CCD(1B) (now section 124).",
                "<b>Tax you lose</b> is old-regime tax now minus old-regime tax with that gap filled, so it already includes your slab and cess.",
                "If filling every gap still leaves the old regime dearer than the new, the page says so. Then investing only for the tax costs you more than it saves."])),
            ("Fastest ways to fill each gap", ui.bullets([
                "<b>80C, ELSS fund.</b> 3-year lock-in, market risk; units are bought on the day you invest.",
                "<b>80C, PPF deposit by 31 March.</b> 15-year lock-in, up to ₹1.5 lakh a year, in an account that already exists.",
                "<b>80C, tax-saver fixed deposit.</b> 5-year lock-in; the interest is taxed every year.",
                "<b>80D, health premium by bank, card or UPI.</b> No lock-in. Cash does not count; renew only a policy you need.",
                "<b>80CCD(1B), NPS Tier I.</b> Locked until 60 with limited withdrawals; part of the money must buy an annuity."])
             + "<p>Never buy an insurance policy only for the tax. The premium is real money; the deduction returns a fraction of it.</p>"),
            ("After 31 March", "<p>Money paid or invested by 31 March counts for tax year 2026-27. If your employer’s deadline for proofs has gone, "
             "claim the deduction in your return (usually due 31 July 2027) with the receipts. Anything paid from 1 April 2027 counts for 2027-28.</p>"),
            ("Keep going", "<p>Track what you invest in " + ui.tool("my/", "your savings tracker") + ", or work out a fund and a plan with the "
             + ui.tool("elss-calculator", "ELSS calculator") + ", " + ui.tool("ppf-calculator", "PPF calculator") + ", "
             + ui.tool("nps-calculator", "NPS calculator") + " and " + ui.tool("health-insurance-80d-calculator", "80D calculator") + ". "
             "Check whether the old regime is worth it at all with the " + ui.tool("regime-breakeven-finder", "breakeven finder") + ".</p>"),
        ],
        sources=SRC, verified="2026-12-10",
        assume="Resident individual with salary income, tax year 2026-27. Old-regime deductions you enter stay counted; "
               "the countdown uses your device’s date and ends on 31 March 2027.",
        who=[],
    )
    return [breakeven, march]
