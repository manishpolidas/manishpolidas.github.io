"""Getting ready to file: which ITR form, where each kind of income goes, and a personal pre-filing checklist.

The logic lives in static/t/fguide-lib.js (TB.fguide.itr, .heads, .list); each page loads it with a small script.
The income list below is the page's data (JSON in the page), so the finder and its tests read the same list."""

VERIFIED = "2026-12-17"
# Return due dates for tax year 2026-27, in the table below and in the filing-season strip build.py shows from April 2027.
DUE_NOBIZ = "31 July 2027"          # ITR-1, ITR-2: no business income
DUE_BIZ_NOAUDIT = "31 August 2027"  # ITR-3, ITR-4: business or profession with no audit (Finance Act, 2026)
PORTAL = "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/"

HEADS = {
    "sal": "Salary", "hp": "Income from house property", "bp": "Profits and gains of business or profession",
    "cg": "Capital gains", "os": "Income from other sources", "ex": "Exempt income", "none": "Not income",
}
HEAD_LABEL = {
    "sal": "Salary", "hp": "House property", "bp": "Business or profession", "cg": "Capital gains",
    "os": "Other sources", "ex": "Exempt income", "none": "Not income",
}
# Groups of the tick boxes on the finder, in order.
GROUPS = [
    ("sal", "Salary, pension and retirement money"),
    ("int", "Interest, dividends and savings schemes"),
    ("prop", "Houses and rent"),
    ("inv", "Shares, funds, gold and crypto"),
    ("biz", "Freelance, business and trading"),
    ("gift", "Gifts, winnings and windfalls"),
    ("fgn", "Money and assets abroad"),
    ("oth", "Farming, family and other things"),
]

# One row per kind of income:
#  k key, g group, n name, kw search words, h heads (first = where it is listed), c t/p/f/n (taxed, partly, tax-free,
#  not income), tl tax in a few words, why, where in the return, form, f form code (1 any form, 2 not ITR-1 or ITR-4,
#  3 needs ITR-3, 34 ITR-4 or ITR-3, 112a/agri/hp: fine in ITR-1 within its limit), s short name, ln links.
# Schedule names are those of the ITR-2 user manual for income of 2025-26.
ITEMS = []


def add(k, g, n, kw, h, c, tl, why, where, form, f, s, ln=()):
    ITEMS.append(dict(k=k, g=g, n=n, kw=kw, h=h, c=c, tl=tl, why=why, where=where, form=form, f=f, s=s, ln=list(ln)))


SAL_WHERE = ("Schedule Salary in ITR-2 and ITR-3, and the salary section of ITR-1 and ITR-4. Fill it from Form 130, "
             "the old Form 16.")
ANY = "Any form"
NOT14 = "ITR-2 or ITR-3"

# ---- salary and retirement
add("salary", "sal", "Salary, bonus and taxable allowances",
    "wages employer ctc incentive arrears variable pay two jobs job change form 130 form 16", ["sal"], "t",
    "Taxed at slab rates",
    "Everything your employer pays for your work is salary: basic pay, bonus, taxable allowances and perquisites. "
    "The standard deduction comes off it (₹75,000 in the new regime, ₹50,000 in the old).",
    SAL_WHERE, ANY, "1", "salary",
    [("b", "standard-deduction"), ("b", "claim-what-your-employer-missed"), ("t", "in-hand-salary-calculator")])
add("pension", "sal", "Pension from a former employer", "retired retirement pensioner", ["sal"], "t",
    "Taxed at slab rates",
    "A regular pension is taxed as salary. You pick “pension” as the kind of employer in the return.",
    SAL_WHERE, ANY, "1", "pension", [("b", "standard-deduction")])
add("familypension", "sal", "Family pension", "spouse died widow widower dependant pension", ["os"], "t",
    "Taxed at slab rates, after a deduction",
    "A family pension, paid to the family after a death, is income from other sources. A third of it is deducted, "
    "up to ₹25,000 in the new regime and ₹15,000 in the old.",
    "Schedule Other Sources (family pension) in ITR-2 and ITR-3; ITR-1 and ITR-4 take it under other sources.",
    ANY, "1", "family pension", [("b", "family-pension-deduction"), ("t", "family-pension-tax-calculator")])
add("gratuity", "sal", "Gratuity when you leave or retire", "retirement resign payment", ["sal"], "p",
    "Tax-free up to ₹20 lakh; the rest is salary",
    "Gratuity counts as salary, but private-sector staff get ₹20 lakh of it tax-free over a career and government "
    "employees get all of it. The part above the limit is taxed at slab rates.",
    "The salary section, with the exempt part shown under allowances exempt from tax. Form 130 lists it.", ANY, "1",
    "gratuity", [("b", "gratuity"), ("t", "gratuity-calculator")])
add("leaveenc", "sal", "Leave encashment when you retire or resign", "unused leave earned leave", ["sal"], "p",
    "Tax-free up to ₹25 lakh; the rest is salary",
    "Cash for unused leave at retirement or resignation is salary. ₹25 lakh of it is tax-free over a career for "
    "non-government staff and all of it for government employees. Leave encashed while you are still working is "
    "fully taxable.",
    "The salary section, with the exempt part shown under allowances exempt from tax.", ANY, "1", "leave encashment",
    [("b", "leave-encashment"), ("t", "leave-encashment-calculator")])
add("vrs", "sal", "Voluntary retirement or retrenchment compensation", "vrs layoff severance golden handshake",
    ["sal"], "p", "Tax-free up to ₹5 lakh; the rest is salary",
    "Compensation under a voluntary retirement scheme (once in a lifetime) or for retrenchment is tax-free up to "
    "₹5 lakh each. Severance above that is taxed as salary.",
    "The salary section: the exempt part under allowances exempt from tax, the rest as salary.", ANY, "1",
    "retirement compensation", [("b", "voluntary-retirement-compensation"), ("b", "retrenchment-compensation")])
add("commuted", "sal", "Commuted pension (a lump sum instead of pension)", "pension lump sum", ["sal"], "p",
    "Partly tax-free",
    "Government employees get commuted pension tax-free. Others get a third of the full value tax-free if they also "
    "received gratuity, or half if they didn’t.",
    "The salary section, with the exempt part shown under allowances exempt from tax.", ANY, "1",
    "commuted pension", [("b", "commuted-pension")])
add("npsexit", "sal", "NPS withdrawal at retirement", "national pension annuity corpus lump sum", ["ex"], "p",
    "60% lump sum tax-free; the annuity is taxed",
    "Up to 60% of the corpus taken as a lump sum at retirement is tax-free. The pension you buy with the annuity "
    "is taxed as income when it is paid.",
    "Tax-free part: exempt income. Annuity pension: the salary or other-sources section when you get it.", ANY,
    "1", "NPS withdrawal", [("b", "nps-lump-sum-at-60")])
add("esopvest", "sal", "ESOP or RSU shares when they vest or you exercise them",
    "stock options rsu espp perquisite employee shares", ["sal"], "t", "Taxed at slab rates as a perquisite",
    "The market value of the shares on the day, less what you paid, is salary: it’s in your Form 130. Tax is "
    "deducted from your pay. At some eligible startups the tax can be deferred.",
    SAL_WHERE + " Shares of a foreign parent also go in Schedule FA, which needs ITR-2 or ITR-3.", ANY, "1",
    "ESOPs or RSUs",
    [("b", "esop-tax-deferral-at-startups"), ("b", "hold-esop-shares-for-long-term-rates"),
     ("t", "esop-tax-calculator"), ("t", "rsu-tax-calculator")])
add("epfwd", "sal", "EPF withdrawal", "provident fund pf withdraw job change", ["ex"], "p",
    "Tax-free after five years of service",
    "Your whole EPF balance is tax-free in both regimes when you withdraw it after five years of continuous service, "
    "counting earlier jobs whose PF you transferred. Withdraw earlier and part of it can be taxable, with TDS.",
    "Exempt income, if tax-free. If part is taxable, ask the EPFO or your employer for the split and ask a CA.",
    ANY, "1", "EPF withdrawal", [("b", "epf-withdrawal-after-five-years"), ("t", "epf-calculator")])
add("epfint", "sal", "EPF interest on contributions above ₹2.5 lakh a year", "provident fund pf vpf high earners",
    ["os"], "t", "Taxed at slab rates",
    "Interest on your own EPF contributions above ₹2.5 lakh a year (₹5 lakh if your employer pays nothing in) is "
    "taxable. Interest on the part within the limit is tax-free.",
    "Schedule Other Sources (interest). Your EPF passbook shows the taxable part separately.", ANY, "1",
    "EPF interest above the limit", [("b", "epf-and-vpf")])
add("salaryabroad", "sal", "Salary for work done abroad", "foreign employer overseas job nri onsite", ["sal"], "t",
    "Taxed at slab rates if you are a resident",
    "A resident pays tax in India on salary from anywhere in the world, with credit for tax paid abroad. A "
    "non-resident pays tax here only on salary for work done in India or received in India.",
    "Schedule Salary, with Schedule FSI and Schedule TR for the foreign tax credit. File Form 67 / 44 before the return "
    "to claim the credit.", NOT14, "2", "foreign salary",
    [("b", "dtaa-relief-and-foreign-tax-credit"), ("t", "foreign-tax-credit-calculator")])

# ---- interest and dividends
add("savings", "int", "Interest on a savings account", "bank interest sb account post office savings",
    ["os"], "t", "Taxed at slab rates",
    "Interest from savings accounts is income from other sources. A deduction of up to ₹10,000 applies only in the "
    "old regime (₹50,000 for seniors under 80TTB).",
    "Schedule Other Sources (interest from savings accounts); ITR-1 and ITR-4 list it under other sources. Match "
    "it with the AIS.", ANY, "1", "savings interest",
    [("b", "savings-interest-80tta"), ("b", "deposit-interest-for-seniors-80ttb")])
add("fd", "int", "Interest on fixed deposits, recurring deposits and post office schemes",
    "fd rd term deposit nsc kvp mis scss co-operative bank", ["os"], "t", "Taxed at slab rates",
    "Deposit interest is income from other sources. It is usually taxed each year as it builds up, even if the bank "
    "pays it only at maturity, and TDS may already have been cut.",
    "Schedule Other Sources (interest from deposits). Check it against Form 26AS and the AIS.", ANY, "1",
    "deposit interest", [("b", "tds-on-interest-for-seniors-above-1-lakh"), ("b", "form-15g-15h")])
add("bonds", "int", "Interest on bonds, debentures, company deposits or money you lent",
    "loan to friend p2p peer lending unsecured", ["os"], "t", "Taxed at slab rates",
    "Interest on bonds, company deposits and loans you gave to others is income from other sources.",
    "Schedule Other Sources (other interest).", ANY, "1", "interest on bonds or loans")
add("refundint", "int", "Interest on an income tax refund", "tax refund interest 244a", ["os"], "t",
    "Taxed at slab rates",
    "The department pays interest on a refund it was late in paying. The interest is taxable like other interest; "
    "the refund itself is not income.",
    "Schedule Other Sources (interest from income tax refund). It shows in the AIS.", ANY, "1",
    "interest on a refund")
add("dividends", "int", "Dividends from shares and mutual funds", "dividend equity fund idcw payout", ["os"], "t",
    "Taxed at slab rates",
    "Dividends are added to your income and taxed at your slab rate. Very large dividends, above ₹10 lakh a year, "
    "fall under a special rule (section 115BBDA), and then ITR-1 and ITR-4 can’t be used.",
    "Schedule Other Sources (dividend income, with a quarter-wise break-up).", ANY, "1", "dividends",
    [("t", "dividend-tax-calculator")])
add("ppf", "int", "PPF or Sukanya Samriddhi interest and maturity", "public provident fund girl child", ["ex"], "f",
    "Tax-free",
    "The interest and the maturity money of a PPF or Sukanya Samriddhi account are tax-free. Report the interest "
    "as exempt income.",
    "Exempt income (Schedule Exempt Income in ITR-2 and ITR-3).", ANY, "1", "PPF or Sukanya interest",
    [("b", "ppf"), ("b", "sukanya-samriddhi"), ("t", "ppf-calculator")])
add("taxfreebond", "int", "Interest on tax-free bonds", "nhai rec pfc ireda bond", ["ex"], "f", "Tax-free",
    "Interest from tax-free bonds issued by public-sector companies is exempt from tax.",
    "Exempt income.", ANY, "1", "tax-free bond interest", [("b", "tax-free-bonds")])
add("sgbint", "int", "Interest on Sovereign Gold Bonds", "sgb gold bond 2.5%", ["os"], "t", "Taxed at slab rates",
    "The 2.5% a year that Sovereign Gold Bonds pay is taxable interest. Only the gain at maturity is tax-free, "
    "and then only for the original buyer.",
    "Schedule Other Sources (interest).", ANY, "1", "SGB interest")
add("sgbred", "int", "Gain when a Sovereign Gold Bond matures", "sgb gold bond redemption", ["ex"], "f",
    "Tax-free for the original buyer",
    "The gain when the RBI redeems a Sovereign Gold Bond at maturity is tax-free, but from 2026-27 only for an "
    "individual who bought it at the original issue and held it throughout. Selling on the exchange earlier gives "
    "a capital gain.",
    "Exempt income, if it qualifies.", ANY, "1", "SGB maturity gain",
    [("b", "sovereign-gold-bonds-at-maturity")])
add("nre", "int", "Interest on NRE or FCNR deposits", "nri non-resident account foreign currency", ["ex"], "p",
    "Tax-free while you are an NRI",
    "While you are an NRI, interest on NRE and FCNR deposits is tax-free in India. Once you are a resident it is "
    "taxed like other deposit interest. Interest on an NRO account is always taxed.",
    "Exempt income while you are non-resident; Schedule Other Sources once taxable.", ANY, "1",
    "NRE or FCNR interest", [("b", "nre-and-fcnr-interest"), ("b", "rnor-status-on-return")])
add("lifemat", "int", "Life insurance or ULIP maturity money", "endowment policy maturity bonus money back",
    ["ex"], "p", "Tax-free within the premium limits",
    "A traditional policy’s maturity is tax-free if the premium is within 10% of the sum assured and, for policies "
    "from April 2023, yearly premiums are ₹5 lakh or less. For a ULIP the limit is ₹2.5 lakh a year. Above them "
    "the gain is taxed.",
    "Exempt income if it qualifies. Otherwise the gain is income from other sources (or capital gains for a ULIP).",
    ANY, "1", "insurance maturity", [("b", "life-insurance-maturity"), ("b", "ulip-maturity")])

# ---- houses and rent
add("letout", "prop", "Rent from a house or flat you let out", "rental income tenant landlord home loan interest",
    ["hp"], "t", "Taxed at slab rates after 30% off",
    "Rent less the property tax you paid, less a flat 30% for repairs, less the home-loan interest, is income from "
    "house property. A loss can reduce other income only in the old regime, by up to ₹2 lakh a year.",
    "Schedule House Property. ITR-1 and ITR-4 now take up to two houses.", "ITR-1 to ITR-4 (up to two houses in "
    "ITR-1 and ITR-4)", "hp", "rent from a house",
    [("b", "30-percent-deduction-on-rent"), ("b", "interest-on-a-let-out-home"),
     ("b", "municipal-taxes-on-a-rented-home"), ("t", "rental-income-tax-calculator")])
add("selfocc", "prop", "A house you live in", "self occupied home loan interest own house", ["hp"], "f",
    "Nil value, but still reported",
    "For up to two houses you live in, the income counts as nil. Home-loan interest on them is a deduction of up "
    "to ₹2 lakh in the old regime only.",
    "Schedule House Property (self-occupied), where the interest is also entered.", ANY, "hp", "a home you live in",
    [("b", "home-loan-interest-24b"), ("b", "two-self-occupied-homes")])
add("thirdhouse", "prop", "A third house, even if it is empty", "vacant flat second property notional rent deemed",
    ["hp"], "t", "Taxed on a notional rent",
    "From the third house on, the law treats a fair rent as your income even if nobody lives there, with the usual "
    "30% off. ITR-1 and ITR-4 take only two houses.",
    "Schedule House Property (deemed let out).", NOT14, "2", "three or more houses",
    [("b", "two-self-occupied-homes"), ("t", "multiple-properties-tax-calculator")])
add("arrears", "prop", "Rent arrears or unpaid rent you collect later", "unrealised rent recovered old rent", ["hp"],
    "t", "Taxed at slab rates after 30% off",
    "Rent arrears you recover are taxed in the year you get them, less a flat 30%, even if you no longer own the "
    "home.",
    "Schedule House Property (arrears or unrealised rent received).", "ITR-1 to ITR-4", "hp",
    "recovered rent", [("b", "arrears-and-unrealised-rent")])
add("shop", "prop", "Rent from a shop, office or warehouse you own", "commercial property rent", ["hp"], "t",
    "Taxed at slab rates after 30% off",
    "Rent from a building you own is house property income even if it is a shop, with the same 30% off. If letting "
    "properties is your business, with services, it is business income.",
    "Schedule House Property.", "ITR-1 to ITR-4 (up to two houses in ITR-1 and ITR-4)", "hp", "rent from a shop")
add("airbnb", "prop", "Renting rooms on Airbnb or to paying guests", "homestay short stay guest house", ["hp"], "t",
    "Taxed at slab rates",
    "Letting a room or house is usually house property income. If you provide hotel-like services (meals, "
    "housekeeping), it can be business income instead: ask a CA.",
    "Schedule House Property, or Schedule Business or Profession if it is a business.", "ITR-1 to ITR-3", "hp",
    "room or guest-house rent")
add("propsale", "prop", "Selling a house, flat or land", "property sale plot real estate capital gain 54 54f 54ec",
    ["cg"], "t", "Long-term: 12.5% after 24 months",
    "Held over 24 months, the gain is long-term and taxed at 12.5%; for property bought before 23 July 2024 a "
    "resident can choose 20% with indexation instead. Held less, it is taxed at slab rates. Reinvesting can save "
    "the tax.",
    "Schedule Capital Gains (land or building).", NOT14, "2", "a property sale",
    [("b", "indexation-choice-on-property"), ("b", "section-54-new-house"), ("b", "section-54ec-bonds"),
     ("b", "capital-gains-account-scheme"), ("t", "property-capital-gains-calculator")])

# ---- shares, funds, gold, crypto
add("stcgshares", "inv", "Shares or equity funds sold within a year", "stcg short term delhi 111a stock sale",
    ["cg"], "t", "Short-term gains taxed at 20%",
    "Listed shares and equity mutual funds sold within 12 months give short-term gains, taxed at 20% whatever "
    "your slab. ITR-1 and ITR-4 can’t take them.",
    "Schedule Capital Gains (short-term, section 111A, now 196).", NOT14, "2", "short-term share gains",
    [("b", "tax-loss-harvesting"), ("t", "share-capital-gains-calculator"), ("t", "capital-gains-statement-analyser")])
add("ltcgshares", "inv", "Shares or equity funds sold after a year", "ltcg long term 112a stock mutual fund sip elss tax saver fund",
    ["cg"], "t", "12.5% above ₹1.25 lakh a year",
    "Long-term gains on listed shares and equity funds are tax-free up to ₹1.25 lakh a year and taxed at 12.5% "
    "above it. ITR-1 and ITR-4 can take them only if they are ₹1.25 lakh or less.",
    "Schedule 112A (every sale listed) and Schedule Capital Gains.", "ITR-1 or ITR-4 if up to ₹1.25 lakh, "
    "otherwise ITR-2 or ITR-3", "112a", "long-term share gains",
    [("b", "ltcg-exemption-on-shares"), ("b", "harvest-long-term-gains"), ("b", "shares-bought-before-february-2018"),
     ("t", "share-capital-gains-calculator"), ("t", "sip-capital-gains-calculator")])
add("mfdebt", "inv", "Debt mutual funds sold", "debt fund liquid fund bond fund indexation", ["cg"], "t",
    "Taxed at slab rates, or 12.5% for old units",
    "Debt fund units bought from 1 April 2023 are taxed at your slab rate however long you hold them. Older units "
    "pay 12.5% after 24 months.",
    "Schedule Capital Gains.", NOT14, "2", "debt fund gains",
    [("b", "indexation-on-debt-funds"), ("t", "mutual-fund-tax-calculator")])
add("gold", "inv", "Gold, jewellery or gold funds sold", "gold coin jewellery etf sale", ["cg"], "t",
    "Long-term: 12.5% after 24 months",
    "Physical gold held over 24 months gives a long-term gain at 12.5%; held less it is taxed at slab rates. Check "
    "the holding period for gold ETFs and funds.",
    "Schedule Capital Gains.", NOT14, "2", "a gold sale",
    [("b", "long-term-holding-periods"), ("t", "gold-tax-calculator")])
add("unlisted", "inv", "Unlisted or foreign shares sold, or held", "private company startup shares overseas stock",
    ["cg"], "t", "Long-term: 12.5% after 24 months",
    "Gains on unlisted and foreign shares are long-term after 24 months, at 12.5%. Merely holding unlisted shares "
    "at any time in the year rules out ITR-1 and ITR-4.",
    "Schedule Capital Gains, and the section on unlisted equity shares you held. Foreign shares also go in "
    "Schedule FA.", NOT14, "2", "unlisted or foreign shares",
    [("t", "foreign-shares-tax-calculator"), ("b", "hold-esop-shares-for-long-term-rates")])
add("esopsale", "inv", "Selling shares you got through ESOPs or RSUs", "stock options sale employer shares",
    ["cg"], "t", "Tax on the gain since vesting",
    "The cost is the value already taxed as salary when the shares vested, so only the gain since then is a "
    "capital gain, short- or long-term by how long you held them.",
    "Schedule Capital Gains.", NOT14, "2", "a sale of ESOP or RSU shares",
    [("t", "esop-tax-calculator"), ("t", "rsu-tax-calculator")])
add("buyback", "inv", "Money from a share buyback", "company buys back shares tender offer", ["cg"], "t",
    "Taxed as a capital gain",
    "From 2026-27, money from a buyback is a capital gain, not a dividend, so you pay tax only on the gain over "
    "what you paid.", "Schedule Capital Gains.", NOT14, "2", "a buyback", [("b", "buyback-taxed-as-capital-gains")])
add("crypto", "inv", "Crypto, NFTs and other virtual digital assets", "bitcoin ethereum vda token", ["cg"], "t",
    "Taxed at a flat 30%",
    "Gains from virtual digital assets are taxed at a flat 30% with no deduction except the cost, and losses can’t "
    "be set off. If trading crypto is your business it is business income, still at 30%.",
    "Schedule VDA, which only ITR-2 and ITR-3 have.", NOT14, "2", "crypto",
    [("t", "crypto-tax-calculator")])
add("intraday", "inv", "Intraday share trading", "speculative day trading same day squaring off", ["bp"], "t",
    "Business income at slab rates",
    "Buying and selling the same day is speculative business income. Its losses can be set off only against "
    "speculative profit, for 4 years.",
    "Schedule Business or Profession (speculative income).", "ITR-3", "3", "intraday trading",
    [("b", "set-off-fo-losses"), ("t", "intraday-tax-calculator")])
add("fo", "inv", "Futures and options (F&O) trading", "derivatives index options nifty banknifty trading loss", ["bp"],
    "t", "Business income at slab rates",
    "F&O profit or loss is non-speculative business income. A loss can offset other income except salary and "
    "carries forward 8 years if the return is filed on time. Turnover can bring a tax audit.",
    "Schedule Business or Profession, with Schedule Carry Forward Losses.", "ITR-3", "3", "F&O trading",
    [("b", "set-off-fo-losses"), ("b", "traders-business-expenses"), ("t", "fo-tax-calculator"),
     ("t", "tax-audit-checker")])

# ---- freelance, business and trading
add("freelance", "biz", "Freelance, consulting or professional fees", "doctor lawyer designer developer ca consultant tuition 44ada",
    ["bp"], "t", "Business income at slab rates",
    "Fees for your own work are professional income. In a listed profession you can declare 50% of receipts as "
    "profit with no books (section 44ADA), within the receipts limit. Otherwise you keep accounts.",
    "Schedule Business or Profession. ITR-4 for the presumptive scheme, ITR-3 with accounts.", "ITR-4 or ITR-3",
    "34", "freelance or professional income",
    [("b", "presumptive-tax-for-professionals"), ("b", "home-office-costs-for-freelancers"),
     ("t", "freelancer-tax-calculator"), ("t", "presumptive-tax-calculator")])
add("creator", "biz", "YouTube, Instagram, blogging or influencer income", "adsense creator brand deal sponsorship streaming",
    ["bp"], "t", "Business income at slab rates",
    "Ad revenue, sponsorships and brand deals are business or professional income, however small. Check that any "
    "TDS and any payments from abroad show in the AIS.",
    "Schedule Business or Profession.", "ITR-4 or ITR-3", "34", "creator income",
    [("b", "business-expenses"), ("t", "freelancer-tax-calculator")])
add("smallbiz", "biz", "A shop or small business", "trader turnover sales 44ad kirana retail", ["bp"], "t",
    "Business income at slab rates",
    "With turnover up to ₹3 crore (₹2 crore if more than 5% is cash) you can declare 6% of digital and 8% of "
    "cash receipts as profit with no books (section 44AD). Otherwise you keep accounts.",
    "Schedule Business or Profession. ITR-4 for the presumptive scheme, ITR-3 with accounts.", "ITR-4 or ITR-3",
    "34", "business income",
    [("b", "presumptive-tax-for-small-business"), ("b", "business-expenses"), ("t", "presumptive-tax-calculator"),
     ("t", "tax-audit-checker")])
add("agent", "biz", "Commission, brokerage or agent income", "insurance agent lic real estate broker referral", ["bp"],
    "t", "Business income at slab rates",
    "Commission is professional or business income. TDS on it should appear in Form 26AS.",
    "Schedule Business or Profession.", "ITR-4 or ITR-3", "34", "commission income", [("b", "business-expenses")])
add("firmpay", "biz", "Salary, interest or commission from a firm you are a partner in", "partnership llp partner remuneration",
    ["bp"], "t", "Business income at slab rates",
    "What a partner draws from the firm as salary, bonus, commission or interest is business income, so ITR-3 is "
    "needed.",
    "Schedule Business or Profession.", "ITR-3", "3", "pay from a firm")
add("firmshare", "biz", "Your share of a firm’s profit", "partnership llp profit share", ["ex"], "f", "Tax-free",
    "A partner’s share of the firm’s profit is tax-free in the partner’s hands, because the firm has paid tax on it.",
    "Exempt income.", ANY, "1", "a share of a firm’s profit")

# ---- gifts, winnings, windfalls
add("giftrel", "gift", "Gifts from relatives, wedding gifts and inheritance", "present will inheritance marriage parents spouse sibling",
    ["ex"], "f", "Tax-free",
    "Money or property from a relative, gifts received on your marriage and anything you inherit are not taxed, "
    "whatever the amount.",
    "Nothing to add to your income. Keep the gift deed or bank proof: large receipts show in the AIS.", ANY, "1",
    "gifts from relatives", [("b", "gifts-from-relatives"), ("t", "gift-tax-calculator")])
add("giftother", "gift", "Gifts from friends or others above ₹50,000 in a year", "present cash gift non relative",
    ["os"], "t", "Taxed in full at slab rates",
    "From people who aren’t relatives, once money gifts pass ₹50,000 in a year the whole sum is taxed, not just the "
    "excess. Other gifts such as jewellery or shares, and each house or plot, are tested against ₹50,000 on their own.",
    "Schedule Other Sources.", ANY, "1", "gifts from non-relatives", [("b", "gifts-from-relatives"), ("t", "gift-tax-calculator")])
add("lottery", "gift", "Lottery, crossword puzzles, card games or game-show winnings", "prize jackpot kbc raffle",
    ["os"], "t", "Taxed at a flat 30%",
    "Winnings are taxed at a flat 30% with no deduction, whatever your slab. TDS is usually cut. ITR-1 and ITR-4 "
    "can’t take them.", "Schedule Other Sources (winnings), and Schedule SI for income at special rates.", NOT14, "2",
    "lottery or game winnings")
add("onlinegame", "gift", "Winnings from online games and fantasy sports", "fantasy rummy poker betting dream11 app",
    ["os"], "t", "Taxed at a flat 30%",
    "Net winnings from online games are taxed at a flat 30% with no deductions, and TDS is cut when you withdraw.", "Schedule Other Sources (winnings).", NOT14, "2", "online game winnings")
add("circle", "gift", "Buying a property for much less than its circle rate", "stamp duty value ready reckoner",
    ["os"], "t", "The gap is taxed at slab rates",
    "If you pay less than the stamp duty value by more than the higher of ₹50,000 and 10% of the price, the whole "
    "gap is taxed as your income. The seller is taxed on the stamp duty value.",
    "Schedule Other Sources.", ANY, "1", "property bought below circle rate",
    [("b", "sell-within-10-percent-of-circle-rate")])
add("scholarship", "gift", "Scholarships", "education grant fellowship stipend", ["ex"], "f", "Tax-free",
    "A scholarship granted to meet the cost of education is tax-free, whoever pays it.", "Exempt income.", ANY, "1",
    "a scholarship", [("b", "scholarships")])

# ---- abroad
add("foreignint", "fgn", "Interest or dividends from abroad (if you are a resident)", "overseas foreign bank us stocks dividend",
    ["os"], "t", "Taxed at slab rates, with credit for foreign tax",
    "A resident pays tax in India on income from anywhere in the world. Tax already paid abroad can be set off "
    "through the foreign tax credit.",
    "Schedule Other Sources, with Schedule Foreign Source Income and Schedule Tax Relief. File Form 67 / 44 before the "
    "return.", NOT14, "2", "foreign income",
    [("b", "dtaa-relief-and-foreign-tax-credit"), ("b", "foreign-tax-credit-on-rsus"),
     ("t", "foreign-tax-credit-calculator")])
add("foreignasset", "fgn", "A foreign bank account, shares or property (even with no income)", "overseas schedule fa black money signing authority",
    ["none"], "n", "Not income, but you must report it",
    "A resident who is ordinarily resident lists every foreign account, holding and property, even if it earned "
    "nothing and even if the tax is nil. Leaving one out can bring a penalty under the Black Money Act.",
    "Schedule FA (foreign assets), for the calendar year the form names.", NOT14, "2", "foreign assets",
    [("t", "schedule-fa-helper")])

# ---- farming, family, other
add("agri", "oth", "Agricultural income", "farming crops farm land lease plantation", ["ex"], "f", "Tax-free",
    "Income from farming land in India is tax-free, but above ₹5,000 it can raise the rate on your other income "
    "in the old regime, and ITR-1 and ITR-4 can’t be used.",
    "Schedule Exempt Income (agricultural income).", "ITR-1 or ITR-4 up to ₹5,000, otherwise ITR-2 or ITR-3",
    "agri", "agricultural income", [("b", "agricultural-income")])
add("ruralland", "oth", "Selling rural farmland", "agricultural land sale village", ["none"], "n", "Not taxed",
    "Agricultural land outside municipal limits and beyond a set distance from towns isn’t a capital asset, so "
    "selling it is not taxed, however large the gain.",
    "Nothing to add to income. Report it if the form asks about the sale.", ANY, "1", "a rural land sale",
    [("b", "rural-agricultural-land")])
add("loan", "oth", "Money you borrowed", "loan taken home loan personal loan credit card", ["none"], "n", "Not income",
    "A loan you receive is not income, and repaying it is not an expense. The interest you pay may qualify for a "
    "deduction.", "Not reported as income.", ANY, "1", "a loan")
add("taxrefund", "oth", "An income tax refund", "refund received tds refund", ["none"], "n", "Not income",
    "The refund itself is your own money coming back. Only the interest the department pays on it is income.",
    "Not reported as income.", ANY, "1", "a refund", [("b", "claim-a-tds-refund")])
add("personal", "oth", "Selling your personal car, furniture or clothes", "second hand sale used car household goods",
    ["none"], "n", "Not taxed",
    "Movable things for personal use are not capital assets, so selling them gives no capital gain. Jewellery, "
    "paintings and similar items are the exception.", "Not reported as income.", ANY, "1", "a personal item sale")
add("hufmoney", "oth", "Money you receive from your HUF", "hindu undivided family karta", ["ex"], "f", "Tax-free",
    "A member’s share of the HUF’s income is exempt in the member’s hands, because the HUF has been taxed on it.",
    "Exempt income.", ANY, "1", "money from an HUF")
add("minor", "oth", "Your minor child’s income from investments", "clubbing child fd gift to child", ["os"], "t",
    "Added to the higher-earning parent’s income",
    "A minor child’s investment income is added to the parent who earns more. ₹1,500 a year for each child is "
    "exempt in the old regime.",
    "Under the head the income belongs to. Clubbed income doesn’t change the form by itself.", ANY, "1",
    "a child’s income", [("b", "minor-child-income-1500"), ("t", "child-income-clubbing-calculator")])
add("spouse", "oth", "Income from money or assets you gave your spouse", "clubbing wife husband gift", ["os"], "t",
    "Added to your income",
    "If you give your spouse money or assets, the income they earn from them is added to yours. Gifts to a spouse "
    "are not taxed on the way.",
    "Under the head the income belongs to. Clubbed income doesn’t change the form by itself.", ANY, "1",
    "a spouse’s income from your gift", [("b", "avoid-clubbing-with-your-spouse"), ("t", "couple-tax-planner")])
add("insclaim", "oth", "Health insurance claim money or medical reimbursement", "mediclaim hospital reimbursement payout",
    ["none"], "n", "Not income",
    "Money your insurer pays towards hospital bills is not income. Reimbursement of ₹15,000 a year of medical bills "
    "by an employer is also tax-free.", "Not reported as income.", ANY, "1", "an insurance claim",
    [("b", "medical-reimbursement-15000")])


def _data(ui):
    """The list as JSON for the page: texts, and the links as [url, label]."""
    tool_names = {t[0]: t[1] for t in TOOL_LABELS}
    out = []
    for it in ITEMS:
        links = []
        for kind, slug in it["ln"]:
            if kind == "b":
                b = ui.BYSLUG[slug]
                links.append([b["url"], b["short"] if b.get("short") else b["name"]])
            else:
                links.append([f"{ui.BASE}{slug}/", tool_names[slug]])
        h = it["h"]
        out.append(dict(k=it["k"], n=it["n"], kw=it["kw"], h=h, hl=HEAD_LABEL[h[0]], c=it["c"], tl=it["tl"],
                        why=it["why"], where=it["where"], form=it["form"], f=it["f"], s=it["s"], links=links))
    return out


TOOL_LABELS = [
    ("in-hand-salary-calculator", "In-hand salary calculator"), ("family-pension-tax-calculator", "Family pension tax calculator"),
    ("gratuity-calculator", "Gratuity calculator"), ("leave-encashment-calculator", "Leave encashment calculator"),
    ("esop-tax-calculator", "ESOP tax calculator"), ("rsu-tax-calculator", "RSU tax calculator"),
    ("epf-calculator", "EPF calculator"), ("foreign-tax-credit-calculator", "Foreign tax credit calculator"),
    ("dividend-tax-calculator", "Dividend tax calculator"), ("ppf-calculator", "PPF calculator"),
    ("rental-income-tax-calculator", "Rental income tax calculator"),
    ("multiple-properties-tax-calculator", "Multiple properties tax calculator"),
    ("property-capital-gains-calculator", "Property capital gains calculator"),
    ("share-capital-gains-calculator", "Share capital gains calculator"),
    ("capital-gains-statement-analyser", "Capital gains statement analyser"),
    ("sip-capital-gains-calculator", "SIP capital gains calculator"), ("mutual-fund-tax-calculator", "Mutual fund tax calculator"),
    ("gold-tax-calculator", "Gold tax calculator"), ("foreign-shares-tax-calculator", "Foreign shares tax calculator"),
    ("crypto-tax-calculator", "Crypto tax calculator"), ("intraday-tax-calculator", "Intraday tax calculator"),
    ("fo-tax-calculator", "F&O tax calculator"), ("tax-audit-checker", "Tax audit checker"),
    ("freelancer-tax-calculator", "Freelancer tax calculator"), ("presumptive-tax-calculator", "Presumptive tax calculator"),
    ("gift-tax-calculator", "Gift tax calculator"), ("schedule-fa-helper", "Schedule FA helper"),
    ("child-income-clubbing-calculator", "Child income clubbing calculator"), ("couple-tax-planner", "Couple tax planner"),
]


CSS = """
.fguide-quick{margin:0 0 12px}
.fguide-next{display:block;margin-top:6px}
.fguide-forms{list-style:none;margin:14px 0 0;padding:0}
.fguide-forms li{border:1px solid var(--rule);border-radius:var(--r);padding:10px 12px;margin:0 0 8px;background:var(--paper)}
.fguide-forms li.fguide-pick{border:2px solid var(--ink)}
.fguide-forms b{font-size:16px}
.fguide-forms span{margin-left:8px;font-size:12.5px;font-weight:600;text-transform:uppercase;letter-spacing:.03em;color:var(--muted)}
.fguide-pick span{color:var(--accText)}
.fguide-forms p{margin:4px 0 0;font-size:14px;color:var(--muted)}
.fguide-hd{margin-top:18px}
.fguide-hd h3{font-size:18px;margin:0 0 4px;padding-bottom:6px;border-bottom:2px solid var(--ink);display:flex;gap:8px;align-items:baseline}
.fguide-hd h3 small{font-weight:400;color:var(--muted);font-size:13.5px}
.fguide-card{padding:12px 0;border-bottom:1px solid var(--hair)}
.fguide-card h4{margin:0 0 6px;font-size:16px;line-height:1.3}
.fguide-card p{margin:5px 0 0;font-size:14.5px}
.fguide-card .fguide-tags{display:flex;flex-wrap:wrap;gap:6px;margin:0}
.fguide-tags span{border:1px solid var(--rule);border-radius:var(--r);padding:2px 10px;font-size:12.5px;font-weight:600}
.fguide-tags span.fguide-t{border-color:var(--accText);color:var(--accText)}
.fguide-tags span.fguide-p{border-color:var(--accText);color:var(--accText)}
.fguide-tags span.fguide-f{border-color:var(--green);color:var(--green)}
.fguide-tags span.fguide-n{border-color:var(--muted);color:var(--muted)}
.fguide-where{color:var(--muted)}
.fguide-where b{color:var(--ink);font-weight:600}
.fguide-card .fguide-more{margin-top:4px}
.fguide-more a{display:inline-block;margin:2px 14px 2px 0;font-size:13.5px}
.fguide-off{display:none!important}
.fguide-cl h3{font-size:18px;margin:18px 0 4px;padding-bottom:6px;border-bottom:2px solid var(--ink)}
.fguide-cl h3:first-child{margin-top:4px}
.fguide-cl h3 small{font-weight:400;color:var(--muted);font-size:13.5px}
.fguide-cl ul{list-style:none;margin:0;padding:0}
.fguide-cl li{border-bottom:1px solid var(--hair)}
.fguide-cl label{display:grid;grid-template-columns:28px minmax(0,1fr);gap:8px;padding:10px 0;cursor:pointer;align-items:start}
.fguide-cl input{width:20px;height:20px;margin:2px 0 0;accent-color:var(--ink);cursor:pointer}
.fguide-cl b{font-weight:600;font-size:15.5px}
.fguide-cl label small{display:block;font-size:13.5px;color:var(--muted);margin-top:3px;font-weight:400;line-height:1.45}
.fguide-done b{text-decoration:line-through;color:var(--muted)}
.fguide-prog{margin:14px 0 0;display:flex;gap:16px;align-items:center;flex-wrap:wrap}
.fguide-clear{min-height:40px}
.fguide-lim td:first-child{font-weight:600}
"""
# round-103 G12: English pages open on the quick start alone (fguide-itr.js adds .on); other languages keep every box in view
CSS_ITR = CSS + """html[lang^="en"] .fgq-rest:not(.on){display:none}html:not([lang^="en"]) .fgq-en{display:none}
#fgq-a{margin:8px 0;padding:8px 12px}#fgq-a p{margin:.3em 0}#fgq-a ul{margin:.3em 0;padding-inline-start:20px}
"""
CSS_LIST = CSS + "@media print{#tf,.fguide-clear,.tfav{display:none!important}.fguide-cl label{break-inside:avoid}}"


def tools(ui):
    E, fld, seg, sel, chk = ui.E, ui.fld, ui.seg, ui.sel, ui.chk
    A = ui.tool
    B = ui.brk
    itr_url = lambda: f"{PORTAL}ITR1-FAQ"

    # ---------------------------------------------------------------- which ITR form
    quick = ('<div class="fld sg fguide-quick"><label id="fgq-l">Quick start<small>Fills the form for a common case; '
             'change anything after</small></label><div class="seg" id="fgq" role="group" aria-labelledby="fgq-l">'
             + "".join(f'<button type="button" data-preset="{k}" aria-pressed="false">{t}</button>'
                       for k, t in [("sal", "Salaried only"), ("shares", "Salary + shares or mutual funds"),
                                    ("free", "Freelancer or professional"), ("shop", "Small business")])
             + "</div></div>"
             # round-103 G12: the answer right under the quick start, and the way to the questions, in English only
             + '<div class="fgq-en" lang="en-IN"><div id="fgq-a" class="plate" hidden></div>'
               '<p class="small" id="fgq-n"><button type="button" class="lnk" id="fgq-all">None of these: answer each question</button></p></div>')
    form1 = (
        quick
        + '<div class="fgq-rest">'
        # round-112 I19: the everyday income first, then where you lived; the rest is folded, each fold named by what is in it.
        # Every box keeps its name and default, and a fold that holds an answer opens by itself (openFilled in static/tools.js).
        + ui.fs("Your income",
                chk("sal", "I have salary or a pension")
                + chk("st", "I sold shares or equity funds within a year (short-term gains)")
                + sel("lt", "Long-term gains on listed shares and equity funds",
                      [("n", "None"), ("s", "Up to ₹1.25 lakh in the year"), ("b", "More than ₹1.25 lakh")],
                      "Shares and equity funds held more than a year", pick="n")
                + seg("hp", "House properties you own", [("0", "None"), ("1", "1"), ("2", "2"), ("3", "3 or more")],
                      "Count homes you live in as well as houses you let out")
                + sel("biz", "Business or professional income",
                      [("none", "None"), ("pres", "Presumptive scheme (44AD, 44ADA, 44AE; now section 58)"),
                       ("books", "With books of account"), ("firm", "Pay from a firm I am a partner in")],
                      "Freelancing, consulting, YouTube and shops count as business or profession", pick="none"))
        + ui.fs("About you",
              sel("rs", "Where you lived for tax in 2026-27",
                  [("", "Choose one"), ("res", "Resident"), ("rnor", "Resident but not ordinarily resident (RNOR)"),
                   ("nr", "Non-resident")],
                  "In India for 182 days or more in the year makes you resident; other tests apply. Not sure? Use the "
                  "residential status calculator", pick=""))
        + ui.opt("Income over ₹50 lakh, or filing for an HUF",
              chk("big", "My total income is more than ₹50 lakh",
                    "Before deductions, but leave out long-term gains on shares of up to ₹1.25 lakh")
              + seg("who", "You are filing as", [("ind", "Individual"), ("huf", "HUF")], "HUF is a Hindu undivided family"),
              "Open it if either is true")
        + ui.opt("Any other income",
                chk("oth", "I sold property, gold, bonds, debt funds, or unlisted or foreign shares")
                + chk("vda", "I sold or traded crypto or other digital assets")
                + chk("lot", "I won a lottery, betting or online game prize")
                + chk("agri", "My farming income is more than ₹5,000")
                + chk("club", "A spouse’s or child’s income is added to mine", "Clubbing"),
                "Property, gold, crypto, lottery, farming, family")
        + ui.opt("F&amp;O or intraday trading, or many trucks",
                chk("fo", "I trade futures and options, or intraday")
                + chk("gv", "I own more than ten goods vehicles (trucks or lorries) that I ply, hire or lease",
                      "Section 44AE covers up to ten at any time in the year"),
                "Open it if either is true")
        + ui.opt("Other things that decide it",
                 chk("fa", "I hold assets or earn income abroad", "Bank account, shares, property, or signing authority")
                 + chk("dir", "I am a director of a company, or held unlisted shares")
                 + chk("loss", "I have a loss to carry forward, or one carried from earlier years")
                 + chk("esop", "Tax on my startup ESOPs is deferred")
                 + chk("cash", "TDS was cut on my cash withdrawals", "Section 194N, now 393"),
                 "Assets abroad, director, losses, ESOPs, cash")
        + "</div>")
    table_forms = ui.table(
        ["Form", "Who it is for", "It can’t be used if you have"],
        [["ITR-1 (Sahaj)", "A resident individual with up to ₹50 lakh from salary or pension, up to two houses, other "
          "sources, farming up to ₹5,000 and long-term gains on shares up to ₹1.25 lakh",
          "Business income, short-term gains, other capital gains, crypto, assets or income abroad, a directorship or "
          "unlisted shares, a loss to carry forward, deferred ESOP tax, lottery winnings, TDS under 194N, or you are an HUF"],
         ["ITR-2", "An individual or HUF with no business or professional income",
          "Business or professional income, including F&O and a partner’s pay from a firm"],
         ["ITR-3", "An individual or HUF with business or professional income who keeps accounts, trades, or can’t "
          "use ITR-4", "Nothing: it takes every kind of income"],
         ["ITR-4 (Sugam)", "A resident individual or HUF (not one who is “not ordinarily resident”) with up to ₹50 lakh whose business or professional income is "
          "presumptive (44AD, 44ADA, 44AE), plus the everyday income ITR-1 takes",
          "The things above except 194N, and regular accounts instead of the presumptive scheme, or more than ten "
          "goods vehicles under 44AE"]])
    table_limits = ui.table(
        ["What you have", "ITR-1 and ITR-4", "ITR-2 and ITR-3"],
        [["Residential status", "Resident and ordinarily resident only", "Any"],
         ["Total income", "Up to ₹50 lakh", "Any amount"],
         ["House properties", "Up to two", "Any number"],
         ["Long-term gains on listed shares and equity funds", "Up to ₹1.25 lakh a year", "Any amount"],
         ["Short-term gains, property, gold, crypto", "Not allowed", "Allowed"],
         ["Farming income", "Up to ₹5,000", "Any amount"],
         ["Assets or income abroad", "Not allowed", "Allowed, with Schedule FA"],
         ["Director, or unlisted shares", "Not allowed", "Allowed"],
         ["Losses to carry forward", "Not allowed", "Allowed"]], cls="fguide-lim")
    due_table = ui.table(
        ["Who", "Due date for tax year 2026-27"],
        [["Individuals and HUFs with no business income (ITR-1, ITR-2)", DUE_NOBIZ],
         ["Business or profession with accounts that need no audit, and partners of such firms (ITR-3, ITR-4)", DUE_BIZ_NOAUDIT],
         ["Accounts that need a tax audit", "31 October 2027"],
         ["Late return, with a fee of ₹1,000 (income up to ₹5 lakh) or ₹5,000", "31 December 2027"],
         ["Revised return", "31 March 2028"],
         ["E-verification of any return", "30 days after you file"]])
    itr = dict(
        slug="which-itr-form", group="filing", order=5,
        name="Which ITR form should I file?",
        blurb="Answer a few questions to find whether you need ITR-1, 2, 3 or 4, with the reasons and the due date.",
        keywords=["itr-1", "itr-2", "itr-3", "itr-4", "sahaj", "sugam", "which itr", "return form", "itr for salaried",
                  "itr for freelancer", "itr for capital gains", "form for nri"],
        h1="Which ITR form should I file?",
        lede="Tick the income you had and say where you lived. You get the form to file, why the simpler ones are out, "
             "what would change the answer and when it is due.",
        form=form1, script="t/fguide-itr.js", scripts=("t/fguide-lib.js",),
        css=CSS_ITR,
        example={"rs": "res", "sal": "1", "hp": "2", "lt": "s"},
        empty="Choose where you live for tax to start.",
        out_title="Your ITR form",
        related=["ltcg-exemption-on-shares", "presumptive-tax-for-professionals", "presumptive-tax-for-small-business",
                 "carry-forward-losses", "file-on-time-to-keep-old-regime", "check-ais-and-form-26as",
                 "belated-return-2025-26", "rnor-status-on-return", "partner-salary-and-interest-from-a-firm",
                 "partners-share-of-firm-profit"],
        assume="This uses the return forms notified on 30 March 2026 for income of 2025-26 (the latest on the portal), "
               "as the forms for tax year 2026-27 aren’t out yet. It doesn’t cover companies, firms, trusts or "
               "ITR-5 to ITR-7.",
        sections=[
            ("Only salary?", "<p>Press “Salaried only” for an answer at once. A salary, a pension and bank interest usually go on "
             "<b>ITR-1</b>. It stops being right if you earn over ₹50 lakh, sold shares within a year, sold property or crypto, are a "
             "company director, or hold anything abroad. The page lists these under the answer, so you can check each one.</p>"
             "<p>The forms for tax year 2026-27 were not out when we looked at the e-filing portal’s download page on 28 December 2026: the newest "
             "there were for income of 2025-26. The answer follows those, so check again when the new forms come.</p>"),  # round-103 G12
            ("How the answer is worked out", f"<p>Four things decide it: whether you are an ordinarily resident "
             f"individual, what kinds of income you have, how much, and whether you hold anything abroad. The page "
             f"starts from the simplest form, ITR-1, and moves up each time something you tell it rules a form out. "
             f"It lists each rule that applied under “How we worked it out”. Once you know the form, "
             f"{A('itr-filing-guide', 'What to type where')} turns your figures into a line-by-line checklist for it.</p>{table_forms}"),
            ("The limits that decide it", f"<p>These are the limits of the forms for income of 2025-26. The sale of "
             f"shares is the usual reason salaried people end up on ITR-2.</p>{table_limits}"),
            ("Three examples", ui.bullets([
                "<b>Priya</b>, salaried, with bank interest, ₹90,000 of long-term gains on equity funds and one flat "
                "she lets out: <b>ITR-1</b>. The gains are under ₹1.25 lakh and she has one house.",
                "<b>Arjun</b>, salaried, sold shares after eight months at a profit: <b>ITR-2</b>. Any short-term gain "
                "rules out ITR-1, even a few thousand rupees.",
                "<b>Meera</b>, a freelance designer who declares 50% of ₹18 lakh of fees under section 44ADA, with "
                "no other income: <b>ITR-4</b>. Add short-term gains from shares and she needs <b>ITR-3</b>."])),
            ("Common mistakes", ui.bullets([
                "Filing ITR-1 after selling shares within a year. Form 130 doesn’t show it, but your AIS does.",
                "Treating ₹1.25 lakh as a limit per sale. It is the total long-term gain on shares and equity funds "
                "for the year.",
                "Holding foreign shares, RSUs or a foreign bank account and still choosing ITR-1. Those need "
                "Schedule FA, which only ITR-2 and ITR-3 have.",
                "Choosing ITR-4 when you keep books, trade F&O, have a loss to carry forward, are a company director, held "
                "unlisted shares or have foreign assets or income.",
                "Picking the wrong form and finding out from a defective-return notice. You then have to file again "
                "on the right form."])),
            ("Forms and due dates for tax year 2026-27", f"<p>Returns for tax year 2026-27 are filed in 2027 under "
             f"section 263 of the Income-tax Act, 2025 (the old section 139). On the portal you pick a “tax year” "
             f"instead of an assessment year. The forms for it will be notified under the Income-tax Rules, 2026 "
             f"and were not on the portal when this page was checked on 9 December 2026, so the questions here follow "
             f"the latest forms, which are for income of 2025-26. Check the new forms when they come out.</p>"
             f"{due_table}<p class=\"small\">The 31 August date for business filers whose accounts need no audit "
             f"came in with the Finance Act, 2026. A person with no business income who files late is taxed in the new "
             f"regime.</p>"),
            ("Questions", ui.faq([
                ("Can I use ITR-2 if I qualify for ITR-1?", "Yes. ITR-2 takes everything ITR-1 does, but it is longer. "
                 "ITR-1 is the shorter form and the usual choice when you are eligible."),
                ("Can I put two houses in ITR-1 now?", "Yes. The forms notified on 30 March 2026, for income of "
                 "2025-26, allow up to two house properties in ITR-1 and ITR-4. With three or more you need ITR-2 or ITR-3."),
                ("I am an NRI. Which form do I file?", "ITR-2 if you have no business income, ITR-3 if you do. "
                 "A non-resident can’t use ITR-1 or ITR-4. A resident but not ordinarily resident (RNOR) can’t "
                 "either."),
                ("Do I need ITR-3 for a small freelance income?", "Not always. If you use the presumptive scheme and "
                 "nothing else in the table above applies, ITR-4 is enough. You need ITR-3 if you keep books, or "
                 "have capital gains, a loss to carry forward or income abroad as well."),
                ("What changes under the Income-tax Act, 2025?", "The return is filed under section 263, you pick a "
                 "tax year rather than an assessment year, and Form 16 is now Form 130. The Income-tax Rules, 2026 "
                 "renumbered many forms (Form 26AS became Form 168, the tax audit forms became Form 26), so the "
                 "ITR forms for tax year 2026-27 may carry new names or numbers: the latest notified ones are still "
                 "called ITR-1 to ITR-7."),
            ])),
        ],
        sources=[
            ("Income Tax Department: ITR-1 (Sahaj) FAQs, AY 2026-27", f"{PORTAL}ITR1-FAQ"),
            ("Income Tax Department: ITR-4 (Sugam) FAQs, AY 2026-27", f"{PORTAL}itr%204-faqs"),
            ("Income Tax Department: ITR-2 FAQs, AY 2026-27", f"{PORTAL}itr-2/itr-2-faqs"),
            ("Income Tax Department: business and profession, AY 2026-27 (ITR-4 for residents other than not ordinarily resident; Note 1 bars)", "https://www.incometax.gov.in/iec/foportal/help/individual-business-profession"),
            ("Income Tax Department: forms for salaried individuals, AY 2026-27", "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-1"),
            ("Income Tax Department: senior and super senior citizens, AY 2026-27 (who can file ITR-2)", "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-2"),
            ("Income Tax Department: Income Tax Returns FAQs under the Act, 2025 (section 263, late fee, time limits)", f"{PORTAL}%20income%20tax%20returns-faq"),
            ("Income Tax Department: e-verify your return FAQs (30 days, otherwise treated as not filed)", "https://www.incometax.gov.in/iec/foportal/help/e-filing-e-verify-your-return-faq"),
            ("Income Tax Department: ITR downloads (forms on the portal)", "https://www.incometax.gov.in/iec/foportal/downloads/income-tax-returns"),
            ("Memorandum to the Finance Bill, 2026 (due date for non-audit business returns)", "https://www.indiabudget.gov.in/doc/memo.pdf"),
        ],
        verified=VERIFIED,
    )

    # ---------------------------------------------------------------- income heads finder
    groups = ""
    for gk, gname in GROUPS:
        its = [i for i in ITEMS if i["g"] == gk]
        inner = "".join(chk("i_" + i["k"], i["n"]) for i in its)
        groups += ui.opt(gname, inner, f"{len(its)} kinds")
    form2 = (
        fld("q", "Search for a kind of income", "A word like rent, shares, gift, pension or freelance", "e.g. rent",
            kind="text")
        + f'<p class="small" style="margin:14px 0 0">Or tick what you had this year. Open a group to see its kinds.</p>'
        + groups)
    heads = dict(
        slug="income-heads-finder", group="filing", order=15, also=["tax"],
        next=[("winnings-tax-calculator", "Tax on lottery, game show and online game winnings"), ("which-itr-form", "Which ITR form to file"),
              ("letting-income-head-checker", "Rent or hire income: house property, business or other income?", "en"),  # round-65 letting-income-head-checker
              ("keyman-policy-receipt-tax-checker", "Money from a keyman insurance policy: which head?", "en")],  # round-71 keyman-policy-receipt-tax-checker
        name="Income heads finder",
        blurb="Pick or search your kinds of income and see the head each falls under, whether it is taxed, and where it goes in the return.",
        keywords=["head of income", "salary", "house property", "capital gains", "other sources", "business income",
                  "exempt income", "is it taxable", "schedule", "interest", "rent", "gift", "lottery", "agricultural"],
        h1="Income heads finder",
        lede=f"Income tax sorts every rupee you earn into one of five heads. Pick the kinds of income you had, or "
             f"search for them, and see {len(ITEMS)} kinds explained: the head, whether it is taxed and where it goes "
             f"in your return.",
        form=form2, script="t/fguide-heads.js", scripts=("t/fguide-lib.js",),
        css=CSS, data=dict(heads=HEADS, items=_data(ui)),
        example={"i_salary": "1", "i_savings": "1", "i_ltcgshares": "1", "i_letout": "1"},
        empty="Choose the kinds of income you had, or search for one.",
        out_title="Your income, head by head",
        related=["standard-deduction", "30-percent-deduction-on-rent", "ltcg-exemption-on-shares", "agricultural-income",
                 "gifts-from-relatives", "carry-forward-losses", "savings-interest-80tta", "family-pension-deduction",
                 "tea-coffee-and-rubber-growers", "plantation-replanting-subsidy", "government-awards-and-rewards",
                 "money-from-your-huf", "partners-share-of-firm-profit", "mp-and-mla-allowances"],
        assume="It covers everyday income of an individual. Facts that change a result, such as your residential "
               "status, your tax regime, or how long you held an asset, can change the tax: ask a chartered "
               "accountant about anything unusual.",
        sections=[
            ("The five heads of income", ui.bullets([
                "<b>Salary:</b> pay, bonus, allowances, perquisites, pension and retirement payments from an employer.",
                "<b>Income from house property:</b> rent from a house, flat or shop you own, or the notional rent of "
                "an extra house.",
                "<b>Profits and gains of business or profession:</b> freelance fees, a shop, trading in F&O or "
                "intraday, a partner’s pay.",
                "<b>Capital gains:</b> profit on selling something you held as an investment: shares, funds, "
                "property, gold, crypto.",
                "<b>Income from other sources:</b> everything else that is taxed: interest, dividends, winnings, "
                "gifts above the limit.",
                "Tax-free income, like PPF interest or farm income, is “exempt”: it sits outside the five heads but "
                "still goes in the return. Borrowed money and refunds aren’t income at all."])),
            ("Why the head matters", ui.bullets([
                "Each head has its own deductions: 30% off rent only for house property, the standard deduction only "
                "for salary, expenses only for business.",
                "Losses are set off by head. A business loss can’t be set off against salary, and a capital loss only "
                "against capital gains.",
                "Some income has its own flat rate, such as 20% on short-term share gains and 30% on crypto and "
                "winnings.",
                "The head also decides your ITR form: business income needs ITR-3 or ITR-4, and most capital gains "
                "need ITR-2 or ITR-3. Use the "
                f"{A('which-itr-form', 'ITR form finder')} for the full answer."])),
            ("Common mistakes", ui.bullets([
                "Leaving out tax-free income. Exempt income still goes in the return, in its own section.",
                "Missing interest. Savings and FD interest is taxable even when the bank cut no TDS: check the AIS.",
                "Treating freelance or YouTube income as “other sources”. It is business or professional income.",
                "Treating shares sold within a year like long-term gains. Short-term gains on shares are taxed at 20%.",
                "Counting a loan or a refund as income."])),
            ("Questions", ui.faq([
                ("Is gift money taxable?", "Gifts from relatives, on your marriage and by inheritance aren’t taxed, "
                 "whatever the amount. From anyone else, once money gifts pass ₹50,000 in a year the "
                 "whole sum is taxed as other-sources income, not just the excess. Other gifts such as jewellery or shares, "
                 "and each house or plot, are tested against ₹50,000 on their own."),
                ("Is savings account interest taxable?", "Yes, as other-sources income. In the old regime up to ₹10,000 "
                 "of it is deductible (₹50,000 for seniors); the new regime has no such deduction."),
                ("Where does income from selling shares go?", "It is capital gains, in Schedule Capital Gains (and "
                 "Schedule 112A for long-term gains on listed shares). Trading in F&O or intraday is business income instead."),
                ("Do I report exempt income?", "Yes. Tax-free income such as PPF interest and farming income is "
                 "reported in the exempt income section so the department sees all of it."),
                ("Why are the schedule names only a guide?", "They are those of the forms for income of 2025-26. "
                 "The forms for tax year 2026-27 aren’t out yet and may rename or move a schedule."),
            ])),
        ],
        sources=[
            ("Income Tax Department: ITR-1 (Sahaj) FAQs: income that ITR-1 can’t take", f"{PORTAL}ITR1-FAQ"),
            ("Income Tax Department: ITR-4 (Sugam) FAQs", f"{PORTAL}itr%204-faqs"),
            ("Income Tax Department: ITR-2 user manual (schedule names)", f"{PORTAL}file-itr-2-online/itr-2-UM"),
            ("Income-tax Act, 2025 on India Code", "https://www.indiacode.nic.in/"),
            ("Income Tax Department: forms for salaried individuals, AY 2026-27", "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-1"),
        ],
        verified=VERIFIED,
    )

    # ---------------------------------------------------------------- pre-filing checklist
    form3 = (
        ui.fs("This year I had",
              chk("sal", "Salary from one employer")
              + chk("jobs", "Salary from more than one employer, or I changed jobs")
              + chk("int", "Interest from savings accounts, FDs or the post office")
              + chk("rent", "Rent I pay, for HRA or the 80GG deduction (now section 134)")
              + chk("home", "A home loan")
              + chk("let", "A house I let out")
              + chk("inv", "Investments or insurance for 80C, 80D or NPS (now sections 123, 126 and 124)")
              + chk("don", "Donations to charity")
              + chk("cg", "Sales of shares, funds, property, gold or crypto")
              + chk("biz", "Freelance, business or professional income")
              + chk("fa", "Assets or income abroad"))
        + ui.fs("Your regime",
                seg("regime", "Tax regime", [("new", "New"), ("old", "Old"), ("unsure", "Not sure yet")],
                    "The new regime is the default; the old one needs the proofs for rent, 80C and the like", p="regime")))
    checklist = dict(
        slug="pre-filing-checklist", group="filing", order=25,
        name="Pre-filing checklist",
        blurb="Tick what applies to you and get your own checklist of documents to gather and steps to take before you file.",
        keywords=["itr checklist", "documents for itr", "form 16", "form 130", "ais", "26as", "before filing", "e-verify",
                  "pre-validate bank", "how to file itr", "documents required"],
        h1="Pre-filing checklist",
        lede="Tick what applies to you and get your own list: the documents to collect, where each is on the e-filing "
             "portal, and the steps in order, from checking your AIS to e-verifying your return. Your ticks stay in "
             "this browser.",
        form=form3, script="t/fguide-list.js", scripts=("t/fguide-lib.js",),
        css=CSS_LIST, example={"sal": "1", "int": "1", "inv": "1", "regime": "old"},
        empty="Choose what applies to you to see your list.",
        out_title="Your checklist",
        related=["check-ais-and-form-26as", "pay-self-assessment-tax-before-filing", "claim-what-your-employer-missed",
                 "choose-the-cheaper-regime", "file-on-time-to-keep-old-regime", "reply-to-a-mismatch-notice",
                 "rectification-request", "claim-a-tds-refund"],
        assume="It gives a standard list for the situations you tick. Rules differ for companies, firms, trusts and "
               "unusual cases, and the portal’s menus change from time to time.",
        sections=[
            ("How to use it", ui.steps([
                ("Tick what applies", "Choose the situations that match your year. The list changes with what you tick."),
                ("Gather the documents", "Work down the first list. The small text says where to get each one."),
                ("Follow the steps", "Do them in order: the order matters, because checking the AIS comes before "
                                     "you choose the regime and file."),
                ("Know what to type where", f"The {A('itr-filing-guide', 'return filing guide')} turns your figures into a "
                                           "line-by-line checklist for ITR-1 or ITR-2."),
                ("Print or save it", "Use “Print or save as PDF” below the list. Ticks you make are kept in this "
                                     "browser and never sent anywhere.")])),
            ("Where things are on the e-filing portal", ui.table(
                ["What", "Where"],
                [["AIS and TIS", "Log in, then AIS (or e-File, Income Tax Return, View AIS). Give feedback with the “Optional” button on an entry."],
                 ["Form 26AS or Form 168", "e-File, Income Tax Returns, then View Form 26AS (up to 2025-26) or View ATS from tax year 2026-27."],
                 ["Bank account validation", "My Profile, then My Bank Account."],
                 ["Pay tax due", "e-File, e-Pay Tax, then choose self-assessment tax."],
                 ["File the return", "e-File, Income Tax Returns, File Income Tax Return."],
                 ["E-verify", "e-File, Income Tax Returns, e-Verify Return, or the link in the email after you file."]])),
            ("Common mistakes", ui.bullets([
                "Filing from Form 130 alone. Interest, dividends and share sales are in the AIS, not in Form 130.",
                "Not checking the TDS credit. If it is missing in Form 26AS, you can’t claim it.",
                "Leaving out the bank account check. A refund goes only to a validated account.",
                "Filing and forgetting to e-verify. A return that is not verified within 30 days is treated as invalid.",
                "Paying tax through the wrong challan. Self-assessment tax for tax year 2026-27 goes under that "
                "year and that type: in challan ITNS 280N, minor head 300 is self-assessment tax and 100 is advance "
                "tax (for 2025-26 income, choose assessment year 2026-27). A payment under the wrong head or year is "
                "not refunded through the portal: claim it in your return or ask your Assessing Officer. The CRN is "
                "valid for 15 days (e-filing portal, e-Pay Tax and ITNS 280N FAQs). Paid under the wrong assessment year or head? You can fix it yourself with Challan Correction on the e-filing portal, once per challan: the assessment year within 7 days of payment, the major or minor head within 30 days (challans for AY 2020-21 onward, minor heads 100, 300 and 400). After that, ask your Assessing Officer (e-filing portal, Challan Correction FAQs)."])),
            ("Questions", ui.faq([
                ("How long do I have to e-verify?", "30 days from filing, under a notification of 31 March 2024. If you "
                 "verify later, the return counts as filed on the day you verify, and a return never verified is treated "
                 "as invalid. A late-verification request can be made for a genuine delay."),
                ("Do I attach documents to the return?", "No. Returns are filed without attachments, but you must keep "
                 "the proofs in case the department asks for them."),
                ("What is the AIS and why come first?", "The Annual Information Statement lists the income the "
                 "department knows about, such as salary, interest, dividends and share sales. A mismatch between it "
                 "and your return can bring a notice, so check it first and give feedback on wrong entries."),
                ("Is Form 16 now Form 130?", "Yes, under the Income-tax Rules, 2026. Form 26AS is shown as Form 168 from "
                 "tax year 2026-27, though the portal still uses both names."),
                ("Which regime should I pick?", f"Work out your tax both ways with the "
                 f"{A('old-vs-new', 'old vs new regime calculator')}. With no business income you choose in the "
                 f"return, filed by the due date."),
            ])),
        ],
        sources=[
            ("Income Tax Department: e-verification and the 30-day timeline", f"{PORTAL}itr-v-faqs30-days-timeline-e-verification-returns"),
            ("Income Tax Department: My Bank Account (validation and refunds)", f"{PORTAL}my-bank-account"),
            ("Income Tax Department: e-Pay Tax", f"{PORTAL}e-pay-tax"),
            ("Income Tax Department: Challan Correction FAQs (assessment year within 7 days, head within 30 days, once per challan)", "https://www.incometax.gov.in/iec/foportal/help/ChallanCorrectionRequest-FAQ"),
            ("Income Tax Department: AIS and giving feedback", f"{PORTAL}ais-annual-information-statement"),
            ("Income Tax Department: Form 168 (earlier Form 26AS), annual tax statement", "https://www.incometaxindia.gov.in/tax-services/process-annual-tax-statement-e-filing-form-26as-form-168"),
            ("Income Tax Department: ITR-1 FAQs (documents to keep, e-verification)", f"{PORTAL}ITR1-FAQ"),
        ],
        verified=VERIFIED,
    )
    return [itr, heads, checklist]
