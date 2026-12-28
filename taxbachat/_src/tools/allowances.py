"""Allowances, rent and home loans: HRA, rent to parents, home-loan tax, employer NPS and company car calculators.

Law checked on 2026-12-09 against the Income-tax Act, 2025 as published in the Gazette (21 August 2025), the Finance
Act, 2026 (No. 4 of 2026, 30 March 2026) and the Income-tax Rules, 2026 (Notification No. 22/2026, 20 March 2026). Scripts: static/t/allow-*.js."""

VERIFIED = "2026-12-09"

ACT = ("Income-tax Act, 2025, Gazette of India, 21 August 2025 (copy of the gazette)",
       "https://taxguru.in/wp-content/uploads/2025/08/Income-Tax-Act-2025.pdf")
RULES = ("Income-tax Rules, 2026: Notification No. 22/2026, G.S.R. 198(E), 20 March 2026",
         "https://www.incometaxindia.gov.in/w/notification-no.-22/2026-f.-no.-370142/41/2025-tpl-/-g.s.r.-198-e-")
RULES_TEXT = ("Text of the notified Income-tax Rules, 2026 (rules 15, 16, 17, 65, 205 and 279)",
              "https://taxguru.in/income-tax/cbdt-notifies-income-tax-rules-2026-income-tax-forms.html")
R279 = ("Rule 279: HRA limits for Schedule III item 11", "https://www.incometaxindia.gov.in/w/rule-279-1")
R15 = ("Rule 15: valuation of perquisites", "https://www.incometaxindia.gov.in/w/rule-15-23")
FINACT = ("Finance Act, 2026 (No. 4 of 2026), Gazette of India, 30 March 2026: section 38 amends section 22(2)",
          "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
FINBILL = ("Finance Bill, 2026: explanatory notes to clause 30 (section 22) and clause 111 (Schedule XI)",
           "https://www.indiabudget.gov.in/doc/Finance_Bill.pdf")
EFILE = ("e-Filing portal: salaried individuals, deductions and house property loss",
         "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-1")

# Segmented buttons with longer labels: let them wrap and take the full width.
CSS = (".allow-w .fld.sg{grid-template-columns:minmax(0,1fr)}"
       ".allow-w .seg button{white-space:normal;height:auto;min-height:40px;padding:6px 8px;line-height:1.25}")

CITIES = "Mumbai, Delhi, Kolkata, Chennai, Bengaluru, Hyderabad, Pune and Ahmedabad"


def _if(cond, inner):
    """Fields shown only when another field has a value, e.g. _if("use=let", ...); see TB.allow.toggle."""
    return f'<div class="allow-if" data-if="{cond}">{inner}</div>'


def _en(text):   # round-105
    """New words, in English on every language page."""
    return f'<span lang="en-IN">{text}</span>'


def _wide(inner):
    return f'<div class="allow-w">{inner}</div>'


def tools(ui):
    return [_hra(ui), _parents(ui), _home(ui), _nps(ui), _car(ui)]


# ------------------------------------------------------------------------------------------------ HRA
def _hra(ui):
    fld, seg = ui.fld, ui.seg
    city = seg("city", "Where you rent", [("metro", "8 big cities"), ("other", "Elsewhere")],
               f"50% of salary in {CITIES}; 40% anywhere else", p="city")
    per = ui.rep("per", "Each stretch of the year", (
        fld("pm_{i}", "Months", "Months at this rent and place", "12", dec=True)
        + fld("pr_{i}", "Rent a month")
        + seg("pc_{i}", "City", [("metro", "8 big cities"), ("other", "Elsewhere")])
        + fld("pb_{i}", "Basic pay and DA a month", "Blank: your yearly figure ÷ 12")
        + fld("ph_{i}", "HRA a month", "Blank: your yearly HRA ÷ 12")),
        label="Period", add="Add a period", least=1, most=12,
        note="One row for each stretch with the same rent, city and pay. Months without rent leave that HRA taxed.")
    form = (
        ui.fs("Your salary",
              fld("basic", "Basic pay a year", "From your payslip or offer letter", "6,00,000", p="basic")
              + fld("hra", "HRA a year", "House rent allowance in your salary. None? Leave it blank to check 80GG", "3,00,000", p="hra"))
        + _if("how=year", ui.fs("Your rent", fld("rent", "Rent you pay a year", "For the months you rented", "3,60,000", p="rent") + _wide(city)))
        # round-99 G8: basic, HRA, rent and city first. The rest is unchanged in name and default; tools.js opens a fold when a
        # link, saved inputs or the profile fill any of it, and allow-hra.js opens the first when 80GG needs the salary.
        + ui.opt('<span lang="en-IN">Compare the old and new regime</span>',
                 fld("salary", "Gross salary a year", "To compare the two regimes; blank to skip", "15,00,000", p="salary")
                 + ui.opt("Other income and old-regime deductions",
                          fld("ded", "Other deductions in the old regime", "80C, 80D, NPS (now sections 123 to 126), home-loan interest and the like")
                          + fld("other", "Other income a year", "Interest and other income taxed at slab rates")
                          + fld("age", "Your age on 31 March 2027", "", "30", p="age")),
                 '<span lang="en-IN">Needs your gross salary</span>')
        + ui.opt("More detail",
                 fld("da", "Dearness allowance a year", "Only DA your terms of employment count as salary, usually the DA that counts for retirement; blank if none")
                 + _wide(seg("how", "Your rent this year", [("year", "Same all year"), ("rows", "It changed, or I moved")]))
                 + _if("how=year", fld("months", "Months you paid rent", "If you rented only part of the year", "12", dec=True))
                 + _if("how=rows", per)
                 # round-90 E17: English on every language version (lang="en-IN"); blank leaves the result as it was.
                 + '<div lang="en-IN">' + ui.sel("rel", "Who is your landlord?",
                                                 [("", "Choose to see your proof list"), ("none", "Not related to me"), ("parent", "My mother or father"),
                                                  ("spouse", "My husband or wife"), ("other", "Another relative")],
                                                 "Optional. Lists what to give your employer") + "</div>",
                 '<span lang="en-IN">DA, rent that changed or part of the year, and who your landlord is, for a proof list</span>')
    )
    example = ui.table(["", "Amount"], [
        ["Basic pay (no DA)", "₹6,00,000"], ["HRA", "₹3,00,000"], ["Rent, ₹30,000 a month", "₹3,60,000"],
        ["Limit 1: HRA received", "₹3,00,000"], ["Limit 2: rent minus 10% of salary (₹3,60,000 − ₹60,000)", "₹3,00,000"],
        ["Limit 3: 50% of salary in Bengaluru", "₹3,00,000"], ["Tax-free HRA, the least", "₹3,00,000"]])
    return dict(
        slug="hra-calculator", rbar=True,
        next=[("rent-receipt-generator", "Make rent receipts"), ("old-vs-new", "Old regime or new?")],
        group="salary",
        order=8,
        name="HRA calculator",
        blurb="How much of your house rent allowance is tax-free, what it saves, and 80GG if you pay rent but get no HRA.",
        keywords=["hra", "house rent allowance", "rent", "10(13a)", "80gg", "rent receipts", "metro", "bengaluru",
                  "hyderabad", "pune", "ahmedabad", "landlord pan", "form 124", "12bb"],
        h1="HRA calculator",
        lede="Type your basic pay, HRA and rent to see how much of your HRA is tax-free in the old regime, what that "
             "saves, and whether the old regime then beats the new one. Rent that changed during the year works too. "
             "No HRA in your pay? It works out 80GG instead.",
        form=form,
        script="t/allow-hra.js",
        scripts=["t/allow-common.js"],
        css=CSS,
        example={"basic": "600000", "hra": "300000", "rent": "360000", "city": "metro", "salary": "1500000"},
        sample=True,
        assume="Assumes salary, HRA and rent are spread evenly over the months you give, and that you are a resident.",
        related=["hra-exemption", "pay-rent-to-your-parents", "hra-and-home-loan-together",
                 "claim-what-your-employer-missed", "choose-the-cheaper-regime", "file-on-time-to-keep-old-regime",
                 "rent-without-hra-80gg"],
        sections=[
            ("How HRA is worked out", ui.steps([
                ("Find your salary for HRA", "Basic pay plus dearness allowance, if your terms of employment count it as salary. Other "
                 "allowances, bonus and perks don’t count."),
                ("Work out three limits", f"The HRA you received; the rent you paid minus 10% of that salary; and 50% "
                 f"of that salary if the home is in {CITIES}, or 40% anywhere else."),
                ("Take the least", "The smallest of the three is tax-free. The rest of your HRA is taxed as salary."),
                ("Do it for the months you rent", "If you rented for part of the year, or the rent, city or pay "
                 "changed, work out each stretch on its own and add them up. HRA for months without rent is fully "
                 "taxed."),
            ])),
            ("A worked example", "<p>Asha lives in Bengaluru. Her basic pay is ₹50,000 a month, she gets ₹25,000 a "
             "month as HRA and pays ₹30,000 a month in rent.</p>" + example +
             "<p>All her HRA is tax-free. Until 2025-26 Bengaluru got only the 40% limit, ₹2,40,000, so ₹60,000 of her "
             "HRA was taxed; at the 30% slab that was about ₹18,700 of tax a year. On a ₹15 lakh salary, though, the "
             "new regime is still cheaper for her unless she has other old-regime deductions: the calculator shows "
             "both.</p>"),
            ("The rules for 2026-27", ui.bullets([
                "<b>Old regime only.</b> The new regime (section 202 of the Income-tax Act, 2025) taxes all of your HRA.",
                "<b>Eight 50% cities.</b> From 1 April 2026 Bengaluru, Hyderabad, Pune and Ahmedabad join Mumbai, Delhi, "
                "Kolkata and Chennai (rule 279 of the Income-tax Rules, 2026). Nearby towns such as Gurugram and Noida "
                "are not on the list.",
                "<b>Where the law sits now.</b> Section 10(13A) of the 1961 Act is Schedule III, item 11, of the 2025 Act; "
                "the limits are in rule 279, which replaced rule 2A.",
                "<b>Landlord’s PAN.</b> If your rent is over ₹1 lakh a year, give your employer the landlord’s name, "
                "address and PAN. Form No. 124, which replaced Form 12BB, now also asks whether the landlord is a "
                "relative (rule 205). Make rent receipts with the " + ui.tool("rent-receipt-generator", "rent receipt generator") + ".",
                "<b>Not for a home you own.</b> The home you rent must not be owned by you.",
                f"<b>No HRA in your pay?</b> Section 80GG (now section 134) lets you deduct the least of rent minus 10% "
                f"of your total income, ₹5,000 a month and 25% of total income, in the old regime, if you, your spouse "
                f"or minor child own no home where you live or work. You file Form No. 31 (it "
                f"replaced Form 10BA) on the e-filing portal and enter its acknowledgement number in Schedule 80GG of your return.",
            ])),
            ("Common mistakes", ui.bullets([
                "Counting the whole salary: only basic pay and DA that your terms of employment count as salary go into the limits.",
                "Forgetting the months you lived with family or in your own home: HRA for those months is taxed.",
                "Paying rent in cash with no receipts or agreement: keep bank records, the agreement and receipts.",
                "Rent to a parent on paper only: the money must really move, and your parent must declare it. See "
                + ui.tool("rent-to-parents-calculator", "the rent to parents calculator") + ".",
                "Claiming 80GG as well as HRA: 80GG is only for people with no HRA at all.",
            ])),
            ("Questions", ui.faq([
                ("My employer used the new regime. Can I still claim HRA?", "Yes. If the old regime works out cheaper, "
                 "choose it in your return, filed by the due date (31 July for most salaried people), and claim the "
                 "exemption there; the extra tax deducted comes back as a refund."),
                ("Can I claim HRA and a home loan together?", "Yes, if you really live in the rented home, for example "
                 "because the home you own is in another city or still being built. Work out the loan with the "
                 + ui.tool("home-loan-tax-calculator", "home loan tax calculator") + "."),
                ("Does it matter where my office is?", "The city is where the rented home is. If you rent in Gurugram "
                 "and work in Delhi, the 40% limit applies. Rule 279 also mentions where you are employed, so if home and office are in different cities, "
                 "check with your payroll team."),
                ("What if I moved city in the middle of the year?", "Choose “It changed, or I moved” and add a period "
                 "for each city. Each is worked out with its own rent, city and pay."),
                ("Is HRA taxed if I don’t pay rent?", "Yes, all of it, in both regimes."),
            ])),
        ],
        sources=[ACT, RULES, R279, RULES_TEXT, EFILE],
        verified=VERIFIED,
    )


# ---------------------------------------------------------------------------------------------- Rent to parents
def _parents(ui):
    fld, seg = ui.fld, ui.seg
    form = (
        ui.fs("You",
              fld("basic", "Basic pay a year", "", "12,00,000", p="basic")
              + fld("da", "Dearness allowance a year", "Only DA your terms of employment count as salary; blank if none")
              + fld("hra", "HRA a year", "House rent allowance in your salary", "6,00,000", p="hra")
              + fld("salary", "Gross salary a year", "", "30,00,000", p="salary")
              + _wide(seg("city", "Where the home is", [("metro", "8 big cities"), ("other", "Elsewhere")],
                          f"50% of salary in {CITIES}; 40% anywhere else", p="city")))
        + ui.fs("The rent",
                fld("rent", "Rent you would pay a year", "A fair rent for the part of the home you use", "6,00,000", p="rent")
                + fld("ptax", "Property tax your parent pays", "Optional: only the share for the part you rent"))
        + ui.fs("Your parent who owns the home",
                seg("page", "Their age", [("0", "Under 60"), ("60", "60 to 79"), ("80", "80+")], "On 31 March 2027", pick=1)
                + fld("ppen", "Pension or salary a year", "Taxed as salary, after the standard deduction", "3,00,000")
                + fld("pint", "Interest and other income a year", "Bank interest and the like", "1,00,000")
                + fld("pded", "Their old-regime deductions", "80C, 80D, 80TTB and the like (now sections 123 to 154)"))
        + ui.opt("Your other income and old-regime deductions",
                 fld("ded", "Your other deductions in the old regime", "80C, 80D, NPS (now sections 123 to 126), home-loan interest", "4,25,000")
                 + fld("other", "Your other income a year")
                 + fld("age", "Your age on 31 March 2027", "", "35", p="age"))
    )
    return dict(
        slug="rent-to-parents-calculator",
        group="salary",
        also=["family"],
        name="Rent to parents calculator",
        blurb="Paying rent to a parent who owns your home: your HRA saving, the tax your parent pays on it, and what the family keeps.",
        keywords=["rent to parents", "hra parents", "rent receipts", "father", "mother", "family", "house property",
                  "30% deduction", "form 124"],
        h1="Rent to parents calculator",
        lede="If you live in a home your parent owns, paying them rent can make part of your HRA tax-free. But the rent "
             "becomes your parent’s income. See what you save, what they pay, and what your family keeps.",
        form=form,
        script="t/allow-parents.js",
        scripts=["t/allow-common.js"],
        css=CSS,
        example={"basic": "1200000", "hra": "600000", "salary": "3000000", "city": "metro", "rent": "600000",
                 "ded": "425000", "page": "60", "ppen": "300000", "pint": "100000"},
        assume="Assumes one parent owns the home, both of you are residents and each of you picks the cheaper regime; "
               "a family pension is treated like a pension.",
        related=["pay-rent-to-your-parents", "hra-exemption", "30-percent-deduction-on-rent",
                 "municipal-taxes-on-a-rented-home", "choose-the-cheaper-regime"],
        sections=[
            ("How it works", ui.steps([
                ("Your HRA", "Your HRA exemption is the least of the HRA you get, the rent minus 10% of basic pay and "
                 "DA, and 50% (or 40%) of basic pay and DA. It counts only in the old regime."),
                ("Your parent’s side", "Rent from the home is your parent’s income from house property. Property tax "
                 "they pay comes off, then a flat 30% for repairs. The rest is added to their income."),
                ("The family’s net", "Your tax saving minus your parent’s extra tax. It pays most when your rate is "
                 "high and your parent’s is low: in the new regime a parent with taxable income up to ₹12 lakh pays "
                 "no tax at all."),
            ])),
            ("A worked example", "<p>Ravi earns ₹30 lakh, with basic pay of ₹12 lakh and HRA of ₹6 lakh, and lives in "
             "his mother’s flat in Pune. His other old-regime deductions come to ₹4.25 lakh. He pays her ₹50,000 a "
             "month, ₹6 lakh a year.</p>" + ui.bullets([
                 "His HRA exemption is the least of ₹6,00,000, ₹6,00,000 − ₹1,20,000 = ₹4,80,000, and 50% of "
                 "₹12,00,000 = ₹6,00,000: ₹4,80,000.",
                 "Without it the new regime is cheaper for him at ₹4,75,800. With it the old regime falls to "
                 "₹4,43,040, a saving of ₹32,760.",
                 "His mother, 65, has a ₹3 lakh pension and ₹1 lakh of interest. The rent adds ₹4,20,000 after the "
                 "30% deduction; her income stays under ₹12 lakh, so in the new regime she pays nothing.",
                 "The family keeps ₹32,760 a year.",
             ])),
            ("The conditions", ui.bullets([
                "<b>Your parent owns the home</b>, alone or with your other parent. You can’t pay rent for a home you "
                "own or co-own.",
                "<b>Real payments every month</b>, by bank transfer from your account to theirs. Cash and receipts "
                "with no money behind them are a false claim.",
                "<b>A rent agreement</b> between you and the owner, at a rent close to what the home would fetch.",
                "<b>Your parent declares it</b> as income from house property in their return. The department can "
                "match your claim against their return.",
                "<b>PAN and relationship.</b> If rent is over ₹1 lakh a year, give your employer your parent’s PAN. "
                "Form No. 124, which replaced Form 12BB, asks whether the landlord is a relative.",
                "<b>Rent over ₹50,000 a month</b> means you must deduct TDS on it: see the "
                + ui.tool("tds-rate-finder", "TDS rate finder") + ".",
            ])),
            ("Common mistakes", ui.bullets([
                "Paying rent to your spouse: you share the home, so it is usually not accepted.",
                "Paying the parent with the higher income when both own the home: the rent is split by ownership "
                "shares, so check the title deed.",
                "Paying rent while the old regime still costs you more: HRA saves nothing in the new regime.",
                "Forgetting that the rent is your parent’s money. It is a gift if they give it back, and the "
                "arrangement must be real.",
            ])),
            ("Questions", ui.faq([
                ("Does my parent have to pay tax on it?", "The rent is their income. After the 30% deduction it is "
                 "added to their other income; with a pension and some interest, many parents still pay nothing, "
                 "because the new regime has no tax up to ₹12 lakh of taxable income."),
                ("Both my parents own the home. Whom do I pay?", "Rent from a jointly owned home is split by each "
                 "owner’s share, and each declares their part. Work out each parent’s tax on their share."),
                ("I don’t get HRA. Can I still pay rent to my parents?", "You may be able to deduct it under 80GG "
                 "instead: see the " + ui.tool("hra-calculator", "HRA calculator") + "."),
                ("Can my parent spend the rent on me?", "It is their money once paid. If it comes straight back to "
                 "you, the arrangement isn’t real."),
            ])),
        ],
        sources=[ACT, RULES, R279, RULES_TEXT, EFILE],
        verified=VERIFIED,
    )


# ------------------------------------------------------------------------------------------------ Home loan
def _home(ui):
    fld, seg, sel, chk = ui.fld, ui.seg, ui.sel, ui.chk
    years = [("done", "Before April 2022, or none"), ("2026", "2026-27, this year"), ("2025", "2025-26"),
             ("2024", "2024-25"), ("2023", "2023-24"), ("2022", "2022-23"), ("no", "Not finished yet")]
    first = [("no", "No, or not sure"), ("ee", "80EE: loan sanctioned in 2016-17"),
             ("eea", "80EEA (now section 131): loan sanctioned April 2019 to March 2022")]
    form = (
        # round-105 H9: interest, principal and salary first, the rest folded. Every box keeps its name, default and words. A fold
        # with a figure in it opens by itself (openFilled in static/tools.js). New words are in English on every language page.
        ui.fs("Your home loan",
              fld("home", "Interest this year", "From your lender’s certificate, for the whole loan", "2,00,000", p="home")
              + fld("prin", "Principal repaid this year", "", "1,50,000", p="prin")
              + fld("salary", "Gross salary a year", "", "15,00,000", p="salary")
              + _wide(seg("use", "The home", [("self", "I live in it, or it’s empty"), ("let", "It’s let out")]))
              + _if("use=let", fld("rentin", "Rent you receive a year", "Your whole home’s rent", "2,40,000")
                    + fld("mtax", "Property tax you pay a year")))
        + ui.opt("Your other old-regime deductions",
                 fld("hrax", "Tax-free HRA you claim", "Old regime only; work it out with the HRA calculator")
                 + fld("epf", "Your own EPF a year", "It shares the ₹1.5 lakh 80C limit with the principal", p="epf")
                 + fld("c80", "Other 80C: PPF, ELSS, insurance, school fees")
                 + fld("dedx", "Other deductions: 80D, NPS and the like (now sections 124 to 154)")
                 + fld("other", "Other income a year", "Interest and the like")
                 + fld("age", "Your age on 31 March 2027", "", "35", p="age"),
                 _en("HRA, EPF, 80C; also other income and age"))
        + '<p class="small" id="hl-tip" lang="en-IN" hidden></p>'
        + ui.opt(_en("Joint loan, or a loan for repairs"),
                 fld("share", "Your share of the loan and home, %", "For a joint loan with a co-owner; blank for 100%",
                     "100", dec=True)
                 + _wide(seg("purpose", "The loan was to", [("buy", "Buy or build"), ("fix", "Repair or renovate")])),
                 _en("Can lower what you can claim"))
        + ui.opt("Bought under construction, first-home deductions, stamp duty",
                 sel("pos", "When you got possession", years, "Or when building was completed", pick="done")
                 + fld("pre", "Interest paid before that year, in total", "Before possession; it comes off in five parts")
                 + chk("late", "Finished more than five years after the year you borrowed",
                       "The limit for a home you live in drops to ₹30,000")
                 + sel("first", "Extra deduction for a first home", first, "Only if the loan and home meet its conditions",
                       pick="no")
                 + fld("stamp", "Stamp duty and registration paid this year", "For 80C, in the year you bought"))
    )
    rules = ui.table(["", "Old regime", "New regime"], [
        ["Interest, home you live in", "Up to ₹2,00,000 (₹30,000 for repairs or late completion)", "Nothing"],
        ["Interest, home you let out", "In full, from the rent", "In full, from the rent"],
        ["A loss from the house", "Up to ₹2,00,000 off other income; the rest carried forward 8 years", "Can’t reduce other income or be carried forward"],
        ["Principal, stamp duty, registration", "In 80C, within ₹1,50,000", "Nothing"],
        ["80EE or 80EEA", "₹50,000 or ₹1,50,000 more, for old loans that qualify", "Nothing"],
    ])
    return dict(
        slug="home-loan-tax-calculator", rbar=True,
        next=[("home-loan-prepayment-calculator", "Prepay the loan or not?"), ("old-vs-new", "Old regime or new?"),
              ("home-loan-2-lakh-eligibility", "₹2,00,000 or ₹30,000? Check which limit you get", "en")],  # round-77 home-loan-2-lakh-eligibility
        group="money",
        also=["salary"],
        name="Home loan tax calculator",
        blurb="What your home loan saves in tax, in both regimes: interest, principal, a let-out home, joint loans, 80EE and 80EEA.",
        keywords=["home loan", "24b", "section 24", "80c principal", "80ee", "80eea", "joint home loan", "let out",
                  "house property loss", "pre-construction interest", "emi", "housing loan"],
        h1="Home loan tax calculator",
        lede="Enter this year’s interest and principal from your lender’s certificate to see what your home loan saves "
             "in each regime, for a home you live in or one you let out, alone or with a co-owner.",
        form=form,
        script="t/allow-home.js",
        scripts=["t/allow-common.js"],
        css=CSS,
        example={"use": "self", "home": "200000", "prin": "150000", "salary": "1500000", "hrax": "300000",
                 "dedx": "75000"},
        assume="Assumes one home with one loan, a resident under 60 unless you give your age, and no other income "
               "from house property.",
        related=["home-loan-interest-24b", "home-loan-principal-and-stamp-duty", "pre-construction-interest",
                 "joint-home-loan", "interest-on-a-let-out-home", "house-property-loss-against-salary",
                 "first-home-loan-80ee", "affordable-housing-80eea", "hra-and-home-loan-together",
                 "two-self-occupied-homes"],
        sections=[
            ("How it works", ui.steps([
                ("A home you live in", "In the old regime, interest up to ₹2 lakh a year comes off your income as a "
                 "loss from house property. The limit is ₹30,000 if the loan is for repairs, or the home was finished "
                 "more than five years after the end of the year you borrowed. The new regime gives nothing."),
                ("A home you let out", "Rent less property tax, less a flat 30%, less all the interest. In both "
                 "regimes the interest comes off the rent in full. If that leaves a loss, the old regime sets up to "
                 "₹2 lakh of it off your salary and carries the rest forward for 8 years; the new regime ignores it."),
                ("Principal and stamp duty", "In the old regime they count for 80C, within the same ₹1.5 lakh as your "
                 "EPF, PPF and insurance. This calculator counts principal only from the year the home is finished, "
                 "as most tax officers allow; if you sell the home before five years from the end of the tax year you got possession, the 80C "
                 "you claimed is added back to your income (Schedule XV)."),
                ("Interest before possession", "Interest paid before the year the home is finished comes off in five "
                 "equal parts from that year. For a home you live in, it shares the ₹2 lakh limit."),
                ("A joint loan", "Each co-owner who is also a borrower claims their own share of the interest and "
                 "principal, each with their own ₹2 lakh and ₹1.5 lakh limits."),
            ])),
            ("The rules side by side", rules),
            ("A worked example", "<p>Meera earns ₹15 lakh, claims ₹3 lakh of tax-free HRA for the flat she rents near "
             "work, pays ₹2 lakh of interest and ₹1.5 lakh of principal on a flat in her home town, and has ₹75,000 "
             "of 80D and NPS deductions.</p>" + ui.bullets([
                 "Old regime: ₹15,00,000 − ₹3,00,000 HRA − ₹50,000 standard deduction − ₹2,00,000 interest − "
                 "₹1,50,000 principal − ₹75,000 = ₹7,25,000 taxable. Tax ₹57,500, plus cess: ₹59,800.",
                 "New regime: ₹15,00,000 − ₹75,000 = ₹14,25,000 taxable. Tax ₹93,750, plus cess: ₹97,500.",
                 "Without the loan the new regime would have been her cheaper choice at ₹97,500. With it, the old "
                 "regime is ₹37,700 cheaper: that is what the loan saves her.",
             ])),
            ("Where the law sits now", ui.bullets([
                "Interest: section 24(b) of the 1961 Act is section 22 of the Income-tax Act, 2025; the ₹2 lakh and "
                "₹30,000 limits are in section 22(2).",
                "Set-off and carry forward: sections 71(3A) and 71B are sections 109 and 110.",
                "The new regime: section 115BAC is section 202, which leaves out interest on a home you live in and "
                "any set-off of a house property loss, and lets no such loss carry forward.",
                "Principal and stamp duty: 80C is section 123, with Schedule XV. 80EE and 80EEA are sections 130 and "
                "131, with the same dates and limits as before.",
                "Interest before possession: the Finance Act, 2026 (section 38) changed section 22(2) from 1 April 2026 so that "
                "the ₹2 lakh cap covers the five-part interest as well as the year’s interest, as it did under the 1961 "
                "Act. This calculator keeps the five parts inside the cap.",
            ])),
            ("Common mistakes", ui.bullets([
                "Claiming principal when your 80C is already full from EPF and PPF: it adds nothing.",
                "Claiming the whole loan when you own half: each co-owner claims only their share.",
                "Being a co-borrower without being a co-owner: you get no deduction.",
                "Forgetting the five-part interest from before possession in the years after you move in.",
                "Expecting a let-out home’s loss to cut tax in the new regime: it can’t.",
            ])),
            ("Questions", ui.faq([
                ("Is a home loan worth it in the new regime?", "Only for a home you let out, where the interest comes "
                 "off the rent. For a home you live in, the new regime gives nothing; the calculator shows whether "
                 "the old regime then wins."),
                ("Can I claim HRA and home loan interest together?", "Yes, if you really live in a rented home, for "
                 "example because the home you own is in another city or still being built. Renting in the same city "
                 "needs a real reason. Work out your HRA with the " + ui.tool("hra-calculator", "HRA calculator") + "."),
                ("I have two homes I live in. What then?", "Up to two homes can be treated as self-occupied, but the "
                 "₹2 lakh limit covers both together. A third is treated as let out."),
                ("My home is empty. Is it self-occupied?", "Yes: a home you don’t let out counts as one you live in, "
                 "for up to two homes."),
                ("Should I prepay the loan?", "Prepaying cuts interest you would otherwise deduct. See the "
                 + ui.tool("home-loan-prepayment-calculator", "home loan prepayment calculator") + "."),
                ("What if my loss is more than ₹2 lakh?", "In the old regime the rest carries forward against house property income for 8 years. Track it with the "
                 + ui.tool("loss-carry-forward-register", "loss carry-forward register") + "."),
            ])),
        ],
        sources=[ACT, FINACT, FINBILL, EFILE, RULES],
        verified=VERIFIED,
    )


# ------------------------------------------------------------------------------------------------ Employer NPS
def _nps(ui):
    fld, seg = ui.fld, ui.seg
    form = (
        ui.fs("Your pay",
              fld("basic", "Basic pay a year", "", "12,00,000", p="basic")
              + fld("da", "Dearness allowance a year", "Only DA your terms of employment count as salary; blank if none")
              + fld("salary", "Gross salary a year", "Including any employer NPS you already get", "25,00,000", p="salary")
              + seg("regime", "Your regime", [("new", "New"), ("old", "Old")], p="regime")
              + seg("emp", "Your employer", [("pvt", "Private or PSU"), ("govt", "Government")]))
        + ui.fs("Employer’s contribution",
                fld("pct", "Employer NPS, % of basic pay and DA", "Blank for the most you can deduct", "14", dec=True)
                + fld("epfer", "Employer’s EPF a year", "Often the same as yours, 12% of basic pay", "1,44,000")
                + fld("saf", "Employer’s superannuation fund a year", "If any"))
        + ui.opt("Your age and the pension pot",
                 fld("age", "Your age", "To work out the pot at 60", "30", p="age")
                 + fld("ret", "Return a year, %", "An assumption: 9% if blank", "9", dec=True)
                 + fld("grow", "Pay rise a year, %", "An assumption: 5% if blank", "5", dec=True))
        + ui.opt("Other income and old-regime deductions",
                 fld("ded", "Other deductions in the old regime", "80C, 80D (now sections 123 and 126), HRA exemption, home-loan interest")
                 + fld("other", "Other income a year"))
    )
    return dict(
        slug="employer-nps-calculator",
        group="salary",
        name="Employer NPS calculator",
        blurb="What your employer’s NPS contribution saves in tax, what it does to your take-home, and the pension pot at 60.",
        keywords=["nps", "80ccd(2)", "corporate nps", "employer contribution", "14%", "7.5 lakh", "pension",
                  "section 124", "ctc"],
        h1="Employer NPS calculator",
        lede="Your employer can pay part of your pay into the National Pension System (NPS). It comes off your income "
             "in both regimes, up to 14% of basic pay and DA in the new regime. See the tax saved, the change in your "
             "take-home and what it grows to by 60.",
        form=form,
        script="t/allow-nps.js",
        scripts=["t/allow-common.js"],
        example={"basic": "1200000", "salary": "2500000", "regime": "new", "epfer": "144000", "age": "30"},
        assume="Assumes the contribution comes out of your salary, a resident, and the return and pay rise you give.",
        related=["employer-nps-contribution", "employer-pf-contribution", "restructure-your-ctc", "nps-extra-50000",
                 "nps-lump-sum-at-60"],
        sections=[
            ("How it works", ui.steps([
                ("Your employer pays in", "Your employer puts money into your NPS account, usually by moving it out of "
                 "a taxable part of your pay such as special allowance."),
                ("It is added to your salary, then deducted", "The contribution counts as salary (section 16(k) of the "
                 "2025 Act) and comes off again as a deduction (section 124, the old 80CCD(2)), up to 14% of basic "
                 "pay and DA in the new regime, or 10% in the old (14% for central and state government employers)."),
                ("Your take-home falls by less than the contribution", "The tax you save makes up part of the money that "
                 "goes into NPS instead of your bank account."),
                ("Watch the ₹7.5 lakh cap", "Employer money into EPF, NPS and superannuation above ₹7.5 lakh a year in "
                 "total is taxed as a perk (section 17(1)(h)), and so are the returns on that excess each year "
                 "(section 17(1)(i) and rule 16)."),
            ])),
            ("A worked example", "<p>Basic pay ₹12 lakh, gross salary ₹25 lakh, new regime. Employer NPS at 14% is "
             "₹1,68,000.</p>" + ui.bullets([
                 "Without it: ₹25,00,000 − ₹75,000 = ₹24,25,000 taxable; tax ₹3,07,500 plus cess, ₹3,19,800.",
                 "With it: ₹24,25,000 − ₹1,68,000 = ₹22,57,000 taxable; tax ₹2,64,250 plus cess, ₹2,74,820.",
                 "Tax saved ₹44,980 a year. Take-home falls by ₹1,68,000 − ₹44,980 = ₹1,23,020, while ₹1,68,000 goes "
                 "into the pension each year.",
             ])),
            ("The rules for 2026-27", ui.bullets([
                "<b>14% in the new regime</b> for every employer; <b>10% in the old</b> for private employers and "
                "public sector companies, 14% for central and state government (section 124(1) and (2)).",
                "<b>Basic pay plus DA</b> that the terms of employment count; no other allowances.",
                "<b>Separate from 80C.</b> It doesn’t use the ₹1.5 lakh 80C (now section 123) limit or the extra ₹50,000 for your own NPS.",
                "<b>₹7.5 lakh a year</b> is the cap on employer EPF, NPS and superannuation together.",
                "<b>Locked in</b> until 60, apart from limited partial withdrawals.",
            ])),
            ("Common mistakes", ui.bullets([
                "Asking for 14% in the old regime from a private employer: only 10% is deductible; the rest is taxed.",
                "Cutting basic pay to make room for other benefits: it lowers the NPS limit, EPF and gratuity too.",
                "Forgetting the ₹7.5 lakh cap when EPF is paid on full basic pay and NPS is at 14%.",
                "Treating the pot as cash at 60: part of it must buy an annuity, whose pension is taxed.",
            ])),
            ("Questions", ui.faq([
                ("Is employer NPS worth it in the new regime?", "It is one of the few deductions the new regime keeps, "
                 "so it is the main way to cut tax there. The cost is that the money is locked until 60."),
                ("Does my own NPS contribution count here?", "No. Your own contribution counts under 80CCD(1) and "
                 "80CCD(1B), in the old regime only; see the " + ui.tool("nps-calculator", "NPS calculator") + "."),
                ("What if my employer pays NPS on top of my salary?", "Then your take-home doesn’t fall at all: you "
                 "save the tax on money you never had as salary."),
                ("Are the returns taxed while I work?", "No, unless your employer’s EPF, NPS and superannuation pass ₹7.5 "
                 "lakh a year; then the returns on the excess are taxed each year."),
            ])),
        ],
        sources=[ACT, RULES, RULES_TEXT, EFILE,
                 ("PFRDA: National Pension System", "https://www.pfrda.org.in/")],
        verified=VERIFIED,
    )


# ------------------------------------------------------------------------------------------------ Company car
def _car(ui):
    fld, seg, chk = ui.fld, ui.seg, ui.chk
    form = (
        ui.fs("The car",
              _wide(seg("own", "Whose car", [("emp", "Employer’s, owned or leased"), ("me", "Mine, employer pays costs")])
                    + seg("use", "Used for", [("both", "Work and private"), ("priv", "Private only"), ("off", "Work only")])
                    + seg("cc", "Engine", [("small", "Up to 1.6 litres, or electric"), ("big", "Above 1.6 litres")]))
              + _if("own=emp", _if("use=both", _wide(seg("run", "Running costs for private use",
                                                         [("er", "Employer pays"), ("ee", "I pay")]))))
              + chk("drv", "A driver is provided", "By your employer, or paid for by it")
              + fld("months", "Months you had it this year", "", "12", dec=True))
        + _if("own=emp", _if("use=priv", ui.fs("What your employer spends",
              fld("runc", "Running and upkeep a year, driver included", "Fuel, servicing, insurance, driver’s pay")
              + fld("lease", "Lease or hire charges a year", "If your employer leases the car")
              + fld("cost", "Car’s cost", "If your employer owns it: 10% a year counts as wear and tear")
              + fld("rec", "What you pay your employer for it a year"))))
        + _if("own=me", ui.fs("What your employer pays",
              fld("reimb", "Paid or repaid to you a year", "Fuel, upkeep and driver for your own car", "2,40,000")
              + chk("log", "Your employer keeps a trip log and certifies official use", "Needed for the work share to come off", on=True)))
        + ui.fs("Your tax",
                fld("salary", "Gross salary a year, without the car", "", "30,00,000", p="salary")
                + seg("regime", "Your regime", [("new", "New"), ("old", "Old")], p="regime")
                + fld("k", "What the car costs your employer a year", "Lease, fuel, upkeep, insurance, driver: to compare with taking it as salary"))
        + ui.opt("Other income and old-regime deductions",
                 fld("ded", "Deductions in the old regime", "80C, 80D (now sections 123 and 126), HRA exemption and the like")
                 + fld("other", "Other income a year")
                 + fld("age", "Your age on 31 March 2027", "", "40", p="age"))
    )
    table = ui.table(["Car used for work and private trips", "Up to 1.6 litres or electric", "Above 1.6 litres"], [
        ["Employer pays the running costs", "₹5,000 a month", "₹7,000 a month"],
        ["You pay for private running", "₹2,000 a month", "₹3,000 a month"],
        ["A driver, either way", "plus ₹3,000 a month", "plus ₹3,000 a month"],
    ])
    return dict(
        slug="company-car-perquisite-calculator",
        group="salary",
        name="Company car perquisite calculator",
        blurb="The taxable value of a car from your employer under the 2026 rules, what it costs in tax, and car lease against salary.",
        keywords=["car lease", "company car", "perquisite", "perk", "rule 15", "driver", "electric car", "ev",
                  "car allowance", "fuel reimbursement", "rule 3(2)"],
        h1="Company car perquisite calculator",
        lede="A car from your employer is taxed on a set value, not on what it costs. From April 2026 that is ₹5,000 or "
             "₹7,000 a month, plus ₹3,000 for a driver. See what your car adds to your income, the tax it costs and how "
             "it compares with taking the money as salary.",
        form=form,
        script="t/allow-car.js",
        scripts=["t/allow-common.js", "t/loan-lib.js"],
        css=CSS,
        example={"own": "emp", "use": "both", "cc": "small", "drv": "1", "salary": "3000000", "k": "600000"},
        assume="Assumes one car, a resident, and that your monetary salary is over ₹4 lakh unless you enter less.",
        next=[("rent-free-accommodation-perquisite-calculator", "A house from your employer too? Its value", "en")],
        related=["car-from-your-employer", "restructure-your-ctc", "electric-vehicle-loan-interest-80eeb"],
        sections=[
            ("The values for 2026-27", table + "<p>These are from Table II in rule 15(3) of the Income-tax Rules, 2026, "
             "up from ₹1,800 and ₹2,400, plus ₹900 for a driver, under the 1962 rules. An electric car is valued like a "
             "car up to 1.6 litres. Values are per month, so a car you had for part of the year counts only for those "
             "months.</p>"),
            ("Other cases", ui.bullets([
                "<b>Only for work.</b> No value, if your employer keeps a log of official trips (date, destination, "
                "distance, cost) and certifies the use. Trips between home and office aren’t a perk (section 17(2)(e) "
                "of the 2025 Act).",
                "<b>Only private use.</b> What your employer spends on running and upkeep, the driver included, plus "
                "10% a year of the car’s cost if it owns the car (or the lease charges if it hires it), less what "
                "you pay for it.",
                "<b>Your own car, costs paid by your employer.</b> The payment less ₹5,000 or ₹7,000 a month (plus "
                "₹3,000 for a driver) for work use, if your employer keeps the log and certificate; used only "
                "privately, all of it is taxed.",
                "<b>More than one car.</b> One is valued at the monthly rate; the others as private-use cars.",
                "<b>Salary of ₹4 lakh or less.</b> A car from your employer isn’t taxed as a perk (rule 17), unless "
                "you are a director or have a substantial interest in the company.",
            ])),
            ("Car lease or salary?", "<p>Under a car lease your employer pays the lease, fuel and upkeep out of your "
             "pay. Taken as salary, all that money would be taxed; with the car you are taxed only on the set value. "
             "If a car costs your employer ₹6 lakh a year and you pay 31.2% at the margin, salary would cost you "
             "₹1,87,200 in tax; a car up to 1.6 litres with a driver is taxed on ₹96,000, costing ₹29,952. Ask about "
             "the lease length, what happens if you leave, and what you pay to keep the car at the end.</p>"),
            ("Common mistakes", ui.bullets([
                "Assuming the old ₹1,800 or ₹2,400 values: they rose from 1 April 2026, so the saving is smaller.",
                "No trip log for a car used only for work: without it, it can be valued as partly private.",
                "Counting fuel cards for your own car as tax-free: they are a perk, less the work share.",
            ])),
            ("Questions", ui.faq([
                ("Is a company car taxed in the new regime?", "Yes, in the same way in both regimes. It is one of the "
                 "few pay benefits that still saves tax in the new regime."),
                ("Does an electric car get a lower value?", "It is valued like a car up to 1.6 litres: ₹5,000 a "
                 "month, or ₹2,000 if you pay for private running."),
                ("Does it matter what the car costs?", "Not for a car used for work and private trips: the value is "
                 "set by the engine size and who pays the running costs."),
                ("What if I pay my employer something for the car?", "For a car used only privately, what you pay "
                 "comes off. The monthly values for a car used both ways don’t change."),
            ])),
        ],
        sources=[RULES, R15, RULES_TEXT, ACT],
        verified=VERIFIED,
    )
