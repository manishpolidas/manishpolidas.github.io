"""Two tools: what a business can deduct (actual books) and treaty (DTAA) rates for foreign income.
Scripts: static/t/bd-expense.js and static/t/bd-dtaa.js. See _src/TOOLS.md."""

VERIFIED = "2026-12-10"

ACT = ("Income-tax Act, 2025 as published in the Gazette: sections 32, 33, 34, 35, 36, 37, 159 and 393 (e-Gazette)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026: Rule 25 and Appendix I (depreciation rates), Rule 75 (Form 41) (Income Tax Department)",
         "https://www.incometaxindia.gov.in/documents/d/guest/en-notified-it-rules-2026-20-03-2026-pdf")
FA26 = ("Finance Act, 2026, First Schedule: rates in force for non-residents (e-Gazette, 31 March 2026)",
        "https://egazette.gov.in/")
TREATY = ("Countrywise withholding tax rates: Income-tax Act and tax treaties, as amended by the Finance Act, 2026 "
          "(TaxGuru, 30 June 2026)",
          "https://taxguru.in/income-tax/countrywise-withholding-tax-rates-act-vis-vis-tax-treaties-dtaa.html")
ITD_TREATY = ("Income Tax Department: Tax Rates - DTAA v. Income-tax Act",
              "https://www.incometaxindia.gov.in/w/tax-rates-dtaa-v.-income-tax-act")

# Country table. Each cell: r = the general rate for the income; "up" means the treaty says "at most" (two rates
# depending on the kind of royalty or service); lo = the lower rate and why = when it applies. r None = not
# confirmed, so the page says "check the treaty".
COUNTRIES = {
    "US": dict(name="United States", src="India-US treaty, as tabulated by TaxGuru (2026)", cells=dict(
        div=dict(r=25, lo=15, why="15% if the recipient is a company holding at least 10% of the voting stock; 25% otherwise"),
        int=dict(r=15, lo=10, why="10% if the interest is paid to a bank or similar financial institution; 15% otherwise"),
        roy=dict(r=15, up=1, lo=10, why="10% or 15% depending on the kind of royalty; check the article"),
        fts=dict(r=15, up=1, lo=10, why="10% or 15% depending on the kind of service; check the article"))),
    "GB": dict(name="United Kingdom", src="India-UK treaty, as tabulated by TaxGuru (2026)", cells=dict(
        div=dict(r=None, why="the table gives 10% or 15% with conditions that need the treaty text"),
        int=dict(r=15, lo=10, why="10% if the interest is paid to a bank; 15% otherwise"),
        roy=dict(r=15, up=1, lo=10, why="10% or 15% depending on the kind of royalty; check the article"),
        fts=dict(r=15, up=1, lo=10, why="10% or 15% depending on the kind of service; check the article"))),
    "AE": dict(name="United Arab Emirates", src="India-UAE treaty, as tabulated by TaxGuru (2026)", cells=dict(
        div=dict(r=10),
        int=dict(r=12.5, lo=5, why="5% if the interest is paid to a bank or similar financial institution; 12.5% otherwise"),
        roy=dict(r=10),
        fts=dict(r=None, why="the treaty has no separate rate for technical fees, so check it"))),
    "SG": dict(name="Singapore", src="India-Singapore treaty, as tabulated by TaxGuru (2026)", cells=dict(
        div=dict(r=15, lo=10, why="10% if the recipient is a company holding at least 25% of the shares; 15% otherwise"),
        int=dict(r=15, lo=10, why="10% if the interest is paid to a bank or similar institution; 15% otherwise"),
        roy=dict(r=10),
        fts=dict(r=10))),
    "CA": dict(name="Canada", src="India-Canada treaty, as tabulated by TaxGuru (2026)", cells=dict(
        div=dict(r=25, lo=15, why="15% if the recipient is a company controlling at least 10% of the voting power; 25% otherwise"),
        int=dict(r=15),
        roy=dict(r=None, why="the treaty rate runs from 10% to 20% by kind of royalty"),
        fts=dict(r=None, why="the treaty rate runs from 10% to 20% by kind of service"))),
    "AU": dict(name="Australia", src="India-Australia treaty, as tabulated by TaxGuru (2026)", cells=dict(
        div=dict(r=15),
        int=dict(r=15),
        roy=dict(r=15, up=1, lo=10, why="10% or 15% depending on the kind of royalty; check the article"),
        fts=dict(r=None, why="the treaty has no separate rate for technical fees, so check it"))),
    "DE": dict(name="Germany", src="India-Germany treaty, as tabulated by TaxGuru (2026)", cells=dict(
        div=dict(r=10), int=dict(r=10), roy=dict(r=10), fts=dict(r=10))),
}

# Income types: domestic rate for a non-resident individual before surcharge and cess (Finance Act, 2026,
# First Schedule; TDS under section 393(2) of the 2025 Act).
TYPES = {
    "int": dict(name="Interest on NRO or other Indian deposits", dom=30, tr="int",
                dnote="Taxed at 30% at source on the whole amount, and at slab rates in your return, so a refund is "
                      "possible when your Indian income is low. Interest on NRE and FCNR accounts is not taxed in India for an NRI."),
    "loan": dict(name="Interest on a foreign-currency loan", dom=20, tr="int",
                 dnote="20%, unless the loan is one of those approved for 5%, 4% or 9%."),
    "div": dict(name="Dividends", dom=20, tr="div",
                dnote="20% at source. Surcharge on dividends is capped at 15%."),
    "roy": dict(name="Royalty", dom=20, tr="roy",
                dnote="20% on royalty under an agreement with an Indian concern."),
    "fts": dict(name="Fees for technical services", dom=20, tr="fts",
                dnote="20% on fees for technical services under an agreement with an Indian concern."),
    "cg": dict(name="Capital gains on listed shares", dom=None, tr=None,
               dnote="Short-term 20%; long-term 12.5% on gains above ₹1.25 lakh in a year (listed shares and equity funds)."),
    "sal": dict(name="Salary", dom=None, tr=None,
                dnote="Taxed at slab rates, with no rebate for a non-resident."),
    "pen": dict(name="Pension", dom=None, tr=None,
                dnote="Taxed at slab rates in India when it arises in India."),
}


def tools(ui):
    fld, seg, sel, chk, fs, opt = ui.fld, ui.seg, ui.sel, ui.chk, ui.fs, ui.opt
    tool = ui.tool

    # ------------------------------------------------------------------ business expenses
    cats = [("rent", "Rent of office or shop"), ("staff", "Staff salaries and wages"),
            ("net", "Internet and phone"), ("travel", "Travel and meals with clients"),
            ("soft", "Software and subscriptions"), ("prof", "Professional fees (CA, lawyer, contractors)"),
            ("home", "Home office (share of rent, power, upkeep)"), ("int", "Interest on business loans"),
            ("oth", "Other business costs"),
            ("cap", "Equipment, computer or furniture bought (capital)"),
            ("pen", "Fines, penalties, tax paid, personal spending")]
    e_row = (
        sel("cat_{i}", "What it is", cats)
        + fld("amt_{i}", "Amount paid in the year", "Leave out GST you claim back as input tax credit", "1,00,000")
        + fld("pers_{i}", "Personal share, %", "The part you use for yourself, for example 30 for a phone", "0", dec=True)
        + fld("cash_{i}", "Paid in cash above ₹10,000 a day to one person", "The part of the amount paid that way; "
              "the limit is ₹35,000 for hiring goods vehicles")
        + chk("tds_{i}", "TDS was due on it and not deducted or not deposited by the due date")
        + chk("msme_{i}", "Owed to a micro or small supplier and unpaid past 45 days (or the agreed days) on 31 March")
    )
    a_row = (
        sel("at_{i}", "Kind of asset", [("comp", "Computer, laptop, software (40%)"),
                                         ("furn", "Furniture and fittings (10%)"),
                                         ("car", "Car, or machinery and plant (15%)"),
                                         ("hire", "Bus, lorry or taxi run on hire (30%)")])
        + fld("open_{i}", "Value brought forward", "Written-down value of this kind of asset at 1 April 2026")
        + fld("add_{i}", "Bought and used this year", "Cost of what you bought in 2026-27")
        + chk("half_{i}", "What I bought was used for less than 180 days this year")
        + fld("ap_{i}", "Personal use, %", "A car used partly for yourself gets only the business part", "0", dec=True)
    )
    exp_form = (
        fs("Your work",
           seg("kind", "What you do", [("prof", "Profession"), ("biz", "Business")],
               "Profession: doctor, lawyer, consultant, designer, developer and the like")
           + fld("rec", "Receipts for 2026-27", "Fees or sales, without GST", "30,00,000")
           + fld("cash", "Of which received in cash", "Used for the presumptive comparison", "0"))
        + ui.rep("exp", "Your expenses", e_row, label="Expense", add="Add an expense", least=1, most=40,
                 note="One row for each kind of cost. Split a cost into two rows if only part of it has a problem.")
        + ui.rep("ast", "Assets you depreciate", a_row, label="Asset group", add="Add an asset group", least=1, most=8,
                 note="Depreciation is a percentage of the group’s written-down value. Leave the amounts at 0 if you "
                      "have none.")
        + opt("Your other income and deductions",
              fld("sal", "Salary", "Gross salary for the year", p="salary")
              + fld("oth", "Other income", "Interest, rent after its 30% deduction and the rest")
              + fld("ded", "Deductions, old regime only", "80C, 80D and the rest (now sections 123 to 154)")
              + fld("age", "Your age on 31 March 2027", "Over 60 or 80 changes the old regime only", "30", p="age"))
    )
    rate_tbl = ui.table(["Asset", "Depreciation on written-down value", "In the first year if used under 180 days"],
                        [["Computers and software", "40%", "20%"], ["Furniture and fittings", "10%", "5%"],
                         ["Cars, and machinery and plant in general", "15%", "7.5%"],
                         ["Buses, lorries and taxis run on hire", "30%", "15%"]])
    expense = dict(
        slug="business-expense-calculator", group="business", order=45, who=["biz"],
        name="Business expense calculator",
        blurb="Add up expenses and depreciation, see what is not allowed, your taxable profit, the tax in both regimes and how it compares with presumptive tax.",
        desc="Business expense calculator: add up expenses and depreciation, see what is disallowed, your taxable "
             "profit, the tax in both regimes and against presumptive tax.",
        keywords=["business expenses", "disallowed", "depreciation", "profit and loss", "books", "cash payment", "40a(3)",
                  "36(4)", "freelancer", "professional", "home office", "tds disallowance", "180 days"],
        h1="Business expense calculator",
        lede="For a freelancer, professional or small business that keeps books: list your receipts and costs to see "
             "which expenses the law allows, which it cuts or refuses, your taxable profit and your tax, and whether "
             "presumptive tax would have cost less.",
        form=exp_form, script="t/bd-expense.js",
        css=".bd-flag{margin:6px 0;padding:0;list-style:none}.bd-flag li{padding:7px 0;border-bottom:1px solid var(--hair);font-size:14.5px}",
        example={"kind": "prof", "rec": "3000000", "cat_1": "rent", "amt_1": "360000", "cat_2": "net", "amt_2": "60000",
                 "pers_2": "25", "cat_3": "prof", "amt_3": "100000", "tds_3": "on", "at_1": "comp", "add_1": "100000",
                 "half_1": "on"},
        related=["business-expenses", "depreciation-and-the-180-day-rule", "pay-msme-suppliers-within-45-days",
                 "presumptive-tax-for-professionals", "additional-depreciation-on-new-machinery", "write-off-bad-debts",
                 "pay-taxes-bonus-and-loan-interest-before-filing", "in-house-scientific-research",
                 "business-donations-for-research", "preliminary-expenses-over-five-years", "biodegradable-waste-business",
                 "tea-coffee-and-rubber-development-account"],
        assume="Assumes you are a resident individual, the costs are for the business, and each kind of asset is entered once. "
               "Depreciation is the group’s rate on its written-down value; sales of assets, additional depreciation "
               "and brought-forward losses are left out. A business loss is set against other income but not salary.",
        sections=[
            ("How it works", ui.steps([
                ("Start with receipts", "Fees or sales for the year, without GST."),
                ("Take off what the law allows", "Spending laid out wholly and exclusively for the business, other than "
                 "capital or personal spending, is deductible (section 34 of the Income-tax Act, 2025, old section 37). "
                 "Interest on money borrowed for the business is deductible too (section 32(b))."),
                ("Cut the parts that are not allowed", "The personal share, cash payments above the limit, 30% of a payment "
                 "where TDS was missed, and bills to micro and small suppliers unpaid past their time are removed."),
                ("Add depreciation", "Capital items are not expenses; they come back as depreciation under section 33."),
                ("Tax the profit", "The profit goes through the same slabs as everything else, in both regimes."),
            ])),
            ("What is not allowed, and why", ui.bullets([
                "<b>Personal spending</b> and anything not wholly and exclusively for the business (section 34(1)). "
                "Enter the personal share of a phone or home office in the personal share box.",
                "<b>Cash above ₹10,000</b> paid in a day to one person, not by bank or online (section 36(4); old 40A(3)). "
                "The limit is ₹35,000 for hiring or leasing goods vehicles (section 36(6)).",
                "<b>TDS not deducted or not deposited</b> on a payment to a resident: 30% of it is disallowed until the "
                "TDS is paid (section 35(b)(i); old 40(a)(ia)).",
                "<b>Micro and small suppliers</b> unpaid past 45 days (or the agreed days) on 31 March: deductible only in "
                f"the year you pay (section 37(2)(g); old 43B(h)). See the {tool('msme-payment-tracker', 'MSME payment tracker')}.",
                "<b>Capital items</b>: a computer or furniture is not an expense; claim depreciation instead.",
                "<b>Fines and penalties</b> for breaking a law (section 34(2)(a)), and income tax paid (section 35(a)).",
            ])),
            ("Depreciation rates for 2026-27", "<p>Rates are on the written-down value of the group, from Appendix I of the "
             "Income-tax Rules, 2026. An asset bought in the year and used for fewer than 180 days gets half the rate "
             "(section 33(4)).</p>" + rate_tbl),
            ("A worked example", "<p>A designer receives ₹30,00,000. Rent is ₹3,60,000, internet ₹60,000 (25% personal) and "
             "fees ₹1,00,000 with no TDS deducted. A ₹1,00,000 laptop was bought in November and used for 140 days.</p>"
             + ui.bullets(["Internet: ₹60,000 less ₹15,000 personal = ₹45,000.",
                           "Fees: 30% of ₹1,00,000 = ₹30,000 disallowed, ₹70,000 allowed.",
                           "Depreciation: 40% × ₹1,00,000 × half = ₹20,000.",
                           "Profit: 30,00,000 less 3,60,000, 45,000, 70,000 and 20,000 = ₹24,05,000."])),
            ("Compared with presumptive tax", "<p>Presumptive tax assumes a profit of 50% of receipts for a profession "
             "(receipts up to ₹50 lakh, or ₹75 lakh when cash is 5% or less), and 6% or 8% for a business, with no expense "
             f"claims and no books. See the {tool('presumptive-tax-calculator', 'presumptive tax calculator')} and the "
             f"{tool('freelancer-tax-calculator', 'freelancer tax calculator')}. Presumptive tax suits low costs; books suit "
             f"high ones. Above the audit limits, see the {tool('tax-audit-checker', 'tax audit checker')}.</p>"),
            ("Common mistakes", ui.bullets([
                "Claiming the whole phone, laptop or home rent without a personal share.",
                "Paying a contractor or landlord in cash above the limit.",
                "Forgetting TDS on rent, contractors and professional fees when the payment crosses the threshold.",
                "Claiming a laptop as an expense instead of depreciation.",
                "Buying late in the year and expecting the full rate; under 180 days is half.",
            ])),
            ("Questions", ui.faq([
                ("Does the regime change what I can deduct from business?", "No. Business expenses and depreciation are "
                 "deducted the same way in both regimes; only deductions like 80C change."),
                ("Can I claim a home office?", "Only the share used wholly and exclusively for the business, with proof. "
                 "Enter it with a personal share."),
                ("Which is better, books or presumptive tax?", "Compare the two profits in the result. Books also let a "
                 "loss be carried forward; presumptive tax does not."),
            ])),
        ],
        next=[("business-capex-tax-calculator", "Tax saved on new machinery or capital spending"),
              ("presumptive-tax-calculator", "Compare presumptive tax"),
              ("advance-tax-calculator", "Work out your advance tax"),
              ("unpaid-dues-deduction-checker", "Unpaid taxes, PF, bonus or bank interest? Which count this year", "en"),  # round-65 unpaid-dues-deduction-checker
              ("tds-not-deducted-expense-disallowance", "Missed TDS on a cost? What is disallowed and when it comes back", "en"),  # round-79 tds-not-deducted-expense-disallowance
              ("preliminary-expenses-writeoff-calculator", "Preliminary expenses: write off set-up costs over five years", "en")],  # round-65 preliminary-expenses-writeoff-calculator
        sources=[ACT, RULES], verified=VERIFIED,
    )

    # ---------------------------------------------------------------------------------- DTAA
    ctry = [(k, v["name"]) for k, v in COUNTRIES.items()]
    types = [(k, v["name"]) for k, v in TYPES.items()]
    form = (
        fs("The income",
           seg("st", "Where you live for tax", [("nr", "Non-resident"), ("res", "Resident of India")], p="res",
               small="Non-resident: income from India, country is where you live. Resident: income from abroad, "
                     "country is where it comes from")
           + sel("ctry", "Country", ctry)
           + sel("type", "Kind of income", types)
           + fld("amt", "Amount in rupees", "The gross amount before tax", "1,00,000"))
        + opt("If you live in India and tax was already withheld abroad",
              fld("wh", "Tax withheld abroad, in rupees", "From the foreign payer’s statement")
              + fld("irate", "Your tax rate in India on this income, %", "Your top slab rate with cess, for example 31.2",
                    "", dec=True))
    )

    def cell(c, t):
        x = c["cells"][t]
        return "check the treaty" if x["r"] is None else ("up to " if x.get("up") else "") + f'{x["r"]:g}%'

    rates_tbl = ui.table(["Country", "Dividends", "Interest", "Royalty", "Technical fees"],
                         [[c["name"]] + [cell(c, t) for t in ("div", "int", "roy", "fts")] for c in COUNTRIES.values()])
    dtaa = dict(
        slug="dtaa-benefit-checker", group="nri", also=["invest"], order=35, who=["nri", "inv"],
        name="DTAA benefit checker",
        blurb="India’s rate against the treaty rate for interest, dividends, royalty and fees in seven countries, and the papers to claim the lower one.",
        keywords=["dtaa", "tax treaty", "double taxation", "form 41", "form 10f", "tax residency certificate", "trc",
                  "withholding", "159", "nri", "us", "uk", "uae", "singapore", "canada", "australia", "germany"],
        h1="DTAA benefit checker",
        lede="Choose the country and the kind of income to see India’s own rate, the treaty rate, the lower one you can "
             "claim, what it saves, and the papers you need. Residents of India see how the credit for foreign tax works.",
        form=form, script="t/bd-dtaa.js", layout="stack",
        data=dict(countries=COUNTRIES, types=TYPES),
        css=".bd-need{margin:8px 0;padding:0;list-style:none}.bd-need li{padding:7px 0;border-bottom:1px solid var(--hair);font-size:14.5px}",
        example={"st": "nr", "ctry": "SG", "type": "roy", "amt": "500000"},
        empty="Enter an amount to see the domestic rate, the treaty rate and the saving.",
        assume="Rates are before surcharge and cess, for the general case. A lower rate for companies, banks or large "
               "shareholdings is shown in the notes. Treaty rates are only as good as the treaty text: check it before relying on a row.",
        next=[("nri-treaty-paper-pack", "Payer wants treaty papers? Check what is missing", "en")],  # round-78 nri-treaty-paper-pack
        related=["dtaa-relief-and-foreign-tax-credit", "nre-and-fcnr-interest", "foreign-tax-credit-on-rsus"],
        sections=[
            ("How a treaty lowers your tax", ui.steps([
                ("You pay the lower of the two", "India’s domestic rate or the treaty rate, whichever is lower "
                 "(section 159 of the Income-tax Act, 2025, old section 90). A treaty never raises tax."),
                ("Prove who you are", "Give the payer a tax residency certificate from the country you live in, and Form 41, "
                 "the declaration known as Form 10F before 2026 (Rule 75 of the Income-tax Rules, 2026)."),
                ("Add the declarations payers ask for", "Payers usually also want a statement that you have no permanent "
                 "establishment (PE) in India. Ask the payer what it needs."),
                ("Tax is deducted at the treaty rate", "Section 393(2) of the 2025 Act lets the payer deduct at the lower "
                 "treaty rate when the certificate is given. Without it, expect the full domestic rate and claim the rest "
                 "back in your return."),
            ])),
            ("Rates in this tool", rates_tbl + "<p>Domestic rates before surcharge and cess: dividends 20%, interest 20% on "
             "foreign-currency loans and 30% on bank deposits, royalty 20% and fees for technical services 20%. Rates are "
             "from a TaxGuru table of the Income Tax Department’s comparison; where it gave two rates with conditions "
             "the tool uses the higher and shows the lower in its notes.</p>"),
            ("Capital gains, salary and pensions", ui.bullets([
                "<b>Capital gains on shares:</b> India’s rates are 20% (short-term) and 12.5% above ₹1.25 lakh "
                "(long-term). Whether a treaty takes this tax away depends on the country and the date you bought the "
                "shares. This tool does not give a treaty rate; check the capital gains article.",
                "<b>Salary:</b> treaties generally tax it where the work is done, with a short-stay exemption in some. "
                "Check the article on dependent services.",
                "<b>Pensions:</b> treaties differ on whether the country of residence or the paying country taxes them. Check.",
            ])),
            ("If you live in India", ui.bullets([
                "India taxes your income from everywhere if you are resident and ordinarily resident. The foreign tax is "
                "credited against Indian tax, up to the Indian tax on the same income (sections 159 and 160).",
                "The credit counts only the tax the treaty lets the other country charge. Tax withheld above that is "
                "claimed back from that country.",
                f"File the foreign tax credit form on the e-filing portal: Form 67 for tax year 2025-26 and earlier; Form 44 replaces it from tax year 2026-27, rule 76. See the {tool('foreign-tax-credit-calculator', 'foreign tax credit calculator')}.",
                f"Your status decides all this: {tool('residential-status-calculator', 'residential status calculator')}; "
                f"for NRE and NRO accounts, {tool('nre-nro-calculator', 'NRE and NRO calculator')}.",
            ])),
            ("Questions", ui.faq([
                ("Is Form 10F now Form 41?", "Yes, for most income. Rule 75 of the Income-tax Rules, 2026 asks for Form 41 to claim treaty relief. Since 4 December 2026, Form 41A is reported to apply to gains on investments made before 1 April 2017."),
                ("What if the treaty rate is higher than India’s?", "Then India’s lower domestic rate applies. A treaty only reduces."),
                ("Do I need a certificate every year?", "Payers usually ask for a fresh tax residency certificate for each "
                 "tax year. Check with the payer."),
                ("Is the rate shown the one withheld?", "Usually. Payers often deduct at the treaty rate without adding "
                 "surcharge and cess, but confirm with the payer."),
            ])),
        ],
        sources=[TREATY, ITD_TREATY, FA26, ACT, RULES], verified=VERIFIED,
    )
    return [expense, dtaa]
