"""Retiring soon: the lump sums after tax, a monthly figure, and the steps in order (round 90 E20, English only). Layout and script:
tools/life_path.py, static/t/life-path.js; hook static/t/retirement-path.js. Tests: tests/retirement_path.json.

Limits, year counting and the tax on a lump sum are TB.leave (static/t/leave-lib.js), as on the gratuity and leave encashment pages.
Read in the Gazette text of the Income-tax Act, 2025, section 19(1) Table (pages 41 to 44): Sl. No. 3 government gratuity "Entire amount."; 5 the gratuity
law's amount; 13 leave salary of "an employee of the Central Government or a State Government", "Entire amount."; 14 leave salary of others, the least of
four, "entitlement of earned leave shall not exceed thirty days for every year of actual service"."""
from tools.life_path import path, step
from tools.leaving import SRC_ACT, SRC_CSS
import tools.tax_calendar as cal

VERIFIED = "2026-12-27"
SLUG = "retirement-path"
PRIV = {"gov": False}

STEPS = [
    step("pfrec", "Check your PF record", "Your name, dates and old jobs should be right before you claim.",
         ("epf-passbook-reconciler", "Check your PF passbook"), when={"pf": "given", "gov": False}, days=-180),
    step("nominee", "Check the nominee on every account", "Fix old names while you still have HR to help.",
         ("nomination-planner", "Check all your nominees"), days=-120),
    step("grat", "Ask HR for your gratuity figure", "Compare it with your own sum.",
         ("gratuity-calculator", "Work out gratuity"), q={"left": "$last", "basic": "$basic", "sector": "$gsec"}, days=-90),
    step("leave", "Get your leave balance in writing", "See how much of the pay for it is tax-free.",
         ("leave-encashment-calculator", "Work out leave pay"), q={"avg": "$basic", "years": "$yrs", "credit": "$leave", "sector": "$lsec"}, days=-60),
    step("com", "Decide how much pension to take as a lump sum", "More now means less each month. See the tax first.",
         ("commuted-pension-calculator", "Tax on commuted pension"), q={"who": "$cwho"}, when={"com": True}, days=-60),
    step("nps", "Choose how to take your NPS money", "Part can come out at once and part gives a pension.",
         ("pension-scheme-exit-tax-checker", "What is taxed when you leave NPS"), when={"nps": True}, days=-60),
    step("health", "Get health cover of your own", "Ask HR when the office cover ends, and buy before that day.",
         ("health-insurance-cover-calculator", "How much cover you need"), when={"hc": True}, days=-45),
    step("dues", "Check your final settlement", "Go through each line before you sign.",
         ("full-and-final-settlement-calculator", "Work out your final settlement"), q={"lastday": "$last"}, when=PRIV, days=0),
    step("pf", "Claim your PF", "See what can come out.",
         ("pf-withdrawal-eligibility-checker", "How much PF can come out"), q={"pf_why": "ret"}, when={"pf": "given", "gov": False}, days=15),
    step("eps", "Ask for your monthly PF pension", "It is separate from the PF balance and has to be claimed.",
         ("eps-pension-calculator", "Work out the PF pension"), q={"wage": "$basic"}, when={"pf": "given", "gov": False}, days=15),
    step("relief", "See if you can lower the tax on a taxed lump sum", "There is a relief for some of these payments.",
         ("retirement-lumpsum-relief-calculator", "Check the relief"), when={"com": True, "gov": False}, days=30),
    step("place", "Plan where the money will go", "Take your time. Be careful of anyone who rushes you or promises high returns.",
         ("retiree-monthly-income-planner", "Monthly income from your money"), q={"ri_corpus": "$corpus", "ri_pen": "$penY"}, days=30),
    step("budget", "Make a new monthly budget", "Travel to work goes away. Medicine and bills may grow.",
         ("household-budget-planner", "Plan the month"), days=45),
    step("form", "See if you can stop banks cutting tax", "This can help if your tax for the year is nil.",
         ("form-15g-15h-checker", "Check if you can give the form"), days=60),
    step("adv", "Check if you must pay tax during the year", "No employer cuts it for you now.",
         ("senior-advance-tax-exemption-checker", "Do you have to pay advance tax?"), when={"s60": True}, days=60),
    step("senior", "Look at your tax as a senior citizen", "Some limits are different from age 60.",
         ("senior-citizen-tax-calculator", "Senior citizen tax"), when={"s60": True}, days=60),
    step("ret", "File your return for {ty}", "Show the lump sums, even the tax-free ones, so the papers match.{retNote}",
         ("refund-estimator", "Will you get a refund?"), when={"ret": "yes"}, val="retIso", law=True),
]
STEPS[-1]["plain"] = "File your return for the year you retire in"


def tools(ui):
    fs, fld, date, chk = ui.fs, ui.fld, ui.date, ui.chk
    form = (fs("Your job",
               date("last", "Your last working day", "The day you retire")
               + fld("basic", "Basic pay and DA a month", "From your payslip. Not your full pay", "52,000")
               + fld("yrs", "Years with this employer", "Part years are fine, such as 24.5", "25", dec=True)
               + fld("leave", "Unused leave your employer will pay for, in days", "Ask HR. Many employers have a limit", "240", dec=True))
            + fs("Your money",
                 fld("pf", "PF balance", "From your passbook", "30,00,000")
                 + fld("pen", "Pension you expect a month", "All pensions together. Blank if you do not know", "8,000"))
            + fs("Tick what applies",
                 chk("gov", "I work for the central or a state government") + chk("com", "I can take part of my pension as a lump sum") + chk("nps", "I have NPS")
                 + chk("hc", "Health cover comes with the job") + chk("s60", "I will be 60 or older that year")))
    r = path(
        ui, slug=SLUG, steps=STEPS, base="last", hook="t/retirement-path.js", group="salary", also=["money"], order=42, who=["salaried", "senior"],
        ask="Enter your last working day.",
        bands=[(-61, "Well before you retire"), (-1, "In your last two months"), (30, "Your last day and the month after"), (None, "After that")],
        now="Now, if it is not done",
        sub="", share="What I will get when I retire, and what to do in order.",
        name="Retiring soon: what you will get and what to do",
        title="Retiring soon? What you will get, and what to do",
        blurb="Gratuity, leave pay and PF after tax, what that means a month, and a dated list from six months before you retire.",
        desc="Retiring soon? See your gratuity, leave pay and PF after tax, what it means a month, and a dated list: pension, health cover, nominees and tax.",
        keywords=["retiring next year", "retirement checklist", "what will i get when i retire", "retirement benefits india", "gratuity leave encashment pf on retirement", "retirement planning steps",
                  "retirement money after tax", "retire hone par kitna paisa milega", "before retirement what to do", "superannuation benefits"],
        h1="Retiring soon? See what you will get, and what to do",
        lede="Enter a few figures from your payslip and PF passbook. See your lump sums after tax, what they mean a month, and what to do before and after your last day.",
        form=form,
        example={"last": "2027-03-31", "basic": "52000", "yrs": "25", "leave": "240", "pf": "3000000", "pen": "8000", "hc": "true", "s60": "true"},
        out_title="What you will get",
        assume="Gratuity is the legal amount for a private employer under the gratuity law. The monthly figure spreads the lump sums over 20 years with no interest and no price rises. NPS and a pension lump sum are not counted.",
        small="Information, not advice. Your employer, EPFO and your pension office decide the final amounts.",
        next=[("scss-calculator", "Senior Citizens’ Savings Scheme in detail"),
              ("central-pension-da-calculator", "Central government pension with DR", "en")],
        sections=[
            ("A worked example", "<p>Suresh retires on 31 March 2027 after 25 years. His basic pay and DA are ₹52,000 a month. He has 240 days of leave to be paid, ₹30,00,000 in PF and expects a pension of ₹8,000 a month.</p>" + ui.bullets([
                "Gratuity: ₹52,000 × 15 ÷ 26 × 25 = ₹7,50,000, all tax-free.",
                "Leave: ₹52,000 × 240 ÷ 30 = ₹4,16,000, all tax-free.",
                "With PF: ₹7,50,000 + ₹4,16,000 + ₹30,00,000 = <b>₹41,66,000</b>.",
                "Over 20 years (240 months) that is ₹17,358 a month. With his pension, about ₹25,358 a month."])),
            ("Before you decide", ui.bullets([
                "Keep a year of spending where you can reach it at once.",
                "Do not put all the money in one place.",
                "Clear costly loans first.",
                "Tell your husband, wife or children where the papers are."])),
            ("Questions", ui.faq([
                ("Why is my gratuity shown as nil?", "The usual rule needs five years with the employer. Some cases are different, such as a fixed-term contract. " + ui.tool("gratuity-calculator", "Check yours") + "."),
                ("I work for the government. Why is gratuity missing?", "It follows your service rules, so we cannot work it out. Ask your office for the figure. The gratuity you get on retiring is tax-free."),
                ("Is a bank or public company job a government job here?", "Usually not for leave pay: the full exemption is for staff of the central or a state government. Leave the box unticked if you work for one, and check with HR."),
                ("Will I really get this much each month?", "It is only a guide. Interest will add to it and rising prices will eat into it. " + ui.tool("retiree-monthly-income-planner", "See the income from real schemes") + "."),
                ("Is anything I enter sent or saved?", "Nothing is sent. Your answers and ticks stay in this browser until you press Start again or clear them."),
            ])),
        ],
        sources=[SRC_ACT, SRC_CSS, cal.FAQ], verified=VERIFIED)
    r["scripts"] = ["t/leave-lib.js"] + r["scripts"]   # path() takes only the hook
    return [r]
