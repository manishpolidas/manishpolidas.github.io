"""Two diagnostic pages: the tax gap score (a 0 to 100 score with its rubric) and the which-regime quiz.
Scripts: static/t/dg-lib.js (share card, shared), dg-gap.js, dg-regime.js. Answers never leave the browser."""

SRC = [("Income Tax Department: tax slabs, rebate and deductions for individuals", "https://incometaxindia.gov.in/"),
       ("Union Budget 2026-27: Finance Bill and Memorandum", "https://www.indiabudget.gov.in/"),
       ("Income-tax Act, 2025 on India Code", "https://www.indiacode.nic.in/"),
       ("NPS Trust and PFRDA: tier I contributions and tax benefits", "https://www.pfrda.org.in/"),
       ("EPFO: employee contribution of 12%", "https://www.epfindia.gov.in/")]

# Salary bands: the value is the pay the estimate uses for the band (a round figure inside it).
BANDS = [("500000", "Up to ₹7 lakh"), ("1000000", "₹7 lakh to ₹12.75 lakh"), ("1400000", "₹12.75 lakh to ₹15 lakh"),
         ("1750000", "₹15 lakh to ₹20 lakh"), ("2500000", "₹20 lakh to ₹30 lakh"), ("4000000", "₹30 lakh to ₹50 lakh"),
         ("7000000", "Above ₹50 lakh")]

# The rubric: id, what is checked, points, how the points are given. Adds up to 100.
RUBRIC = [
    ("regime", "The regime you are in", 15, "15 if it costs no more than ₹1,000 above the cheaper regime for what you claim now; 5 if you are not sure; else 0"),
    ("rent", "Rent and HRA", 10, "10 if you pay no rent or have given your employer the receipts; 0 if you pay rent and haven’t"),
    ("loan", "Home-loan interest", 10, "10 if you have no loan or claim the interest; 0 if you have one and don’t claim it"),
    ("d80", "Health cover for you and your family, 80D (now section 126)", 10, "10 for ₹25,000 or more of premium; 5 for less; 0 for none"),
    ("d80p", "Health cover for your parents, 80D", 5, "5 if you pay it, or it doesn’t apply; 0 if it does and you don’t"),
    ("nps", "Your own NPS, up to ₹50,000", 10, "10 if you put in ₹50,000; 3 if you aren’t sure; 0 if not"),
    ("c80", "80C, up to ₹1.5 lakh", 10, "10 if you use the full ₹1.5 lakh; 5 for part of it; 0 for none"),
    ("meal", "Meal card or vouchers from your employer", 3, "3 if you use one"),
    ("enps", "Employer NPS contribution", 4, "4 if your employer pays into your NPS"),
    ("lta", "Leave travel allowance", 3, "3 if you claim it"),
    ("f16", "Form 130 (Form 16) checked against the AIS", 10, "10 if you check them against each other; 0 if not"),
    ("adv", "Advance tax on other income", 10, "10 if you have no other income or pay advance tax; 0 if you have and don’t"),
]
OLD_ONLY = {"rent", "loan", "d80", "d80p", "nps", "c80", "lta"}

CSS = (".dg-plan{margin:.6em 0 0;padding-left:1.2em}.dg-plan li{margin:.5em 0}.dg-plan a{white-space:nowrap}"
       ".dg-sc{display:flex;align-items:center;gap:12px;margin:.4em 0}.dg-bar{flex:1;height:12px;background:var(--hair)}"
       ".dg-bar i{display:block;height:100%;background:var(--acc)}.dg-na{color:var(--muted)}"
       ".dg-btns{display:flex;flex-wrap:wrap;gap:.5rem;margin:.8em 0 0}.dg-btns .btn{min-height:40px}")


def tools(ui):
    sel, chk = ui.sel, ui.chk
    ch = [("", "Choose one")]
    band = sel("band", "Your yearly salary, before tax", ch + BANDS,
               "Pick the band. The page uses a round figure inside it; nothing you pick leaves this browser")

    gap_form = (
        ui.fs("About your pay",
              band
              + sel("regime", "Which regime is your employer using for your TDS?",
                    ch + [("new", "The new regime (the default)"), ("old", "The old regime"), ("unsure", "I am not sure")],
                    "Your payslip or the declaration you gave HR shows it"))
        + ui.fs("Rent and home loan",
                sel("rent", "Do you pay rent, and have you told your employer?",
                    ch + [("none", "I don’t pay rent"), ("claimed", "I pay rent and gave HR the receipts"),
                          ("notclaimed", "I pay rent but haven’t declared it")])
                + sel("loan", "Do you have a home loan?",
                      ch + [("none", "No home loan"), ("claimed", "Yes, and I claim the interest"),
                            ("notclaimed", "Yes, but I don’t claim the interest")]))
        + ui.fs("Insurance, NPS and savings",
                sel("d80", "Health insurance for you, your spouse and children",
                    ch + [("full", "Yes, premium of ₹25,000 or more a year"), ("small", "Yes, but under ₹25,000 a year"),
                          ("none", "No cover of my own, or none I claim")])
                + sel("d80p", "Health insurance for your parents",
                      ch + [("paid", "Yes, I pay a premium for them"), ("none", "No, I don’t"),
                            ("na", "Not applicable: they aren’t dependent on me")])
                + sel("nps", "Do you put ₹50,000 a year into your own NPS account?",
                      ch + [("yes", "Yes"), ("no", "No"), ("unsure", "I am not sure")])
                + sel("c80", "How much of the ₹1.5 lakh 80C (now section 123) limit do you use?",
                      ch + [("full", "All of it (EPF, PPF, ELSS, tuition, loan principal)"), ("part", "Part of it"),
                            ("none", "None, or I don’t know")],
                      "Your EPF counts"))
        + ui.fs("What your employer offers",
                chk("meal", "I use a meal card or meal vouchers")
                + chk("enps", "My employer pays into my NPS")
                + chk("lta", "I claim leave travel allowance (LTA)"),
                "Tick what you use. If your employer doesn’t offer it, leave it blank: that is one of the things to ask HR.")
        + ui.fs("Filing",
                sel("f16", "Have you checked Form 130 (Form 16) against your AIS and Form 26AS?",
                    ch + [("yes", "Yes, every year"), ("no", "No, or not yet")])
                + sel("adv", "Do you have income besides salary (interest, rent, gains)?",
                      ch + [("noother", "No"), ("paying", "Yes, and I pay advance tax when due"),
                            ("notpaying", "Yes, and I don’t pay advance tax")]))
    )
    rub_rows = [[l, str(p), how] for _, l, p, how in RUBRIC]
    gap = dict(
        slug="tax-gap-score", group="tax", order=14,
        next=[("missing-tax-benefits", "Tax benefits you may be missing"), ("ca-handoff-pack", "Hand it all to your CA in one pack"),
              ("tax-health-card", "Make a tax health card to share")],
        name="Tax gap score",
        blurb="Eleven quick questions give you a score out of 100 and an estimate of the tax you may be leaving on the table.",
        keywords=["score", "quiz", "am i saving enough tax", "tax checkup", "missed deductions", "tax health"],
        h1="Your tax gap score",
        lede="Answer eleven questions about your pay and what you claim. You get a score from 0 to 100, the rubric behind it, "
             "an estimate of the tax you may be leaving on the table, and the pages that close each gap.",
        form=gap_form, script="t/dg-gap.js", scripts=("t/dg-lib.js",), css=CSS,
        data={"rub": {i: [l, p] for i, l, p, _ in RUBRIC}, "old": sorted(OLD_ONLY)},
        example={"band": "1750000", "regime": "new", "rent": "none", "loan": "none", "d80": "none", "d80p": "none",
                 "nps": "no", "c80": "none", "f16": "yes", "adv": "noother"},
        empty="Pick an answer to every question to see your score.",
        out_title="Your score",
        related=["choose-the-cheaper-regime", "section-80c", "health-insurance-80d", "nps-extra-50000", "hra-exemption",
                 "employer-nps-contribution", "check-ais-and-form-26as"],
        sections=[
            ("How the score works", "<p>Twelve checks add up to 100. Each is worth the points below, and the page shows "
             "what you got on each one. Your answers are not sent anywhere.</p>"
             + ui.table(["What is checked", "Points", "How points are given"], rub_rows)
             + "<p>Some checks are not counted against you. If your tax is nil in the new regime, none of the deduction "
               "checks matter, so they score full marks. The old-regime checks (rent, home loan, 80D, your own NPS, 80C and "
               "LTA) also score full marks when the old regime could not beat the new one for you even if you claimed "
               "the most the law allows. The page says so on each line.</p>"),
            ("How the rupee estimate works", "<p>It is the tax you pay now, in the regime you use, less the tax you "
             "would pay in the cheaper regime if you claimed the things you left out. The tax comes from the same engine "
             "as the " + ui.tool("income-tax-slab-calculator", "slab calculator") + ", with 4% cess.</p>"
             + ui.bullets([
                 "Your pay is the round figure inside your band, for a resident under 60 with salary only.",
                 "80C ₹1.5 lakh, your own NPS ₹50,000, 80D ₹25,000 for you and ₹25,000 for your parents.",
                 "Home-loan interest of ₹1 lakh if you have a loan, and HRA of 10% of pay if you pay rent. Both are "
                 "deliberately low guesses: your real figures may be higher.",
                 "Meal vouchers of ₹52,800 a year (₹200 a meal, 22 working days a month) and employer NPS at 14% of "
                 "basic pay in the new regime, 10% in the old, with basic taken as half of pay.",
                 "LTA, Form 130 against the AIS, and advance tax carry points but no rupees: they depend on facts "
                 "the page cannot guess."])
             + "<p>It is an estimate to show where to look, not a promise of a saving. Check real figures with the "
               + ui.tool("regime-breakeven-finder", "regime breakeven finder") + " or a chartered accountant.</p>"),
            ("Questions", ui.faq([
                ("Why does a high earner on the new regime score well without 80C?",
                 "In the new regime 80C, 80D, HRA and home-loan interest give no deduction. If the new regime is the "
                 "cheaper one for you, using them would not lower your tax, so the score does not mark you down."),
                ("Is the score shared?", "No. Nothing leaves your browser. If you make a share card, it shows only the "
                 "score, never your salary or answers."),
            ])),
        ],
        sources=SRC, verified="2026-12-08",
        assume="A resident under 60 with salary as the main income; pay is a round figure inside the band you pick.",
    )

    # ------------------------------------------------------------------ which regime
    q = lambda *a, **k: sel(*a, **k)
    reg_form = (
        ui.fs("Your pay",
              sel("band", "Your yearly salary, before tax", ch + BANDS, "Pick the band; the page uses a round figure inside it")
              + sel("age", "Your age on 31 March 2027", ch + [("0", "Under 60"), ("60", "60 or over")]))
        + ui.fs("What you could claim in the old regime",
                sel("rent", "Rent you pay a month",
                    ch + [("0", "I don’t pay rent"), ("15000", "About ₹10,000 to ₹20,000"),
                          ("30000", "About ₹20,000 to ₹40,000"), ("50000", "More than ₹40,000")],
                    "Counts only if your pay has an HRA part")
                + sel("loan", "Interest on a home loan you live in, for the year",
                      ch + [("0", "No home loan"), ("75000", "Up to ₹1 lakh"), ("150000", "₹1 lakh to ₹2 lakh"),
                            ("200000", "₹2 lakh or more")])
                + sel("c80", "What you put into 80C (now section 123) in a year (EPF, PPF, ELSS, tuition, loan principal)",
                      ch + [("25000", "Under ₹50,000"), ("75000", "₹50,000 to ₹1 lakh"), ("125000", "₹1 lakh to ₹1.5 lakh"),
                            ("150000", "₹1.5 lakh or more")])
                + sel("health", "Health insurance premium a year, for you and your parents",
                      ch + [("0", "None"), ("20000", "Under ₹25,000"), ("45000", "₹25,000 to ₹50,000"), ("50000", "₹50,000 or more")])
                + sel("nps", "Would you put ₹50,000 a year into your own NPS?", ch + [("0", "No"), ("50000", "Yes")]))
        + ui.fs("What works in both regimes",
                sel("enps", "Does your employer pay into your NPS?", ch + [("0", "No"), ("1", "Yes")]))
    )
    quiz = dict(
        slug="which-regime-quiz", group="tax", order=13,
        next=[("first-job-path", "Your first job? What to do, month by month", "en"), ("old-vs-new", "Check both regimes with your own numbers")],  # round-90
        name="Which regime quiz",
        blurb="Eight questions, one answer: Old, New, or close enough that you should check with your own numbers.",
        keywords=["old or new regime", "which regime should i choose", "quiz", "regime choice", "old vs new quiz"],
        title="Which tax regime is for you? Take the quiz",
        h1="Which tax regime is for you?",
        lede="Answer eight questions about your pay and what you claim. The quiz works out the tax in both regimes and "
             "ends in Old, New, or Close, with the reason.",
        form=reg_form, script="t/dg-regime.js", scripts=("t/dg-lib.js",), css=CSS,
        example={"band": "2500000", "age": "0", "rent": "50000", "loan": "200000", "c80": "150000", "health": "50000",
                 "nps": "50000", "enps": "0"},
        empty="Pick an answer to every question to see your verdict.",
        out_title="Your verdict",
        related=["choose-the-cheaper-regime", "standard-deduction", "section-80c", "hra-exemption", "home-loan-interest-24b"],
        sections=[
            ("How the verdict is reached", "<p>The quiz turns each answer into a rupee figure inside its range, adds up "
             "what the old regime would let you deduct, and works out the tax in both regimes with the same engine as the "
             + ui.tool("income-tax-slab-calculator", "slab calculator") + ". If the difference is ₹10,000 a year or less "
             "it says Close, because the ranges are wide enough to flip a gap that small.</p>"
             + ui.bullets([
                 "<b>New</b> if the new regime costs at least ₹10,000 less, or both cost nothing.",
                 "<b>Old</b> if the old regime costs at least ₹10,000 less.",
                 "<b>Close, check with numbers</b> if the gap is under ₹10,000. Put exact figures into the "
                 + ui.tool("regime-breakeven-finder", "regime breakeven finder") + "."])),
            ("What the quiz assumes", ui.bullets([
                "Pay is a round figure inside the band; a resident with salary as the only income.",
                "Basic pay is half of salary, and HRA is half of basic: HRA is tax-free up to the lowest of HRA received, rent "
                "above 10% of basic, and 50% of basic (the metro limit).",
                "Home-loan interest, 80C and health premiums use a figure inside the range you pick, within the legal caps.",
                "Employer NPS is 14% of basic in the new regime and 10% in the old.",
                "Capital gains, business income and other income are left out."])),
            ("Questions", ui.faq([
                ("Can I choose a different regime every year?", "With salary and no business income, yes: you choose in "
                 "each year’s return, and tell your employer so TDS is right."),
                ("Is anything sent anywhere?", "No. The answers stay in your browser."),
            ])),
        ],
        sources=SRC, verified="2026-12-08",
        assume="A resident with salary as the only income; each answer stands for a round figure inside its range.",
    )
    return [gap, quiz]
