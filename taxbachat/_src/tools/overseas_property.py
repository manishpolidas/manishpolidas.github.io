"""Overseas property sale calculator: a resident, or an NRI who has come home, sells a house, flat or plot outside India.
India's gain, the exemption a new house in India or section 85 bonds give, the tax, and the credit for the tax paid
abroad. RNOR and non-resident years are flagged: a gain arising abroad is then not taxed in India unless the money is
received in India. English only.

No tax sums of its own. Its script (static/t/overseas-prop.js) loads the scripts of two other pages and calls them:
  property-capital-gains-calculator   prop-sale.js: the gain, 12.5%, or 20% with indexation for a resident individual
                                      who acquired land or a building before 23 July 2024 (section 197(3))
  capital-gains-exemption-calculator  prop-exempt.js: sections 82, 85 and 86 (old 54, 54EC, 54F)
The credit is the lower of the foreign tax and the Indian tax on the gain (rule 76(7)(a)).

Read in the local Gazette text of the Income-tax Act, 2025 (Gazette of India, 21 August 2025), page numbers the
Gazette's. The Finance Act, 2026 (Gazette 30 March 2026) amends none of sections 5, 6, 82, 85, 86, 159, 160 and 197
(its list of amended sections of the 2025 Act skips all of them):
- 5(1), p.25: a resident's total income includes income which "(c) accrues or arises to such person outside India in
  that year, but when such person is “not ordinarily resident” in India under section 6(13), such income shall be
  included only when it is derived from a business controlled in or a profession set up in India"; 5(1)(a) and 5(2)(a):
  income "received or deemed to be received in India" is included for everyone. 5(2), p.25: a non-resident's total
  income is only what is received in India or accrues or arises in India.
- 197(1)(b), p.221: long-term capital gains "at the rate of 12.5%"; 197(3), pp.221-222: for a resident individual or HUF,
  "a long-term capital asset, being land or building, or both, which was acquired before the 23rd July, 2024", the
  excess over tax at "20%" with indexed cost is ignored. The text does not limit 197(3) to land or buildings in India:
  the page applies it to property abroad and says that is its reading.
- 82(1), pp.126-127: the original asset is "a residential house, the income of which is chargeable under the head
  “Income from house property”" (no place named); the new asset is "one residential house in India".
- 85(1), p.129: original asset "land or building, or both" (no place named); bonds within six months.
- 86(1), p.130: any long-term asset "not being a residential house" into "one residential house in India".
- 159, p.187 (treaty countries) and 160(1), p.189 (no treaty): relief for a resident's income "which accrued or arose
  during that tax year outside India", at "the Indian rate of tax or the rate of tax of the said country, whichever is
  the lower"; 160(3)(c): "Indian rate of tax" is Indian income-tax "by the total income". The page shows the rule 76
  credit for both; the section 160 average-rate working is hedged.
- 6(13), p.26: who is not ordinarily resident.
Income-tax Rules, 2026 (G.S.R. 198(E), 20 March 2026):
- rule 76(1): credit to "an assessee, being a resident"; 76(7)(a): "the lower of the tax payable under the Act on such
  income and the foreign tax paid on such income"; 76(4): against tax, surcharge and cess, not interest, fee or penalty;
  76(10)(a): a statement "in Form No. 44"; 76(12): within twelve months from the end of the tax year, if the return is
  filed under 263(1) or (4); 76(16)(b): verified by an accountant where foreign tax for the year "equals or exceeds"
  ₹1,00,000. Form 44 replaces Form 67 from tax year 2026-27.
- rule 206(1) and Table Sl. No. 6: income in foreign currency is converted at the telegraphic transfer buying rate on
  the "Last day of the month, immediately preceding the month of in which the capital asset in the table is
  transferred". How the cost of a foreign asset is converted is not in that table (rule 52's averages are only for a
  non-resident's Indian shares): hedged on the page.
Not confirmed, hedged: the conversion of the cost; whether money paid straight into an Indian account makes the gain
"received in India" for an RNOR or non-resident; the section 160 average-rate working; Schedule FA in the year of sale;
indexation of a rupee cost for a property abroad."""
from tools.property import S_FA

VERIFIED = "2026-12-26"
SLUG = "overseas-property-sale-calculator"

S_GZ = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): sections 5 and 6(13) (scope of total income, not "
        "ordinarily resident, Gazette pages 25 to 26), sections 82, 85 and 86 (old 54, 54EC and 54F, Gazette pages 126 "
        "to 130), sections 159 and 160 (old 90 and 91, Gazette pages 187 to 189), section 197 (old 112, Gazette pages "
        "221 to 222)",
        "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
S_RULES = ("Income-tax Rules, 2026 (G.S.R. 198(E), 20 March 2026): rule 76 (foreign tax credit, Form No. 44) and rule "
           "206 (rate of exchange)",
           "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")
S_PORTAL = ("Income-tax e-filing portal: income tax returns",
            "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/income-tax-returns")


def tools(ui):
    fld, seg, chk, date = ui.fld, ui.seg, ui.chk, ui.date
    faq, bullets, steps, table, tool = ui.faq, ui.bullets, ui.steps, ui.table, ui.tool

    form = (
        ui.fs("You, in the year of the sale",
              seg("st", "Your residential status that tax year",
                  [("ror", "Resident"), ("rnor", "RNOR"), ("nr", "Non-resident")],
                  "Resident means resident and ordinarily resident. RNOR is resident but not ordinarily resident, "
                  "often your first two or three years back. Not sure? Use the RNOR calculator")
              + seg("inind", "Is the sale money paid straight into India?",
                    [("no", "No, it is paid abroad"), ("yes", "Yes, into an Indian account")],
                    "Matters only for an RNOR or a non-resident")
              + fld("salary", "Salary a year in India", "Gross, before the standard deduction. Blank if none", "30,00,000", p="salary")
              + fld("other", "Other income taxed at slab rates", "Interest, rent after the 30% deduction, business profit")
              + fld("ded", "Deductions, old regime only", "80C, 80D and the like (now sections 123 to 154)")
              + seg("regime", "Regime", [("new", "New"), ("old", "Old")], p="regime")
              + fld("age", "Your age on 31 March", "Matters only in the old regime", "40", p="age"))
        + ui.fs("The property abroad",
                seg("asset", "What it is", [("house", "A house or flat"), ("land", "A plot of land")],
                    "A house can use section 54 (now 82); a plot uses 54F (now 86)")
                + date("pdate", "Date you bought it", "Of the deed abroad")
                + fld("pcost", "What you paid, in rupees", "The price and purchase costs, converted at the rate on the "
                      "day you paid (see below)", "1,20,00,000"))
        + ui.rep("imp", "Improvements",
                 date("impd_{i}", "Date", "When you paid for it")
                 + fld("impa_{i}", "Amount, in rupees", "Extensions and major structural work. Not repairs or painting"),
                 label="Improvement", add="Add an improvement", least=1, most=10,
                 note="Work that added to the property, with bills, converted at the rate on the day you paid.")
        + ui.fs("The sale",
                date("sdate", "Date you sold it", "Of the sale deed abroad")
                + fld("sprice", "Sale price, in rupees", "Converted at SBI’s telegraphic transfer buying rate for the "
                      "last day of the month before the sale (rule 206)", "2,00,00,000")
                + fld("tcost", "Costs of selling, in rupees", "Agent’s fees and legal costs abroad")
                + fld("ftax", "Tax paid abroad on this gain, in rupees", "Capital gains tax charged by the other country. "
                      "Not stamp duty or fees")
                + seg("dtaa", "Does India have a tax treaty with that country?", [("y", "Yes"), ("n", "No")],
                      "Most countries Indians live in have one. It decides whether section 159 or 160 gives the relief"))
        + ui.opt("Saving the tax: a new house in India or bonds",
                 fld("newhouse", "Put into a new house in India", "Including a Capital Gains Account deposit. Bought 1 "
                     "year before to 2 years after the sale, or built within 3")
                 + fld("hout", "Put into a new house outside India", "Does not count for the exemption: shown so you "
                       "can see what it costs")
                 + fld("bonds", "Section 54EC (now 85) bonds", "Within 6 months of the sale")
                 + chk("owned", "You own two or more other houses", "Plots only: section 54F (now 86) is then closed"),
                 "Optional")
    )

    example = {"st": "ror", "inind": "no", "salary": "3000000", "regime": "new", "asset": "house",
               "pdate": "2015-06-10", "pcost": "12000000", "sdate": "2026-08-14", "sprice": "20000000",
               "tcost": "200000", "ftax": "800000", "dtaa": "y"}

    t = dict(
        slug=SLUG,
        group="nri", also=["invest"], order=34,
        who=["nri", "home", "inv"],
        name="Overseas property sale calculator",
        blurb="Sold a house or plot abroad? India’s gain and tax, a new house in India, the credit for foreign tax, "
              "and whether RNOR years are taxed.",
        keywords=["foreign property sale", "house abroad", "sell property abroad", "overseas property capital gains",
                  "returning nri property", "rnor property sale", "foreign tax credit property", "form 44", "form 67",
                  "section 54 foreign", "54 house abroad", "dtaa property", "uk flat sale", "us house sale"],
        h1="Overseas property sale calculator",
        title="Selling property abroad: Indian capital gains tax and foreign tax credit",
        desc="Sold a house or plot outside India? See the Indian gain, the exemption for a new house in India, the tax, "
             "and the credit for tax paid abroad.",
        lede="Sold a house, flat or plot outside India while resident here, or soon after coming home? Enter the "
             "amounts in rupees. You see the gain India taxes, what a new house in India saves, the credit for the "
             "tax you paid abroad, and whether an RNOR or non-resident year keeps the gain out of Indian tax.",
        form=form,
        script="t/overseas-prop.js",
        scripts=["t/cii.js", "t/prop-lib.js", "t/prop-sale.js", "t/prop-exempt.js"],
        layout="stack",
        example=example,
        rbar=True,
        empty="Enter the purchase, the sale and your status to see the Indian tax.",
        out_title="Your sale abroad, in India",
        assume="For an individual who held land or a building abroad as an investment or home, not as stock in a "
               "business, and sold it on or after 23 July 2024 and by 31 March 2027. Amounts are in rupees at the "
               "rates you used. The Indian tax on the gain is the extra tax it adds to your other income, with "
               "surcharge and cess; the credit is the lower of that and the foreign tax. Exemptions are taken as made "
               "on time.",
        related=["dtaa-relief-and-foreign-tax-credit", "rnor-status-on-return", "section-54-new-house",
                 "section-54ec-bonds", "indexation-choice-on-property"],
        next=[("foreign-tax-credit-calculator", "Foreign tax credit on all your foreign income"),
              ("rnor-calculator", "Check whether you are RNOR this year"),
              ("schedule-fa-helper", "Report the property in Schedule FA"),
              ("foreign-income-rupee-converter", "Which exchange rate, and when Form 44 is due"),
              ("capital-gains-exemption-calculator", "Plan the new house or bonds in detail"),
              ("resident-tax-residency-certificate-prep", "Tax office abroad wants proof you are tax resident here?", "en")], # round-78 resident-tax-residency-certificate-prep
        sections=[
            ("How it is worked out", steps([
                ("Is it taxed in India at all?", "A resident and ordinarily resident person is taxed on income from "
                 "everywhere (section 5(1) of the Income-tax Act, 2025). An RNOR is taxed on income that “accrues or "
                 "arises … outside India” only when it comes from a business controlled in or a profession set up in "
                 "India (section 5(1)(c)), so a sale abroad in an RNOR year is outside Indian tax. A non-resident is "
                 "taxed only on income received or arising in India (section 5(2)). Either way, income received in "
                 "India is taxed (sections 5(1)(a) and 5(2)(a))."),
                ("The gain, in rupees", "The sale price less the cost, improvements and selling costs, all in rupees. "
                 "Held more than 24 months, it is long-term. A resident individual who acquired the property before 23 "
                 "July 2024 pays the lower of 12.5% and 20% with indexation (section 197(3), old 112), as on the "
                 + tool("property-capital-gains-calculator", "property capital gains calculator") + "."),
                ("The exemption", "A new house <b>in India</b> can cut the gain: section 82 (old 54) for a house sold, "
                 "section 86 (old 54F) for a plot. Section 85 (old 54EC) bonds also count. A new house abroad does "
                 "not: the Act says “one residential house in India”."),
                ("The credit for the tax abroad", "The credit is the lower of the foreign tax on the gain and the "
                 "Indian tax on it (rule 76(7)(a) of the Income-tax Rules, 2026). Foreign tax above the Indian tax is "
                 "not refunded or carried forward. Claim it with Form 44, which replaces Form 67 from tax year 2026-27 "
                 "(rule 76(10)(a))."),
            ])),
            ("A worked example", "<p>Meera came back from London in 2022 and is resident and ordinarily resident in "
             "tax year 2026-27, on a salary of ₹30 lakh in the new regime. She bought a London flat on 10 June 2015 "
             "for what was then ₹1,20,00,000 and sells it on 14 August 2026 for ₹2,00,00,000, paying ₹2,00,000 in "
             "agent’s and legal fees. The UK charges her ₹8,00,000 of capital gains tax.</p>"
             + table(["Step", "Amount"], [
                 ["Long-term gain without indexation", "₹78,00,000"],
                 ["Cost indexed: ₹1,20,00,000 × 384 ÷ 254", "₹1,81,41,732"],
                 ["Long-term gain with indexation", "₹16,58,268"],
                 ["Indian tax: 20% with indexation, with cess (the lower)", "₹3,44,920"],
                 ["Credit: the lower of ₹8,00,000 and ₹3,44,920", "₹3,44,920"],
                 ["Indian tax left on the sale", "Nil"]])
             + "<p>The other ₹4,55,080 of UK tax is not credited. Her foreign tax is ₹1 lakh or more, so a chartered "
             "accountant must verify her Form 44 (rule 76(16)). Had she been RNOR that year and kept the money in "
             "London, the gain would not be taxed in India at all.</p>"),
            ("Things to know", bullets([
                "<b>Converting to rupees.</b> Rule 206 of the Income-tax Rules, 2026 converts a capital gain at SBI’s "
                "telegraphic transfer buying rate on the last day of the month before the month of the sale (Table "
                "item 6). The rule does not say how the cost is converted: this page takes the rupee amounts you enter, "
                "usually the cost at the rate when you paid. Some advisers instead work the gain out in the foreign "
                "currency and convert it once. The choice can change the gain a lot: see a chartered accountant. The "
                + tool("foreign-income-rupee-converter", "foreign income rupee converter") + " gives the date.",
                "<b>Indexation for a property abroad.</b> Section 197(3) gives the 20% with indexation choice for "
                "“land or building, or both” acquired before 23 July 2024, without saying where it is. This page "
                "applies it to property abroad; that is our reading.",
                "<b>RNOR and non-resident years.</b> A gain arising abroad is not taxed in India in those years. Money "
                "paid straight into an Indian account may count as received in India and be taxed: the Act does not "
                "say how this applies to a sale abroad, so check with a chartered accountant before you choose the "
                "account. Check your status with the " + tool("rnor-calculator", "RNOR calculator") + ".",
                "<b>Treaty or no treaty.</b> With a treaty, relief follows the treaty (section 159, old 90); most "
                "treaties let the country where the property is tax the gain, and India gives credit. With no treaty, "
                "section 160 (old 91) gives relief at India’s average rate on your whole income or the other country’s "
                "rate, whichever is lower. This page shows the rule 76 credit for both; with no treaty the section 160 "
                "figure can be lower.",
                "<b>Form 44.</b> File it within twelve months from the end of the tax year, with the return filed on "
                "time or late (rule 76(12)), with proof of the foreign tax. A chartered accountant must verify it if "
                "your foreign tax for the year is ₹1 lakh or more (rule 76(16)). For tax year 2025-26 and earlier the "
                "form is Form 67.",
                "<b>Schedule FA.</b> A resident and ordinarily resident person reports foreign property held at any "
                "time in the calendar year, so the year you sell it is likely still in the schedule: see the "
                + tool("schedule-fa-helper", "Schedule FA helper") + ".",
            ])),
            ("Questions", faq([
                ("I sold my flat abroad the year after I came back. Do I pay tax in India?", "Not if you were RNOR "
                 "that year and the gain arose abroad (section 5(1)(c)), unless the money was received in India. If "
                 "you were resident and ordinarily resident, yes, with credit for the tax paid abroad."),
                ("Can I buy a new house abroad and claim section 54?", "No. Section 82 (old 54) and section 86 (old "
                 "54F) need “one residential house in India”. Section 85 (old 54EC) bonds are another way."),
                ("The other country charged more tax than India. Do I get the extra back?", "No. The credit stops at "
                 "the Indian tax on the gain (rule 76(7)(a)); the rest is not refunded or carried forward."),
                ("If I buy a house in India, do I lose the foreign tax credit?", "The exemption cuts the Indian tax, and "
                 "the credit can never be more than the Indian tax. Where the foreign tax already covers the Indian tax, "
                 "a new house saves you nothing in India: the calculator shows this."),
                ("When should I see a chartered accountant?", "A large gap between the two ways of converting to "
                 "rupees, an RNOR or non-resident year with money brought into India, a country with no treaty, a "
                 "property inherited abroad, or foreign tax still in dispute."),
            ])),
        ],
        sources=[S_GZ, S_FA, S_RULES, S_PORTAL],
        verified=VERIFIED,
    )
    return [t]
