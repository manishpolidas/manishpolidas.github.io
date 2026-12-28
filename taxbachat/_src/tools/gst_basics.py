"""GST basics: the GST calculator, the registration checker and the composition scheme calculator.
GST is a separate tax from income tax. Scripts: static/t/gstb-lib.js (shared), gstb-calc.js, gstb-reg.js, gstb-comp.js.
See _src/TOOLS.md."""

VERIFIED = "2026-12-09"

S_RATES = ("CBIC: GST rates for goods and services (the rate notifications of 17 September 2025 took effect on 22 September 2025)",
           "https://cbic-gst.gov.in/gst-goods-services-rates.html")
S_PORTAL = ("GST portal: registration help (who must register, thresholds, simplified registration)",
            "https://www.gst.gov.in/help/registration")
S_22 = ("CGST Act, 2017, section 22: persons liable to be registered (CBIC)",
        "https://taxinformation.cbic.gov.in/content/html/tax_repository/gst/acts/2017_CGST_act/active/chapter6/section22_v1.00.html")
S_24 = ("CGST Act, 2017, section 24: compulsory registration (CBIC)",
        "https://taxinformation.cbic.gov.in/content/html/tax_repository/gst/acts/2017_CGST_act/active/chapter6/section24_v1.00.html")
S_CMP = ("GST portal user manual for composition taxpayers (CMP-08, GSTR-4, turnover limits)",
         "https://tutorial.gst.gov.in/userguide/returns/Manual_CMP02.htm")
S_10 = ("Notification 10/2019-Central Tax: registration limit of ₹40 lakh for goods (GST Council copy)",
        "https://www.gstcouncil.gov.in/sites/default/files/2024-05/notfctn-10-central-tax-english-2019.pdf")
S_GUIDE = ("GST Council: Registration under GST law (state-wise limits), read 10 December 2026",
          "https://www.gstcouncil.gov.in/sites/default/files/e-version-gst-flyers/Registration_under_GST_Law_new.pdf")
S_14 = ("Notification 14/2019-Central Tax: composition limit of ₹1.5 crore (GST Council copy)",
        "https://www.gstcouncil.gov.in/sites/default/files/2024-05/notfctn-14-central-tax-english-2019.pdf")

# Registration limits by state group (lakh, goods / services): g20s10 and p20 20/20, ne4 20/10, others 40/20 (GST Council registration guide).
GROUPS = {
    "ne4": ["MN", "MZ", "NL", "TR"],
    "g20s10": ["AR", "ML", "SK", "UT"],
    "p20": ["PY", "TG"],
}
# States where the composition limit for goods is ₹75 lakh.
LOW = ["AR", "MN", "ML", "MZ", "NL", "SK", "TR", "UT"]

RATES = [("18", "18% (most goods and services)"), ("5", "5%"), ("40", "40% (sin and luxury goods)"),
         ("3", "3% (gold, silver)"), ("1.5", "1.5% (cut and polished diamonds)"), ("0.25", "0.25% (rough diamonds)"),
         ("0", "0% (nil rated)"), ("12", "12% (invoices before 22 Sep 2025)"), ("28", "28% (invoices before 22 Sep 2025)")]


# Sub-headings inside a result sit under its h2 ("Your GST"), so they are h3 (no skipped level), at the h4 size they had.
GSTB_CSS = ".gstb-h{font-size:1em;margin:1.2em 0 .4em}"

# ---- BEGIN round-87 gst-calculator bill (D45): quantity, round-off and a bill to print. Names, addresses, GSTINs, the bill number and date
# are data-nosave and data-noshare and the calculator never reads them: gstb-calc.js writes them into the bill with textContent.
S_CGST = ("Central Goods and Services Tax Act, 2017, as on 1 November 2026 (India Code): sections 31, 32 and 170",
          "https://indiacode.gov.in/items/1f98f6d0-ec9d-42f0-bd50-dc34d25998e1")
# round-109 H40: section 10 and rules 3 and 7, for the composition calculator
S_CGST10 = ("Central Goods and Services Tax Act, 2017, as on 1 November 2026 (India Code): section 10, composition levy", S_CGST[1])
S_RULES3 = ("CGST Rules, 2017, copy as on 24 September 2021 (CBIC): rule 3(3), Form CMP-02, and rule 7, the rates",
            "https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf")
BILL_PRIVATE = ("bseller", "bsaddr", "bsgst", "bbuyer", "bbaddr", "bbgst", "bno", "bdate")
BILL_CSS = (".gb-doc{border:1px solid var(--rule);padding:14px;margin:12px 0}.gb-doc h3{margin:0 0 8px}.gb-pp{display:flex;gap:16px;flex-wrap:wrap}"
            ".gb-pp>div{flex:1 1 200px}.gb-pp p,.gb-top p{margin:2px 0;overflow-wrap:anywhere}#gb-print{display:none}"
            "@media print{body.gb-one>*{display:none!important}body.gb-one>#gb-print{display:block!important}.gb-doc tr{break-inside:avoid}}")


def _bill(ui):
    fld = ui.fld
    h = (ui.chk("rnd", "Round the bill to the nearest rupee", "50 paise or more goes up")
         + ui.chk("bill", "Show a bill I can print")
         + fld("bseller", "Seller’s name", "These details are only for the bill. They are never saved or put in a link", "", kind="text")
         + fld("bsaddr", "Seller’s address", "", "", kind="text") + fld("bsgst", "Seller’s GSTIN", "", "", kind="text")
         + fld("bbuyer", "Buyer’s name", "", "", kind="text") + fld("bbaddr", "Buyer’s address", "", "", kind="text")
         + fld("bbgst", "Buyer’s GSTIN", "If the buyer has one", "", kind="text")
         + fld("bno", "Bill number", "", "", kind="text") + ui.date("bdate", "Bill date"))
    for i in BILL_PRIVATE:
        h = h.replace(f'id="{i}"', f'id="{i}" data-nosave' + (" data-noshare" if i == "bdate" else ""), 1)
    return ui.opt("Round off, or make a bill to print", h)
# ---- END round-87 gst-calculator bill


def tools(ui):
    E, fld, seg, sel, chk, fs, opt = ui.E, ui.fld, ui.seg, ui.sel, ui.chk, ui.fs, ui.opt
    states = [("", "Pick your state")] + sorted(ui.C.STATES.items(), key=lambda x: x[1])
    data = dict(groups=GROUPS, low=LOW, states=dict(ui.C.STATES))
    notgst = ("GST is a separate tax from income tax: it is charged on sales and filed on the GST portal. "
              "Your income tax return is a different matter.")

    # ------------------------------------------------------------------ GST calculator
    row = (fld("name_{i}", "Item", "Optional label", "Laptop", kind="text")
           + fld("amt_{i}", "Amount", "Before GST, or including GST, as chosen above", "10,000", dec=True)
           + fld("qty_{i}", "Quantity", "Blank counts one. With a quantity, the amount is for one piece", "1", dec=True)
           + sel("rate_{i}", "GST rate", RATES, pick="18"))
    c_form = (
        fs("What to work out",
           seg("mode", "What do you want to do?", [("add", "Add GST to a price"), ("out", "Take GST out of a price")])
           + seg("supply", "Where does the sale go?", [("intra", "Within one state"), ("inter", "To another state")],
                 "Within a state GST is split into CGST and SGST; between states it is all IGST"))
        + ui.rep("items", "Items", row, label="Item", add="Add another item", least=1, most=30,
                 note="Each item has its own rate. Amounts are the price of one line on the bill.")
        + _bill(ui)
    )
    rates_table = ui.bullets([
        "<b>0%</b>: fresh produce, milk, many essentials, and some services.",
        "<b>5%</b>: everyday items such as packaged food, medicines and many services; the lower rate for restaurants and hotel rooms in the mid range.",
        "<b>18%</b>: most goods and services, such as electronics, software and professional services.",
        "<b>40%</b>: sin and luxury goods such as tobacco, aerated drinks and large cars.",
        "<b>3%</b>: gold and silver.",
        "<b>1.5% and 0.25%</b>: cut and polished diamonds, and rough diamonds."])
    c = dict(
        slug="gst-calculator", group="business", order=10,
        next=[("gst-registration-checker", "Do you need GST registration?"), ("gst-composition-calculator", "Composition scheme or regular?"),
              ("freelancer-invoice-maker", "Bill for services, with the TDS your client cuts", "en")],
        name="GST calculator",
        blurb="Add GST to a price or take it out of a GST-inclusive price, split into CGST, SGST or IGST, with several items at their own rates.",
        keywords=["gst", "cgst", "sgst", "igst", "reverse gst", "gst bill", "bill maker", "round off", "inclusive", "exclusive", "tax invoice", "18%", "5%"],
        h1="GST calculator",
        lede="Work out the GST on a bill, or find the price before GST from a price that already includes it. "
             "Rates are those in force since 22 September 2025. " + notgst,
        form=c_form, script="t/gstb-calc.js", scripts=("t/gstb-lib.js",), css=GSTB_CSS + BILL_CSS,
        example={"mode": "add", "supply": "intra", "name_1": "Laptop", "amt_1": "50000", "rate_1": "18",
                 "name_2": "Packaged snacks", "amt_2": "2000", "rate_2": "5"},
        data=data, layout="stack", out_title="Your GST",
        empty="Enter an amount to see the GST.",
        assume="Prices and rates as you enter them. It doesn’t check which rate your product carries or add any cess.",
        related=["gst-registration-threshold", "gst-composition-scheme", "gst-input-tax-credit", "export-services-under-lut"],
        sections=[
            ("How it works", ui.steps([
                ("Adding GST", "GST = price × rate. Price with GST = price + GST. At 18%, ₹1,000 becomes ₹1,180."),
                ("Taking GST out", "Price before GST = price with GST ÷ (1 + rate). At 18%, ₹1,180 ÷ 1.18 = ₹1,000. "
                 "Do not subtract 18% of ₹1,180: that gives ₹967.60, which is wrong."),
                ("Splitting it", "Within one state the GST is half CGST (to the Centre) and half SGST (to the state). "
                 "Between states, or from outside India, it is all IGST."),
                ("Several items", "Each line is worked out at its own rate and added up. The table also shows the tax by rate, "
                 "which is how returns ask for it.")])),
            ("A worked example", "<p>A laptop at ₹50,000 (18%) and packaged snacks at ₹2,000 (5%), sold within a state. "
             "GST on the laptop is ₹9,000 and on the snacks ₹100, so ₹9,100 in all: CGST ₹4,550 plus SGST ₹4,550. "
             "The bill totals ₹61,100.</p>"),
            ("A bill with several items", "<p>Open “Round off, or make a bill to print”. Add a line for each item, with its quantity and rate. "
             "Two chairs at ₹999.50 each (18%) and one plant at ₹150 (5%), sold within a state: before GST ₹2,149, CGST ₹183.66, SGST ₹183.66, so "
             "₹2,516.32. Rounded off, the bill is ₹2,516.</p>" + ui.bullets([
                 "Section 170 of the CGST Act rounds tax to the nearest rupee: 50 paise or more goes up, less is dropped. The bill total here is rounded the same way.",
                 "Section 31 asks a registered seller for a tax invoice showing the description, quantity, value and tax. The rules ask for more, such as an "
                 "item code (HSN). We have not read that list for this page, so check it before you use the bill as your tax invoice.",
                 "Not registered? Then you must not collect GST (section 32)."])),
            ("GST rates in 2026-27", f"<p>The GST rate changes that took effect on <b>22 September 2025</b> left three main rates: "
             f"5%, 18% and 40%. The old 12% and 28% slabs went, and the compensation cess ended for most goods. Tobacco and "
             f"similar products are charged under separate levies not covered here.</p>{rates_table}"
             f"<p>Which rate applies depends on the exact product or service. Look yours up in the rate schedule on the CBIC site.</p>"),
            ("Common mistakes", ui.bullets([
                "Taking 18% off a GST-inclusive price instead of dividing by 1.18.",
                "Using the old 12% or 28% on invoices dated after 21 September 2025.",
                "Charging CGST and SGST on a sale to another state: that must be IGST.",
                "Charging GST when you are not registered or are under the composition scheme."])),
            ("Questions", ui.faq([
                ("When do I charge CGST and SGST, and when IGST?", "When the supplier and the place of supply are in the same state, "
                 "it is CGST and SGST. When they are in different states, it is IGST. The place of supply rules decide, and for "
                 "services they can differ from where you are."),
                ("Does the calculator handle cess?", "No. Compensation cess ended for most goods from 22 September 2025. "
                 "Tobacco and pan masala are charged under separate levies."),
                ("Is GST charged on top of the price shown in shops?", "Retail prices are usually the maximum retail price, which already "
                 "includes GST. Use the ‘take GST out’ option for those."),
            ])),
        ],
        sources=[S_RATES, ("CGST Act, 2017 (CBIC)", "https://www.cbic.gov.in/"), S_CGST, S_PORTAL],
        verified=VERIFIED)

    # ------------------------------------------------------------------ registration checker
    r_form = (
        fs("Your business",
           seg("biz", "What do you supply?", [("goods", "Goods"), ("services", "Services"), ("both", "Both")], pick=1)
           + sel("state", "Your state or union territory", states, "Limits differ for some states", p="state")
           + fld("turn", "Your turnover for the year", "All sales across India under your PAN, including exempt "
                 "supplies and exports", "30,00,000"))
        + fs("Does any of this apply?",
             chk("inter", "I sell goods to customers in other states")
             + chk("ecom", "I sell through an e-commerce operator (marketplace)")
             + chk("rcm", "I pay GST under reverse charge on something I buy")
             + chk("casual", "I supply from a temporary stall or fair (casual taxable person)")
             + chk("nonres", "I am a non-resident supplier in India (non-resident taxable person)")
             + sel("oth", "Any other compulsory case", [("", "None of these"), ("agent", "I supply as an agent for another registered person"),
                                                         ("isd", "Input service distributor"), ("tds", "I must deduct tax at source under GST"),
                                                         ("oidar", "Online information and database access from abroad"),
                                                         ("eco", "I run an e-commerce platform")]))
        + opt("Registering voluntarily", chk("vol", "I am thinking of registering although I may not have to"), "Optional")
    )
    r = dict(
        slug="gst-registration-checker", group="business", order=11,
        next=[("gst-composition-calculator", "Composition scheme or regular?"), ("gst-due-dates", "GST due dates"),
              ("upi-turnover-checker", "Work out your turnover from UPI and bank credits", "en")],  # round-69 upi-turnover-checker
        name="GST registration checker",
        blurb="Must you register for GST? Your turnover, state, kind of sales and the compulsory cases, with what registration changes.",
        keywords=["gst registration", "threshold", "40 lakh", "20 lakh", "e-commerce", "voluntary", "gstin", "reverse charge", "casual"],
        h1="Do I need GST registration?",
        lede="Answer a few questions and see whether you must register, the limit that applies to you and why. " + notgst,
        form=r_form, script="t/gstb-reg.js", scripts=("t/gstb-lib.js",), css=GSTB_CSS,
        example={"biz": "goods", "state": "MH", "turn": "3500000", "inter": False},
        data=data, layout="stack", out_title="Registration check",
        empty="Enter your turnover to check.",
        assume="That your turnover is for one PAN and one financial year, and that you supply from within India. It applies the general limits and a simple list of compulsory cases.",
        related=["gst-registration-threshold", "gst-composition-scheme", "gst-input-tax-credit", "export-services-under-lut"],
        sections=[
            ("How it works", ui.steps([
                ("The limit", "A business must register once its turnover in a financial year passes ₹40 lakh for goods or ₹20 lakh for "
                 "services (or goods and services together). Lower limits apply in some states."),
                ("Turnover counted", "All your supplies under one PAN across India, taxable, exempt and exports, but not the GST itself."),
                ("Compulsory cases", "Some people must register whatever their turnover: sellers of goods to other states, casual and "
                 "non-resident taxable persons, input service distributors, those who must deduct tax at source, and a few more."),
                ("When", "Within 30 days of crossing the limit. Registration then counts from the day you crossed.")])),
            ("The limits", ui.table(["Kind of business", "Most states", "Some north-eastern and special-category states"],
                                    [["Goods only", "₹40 lakh", "₹20 lakh in Arunachal Pradesh, Manipur, Meghalaya, Mizoram, Nagaland, Puducherry, Sikkim, Telangana, Tripura and Uttarakhand"],
                                     ["Services, or goods and services", "₹20 lakh", "₹10 lakh in Manipur, Mizoram, Nagaland and Tripura"]])
             + "<p>These limits follow the GST Council’s registration guide and Notification 10/2019-Central Tax (checked 10 December 2026). "
               "Confirm the figure for your state with its GST office before you rely on it.</p>"),
            ("Simplified registration", "<p>Since 1 November 2025, small applicants can use a simplified route (Rule 14A of the CGST Rules): "
             "approval in 3 working days if they expect to owe no more than about ₹2.5 lakh of output tax a month on supplies to other businesses, "
             "with Aadhaar authentication. Confirm the conditions on the GST portal before you rely on it.</p>"),
            ("Common mistakes", ui.bullets([
                "Counting only taxable sales: exempt sales and exports count toward the limit.",
                "Thinking a low turnover excuses you when you sell goods to another state.",
                "Waiting past 30 days after crossing the limit.",
                "Registering voluntarily and forgetting the returns that follow, even in months with no sales."])),
            ("Questions", ui.faq([
                ("I am a freelancer earning ₹18 lakh. Do I need GST?", "In most states, no: services have a ₹20 lakh limit. In a state with a "
                 "lower limit, or if you also sell goods, check. Exports of services count as turnover."),
                ("Can I register below the limit?", "Yes. Voluntary registration lets you claim input tax credit, but you then charge GST and file returns like anyone else."),
                ("Does registration affect my income tax?", "Not directly. They are separate taxes. Your GST turnover should match what you report for income tax."),
            ])),
        ],
        sources=[S_22, S_24, S_PORTAL, S_10, S_GUIDE],
        verified=VERIFIED)

    # ------------------------------------------------------------------ composition calculator
    # round-109 H40: trade, state and sales first, the rest folded. Every box keeps its name and default; a fold with a figure or a
    # tick in it opens by itself (openFilled in static/tools.js). The 'inter' and 'ecom' words follow section 10(2)(c) and (d).
    m_form = (
        fs("Your business",
           sel("type", "What do you do?", [("trader", "Trader (goods)"), ("maker", "Manufacturer"), ("rest", "Restaurant"), ("svc", "Services")],
               "Services is the services option, for suppliers of services up to ₹50 lakh", pick="trader")
           + sel("state", "Your state or union territory", states, "A few states have a lower limit", p="state")
           + fld("turn", "Your sales for the year", "What customers pay you, this year", "80,00,000"))
        + opt("Compare with regular GST",
             fld("buy", "Purchases and expenses with GST", "Before GST, a year. Enter 0 if you have none", "50,00,000")
             + sel("rate", "GST rate on your sales", RATES[:7], pick="18")
             + sel("brate", "GST rate on those purchases", RATES[:7], pick="18")
             + seg("pass", "Your prices under the regular scheme", [("incl", "Stay the same"), ("top", "GST added on top")],
                   "Stay the same: customers pay no more, so GST comes out of your margin"),
             "We assume 18% GST")
        + opt("Last year’s sales, and what rules composition out",
              fld("prev", "Last year’s turnover", "Decides if you can opt in. Blank means the same as this year", "")
              + chk("inter", "I sell goods to other states", "Services sold to other states rule it out too")
              + chk("ecom", "I sell services through an e-commerce operator", "A website or app that must collect GST at source (TCS). Selling goods on one no longer "
                    "rules you out, since 1 October 2023. Restaurant on a food app? Ask a CA")
              + chk("ice", "I make ice cream, pan masala or tobacco products"), "We assume none apply")
    )
    m = dict(
        slug="gst-composition-calculator", group="business", order=12,
        next=[("gst-registration-checker", "Do you need GST registration?"), ("presumptive-tax-calculator", "Presumptive income tax on your turnover"),
              ("gst-year-end-checklist", "What to file before 1 April")],
        name="GST composition scheme calculator",
        blurb="Can you use the composition scheme, and does it cost less than regular GST for your sales and purchases?",
        keywords=["composition", "cmp-08", "gstr-4", "1.5 crore", "bill of supply", "restaurant 5%", "6% services"],
        h1="GST composition scheme calculator",
        lede="Pick your trade and enter your sales to see whether the composition scheme is open to you and what it costs. Add your "
             "purchases to compare it with regular GST (tax on sales less credit on purchases). " + notgst,
        form=m_form, script="t/gstb-comp.js", scripts=("t/gstb-lib.js",), css=GSTB_CSS,
        example={"type": "trader", "turn": "8000000", "buy": "5000000", "rate": "18", "brate": "18", "pass": "incl"},
        data=data, layout="stack", out_title="Composition or regular",
        empty="Enter your sales to compare.",
        assume="One rate on all your sales and one on all your purchases, all purchases eligible for input credit, and a year of unchanged volumes.",
        related=["gst-composition-scheme", "gst-registration-threshold", "gst-input-tax-credit"],
        sections=[
            ("How it works", ui.steps([
                ("Eligibility", "Last year’s turnover up to ₹1.5 crore for goods and restaurants (₹75 lakh in some special-category states), "
                 "or ₹50 lakh for the services option. No sales of goods or services to other states."),
                ("The tax", "A flat percentage of turnover: 1% for traders and manufacturers, 5% for restaurants, 6% for services. A trader pays it on "
                 "taxable sales only, so leave exempt sales out (rule 7 of the CGST Rules)."),
                ("The comparison", "Regular scheme: tax on your sales less the credit on your purchases. Composition: the flat tax, with no credit."),
                ("Returns", "CMP-08 each quarter to pay, and GSTR-4 once a year, instead of the regular monthly or quarterly returns.")])),
            ("A worked example", "<p>A trader with ₹80 lakh of sales and ₹50 lakh of purchases, both at 18%, whose prices stay the same. "
             "Regular scheme: output tax is ₹80,00,000 − ₹80,00,000 ÷ 1.18 = ₹12,20,339 (rounded), less credit of 18% × ₹50,00,000 = ₹9,00,000, so "
             "₹3,20,339 payable. Composition: 1% × ₹80,00,000 = ₹80,000. Composition saves about ₹2,40,339 a year here, "
             "provided you really can’t charge GST and your customers are consumers.</p>"),
            ("What you give up", ui.bullets([
                "Input tax credit on purchases and expenses.",
                "The right to charge GST: you issue a bill of supply and customers cannot claim credit.",
                "Sales of goods or services to other states, and services sold through an e-commerce operator that must collect GST at source "
                "(conditions (c) and (d) in the CGST Act’s composition section, linked below). Until 30 September 2023 goods sold that way were barred too.",
                "You must leave the scheme if turnover crosses the limit during the year."])),
            ("Questions", ui.faq([
                ("When does composition win?", "When you add a lot to the cost of what you buy, so there is little credit to lose, and most of your sales go to consumers, who cannot claim credit anyway."),
                ("When does it lose?", "When your margin is thin, so the credit on your purchases covers most of the GST on your sales, or your customers are businesses that need your invoices to claim credit."),
                ("When can I opt in?", "A business already on regular GST files Form CMP-02 before the tax year starts, so by 31 March for the year from 1 April (rule 3(3) of the "
                 "CGST Rules). Within 60 days of the year’s start it also files Form ITC-03, about credit on its stock. A new business can choose the scheme when it registers. "
                 "We read these rules in the government’s 2021 copy: check the dates on the GST portal."),
            ])),
        ],
        sources=[S_CMP, S_14, S_PORTAL, S_CGST10, S_RULES3],
        verified=VERIFIED)
    return [c, r, m]
