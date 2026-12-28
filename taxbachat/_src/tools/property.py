"""Property and gold: capital gains on a property sale, the exemptions that can cut it, and tax on gold.
The sums are in static/t/prop-lib.js (shared, with the CII from static/t/cii.js), prop-sale.js, prop-exempt.js and prop-gold.js. See _src/TOOLS.md."""
import taxjs  # noqa: E402

VERIFIED = "2026-12-09"

S_CII = ("CBDT Notification 85/2026 (S.O. 3889(E)), 15 July 2026: Cost Inflation Index 384 for 2026-27",
         "https://www.incometaxindia.gov.in/w/notification-no.-85-2026-f.no.370149/112/2026-tpl-/-so-3889-e-cost-inflation-index-for-financial-year-2026-27")
S_CIIGZ = ("Gazette of India copy of the same notification", "https://egazette.gov.in/WriteReadData/2026/274522.pdf")
S_CIIT = ("Income Tax Department: Cost Inflation Index table", "https://www.incometaxindia.gov.in/w/cost-inflation-index")
S_ACT = ("Income-tax Act, 2025 as amended by the Finance Act, 2026 (Income Tax Department, PDF)",
         "https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf")
S_FA = ("Finance Act, 2026 (Gazette of India, 30 March 2026)", "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
S_FB = ("Finance Bill, 2026 (Income Tax Department)", "https://incometaxindia.gov.in/Budgets%20and%20Bills/2026/Finance_Bill-2026.pdf")
S_TDS = ("Income Tax Department: TDS on purchase of immovable property (section 194-IA)",
         "https://www.incometaxindia.gov.in/w/tds-purchase-of-immovable-property")
S_86 = ("Income Tax Department: section 86 of the Income-tax Act, 2025 (the old section 54F)",
        "https://www.incometaxindia.gov.in/w/section-86-117")
S_RBI = ("Reserve Bank of India: Sovereign Gold Bond scheme", "https://www.rbi.org.in/")

CSS = (".prop-h{font-weight:600;margin:16px 0 0}"
       ".prop-two[hidden]{display:none}"
       ".prop-n{margin:14px 0 4px;color:var(--muted)}")


def _person(ui, note="", fold=""):
    """The same boxes on each page here. fold: the summary's small text, to put them in a fold (round-102 G24)."""
    fld, seg = ui.fld, ui.seg
    wrap = (lambda t, x, note: ui.opt(t, x, fold)) if fold else ui.fs
    return wrap(
        "You and your other income",
        seg("res", "Where you live for tax", [("res", "Resident"), ("nr", "Non-resident")], p="res")
        + fld("salary", "Salary a year", "Gross, before the standard deduction. Blank if none", "15,00,000", p="salary")
        + fld("other", "Other income taxed at slab rates", "Interest, rent after the 30% deduction, business profit", "0")
        + fld("ded", "Deductions, old regime only", "80C, 80D and the like (now sections 123 to 154). Ignored in the new regime", "0")
        + seg("regime", "Regime", [("new", "New"), ("old", "Old")], p="regime")
        + fld("age", "Your age on 31 March", "Matters only in the old regime", "30", p="age"),
        note=note)


def tools(ui):
    fld, seg, sel, chk, date = ui.fld, ui.seg, ui.sel, ui.chk, ui.date
    tool, faq, bullets, steps, table = ui.tool, ui.faq, ui.bullets, ui.steps, ui.table

    # ------------------------------------------------------------------ property sale
    # round-102 G24: two dates and two prices first. Everything else is folded with the same names, defaults and sums;
    # static/tools.js opens a fold that holds a saved, shared or profile figure, so none is counted out of sight.
    sale_form = (
        ui.fs("Dates and prices",
              date("pdate", "Date you bought it", "Of the registered deed or the allotment. Inherited: the date the previous owner bought it")
              + fld("pcost", "What you paid", "The price plus stamp duty, registration and brokerage. Inherited: the previous owner’s cost", "45,00,000")
              + date("sdate", "Date you sold it", "Of the sale deed or, if the deed came later, when you gave possession")
              + fld("sprice", "Sale price", "What the deed says you got", "90,00,000"))
        + '<p class="prop-n">Open what applies to you: each can change the answer. Left as they are, the answer is for a resident '
          "with no other income, in the new regime, who bought the property.</p>"
        + _person(ui, fold="Salary, regime, or living abroad")
        + ui.opt("Stamp duty value, selling costs and TDS",
                 fld("stamp", "Stamp duty value", "The circle or ready reckoner rate on the sale date, or on the agreement date if some of the price came by bank or online on or before it. If more than 110% of the price, it counts as the price")
                 + fld("tcost", "Costs of selling", "Brokerage and legal fees to transfer it. Not what you spent improving it")
                 + fld("tds", "TDS the buyer deducted", "1% if the price was ₹50 lakh or more. See Form 26AS or the AIS"),
                 "From the sale deed and Form 26AS")
        + ui.opt("Improvements",
                 ui.rep("imp", "Improvements",
                        date("impd_{i}", "Date", "When you paid for it")
                        + fld("impa_{i}", "Amount", "Extra rooms, a new floor, major structural work. Not repairs or painting"),
                        label="Improvement", add="Add an improvement", least=1, most=15,
                        note="Work that added to the property, with bills."),
                 "Work that added to it, with bills")
        + ui.opt("Inherited or gifted",
                 seg("acq", "How you got it", [("buy", "Bought it"), ("inh", "Inherited or gifted")],
                     "Inherited or gifted: use the previous owner’s cost and date above")
                 + date("idate", "Date you received it", "Decides whether you get the indexation choice (property acquired before 23 July 2024)")
                 + seg("ixfrom", "Index the cost from", [("prev", "The year the previous owner bought it"), ("mine", "The year you received it")],
                       "Courts have disagreed. The first gives a bigger cost"),
                 "If you did not buy it yourself")
        + ui.opt("Bought before 1 April 2001",
                 fld("fmv01", "Fair market value on 1 April 2001", "From a registered valuer. It can replace what you paid if higher")
                 + fld("stamp01", "Stamp duty value on 1 April 2001", "The circle rate then. The 2001 value can’t be more than this"),
                 "The 2001 value can cut the gain"))
    sale_example = {"pdate": "2015-06-10", "pcost": "4500000", "impd_1": "2019-03-15", "impa_1": "500000",
                    "sdate": "2026-08-20", "sprice": "9000000", "stamp": "9000000", "tcost": "100000",
                    "salary": "1500000", "res": "res", "regime": "new"}
    # The printed table: a sample of early years, then every year from 2019-20, from static/t/cii.js via taxjs.
    cii_rows = [[a, str(i)] for a, i in taxjs.cii() if a in ("2001-02", "2005-06", "2010-11", "2015-16") or a >= "2019-20"]
    sale = dict(
        slug="property-capital-gains-calculator",
        next=[("capital-gains-exemption-calculator", "Save the tax under 54 or 54EC"), ("advance-tax-calculator", "Advance tax on the gain"), ("which-itr-form", "Which ITR form to file"),
               ("farmland-sale-checker", "Sold farmland? Check whether it is taxed at all", "en"),
               ("co-owned-property-sale-splitter", "Owned with someone? Split the gain and TDS by owner", "en"),  # round-65 co-owned-property-sale-splitter
               ("inherited-gifted-asset-cost-finder", "Inherited or gifted? Find the previous owner’s cost and date", "en"),  # round-65 inherited-gifted-asset-cost-finder
               ("overseas-property-sale-calculator", "Property abroad? Indian tax and foreign tax credit", "en")],  # round-65 overseas-property-sale-calculator
        group="invest", also=["money", "nri"], order=30,
        who=["home", "landlord", "inv", "nri"],
        name="Property capital gains calculator",
        blurb="Tax on selling land or a building: indexation or 12.5%, the 1 April 2001 value, the stamp duty rule and the buyer’s TDS.",
        keywords=["property", "land", "plot", "flat", "house", "sale", "capital gains", "indexation", "cii",
                  "cost inflation index", "stamp duty value", "circle rate", "50c", "194ia", "tds", "inherited", "2001"],
        h1="Property capital gains calculator",
        lede="Selling land, a flat or a house? Start with two dates and two prices. "
             "You see the gain, the tax at 12.5% without indexation and at 20% with it, and which is lower, "
             "after the buyer’s 1% TDS.",
        form=sale_form,
        script="t/prop-sale.js",
        scripts=["t/cii.js", "t/prop-lib.js"],
        css=CSS,
        example=sale_example,
        empty="Enter your property’s purchase and sale details to see the tax.",
        assume="For land or a building sold between 23 July 2024 and 31 March 2027, held by a resident or non-resident "
               "individual or HUF as a capital asset, not as stock in a business. Tax is the extra tax the gain adds to "
               "your other income. No exemption (54, 54EC, 54F; now sections 82, 85 and 86) is applied. Indexation uses the Cost Inflation Index "
               "table, and the lower of the two long-term options is chosen for residents.",
        related=["indexation-choice-on-property", "sell-within-10-percent-of-circle-rate", "property-bought-before-2001",
                 "inherited-property", "section-54-new-house", "section-54ec-bonds", "long-term-holding-periods"],
        sections=[
            ("How the tax on a property sale works", steps([
                ("Decide what counts as the sale price", "Normally the price in the deed. If the stamp duty value (the "
                 "circle rate) is more than 110% of the price, the stamp duty value is used instead, under section 50C "
                 "(now 78)."),
                ("Take off the cost", "What you paid, plus stamp duty and registration, plus the cost of improvements, "
                 "plus what it cost to sell. Repairs and interest are not part of it."),
                ("Check if it is long-term", "Held more than 24 months, counting from the previous owner’s purchase if "
                 "you inherited or were gifted it. Otherwise the gain is short-term and added to your income at slab rates."),
                ("Pick the lower long-term tax", "A resident individual or HUF who acquired the property before "
                 "23 July 2024 pays the lower of 12.5% on the gain without indexation and 20% on the gain with indexation "
                 "(section 112, now 197). Anyone else pays 12.5% without indexation."),
                ("Count the TDS", "Where the price or the stamp duty value is ₹50 lakh or more, the buyer deducts 1% of whichever is higher under section 194-IA "
                 "(now 393(1) Table item 3(i) of the 2025 Act) and files Form 26QB (Form 141 now). It is a credit against your tax."),
            ])),
            ("A worked example", "<p>Meena bought a flat on 10 June 2015 for ₹45,00,000, spent ₹5,00,000 on a new room "
             "on 15 March 2019, and sold it on 20 August 2026 for ₹90,00,000, paying ₹1,00,000 to sell. She has no other "
             "income and is in the new regime.</p>"
             + table(["Step", "Amount"], [
                 ["Without indexation: 90,00,000 − 45,00,000 − 5,00,000 − 1,00,000", "₹39,00,000"],
                 ["Tax at 12.5% on 39,00,000 less the ₹4,00,000 basic exemption, plus 4% cess", "₹4,55,000"],
                 ["Indexed cost: 45,00,000 × 384 ÷ 254", "₹68,03,150"],
                 ["Indexed room: 5,00,000 × 384 ÷ 280", "₹6,85,714"],
                 ["With indexation: 90,00,000 − 68,03,150 − 6,85,714 − 1,00,000", "₹14,11,136"],
                 ["Tax at 20% on 14,11,136 less 4,00,000, plus cess", "₹2,10,316"]])
             + "<p>Indexation wins by about ₹2.45 lakh, so she pays ₹2,10,316 less the buyer’s TDS of ₹90,000.</p>"),
            ("Cost Inflation Index", "<p>Indexation multiplies each cost by the index of the year of sale over the "
             "index of the year you bought (or 2001-02, if you bought earlier). The 2026-27 figure of 384 was notified "
             "on 15 July 2026.</p>" + table(["Tax year", "Index"], cii_rows)
             + "<p>The calculator holds every year from 2001-02 to 2026-27. Improvements are indexed by the year each "
             "was made.</p>"),
            ("Special cases", bullets([
                "<b>Bought before 1 April 2001.</b> You can use the property’s fair market value on 1 April 2001 as its "
                "cost, if higher than what you paid, but not above the stamp duty value on that date. Work done before "
                "then is left out. Indexation then starts at 2001-02.",
                "<b>Inherited or gifted.</b> Your cost is the previous owner’s cost and their years of holding count as "
                "yours. For indexation, whether the base year is the previous owner’s or the year you received it is "
                "argued: this page lets you pick, and the choice is yours to defend, so keep records.",
                "<b>Non-residents.</b> 12.5% without indexation, and the buyer deducts tax at the higher rate on the whole "
                "price, not 1%. See the " + tool("nri-property-tds-calculator", "NRI property TDS calculator") + ".",
                "<b>Bought on or after 23 July 2024.</b> Only the 12.5% rate, no indexation.",
                "<b>Rural farmland</b> is not a capital asset, so selling it is not taxed. See "
                + ui.brk("rural-agricultural-land") + ".",
            ])),
            ("Common mistakes", bullets([
                "Using the price in the deed when the stamp duty value is more than 110% of it.",
                "Indexing the improvements by the purchase year instead of the year each was made.",
                "Adding repairs, painting or home loan interest to the cost.",
                "Forgetting that the buyer’s 1% TDS is only a credit: tax on the gain can be more or less.",
                "Missing the exemptions. Put the gain into a house, 54EC bonds or other land within the time allowed with the "
                + tool("capital-gains-exemption-calculator", "capital gains exemption calculator") + ".",
            ])),
            ("Questions", faq([
                ("Can I still choose indexation?", "Yes, if you are a resident individual or HUF and you acquired the land or "
                 "building before 23 July 2024. You pay the lower of the two taxes. Property bought on or after that date "
                 "gets only the 12.5% rate."),
                ("What if I sell for less than the circle rate?", "If the circle rate is no more than 110% of your price, your price "
                 "counts. Beyond that the circle rate counts as the price. If you think it is too high, you can ask the officer "
                 "for a valuation. See " + ui.brk("sell-within-10-percent-of-circle-rate") + "."),
                ("Is a flat bought from a builder long-term after 24 months?", "Yes, counted from the date of the allotment or "
                 "agreement if you paid by instalments under it, and from the deed date if you bought a resale flat. Keep "
                 "the allotment letter."),
                ("Is the gain taxed in the year I signed or the year I registered?", "Normally the year the property is "
                 "transferred, which is when the sale deed is registered or possession is handed over under the agreement."),
                ("When should I see a chartered accountant?", "For inherited property with an old, unclear cost, for sales "
                 "to relatives or below the circle rate, for a business’s land, or when you are claiming an exemption."),
            ])),
        ],
        sources=[S_CII, S_CIIGZ, S_CIIT, S_ACT, S_FA, S_TDS],
        verified=VERIFIED,
    )

    # ------------------------------------------------------------------ exemption planner
    # round-92 E32: what was sold and when come first; prop-exempt.js then lists the ways open, with last dates, in
    # #exways and hides the fields that don't apply. Field names, defaults and results are as before.
    ex_form = (
        ui.fs("What you sold, and when",
              sel("asset", "What you sold", [
                  ("house", "A residential house or flat"),
                  ("land", "A plot, shop, office or other land or building"),
                  ("agri", "Agricultural land"),
                  ("other", "Shares, gold, a business asset or anything else")], pick="house")
              + date("sdate", "Date you sold it", "Sets your deadlines")
              + sel("owned", "Houses you own besides the new one", [("0", "None"), ("1", "One"), ("2", "Two or more")],
                    "Section 54F (now 86) is closed if you own more than one house on the day of the sale", pick="0")
              + '<div class="hint" id="exways" role="status"><p><b>Enter the sale date to see which ways are open to you, with last dates.</b></p></div>')
        + ui.fs("Your gain",
              fld("gain", "Long-term capital gain", "From the sale. Use the property calculator or your own working", "50,00,000")
              + sel("rate", "How the gain is taxed", [
                  ("flat", "12.5%: property, gold, unlisted shares"),
                  ("idx", "20% with indexation: property bought before 23 July 2024"),
                  ("a", "12.5% over ₹1.25 lakh: listed shares and equity funds")], pick="flat")
              + fld("net", "Net sale price", "The price less the cost of selling. Section 54F works on this, not on the gain"))
        + ui.fs("What you plan to put in",
                fld("newhouse", "A house you bought or will buy or build", "Its full cost. Sections 54 and 54F", "30,00,000")
                + fld("cgas", "Deposit in a Capital Gains Account", "Money you haven’t spent by the return’s due date. Counts for the house or farmland, not bonds")
                + fld("bonds", "54EC bonds", "Bought within 6 months. Land and buildings only. Up to ₹50 lakh")
                + fld("newagri", "Farmland you bought or will buy", "Section 54B")
                + chk("two", "I will buy two houses, and my gain is ₹2 crore or less", "Section 54 allows it once in a lifetime"))
        + _person(ui))
    ex = dict(
        slug="capital-gains-exemption-calculator",
        next=[("property-capital-gains-calculator", "Work out the gain on a property"),
              ("reinvestment-deadline-tracker", "Put your last dates in a calendar"),  # round-92 E32
              ("gold-tax-calculator", "Work out the gain on gold"), ("advance-tax-calculator", "Advance tax on what stays taxable"),
              ("co-owned-property-sale-splitter", "Sold with co-owners? Each owner’s own exemption", "en"),  # round-65 co-owned-property-sale-splitter
              ("tenancy-surrender-compensation-calculator", "Paid to give up a tenancy (pagdi)? The gain first", "en"),  # round-65 tenancy-surrender-compensation-calculator
              # ---- BEGIN round-76 cgas-unused-balance-tax, reinvestment-clawback-checker
              ("cgas-unused-balance-tax", "Capital Gains Account money left unused? The tax on it", "en"),
              ("reinvestment-clawback-checker", "Selling the new house or bonds early? What comes back", "en")],
              # ---- END round-76 cgas-unused-balance-tax, reinvestment-clawback-checker
        group="invest", also=["money", "family"], order=32,
        who=["home", "landlord", "inv", "farmer", "nri"],
        name="Capital gains exemption calculator",
        blurb="Plan sections 54, 54F, 54EC and 54B: how much to put into a house, bonds or land, and the tax that is left.",
        keywords=["54", "54f", "54ec", "54b", "exemption", "capital gains account", "bonds", "reinvest", "new house",
                  "rec bonds", "pfc", "sale of property", "82", "85", "86"],
        h1="Capital gains exemption calculator",
        lede="Put a long-term gain into a house, bonds or farmland within the time allowed and some or all of it escapes tax. "
             "Say what you sold and when to see the ways open to you, with last dates. Then enter the gain and what you plan to "
             "invest: you see how much is exempt, the tax left, and how much it takes to exempt it all.",
        form=ex_form,
        script="t/prop-exempt.js",
        scripts=["t/cii.js", "t/prop-lib.js"],
        css=CSS,
        example={"gain": "5000000", "asset": "house", "sdate": "2026-08-20", "newhouse": "3000000", "bonds": "0",
                 "salary": "0", "res": "res", "regime": "new"},
        empty="Enter your long-term gain to see how to save the tax on it.",
        assume="For a resident or non-resident individual or HUF with a long-term gain. Investments are taken as made on time. "
               "Each section is worked on its own and the total is held to the gain. Combining 54F with 54EC needs a "
               "chartered accountant’s check. Tax left is the extra tax on your other income, with cess.",
        related=["section-54-new-house", "section-54f-house-from-any-asset", "section-54ec-bonds",
                 "capital-gains-account-scheme", "section-54b-agricultural-land", "rural-agricultural-land",
                 "compulsory-acquisition-of-farmland", "shift-a-factory-out-of-a-city", "factory-land-taken-by-the-government"],
        sections=[
            ("The four ways to save the tax", table(
                ["Section", "You sold", "You put it into", "Time", "Limit"], [
                    ["54 (now 82)", "A residential house", "Another house in India", "Buy 1 year before to 2 years after; build within 3 years",
                     "The gain; only ₹10 crore of the cost counts. Two houses once in life if the gain is ₹2 crore or less"],
                    ["54F (now 86)", "Any long-term asset except a house", "One house in India",
                     "Same as section 54", "Share of the net sale price invested; you may own at most one other house; ₹10 crore of cost counts"],
                    ["54EC (now 85)", "Land or a building", "Bonds of REC, PFC and similar issuers", "6 months from the sale",
                     "₹50 lakh in the year of sale and the next together; locked for 5 years"],
                    ["54B (now 83)", "Farmland you or a parent farmed for 2 years", "More farmland", "2 years", "The gain; keep it 3 years"]])
             + "<p>The 2025 Act renumbered sections 54, 54B, 54EC and 54F as 82, 83, 85 and 86.</p>"),
            ("Section 54 and 54F in more detail", bullets([
                "<b>54: house for house.</b> Only the gain has to be reinvested, not the whole price. The new house can be "
                "bought a year before the sale, up to two years after, or built within three. It must be sold only after three years.",
                "<b>54F: anything for a house.</b> Selling shares, gold, a plot, or a business interest: the whole net sale "
                "price has to go into the house for full relief. Put in half and half the gain is exempt. Buying another house "
                "within two years, or building one within three, brings the gain back.",
                "<b>Unspent money.</b> If you haven’t bought or built by the due date of your return, deposit it in a Capital "
                "Gains Account Scheme account at a bank. Use it within the time, or the unused part is taxed. Bonds can’t use this.",
            ])),
            ("Section 54EC bonds", bullets([
                "Only long-term gains from <b>land or a building</b> qualify, not from shares or gold.",
                "You must buy within <b>6 months of the sale</b>. There is no extension.",
                "The limit is <b>₹50 lakh</b> in the year of the sale and the next together.",
                "The bonds are locked in for <b>5 years</b>. Sell, pledge or borrow against them sooner and the exempt gain is taxed that year.",
                "Interest is taxable each year at your slab rate. Issuers include REC and PFC; check that the issue is "
                "currently notified before buying.",
            ])),
            ("Common mistakes", bullets([
                "Missing the 6 months for bonds: a Capital Gains Account deposit does not extend it.",
                "Putting only the gain, not the net sale price, into a house under 54F.",
                "Claiming 54F while owning two or more other houses.",
                "Selling the new house within three years, or the bonds within five.",
                "Not depositing the unspent money before the return’s due date. Filing late is not the same as paying in time.",
            ])),
            ("Questions", faq([
                ("Does the gain from selling shares qualify?", "Yes, under 54F, if you put the whole net sale price into a house "
                 "and own at most one other. It does not qualify for 54 or 54EC."),
                ("Can I use 54 and 54EC together?", "Yes. Section 54 takes the gain you put into a house and 54EC bonds can "
                 "cover the rest, up to ₹50 lakh."),
                ("What happens if I spend less than I deposited?", "The part you haven’t used by the end of the three years (two for farmland) "
                 "is taxed as a long-term gain in that year."),
                ("Where do I report it?", "In the capital gains schedule of your return, with the dates and amounts of the "
                 "investment, and the account details if you used the Capital Gains Account Scheme."),
                ("When should I see a chartered accountant?", "When you combine sections, when you own more than one house, "
                 "when a house is under construction, or when the gain is large."),
            ])),
        ],
        sources=[S_ACT, S_FA, S_86, S_FB],
        verified=VERIFIED,
    )

    # ------------------------------------------------------------------ gold
    gold_form = (
        ui.fs("The gold",
              sel("kind", "What you held", [
                  ("phys", "Physical gold, coins, bars or jewellery"),
                  ("dig", "Digital gold"),
                  ("etf", "Gold ETF"),
                  ("mf", "Gold mutual fund or fund of funds"),
                  ("sgbm", "Sovereign Gold Bond, held from issue to maturity"),
                  ("sgbr", "Sovereign Gold Bond, redeemed early through the RBI"),
                  ("sgbx", "Sovereign Gold Bond, sold on the stock exchange"),
                  ("sgbb", "Sovereign Gold Bond bought on the exchange, redeemed through the RBI")], pick="phys")
              + date("bdate", "Date you bought it", "For a bond, the issue date if you subscribed to it. For gold you inherited, the previous owner’s date")
              + fld("cost", "What you paid", "The price of the gold, units or bonds", "5,00,000")
              + fld("gst", "GST you paid", "It is part of the cost. 3% on gold; on jewellery’s making charges at its own rate")
              + fld("mkg", "Making charges and other costs", "Making charges, platform fees, brokerage when you bought")
              + chk("inh", "I inherited or was gifted it", "Its cost and date are the previous owner’s")
              + ui.opt("Bought before 1 April 2001", fld("fmv01", "Fair market value on 1 April 2001", "Replaces the cost if higher"), "Optional"))
        + ui.fs("The sale",
                date("sdate", "Date you sold or redeemed it", "")
                + fld("proceeds", "What you got", "The sale price or redemption amount", "8,00,000")
                + fld("scost", "Costs of selling", "Brokerage, exit load or charges")
                + fld("intr", "Interest on the bond this year", "Sovereign Gold Bonds only: 2.5% a year on the issue price")
                # ---- BEGIN round-88 gold-tax-calculator (D48: what a jeweller may pay for old gold; every figure is the visitor's)
                + ui.opt("What will a jeweller pay for old gold?",
                         fld("jgram", "Weight of the gold, grams", "Leave out stones, beads and thread", "24", dec=True)
                         + sel("jcar", "Purity", [(c, c + " carat") for c in ("24", "23", "22", "21", "20", "18", "14")], "Look for the hallmark", pick="22")
                         + fld("jpur", "Purity test result, %", "If the jeweller tested it. Used instead of the carat", "91.6", dec=True)
                         + fld("jrate", "Price of 1 gram of pure gold today", "The 24 carat rate, not the 22 carat one", "10,000")
                         + fld("jded", "Jeweller’s deduction, %", "For melting, wastage or buying back. Ask the jeweller", "5", dec=True),
                         "Physical gold only"))
                # ---- END round-88 gold-tax-calculator
        + _person(ui))
    gold = dict(
        slug="gold-tax-calculator",
        next=[("capital-gains-exemption-calculator", "Save the tax by buying a house (54F)"), ("advance-tax-calculator", "Advance tax on the gain"),
              ("gold-egr-conversion-cost", "Turned gold into an electronic receipt? Cost and date", "en"),  # round-79 gold-egr-conversion-cost
              ("bond-debenture-tax-calculator", "Tax on selling a bond or debenture"),  # round-64 bond-debenture-tax-calculator
              ("personal-asset-sale-checker", "Selling a car, art or household goods? Is it taxed?", "en"),  # round-65 personal-asset-sale-checker
              ("sovereign-gold-bond-exit-route", "Gold bond: redeem with the RBI or sell on the exchange?", "en"),  # round-79 sovereign-gold-bond-exit-route
              ("gold-loan-calculator", "Need cash but want to keep the gold? See a gold loan", "en")],  # round-88 gold-tax-calculator
        group="invest", also=["money"], order=36,
        who=["inv", "home", "senior"],
        name="Gold tax calculator",
        blurb="Tax on selling gold, jewellery, gold ETFs and funds, digital gold and Sovereign Gold Bonds, with the new bond rule.",
        keywords=["gold", "jewellery", "sgb", "sovereign gold bond", "etf", "gold fund", "digital gold", "gold tax",
                  "24 months", "12.5%", "gst", "gold loan", "grandfathering", "old gold", "jeweller", "gold exchange"],
        h1="Gold tax calculator",
        lede="Pick how you hold gold, enter what you paid, when, and what you got. You see whether the gain is long-term or "
             "short-term, the tax, and whether a Sovereign Gold Bond’s gain is tax-free under the rule that changed from "
             "1 April 2026.",
        form=gold_form,
        script="t/prop-gold.js",
        scripts=["t/cii.js", "t/prop-lib.js"],
        css=CSS,
        example={"kind": "phys", "bdate": "2023-01-01", "cost": "2000000", "gst": "60000", "sdate": "2026-08-20",
                 "proceeds": "3000000", "salary": "0", "res": "res", "regime": "new"},
        empty="Enter your gold’s purchase and sale details to see the tax.",
        assume="For an individual or HUF selling between 23 July 2024 and 31 March 2027, holding gold as an investment, not as "
               "stock in a business. Tax is the extra tax the gain adds to your other income, with cess. Long-term gold "
               "has no indexation. Digital gold is treated like physical gold, which is the usual view, not a settled rule.",
        related=["sovereign-gold-bonds-at-maturity", "long-term-holding-periods", "property-bought-before-2001"],
        sections=[
            ("How each kind of gold is taxed", table(
                ["What you hold", "Long-term after", "Long-term rate", "Short-term rate"], [
                    ["Physical gold, jewellery, coins", "24 months", "12.5%", "Your slab rate"],
                    ["Digital gold", "24 months", "12.5%", "Your slab rate"],
                    ["Gold ETF (traded on the exchange)", "12 months", "12.5%", "Your slab rate"],
                    ["Gold mutual fund or fund of funds", "24 months", "12.5%", "Your slab rate"],
                    ["Sovereign Gold Bond sold on the exchange", "12 months", "12.5%", "Your slab rate"]])
             + "<p>Indexation ended for gold on 23 July 2024. Before 1 April 2001? Its value on that date can be your cost.</p>"),
            ("Sovereign Gold Bonds", bullets([
                "<b>Tax-free at maturity.</b> From 2026-27 the gain at maturity is exempt only for an individual who "
                "<b>subscribed at the original issue and held throughout</b> (section 70(1)(x) of the 2025 Act).",
                "<b>Early redemption</b> through the RBI after the fifth year is no longer exempt from 1 April 2026. The gain is "
                "a capital gain, long-term after 12 months.",
                "<b>Bought on the exchange.</b> The gain on selling or at maturity is taxed. Before 1 April 2026 a maturity "
                "redemption was exempt for any individual.",
                "<b>Interest of 2.5%</b> a year on the issue price is taxed at your slab rate, always. ",
                "Cost is the issue or purchase price; the redemption price is the average gold price of the last three days "
                "before maturity.",
            ])),
            ("A worked example", "<p>Ravi bought gold coins on 1 January 2023 for ₹20,00,000 and paid ₹60,000 GST. He sold "
             "them on 20 August 2026 for ₹30,00,000. He has no other income and is in the new regime.</p>"
             + table(["Step", "Amount"], [
                 ["Cost: 20,00,000 + 60,000", "₹20,60,000"],
                 ["Gain: 30,00,000 − 20,60,000", "₹9,40,000"],
                 ["Held 43 months, over 24, so long-term at 12.5%", ""],
                 ["Tax: 12.5% of 9,40,000 less the ₹4,00,000 basic exemption, plus 4% cess", "₹70,200"]])),
            # ---- BEGIN round-88 gold-tax-calculator
            ("What a jeweller may pay for old gold", "<p>A jeweller usually pays for the gold inside the piece, less a deduction. Three things decide it: "
             "the weight without stones, how pure it is, and the day’s price for pure gold.</p>"
             "<p>Say a chain weighs 24 grams and is 22 carat. The pure gold price is ₹10,000 a gram, and the jeweller takes off 5%.</p>"
             + table(["Step", "Amount"], [
                 ["Worth: 24 × 10,000 × 22 ÷ 24", "₹2,20,000"],
                 ["Deduction: 5% of 2,20,000", "₹11,000"],
                 ["The jeweller may pay", "₹2,09,000"]])
             + "<p>These are made-up figures. We have not confirmed any official rate for the deduction, so ask more than one jeweller. Swapping the piece for a new one is also a "
             "sale, so the value credited counts for tax. Taking a large sum in cash can break the law: see the "
             + tool("cash-rules-checker", "cash rules checker") + ".</p>"),
            # ---- END round-88 gold-tax-calculator
            ("Common mistakes", bullets([
                "Treating a gold ETF like physical gold: it turns long-term after 12 months, not 24.",
                "Leaving the GST out of the cost.",
                "Assuming every Sovereign Gold Bond is tax-free: from 2026-27 only for original buyers held to maturity.",
                "Forgetting the 2.5% interest on bonds.",
                "Not reporting the sale of gold held at home: gains on jewellery sold to a jeweller are taxable too.",
            ])),
            ("Questions", faq([
                ("Is the sale of inherited gold taxed?", "Receiving it is not taxed. Selling it is: your cost is the previous "
                 "owner’s and their holding period counts. Without bills you can use the 1 April 2001 value if they held it then, "
                 "or a reasonable valuation."),
                ("Do I pay tax on swapping old jewellery for new?", "Giving old jewellery to a jeweller for new is a sale. The "
                 "value credited is your sale price, and the gain is taxable."),
                ("Can I set off a gold loss?", "A long-term loss only against long-term gains, a short-term loss against any "
                 "capital gain, and either carries forward for 8 years if you file on time."),
                ("Does the ₹1.25 lakh exemption apply?", "No. It is only for listed shares and equity funds."),
                ("When should I see a chartered accountant?", "For gold with no bills, gold bonds with a gift or transfer, or "
                 "large sales."),
            ])),
        ],
        sources=[S_ACT, S_FA, S_FB, S_RBI],
        verified=VERIFIED,
    )
    return [sale, ex, gold]
