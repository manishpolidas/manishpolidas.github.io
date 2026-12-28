"""Engagement pages: the tax quiz (quiz/), tax myths and facts (myths/) and the tax diary (tips/, with an .ics file).
See _src/TOOLS.md. Every item below has a source: the break it links to carries its official references, and
the diary items carry their own. Facts were taken from the breaks data (checked 2026-12-08) and, for dates, the
tax calendar's sources (checked 2026-12-09)."""
import datetime as _dt
import re

from tools.tax_calendar import FA26, FA66, GSTR4, TDSR  # the same sources as the calendar

CHECKED = "2026-12-09"

# ---- sources (name, url) used by the diary ----
FAQ = ("Income-tax e-filing portal: return filing FAQs (Income-tax Act, 2025)",
       "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/%20income%20tax%20returns-faq")
RET = ("Income-tax e-filing portal: income tax returns", "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/income-tax-returns")
ADV = ("Income Tax Department: section 408, advance tax instalments", "https://www.incometaxindia.gov.in/w/section-408-6")
TDSFAQ = ("Income Tax Department: FAQs on tax deducted at source", "https://www.incometaxindia.gov.in/documents/d/guest/faqs-on-tax-deducted-source")
F130 = ("Income Tax Department: Form 130, the TDS certificate for salary", "https://www.incometaxindia.gov.in/documents/d/guest/form-no-130-1")
F121 = ("Income Tax Department: Form 121 FAQs", "https://www.incometaxindia.gov.in/documents/d/guest/form-121-faqs")
F124 = ("Income Tax Department: Form 124 FAQs", "https://www.incometaxindia.gov.in/documents/d/guest/form-124-faqs")
F128 = ("Income Tax Department: Form 128 FAQs", "https://www.incometaxindia.gov.in/documents/d/guest/form-128-faqs")
FASTDS = ("Income Tax Department: FAST-DS FAQs", "https://www.incometaxindia.gov.in/documents/81799/15520974/FAST-DS-FAQs.pdf")
CIRC7 = ("CBDT Circular 07/2026 (audit cases, tax year 2025-26 returns)", "https://www.incometaxindia.gov.in/documents/d/guest/circular-7-2026-pdf")
GSTHOME = ("GST portal", "https://www.gst.gov.in/")
ACT = ("Income-tax Act, 2025 on India Code", "https://www.indiacode.nic.in/")
BUDGET = ("Union Budget: Finance Bill and Memorandum", "https://www.indiabudget.gov.in/")


def b(slug, text=None):
    return ("b", slug, text)


def t(slug, text):
    return ("t", slug, text)


def p(slug, text):
    return ("p", slug, text)


# ======================================================================================================
# QUIZ: three rounds of ten. o = options, a = index of the one correct option, why = one line,
# link = the break or calculator that explains it.
# ======================================================================================================
QUIZ = [
    dict(name="The basics", blurb="Regimes, rebate, forms and dates that apply to everyone.", qs=[
        dict(q="You are a resident with only salary and choose the new regime for 2026-27. Up to what taxable income do you pay no tax at all?",
             o=["₹7 lakh", "₹10 lakh", "₹12 lakh", "₹15 lakh"], a=2,
             why="The 87A rebate of up to ₹60,000 cancels the tax up to ₹12 lakh of taxable income, which is ₹12.75 lakh of salary after the standard deduction.",
             link=b("rebate-87a-new-regime")),
        dict(q="You do nothing and tell nobody your choice. Which regime is used for your tax?",
             o=["The old regime", "The new regime", "Whichever gives the lower tax", "The one you used last year"], a=1,
             why="The new regime is the default. You have to choose the old one if you want it.",
             link=b("choose-the-cheaper-regime")),
        dict(q="How much standard deduction comes off your salary in the new regime?",
             o=["₹50,000", "₹75,000", "₹1,00,000", "₹1,50,000"], a=1,
             why="₹75,000 in the new regime and ₹50,000 in the old, with no bills or proof.",
             link=b("standard-deduction")),
        dict(q="Which law do you use for your tax for the year from 1 April 2026?",
             o=["The Income-tax Act, 1961", "The Income-tax Act, 2025", "The Finance Act, 2026 alone", "The GST Act"], a=1,
             why="The Income-tax Act, 2025 replaced the 1961 Act from 1 April 2026, and renumbered most sections: 80C is now section 123.",
             link=p("changes", "What changed in the law")),
        dict(q="What is the new name of Form 16, the TDS certificate your employer gives you for salary?",
             o=["Form 26AS", "Form 130", "Form 121", "Form 124"], a=1,
             why="Form 130 is the TDS certificate for salary. Form 26AS still exists, and Form 121 is the old 15G and 15H.",
             link=b("check-ais-and-form-26as")),
        dict(q="You are salaried with no business income. By which date should you file your return for tax year 2026-27?",
             o=["31 March 2027", "31 July 2027", "31 October 2027", "31 December 2027"], a=1,
             why="31 July 2027 for most salaried people and investors. Filing late costs a fee, and it takes the old regime away.",
             link=b("file-on-time-to-keep-old-regime")),
        dict(q="In the old regime, a resident under 60 pays no tax if taxable income is up to which amount, thanks to the 87A rebate?",
             o=["₹2.5 lakh", "₹5 lakh", "₹7 lakh", "₹12 lakh"], a=1,
             why="The old regime rebate is up to ₹12,500 and works up to ₹5 lakh. Go ₹1 over and the whole rebate is lost.",
             link=b("rebate-87a-old-regime")),
        dict(q="Where can you see the interest, dividends, share sales and TDS that the department has recorded against your PAN?",
             o=["Annual Information Statement (AIS)", "Form 130", "Your employer’s HR portal", "The return acknowledgement"], a=0,
             why="The AIS lists what the department knows. Check it, and Form 26AS, before you file, or a mismatch brings a notice.",
             link=b("check-ais-and-form-26as")),
        dict(q="You must pay advance tax if your tax for the year, after TDS, will be at least about how much?",
             o=["₹1,000", "₹10,000", "₹50,000", "₹1 lakh"], a=1,
             why="₹10,000 after TDS. Then you pay in instalments on 15 June, 15 September, 15 December and 15 March.",
             link=b("advance-tax")),
        dict(q="You file a return a day late and your income is ₹4.5 lakh, above the basic exemption. What is the late fee?",
             o=["Nothing", "₹1,000", "₹5,000", "₹10,000"], a=1,
             why="₹1,000 if income is up to ₹5 lakh and ₹5,000 above that, plus interest on any tax unpaid. Below the "
                 "exemption, with no other reason to file, you weren’t required to file and there is no fee.",
             link=b("belated-return-2025-26")),
    ]),
    dict(name="Your salary", blurb="Allowances, perks, retirement money and what changes between regimes.", qs=[
        dict(q="Which of these can you claim only in the old regime?",
             o=["Standard deduction", "HRA exemption", "Employer’s NPS contribution", "Tax-free gratuity"], a=1,
             why="HRA is fully taxed in the new regime. The standard deduction, your employer’s NPS and gratuity work in both.",
             link=b("hra-exemption")),
        dict(q="Which deduction still works in the new regime?",
             o=["Section 80C (now 123)", "Section 80D (now 126)", "Your employer’s NPS contribution (80CCD(2))", "Home-loan interest on the home you live in"], a=2,
             why="What your employer puts into your NPS comes off your income in both regimes: up to 14% of basic pay and DA in the new regime.",
             link=b("employer-nps-contribution")),
        dict(q="You retire from a private-sector job. How much gratuity is tax-free over your whole career?",
             o=["₹10 lakh", "₹20 lakh", "₹25 lakh", "All of it"], a=1,
             why="₹20 lakh for private-sector staff, and in full for government employees.",
             link=b("gratuity")),
        dict(q="You retire and your employer pays cash for unused leave. How much is tax-free for a private-sector employee?",
             o=["₹3 lakh", "₹10 lakh", "₹25 lakh", "₹50 lakh"], a=2,
             why="Up to ₹25 lakh over your career, covering all your employers together.",
             link=b("leave-encashment")),
        dict(q="From April 2026, how much of a meal voucher is tax-free per meal, if it can be used only to buy food?",
             o=["₹50", "₹100", "₹200", "₹500"], a=2,
             why="The limit went up from ₹50 to ₹200 a meal, in both regimes.",
             link=b("meal-vouchers")),
        dict(q="Your employer gives you gift vouchers worth ₹16,000 in the year. How much of it is taxed as salary?",
             o=["Nothing", "₹1,000", "₹16,000", "Half of it"], a=2,
             why="Gifts are tax-free only if they add up to less than ₹15,000 a year. At ₹15,000 or more the whole amount is taxed.",
             link=b("gifts-from-your-employer")),
        dict(q="Your employer deducts professional tax from your salary. Can you deduct it from taxable salary in the new regime?",
             o=["Yes, up to ₹2,500", "Yes, in full", "No, only in the old regime", "No, it is never deductible"], a=2,
             why="The deduction, at most ₹2,500 a year, is for the old regime only.",
             link=b("professional-tax-deduction")),
        dict(q="Leave travel allowance (LTA) is tax-free for how many journeys in a block of four years?",
             o=["One", "Two", "Four", "One every year"], a=1,
             why="Two journeys within India in each four-year block, in the old regime. The current block runs from 2026 to 2029.",
             link=b("leave-travel-allowance")),
        dict(q="You get a big lump of salary arrears for earlier years. Which provision stops it pushing you into a higher slab?",
             o=["Section 89 relief (now section 157)", "The 87A rebate", "Section 80C", "The standard deduction"], a=0,
             why="Relief for arrears taxes the lump as if you had been paid in the years it belongs to. File the form first, or you get no relief.",
             link=b("relief-for-salary-arrears")),
        dict(q="The old-regime limit for 80C, which covers PPF, ELSS, EPF and tuition fees together, is how much a year?",
             o=["₹50,000", "₹1 lakh", "₹1.5 lakh", "₹2 lakh"], a=2,
             why="₹1.5 lakh for everything on the list together, in the old regime only. Many people fill it with EPF alone.",
             link=b("section-80c")),
    ]),
    dict(name="Investing and filing", blurb="Gains, losses, extra deductions and fixing a return.", qs=[
        dict(q="You sell listed shares you held for 3 years. After the first ₹1.25 lakh of long-term gains in the year, what is the tax rate?",
             o=["10%", "12.5%", "20%", "30%"], a=1,
             why="12.5% on long-term gains above ₹1.25 lakh a year, in both regimes.",
             link=b("ltcg-exemption-on-shares")),
        dict(q="You sell listed shares after 8 months at a profit. What is the tax rate on the gain?",
             o=["12.5%", "15%", "20%", "Your slab rate"], a=2,
             why="Short-term gains on listed shares and equity funds are taxed at 20%. After 12 months they become long-term.",
             link=b("long-term-holding-periods")),
        dict(q="After how many months does a listed share count as long-term?",
             o=["6", "12", "24", "36"], a=1,
             why="12 months for listed shares and equity funds. Land, buildings and unlisted shares need 24.",
             link=b("long-term-holding-periods")),
        dict(q="How are crypto gains taxed?",
             o=["Like shares, 12.5% after a year", "At your slab rate", "At a flat 30%, with no set-off of losses", "They are tax-free under ₹50,000"], a=2,
             why="30% flat, with no deduction other than the cost, and a loss on one coin can’t be set off against gains elsewhere.",
             link=t("crypto-tax-calculator", "Crypto tax calculator")),
        dict(q="Which of these needs the old regime?",
             o=["₹50,000 extra for your own NPS contribution (80CCD(1B))", "₹75,000 standard deduction", "Employer’s NPS contribution", "Tax-free gratuity"], a=0,
             why="The extra ₹50,000 for your own NPS is old regime only. Your employer’s contribution works in both.",
             link=b("nps-extra-50000")),
        dict(q="You filed your 2025-26 return and found a mistake. What is the last date to file a revised return?",
             o=["31 July 2026", "31 December 2026", "31 March 2027", "31 July 2027"], a=2,
             why="31 March 2027, three months longer than before. After 31 December a late fee applies.",
             link=b("revised-return-2025-26")),
        dict(q="You missed the 2025-26 deadline. What is the last day for a belated return for that year?",
             o=["31 August 2026", "31 October 2026", "31 December 2026", "31 March 2027"], a=2,
             why="31 December 2026, with a late fee and interest on any tax due. After that only an updated return is possible.",
             link=b("belated-return-2025-26")),
        dict(q="A loss on shares can be carried forward for up to how many years, if you report it in a return filed on time?",
             o=["2", "4", "8", "As long as you like"], a=2,
             why="Eight years. A late return loses the carry-forward.",
             link=b("carry-forward-losses")),
        dict(q="Which interest does not qualify for the ₹10,000 deduction on savings interest (80TTA)?",
             o=["Savings account at a bank", "Savings account at the post office", "Fixed deposit", "Savings account at a co-operative bank"], a=2,
             why="Fixed and recurring deposit interest is excluded. And the deduction is for the old regime, for residents under 60.",
             link=b("savings-interest-80tta")),
        dict(q="You left some income out of a return from an earlier year. What can an updated return do?",
             o=["Lower your tax", "Raise a refund", "Declare the missed income, with 25% to 70% extra tax", "Add a loss to carry forward"], a=2,
             why="An updated return can only add income and tax, up to four years after the assessment year ends. It can’t reduce tax or add a loss.",
             link=b("updated-return")),
    ]),
]

# ======================================================================================================
# MYTHS: (group, id, myth, fact, why, link). The fact is one sentence. Sources come from the break each
# links to (its official references). None repeats the claims already on the home page (data/myths.py).
# ======================================================================================================
GROUPS = [("salary", "Salary"), ("savings", "Savings"), ("filing", "Filing"), ("investing", "Investing"),
          ("property", "Property"), ("business", "Business and GST"), ("nri", "NRIs"), ("family", "Family")]

MYTHS = [
    # ---- salary ----
    ("salary", "hra-new-regime", "You can still claim HRA in the new regime.",
     "HRA is fully taxed in the new regime; the exemption works only in the old one.",
     "The exemption is a deduction, and the new regime drops almost all of them. The new regime’s lower slab rates are what you get in exchange.",
     b("hra-exemption"), t("hra-calculator", "HRA calculator")),
    ("salary", "hra-own-home", "You can claim HRA for a house you own and live in.",
     "HRA exemption is for rent you pay; you cannot claim it for your own house.",
     "You can’t pay rent to yourself. A home you live in can earn you home-loan interest relief instead, in the old regime.",
     b("hra-exemption"), None),
    ("salary", "professional-tax-new", "Professional tax comes off your salary in the new regime too.",
     "Professional tax, at most ₹2,500 a year, is deductible only in the old regime.",
     "Only the standard deduction and a few others survive in the new regime. Delhi, Haryana, Rajasthan and Uttar Pradesh don’t levy it at all.",
     b("professional-tax-deduction"), None),
    ("salary", "standard-deduction-bills", "You need bills to claim the standard deduction.",
     "The standard deduction of ₹75,000 (new regime) or ₹50,000 (old) needs no bills, no proof and no declaration.",
     "It is a flat amount that replaced the old transport and medical allowances, so nothing needs to be shown.",
     b("standard-deduction"), None),
    ("salary", "gift-voucher-15000", "Gift vouchers from your employer are tax-free up to ₹15,000, and only the excess is taxed.",
     "Gifts are tax-free only if they add up to less than ₹15,000 in the year; at ₹15,000 or more the whole amount is taxed.",
     "The limit is a cliff, not a slab. Cash gifts and cash bonuses are always taxed.",
     b("gifts-from-your-employer"), None),
    ("salary", "meal-voucher-50", "Meal vouchers are tax-free only up to ₹50 a meal.",
     "From April 2026 the limit is ₹200 a meal, in both regimes, for meals or vouchers usable only on food.",
     "The ₹50 figure is old and still circulates in payroll notes. Cash meal allowance paid with your salary is still fully taxed.",
     b("meal-vouchers"), None),
    ("salary", "gratuity-all", "All the gratuity you get is tax-free.",
     "Gratuity is tax-free up to a formula amount, at most ₹20 lakh over your career, for private-sector staff, and in full for government employees.",
     "The limit covers your whole career, less any gratuity already exempted. Gratuity paid while you are still in the job is taxed.",
     b("gratuity"), t("gratuity-calculator", "Gratuity calculator")),
    ("salary", "leave-encashment-in-job", "Cash for unused leave is tax-free whenever you get it.",
     "The ₹25 lakh exemption is for leave cash paid when you retire or resign, not for leave encashed while you carry on working.",
     "Leave cash in the middle of a job is part of your salary and taxed like it.",
     b("leave-encashment"), t("leave-encashment-calculator", "Leave encashment calculator")),
    ("salary", "lta-every-year", "LTA is tax-free every year you travel.",
     "LTA covers two journeys within India in each four-year block, and only in the old regime.",
     "A trip that includes a foreign country doesn’t qualify, even for the Indian leg. The current block runs from 2026 to 2029.",
     b("leave-travel-allowance"), None),
    ("salary", "employer-nps-old", "Your employer’s NPS contribution helps only in the old regime.",
     "It comes off your income in both regimes: up to 14% of basic pay and DA in the new regime and 10% in the old.",
     "It is the one big deduction the new regime keeps. The money is locked until 60, which is the catch.",
     b("employer-nps-contribution"), t("employer-nps-calculator", "Employer NPS calculator")),
    ("salary", "arrears-one-go", "Salary arrears are simply added to this year’s income, and you can do nothing about it.",
     "Section 89 relief (now section 157) taxes the arrears as if you had been paid in the years they belong to.",
     "Without the form the department adds the lump to this year and sends a notice later. Relief only helps if earlier years were taxed at lower rates.",
     b("relief-for-salary-arrears"), t("salary-arrears-relief-calculator", "Salary arrears relief calculator")),
    ("salary", "employer-epf-always-free", "Your employer’s EPF contribution is never taxed.",
     "It is tax-free only while employer EPF, NPS and superannuation payments for you total ₹7.5 lakh a year or less.",
     "Large employer NPS contributions are what usually push people over. Taking EPF out before five years of service can make the employer’s share taxable.",
     b("employer-pf-contribution"), None),

    # ---- savings ----
    ("savings", "fd-80tta", "FD interest gets the ₹10,000 savings interest deduction.",
     "The 80TTA deduction covers savings accounts only; fixed and recurring deposit interest is excluded, and it works only in the old regime.",
     "The words “interest on deposits” sound wide, but the Act leaves out time deposits.",
     b("savings-interest-80tta"), None),
    ("savings", "senior-80ttb-new", "Senior citizens get the ₹50,000 interest deduction in the new regime too.",
     "The ₹50,000 deduction (80TTB) is old regime only; the new regime has no extra deduction for a senior’s interest.",
     "Seniors’ extras are mostly deductions, and the new regime removed deductions.",
     b("deposit-interest-for-seniors-80ttb"), t("senior-citizen-tax-calculator", "Senior citizen tax calculator")),
    ("savings", "ppf-taxed", "PPF interest is taxable income.",
     "PPF interest and the maturity amount are tax-free in both regimes.",
     "Only the ₹1.5 lakh deposit deduction is limited to the old regime; the tax-free returns are not.",
     b("ppf"), t("ppf-calculator", "PPF calculator")),
    ("savings", "epf-interest-free", "EPF interest is tax-free however much you put in.",
     "Interest is tax-free only on your contributions up to ₹2.5 lakh a year; interest on the rest is taxed.",
     "A high salary with a large voluntary PF is how people cross the line.",
     b("epf-and-vpf"), t("epf-calculator", "EPF calculator")),
    ("savings", "elss-no-lockin", "ELSS is as free to sell as any mutual fund.",
     "ELSS funds have a three-year lock-in, and gains above ₹1.25 lakh a year are taxed at 12.5%.",
     "The lock-in is the shortest among 80C options, which is why people forget it exists.",
     b("elss"), t("elss-calculator", "ELSS calculator")),
    ("savings", "nps-fully-free", "NPS money is entirely tax-free when you retire.",
     "Of the lump sum at retirement only 60% of the corpus is tax-free in both regimes; the pension from an annuity is taxed as income.",
     "The tax-free lump sum is a share of the corpus, not all of it.",
     b("nps-lump-sum-at-60"), t("nps-calculator", "NPS calculator")),
    ("savings", "no-80c-new", "Section 80C works in the new regime too.",
     "The ₹1.5 lakh limit of 80C (now section 123) is for the old regime; the new regime has none.",
     "Many people keep investing under 80C out of habit; the tax return gives no benefit for it in the new regime.",
     b("section-80c"), t("old-vs-new", "Old vs new regime")),
    ("savings", "tds-final", "Tax deducted at source (TDS) on your interest is your final tax.",
     "TDS is a credit against your tax: if your slab rate is higher you pay the rest, and if it is lower you claim the extra back when you file.",
     "The bank deducts at a standard rate without knowing your other income. Refund interest of 0.5% a month runs from 1 April if you file on time.",
     b("claim-a-tds-refund"), t("refund-estimator", "Refund estimator")),
    ("savings", "senior-tds-no-tax", "If the bank cuts no TDS on a senior’s interest, the interest is tax-free.",
     "No TDS only means the bank does not deduct until interest tops ₹1 lakh a year; the interest is still part of your income.",
     "TDS is a collection method, not an exemption. A Form 15H given when your tax is not nil can bring a penalty.",
     b("tds-on-interest-for-seniors-above-1-lakh"), t("form-15g-15h-checker", "Form 15G and 15H checker")),

    # ---- filing ----
    ("filing", "revise-31-dec", "A revised return must be filed by 31 December.",
     "For 2025-26 you can revise until 31 March 2027; after 31 December a late fee applies.",
     "The limit was 31 December before and many websites still say so.",
     b("revised-return-2025-26"), t("revised-return-checker", "Revised return checker")),
    ("filing", "regime-final", "The regime you told your employer in April is final.",
     "Your employer’s choice only sets the monthly TDS; with no business income you can choose either regime again in your return.",
     "The final choice is made in the return, so you can correct a wrong guess.",
     b("choose-the-cheaper-regime"), t("old-vs-new", "Old vs new regime")),
    ("filing", "late-old-regime", "You can file late and still choose the old regime.",
     "With no business income, the old regime is available only in a return filed by the due date, 31 July.",
     "A late return is processed in the new regime, so HRA, 80C and the rest are lost.",
     b("file-on-time-to-keep-old-regime"), None),
    ("filing", "late-no-tax-no-fee", "A late return costs nothing if you owe no tax.",
     "The late fee is ₹1,000 if your income is up to ₹5 lakh and ₹5,000 above that, whether or not you owe tax, plus interest on any tax unpaid. Only someone who wasn’t required to file at all pays no fee.",
     "The fee is for filing late, not for the tax. A late return also loses the carry-forward of losses.",
     b("belated-return-2025-26"), t("late-filing-fee-calculator", "Late filing fee calculator")),
    ("filing", "losses-no-report", "If you owe no tax, there is no need to report a loss.",
     "Losses carry forward for up to eight years only if you report them in a return filed on time.",
     "A loss has no value for tax this year, so it is easy to skip. It saves tax later.",
     b("carry-forward-losses"), None),
    ("filing", "missed-income-penalty", "Income left out of an earlier return can only bring a penalty.",
     "An updated return lets you declare it up to four years after the assessment year ends, paying 25% to 70% extra on the tax and interest.",
     "That is far less than a penalty after a notice. It can’t lower your tax or add a loss.",
     b("updated-return"), t("updated-return-calculator", "Updated return calculator")),
    ("filing", "ignore-143-1", "You can ignore a letter saying the department plans to adjust your return.",
     "You have 30 days to reply online; miss them and the adjustment is made without your side being heard.",
     "A good reply can stop the extra tax before it is charged.",
     b("reply-to-a-mismatch-notice"), t("intimation-143-1-checker", "Intimation checker")),
    ("filing", "rectify-new-return", "If processing got your return wrong, you file a fresh return.",
     "Ask for rectification on the e-filing portal; you have four years from the end of the financial year of the order.",
     "A fresh return does not fix a processed one. Rectification covers only mistakes obvious from the record.",
     b("rectification-request"), None),
    ("filing", "form-130-complete", "Form 130 (Form 16) shows all your income, so it is enough to file with.",
     "Form 130 shows only your salary and the TDS on it; interest, dividends and share sales show in the AIS.",
     "Income in the AIS that you leave out of your return triggers an automatic notice.",
     b("check-ais-and-form-26as"), t("form-16-reader", "Form 130 (Form 16) reader")),
    ("filing", "refund-automatic", "If extra tax was deducted, a refund arrives on its own.",
     "A refund comes only when you file a return; you also need a pre-validated bank account.",
     "TDS is paid to the department in your name, and a return is the only way to claim it back.",
     b("claim-a-tds-refund"), t("refund-estimator", "Refund estimator")),

    # ---- investing ----
    ("investing", "ltcg-all-free", "Long-term gains on shares are tax-free.",
     "Only the first ₹1.25 lakh of long-term gains a year is tax-free; above it the rate is 12.5%.",
     "Before 2018 long-term gains were tax-free, and the memory lingers.",
     b("ltcg-exemption-on-shares"), t("share-capital-gains-calculator", "Share capital gains calculator")),
    ("investing", "lt-loss-st-gain", "A long-term loss can reduce your short-term gains.",
     "Short-term losses can be set off against any capital gain, but long-term losses only against long-term gains.",
     "The rule runs one way. Plan which losses to book before 31 March with that in mind.",
     b("tax-loss-harvesting"), t("tax-loss-harvesting-calculator", "Tax-loss harvesting calculator")),
    ("investing", "switch-not-sale", "Switching from one mutual fund to another is not a sale.",
     "A switch is a sale and a fresh purchase: it can create a taxable gain and restarts the holding period.",
     "Your money stays with the same fund house, so it feels like moving money within one account.",
     b("long-term-holding-periods"), t("mutual-fund-tax-calculator", "Mutual fund tax calculator")),
    ("investing", "debt-fund-indexation", "Debt funds still give indexation after three years.",
     "Debt fund units bought from 1 April 2023 are taxed at your slab rate however long you hold them, and older units lost indexation in July 2024.",
     "Indexation went with the change in capital gains rules on 23 July 2024.",
     b("indexation-on-debt-funds"), None),
    ("investing", "buyback-dividend", "Money from a share buyback is taxed as a dividend.",
     "From 2026-27 buyback money is a capital gain, taxed only on what you gain over your cost.",
     "From October 2024 to March 2026 buybacks were taxed as dividends, with the cost carried as a capital loss.",
     b("buyback-taxed-as-capital-gains"), None),
    ("investing", "fo-loss-lapse", "An F&O loss disappears at the end of the year.",
     "A futures and options loss carries forward for eight years if your return is filed on time.",
     "It is a business loss, so it behaves differently from a capital loss.",
     b("set-off-fo-losses"), t("fo-tax-calculator", "F&O tax calculator")),
    ("investing", "intraday-8-years", "Intraday losses also carry forward for eight years.",
     "Intraday share trading is speculative: its losses offset only speculative gains, and carry forward for four years.",
     "Only non-speculative business losses, such as F&O, get eight years.",
     b("set-off-fo-losses"), t("intraday-tax-calculator", "Intraday tax calculator")),
    ("investing", "esop-tax-at-sale", "ESOPs and RSUs are taxed only when you sell the shares.",
     "They are taxed as salary when you get the shares; tax on any later gain is separate.",
     "At an eligible startup the payment can wait up to five years, but the income still belongs to the year of exercise.",
     b("hold-esop-shares-for-long-term-rates"), t("esop-tax-calculator", "ESOP tax calculator")),
    ("investing", "chit-fund-dividend-tax-free", "Chit fund dividends are always tax-free.",
     "Not safely: tribunals have taken both views on whether a chit dividend is taxable, and the cautious way is to report any net gain.",
     "The mutuality argument, that a group cannot profit from itself, is untested for a plain subscriber. Treat “always tax-free” and “always taxable” as overstatements.",
     b("chit-fund-gain-reporting"), t("chit-fund-tax-guide", "Chit fund tax guide")),
    ("investing", "listed-24-months", "You need to hold listed shares for 24 months for long-term rates.",
     "Listed shares and equity funds turn long-term after 12 months; 24 months is for property, physical gold and unlisted shares.",
     "The 24-month rule applied to listed shares only before 2018.",
     b("long-term-holding-periods"), None),
    ("investing", "pre-2018-full-gain", "Shares bought before February 2018 are taxed on the full gain from your purchase price.",
     "For shares bought before 1 February 2018, your cost is the higher of what you paid and the 31 January 2018 price.",
     "Gains made up to January 2018 stay untaxed. The 2018 value can’t create a loss.",
     b("shares-bought-before-february-2018"), None),

    # ---- property ----
    ("property", "indexation-always", "Property gains always get indexation.",
     "A resident who bought land or a building before 23 July 2024 pays the lower of 12.5% without indexation and 20% with it; buy later and indexation is gone.",
     "Indexation was removed for sales after 23 July 2024, with a choice kept for older property.",
     b("indexation-choice-on-property"), t("property-capital-gains-calculator", "Property capital gains calculator")),
    ("property", "54-sale-price", "To save tax under section 54 you must reinvest the whole sale price.",
     "You only need to reinvest the gain, up to ₹10 crore, within 1 year before or 2 years after the sale (3 years to build).",
     "Sell the new house within three years and the exempt gain is taxed after all.",
     b("section-54-new-house"), t("capital-gains-exemption-calculator", "Capital gains exemption calculator")),
    ("property", "home-loan-new-regime", "Home-loan interest on the home you live in saves tax in the new regime.",
     "Up to ₹2 lakh of interest on a home you live in is a deduction in the old regime only.",
     "For a let-out home the interest counts in both regimes, but a loss can’t be set off against other income in the new regime.",
     b("home-loan-interest-24b"), t("home-loan-tax-calculator", "Home loan tax calculator")),
    ("property", "rent-repairs-actual", "You can deduct what you actually spend on repairs from rent.",
     "From the rent you receive, after municipal taxes, a flat 30% is deducted for repairs and upkeep, whatever you spend.",
     "The flat 30% replaces actual repairs. You can’t claim both.",
     b("30-percent-deduction-on-rent"), t("rental-income-tax-calculator", "Rental income tax calculator")),
    ("property", "joint-loan-one-claim", "Only one person can claim the tax benefit on a joint home loan.",
     "When two co-owners are both borrowers and both pay the EMIs, each claims up to ₹2 lakh of interest and ₹1.5 lakh of principal in the old regime.",
     "A co-borrower who isn’t a co-owner gets nothing.",
     b("joint-home-loan"), None),
    ("property", "inherited-from-date", "On an inherited property, your cost and holding period start on the day you inherit it.",
     "Your cost is what the previous owner paid and their years of holding count as yours, so the gain is usually long-term.",
     "Inheriting is not a transfer, so nothing resets.",
     b("inherited-property"), None),
    ("property", "farmland-all-free", "All agricultural land is exempt when you sell it.",
     "Only land outside municipal limits and beyond a set distance from towns is exempt; farmland near a town is a capital asset.",
     "Farmland inside or near a town is taxed even if it is still farmed.",
     b("rural-agricultural-land"), None),
    ("property", "pre-construction-lost", "Interest paid before you get possession is lost.",
     "It is deducted in five equal parts, starting the year the home is finished or bought.",
     "Nothing is deductible until construction is complete, so keep the lender’s statements.",
     b("pre-construction-interest"), None),

    # ---- business and GST ----
    ("business", "presumptive-no-return", "On presumptive tax you don’t need to file a return.",
     "You still file a return; presumptive tax only lets you declare a fixed share of receipts and skip books.",
     "Doctors, lawyers and other listed professionals with receipts up to ₹75 lakh can declare half as profit.",
     b("presumptive-tax-for-professionals"), t("presumptive-tax-calculator", "Presumptive tax calculator")),
    ("business", "gst-from-rupee-one", "Every business must register for GST from the first rupee.",
     "No registration is needed inside your state until turnover crosses ₹20 lakh for services or, in most states, ₹40 lakh for goods.",
     "Selling goods to other states usually needs registration from the start.",
     b("gst-registration-threshold"), t("gst-registration-checker", "GST registration checker")),
    ("business", "export-free-gst", "Exporting services is free of GST without any paperwork.",
     "You file a Letter of Undertaking (LUT) each financial year before the first export invoice, or pay IGST and wait for a refund.",
     "If payment doesn’t come in within a year of the invoice, you pay the IGST with interest.",
     b("export-services-under-lut"), t("gst-export-checker", "GST export checker")),
    ("business", "composition-itc", "A composition scheme taxpayer can claim input tax credit.",
     "In the composition scheme you pay 1% of turnover (6% for services) and get no input tax credit.",
     "It suits businesses that sell mostly to consumers.",
     b("gst-composition-scheme"), t("gst-composition-calculator", "GST composition calculator")),
    ("business", "itc-every-purchase", "You get input tax credit on every business purchase.",
     "Food and drink, most cars, club memberships and other blocked items get no credit, and unpaid invoices lose it after 180 days.",
     "The credit is limited to purchases that fit the Act’s conditions.",
     b("gst-input-tax-credit"), t("gst-itc-calculator", "GST input tax credit calculator")),
    ("business", "msme-pay-late", "You can pay small suppliers whenever you like.",
     "Pay registered micro and small suppliers within the agreed time, at most 45 days; a bill overdue at 31 March isn’t deductible until you pay it.",
     "Suppliers who are traders aren’t covered, even with Udyam registration.",
     b("pay-msme-suppliers-within-45-days"), t("msme-payment-tracker", "MSME payment tracker")),
    ("business", "tds-wait-refund", "If clients deduct too much TDS from your fees, you can only wait for the refund.",
     "You can apply for a lower or nil deduction certificate in Form 128, the old Form 13.",
     "It lowers TDS, not tax, so pay any tax still due as advance tax.",
     b("lower-tds-certificate"), t("freelancer-tax-calculator", "Freelancer tax calculator")),

    # ---- NRIs ----
    ("nri", "nro-free", "An NRI’s NRO interest is tax-free.",
     "NRE and FCNR interest is tax-free for an NRI; NRO interest is taxed, with TDS of 30% plus cess.",
     "All three look like “NRI accounts”, but only NRE and FCNR are exempt.",
     b("nre-and-fcnr-interest"), t("nre-nro-calculator", "NRE vs NRO calculator")),
    ("nri", "nre-after-return", "NRE interest stays tax-free after you return to India.",
     "Once you are back for good, NRE interest is taxable; FCNR deposits stay tax-free to maturity while you are RNOR.",
     "The exemption belongs to your status as a non-resident, not to the account.",
     b("nre-and-fcnr-interest"), t("rnor-calculator", "RNOR calculator")),
    ("nri", "nri-tds-gain", "When an NRI sells property, the buyer deducts TDS only on the gain.",
     "The buyer deducts TDS on the whole price at the capital gains rate unless you get a lower deduction certificate.",
     "A certificate cuts it to the tax actually due on your gain. Apply as soon as the sale is agreed.",
     b("lower-tds-when-an-nri-sells-property"), t("nri-property-tds-calculator", "NRI property TDS calculator")),
    ("nri", "return-fully-taxed", "The year you return to India, all your world income is taxed here.",
     "For usually two, sometimes three, years you can be resident but not ordinarily resident, and income earned abroad stays out of Indian tax.",
     "Status is worked out afresh each year, so recheck it before you plan a sale.",
     b("rnor-status-on-return"), t("residential-status-calculator", "Residential status calculator")),
    ("nri", "double-tax", "Income taxed abroad is taxed again in India with no relief.",
     "Tax treaties and the foreign tax credit stop the same income being fully taxed twice, if you file the credit form with your return.",
     "The credit can’t exceed the Indian tax on the same income.",
     b("dtaa-relief-and-foreign-tax-credit"), t("foreign-tax-credit-calculator", "Foreign tax credit calculator")),
    ("nri", "nri-indexation", "NRIs get the same indexation choice as residents on property.",
     "NRIs don’t get the choice: they pay 12.5% without indexation.",
     "Only a resident who bought before 23 July 2024 can pick the lower of the two methods.",
     b("indexation-choice-on-property"), None),

    # ---- family ----
    ("family", "gift-brother-50000", "A gift of more than ₹50,000 from your brother is taxable.",
     "Gifts from relatives are not taxed, whatever the amount; the ₹50,000 limit is for gifts from people who aren’t relatives.",
     "Above ₹50,000 from a non-relative the whole amount is taxed, not just the excess. Cash of ₹2 lakh or more from one person in a day draws a penalty.",
     b("gifts-from-relatives"), t("gift-tax-calculator", "Gift tax calculator")),
    ("family", "in-laws-80d", "Premiums for your parents-in-law count for your 80D.",
     "Your 80D covers you, your spouse, your children and your own parents; parents-in-law don’t count.",
     "Your spouse can claim for their own parents on their own return.",
     b("parents-health-insurance-80d"), t("health-insurance-80d-calculator", "80D calculator")),
    ("family", "80d-per-person", "The 80D limit is per family member.",
     "The limit of ₹25,000 (₹50,000 for a senior) covers you, your spouse and your children together; your parents have a separate limit on top.",
     "Premium for a senior counts only if they are 60 or older and resident in India.",
     b("health-insurance-80d"), None),
    ("family", "child-income-yours", "A child’s income is not your income.",
     "A minor child’s income from investments is added to the parent who earns more, with ₹1,500 exempt for each child in the old regime.",
     "A child’s own earnings from work, skill or talent are not clubbed, and nor is the income of a child with a disability.",
     b("minor-child-income-1500"), t("child-income-clubbing-calculator", "Child income clubbing calculator")),
    ("family", "80e-cap", "Education loan interest is deductible only up to a cap.",
     "All the interest on a loan for higher studies comes off income for up to eight years, with no cap, in the old regime.",
     "Only interest counts, not principal. The person who took the loan claims it.",
     b("education-loan-interest-80e"), t("education-loan-80e-calculator", "Education loan 80E calculator")),
    ("family", "senior-new-exemption", "Seniors get a higher tax-free limit in the new regime.",
     "The new regime has no age-based limit; the ₹3 lakh (60 and over) and ₹5 lakh (80 and over) limits are for the old regime.",
     "Only residents get the higher old-regime limit.",
     b("higher-basic-exemption-for-seniors"), t("senior-citizen-tax-calculator", "Senior citizen tax calculator")),
    ("family", "senior-advance-tax", "Seniors must pay advance tax like everyone else.",
     "A resident aged 60 or more with no business or professional income pays no advance tax.",
     "Any business or professional income, however small, and the exemption is lost. Interest for filing late still applies to tax left unpaid.",
     b("no-advance-tax-for-seniors"), t("advance-tax-calculator", "Advance tax calculator")),
]

# ======================================================================================================
# DIARY: (iso, kind, who, title, what, link, src)
#   kind "due"   = a date set by law or a notice;  "usual" = usual date, confirm;  "yours" = set by your
#   employer or bank;  "todo" = suggested timing (the date is where it falls in the .ics file).
#   who: all sal inv biz gst senior nri
# ======================================================================================================
DIARY = [
    # ---- April 2026 ----
    ("2026-04-01", "yours", ["sal", "senior"], "New tax year: tell your employer your regime",
     "Tax year 2026-27 starts under the Income-tax Act, 2025. Give your employer your choice of regime and, in the old regime, your rent and planned investments (Form 124). It only sets the monthly TDS: you can change regime in your return.",
     b("choose-the-cheaper-regime", "Choose the cheaper regime"), F124),
    ("2026-04-02", "todo", ["sal", "senior", "inv"], "Give your bank a fresh Form 121 if your tax will be nil",
     "Form 121 (the old 15G and 15H) is needed each year to stop TDS on interest. Give it to each bank and post office before they deduct.",
     b("form-15g-15h", "Stop TDS with Form 121"), F121),
    ("2026-04-06", "todo", ["sal"], "Ask HR about tax-free parts of your pay",
     "Meal vouchers up to ₹200 a meal, employer NPS and gifts under ₹15,000 work in both regimes. Ask at the start of the year, when pay is restructured.",
     b("restructure-your-ctc", "Restructure your CTC"), ACT),
    ("2026-04-07", "due", ["biz"], "Deposit TCS for March",
     "Tax collected at source in March is deposited by 7 April. TDS for March is due on 30 April.",
     None, TDSFAQ),
    ("2026-04-10", "todo", ["sal", "inv"], "Start your SIP or PPF for the year with a spread, not a March rush",
     "In the old regime, spread your 80C money over the year: it is easier than finding ₹1.5 lakh on 31 March. In the new regime there is no 80C, so invest for your goals.",
     b("section-80c", "Section 80C (now 123)"), ACT),
    ("2026-04-30", "usual", ["biz"], "Deposit TDS for March",
     "TDS deducted in March is deposited by 30 April, not the 7th.", None, TDSFAQ),
    ("2026-06-30", "usual", ["gst"], "Composition scheme annual return (GSTR-4) for 2025-26",
     "Composition taxpayers file the annual return for the year just ended.",
     b("gst-composition-scheme", "GST composition scheme"), GSTR4),

    # ---- May 2026 ----
    ("2026-05-08", "todo", ["sal"], "Check your first payslips against your declaration",
     "Check that your employer cut TDS in the regime you chose, and counted your HRA, NPS and other parts. A wrong guess is easy to fix now.",
     t("payslip-checker", "Payslip checker"), ACT),
    ("2026-05-15", "todo", ["biz", "inv"], "Estimate this year’s income to plan advance tax",
     "Add up what you expect to earn from business, interest, rent and gains, and see if you will owe ₹10,000 or more after TDS.",
     t("advance-tax-calculator", "Advance tax calculator"), ADV),
    ("2026-05-31", "usual", ["biz"], "Quarterly TDS return for January to March",
     "Employers and anyone who deducted TDS file the return for the quarter.", None, TDSFAQ),

    # ---- June 2026 ----
    ("2026-06-15", "usual", ["sal", "senior"], "Employers issue Form 16 for 2025-26",
     "Your employer gives you Form 16 for 2025-26 by mid-June (the certificate is called Form 130 from tax year 2026-27). Compare it with your payslips, Form 26AS and the AIS before you file.",
     b("check-ais-and-form-26as", "Check your AIS and Form 26AS"), F130),
    ("2026-06-15", "due", ["inv", "biz", "nri", "sal"], "First advance tax instalment, 15%",
     "Pay 15% of your tax for 2026-27 if it will be ₹10,000 or more after TDS. A salaried person with no other income usually owes nothing here. Resident seniors with no business income need not pay advance tax.",
     b("advance-tax", "How advance tax works"), ADV),
    ("2026-06-20", "todo", ["biz"], "Freelancers: apply for a lower TDS certificate",
     "If clients deduct 10% but your tax will be lower, apply in Form 128. Approval takes time, so early is better.",
     b("lower-tds-certificate", "Lower TDS certificate"), F128),

    # ---- July 2026 ----
    ("2026-07-10", "todo", ["sal", "inv"], "Pre-filing check: AIS, Form 16 and capital gains statements",
     "Match your Form 16 to Form 26AS and the AIS, and get your mutual fund and broker capital gains statements. Raise any mismatch before you file.",
     t("pre-filing-checklist", "Pre-filing checklist"), ACT),
    ("2026-07-31", "due", ["sal", "inv", "senior", "nri"], "Last day to file the return for 2025-26 (ITR-1 and ITR-2)",
     "For income earned in 2025-26. With no business income, file by 31 July to keep the choice of the old regime. Pay any tax due before you file, and e-verify the return on the portal.",
     b("file-on-time-to-keep-old-regime", "File on time to keep the old regime"), FAQ),
    ("2026-07-31", "due", ["biz"], "Quarterly TDS return for April to June",
     "Due for employers and others who deducted TDS.", None, TDSR),
    ("2026-07-31", "usual", ["sal", "inv", "nri"], "Foreign tax credit and arrears relief forms: file before your return",
     "If you claim credit for tax paid abroad or relief for salary arrears in your 2025-26 return (Form 67 and Form 10E; from tax year 2026-27, Form 44 and Form 39), file the form on the portal before you submit your return.",
     b("relief-for-salary-arrears", "Relief for salary arrears"), RET),

    # ---- August 2026 ----
    ("2026-08-16", "due", ["sal", "inv", "nri"], "FAST-DS 2026 opens for foreign assets you did not report",
     "A one-time window for small taxpayers who did not report foreign income or assets. It runs to 31 December 2026. Read the FAQs for who can use it and what it costs.",
     p("changes", "What changed in the law"), FASTDS),
    ("2026-08-31", "due", ["biz"], "Last day to file for 2025-26 (business or profession, no audit)",
     "The Finance Act, 2026 made 31 August the date for ITR-3 and ITR-4 filers who need no audit, and for partners in such firms.",
     b("presumptive-tax-for-small-business", "Presumptive tax for a small business"), FA26),
    ("2026-08-20", "todo", ["inv"], "Know your gains halfway through the year",
     "Check what you have sold so far and what is long-term or short-term. The first ₹1.25 lakh of long-term gains on shares in the year is tax-free.",
     b("ltcg-exemption-on-shares", "₹1.25 lakh tax-free gains"), ACT),

    # ---- September 2026 ----
    ("2026-09-15", "due", ["inv", "biz", "nri", "sal"], "Second advance tax instalment, 45% in all",
     "Your payments for 2026-27 should add up to 45% of your tax by now. Interest is 1% a month on a shortfall.",
     b("advance-tax", "How advance tax works"), ADV),
    ("2026-09-20", "todo", ["sal", "biz", "inv"], "Half-year check: is your estimate still right?",
     "A raise, a bonus, a new job or a sale of shares changes your tax. Work it out again while there are six months left.",
     t("income-tax-calculator", "Income tax calculator"), ACT),
    ("2026-09-30", "todo", ["sal"], "Renew health insurance before it lapses, not on 31 March",
     "Premium paid by bank or card counts in the year you pay it. A lapsed policy can lose waiting-period benefits, so renew on time.",
     b("health-insurance-80d", "Health insurance (80D)"), ACT),

    # ---- October 2026 ----
    ("2026-10-02", "todo", ["biz"], "Business assets: put them to use by early October",
     "An asset used for under 180 days in the year gets half the depreciation rate, so one in use by early October gets a full year’s.",
     b("depreciation-and-the-180-day-rule", "Depreciation and the 180-day rule"), ACT),
    ("2026-10-21", "due", ["biz"], "Tax audit report for 2025-26 (extended from 30 September)",
     "CBDT moved the audit report date to 21 October 2026 for audit cases. The return for audit cases moved to 21 November.",
     t("tax-audit-checker", "Tax audit checker"), CIRC7),
    ("2026-10-31", "due", ["biz"], "Quarterly TDS return for July to September",
     "Due for employers and others who deducted TDS.", None, TDSR),

    # ---- November 2026 ----
    ("2026-11-10", "todo", ["sal"], "Festive gifts and bonuses: know what is taxed",
     "Gifts and vouchers from your employer are tax-free if under ₹15,000 in the year; a cash bonus is always taxed.",
     b("gifts-from-your-employer", "Gifts from your employer"), ACT),
    ("2026-11-15", "todo", ["sal", "inv"], "Old or new: choose with four months left",
     "Add up the deductions you can still make before 31 March and compare both regimes. Your employer needs your final choice for the last months of TDS.",
     t("old-vs-new", "Old vs new regime"), ACT),
    ("2026-11-21", "due", ["biz"], "Return for 2025-26 for audit cases (extended)",
     "CBDT moved the date from 31 October to 21 November 2026. The circular makes no exception for interest on tax paid late (section 234A, now 423), so as we read it that interest also counts from the new date.",
     None, CIRC7),
    ("2026-11-25", "todo", ["inv"], "Start looking at gains and losses for year-end",
     "A look in November leaves time to sell on a calm day instead of the last week of March.",
     b("tax-loss-harvesting", "Tax-loss harvesting"), ACT),

    # ---- December 2026 ----
    ("2026-12-15", "due", ["inv", "biz", "nri", "sal"], "Third advance tax instalment, 75% in all",
     "Your payments for 2026-27 should add up to 75% of your tax by 15 December. A shortfall costs interest, 1% a month. Pay on the e-filing portal or at your bank.",
     t("advance-tax-calculator", "Advance tax calculator"), ADV),
    ("2026-12-31", "due", ["all"], "Last day for a late return for 2025-26",
     "If you have not filed, this is the last day. The fee is ₹1,000 if income is up to ₹5 lakh and ₹5,000 otherwise (none if you were not required to file), plus interest on any tax due, and most losses cannot be carried forward.",
     b("belated-return-2025-26", "File a late return"), FAQ),
    ("2026-12-31", "due", ["sal", "inv", "nri"], "FAST-DS 2026 closes",
     "The last day to declare foreign assets under the one-time window.", p("changes", "What changed in the law"), FASTDS),
    ("2026-12-31", "usual", ["gst"], "Annual GST return (GSTR-9) for 2025-26",
     "Registered businesses above the small-taxpayer limit file the annual return. The date is sometimes extended: check the GST portal.",
     t("gst-due-dates", "All GST due dates"), GSTHOME),

    # ---- January 2027 ----
    ("2027-01-15", "yours", ["sal", "senior"], "Hand in investment proofs to your employer",
     "Employers collect rent receipts, 80C, 80D (now sections 123 and 126) and home-loan proofs before the last salary run of the year, usually January to February. The date is your employer’s. Proofs matter only if you chose the old regime.",
     b("section-80c", "Section 80C (now 123)"), F124),
    ("2027-01-10", "todo", ["sal"], "Ask your home-loan lender for the interest certificate",
     "Without the lender’s certificate the interest deduction can fall to ₹30,000. The old regime allows up to ₹2 lakh on a home you live in.",
     b("home-loan-interest-24b", "Home loan interest on your home"), ACT),
    ("2027-01-18", "usual", ["gst"], "Composition scheme payment statement (CMP-08), October to December",
     "Taxpayers in the composition scheme pay and file CMP-08 for the quarter.", b("gst-composition-scheme", "GST composition scheme"), GSTHOME),
    ("2027-01-31", "due", ["biz"], "Quarterly TDS return for October to December",
     "Due for employers and others who deducted TDS.", None, TDSR),

    # ---- February 2027 ----
    ("2027-02-01", "todo", ["all"], "Union Budget: note what changes from 1 April",
     "The Budget is usually presented on 1 February. Changes to rates and deductions normally apply from the next 1 April and become law when the Finance Bill passes.",
     p("changes", "What changed in the law"), BUDGET),
    ("2027-02-10", "todo", ["sal", "senior"], "Top up parents’ health insurance and review your own",
     "In the old regime your parents’ premium has a limit of its own, ₹25,000 or ₹50,000 if either is 60 or older, on top of yours.",
     b("parents-health-insurance-80d", "Parents’ health insurance (80D)"), ACT),
    ("2027-02-20", "todo", ["sal"], "Check the February payslip: is TDS on track for the year?",
     "If your proofs were not accepted, TDS rises in the last months. Better to know in February than to see a big cut in March.",
     t("payslip-checker", "Payslip checker"), ACT),

    # ---- March 2027 ----
    ("2027-03-15", "due", ["inv", "biz", "nri", "sal"], "Last advance tax instalment, 100%",
     "Pay what is left of your 2026-27 tax. If you use the presumptive scheme for a small business or profession, you pay all of it once, by this date.",
     b("advance-tax-by-15-march", "Advance tax by 15 March"), ADV),
    ("2027-03-31", "due", ["sal", "inv", "senior", "biz"], "Last day to invest for 80C, 80D, NPS and the other deductions",
     "The tax year ends today. Money must reach the investment or insurer by this date to count for 2026-27: PPF, ELSS, tax-saver FD, life insurance, health insurance, NPS (extra ₹50,000). These work only in the old regime.",
     b("section-80c", "Section 80C (now 123)"), ACT),
    ("2027-03-31", "due", ["inv"], "Last day to book gains and losses before the year ends",
     "Selling listed shares or equity funds before today uses this year’s ₹1.25 lakh exemption on long-term gains and sets off losses.",
     b("harvest-long-term-gains", "Harvest long-term gains"), ACT),
    ("2027-03-31", "due", ["all"], "Last day to revise your 2025-26 return",
     "You can revise a return for 2025-26 until 31 March 2027. After 31 December 2026 there is a late fee: ₹1,000 if income is up to ₹5 lakh, ₹5,000 otherwise.",
     b("revised-return-2025-26", "Revise your 2025-26 return"), FAQ),
    ("2027-03-31", "due", ["biz"], "Pay small suppliers within 45 days, counted to today",
     "Pay registered micro and small suppliers within the agreed time, at most 45 days. Late, the cost is allowed only in the year you pay.",
     b("pay-msme-suppliers-within-45-days", "Pay MSME suppliers within 45 days"), ACT),
    ("2027-03-31", "todo", ["sal"], "New regime? There is no 31 March rush for you",
     "In the new regime the 80C, 80D and HRA claims don’t apply, so don’t buy products for tax. Invest for what you want the money to do.",
     b("choose-the-cheaper-regime", "Choose the cheaper regime"), ACT),

    # ---- Filing season, April to August 2027 ----
    ("2027-04-01", "yours", ["sal", "senior", "inv"], "New tax year 2027-28: refresh Form 121 and tell HR your regime",
     "Banks and companies need a new Form 121 each year if your tax will be nil. Tell your employer your regime and rent in Form 124 at the start of the year.",
     b("form-15g-15h", "Stop TDS with Form 121"), F121),
    ("2027-04-30", "due", ["biz"], "TDS for March: deposit by 30 April",
     "TDS deducted in March is deposited by 30 April, not the 7th.", None, TDSR),
    ("2027-06-30", "usual", ["gst"], "Composition scheme annual return (GSTR-4) for 2026-27",
     "Taxpayers in the composition scheme file the annual return for 2026-27.", b("gst-composition-scheme", "GST composition scheme"), GSTR4),
    ("2027-05-31", "due", ["biz"], "Quarterly TDS return for January to March",
     "Due for employers and others who deducted TDS.", None, TDSR),
    ("2027-06-15", "due", ["sal", "senior"], "Employers issue Form 130 for 2026-27",
     "Your employer gives you Form 130 for tax year 2026-27 by 15 June. Check it against your AIS.",
     b("check-ais-and-form-26as", "Check your AIS and Form 26AS"), TDSR),
    ("2027-06-15", "due", ["inv", "biz", "nri", "sal"], "First advance tax instalment for 2027-28, 15%",
     "The new tax year’s first instalment.", b("advance-tax", "How advance tax works"), ADV),
    ("2027-07-31", "due", ["sal", "inv", "senior", "nri"], "File your return for tax year 2026-27 (salary, investments, no business)",
     "The first returns under the Income-tax Act, 2025. The date for ITR-1 and ITR-2 filers stays 31 July. Pay any tax due before you file, and check your AIS first.",
     t("pre-filing-checklist", "Pre-filing checklist"), FAQ),
    ("2027-08-31", "due", ["biz"], "File your return for 2026-27 (business or profession, no audit)",
     "Due for ITR-3 and ITR-4 filers who need no audit, and for partners in such firms.",
     b("presumptive-tax-for-small-business", "Presumptive tax for a small business"), FA66),
]

KIND_NOTE = {"due": "Set by law or notice", "usual": "Usual date: confirm", "yours": "Set by your employer or bank",
             "todo": "Suggested timing"}
WHO = [("all", "Everyone"), ("sal", "Salaried"), ("inv", "Investor"), ("biz", "Business or freelancer"),
       ("gst", "GST-registered"), ("senior", "Senior citizen"), ("nri", "NRI")]

MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
          "November", "December"]


def _sorted_diary():
    return sorted(DIARY, key=lambda d: (d[0], d[1] != "due", d[3]))


def _item_id(i, d):
    return f"d{d[0].replace('-', '')}-{i}"


def _when(d):
    dt = _dt.date.fromisoformat(d[0])
    if d[1] == "todo":
        return f"In {MONTHS[dt.month - 1]}"
    if d[1] == "yours":
        return f"{MONTHS[dt.month - 1]} {dt.year}"
    return dt.strftime("%A, ") + f"{dt.day} {MONTHS[dt.month - 1]} {dt.year}"


def _resolve(ui, link):
    """(url, text) for a link spec, checking that a break exists."""
    if not link:
        return None
    kind, slug, text = link
    if kind == "b":
        if slug not in ui.BYSLUG:
            raise AssertionError(f"learn: unknown break {slug}")
        return ui.BYSLUG[slug]["url"], text or ui.BYSLUG[slug]["name"]
    return f"{ui.BASE}{slug}/", text


def _a(ui, link, cls=""):
    r = _resolve(ui, link)
    if not r:
        return ""
    c = f' class="{cls}"' if cls else ""
    return f'<a{c} href="{ui.E(r[0])}">{ui.E(r[1])}</a>'


def _break_src(ui, link):
    """The first official reference of the break a link points at, as (name, url)."""
    if link and link[0] == "b":
        refs = ui.BYSLUG[link[1]].get("refs") or []
        if refs:
            return refs[0][0], refs[0][1]
    return None


# ======================================================================================================
# TIPS: one evergreen tip a week. (id, title, text, break slug). The id never changes once published;
# week N of the tax year (counted from Monday 30 March 2026) shows tip N mod len(TIPS). Each tip links to a break.
# ======================================================================================================
WEEK0 = "2026-03-30"
TIPS = [
    ("choose-regime", "Work out your tax both ways", "The new regime is the default, but you can choose the old one each year if you have no business income. Compare the two: the difference is your saving.", "choose-the-cheaper-regime"),
    ("file-on-time", "File by 31 July to keep the old regime", "If you have no business income, you can pick the old regime only in a return filed by the due date. File late and you are taxed in the new regime.", "file-on-time-to-keep-old-regime"),
    ("check-ais", "Check your AIS before you file", "The Annual Information Statement lists the salary, interest, dividends, share sales and TDS the department knows about. Checking it avoids notices and missed TDS credit.", "check-ais-and-form-26as"),
    ("standard-deduction", "The standard deduction needs no bills", "₹75,000 off salary or pension in the new regime and ₹50,000 in the old. Nothing to prove or declare.", "standard-deduction"),
    ("rebate-12-lakh", "No tax up to ₹12 lakh in the new regime", "A resident individual with taxable income up to ₹12 lakh pays no tax, which is ₹12.75 lakh of salary after the standard deduction.", "rebate-87a-new-regime"),
    ("hra-rent", "Pay rent? Part of your HRA may be tax-free", "In the old regime, the least of your HRA, rent minus 10% of salary, and 50% (eight big cities) or 40% of salary is exempt. Keep rent receipts.", "hra-exemption"),
    ("pay-parents-rent", "Rent to your parents can work, if it is real", "Pay a fair rent that really moves to them, and they report it as their income. Then you can claim HRA.", "pay-rent-to-your-parents"),
    ("section-80c", "Count what already counts for 80C", "EPF, life cover premium, children’s tuition fees and home-loan principal already use part of the ₹1.5 lakh limit in the old regime. Add them up before you invest more.", "section-80c"),
    ("nps-50000", "NPS has its own extra ₹50,000", "Up to ₹50,000 a year into your own NPS Tier I account comes off income in the old regime, on top of the ₹1.5 lakh 80C limit.", "nps-extra-50000"),
    ("employer-nps", "Employer NPS works in the new regime too", "What your employer puts into your NPS comes off your income up to 14% of basic pay and DA in the new regime. Ask whether your pay can be structured that way.", "employer-nps-contribution"),
    ("health-80d", "Health insurance premiums come off income", "Up to ₹25,000 a year for you, your spouse and children, or ₹50,000 if you or your spouse is 60 or more, in the old regime.", "health-insurance-80d"),
    ("parents-80d", "Your parents’ insurance has its own 80D limit", "A second limit of ₹25,000, or ₹50,000 if either parent is 60 or older, on top of your own.", "parents-health-insurance-80d"),
    ("education-loan", "Education loan interest has no cap", "All the interest on a loan for higher studies comes off income for up to eight years, in the old regime.", "education-loan-interest-80e"),
    ("savings-80tta", "Savings account interest: ₹10,000 off", "In the old regime, up to ₹10,000 of savings account interest comes off income, unless you are a resident aged 60 or more. Fixed deposit interest does not count.", "savings-interest-80tta"),
    ("gift-vouchers", "Employer gifts are tax-free below ₹15,000", "Gifts in kind and vouchers adding up to less than ₹15,000 in the tax year are tax-free. At ₹15,000 or more the whole amount is taxed.", "gifts-from-your-employer"),
    ("ltcg-125", "The first ₹1.25 lakh of equity gains is tax-free", "Long-term gains on listed shares and equity mutual funds are tax-free up to ₹1.25 lakh a year; above it the rate is 12.5%.", "ltcg-exemption-on-shares"),
    ("harvest-gains", "Use the ₹1.25 lakh exemption before 31 March", "Selling equity with up to ₹1.25 lakh of long-term gain and buying it back makes the gain tax-free and lifts your cost for next time.", "harvest-long-term-gains"),
    ("harvest-losses", "Losses can offset this year’s gains", "Short-term losses offset any capital gains; long-term losses only long-term gains. Sell before 31 March if it suits your plan.", "tax-loss-harvesting"),
    ("carry-losses", "Report a loss on time to carry it forward", "Losses on shares, property, business or F&O can be carried forward for eight years, but only if reported in a return filed on time.", "carry-forward-losses"),
    ("tds-refund", "Extra TDS comes back with interest", "If more tax was deducted than you owe, the extra comes back when you file, with interest of 0.5% a month. You need a pre-validated bank account.", "claim-a-tds-refund"),
    ("advance-tax-march", "Advance tax: all by 15 March, at the latest", "Missing it costs 1% interest, but tax paid by 31 March still counts as advance tax.", "advance-tax-by-15-march"),
    ("revised-return", "Spotted a mistake? Revise the 2025-26 return", "A revised return for 2025-26 can be filed until 31 March 2027.", "revised-return-2025-26"),
    ("updated-return", "Left income out? An updated return costs far less than a penalty", "You can declare it up to four years after the assessment year ends, paying 25% to 70% extra on the tax and interest.", "updated-return"),
    ("donations", "Donations: keep the receipt and avoid cash", "In the old regime, donations to registered charities come off income, but a cash gift over ₹2,000 gets nothing.", "donations-80g"),
    ("senior-advance", "Seniors without business income skip advance tax", "A resident aged 60 or more with no business income can pay tax on interest, rent or gains in one go before filing, with no interest for missed instalments.", "no-advance-tax-for-seniors"),
    ("chit-fund", "Chit fund gains: keep a record and report the net gain", "Add up what you paid and what you received. The cautious way is to report any net gain as other income; whether the dividend is taxable is unsettled.", "chit-fund-gain-reporting"),
]


# Text that names a date which passes during the year: (last day, the wording from the next day). The page shows the
# text up to that day, India time, then the past wording (site.js dated()); learn-tips.js and the feed do the same.
REV_PAST = "The window to revise a 2025-26 return closed on 31 March 2027. A 2026-27 return can be revised until 31 March 2028."
DATED = {
    "For 2025-26 you can revise until 31 March 2027; after 31 December a late fee applies.": ("2027-03-31", REV_PAST),
    "You can revise a return for 2025-26 until 31 March 2027. After 31 December 2026 there is a late fee: ₹1,000 if "
    "income is up to ₹5 lakh, ₹5,000 otherwise.": ("2027-03-31", REV_PAST),
    "A revised return for 2025-26 can be filed until 31 March 2027.": ("2027-03-31", REV_PAST),
}


def _dated(ui, text):
    """text, HTML-escaped, with each sentence in DATED switched by date."""
    out = ui.E(text)
    for s, (iso, past) in DATED.items():
        if s in text:
            out = out.replace(ui.E(s), ui.until(iso, ui.E(s), ui.E(past)), 1)
    return out


def _tip_text(text, day):
    """A weekly tip's text on day (ISO): the past wording once a dated sentence in it has passed."""
    for s, (iso, past) in DATED.items():
        if s in text and day > iso:
            text = text.replace(s, past)
    return text


def _monday(d):
    return d - _dt.timedelta(days=d.weekday())


def _tip_for(monday):
    w = (monday - _dt.date.fromisoformat(WEEK0)).days // 7
    return TIPS[w % len(TIPS)]


def _today_ist():
    return (_dt.datetime.now(_dt.timezone.utc) + _dt.timedelta(hours=5, minutes=30)).date()


def tips_feed(ui, today=None):
    from xml.sax.saxutils import escape as X
    mon = _monday(today or _today_ist())
    base = f"{ui.SITE}/tips/"
    out = ['<?xml version="1.0" encoding="utf-8"?>', '<feed xmlns="http://www.w3.org/2005/Atom" xml:lang="en-IN">',
           "<title>TaxBachat: this week’s tax tip</title>",
           "<subtitle>One plain tax tip a week for Indian taxpayers, tax year 2026-27. Information, not advice.</subtitle>",
           f'<link rel="self" type="application/atom+xml" href="{base}feed.xml"/>', f'<link rel="alternate" type="text/html" href="{base}"/>',
           f"<id>{base}</id>", f"<updated>{mon.isoformat()}T00:00:00+05:30</updated>", "<author><name>TaxBachat</name></author>"]
    for k in range(8):
        m = mon - _dt.timedelta(days=7 * k)
        tid, title, text, slug = _tip_for(m)
        text = _tip_text(text, m.isoformat())
        if slug not in ui.BYSLUG:
            raise AssertionError(f"tips: unknown break {slug}")
        br = ui.BYSLUG[slug]
        eid = f"{base}#tip-{tid}"
        day = f"{m.isoformat()}T00:00:00+05:30"
        out += ["<entry>", f"<title>{X(title)}</title>", f'<link rel="alternate" type="text/html" href="{X(eid)}"/>',
                f'<link rel="related" type="text/html" href="{X(ui.SITE + br["url"][len(ui.BASE) - 1:] if br["url"].startswith(ui.BASE) else br["url"])}"/>',
                f"<id>{X(base + 'week-' + m.isoformat())}</id>", f"<updated>{day}</updated>", f"<published>{day}</published>",
                f'<summary type="text">{X(text + " Information, not advice.")}</summary>', "</entry>"]
    out.append("</feed>")
    return "\n".join(out) + "\n"


# ---------------------------------------------------------------------------------------------- files
def _esc(s):
    return s.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n")


def _fold(line):
    b_ = line.encode("utf-8")
    if len(b_) <= 75:
        return line
    parts, cur = [], b""
    for ch in line:
        c = ch.encode("utf-8")
        limit = 75 if not parts else 74
        if len(cur) + len(c) > limit:
            parts.append(cur)
            cur = b""
        cur += c
    parts.append(cur)
    return "\r\n ".join(x.decode("utf-8") for x in parts)


def build_ics(ui):
    url = f"{ui.SITE}/tips/"
    L = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//TaxBachat//Tax diary 2026-27//EN", "CALSCALE:GREGORIAN",
         "METHOD:PUBLISH", "X-WR-CALNAME:TaxBachat tax diary 2026-27", "X-WR-TIMEZONE:Asia/Kolkata"]
    for i, d in enumerate(_sorted_diary()):
        iso, kind, who, title, what, link, src = d
        day = iso.replace("-", "")
        nxt = (_dt.date.fromisoformat(iso) + _dt.timedelta(days=1)).strftime("%Y%m%d")
        L += ["BEGIN:VEVENT", f"UID:{_item_id(i, d)}@taxbachat", "DTSTAMP:20261209T000000Z",
              f"DTSTART;VALUE=DATE:{day}", f"DTEND;VALUE=DATE:{nxt}",
              "SUMMARY:" + _esc("TaxBachat: " + title),
              "DESCRIPTION:" + _esc(what + " " + KIND_NOTE[kind] + ". Details: " + url + "#" + _item_id(i, d)),
              "URL:" + url, "TRANSP:TRANSPARENT"]
        if kind in ("due", "usual"):
            L += ["BEGIN:VALARM", "ACTION:DISPLAY", "DESCRIPTION:" + _esc(title + " is due in a week"), "TRIGGER:-P7D", "END:VALARM",
                  "BEGIN:VALARM", "ACTION:DISPLAY", "DESCRIPTION:" + _esc(title + " is due tomorrow"), "TRIGGER:-P1D", "END:VALARM"]
        L.append("END:VEVENT")
    L.append("END:VCALENDAR")
    return "\r\n".join(_fold(x) for x in L) + "\r\n"


def files(ui):
    return [("tips/taxbachat-diary-2026-27.ics", build_ics(ui)), ("tips/feed.xml", tips_feed(ui))]


# ---------------------------------------------------------------------------------------------- CSS
CSS_COMMON = """
.learn-chips{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0}
.learn-chip{min-height:40px;padding:0 14px;border:1px solid var(--rule);border-radius:var(--r);background:var(--face);color:var(--ink);font:500 15px var(--f);cursor:pointer}
.learn-chip[aria-pressed=true]{background:var(--ink);color:var(--onInk);border-color:var(--ink)}
.learn-lead{max-width:62ch}
.learn-src{font-size:13.5px;color:var(--muted)}
.learn-src a{color:var(--muted)}
"""

CSS_QUIZ = CSS_COMMON + """
.learn-q{margin:18px 0;padding:18px}
.learn-rounds{display:grid;gap:12px;margin:18px 0}
.learn-round{display:flex;flex-wrap:wrap;gap:6px 16px;align-items:center;justify-content:space-between;padding:14px 16px;border:1px solid var(--rule);border-radius:var(--r);background:var(--face)}
.learn-round h2{font-size:18px;margin:0}.learn-round p{margin:2px 0 0;font-size:14.5px;color:var(--muted)}
.learn-score{font:600 15px var(--c);color:var(--accText)}
.learn-bar{height:6px;border-radius:var(--r);background:var(--hair);margin:0 0 14px;overflow:hidden}
.learn-bar i{display:block;height:100%;background:var(--ink);width:0}
.learn-meta{font-size:14px;color:var(--muted);margin:0 0 6px}
.learn-q h2{font-size:20px;line-height:1.35;margin:0 0 14px}
.learn-opts{display:grid;gap:10px}
.learn-opt{display:block;width:100%;text-align:left;min-height:48px;padding:10px 14px;border:1px solid var(--rule);border-radius:var(--r);background:var(--paper);color:var(--ink);font:500 16px/1.35 var(--f);cursor:pointer}
.learn-opt:hover:not(:disabled){border-color:var(--ink)}
.learn-opt:disabled{cursor:default;opacity:1}
.learn-opt.learn-right{border:2px solid var(--green);background:var(--paper)}
.learn-opt.learn-wrong{border:2px solid var(--red);background:var(--paper)}
.learn-opt .learn-mark{display:inline-block;min-width:22px;font-weight:700}
.learn-right .learn-mark{color:var(--green)}.learn-wrong .learn-mark{color:var(--red)}
.learn-fb{margin:14px 0 0;padding:12px 14px;border-left:4px solid var(--ink);background:var(--face)}
.learn-fb.learn-yes{border-color:var(--green)}.learn-fb.learn-no{border-color:var(--red)}
.learn-fb b{display:block;margin-bottom:2px}
.learn-fb p{margin:2px 0}
.learn-next{margin:14px 0 0;display:flex;gap:10px;flex-wrap:wrap}
.learn-big{font:700 44px var(--c);margin:4px 0}
.learn-read{margin:10px 0 0;padding-left:20px}.learn-read li{margin:4px 0}
@media (max-width:480px){.learn-q{padding:14px}.learn-q h2{font-size:18px}}
"""

CSS_MYTHS = CSS_COMMON + """
.learn-find{display:block;width:100%;max-width:420px;min-height:44px;padding:0 12px;border:1px solid var(--rule);border-radius:var(--r);background:var(--paper);color:var(--ink);font:16px var(--f);margin:6px 0}
.learn-g{margin:30px 0 0}.learn-g h2{font-size:21px;margin:0 0 6px;padding-bottom:6px;border-bottom:2px solid var(--ink)}
.learn-m{padding:16px 0;border-bottom:1px solid var(--hair)}
.learn-m:target{background:var(--face);outline:2px solid var(--acc);outline-offset:4px}
.learn-m h3{font-size:17px;line-height:1.35;margin:0 0 6px}
.learn-m h3 span{display:inline-block;font:600 12px var(--c);letter-spacing:.06em;text-transform:uppercase;color:var(--red);margin-right:8px}
.learn-m p{margin:5px 0}
.learn-m .learn-fact b{color:var(--green)}
.learn-m .learn-why{color:var(--muted);font-size:15px}
.learn-m .learn-go{display:flex;flex-wrap:wrap;gap:4px 16px;align-items:center;margin-top:6px;font-size:14.5px}
.learn-perm{font-size:13px;color:var(--muted);text-decoration:none}
.learn-m .learn-go a{min-height:24px;display:inline-flex;align-items:center}
.learn-m .learn-perm{min-width:24px;justify-content:center}
.learn-m .learn-src{margin-top:6px}.learn-m .learn-src a{display:inline-block;padding:4px 0}
.learn-none{margin:20px 0;color:var(--muted)}
"""

CSS_TIPS = CSS_COMMON + """
.learn-week{margin:18px 0 8px;padding:16px 18px;border-left:4px solid var(--acc)}
.learn-week h2{margin:0 0 6px;font-size:15px;color:var(--accText);text-transform:uppercase;letter-spacing:.04em}
.learn-week h3{margin:0 0 4px;font-size:20px}.learn-week p{margin:4px 0}
.learn-tips{padding-left:20px}.learn-tips li{margin:8px 0}
.learn-now-box{margin:18px 0;padding:16px 18px}
.learn-now-box h2{margin:0 0 4px;font-size:21px}.learn-now-box p{margin:4px 0}
.learn-opts{display:flex;flex-wrap:wrap;gap:12px 20px;align-items:center;margin:10px 0}
.learn-opts label{display:flex;gap:8px;align-items:center;min-height:40px}
.learn-mo{margin:28px 0 0}
.learn-mo h2{font-size:20px;margin:0 0 6px;padding-bottom:6px;border-bottom:2px solid var(--ink)}
.learn-mo.learn-cur h2{border-bottom-color:var(--acc)}
.learn-mo .learn-pill{display:inline-block;margin-left:10px;padding:1px 10px;border-radius:var(--r);background:var(--acc);color:var(--onAcc);font:600 13px var(--f);vertical-align:middle}
.learn-sec{margin-left:0;font-size:13px;color:var(--muted);font-weight:400}
.learn-l{list-style:none;margin:0;padding:0}
.learn-i{display:grid;grid-template-columns:58px minmax(0,1fr);gap:4px 14px;padding:14px 0;border-bottom:1px solid var(--hair)}
.learn-i:target{background:var(--face);outline:2px solid var(--acc);outline-offset:4px}
.learn-i.learn-past{opacity:.6}
.learn-dt{text-align:center;font-family:var(--c);line-height:1.1}
.learn-dt b{display:block;font-size:24px;font-weight:700}.learn-dt i{font-style:normal;font-size:12.5px;color:var(--muted);text-transform:uppercase}
.learn-i h3{font-size:16.5px;margin:0 0 4px;line-height:1.3}.learn-i p{margin:0 0 6px;font-size:15px}
.learn-meta2{display:flex;flex-wrap:wrap;gap:6px 14px;align-items:center;font-size:13.5px;color:var(--muted)}
.learn-meta2 a{color:var(--ink)}
.learn-tag{display:inline-block;padding:1px 8px;border:1px solid var(--rule);border-radius:var(--r);font-size:12.5px}
.learn-tag.learn-todo,.learn-tag.learn-usual{border-style:dashed}
.learn-add{min-height:40px;padding:0 12px;border:1px solid var(--rule);border-radius:var(--r);background:transparent;color:var(--ink);font:500 14px var(--f);cursor:pointer}
.learn-cnt{color:var(--muted);font-size:14.5px}
@media (max-width:480px){.learn-i{grid-template-columns:48px minmax(0,1fr);gap:4px 10px}.learn-dt b{font-size:21px}}
"""


# ---------------------------------------------------------------------------------------------- pages
def _spread(rounds):
    """Put the right answer in all four positions: options that run in order (numbers, dates) are kept or
    reversed, the rest are shuffled with a seed. The seed is searched until the positions are balanced."""
    import random
    ordered = lambda o: all(re.match(r"[₹\d]", x) or x in ("Nothing", "One", "Two", "Four") for x in o)
    for seed in range(1, 400):
        rnd, out, cnt = random.Random(seed), [], [0, 0, 0, 0]
        for r in rounds:
            qs = []
            for q in r["qs"]:
                o, a = list(q["o"]), q["a"]
                if ordered(o):
                    if rnd.random() < 0.5:
                        o, a = o[::-1], len(o) - 1 - a
                else:
                    idx = list(range(4))
                    rnd.shuffle(idx)
                    o, a = [o[i] for i in idx], idx.index(a)
                cnt[a] += 1
                qs.append(dict(q, o=o, a=a))
            out.append(dict(r, qs=qs))
        if min(cnt) >= 5 and max(cnt) <= 10:
            return out
    raise AssertionError("learn: could not balance the answer positions")


def _quiz_data(ui):
    rounds = []
    for r in _spread(QUIZ):
        qs = []
        for q in r["qs"]:
            href, text = _resolve(ui, q["link"])
            qs.append(dict(q=q["q"], o=q["o"], a=q["a"], why=q["why"], href=href, lt=text))
        rounds.append(dict(name=r["name"], blurb=r["blurb"], qs=qs))
    return dict(rounds=rounds)


def quiz_page(ui):
    E = ui.E
    body = f"""<article class="bp">{ui.crumb((None, "Tax quiz"))}
<h1>Tax quiz for 2026-27</h1>
<p class="learn-lead">Three rounds of ten questions, one at a time. You see the answer straight away, with a line on why and a link to the page that explains it. Your progress stays in this browser tab only.</p>
<noscript><p class="hint">The quiz needs JavaScript. The same facts are on the <a href="{ui.BASE}myths/">tax myths</a> page.</p></noscript>
<div id="learn-app" aria-live="polite"></div>
<p class="learn-src">Questions are for tax year 2026-27 under the Income-tax Act, 2025, checked against the pages on this site, each of which lists its official sources. Information, not advice.</p>
<p class="sp"><a class="lnk" href="{ui.BASE}myths/">Read the tax myths</a> · <a class="lnk" href="{ui.BASE}tips/">Month-by-month tax diary</a></p>
</article>"""
    return dict(rel="quiz/", title="Tax quiz 2026-27: test what you know | TaxBachat",
                desc="Thirty questions in three rounds on tax year 2026-27: the basics, your salary, and investing and filing. Instant answers with the reason and a link to learn more.",
                body=body, scripts=("t/learn-quiz.js",), css=CSS_QUIZ, data=_quiz_data(ui))


def myths_page(ui):
    E = ui.E
    chips = '<button type="button" class="learn-chip" data-g="all" aria-pressed="true">All</button>' + "".join(
        f'<button type="button" class="learn-chip" data-g="{k}" aria-pressed="false">{E(n)}</button>' for k, n in GROUPS)
    secs = []
    for key, name in GROUPS:
        items = []
        for g, mid, myth, fact, why, link, extra in MYTHS:
            if g != key:
                continue
            r = _resolve(ui, link)
            src = _break_src(ui, link)
            go = f'<a class="lnk" href="{E(r[0])}">{E(ui.BYSLUG[link[1]]["name"] if link[0] == "b" else r[1])}</a>'
            if extra:
                go += " " + _a(ui, extra, "lnk")
            srch = f'<a href="{E(src[1])}" rel="noopener">Source: {E(src[0])}</a>' if src else ""
            items.append(
                f'<li class="learn-m" id="{mid}" data-g="{key}"><h3><span>Myth</span>{E(myth)}</h3>'
                f'<p class="learn-fact"><b>Fact.</b> {_dated(ui, fact)}</p><p class="learn-why"><b>Why.</b> {E(why)}</p>'
                f'<div class="learn-go">{go}<a class="learn-perm" href="#{mid}" aria-label="Link to this myth">#</a></div>'
                f'<div class="learn-src">{srch}</div></li>')
        secs.append(f'<section class="learn-g" data-g="{key}" aria-labelledby="g-{key}"><h2 id="g-{key}">{E(name)}</h2><ul class="learn-l" style="list-style:none;margin:0;padding:0">{"".join(items)}</ul></section>')
    body = f"""<article class="bp">{ui.crumb((None, "Tax myths"))}
<h1>Tax myths, and the facts</h1>
<p class="learn-lead">{len(MYTHS)} things people believe about tax in India that are not quite true for 2026-27, each with the fact, the reason, and the page that explains it. The ones most often sold as “tax-saving” are on the <a href="{ui.BASE}#myths">home page</a>; these are different.</p>
<div role="group" aria-label="Filter by topic" class="learn-chips" id="learn-chips">{chips}</div>
<label for="learn-find" class="hint">Search the myths</label>
<input id="learn-find" class="learn-find" type="search" placeholder="Try HRA, NPS or gift" autocomplete="off">
<p class="learn-cnt" id="learn-cnt" role="status"></p>
{"".join(secs)}
<p class="learn-none" id="learn-none" hidden>No myth matches. Try fewer words.</p>
<p class="learn-src">Every fact is checked against the break or calculator it links to, which lists its official sources. Information, not advice. Each myth has its own link: use the # beside it to share one.</p>
<p class="sp"><a class="lnk" href="{ui.BASE}quiz/">Test yourself with the tax quiz</a> · <a class="lnk" href="{ui.BASE}tips/">Month-by-month tax diary</a></p>
</article>"""
    return dict(rel="myths/", title="Tax myths and facts for 2026-27 | TaxBachat",
                desc=f"{len(MYTHS)} common tax myths in India, with the facts, the reason and the page to read: salary, savings, filing, investing, property, business and GST, NRIs and family.",
                body=body, scripts=("t/learn-myths.js",), css=CSS_MYTHS)


def tips_page(ui):
    E = ui.E
    d_sorted = _sorted_diary()
    items_js, by_month = [], {}
    for i, d in enumerate(d_sorted):
        iso, kind, who = d[:3]
        iid = _item_id(i, d)
        items_js.append(dict(id=iid, iso=iso, kind=kind, who=who))  # title and text: learn-tips.js reads the <li>
        by_month.setdefault(iso[:7], []).append((iid, d))
    mon_html = []
    for ym, group in by_month.items():
        y, m = int(ym[:4]), int(ym[5:])
        lis = ""
        for iid, d in group:
            iso, kind, who, title, what, link, src = d
            dt = _dt.date.fromisoformat(iso)
            big = f"{dt.day}" if kind in ("due", "usual") else "&middot;"
            small = dt.strftime("%b") if kind in ("due", "usual") else ""
            lk = _a(ui, link)
            add = '<button type="button" class="learn-add" data-add="%s">Add to my calendar</button>' % iid
            lis += (f'<li class="learn-i" id="{iid}" data-iso="{iso}" data-who="{" ".join(who)}">'
                    f'<div class="learn-dt" aria-hidden="true"><b>{big}</b><i>{small}</i></div>'
                    f'<div><h3>{E(title)}</h3><p><span class="learn-when">{E(_when(d))}.</span> {_dated(ui, what)}</p>'
                    f'<div class="learn-meta2"><span class="learn-tag learn-{kind}">{E(KIND_NOTE[kind])}</span>'
                    f'{lk}<a href="{E(src[1])}" rel="noopener">Source: {E(src[0])}</a>{add}</div></div></li>')
        extra = ' <span class="learn-sec">Filing season</span>' if (y, m) >= (2027, 4) else ""
        mon_html.append(f'<section class="learn-mo" data-ym="{ym}" aria-labelledby="h-{ym}"><h2 id="h-{ym}">{MONTHS[m - 1]} {y}{extra}</h2><ol class="learn-l">{lis}</ol></section>')
    tips_js, tips_li = [], []
    for tid, title, text, slug in TIPS:
        if slug not in ui.BYSLUG:
            raise AssertionError(f"tips: unknown break {slug}")
        br = ui.BYSLUG[slug]
        tj = dict(id=tid, title=title, text=text, href=br["url"], name=br["name"])
        for s_, (iso, past) in DATED.items():
            if s_ in text:
                tj.update(until=iso, past=text.replace(s_, past))
        tips_js.append(tj)
        tips_li.append(f'<li id="tip-{tid}"><b>{E(title)}.</b> {_dated(ui, text)} <a class="lnk" href="{E(br["url"])}">{E(br["name"])}</a></li>')
    tips_html = "".join(tips_li)
    chips = "".join(
        f'<button type="button" class="learn-chip" data-who="{k}" aria-pressed="{"true" if k == "all" else "false"}">{E(n)}</button>'
        for k, n in WHO)
    body = f"""<article class="bp">{ui.crumb((None, "Tax diary"))}
<h1>Tax diary, April 2026 to March 2027</h1>
<p class="learn-lead">What to do each month of tax year 2026-27, and in the filing season after it: declaring your regime, advance tax, checking your AIS, Form 130, filing, investment proofs and the 31 March rush. Pick who you are to see what is yours.</p>
<section class="plate learn-week" id="learn-week" aria-live="polite"><h2>This week’s tip</h2><div id="learn-week-body"></div></section>
<p class="learn-src">One tip a week. <a class="lnk" href="{ui.BASE}tips/feed.xml" type="application/atom+xml">Subscribe (RSS/Atom)</a>: paste that link into a feed reader such as Feedly or NetNewsWire and each week’s tip arrives by itself. <a class="lnk" href="#all-tips">See every tip</a>.</p>
<section class="plate learn-now-box" id="learn-now" aria-live="polite" hidden></section>
<div role="group" aria-label="Show items for" class="learn-chips" id="learn-chips">{chips}</div>
<div class="learn-opts"><label><input type="checkbox" id="learn-past"> Show months that have passed</label>
<span class="learn-cnt" id="learn-cnt" role="status"></span></div>
<p><a class="btn" href="{ui.BASE}tips/taxbachat-diary-2026-27.ics" download>Download the whole diary (.ics)</a> <button type="button" class="btn ghost" id="learn-addshown">Add the shown items to my calendar</button></p>
<p class="learn-src">The file is dated for tax year 2026-27 and the filing season to August 2027, with reminders a week and a day before dates set by law. Open it with Apple Calendar, Google Calendar or Outlook. It is made when the site is built, so a date that moves is fixed with the next update.</p>
{"".join(mon_html)}
<h2 class="sp" id="all-tips">Every weekly tip</h2>
<ul class="learn-tips">{tips_html}</ul>
<h2 class="sp">How to read the labels</h2>
{ui.bullets([
    f"<b>{E(KIND_NOTE['due'])}.</b> The date is in the Act, the Rules or a notice, and we read it.",
    f"<b>{E(KIND_NOTE['usual'])}.</b> A date that has stayed the same for years or that governments often extend. Check it on the official site before relying on it.",
    f"<b>{E(KIND_NOTE['yours'])}.</b> Your employer or bank picks the date, so ask them.",
    f"<b>{E(KIND_NOTE['todo'])}.</b> Not a legal date: a good time to do it. The date in the calendar file is only a reminder.",
    "When a date falls on a Sunday or a holiday, income tax can be paid on the next working day, but TDS deposit dates are fixed, so pay a day early.",
])}
<p class="learn-src">Dates last checked {CHECKED}. For every deadline, see the full <a href="{ui.BASE}calendar/">tax calendar</a>. Information, not advice.</p>
<p class="sp"><a class="lnk" href="{ui.BASE}quiz/">Take the tax quiz</a> · <a class="lnk" href="{ui.BASE}myths/">Read the tax myths</a></p>
</article>"""
    return dict(rel="tips/", title="Tax diary 2026-27: what to do each month | TaxBachat",
                desc="A month-by-month tax diary for April 2026 to March 2027 and the filing season: regime choice, advance tax, AIS, Form 130, proofs and the 31 March rush.",
                body=body, scripts=("t/learn-tips.js",), css=CSS_TIPS, data=dict(items=items_js, tips=tips_js, week0=WEEK0),
                head=f'<link rel="alternate" type="application/atom+xml" title="TaxBachat weekly tax tip" href="{ui.BASE}tips/feed.xml">')


def tools(ui):
    return []


def pages(ui):
    # Every link must resolve to a break, and no myth may repeat a claim already on the home page.
    return [quiz_page(ui), myths_page(ui), tips_page(ui)]
