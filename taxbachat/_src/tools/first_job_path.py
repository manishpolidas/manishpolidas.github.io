"""I got my first job: what will reach my bank, and what to do month by month (round 90 E14, English only). Layout and script:
tools/life_path.py, static/t/life-path.js; hook static/t/first-job-path.js. Tests: tests/first_job_path.json.

No rule or rate is stated here: each step links to the page that holds it. The take-home and tax are the first job tax
calculator's own sum (static/t/pay-first.js). The proof, Form 130 and return dates are rows of tools/tax_calendar.py."""
from tools.life_path import path, step
from tools.pay import _pt_data
import tools.tax_calendar as cal

VERIFIED = "2026-12-27"
SLUG = "first-job-path"
_D = {x["id"]: x["iso"] for x in cal.items()}
# tax year -> when employers usually ask for proofs, and the last date for Form 130. Add a year when the calendar has its rows.
DATES = {"2026": dict(proof=_D["proofs-2027"], cert=_D["f130-2027"])}
SUM_YEAR = 2026   # the year static/t/pay-first.js works out

STEPS = [
    step("offer", "Read your offer letter line by line", "See which parts reach your bank, and which are only counted in the CTC.",
         ("salary-slip-decoder", "Decode the offer letter"), days=-10),
    step("pan", "Check that your PAN and Aadhaar are linked", "Payroll will ask for both. Without a PAN, more tax can be cut from your pay.",
         ("pan-aadhaar-link-guide", "PAN and Aadhaar, step by step"), days=-7),
    step("bonus", "Ask if the joining bonus must be paid back if you leave", "Get the answer in writing. It is usually taxed like pay.",
         ("joining-and-exit-payment-head-checker", "How a joining bonus is taxed"), q={"kind": "join", "amt": "$jb"}, when={"jb": "given"}, days=-3),
    step("copies", "Keep copies of everything you sign", "Save the offer letter, the contract and the company rules somewhere other than the office laptop.", days=0),
    step("uan", "Ask HR for your PF number, called the UAN", "Ask if PF will be cut from your pay. Keep the same number when you change jobs.",
         ("epf-calculator", "What your PF can grow to"), days=7),
    step("regime", "Choose your tax regime", "Eight easy questions show which one costs you less.", ("which-regime-quiz", "Take the regime quiz"), days=7),
    step("decl", "Tell payroll your choice, and what you will claim", "If you say nothing, more tax than needed may be cut.",
         ("payroll-investment-declaration", "What to put in the declaration"), q={"rent": "$rentY", "city": "$city"}, days=10),
    step("hra", "See if your rent can cut your tax", "It helps only in the old regime.", ("hra-calculator", "Work out the tax-free part of HRA"),
         q={"rent": "$rentY", "city": "$city"}, when={"rent": "given"}, days=10),
    step("receipts", "Keep a receipt for the rent each month", "Pay from your bank account, so there is proof.",
         ("rent-receipt-generator", "Make rent receipts"), q={"rent": "$rent"}, when={"rent": "given"}, days=30),
    step("nominee", "Name a nominee on your bank and PF accounts", "This is who can collect the money if something happens to you.",
         ("nomination-planner", "Check all your nominees"), days=30),
    step("slip", "Check your first payslip", "Look at the PF, the tax and the total. Mistakes are easiest to fix in the first month.",
         ("payslip-checker", "Check the payslip"), q={"state": "$state", "city": "$city"}, days=35),
    step("budget", "Make a simple plan for the month", "Rent, food and travel first, then savings, then fun.",
         ("household-budget-planner", "Plan the month"), q={"b_inc": "$home", "b_rent": "$rent"}, days=35),
    step("fund", "Start an emergency fund", "Move a little on pay day, before you spend.",
         ("emergency-fund-calculator", "How much to keep aside"), q={"rent": "$rent"}, days=40),
    step("health", "See what health cover the job gives you", "Ask if your parents are covered, and whether it ends when you leave.",
         ("health-insurance-cover-calculator", "How much cover you need"), days=45),
    step("loan", "Plan your education loan EMIs", "Ask the bank for the date of the first EMI. The interest can cut your tax in the old regime.",
         ("education-loan-80e-calculator", "Education loan interest and tax"), when={"loan": True}, days=45),
    step("life", "Think about life cover for those who need your pay", "If nobody depends on you, this can wait.",
         ("life-insurance-cover-calculator", "How much life cover"), when={"dep": True}, days=60),
    step("goal", "Save each month for one goal", "Pick one: a course, a bike, a trip or a home.",
         ("goal-savings-calculator", "What to save each month"), days=90),
    step("proof", "Give payroll your proofs, if you chose the old regime", "Ask HR for its own last date, as each office sets one.",
         ("documents-checklist", "The papers to keep ready"), when={"proof": True}, val="proofIso", gone="Ask HR if it is still open"),
    step("cert", "Collect your salary tax certificate, Form 130", "It shows your pay and the tax cut. Check it against the tax portal.",
         ("pre-filing-checklist", "Get ready to file"), when={"cert": True}, val="certIso", gone="Ask HR for it, if you do not have it"),
    step("ret", "File your first tax return, for {ty}", "You may have to, even with no tax to pay. It also gets back any extra tax cut.{retNote}",
         ("must-i-file-itr-checker", "Do I have to file?"), when={"ret": "yes"}, val="retIso", law=True),
]
STEPS[-1]["plain"] = "File your first tax return"


def tools(ui):
    fs, fld, sel, seg, date, chk = ui.fs, ui.fld, ui.sel, ui.seg, ui.date, ui.chk
    names = dict(sorted(ui.C.STATES.items(), key=lambda kv: kv[1]))
    form = (fs("Your job",
               date("start", "The day you start", "Past or coming up. A guess is fine")
               + fld("ctc", "Yearly CTC", "The big number in your offer letter", "6,00,000")
               + fld("jb", "Joining bonus", "Blank if there is none", "0"))
            + fs("Where you will live",
                 sel("state", "State you will work in", [("", "Choose your state")] + list(names.items()))
                 + seg("city", "City", [("metro", "Big 8 city"), ("other", "Somewhere else")], "Big 8: Mumbai, Delhi, Kolkata, Chennai, Bengaluru, Hyderabad, Pune, Ahmedabad", pick=1)
                 + fld("rent", "Your rent a month", "Your share only. Blank if you live at home", "12,000"))
            + fs("Tick what applies", chk("loan", "I have an education loan") + chk("dep", "Someone depends on my pay")))
    t = path(
        ui, slug=SLUG, steps=STEPS, base="start", hook="t/first-job-path.js", data=dict(pt=_pt_data(names), names=names, dates=DATES, sumYear=SUM_YEAR),
        group="salary", also=["money"], order=18, who=["student", "salaried"],
        ask="Enter the day you start.",
        bands=[(-1, "Before you join"), (14, "In the first two weeks"), (40, "Around your first pay"), (90, "In the first three months"), (None, "Later")],
        now="Now, if it is not done",
        sub="Take the steps one at a time.", share="What to do with a first job: take-home pay and a month-by-month list.",
        name="First job: what to do, month by month",
        title="Got your first job? What to do, step by step",
        blurb="Got your first job? See about how much will reach your bank each month, and a short dated list: offer letter, PF, tax, rent, savings and your first return.",
        desc="Got your first job? See about how much will reach your bank each month, and a dated list: offer letter, PF, tax choice, rent, savings, first return.",
        keywords=["got first job what to do", "first job checklist", "first salary what to do", "fresher joining checklist", "new job money tips", "what to do with first salary",
                  "pehli naukri kya kare", "first job pf uan tax", "offer letter take home fresher", "moving to a new city for job"],
        h1="Got your first job? What to do, month by month",
        lede="Congratulations! Tell us when you start and what your offer letter says. You will see about how much reaches your bank, and one short list of what to do and when.",
        form=form,
        example={"start": "2027-01-04", "ctc": "600000", "state": "KA", "city": "metro", "rent": "12000", "loan": "true"},
        out_title="Your first months",
        assume="Take-home is worked out by the first job tax calculator: new tax regime, this job only, staying to 31 March. The list depends only on your answers.",
        small="Information, not advice. Your offer letter and your employer’s rules come first.",
        next=[("first-job-tax-calculator", "Your first year’s tax in full, and the old regime"),
              ("compare-job-offers", "Two offers? Compare them")],
        sections=[
            ("A worked example", "<p>Meera starts work in Bengaluru on 4 January 2027. Her CTC is ₹6,00,000 and her share of the rent is ₹12,000 a month.</p>" + ui.bullets([
                "₹6,00,000 ÷ 12 is ₹50,000 a month, but that is not what she gets.",
                "The employer’s PF and gratuity are inside the CTC. Her own PF and a small state tax come off too.",
                "About <b>₹42,589</b> a month should reach her bank. She works only three months of this tax year, so there is no income tax.",
                "After rent she has ₹42,589 − ₹12,000 = <b>₹30,589</b> for everything else."])),
            ("Good to know", ui.bullets([
                "A real employer does not ask you to pay for a job, a laptop or training before you join.",
                "Never share an OTP or your bank password with anyone, HR included.",
                "Do not sign up for a policy or a fund on the first day because someone at work says so. Read it at home first.",
                "A credit card can wait. If you take one, pay the full bill each month."])),
            ("Questions", ui.faq([
                ("Why is my pay less than my CTC?", "CTC is what you cost the company. Some of it goes to your PF, gratuity and insurance, not to your bank. " + ui.tool("salary-slip-decoder", "See each part explained") + "."),
                ("My first pay looks too small. Why?", "You may have joined in the middle of the month, or after payroll closed. Ask HR if the rest comes next month."),
                ("What if my job starts in another tax year?", "You still get the list. The take-home sum is for jobs that start between April 2026 and March 2027."),
                ("Is anything I enter sent or saved?", "Nothing is sent. Your answers and ticks stay in this browser until you press Start again or clear them."),
            ])),
        ],
        sources=[cal.F124, cal.TDSR, cal.FAQ], verified=VERIFIED)
    t["scripts"] = ["t/pay-core.js", "t/pay-first.js"] + t["scripts"]   # the sum, then the hook that uses it
    return [t]
