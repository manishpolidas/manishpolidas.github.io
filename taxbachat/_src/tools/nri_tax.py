"""Cross-border tax (group "nri"): foreign tax credit, Schedule FA, TDS when an NRI sells property, and sending
money abroad from NRO. The sums are in static/t/nrt-*.js. nrt-core.js holds shared helpers, and every page here
loads all four scripts so tests/nri_tax.json can reach each calculator as TB.calc[slug] from one page; each script
wires the form only on its own page."""

CHECKED = "2026-12-09"
R26 = "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf"
AMD5 = "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-09/Notification-no-121-2026.pdf"
FB26 = "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/Finance_Bill.pdf"
ITR26 = "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-04/Notification_No_47_2026.pdf"
FAST = "https://www.incometax.gov.in/iec/foportal/newdownloads/form1/of%20fast-ds-faq"
RBI = "https://rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=10197"
F141E = ("https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/"
         "form%20141%20schedule%20e%20challan-cum-statement%20of%20deduction%20of%20tax%20under%20section%20393-%20um")
ALL = ("t/nrt-core.js", "t/nrt-ftc.js", "t/nrt-fa.js", "t/nrt-tds.js", "t/nrt-rep.js")

CSS = (
    ".nrt-g .reprow{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:0 16px;align-items:end}"
    ".nrt-g .reprow .repn{grid-column:1/-1}"
    ".nrt-g .reprow .fld.sg{grid-column:1/-1}"
    "@media (max-width:560px){.nrt-g .reprow{grid-template-columns:minmax(0,1fr)}}"
    ".nrt-sub{margin:18px 0 0;font-size:15px;font-weight:600}"
    ".nrt-list{margin:10px 0 0;padding-left:20px;font-size:14.5px}.nrt-list li{margin:4px 0}"
)


def _scripts(own):
    return tuple(s for s in ALL if s != own)


def tools(ui):
    fld, seg, sel, chk, E = ui.fld, ui.seg, ui.sel, ui.chk, ui.E
    return [_ftc(ui, fld, seg, sel, chk), _fa(ui, fld, seg, sel, chk), _tds(ui, fld, seg, sel, chk),
            _rep(ui, fld, seg, sel, chk)]


# ---------------------------------------------------------------- foreign tax credit

def _ftc(ui, fld, seg, sel, chk):
    kinds = [("div", "Dividends"), ("int", "Interest"), ("sal", "Salary for work abroad"),
             ("rent", "Rent, after 30% deduction"), ("ret", "Pension or retirement withdrawal"),
             ("stcg", "Short-term gain"), ("ltcg", "Long-term gain (12.5%)"), ("oth", "Other income")]
    row = (fld("ctry_{i}", "Country", "", "United States", kind="text")
           + sel("kind_{i}", "Kind of income", kinds)
           + fld("amt_{i}", "Income, in rupees", "As taxed in India this year")
           + fld("ftax_{i}", "Tax paid abroad on it, in rupees", "Withheld or paid there")
           + seg("dtaa_{i}", "Does India have a tax treaty with this country?", [("y", "Yes"), ("n", "No")])
           + fld("cap_{i}", "Most tax the treaty lets that country take, %",
                 "Optional. From the treaty’s article for this income; leave blank if you don’t know", "", dec=True))
    form = (
        ui.fs("You", seg("st", "Your residential status this year",
                         [("ror", "Resident"), ("rnor", "RNOR"), ("nr", "NRI")],
                         "RNOR is resident but not ordinarily resident, usually your first two or three years back. NRI means non-resident")
              + seg("regime", "Regime", [("new", "New"), ("old", "Old")], p="regime")
              + fld("age", "Your age on 31 March 2027", "", "35", p="age"))
        + ui.fs("Your income in India this year",
                fld("sal", "Salary from India, a year", "Before the standard deduction", "0", p="salary")
                + fld("oth", "Other Indian income at slab rates", "Interest, rent after the 30% deduction, business profit")
                + fld("ded", "Deductions, old regime only", "80C, 80D and the rest (now sections 123 to 154)"))
        + '<div class="nrt-g">' + ui.rep("src", "Income from abroad", row, label="Income", add="Add another income",
                                          most=20, note="One row for each kind of income from each country. Convert "
                                          "at SBI’s telegraphic transfer buying rate (see below).") + "</div>"
        + ui.opt("Foreign retirement account: 401(k), IRA, UK or Canadian pension",
                 fld("ra", "Growth inside it this year, in rupees",
                     "Interest, dividends and gains it earned, not money you took out")
                 + sel("rac", "Where the account is", [("us", "United States"), ("uk", "United Kingdom"),
                                                     ("ca", "Canada"), ("other", "Another country")])
                 + chk("rao", "You’ve chosen to be taxed only when you withdraw (Form 40, old Form 10-EE)"))
    )
    example_tbl = ui.table(
        ["Step", "Amount"],
        [["Salary after the ₹75,000 standard deduction", "₹29,25,000"], ["US dividends", "₹2,00,000"],
         ["Total income", "₹31,25,000"], ["Tax in the new regime, with 4% cess", "₹5,38,200"],
         ["Average rate: ₹5,38,200 ÷ ₹31,25,000", "17.22%"],
         ["Indian tax on the dividends: ₹2,00,000 × 17.22%", "₹34,445"],
         ["Credit: the lower of ₹50,000 and ₹34,445", "₹34,445"], ["Tax Priya pays in India", "₹5,03,755"]])
    return dict(
        slug="foreign-tax-credit-calculator",
        next=[("schedule-fa-helper", "Fill Schedule FA"), ("foreign-shares-tax-calculator", "Tax on foreign shares"),
              ("foreign-income-rupee-converter", "Convert foreign income to rupees"),  # round-64 foreign-income-rupee-converter
              ("overseas-property-sale-calculator", "Sold a house abroad? Gain, tax and credit", "en")],  # round-65 overseas-property-sale-calculator
        group="nri", also=["invest"], order=30, who=["nri", "esop", "inv"],
        name="Foreign tax credit calculator",
        blurb="Credit for tax paid abroad on salary, dividends and interest, income by income and country by country, "
              "with Form 44 (Form 67 for 2025-26 and earlier).",
        desc="Foreign tax credit calculator: tax paid abroad on salary, dividends and interest, income by income and "
             "country by country, with Form 44 (Form 67 up to 2025-26).",
        keywords=["form 67", "form 44", "ftc", "dtaa", "section 90", "section 91", "159", "160", "rule 128", "rule 76",
                  "89a", "401k", "ira", "rsu dividends", "us dividends", "double taxation", "schedule fsi"],
        h1="Foreign tax credit calculator",
        lede="Paid tax abroad on income India also taxes? Add each foreign income and the tax on it to see the credit "
             "you can claim, worked out income by income and country by country, and what you pay in India after it.",
        form=form,
        script="t/nrt-ftc.js", scripts=_scripts("t/nrt-ftc.js"),
        layout="stack", css=CSS,
        example={"sal": "3000000", "ctry_1": "United States", "kind_1": "div", "amt_1": "200000", "ftax_1": "50000"},
        empty="Add your foreign income and the tax paid on it to see your credit.",
        assume="Assumes amounts are already in rupees and the foreign tax is final, not disputed. The Indian tax on "
               "each income is your average rate on income at slab rates (12.5% plus surcharge and cess on long-term "
               "gains); a chartered accountant may apportion it differently, for example where a deduction belongs "
               "to one income.",
        related=["dtaa-relief-and-foreign-tax-credit", "foreign-tax-credit-on-rsus", "foreign-retirement-accounts-89a",
                 "rnor-status-on-return"],
        sections=[
            ("How the credit works", ui.steps([
                ("Find what India taxes", "If you’re resident and ordinarily resident, India taxes your income from "
                 "everywhere: salary for work abroad, dividends on a foreign employer’s shares, interest on a bank "
                 "account abroad."),
                ("Work out the Indian tax on each foreign income", "Divide your tax for the year, surcharge and cess "
                 "included, by your income taxed at slab rates. That average rate times the foreign income is the "
                 "Indian tax on it. Long-term gains taxed at 12.5% use that rate instead."),
                ("Take the lower figure, income by income", "For each kind of income from each country, the credit is "
                 "the lower of the foreign tax and the Indian tax on that income (Rule 76(7) of the Income-tax Rules, "
                 "2026, which replaced Rule 128). Foreign tax above what the treaty allows doesn’t count."),
                ("Add up, and file the form", "The credits come off your tax, surcharge and cess. File the foreign tax "
                 "credit form (Form 67 for 2025-26 and earlier; see below for 2026-27) on the e-filing portal with "
                 "proof of the foreign tax."),
            ])),
            ("A worked example", "<p>Priya works in Bengaluru on a salary of ₹30 lakh. Her US employer’s shares paid "
             "her ₹2,00,000 of dividends this year, and the US withheld 25%, ₹50,000. In the new regime:</p>"
             + example_tbl + "<p>The other ₹15,555 of US tax isn’t credited. India doesn’t refund foreign tax above "
             "the Indian tax on the same income or carry it forward.</p>"),
            ("The form that makes the credit count", ui.bullets([
                "Form 67 is the form for tax year 2025-26 and earlier. From tax year 2026-27 it is Form 44, under Rule "
                "76(10)(a) of the Income-tax Rules, 2026. The points below are from Rule 76.",
                "<b>Deadline:</b> within 12 months of the end of the tax year, so by 31 March 2028 for 2026-27, as "
                "long as your return is filed by its due date or as a belated return (Rule 76(12)). With an updated "
                "return, file it by the day you file that return (Rule 76(13)).",
                "<b>A chartered accountant must verify it</b> if the foreign tax you paid for the year is ₹1 lakh or "
                "more (Rule 76(16)). Below that you can file it yourself.",
                "<b>Proof of the foreign tax:</b> a certificate from the foreign tax authority or from whoever "
                "deducted the tax (a US broker’s Form 1042-S, for example), or your own signed statement with the "
                "payment receipt or proof of deduction.",
                "<b>Disputed foreign tax</b> isn’t credited until the dispute is settled. Within six months of the "
                "end of the month it’s settled, file Form 45 with proof that you paid, and the credit is given for "
                "the original year (Rule 76(6) and (15)).",
                "If the other country later refunds tax you took credit for, file Form 44 again for that year (Rule 76(14)).",
                "Income of 2025-26 and earlier follows the old rules and Form 67. File Form 67 with your return, by "
                "the return due date: the e-filing portal’s Form 67 help says so. An amended rule is reported to "
                "allow it up to the end of the assessment year; don’t rely on that.",
            ])),
            ("Treaty relief and relief without a treaty", "<p>India has tax treaties (double taxation avoidance "
             "agreements, or DTAAs) with most countries Indians work and invest in. With a treaty, relief is under "
             "section 159 of the Income-tax Act, 2025 (old section 90), and only the tax the treaty lets that country "
             "charge counts: if 30% was withheld where the treaty allows 25%, claim the extra back from that country. "
             "With no treaty, section 160 (old section 91) gives relief at the lower of the Indian rate and the "
             "foreign rate, which comes to the same thing as the lower of the two taxes. Either way, the credit can’t "
             "be more than the Indian tax on that income, and it comes off tax, surcharge and cess, not interest, "
             "fees or penalties.</p>"),
            ("Foreign retirement accounts: tax when you withdraw", ui.bullets([
                "A 401(k) or IRA in the US, or a pension account in the UK or Canada, is usually taxed there only when "
                "you withdraw. Without relief, India can tax its growth every year while you’re resident, so the two "
                "taxes never line up for credit.",
                "Section 158 of the Income-tax Act, 2025 (old section 89A) lets you choose to be taxed in India in the "
                "year you withdraw instead. File Form 40 (old Form 10-EE) by your return’s due date for the first year "
                "you choose it (Rule 74).",
                "It’s for accounts you opened while you were non-resident in India and resident in the other country. "
                "Form 40 lists Canada, the US and the UK as notified countries; if your account is elsewhere, check "
                "whether its country has since been notified.",
                "The choice covers all your accounts there, applies to every later year and can’t be withdrawn.",
                "Become non-resident again and the choice ends: growth from the first year you chose it is taxed in "
                "the year before you became non-resident.",
                "Growth India already taxed, or that wasn’t taxable because you were non-resident or RNOR, isn’t taxed "
                "again when you withdraw, and foreign tax on that part doesn’t count for credit.",
            ])),
            ("Common mistakes", ui.bullets([
                "Not filing the form (Form 44 from 2026-27; Form 67 for 2025-26 and earlier): the credit can be refused even though you paid "
                "the tax abroad.",
                "Claiming all the foreign tax: the credit stops at the Indian tax on that income.",
                "Using the wrong exchange rate: convert the foreign tax at SBI’s telegraphic transfer buying rate on "
                "the last day of the month before the month it was paid or withheld (Rule 76(7)(b)). The "
                f"{ui.tool('foreign-income-rupee-converter', 'foreign income converter')} gives the date for each "
                "income and the tax.",
                "Mixing up years: India’s tax year runs April to March. If the same income is taxed in India over more "
                "than one year, the credit is split in the same proportion (Rule 76(2)).",
                "Forgetting the rest of the return: the income goes in Schedule FSI, the credit in Schedule TR, and "
                f"the account or shares in Schedule FA. See the {ui.tool('schedule-fa-helper', 'Schedule FA helper')}.",
            ])),
            ("Questions", ui.faq([
                ("Can NRIs or RNORs claim foreign tax credit?", "No. The credit is for residents. NRIs, and RNORs for "
                 "most income, aren’t taxed in India on income earned abroad, so there is nothing to credit. An NRI "
                 "who pays tax in India on Indian income claims relief in the country they live in instead."),
                ("Can I carry forward foreign tax that isn’t credited?", "No. Foreign tax above the Indian tax on the "
                 "same income is neither refunded nor carried forward in India."),
                ("Does the credit work in the new regime?", "Yes. It comes off your tax in either regime."),
                ("Does it reduce surcharge and cess?", "Yes. It’s set against tax, surcharge and cess, but not "
                 "against interest, fees or penalties."),
                ("What if my Indian tax is nil?", "Then there is nothing to set the foreign tax against, so the "
                 "credit is nil. This happens when the rebate covers your tax."),
                ("I paid tax abroad on income India doesn’t tax. Do I get credit?", "No. Credit is only for foreign "
                 "tax on income that is taxed in India in the same year."),
            ])),
        ],
        sources=[("Income-tax Rules, 2026: Rule 74 (Form 40), Rule 76 (foreign tax credit, Forms 44 and 45) and "
                  "Rule 207 (TT buying rate)", R26),
                 ("ITR-3 for 2025-26 (AY 2026-27), Schedules FSI, TR and FA: Notification 47/2026", ITR26)],
        verified=CHECKED,
    )


# ---------------------------------------------------------------- Schedule FA

def _fa(ui, fld, seg, sel, chk):
    kinds = [("bank", "Bank account (A1)"), ("cust", "Broker account (A2)"),
             ("eq", "Shares, RSUs, bonds (A3)"), ("ins", "Cash-value insurance (A4)"),
             ("fin", "Stake in a business (B)"), ("prop", "Property (C)"),
             ("oth", "Other asset (D)"), ("sign", "Signing authority only (E)"),
             ("trust", "Foreign trust (F)"),
             ("inc", "Income, no asset (G)")]
    row = (sel("k_{i}", "What it is", kinds)
           + fld("ctry_{i}", "Country", "", "United States", kind="text")
           + fld("nm_{i}", "Bank, broker, company or trust", "", "Name", kind="text")
           + fld("cost_{i}", "What you paid for it, in rupees", "Initial value or cost; not needed for accounts")
           + fld("pk_{i}", "Highest value in the calendar year", "Peak balance or value, in rupees")
           + fld("cl_{i}", "Value on 31 December", "0 if you closed or sold it during the year")
           + fld("inc_{i}", "Income from it in the calendar year", "Interest, dividends or rent, in rupees")
           + fld("sp_{i}", "Sale or redemption proceeds", "If you sold any of it, in rupees"))
    form = (
        ui.fs("You", seg("st", "Your residential status this year",
                         [("ror", "Resident"), ("rnor", "RNOR"), ("nr", "NRI")],
                         "Only residents who are ordinarily resident fill Schedule FA. NRI means non-resident")
              + seg("cy", "The return you’re filling", [("2026", "2026-27"), ("2025", "2025-26")],
                    "2026-27 is filed in 2027; a 2025-26 return can be filed late up to 31 December 2026 and revised up to 31 March 2027")
              + chk("fv", "You’re a foreign citizen in India on a business, employment or student visa"))
        + '<div class="nrt-g">' + ui.rep("a", "Your foreign assets, accounts and income", row, label="Asset",
                                          add="Add another asset", most=40,
                                          note="One row for each account, holding, property or income. "
                                          "Values in rupees.") + "</div>"
    )
    tables = ui.table(
        ["Table", "What goes in", "What it asks for"],
        [["A1", "Bank accounts abroad, including joint and dormant ones", "Peak balance, closing balance, interest "
          "credited"],
         ["A2", "Custodial accounts: a broker or custodian holding shares or cash for you", "Peak and closing balance, "
          "amounts credited (interest, dividends, sale proceeds)"],
         ["A3", "Shares and debt in foreign entities: RSU and ESPP shares, foreign stocks, bonds", "Initial value, "
          "peak and closing value, dividends, sale proceeds"],
         ["A4", "Insurance or annuity contracts with a cash value", "Cash or surrender value, amounts paid to you"],
         ["B", "Financial interest in an entity, such as a stake in a foreign firm or fund", "Cost, income from it"],
         ["C", "Property abroad", "Cost, income such as rent"],
         ["D", "Any other capital asset abroad", "Cost, income"],
         ["E", "Accounts you can sign on that aren’t already listed", "Peak balance, income if it’s taxable to you"],
         ["F", "Foreign trusts where you’re trustee, beneficiary or settlor", "Names and addresses, income if "
          "taxable to you"],
         ["G", "Other income from outside India not covered above", "Income, and whether it’s taxable to you"]])
    return dict(
        slug="schedule-fa-helper",
        next=[("foreign-tax-credit-calculator", "Claim foreign tax credit"), ("foreign-shares-tax-calculator", "Tax on foreign shares"),
              ("foreign-income-rupee-converter", "Convert foreign income to rupees")],  # round-64 foreign-income-rupee-converter
        group="nri", also=["filing"], order=32, who=["nri", "esop", "inv"],
        name="Schedule FA helper",
        blurb="Who must report foreign assets, which table each one goes in, the calendar-year period, and a "
              "worksheet you can download.",
        keywords=["schedule fa", "foreign assets", "black money act", "rsu", "espp", "foreign bank account",
                  "calendar year", "itr-2", "foreign shares", "penalty 10 lakh", "20 lakh"],
        h1="Schedule FA helper",
        lede="List your foreign bank accounts, shares, property and income. See whether you must fill Schedule FA, "
             "which table each item goes in, and download a worksheet with the return’s own columns.",
        form=form,
        script="t/nrt-fa.js", scripts=_scripts("t/nrt-fa.js"),
        layout="stack", css=CSS,
        example={"ctry_1": "United States", "k_1": "eq", "nm_1": "Employer shares", "cost_1": "1200000",
                 "pk_1": "1800000", "cl_1": "1650000", "inc_1": "24000"},
        empty="Add your foreign accounts and assets to build your Schedule FA rows.",
        out_title="Schedule FA",
        assume="Assumes the 2026-27 form keeps the 2025-26 tables and calendar-year period. The worksheet leaves blank "
               "what only you can fill in: addresses, account numbers, dates.",
        related=["foreign-tax-credit-on-rsus", "dtaa-relief-and-foreign-tax-credit", "rnor-status-on-return",
                 "belated-return-2025-26", "revised-return-2025-26"],
        sections=[
            ("Who has to fill Schedule FA", ui.bullets([
                "Residents who are <b>ordinarily resident</b> who, at any time in the calendar year, held an asset "
                "outside India (including a financial interest in a foreign entity) as owner, beneficial owner or "
                "beneficiary, had signing authority in an account outside India, or had income from a source outside "
                "India. RNORs and non-residents don’t fill it.",
                "If you’re ordinarily resident and hold a foreign asset, you must file a return even if your income "
                "is below the taxable limit.",
                "One exception, from the form itself: a foreign citizen in India on a business, employment or student "
                "visa needn’t report an asset bought while non-resident if it earned nothing in the year.",
                "Accounts in India, including NRE and NRO accounts, aren’t foreign assets.",
            ])),
            ("The period is a calendar year", "<p>Schedule FA asks what you held at any time in the calendar year "
             "ending 31 December, not in the April-to-March tax year. The 2025-26 return (late up to "
             "31 December 2026, revised up to 31 March 2027) covers 1 January to 31 December 2025. The 2026-27 return should cover calendar 2026 "
             "if its form follows the same pattern; the form isn’t out yet. An account you open in February 2027 goes "
             "in next year’s return; one you closed in June 2026 still goes in this one.</p>"),
            ("The tables", tables + "<p>Shares from RSUs and ESPPs go in A3, one row for each company. Many people "
             "also list the broker account holding them in A2; ask your CA how they want it shown.</p>"),
            ("Converting to rupees", "<p>Use the State Bank of India’s telegraphic transfer (TT) buying rate. The "
             "return instructions have asked for the rate on the date of the peak balance or investment for those "
             "values, and on 31 December for closing values. Check the instructions for your year’s form before you "
             "convert.</p>"),
            ("Penalties, and the ₹20 lakh relief", ui.bullets([
                "Under the Black Money Act, 2015, leaving a foreign asset out of your return, or not filing a return "
                "while you hold one, can bring a penalty of ₹10 lakh (sections 42 and 43; check the current text).",
                "From 1 October 2024 that penalty doesn’t apply where the total value of your foreign assets other "
                "than property is ₹20 lakh or less.",
                "The Finance Act, 2026 extends the same ₹20 lakh line to prosecution under sections 49 and 50, back to "
                "1 October 2024.",
                "The relief covers small slips, not skipping the schedule: report every asset. Property abroad gets "
                "no relief at any value.",
                "The Finance Act, 2026 also set up a one-time Foreign Assets of Small Taxpayers Disclosure Scheme "
                "(FAST-DS) for people who left foreign assets or income out of earlier returns. The window opened on "
                "16 August 2026 and <b>the last date for Form 1 is 31 December 2026</b>."
                # Round 61: from 1 January 2027, say the date has passed.
                + ui.until("2026-12-31", "", " That date has passed: check the e-filing portal for whether it was "
                           "extended before you rely on the scheme.") + " Under the scheme, undisclosed foreign income "
                "or assets up to ₹1 crore cost 30% tax plus an equal amount; an asset you can explain that was only left "
                "out of Schedule FA (up to ₹5 crore) a flat ₹1 lakh. Both come with immunity under the Black Money Act. Read the scheme’s FAQs and ask a CA before you file.",
            ])),
            ("Common mistakes", ui.bullets([
                "Leaving out an asset because it earned nothing: report it anyway.",
                "Reporting the April-to-March year instead of the calendar year.",
                "Leaving out an account closed during the year: if you held it at any time in the calendar year, it "
                "goes in.",
                "Forgetting the income: dividends and interest from these assets are taxable in your return too, and "
                "tax withheld abroad can be credited. See the "
                f"{ui.tool('foreign-tax-credit-calculator', 'foreign tax credit calculator')}.",
                "Reporting RSU shares only in the year you sell: shares you hold are reported every year.",
            ])),
            ("Questions", ui.faq([
                ("I’m RNOR this year. Do I fill Schedule FA?", "No. It’s for residents who are ordinarily resident. "
                 "Check your status each year: it usually changes after two or three years back."),
                ("Is there a minimum balance below which I needn’t report?", "No. Every foreign account and asset "
                 "goes in, whatever its value. The ₹20 lakh line only decides whether the penalty applies."),
                ("I filed my 2025-26 return without Schedule FA. What now?", ui.until(
                    "2027-03-31", "File a revised return, which for 2025-26 you can do until 31 March 2027, or ask a CA "
                    "about an updated return.",
                    "The window to revise a 2025-26 return closed on 31 March 2027, so ask a CA about an updated "
                    "return.")),
                ("Do I convert at the rate on the day I file?", "No. Use the rates for the dates in the calendar "
                 "year that each value belongs to, as above."),
            ])),
        ],
        sources=[("ITR-3 for 2025-26 (AY 2026-27): Schedule FA tables, calendar-year period and visa note, "
                  "Notification 47/2026", ITR26),
                 ("Income Tax Department: FAST-DS 2026 frequently asked questions (dates, limits, payments)", FAST),
                 ("Finance Bill, 2026: Black Money Act sections 49 and 50 (clause 144, and the notes on clauses for "
                  "sections 42 and 43) and the Foreign Assets of Small Taxpayers Disclosure Scheme", FB26)],
        verified=CHECKED,
    )


# ---------------------------------------------------------------- TDS when an NRI sells property

def _tds(ui, fld, seg, sel, chk):
    form = (
        ui.fs("The sale",
              fld("price", "Sale price", "What you pay the seller in all", "1,50,00,000")
              + seg("term", "The seller has owned it for", [("lt", "Over 24 months"), ("st", "24 months or less")],
                    "Inherited? The previous owner’s years count too")
              + fld("sdv", "Stamp duty value", "Optional: the circle-rate value. Used only for the seller’s gain"))
        + ui.fs("The seller’s gain", fld("cost", "What the seller paid for it",
                                         "Price, stamp duty, registration and improvements. Leave blank if you don’t "
                                         "know")
                + fld("exp", "Selling costs", "Brokerage and legal fees on this sale")
                + fld("ex", "Gain the seller will reinvest to save tax",
                      "In another house (section 54, now 82) or 54EC bonds (now 85)"),
                note="Needed only to estimate what a lower deduction certificate would save.")
        + ui.opt("More about the seller",
                 fld("oinc", "Seller’s other Indian income this year", "Rent, NRO interest and the like")
                 + seg("sreg", "Seller’s regime", [("new", "New"), ("old", "Old")],
                       "Matters only for short-term sales above ₹5 crore")
                 + chk("nopan", "The seller has no PAN"))
        + ui.fs("You, the buyer",
                seg("buyer", "You are", [("ind", "An individual or HUF"), ("co", "A company, firm or other")])
                + ui.date("pd", "Date you pay or credit the money", "For your deadlines"))
    )
    rates = ui.table(
        ["Price you pay", "Owned over 24 months", "24 months or less"],
        [["Up to ₹50 lakh", "13%", "31.2%"], ["₹50 lakh to ₹1 crore", "14.3%", "34.32%"],
         ["₹1 crore to ₹2 crore", "14.95%", "35.88%"], ["₹2 crore to ₹5 crore", "14.95%", "39%"],
         ["Above ₹5 crore", "14.95%", "39% (42.74% if the seller left the new regime)"]])
    return dict(
        slug="nri-property-tds-calculator",
        next=[("property-capital-gains-calculator", "Capital gains on the property"), ("repatriation-calculator", "Send the money abroad"),
              ("property-buyer-checklist", "The buyer’s tax checklist"),  # round-64 property-buyer-checklist
              ("nri-share-fund-tax-calculator", "NRI tax on shares and mutual funds"),  # round-64 nri-share-fund-tax-calculator
              ("rent-to-nri-landlord-tds-calculator", "Renting from an NRI instead? TDS on the rent", "en")],  # round-71 rent-to-nri-landlord-tds-calculator
        group="nri", also=["money", "invest"], order=40, who=["nri", "home"],
        name="TDS on property bought from an NRI",
        blurb="TDS when the seller is an NRI: 12.5% or 30% plus surcharge and cess on the price, what a lower "
              "deduction certificate saves, and your deadlines.",
        desc="TDS on property bought from an NRI: 12.5% or 30% plus surcharge and cess on the price, what a lower "
             "deduction certificate saves, and your deadlines.",
        keywords=["section 195", "393", "form 13", "form 128", "nri property", "nri seller", "lower deduction",
                  "197", "27q", "form 144", "form 141", "tan", "16a", "tds 12.5%"],
        h1="TDS when you buy property from an NRI",
        lede="Buying a home from a non-resident? You deduct tax at the capital gains rate, not 1%. See how much to "
             "deduct, what the seller’s certificate would cut it to, and when to deposit it.",
        form=form,
        script="t/nrt-tds.js", scripts=_scripts("t/nrt-tds.js"),
        css=CSS,
        example={"price": "15000000", "cost": "6000000"},
        empty="Enter the sale price to see the TDS.",
        assume="Assumes the seller is an individual who is non-resident for the year, and works surcharge out on what "
               "you pay. With a certificate, the figure is our estimate of the seller’s own tax on the gain; the "
               "Assessing Officer decides the actual rate.",
        related=["lower-tds-when-an-nri-sells-property", "section-54-new-house", "section-54ec-bonds",
                 "sell-within-10-percent-of-circle-rate", "long-term-holding-periods"],
        sections=[
            ("How it works", ui.steps([
                ("Check the seller’s status", "If the seller is non-resident for tax, the 1% TDS for resident sellers "
                 "doesn’t apply. You deduct under section 393(2) of the Income-tax Act, 2025 (old section 195) at the "
                 "capital gains rates."),
                ("Apply the rate to what you pay", "12.5% if the seller has owned it more than 24 months, 30% if not, "
                 "plus surcharge on bigger sales and 4% cess. Without a certificate you apply it to the whole amount, "
                 "because you can’t safely work out the seller’s gain."),
                ("Ask for the seller’s certificate", "The seller can apply for a lower deduction certificate "
                 "(Form 128, old Form 13) under section 395(1) (old section 197). It names you, the amount and the "
                 "rate, worked out from the real gain."),
                ("Deposit, report and give a certificate", "Deduct when you pay or credit the money, deposit it, and "
                 "give the seller a TDS certificate on time. Deadlines are below."),
            ])),
            ("The rates for tax year 2026-27", "<p>12.5% on long-term gains and 30% on other income for a "
             "non-resident individual, with surcharge on the amount you pay: 10% above ₹50 lakh and 15% above ₹1 "
             "crore, capped at 15% for long-term gains; 25% above ₹2 crore for short-term, or 37% above ₹5 crore if "
             "the seller has opted out of the new regime. Then 4% cess. All in:</p>" + rates),
            ("A worked example", "<p>Ravi lives in Dubai. He sells a flat in Pune that he bought in 2015 for ₹60 lakh, "
             "for ₹1.5 crore. Without a certificate the buyer deducts 12.5% plus 15% surcharge and 4% cess on ₹1.5 "
             "crore: 14.95%, or ₹22,42,500. Ravi’s real gain is ₹90 lakh. Tax on it at 12.5%, with 10% surcharge "
             "(his income is under ₹1 crore) and cess, is ₹12,87,000. A certificate for about that amount leaves "
             "₹9,55,500 more with him at the sale, money he would otherwise wait for as a refund.</p>"),
            ("Your duties as the buyer", ui.bullets([
                "<b>Individual or HUF, paying on or after 1 October 2026:</b> no TAN needed. Pay the TDS with Form 141 "
                "(Schedule E, from 1 October 2026: Form 141 FAQ 1) on the e-filing portal using your PAN, within 30 days "
                "from the end of the month you deduct (FAQ 11), and give the seller Form 132 within 15 days after that.",
                "<b>Before 1 October 2026, or if you’re a company or firm:</b> get a TAN (Form 135, old Form 49B) "
                "before you deduct, deposit the TDS by the 7th of the next month (30 April for March), file the "
                "quarterly statement in Form 144 (old Form 27Q) by 31 July, 31 October, 31 January or 31 May, and give "
                "the seller Form 131 (old Form 16A) within 15 days of that statement’s due date.",
                "Deduct from every payment, including the token amount and any advance.",
                "If the seller has no PAN, a higher rate applies unless they give you their tax residency certificate, "
                "tax number abroad, address and contact details (Rule 217).",
                "Deduct too little and you’re liable for the shortfall, with interest. Keep the seller’s certificate, "
                "if any, and their proof of non-resident status.",
                "Paying into an account abroad? You also need Form 145 (old Form 15CA), and above ₹5 lakh Form 146 "
                f"(old 15CB) from a CA. See the {ui.tool('repatriation-calculator', 'repatriation calculator')}.",
            ])),
            ("The seller’s side: a lower deduction certificate", ui.bullets([
                "Apply online in Form 128 before the sale, with PAN, the sale agreement and proof of cost.",
                "The Assessing Officer looks at the tax on your estimated income, your last four years, any tax you "
                "owe and tax already paid (Rule 213).",
                "The certificate names the buyer and the amount, and covers only that payment.",
                "Reinvesting in another house (section 54, now 82) or 54EC bonds (now 85)? Ask for the certificate to "
                "reflect it.",
                "As a non-resident your long-term gain has no indexation: the choice of 20% with indexation on "
                "property bought before 23 July 2024 is for residents.",
                "Without a certificate you get the extra back as a refund after you file your return. Apply early: "
                "it can take weeks.",
            ])),
            ("Questions", ui.faq([
                ("Do I also deduct the 1%?", "No. The 1% TDS on property is for resident sellers only. With several "
                 "sellers, deduct 1% from residents and the non-resident rate from non-residents, each on their "
                 "share."),
                ("Is TDS on the price or the stamp duty value?", "For a non-resident seller, on what you pay. The "
                 "stamp duty value matters for the seller’s gain: if it’s more than 110% of the price, it counts as "
                 "the price for the seller’s tax."),
                ("The seller is an NRI who has moved back. Which rate?", "What matters is whether the seller is "
                 "resident for tax in the year of the sale, not their passport. Get their declaration in writing and "
                 "ask a CA if you’re unsure."),
                ("Several buyers or sellers?", "Each buyer deducts on their own share of the price, and Form 141 "
                 "takes every seller’s share. Work each seller out separately."),
                ("What does the seller get in hand?", "The price less the TDS. The TDS counts towards their tax for "
                 "the year, and any extra comes back as a refund."),
            ])),
        ],
        sources=[("Finance Bill, 2026: First Schedule, Part II (rates and surcharge for TDS on non-residents)", FB26),
                 ("Income-tax Rules, 2026: Rules 213 (Form 128), 215 (Forms 131 and 132), 216 (TAN), 217, 218 and "
                  "219 (deposit and statements)", R26),
                 ("Income-tax (Fifth Amendment) Rules, 2026: Form 141 Schedule E for individual and HUF buyers from "
                  "1 October 2026", AMD5),
                 ("e-Filing portal: Form 141 Schedule E user manual", F141E),
                 ("e-Filing portal: Form 141 challan-cum-statement FAQs (Schedule E from 1 October 2026, FAQ 1; deposit "
                  "within 30 days from the end of the month, FAQ 11)", "https://www.incometax.gov.in/iec/foportal/help/"
                  "all-topics/e-filing-services/form-141-challan-cum-statement-deduction-tax-us-3931")],
        verified=CHECKED,
    )


# ---------------------------------------------------------------- sending money abroad

def _rep(ui, fld, seg, sel, chk):
    form = (
        ui.fs("Money you want to send",
              fld("nro", "From your NRO account", "Rupees you want to send abroad this financial year")
              + fld("nre", "From NRE or FCNR", "Optional. No limit on these")
              + fld("fx", "Rupees to one US dollar", "Your bank’s rate today", "88.00", dec=True)
              + fld("sent", "Already sent from NRO since 1 April 2026, in US dollars",
                    "Including NRO to NRE transfers"))
        + ui.fs("Where it came from",
                seg("tax", "Has the tax on it been paid?", [("y", "Yes"), ("n", "Not yet, or not sure")],
                    "TDS on interest or rent, or the tax on a sale")
                + chk("prop", "Some of it is from selling property")
                + chk("inh", "All of it is an inheritance or gift", "So none of it is taxable in India"))
    )
    parts = ui.table(
        ["Part of Form 145", "When", "CA’s Form 146?"],
        [["A", "The money is taxable in India and payments to that person this tax year total ₹5 lakh or less", "No"],
         ["B", "Taxable, over ₹5 lakh, and you have the Assessing Officer’s certificate or order under section 395",
          "No"],
         ["C", "Taxable, over ₹5 lakh, with no such order", "Yes"],
         ["D", "Not taxable in India", "No"],
         ["None", "Not taxable, and the purpose is on the exempt list, such as remittances by non-residents for "
          "family maintenance and savings", "No"]])
    return dict(
        slug="repatriation-calculator",
        next=[("nre-nro-calculator", "NRE, NRO or FCNR?"), ("nri-property-tds-calculator", "TDS when an NRI sells property"),
              ("leaving-india-tax-clearance-checker", "Leaving India? Check if you need a tax clearance certificate", "en")],  # round-65 leaving-india-tax-clearance-checker
        group="nri", also=["money"], order=45, who=["nri"],
        name="NRO repatriation calculator",
        blurb="How much you can send abroad from NRO this year under the US$1 million limit, which Form 145 part "
              "applies, and the papers your bank wants.",
        keywords=["repatriation", "15ca", "15cb", "form 145", "form 146", "usd 1 million", "nro", "nre", "fcnr",
                  "send money abroad", "remit", "property sale proceeds"],
        h1="NRO repatriation calculator",
        lede="Moving money out of your NRO account? See how much of this year’s US$1 million you have left, which "
             "forms apply, and what to give your bank. NRE and FCNR money has no limit.",
        form=form,
        script="t/nrt-rep.js", scripts=_scripts("t/nrt-rep.js"),
        css=CSS,
        example={"nro": "5000000", "fx": "88"},
        empty="Enter the amount and today’s exchange rate.",
        out_title="Financial year 2026-27",
        assume="Assumes the money is your own, held in an NRO account, and the US$1 million limit for each financial "
               "year set by RBI under FEMA. Banks apply these rules their own way, and RBI can change them: confirm "
               "with your bank before you send.",
        related=["lower-tds-when-an-nri-sells-property", "nre-and-fcnr-interest", "dtaa-relief-and-foreign-tax-credit",
                 "nri-special-20-percent-regime"],
        sections=[
            ("How much you can send", ui.bullets([
                "<b>NRE and FCNR:</b> money in these accounts, and their interest, can be sent abroad freely, with no "
                "yearly cap.",
                "<b>NRO:</b> up to US$1 million each financial year (April to March), counting money from selling "
                "property or other assets and transfers from NRO to NRE.",
                "Above that you need RBI’s approval, through your bank.",
                "Tax first: the money must have borne its Indian tax, by TDS or through your return.",
                "These limits are set by RBI under FEMA (the Foreign Exchange Management Act) and can change. "
                "Confirm the current rules with your bank.",
            ])),
            ("Form 145 and Form 146", "<p>Forms 145 and 146 replace Forms 15CA and 15CB for payments from 1 April "
             "2026 (Rule 220 of the Income-tax Rules, 2026, old Rule 37BB). Which part of Form 145 you file depends on "
             "whether the money is taxable in India and how much is sent in the tax year:</p>" + parts +
             "<p>Banks usually ask NRIs for Form 145 and a CA’s Form 146 for NRO transfers above ₹5 lakh, because "
             "the CA certifies that the tax has been paid. Ask yours which part it wants.</p>"),
            ("What your bank will ask for", ui.bullets([
                "Form 145 acknowledgement from the e-filing portal, and the CA’s Form 146 above ₹5 lakh.",
                "The bank’s own remittance request form, with your passport and visa or OCI card.",
                "Proof of where the money came from: sale and purchase deeds for property, the TDS certificate "
                "(Form 131 or 132; an older form for a sale before 1 April 2026), a will, succession certificate or gift deed for an inheritance or gift.",
                "Proof of tax: your return acknowledgement and challans, or the lower deduction certificate if you "
                "had one.",
            ])),
            ("Steps", ui.steps([
                ("Make sure the tax is paid", "TDS covers most interest and rent. For a property sale, the buyer’s "
                 "TDS may be more or less than your tax: file your return to square it."),
                ("Get Form 146 from a CA", "Above ₹5 lakh, a chartered accountant checks the source and the tax and "
                 "files Form 146 on the e-filing portal."),
                ("File Form 145", "You file it on the portal, quoting Form 146, and download the acknowledgement."),
                ("Give your bank the papers", "With the request form and proof of source. The bank sends the money or "
                 "moves it to your NRE account."),
            ])),
            ("Questions", ui.faq([
                ("Can I move money from NRO to NRE?", "Yes, within the same US$1 million a year and with the same "
                 "forms. After that it’s freely repatriable."),
                ("Is there tax on sending the money?", "No. The tax is on the income or gain the money came from. TCS "
                 "on money sent abroad is for residents sending money under the Liberalised Remittance Scheme."),
                ("I sold a flat I bought with money from abroad. Is that under the US$1 million?", "RBI has a separate "
                 "route for property bought in foreign exchange. Ask your bank whether yours qualifies before you "
                 "count it against the limit."),
                ("Can I send an inheritance?", "Yes, within the same US$1 million, with proof of the inheritance and "
                 "the usual forms."),
                ("When does the limit reset?", "On 1 April. Money you couldn’t send this year can go from 1 April "
                 "2027."),
            ])),
        ],
        sources=[("Income-tax Rules, 2026: Rule 220 (Forms 145 and 146, parts A to D, the ₹5 lakh line and the "
                  "exempt list), and Rules 215 and 218 (TDS certificates and deposit)", R26),
                 ("Reserve Bank of India: Master Direction on Remittance of Assets, paragraphs 3.2 (US$1 million a "
                  "financial year, NRO undertaking), 4.1 and 5, updated 29 June 2026", RBI)],
        verified=CHECKED,
    )
