"""I lost my job: how long will the money last, and what to do in the next 30 days (round 90 E9, English only). Layout and script:
tools/life_path.py, static/t/life-path.js; hook static/t/job-loss-path.js. Tests: tests/job_loss_path.json.

No tax rule is stated here: each step links to the page that holds it. Return dates are rows of tools/tax_calendar.py.
Read on www.pib.gov.in on 27 December 2026 (ESI unemployment allowance):
  PRID 2289944 (27 July 2026): "approved extension of the Atal Beemit Vyakti Kalyan Yojana (ABVKY) from 01.07.2026 to 30.06.2027"; "must be in
    insurable employment for a minimum period of 12 months immediately before his/her unemployment"; "must not arise from misconduct".
  PRID 2279526 (30 June 2026): the same extension, "unemployment allowance scheme for Insured Persons".
NOT read: how much is paid and for how long (the ESIC site could not be opened), so the page says to ask the ESI office."""
from tools.life_path import path, step
from tools.leaving import SRC_ACT
import tools.tax_calendar as cal

VERIFIED = "2026-12-27"
SLUG = "job-loss-path"
ESI = dict(till="2027-06-30", words="30 June 2027")   # PRID 2289944
PIB = "https://www.pib.gov.in/PressReleasePage.aspx?PRID="

STEPS = [
    step("papers", "Save your papers while you can still log in", "Payslips, leave balance, exit letter and tax papers.",
         ("job-exit-tax-desk", "The papers to collect"), q={"exit": "$last"}, days=0),
    step("health", "Ask when your company health cover ends", "Ask HR for the date. Before then, ask the insurer if you can move to a policy of your own.",
         ("health-insurance-cover-calculator", "How much cover your family needs"), when={"hc": True}, days=0),
    step("dues", "Ask for your final settlement in writing", "Check each line, and see the date it should be paid by.",
         ("full-and-final-settlement-calculator", "Work out your final settlement"), q={"lastday": "$last", "sep": "$sep"}, days=2),
    step("spend", "List what you must pay, and pause the rest", "Rent, food, medicine, school and EMIs come first.",
         ("household-budget-planner", "Plan the month"), days=3),
    step("comp", "Check the money paid for losing your job", "Part of it can be tax-free.",
         ("retrenchment-compensation-calculator", "The tax-free part of the compensation"), when={"how": "laid"}, days=5),
    step("vrs", "Check the tax-free part of your retirement offer", "It depends on the scheme and your years of service.",
         ("vrs-exemption-calculator", "The tax-free part of a VRS payment"), when={"how": "vrs"}, days=5),
    step("grat", "See if gratuity is due to you", "It depends on how long you worked there and your kind of contract.",
         ("gratuity-calculator", "Work out gratuity"), q={"left": "$last"}, days=7),
    step("leave", "Check the pay for your unused leave", "See how much is tax-free.", ("leave-encashment-calculator", "Work out leave pay"), days=7),
    step("emi", "Speak to each lender before you miss an EMI", "Ask for smaller EMIs or more time, and get the answer in writing.",
         ("loan-penal-charge-checker", "What a lender can charge for a late EMI"), when={"loan": True}, days=7),
    step("esi", "Ask your ESI office about the unemployment allowance", "There is one for insured people who lose their job, with conditions, open until " + ESI["words"] + ". We could not confirm how much it pays.",
         when={"esi": True, "esiOpen": True}, days=10),
    step("use", "Decide which savings to use first", "Breaking a deposit is not always the cheapest way to get cash.",
         ("fd-break-or-loan-calculator", "Break an FD or borrow against it"), days=14),
    step("pf", "Look at your PF, but do not rush", "See how much can come out now and how much has to wait.",
         ("pf-withdrawal-eligibility-checker", "How much PF can come out"), q={"pf_why": "$why"}, when={"pf": True}, days=30),
    step("pftax", "Check the tax before you take PF out", "Moving it to your next job can be better than taking it out.",
         ("epf-withdrawal-tax-calculator", "Is the withdrawal taxed?"), when={"pf": True}, days=30),
    step("again", "Come back and work out your months again", "Use your real spending from this month. When you are earning again, build the savings back up.",
         ("emergency-fund-calculator", "How much to keep aside"), q={"have": "$sav"}, days=30),
    step("join", "Tell your next employer what you earned here", "If it is in the same tax year, this keeps your tax right.",
         ("two-employers-tax-calculator", "Tax with two employers in a year"), days=31, say="When you join"),
    step("ret", "File your return for {ty}, and claim back extra tax", "With fewer months of pay, too much tax may have been cut.{retNote}",
         ("refund-estimator", "Will you get a refund?"), when={"ret": "yes"}, val="retIso", law=True),
]
STEPS[-1]["plain"] = "File your return for the year, and claim back extra tax"


def tools(ui):
    fs, fld, sel, date, chk = ui.fs, ui.fld, ui.sel, ui.date, ui.chk
    form = (fs("Your job",
               date("last", "Your last working day", "Past or coming up")
               + sel("how", "How did it end?", [("laid", "I was laid off or retrenched"), ("res", "I resigned"), ("vrs", "I took a voluntary retirement scheme"), ("end", "My contract ended"),
                                                ("oth", "Something else")], pick="laid"))
            + fs("Your money",
                 fld("sav", "Savings you can use now", "Bank balance, deposits and funds you can sell. Leave out PF", "3,00,000")
                 + fld("dues", "Final dues still to come, after tax", "Last pay, leave, gratuity and compensation. Blank if paid or not known", "1,50,000")
                 + fld("spend", "What your home must spend in a month", "Rent, food, bills, school and EMIs, less any other income at home", "60,000"))
            + fs("Tick what applies",
                 chk("hc", "Health cover came with the job") + chk("pf", "PF was cut from my pay") + chk("esi", "ESI was cut from my pay") + chk("loan", "I have a loan or card dues")))
    return [path(
        ui, slug=SLUG, steps=STEPS, base="last", hook="t/job-loss-path.js", data=dict(esiTill=ESI["till"]), group="salary", also=["money"], order=41, who=["salaried"],
        ask="Enter your last working day.",
        bands=[(0, "By your last day"), (7, "In the first week"), (30, "In the first 30 days"), (None, "After that")],
        now="Now, if it is not done",
        sub="", share="How long your money lasts after losing a job, and what to do first.",
        name="Lost your job: how long will your money last?",
        title="Lost your job? How long your money will last",
        blurb="See how many months your savings and final dues will last, and what to do in the next 30 days: dues, health cover, EMIs and PF.",
        desc="Lost your job? See how many months your savings and final dues will last, and a 30-day list: settlement, tax-free parts, health cover, EMIs and PF.",
        keywords=["lost my job what to do", "laid off india", "how long will my savings last", "job loss checklist", "layoff money plan", "runway calculator", "fired from job what next",
                  "naukri chali gayi kya kare", "unemployment allowance esic", "emi after job loss", "savings runway months"],
        h1="Lost your job? See how long your money will last",
        lede="Losing a job is hard, and the first days can feel like a lot. Enter a few figures to see how many months you have, then take the steps one at a time.",
        form=form,
        example={"last": "2026-12-31", "how": "laid", "sav": "300000", "dues": "150000", "spend": "60000", "hc": "true", "pf": "true", "loan": "true"},
        out_title="How long you have",
        assume="Months are savings and final dues divided by must-pay spending, counted from today or your last day, whichever is later. Interest, price rises and PF are left out.",
        small="Information, not advice. If you think you were let go unfairly, ask a labour lawyer or your state’s labour office soon, as time limits can apply.",
        next=[("debt-payoff-planner", "More than one loan? Which to clear first", "en"),
              ("compare-job-offers", "Compare your next offers")],
        sections=[
            ("A worked example", "<p>Asha is laid off. She has ₹3,00,000 in savings, expects ₹1,50,000 in final dues, and her home needs ₹60,000 a month.</p>" + ui.bullets([
                "₹3,00,000 + ₹1,50,000 = ₹4,50,000.",
                "₹4,50,000 ÷ ₹60,000 = <b>7.5 months</b>.",
                "If the dues come late, her savings alone last ₹3,00,000 ÷ ₹60,000 = 5 months.",
                "If she can spend one-fifth less, ₹48,000 a month, the same money lasts about 9.3 months."])),
            ("Ways to make it last", ui.bullets([
                "Stop what renews by itself: apps, memberships and card subscriptions.",
                "Tell the school, the landlord and the lender early. Many will agree to a later date if you ask first.",
                "Keep health cover going. A gap can cost far more than the premium.",
                "Be careful of quick loan apps and of anyone who wants a fee for a job.",
            ])),
            ("Questions", ui.faq([
                ("Why is PF not counted?", "Not all of it may come out at once, and taking it early can be taxed. Treat it as a back-up. " + ui.tool("pf-withdrawal-eligibility-checker", "See how much can come out") + "."),
                ("Is there a government unemployment allowance?", "For people insured under ESI, yes: the Atal Beemit Vyakti Kalyan Yojana, extended to " + ESI["words"] + ". The labour ministry says you need 12 months in "
                 "insured work before losing the job, and that it is not paid where the job was lost for misconduct. We could not open the ESI site to confirm how much it pays, so ask your ESI branch."),
                ("Should I stop my investments?", "It is your choice. Pausing a monthly investment often costs little, but a missed insurance premium can end your cover. Check each one before you stop it."),
                ("Is anything I enter sent or saved?", "Nothing is sent. Your answers and ticks stay in this browser until you press Start again or clear them."),
            ])),
        ],
        sources=[SRC_ACT, ("PIB, 27 July 2026: Atal Beemit Vyakti Kalyan Yojana (dates and conditions)", PIB + "2289944"),
                 ("PIB, 30 June 2026: ESI Corporation’s 198th meeting (unemployment allowance extended)", PIB + "2279526"), cal.FAQ], verified=VERIFIED)]
