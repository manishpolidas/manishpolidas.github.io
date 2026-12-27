"""Planning tools: health insurance cover, a child's education cost, and a wedding budget.
Scripts: static/t/plx-*.js. Prefix for CSS: plx-."""

VERIFIED = "2026-12-10"
ACT = ("Income-tax Act, 2025, Gazette of India, 21 August 2025 (copy of the gazette)",
       "https://taxguru.in/wp-content/uploads/2025/08/Income-Tax-Act-2025.pdf")
S126 = ("Income-tax Act, 2025, section 126: deduction for health insurance premia (Income Tax Department)",
        "https://www.incometaxindia.gov.in/w/section-126-92")
GIFT = ("Income-tax Act, 2025, section 92(2)(m), (3) and (5)(g): gifts, incl. on marriage (as cited on this site's gift pages)",
        "https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf")
FB26 = ("Finance Bill 2026 (section 394(1): TCS on education and medical remittances)",
        "https://incometaxindia.gov.in/Budgets%20and%20Bills/2026/Finance_Bill-2026.pdf")
IRDAI = ("IRDAI: health insurance regulations and circulars", "https://irdai.gov.in/")
CASH = ("Section 269ST (old numbering): cash receipts of ₹2 lakh or more; section 186 of the 2025 Act", "https://www.incometaxindia.gov.in/w/section-271da-8")

CSS = ".plx-n{font-size:.9rem;color:var(--muted)}"


def tools(ui):
    fld, seg, sel, chk, fs, opt = ui.fld, ui.seg, ui.sel, ui.chk, ui.fs, ui.opt

    # ---------------------------------------------------------------- Health cover
    hform = (
        fs("Your family",
           fld("ages", "Ages of the people you cover, you first", "You, then your spouse, then children: 35, 33, 5",
               "35, 33, 5", kind="text")
           + sel("tier", "Where you live", [("metro", "A metro city"),
                                           ("big", "Another large city"), ("other", "A smaller city or town")],
                 "These six count as metros here (a cost-of-treatment grouping; insurers group cities their own way, and this is not the eight-city HRA list)")
           + chk("cond", "Someone in the family has a pre-existing condition", "Diabetes, heart disease and the like")
           + chk("parents", "I also cover my parents", "They need their own policy, and have their own 80D limit")
           + fld("pages", "Parents’ ages", "Only used if you cover your parents", "65, 62", kind="text")
           + chk("pcond", "A parent has a pre-existing condition"))
        + fs("What you have now",
             fld("pers", "Personal health cover", "Sum insured on policies you buy, family floater", "5,00,000")
             + fld("emp", "Employer group cover", "Ends if you leave the job", "5,00,000")
             + fld("ppers", "Parents’ existing cover", "Personal policies for your parents", "0")
             + fld("bill", "A recent hospital bill, if any", "A real recent bill in your city replaces the placeholder cost", "0"))
        + fs("Assumptions you can change",
             fld("infl", "Medical inflation a year, %", "An estimate, not a forecast", "10", dec=True, val="10")
             + fld("years", "Plan for how many years", "Cover is worth reviewing every few years. Up to 60", "5", dec=True, val="5"))
        + opt("Tax saved by premiums (old regime)",
              fld("prem", "Premium you pay a year, you and family", "Not paid in cash", "0")
              + fld("pprem", "Premium you pay a year, parents", "", "0")
              + fld("inc", "Your taxable income in the old regime", "Before 80D, after standard deduction", "10,00,000"),
              "Optional"))
    health = dict(
        slug="health-insurance-cover-calculator", group="money", also=["family"], order=40,
        name="Health insurance cover calculator",
        blurb="How much health cover your family needs, what is missing after your existing policies, and the 80D tax it saves.",
        keywords=["health insurance", "mediclaim", "sum insured", "super top-up", "top up", "how much health cover", "family floater", "80d"],
        h1="Health insurance cover calculator",
        lede="Enter your family, your city and the cover you already have. See a sensible total cover, the gap, how to fill it "
             "with a base policy and a super top-up, and the 80D deduction.",
        form=hform, script="t/plx-health.js", scripts=["t/plx-common.js"], css=CSS,
        example={"ages": "35, 33, 5", "tier": "metro", "pers": "500000", "emp": "500000", "prem": "20000", "inc": "1000000"},
        empty="Enter the ages of your family to see how much cover you need.",
        assume="The target is a rule of thumb: the cost of one serious hospital stay in your city, grown by medical inflation, with "
               "more for older ages and pre-existing conditions. It is not an insurer’s or IRDAI’s figure. The placeholder costs "
               "(₹10 lakh, ₹7.5 lakh, ₹5 lakh) are estimates; a recent bill replaces them. No premium is quoted because there is "
               "no official premium table. Tax saved is for a resident in the old regime.",
        related=["health-insurance-80d", "parents-health-insurance-80d", "employer-group-health-insurance", "preventive-health-check-up"],
        sections=[
            ("How it works", ui.steps([
                ("Start from one serious stay", "A heart procedure or a long ICU stay in your city, in today’s money. Your own recent bill is the best guide."),
                ("Grow it", "Hospital costs rise faster than prices in general. The calculator grows the cost by the medical inflation you set."),
                ("Adjust for age and conditions", "Older people claim more, so the target is higher from 45 and again from 60, and higher with a pre-existing condition."),
                ("Subtract what you have", "Employer cover counts, but it ends when you leave, so the page also shows the gap without it."),
                ("Fill the gap cheaply", "Keep a base policy of at least ₹5 lakh in your own name, then add a super top-up for the rest."),
            ])),
            ("Base policy, top-up and super top-up", ui.table(
                ["Cover", "What it does", "Pays when"],
                [["Base policy", "Pays from the first rupee of a claim, up to its sum insured", "Any covered claim"],
                 ["Top-up", "Pays only when a single claim is above its deductible", "One bill is above the deductible"],
                 ["Super top-up", "Pays when all claims in a year add up to more than its deductible", "Several claims, or one big one"]])
             + "<p>A super top-up with a deductible equal to your base cover usually costs far less than a bigger base policy for the same total cover. Check the policy wording for its own terms.</p>"),
            ("Worked example", "<p>A couple aged 35 and 33 with a child of 5, in a metro, with ₹5 lakh personal cover, ₹5 lakh from the employer and 10% medical inflation for 5 years: "
             "₹10 lakh × 1.61051 = ₹16,10,510 target. They have ₹10 lakh, so the gap is ₹6,10,510, and ₹11,10,510 without the employer cover. "
             "The calculator suggests a super top-up of ₹10 lakh (rounded up to the next ₹5 lakh).</p>"),
            ("Policy terms that change what you actually get", ui.bullets([
                "<b>Room-rent limit.</b> A cap on the room rent can cut the whole bill in proportion, not just the room. Prefer policies with no cap or a high one.",
                "<b>Waiting periods.</b> Pre-existing conditions are covered only after a waiting period, and specified illnesses after a shorter one. IRDAI’s health insurance rules set the maximum; check the current circular and your policy.",
                "<b>Co-payment.</b> You pay a share of every claim. It lowers the premium but is common on policies for older people.",
                "<b>Sub-limits and exclusions.</b> Some policies cap particular procedures. Read the list before buying.",
                "<b>Portability.</b> You can move to another insurer and keep the waiting periods you have already served.",
                "Details of the rules are on <a href=\"https://irdai.gov.in/\" rel=\"noopener\">irdai.gov.in</a>."])),
            ("The tax side", "<p>Premiums you pay for yourself, your spouse and children qualify for 80D (section 126 of the Income-tax Act, 2025) up to ₹25,000, or ₹50,000 if you or your spouse is 60 or older, "
             "and the same again for your parents. It works in the old regime only. Use the " + ui.tool("health-insurance-80d-calculator", "health insurance 80D calculator") + " for the full rules, and the "
             + ui.tool("old-vs-new", "old vs new regime calculator") + " before you choose a regime for it.</p>"),
            ("Common mistakes", ui.bullets([
                "Counting only employer cover, then finding it gone after a job change.",
                "Buying the lowest premium without checking the room-rent cap and co-pay.",
                "Hiding a pre-existing condition. A claim can be refused for it.",
                "Waiting until a condition appears, when the waiting periods will start only then.",
                "Forgetting that your parents need cover in their own name, and that the premium rises with age."])),
            ("Questions", ui.faq([
                ("Is ₹10 lakh enough?", "In a metro, one serious illness can use most of it, and costs keep rising. A base policy plus a super top-up is a common way to reach ₹20 to ₹25 lakh at a modest price."),
                ("Should I rely on employer cover?", "Not alone. It ends with the job and may not cover parents. Keep a personal base policy."),
                ("Does cover for parents count for tax?", "Yes, in the old regime, up to ₹25,000 a year, or ₹50,000 if a parent is 60 or older, separate from your own limit."),
            ])),
        ],
        sources=[S126, ACT, IRDAI], verified=VERIFIED,
    )

    # ---------------------------------------------------------------- Education
    eform = (
        fs("Your child and the course",
           fld("age", "Child’s age in years", "Type 0 for a baby", "8", dec=True)
           + sel("course", "Course", [("ug", "Indian undergraduate degree (age 18, 4 years)"), ("pg", "Indian postgraduate degree (age 22, 2 years)"),
                                      ("abroad", "Postgraduate degree abroad (age 22, 2 years)"), ("school", "School, from age 5 (12 years)")],
                 "The start age and length are assumptions", pick="ug")
           + fld("cost", "Total cost of the course today", "Fees, living costs and travel for all years. Blank uses a placeholder: ₹12 lakh for an Indian degree, ₹50 lakh abroad, ₹18 lakh for school", "12,00,000"))
        + fs("What you have and assume",
             fld("save", "Already saved for this", "", "0")
             + fld("infl", "Education inflation a year, %", "An estimate, not a forecast", "8", dec=True, val="8")
             + fld("ret", "Return on your savings a year, %", "An assumption, before tax", "8", dec=True, val="8")))
    edu = dict(
        slug="education-cost-planner", group="money", also=["family"], order=41,
        next=[("new-baby-path", "New baby? The money things to do, in order", "en"), ("goal-savings-calculator", "What to save each month for any goal")],  # round-90
        name="Education cost planner",
        blurb="What your child’s school, degree or study abroad will cost, and the monthly saving that gets you there.",
        keywords=["education", "child education", "college fees", "study abroad", "sukanya", "education goal", "school fees"],
        h1="Education cost planner",
        lede="Enter your child’s age and the course. See the cost at future prices, what must be saved by the time it starts, and the monthly amount to put away.",
        form=eform, script="t/plx-edu.js", scripts=["t/plx-common.js"], css=CSS,
        example={"age": "8", "course": "ug", "cost": "1200000", "save": "200000"},
        empty="Enter your child’s age to see the cost and the monthly saving.",
        assume="Fees are assumed to rise at the education inflation you set and to be paid in equal parts over the years of the course, "
               "with the money you hold earning the return you set until it is spent. All rates and the placeholder costs are estimates. Tax on the returns is not deducted.",
        related=["sukanya-samriddhi", "ppf", "elss", "childrens-tuition-fees", "education-loan-interest-80e", "minor-child-income-1500", "tcs-on-foreign-remittances"],
        sections=[
            ("How it works", ui.steps([
                ("Find the cost today", "Add fees, hostel, books and travel for all years of the course, at today’s prices."),
                ("Grow each year’s fee", "A year’s fee is grown by education inflation up to the year it is paid."),
                ("Find the sum needed at the start", "Later years’ fees are discounted, since that money stays invested and earns a return."),
                ("Subtract your savings", "What you have saved so far grows until the course starts."),
                ("Spread the rest over the months left", "That gives the monthly saving, assuming you save at each month’s end."),
            ])),
            ("Worked example", "<p>A child of 20 starts a two-year degree at 22. The cost today is ₹10 lakh, ₹5 lakh a year, with 10% inflation and no return on savings. "
             "Year 1 costs ₹5 lakh × 1.21 = ₹6,05,000 and year 2 ₹5 lakh × 1.331 = ₹6,65,500: ₹12,70,500 in all. "
             "Over 24 months that is ₹52,937.50 a month.</p>"),
            ("Where the money could go, and its tax", ui.table(
                ["Option", "Tax on it", "Good for"],
                [["Sukanya Samriddhi (a daughter under 10)", "Deposits count for 80C (now section 123) in the old regime; the interest and the maturity amount are tax-free",
                  "A long, safe goal. See the " + ui.tool("sukanya-samriddhi-calculator", "Sukanya calculator")],
                 ["PPF", "Deposits count for 80C in the old regime; interest and maturity are tax-free", "A safe goal 15 or more years away. See the " + ui.tool("ppf-calculator", "PPF calculator")],
                 ["ELSS mutual fund", "Up to ₹1.5 lakh counts for 80C in the old regime; gains over ₹1.25 lakh a year are taxed at 12.5%", "Goals at least 5 years away; the value can fall. See the " + ui.tool("elss-calculator", "ELSS calculator")],
                 ["Child insurance plan", "Depends on the premium and the policy; read the terms and ask a CA", "Only if you want the cover. Compare it with a term plan plus investments"]])
             + "<p>Put the monthly figure into the " + ui.tool("goal-savings-calculator", "goal savings calculator") + " to compare returns. If you plan to borrow, see the "
             + ui.tool("education-loan-80e-calculator", "education loan 80E calculator") + ".</p>"),
            ("The tax rules around a child’s money", ui.bullets([
                "Income on money in your minor child’s name is added to the income of the parent who earns more (clubbing). In the old regime, ₹1,500 a year for each child is exempt. See the " + ui.tool("child-income-clubbing-calculator", "child income clubbing calculator") + ".",
                "Tax-free schemes such as PPF and Sukanya avoid the clubbing problem on interest.",
                "Money sent abroad for study: your own money above ₹10 lakh in a year attracts 2% TCS, nil if it comes from an education loan from a specified financial institution. TCS is a credit against your tax, not a cost. See the " + ui.tool("tcs-calculator", "TCS calculator") + ".",
                "Tuition fees you pay for up to two children can count for 80C in the old regime."])),
            ("Common mistakes", ui.bullets([
                "Using today’s fees and ignoring that they rise every year.",
                "Planning only the degree fee and forgetting hostel, travel and exams.",
                "Putting money meant for a goal 5 years away wholly in shares.",
                "For study abroad, forgetting that the rupee price depends on the exchange rate."])),
            ("Questions", ui.faq([
                ("What education inflation should I use?", "There is no official figure. Fees have often risen faster than prices in general. 8% is a placeholder; check fee increases at the colleges you have in mind."),
                ("What if my child is already in the course?", "The calculator counts only the years left and asks for the money now, as there are no months to save."),
                ("Can I claim the savings under 80C?", "Sukanya, PPF, ELSS and children’s tuition fees count in the old regime, within the ₹1.5 lakh 80C limit shared with your other investments."),
            ])),
        ],
        sources=[ACT, S126, FB26, ("Income Tax Department: section 394 (TCS)", "https://www.incometaxindia.gov.in/w/section-394-6")], verified=VERIFIED,
    )

    # ---------------------------------------------------------------- Wedding
    wform = (
        fs("Costs at today’s prices",
           fld("venue", "Venue and decoration", "", "5,00,000") + fld("food", "Food and catering", "", "4,00,000")
           + fld("clothes", "Clothes and make-up", "", "2,00,000") + fld("jewel", "Jewellery", "", "3,00,000")
           + fld("travel", "Travel and stay for guests", "", "1,00,000") + fld("other", "Other", "Gifts, photography, rituals", "1,00,000"))
        + fs("Timing and assumptions",
             fld("years", "Years until the wedding", "6 months is 0.5", "2", dec=True)
             + fld("save", "Already saved for it", "", "0")
             + fld("infl", "Wedding cost inflation a year, %", "An estimate, not a forecast", "6", dec=True, val="6")
             + fld("ret", "Return on your savings a year, %", "An assumption, before tax", "7", dec=True, val="7"))
        + opt("Check gifts you expect or have taken",
              fld("gother", "Money gifts from people who are not relatives, at times other than the wedding", "In the same tax year, in total. Jewellery, shares and other gifts have their own ₹50,000 limit", "0")
              + fld("gcash", "Largest cash gift from one person in one day", "", "0"), "Optional"))
    wed = dict(
        slug="marriage-expense-planner", group="money", also=["family"], order=42,
        name="Marriage expense planner",
        blurb="Budget a wedding at the date it happens, the monthly saving to get there, and how gifts and jewellery are taxed.",
        keywords=["wedding", "marriage", "wedding budget", "wedding gifts", "shaadi", "gift list", "jewellery"],
        h1="Marriage expense planner",
        lede="List the costs at today’s prices and the date. See the budget at that date, the monthly saving, and what the tax rules say about the gifts.",
        next=[("marriage-path", "Getting married? The money steps, in order", "en"), ("gold-at-home-checker", "Gold at home: what to record", "en")],  # round-91
        form=wform, script="t/plx-wed.js", scripts=["t/plx-common.js"], css=CSS,
        example={"venue": "500000", "food": "400000", "clothes": "200000", "jewel": "300000", "travel": "100000", "other": "100000", "years": "2"},
        empty="Enter your wedding costs to see the budget and the monthly saving.",
        assume="Costs rise at the inflation you set, and your savings earn the return you set. Both are estimates. Tax on the returns is not deducted. "
               "Dowry is illegal in India; this tool is for what you choose to spend yourself.",
        related=["gifts-from-relatives", "gifts-to-adult-children"],
        sections=[
            ("How it works", ui.steps([
                ("List each cost at today’s prices", "Venue, food, clothes, jewellery, travel and the rest."),
                ("Grow it to the wedding date", "The total is grown by the inflation you set for the years to go."),
                ("Subtract your savings", "What you have saved grows at your return until the date."),
                ("Spread the rest", "The monthly saving is what, saved at each month’s end, closes the gap."),
            ])),
            ("Worked example", "<p>Costs of ₹16 lakh today, 2 years to go, 10% inflation and no return: ₹16 lakh × 1.21 = ₹19.36 lakh. With ₹1 lakh saved, ₹18.36 lakh remains: ₹76,500 a month for 24 months.</p>"),
            ("Gifts and tax", ui.bullets([
                "<b>On the occasion of the marriage.</b> Gifts you receive on your own marriage are tax-free whatever the amount and from anyone (section 92(2)(m), 92(3) of the Income-tax Act, 2025; old section 56(2)(x)). Gifts at other times, such as a birthday or anniversary, are not covered.",
                "<b>Other gifts.</b> From people who aren’t relatives, once money gifts pass ₹50,000 in a year the whole sum is taxed as your income, not just the excess. Other gifts such as jewellery or shares, and each house or plot, are tested against ₹50,000 on their own. Gifts from relatives are tax-free. See the " + ui.tool("gift-tax-calculator", "gift tax calculator") + ".",
                "<b>Engagement or roka gifts.</b> Whether a gift before the wedding is “on the occasion of” it can be argued. Ask a chartered accountant if the amount is large.",
                "<b>Cash.</b> Receiving ₹2 lakh or more in cash from one person in a day can draw a penalty equal to the amount (section 269ST in the old Act; section 186 of the 2025 Act). Use a bank transfer or cheque.",
                "<b>Keep a gift list.</b> Write down who gave what and how, with the bank record for big items. It answers any question from the department later.",
                "<b>Jewellery.</b> When you sell gold or jewellery later, the gain is taxable; held 24 months or more it is long-term at 12.5%. Keep the bills. See the " + ui.tool("gold-tax-calculator", "gold tax calculator") + ".",
                "Dowry is illegal in India. Nothing here is advice on giving or taking it."])),
            ("Common mistakes", ui.bullets([
                "Budgeting at today’s prices for a wedding two or three years away.",
                "Spending the savings on jewellery without keeping the bills.",
                "Taking large cash gifts with no record of who gave them.",
                "Treating birthday gifts from friends as wedding gifts."])),
            ("Questions", ui.faq([
                ("Are wedding gifts taxed?", "Gifts received on the occasion of your marriage are not, whatever the amount and from anyone."),
                ("Is a gift from my friend taxed?", "At the wedding, no. At another time, money gifts from people who aren’t relatives are fine up to ₹50,000 in the year; past that the whole sum is taxed. Other gifts such as jewellery or shares are tested against ₹50,000 on their own."),
                ("Does the bride’s family pay tax on what they give?", "A gift you give is not your income. The person who receives it is the one the tax rules look at."),
            ])),
        ],
        sources=[GIFT, CASH, ACT], verified=VERIFIED,
    )
    return [health, edu, wed]
