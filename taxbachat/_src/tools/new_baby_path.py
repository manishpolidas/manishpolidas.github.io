"""We had a baby: which money things to do, and when (round 90 E26, English only). Layout and script: tools/life_path.py,
static/t/life-path.js; hook static/t/new-baby-path.js. Tests: tests/new_baby_path.json.

No scheme rule or rate is stated here: each step links to the page that holds it. The monthly saving is the education cost
planner's own sum (static/t/plx-edu.js) with that page's default 8% and 8%.
Read on 27 December 2026:
  www.pib.gov.in PRID 2330727 (31 October 2026), on the Code on Social Security, 2020: "maternity benefits of up to 26 weeks for eligible women".
  Income-tax Act, 2025, section 99(1)(c), Gazette pages 143-144: a parent's total income includes income arising "to the minor child".
NOT read, so the page says to ask: who is eligible for maternity benefit and how it is paid, how soon a birth must be
registered, and how soon an insurer must be told about a baby."""
from tools.life_path import path, step
from tools.plan_extra import ACT

VERIFIED = "2026-12-27"
SLUG = "new-baby-path"
PIB = ("PIB, 31 October 2026: social security in India (maternity benefits of up to 26 weeks for eligible women)", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2330727")

STEPS = [
    step("hosp", "Ask the hospital and the insurer what will be paid", "Ask if the birth is covered, up to how much, and what you must pay on the day.", when={"here": False}, days=-45),
    step("leave", "Ask HR in writing about paid leave", "Ask how many weeks, how it is paid, and which papers they need. Fathers can ask too.", when={"job": True}, val="leaveIso", gone="As soon as you can, if it is not done"),
    step("birth", "Make sure the birth is registered", "Ask the hospital if it has done this, and how to get the birth certificate. The time allowed can be short, so ask in the first week.", days=5, gone="As soon as you can, if it is not done"),
    step("cover", "Add the baby to your health cover", "Ask HR or the insurer how to do it, and by when. Some allow only a short time.", when={"hc": True}, days=10, gone="As soon as you can, if it is not done"),
    step("newcover", "Get health cover for the family", "One hospital stay can use up your savings.", ("health-insurance-cover-calculator", "How much cover your family needs"),
         when={"hc": False}, days=21),
    step("budget", "Plan the month again", "Add nappies, doctor visits and help at home, and any months on less pay.",
         ("household-budget-planner", "Plan the month"), q={"b_inc": "$inc"}, days=21),
    step("fund", "Build up your emergency money", "With a baby at home, you need a little more kept aside.", ("emergency-fund-calculator", "How much to keep aside"), days=30),
    step("life", "Check life cover for each parent who earns", "The baby will depend on that pay for many years.",
         ("life-insurance-cover-calculator", "How much life cover"), days=30),
    step("ids", "Apply for the baby’s Aadhaar", "You will need the birth certificate. Banks and post offices ask for papers like these to open an account for a child.", days=45),
    step("nominee", "Look at your nominees again", "Check bank, PF, insurance and funds. Ask each one how to name a child.", ("nomination-planner", "Check all your nominees"), days=45),
    step("gifts", "Note who gave the baby money, and how much", "Gifts from close family and from others can be treated in different ways.",
         ("gift-tax-calculator", "Is a gift taxed?"), days=45),
    step("ssy", "Look at a Sukanya account, for a daughter", "It is a long, safe account in her name.",
         ("sukanya-samriddhi-calculator", "What a Sukanya account pays"), q={"gage": "$age"}, when={"who": ["girl", "ns"]}, days=60),
    step("ppf", "Look at a PPF account, for a son or a daughter", "It is slow and safe. Check how it fits with a PPF account of your own.", ("ppf-calculator", "What PPF pays"), days=60),
    step("nps", "Look at NPS Vatsalya, for the very long run", "Most of it stays locked in for years, so do the other steps first.",
         ("nps-vatsalya-calculator", "What NPS Vatsalya can grow to"), q={"cage": "$age"}, days=75),
    step("edu", "Start a monthly saving for school or college", "A small sum now is easier than a big one later.",
         ("education-cost-planner", "Plan the cost of education"), q={"age": "$age", "course": "$course", "cost": "$cost"}, days=75),
    step("tax", "Know who pays tax on the baby’s savings", "Interest on money in a child’s name can be added to a parent’s income.",
         ("child-income-clubbing-calculator", "Whose income is it?"), days=90),
    step("file", "Write down where your family’s papers are", "One page that the other parent can find in a hurry.", ("family-emergency-tax-file", "Make the page"), days=90),
    step("fees", "When school starts, keep the fee receipts", "Part of the fee can cut your tax in the old regime.", ("school-fees-80c-checker", "Which school fees count"), days=1000, say="When school starts"),
]


def tools(ui):
    fs, fld, sel, seg, date, chk = ui.fs, ui.fld, ui.sel, ui.seg, ui.date, ui.chk
    form = (fs("Your baby",
               date("born", "Date of birth, or the due date", "This is enough to start")
               + seg("who", "Is it a girl or a boy?", [("ns", "Not known yet"), ("girl", "Girl"), ("boy", "Boy")], "Twins, one of each? Choose Girl"))
            + fs("Saving for later, if you like",
                 seg("kind", "Save for", [("ug", "College"), ("school", "School")])
                 + fld("goal", "What it would cost today, in all", "Fees, books and living costs for all the years", "10,00,000")
                 + fld("inc", "Your family’s take-home pay a month", "To see what share the saving takes", "80,000"))
            + fs("Tick what applies", chk("job", "One of us has a job with an employer") + chk("hc", "We have health insurance, from a job or our own")))
    t = path(
        ui, slug=SLUG, steps=STEPS, base="born", hook="t/new-baby-path.js", group="family", also=["money"], order=30, who=["parent", "salaried"],
        ask="Enter the date of birth, or the due date.",
        bands=[(-1, "Before the baby comes"), (14, "In the first two weeks"), (45, "In the first six weeks"), (90, "In the first three months"), (None, "Later")],
        now="When you have a quiet hour",
        sub="Most of this can wait a few weeks.", share="Money steps for a new baby, in order, and what to save each month.",
        name="New baby: money things to do, and when",
        title="New baby? Money things to do, step by step",
        blurb="New baby, or one on the way? A short dated list: leave, birth certificate, health cover, nominees, savings accounts, and what to put aside each month.",
        desc="New baby, or one on the way? A short dated list: leave, birth certificate, health cover, nominees, savings accounts, and what to save each month.",
        keywords=["had a baby what to do money", "new baby financial checklist", "newborn investment plan india", "baby born what documents", "add newborn to health insurance",
                  "savings for new born baby", "bachcha hua kya kare paise", "child plan from birth", "maternity leave pay", "best account for baby girl"],
        h1="New baby? Money things to do, and when",
        lede="Congratulations! Enter the baby’s date and tick what applies. You will get one short list, in order, and what to put aside each month for school or college if you want it.",
        form=form,
        example={"born": "2026-12-20", "who": "girl", "kind": "ug", "goal": "1000000", "inc": "80000", "job": "true", "hc": "true"},
        out_title="Your list, in order",
        assume="The monthly saving is worked out by the education cost planner: fees rise 8% a year and savings grow 8% a year, before tax. Both are guesses. Dates are our suggestion.",
        small="Information, not advice. Scheme rules and rates can change, so check them on the day you open an account.",
        next=[("couple-tax-planner", "Which parent should save, for less tax"),
              ("goal-savings-calculator", "Saving for something else? What to put aside", "en")],
        sections=[
            ("A worked example", "<p>Sana was born on 20 December 2026. Her parents think a degree would cost ₹10,00,000 today. They take home ₹80,000 a month.</p>" + ui.bullets([
                "If fees rise 8% a year, the same degree may cost about ₹45,01,628 by the time she studies.",
                "Saving about <b>₹8,582 a month</b> from now could pay for it, if the money grows 8% a year.",
                "That is about 10.7% of what they take home.",
                "Her list starts with the birth certificate and health cover. Accounts for her come after about two months."])),
            ("Good to know", ui.bullets([
                "Cover for the family comes before savings for the baby.",
                "You do not need every account on this list. One or two that you keep up is better than five you forget.",
                "Many plans sold for children mix insurance and saving. " + ui.tool("policy-exemption-before-you-buy", "Check one before you buy") + "."])),
            ("Questions", ui.faq([
                ("How much paid maternity leave is there?", "The government says the Code on Social Security gives maternity benefits of up to 26 weeks for eligible women. It depends on the job and how long you have "
                 "worked, and we have not confirmed those conditions here. Ask HR in writing. If ESI is cut from your pay, ask the ESI office too."),
                ("How soon must I register the birth?", "We could not confirm the number of days, so ask the hospital or the local registrar in the first week."),
                ("Can I open an account for the baby right away?", "You will usually need the birth certificate and your own ID first. Each linked page explains the account; the bank or post office has the list of papers."),
                ("Is anything I enter sent or saved?", "Nothing is sent. No names are asked for. Your answers and ticks stay in this browser until you press Start again or clear them."),
            ])),
        ],
        sources=[PIB, ACT], verified=VERIFIED)
    t["scripts"] = ["t/plx-common.js", "t/plx-edu.js"] + t["scripts"]   # the sum, then the hook that uses it
    return [t]
