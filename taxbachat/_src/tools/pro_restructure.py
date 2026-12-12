"""Professional tax planning, part 1: the salary restructuring planner. See _src/TOOLS.md."""
from pathlib import Path

RULES_PDF = ("Income-tax Rules, 2026, as notified on 20 March 2026 (PDF)",
             "https://www.incometaxindia.gov.in/documents/d/guest/en-notified-it-rules-2026-20-03-2026-pdf")
ACT_PDF = ("Income-tax Act, 2025, as amended by the Finance Act, 2026 (PDF)",
           "https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf")
RULE15 = ("Income-tax Rules, 2026, rule 15: valuation of perquisites", "https://wm.incometaxindia.gov.in/w/rule-15-23")
RULE279 = ("Income-tax Rules, 2026, rule 279: house rent allowance", "https://wm.incometaxindia.gov.in/web/guest/w/rule-279-1")
RULE280 = ("Income-tax Rules, 2026, rule 280: allowances that are exempt", "https://www.incometaxindia.gov.in/w/rule-280-1")
SEC124 = ("Income-tax Act, 2025, section 124: contributions to the pension scheme", "https://www.incometaxindia.gov.in/w/section-124-98")

STEPS = [("pro-salary-restructuring", "1 Restructure salary"), ("pro-monthly-tax-plan", "2 Month by month"),
         ("pro-family-multi-year-plan", "3 Family and 3 years"), ("professional-tax-planning", "4 Your full report")]


def _exists(slug):
    """A sibling page is linked only when its module is in this tree, so the links never point at a page that is not built."""
    here = Path(__file__).parent
    needle = 'slug="' + slug + '"'
    return slug == "pro-salary-restructuring" or any(
        needle in f.read_text(encoding="utf-8") for f in here.glob("*.py") if f.name != Path(__file__).name)


def strip(current):
    parts = []
    for slug, label in STEPS:
        if slug == current:
            parts.append(f'<a href="/taxbachat/{slug}/" aria-current="page"><b>{label}</b></a>')
        elif _exists(slug):
            parts.append(f'<a href="/taxbachat/{slug}/">{label}</a>')
        else:
            parts.append(f"<span>{label}</span>")
    return ('<nav class="pro-steps" aria-label="Professional tax planning">Professional tax planning: '
            + " · ".join(parts) + "</nav>")


def tools(ui):
    fld, seg, chk, fs, opt = ui.fld, ui.seg, ui.chk, ui.fs, ui.opt
    form = (
        strip("pro-salary-restructuring")
        + fs("Your pay",
             fld("ctc", "Cost to company (CTC) a year", "The yearly total on your offer letter", "30,00,000")
             + fld("basic", "Basic pay with DA, a year", "Blank: half of CTC", p="basic")
             + fld("hra", "HRA now, a year", "Blank: 50% of basic in a big city, 40% elsewhere", p="hra")
             + fld("special", "Special allowance now, a year", "Optional. Used only to check your parts add up to CTC")
             + fld("bonus", "Bonus or variable pay, a year", "Taxed as pay; not moved by this page")
             + fld("gratuity", "Gratuity and other employer costs inside CTC, a year", "Never paid to you; leave blank if not in your CTC")
             + seg("regime", "Regime to plan for", [("best", "Whichever is lower"), ("new", "New"), ("old", "Old")], p="regime")
             + seg("city", "Where you live", [("metro", "Big 8 city"), ("other", "Elsewhere")], p="city",
                   small="Mumbai, Delhi, Kolkata, Chennai, Bengaluru, Hyderabad, Pune, Ahmedabad")
             + fld("rent", "Rent you pay, a year", "Monthly rent times 12. Only the old regime uses it", p="rent")
             + fld("age", "Your age on 31 March", "", "30", p="age"))
        + fs("Parts of pay you already have",
             "<p>Enter what your payslip shows today. Leave out what you do not have.</p>"
             + fld("enps", "Employer NPS, a year", "")
             + fld("epfEr", "Employer PF, a year", "Blank: 12% of basic, or of the wage ceiling if lower")
             + fld("epf", "Your own PF and voluntary PF, a year", "Blank: the same as employer PF", p="epf")
             + fld("food", "Meal card, a year", "")
             + fld("phone", "Phone and internet reimbursement, a year", "")
             + fld("lta", "Leave travel allowance, a year", "")
             + fld("car", "Car lease inside CTC, a year", "Employer car lease value"))
        + opt("What you would really use",
              fld("meals", "Meals a month on a meal card", "Up to 31. ₹200 a meal is the tax-free limit", "22")
              + fld("bills", "Phone and internet bills you pay, a year", "Blank: what your payslip repays now")
              + fld("ltaFare", "Fares for a family trip in India this year", "Old regime only. Blank: your LTA now")
              + fld("kids", "Children getting an education allowance", "Up to 2", "0")
              + fld("hostelKids", "Children living in a hostel", "Up to 2", "0")
              + fld("carWant", "Car lease you would take, a year", "Blank: the lease you have now")
              + seg("carsz", "Car engine", [("s", "Up to 1.6 litres"), ("b", "Bigger")])
              + chk("driver", "Employer also pays a driver")
              + fld("minBasic", "Lowest basic your employer will accept", "Percentage of CTC. Most use 40% to 50%", "50", dec=True, val="50")
              + chk("pfFull", "Employer PF is worked out on full basic", "Not on the wage ceiling")
              + chk("npsMax", "Use the full employer NPS limit", "Even where more NPS saves no further tax"),
              "Optional")
        + opt("Your own deductions (old regime)",
              fld("c80", "80C besides your own PF", "PPF, ELSS, life insurance")
              + fld("homePrin", "Home-loan principal, a year", "Counts in the 80C limit", p="prin")
              + fld("homeInt", "Home-loan interest, a year", "Self-occupied: up to ₹2 lakh", p="home")
              + chk("homeJoint", "The loan is joint", "Enter only your share")
              + fld("d80self", "Health insurance for you and family, a year", "")
              + fld("d80par", "Health insurance for parents, a year", "")
              + chk("parSenior", "A parent is 60 or older")
              + fld("nps1b", "Your own NPS, a year", "Extra ₹50,000 deduction, old regime")
              + fld("pt", "Professional tax, a year", "Old regime only, up to ₹2,500"),
              "Optional")
    )
    srcs = [RULES_PDF, ACT_PDF, RULE15, RULE279, RULE280, SEC124]
    limits = ui.table(
        ["Lever", "Limit used here", "Regime"],
        [["Employer NPS", "14% of basic pay and DA in the new regime, 10% in the old (private employer)", "Both"],
         ["Employer PF and NPS together", "₹7.5 lakh a year; the excess is taxed as a perk", "Both"],
         ["HRA", "Least of the HRA, rent less 10% of basic, and 50% of basic (big 8 cities) or 40%", "Old"],
         ["Leave travel allowance", "Fares for trips in India, two in a four-year block", "Old"],
         ["Meal card", "₹200 a meal", "Both"],
         ["Phone and internet", "Actual bills", "Both"],
         ["Gift vouchers", "Under ₹15,000 in the year", "Both"],
         ["Children’s education allowance", "₹3,000 a month a child, two children, from April 2026", "Old"],
         ["Hostel allowance", "₹9,000 a month a child, two children, from April 2026", "Old"],
         ["Company car", "Taxed at ₹5,000 or ₹7,000 a month, plus ₹3,000 for a driver", "Both"],
         ["Employer PF", "12% of basic, or of the monthly wage ceiling if lower", "Both"]])
    return [dict(
        slug="pro-salary-restructuring",
        group="salary",
        order=11,
        name="Salary restructuring planner",
        blurb="Your current pay structure against the best one in each regime: tax and in-hand pay a month, each lever alone and combined, ranked.",
        keywords=["salary restructuring", "ctc breakup", "employer nps", "hra", "meal card", "lta", "basic pay", "pay structure", "tax planning", "professional tax planning"],
        h1="Salary restructuring planner",
        lede="Step 1 of professional tax planning. Enter your CTC and what your payslip has today. You get your current structure "
             "next to the best one in each regime, tax and in-hand pay a month, what each lever saves, and what to ask HR for.",
        form=form,
        script="t/pro-restructure-page.js",
        scripts=["t/struct-common.js", "t/pro-common.js", "t/pro-restructure.js"],
        example={"ctc": "3000000", "basic": "1500000", "rent": "420000", "city": "metro", "age": "34", "regime": "best", "food": "0", "kids": "1"},
        css="@media print{.pro-steps,.pro-strip{display:none}}.pro-steps{margin:0 0 18px;padding:10px 12px;border:1px solid var(--rule);font-size:.92em}"
            ".pro-steps a{white-space:nowrap}.pro-steps a[aria-current]{text-decoration:none}"
            ".pro-acts{padding-left:20px}.pro-acts li{margin:0 0 12px}.pro-acts em{font-style:normal;color:var(--accent)}",
        related=["employer-nps-contribution", "meal-vouchers", "hra-exemption", "leave-travel-allowance", "childrens-education-allowance",
                 "hostel-allowance", "car-from-your-employer", "phone-and-internet-bills", "gifts-from-your-employer"],
        sections=[
            ("How this goes further than the structure optimiser", f"<p>The {ui.tool('salary-structure-optimiser', 'salary structure optimiser')} "
             "builds one structure for one regime. This planner starts from the structure you have, builds the best one for both regimes, "
             "and shows what each lever saves on its own and in the stack. It also tests whether a lower basic pay helps, and ranks the "
             "asks to put to HR by rupees saved. Your inputs are shared with the other steps of professional tax planning, in this browser only.</p>"),
            ("How it works", ui.steps([
                ("Reads your current structure", "Basic, HRA, employer NPS, meal card, phone, LTA, car lease and the rest. Special allowance is what is left of CTC."),
                ("Tests each lever on your current pay", "One at a time, to show what it saves alone."),
                ("Stacks the levers that help", "In order, keeping each only if it cuts tax after the ones before it. Employer NPS goes last and is sized to the least that gives the full saving, unless you tick the box."),
                ("Tries lower basic pay", "Down to the floor you set, because basic pay moves PF, gratuity, HRA and the NPS limit together."),
                ("Compares both regimes", "Tax comes from the same engine as the rest of the site: slabs, rebate, surcharge and cess."),
            ])),
            ("The limits it uses", limits + "<p class=\"small\">Your employer’s policy decides which of these it offers.</p>"),
            ("Conditions and risks of each move", ui.bullets([
                "<b>Employer NPS</b> is locked until 60 and in-hand pay falls by what goes in. Part of the corpus is taxed at withdrawal.",
                "<b>HRA</b> needs rent receipts, and the landlord’s PAN if rent is over ₹1 lakh a year. Old regime only.",
                "<b>Meal cards, phone and gift vouchers</b> help only if you would spend that money anyway. Unclaimed bills are lost pay.",
                "<b>LTA and children’s allowances</b> need tickets or fee receipts and work only in the old regime.",
                "<b>Car lease</b> is worth it only if you want the car. Valuation depends on the employer’s policy; check it with HR.",
                "<b>A lower basic pay</b> cuts PF, gratuity and the NPS limit, and employers often set a floor. The planner does not read the labour-code basic floor; the figure is yours.",
            ])),
            ("Questions", ui.faq([
                ("Does this replace advice from a tax professional?", "No. It is information, built from the rules as this site reads them. Check the points flagged under “How this is worked out” with your employer or a professional."),
                ("Is my pay sent anywhere?", "No. Everything stays in your browser. The other planning steps read the same inputs from this browser."),
                ("Why can the old regime win after restructuring?", "HRA, LTA and children’s allowances only work there. If you have rent, a home loan or 80C savings, the old regime may now be lower."),
            ])),
        ],
        sources=srcs,
        verified="2026-12-12",
        assume="Assumes a private-sector, resident employee with salary as the only income, at today’s rules. Children’s allowance limits are those from April 2026.",
    )]
