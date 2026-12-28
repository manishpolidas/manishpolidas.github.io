"""Ask TaxBachat: the page at ask/. Answers tax questions from the site's own content, with no AI model and no server.

What goes to the browser: every curated question and its answer once, as plain HTML in the page (_answers(), readable with
no JavaScript); the rest of the search data (the break index and each question's other wordings, keywords, links and
sources) in static/t/ask-index.js. static/t/ask-core.js joins the two, matches and ranks; ask-ui.js draws.

Every answer here either repeats a figure that is in data/*.py, or says in `src` where else it was checked.
"""
import json
import re

PLANNED = set("""income-tax-slab-calculator old-vs-new income-tax-calculator advance-tax-calculator interest-234-calculator
marginal-relief-calculator tax-by-year-comparison missing-tax-benefits deduction-checker tax-saving-plan salary-simulator
in-hand-salary-calculator bonus-tax-calculator salary-hike-calculator compare-job-offers first-job-tax-calculator
salary-structure-optimiser two-employers-tax-calculator payslip-checker hra-calculator rent-to-parents-calculator
employer-nps-calculator company-car-perquisite-calculator gratuity-calculator leave-encashment-calculator
full-and-final-settlement-calculator salary-arrears-relief-calculator share-capital-gains-calculator epf-withdrawal-tax-calculator
mutual-fund-tax-calculator sip-capital-gains-calculator tax-loss-harvesting-calculator dividend-tax-calculator
capital-gains-statement-analyser property-capital-gains-calculator capital-gains-exemption-calculator gold-tax-calculator
crypto-tax-calculator esop-tax-calculator rsu-tax-calculator foreign-shares-tax-calculator intraday-tax-calculator
fo-tax-calculator ppf-calculator epf-calculator nps-calculator nps-vatsalya-calculator sukanya-samriddhi-calculator
scss-calculator nsc-calculator kvp-calculator tax-saver-fd-calculator elss-calculator rbi-floating-rate-bonds-calculator
atal-pension-yojana-calculator sections which-itr-form income-heads-finder pre-filing-checklist refund-estimator
late-filing-fee-calculator updated-return-calculator revised-return-checker notice-explainer intimation-143-1-checker
form-16-reader ais-matcher tds-reconciliation documents-checklist gst-calculator gst-registration-checker gst-composition-calculator
gst-itc-calculator gst-due-dates e-invoice-e-way-bill-checker gst-export-checker presumptive-tax-calculator
tax-audit-checker freelancer-tax-calculator msme-payment-tracker residential-status-calculator india-days-tracker
rnor-calculator nre-nro-calculator foreign-tax-credit-calculator schedule-fa-helper nri-property-tds-calculator
repatriation-calculator couple-tax-planner child-income-clubbing-calculator gift-tax-calculator huf-tax-calculator
health-insurance-80d-calculator education-loan-80e-calculator senior-citizen-tax-calculator family-pension-tax-calculator
parents-tax-planner home-loan-tax-calculator rent-vs-buy-calculator home-loan-prepayment-calculator car-loan-tax-calculator
ev-tax-benefit-calculator emi-calculator retirement-corpus-calculator goal-savings-calculator emergency-fund-calculator
life-insurance-cover-calculator inflation-calculator fd-vs-debt-fund-calculator tds-rate-finder tcs-calculator
form-15g-15h-checker pan-aadhaar-link-guide rental-income-tax-calculator multiple-properties-tax-calculator""".split())

# Calculators the generator adds itself (they are not in ui.TOOLS).
PINNED = {
    "old-vs-new": ("Old vs new regime calculator", "Which regime costs you less this year, by how much, and where the old one starts to win."),
    "salary-simulator": ("Salary tax-saving simulator", "The most you can cut the tax on your salary, step by step, in both regimes."),
    "sections": ("Section finder, 1961 to 2025", "Find a section’s new number in the Income-tax Act, 2025."),
}

# Pages that are not breaks or calculators, and what to call them in a link. Pages marked later are planned in TOOLS.md.
PAGES = {
    "deadlines/": "Every deadline", "new-for-2026-27/": "What is new for 2026-27", "calendar/": "Tax calendar 2026-27",
    "all/": "Every tax break", "chit-fund-tax-guide/": "Chit fund tax guide",
    "chit-fund-safety-checklist/": "Chit fund safety checklist",
    "before-31-march-checklist/": "Before 31 March: a checklist by situation",
}

SRC = {
    "itd": ("Income Tax Department", "https://incometaxindia.gov.in/"),
    "efile": ("Income-tax e-filing portal", "https://www.incometax.gov.in/iec/foportal/"),
    "vda": ("Income Tax Department: taxation of virtual digital assets",
            "https://incometaxindia.gov.in/w/taxation-of-virtual-digital-asset-vda-"),
    "res": ("Income Tax Department: residence in India",
            "https://www.incometaxindia.gov.in/w/residential-status-in-india/residence-in-india-for-the-purpose-of-the-income-tax-act"),
    "everify": ("e-filing portal: 30 days to e-verify",
                "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/itr-v-faqs30-days-timeline-e-verification-returns"),
    "gst": ("GST portal", "https://www.gst.gov.in/"),
    "cbic": ("CBIC (GST law)", "https://www.cbic.gov.in/"),
    "indiacode": ("India Code", "https://www.indiacode.nic.in/"),
    "nsi": ("National Savings Institute", "https://www.nsiindia.gov.in/"),
}

# Words people use for a break that its own text does not contain. Keys are break slugs.
ALIAS = {
    "section-80c": "80c tax saving investment save tax chapter vi-a deduction 1.5 lakh 150000 bachat",
    "hra-exemption": "hra house rent allowance rent receipt kiraya ghar kiraya metro city",
    "pay-rent-to-your-parents": "rent to mother father parents hra kiraya maa baap",
    "ppf": "public provident fund ppf account",
    "elss": "tax saver mutual fund tax saving fund sip 3 year lock in",
    "nps-extra-50000": "nps 80ccd(1b) national pension system extra 50000 pension",
    "employer-nps-contribution": "company nps 80ccd(2) employer pension contribution corporate nps",
    "health-insurance-80d": "mediclaim medical insurance health policy premium 80d family floater bima",
    "parents-health-insurance-80d": "mediclaim for parents senior parents insurance premium 80d",
    "home-loan-interest-24b": "housing loan interest home loan emi self occupied 24b ghar ka loan byaj",
    "home-loan-principal-and-stamp-duty": "home loan principal repayment stamp duty registration 80c",
    "joint-home-loan": "joint loan co borrower wife husband co owner",
    "gratuity": "gratuity limit 20 lakh retire resign five years payment of gratuity",
    "leave-encashment": "leave encashment earned leave privilege leave resign retire encash",
    "standard-deduction": "standard deduction 75000 50000 salary pension",
    "rebate-87a-new-regime": "87a rebate 12 lakh tax free no tax zero tax section 156 12 lakh tax",
    "marginal-relief-12-lakh": "marginal relief 12 lakh just above 12 lakh 12.1 lakh",
    "rebate-87a-old-regime": "87a rebate old regime 5 lakh 12500",
    "choose-the-cheaper-regime": "old regime new regime which regime choose regime 115bac switch regime",
    "file-on-time-to-keep-old-regime": "old regime late return belated regime opt",
    "ltcg-exemption-on-shares": "ltcg long term capital gains shares 1.25 lakh equity funds 112a share market profit",
    "long-term-holding-periods": "stcg ltcg holding period short term long term shares mutual fund 12 months 24 months",
    "indexation-choice-on-property": "property sale capital gains indexation house sale land sale plot flat sell",
    "section-54-new-house": "section 54 sell house buy another house reinvest capital gains exemption section 82",
    "section-54ec-bonds": "54ec bonds nhai rec pfc capital gain bonds 50 lakh",
    "section-54f-house-from-any-asset": "54f sell shares buy house reinvest",
    "capital-gains-account-scheme": "cgas capital gains account scheme deposit unspent gains",
    "tax-loss-harvesting": "tax loss harvesting book loss set off capital loss",
    "carry-forward-losses": "carry forward loss itr loss 8 years set off loss",
    "set-off-fo-losses": "f&o futures options losses derivative trading intraday trader",
    "belated-return-2025-26": "belated return late itr missed due date late filing 234f fee deadline 31 december",
    "updated-return": "itr-u updated return 139(8a) correct old return omitted income",
    "revised-return-2025-26": "revised return 139(5) correct mistake itr revise",
    "advance-tax": "advance tax instalment 15 december 15 june 15 september 15 march pay advance tax 208",
    "claim-a-tds-refund": "refund itr refund tds refund tax refund status wapas",
    "check-ais-and-form-26as": "ais annual information statement form 26as tis mismatch tds credit",
    "reply-to-a-mismatch-notice": "notice 143(1) intimation adjustment mismatch notice income tax notice",
    "rectification-request": "rectification 154 intimation wrong correct processing error",
    "form-15g-15h": "15g 15h form 121 stop tds declaration no tds",
    "education-loan-interest-80e": "education loan study loan 80e student loan interest abroad studies",
    "donations-80g": "donation 80g charity trust ngo deduction receipt",
    "savings-interest-80tta": "80tta savings account interest bank interest 10000",
    "deposit-interest-for-seniors-80ttb": "80ttb senior citizen interest fd interest 50000",
    "higher-basic-exemption-for-seniors": "senior citizen exemption limit 3 lakh 5 lakh 60 80 super senior",
    "no-return-at-75-with-pension-and-interest": "194p 75 years no return pension",
    "own-disability-80u": "80u disability handicapped divyang",
    "disabled-dependant-80dd": "80dd disabled dependant disability family member",
    "gifts-from-relatives": "gift tax gift from parents gift from friends wedding gift 56(2)(x) inheritance",
    "avoid-clubbing-with-your-spouse": "clubbing wife husband spouse gift income clubbing 64",
    "agricultural-income": "kheti agriculture farm income krishi farmer",
    "presumptive-tax-for-professionals": "44ada freelancer doctor consultant presumptive professional 50 percent",
    "presumptive-tax-for-small-business": "44ad small business presumptive turnover 6 percent 8 percent",
    "lower-tds-certificate": "form 128 lower deduction certificate freelancer tds 197",
    "gst-registration-threshold": "gst registration limit turnover 20 lakh 40 lakh when to register gst",
    "gst-composition-scheme": "composition scheme gst 1 percent small trader",
    "gst-input-tax-credit": "itc input tax credit gst credit set off",
    "export-services-under-lut": "lut letter of undertaking export of services gst freelancer foreign client igst",
    "nre-and-fcnr-interest": "nre nro fcnr account interest nri bank account tax",
    "rnor-status-on-return": "rnor returning nri resident but not ordinarily resident coming back to india",
    "lower-tds-when-an-nri-sells-property": "nri property sale tds 195 197 certificate",
    "dtaa-relief-and-foreign-tax-credit": "dtaa treaty form 67 foreign tax credit double taxation",
    "foreign-tax-credit-on-rsus": "rsu espp foreign shares schedule fa form 67 dividend us withholding",
    "hold-esop-shares-for-long-term-rates": "esop rsu shares tax perquisite exercise sale",
    "esop-tax-deferral-at-startups": "esop startup tax deferral 192(1c)",
    "tcs-on-foreign-remittances": "tcs lrs foreign remittance abroad money sent overseas tour package",
    "meal-vouchers": "meal card food coupons sodexo meal voucher 200 per meal",
    "gifts-from-your-employer": "diwali gift voucher employer gift 15000",
    "car-from-your-employer": "company car lease car perquisite car lease policy",
    "relief-for-salary-arrears": "arrears section 89 form 10e form 39 salary arrears relief",
    "leave-travel-allowance": "lta leave travel concession holiday travel exemption",
    "sovereign-gold-bonds-at-maturity": "sgb gold bond sovereign gold bond maturity gold",
    "buyback-taxed-as-capital-gains": "buyback share buy back tax",
    "inherited-property": "inherited property inheritance will legal heir sell",
    "rural-agricultural-land": "farmland sale agricultural land sale rural land",
    "transfer-epf-when-changing-jobs": "job change pf transfer uan naukri badli epf transfer",
    "epf-withdrawal-after-five-years": "pf withdrawal epf withdraw 5 years pf tax",
    "epf-and-vpf": "epf vpf provident fund employee pf interest taxable",
    "nps-lump-sum-at-60": "nps withdrawal maturity annuity 60 percent tax free nps exit",
    "sukanya-samriddhi": "sukanya ssy girl child daughter savings",
    "life-insurance-maturity": "lic maturity endowment policy maturity tax",
    "life-insurance-premium": "lic premium 80c term insurance premium",
    "ulip-maturity": "ulip maturity tax unit linked",
    "30-percent-deduction-on-rent": "rental income 30 percent standard deduction house rent income landlord",
    "house-property-loss-against-salary": "house property loss set off salary 71",
    "restructure-your-ctc": "ctc salary structure tax saving salary restructure flexible benefit",
    "relief-funds-80g": "pm cares donation 100 percent 80g",
    "tds-on-interest-for-seniors-above-1-lakh": "tds fd interest senior citizen 1 lakh",
    "startup-tax-holiday": "80-iac startup tax holiday dpiit",
}

# Short for: q question, alt other ways to ask (some in Hinglish), a answer, br breaks, tl calculators, pg pages,
# s sources (keys of SRC), kw extra words, c category, ck the day the answer was last checked (YYYY-MM-DD).
# An answer with no ck was last checked on CHECKED: its figures against the breaks it links (tests/ask_break_audit.js) and
# every 1961 section it cites given with its 2025 number, "section 123 (old 80C)" (tests/ask_citations.js). When you
# check or change one answer later, give it its own ck; when you re-check them all, move CHECKED. Ask shows the date
# under each answer ("checked 23 December 2026").
CHECKED = "2026-12-23"
_QA = []


def Q(id, c, q, a, br=(), tl=(), pg=(), alt=(), kw="", s=(), ck=None):
    _QA.append(dict(id=id, c=c, q=q, a=a, br=list(br), tl=list(tl), pg=list(pg), alt=list(alt), kw=kw, s=list(s), ck=ck or CHECKED))


# ---- regime and the basics
Q("regime-choose", "regime", "Which tax regime should I choose, old or new?",
  "The new regime is the default. The old one wins only if your deductions (80C and 80D, now sections 123 and 126, HRA, home-loan interest and the rest) "
  "are large. With salary up to ₹12.75 lakh the new regime already means no tax, so there is nothing to save. Work out your "
  "tax both ways: the difference is your saving. With no business income you choose each year, in a return filed on time.",
  br=["choose-the-cheaper-regime", "file-on-time-to-keep-old-regime"], tl=["old-vs-new", "salary-simulator", "which-regime-quiz", "regime-breakeven-finder"],
  alt=["which regime quiz", "regime quiz", "how much deduction do i need for old regime", "old regime breakeven", "breakeven deductions old vs new", "old regime kab fayda deta hai", "old vs new regime", "old regime or new regime which is better", "which regime is better for me", "kaun sa regime better hai",
       "new regime ya old regime", "should i opt for old tax regime"], kw="regime compare better cheaper saving quiz breakeven", s=["itd"])
Q("regime-switch", "regime", "Can I switch between the old and new regime every year?",
  "If you have no business income, yes: you pick a regime each year when you file, by the due date. With business or "
  "professional income you can leave the new regime and come back to it only once in your life.",
  br=["choose-the-cheaper-regime"], alt=["change regime every year", "switch from new to old regime", "regime change kar sakte hain"],
  kw="regime switch change opt", s=["itd"])
Q("regime-late", "regime", "If I file my return late, can I still choose the old regime?",
  "No. With no business income, a late return is taxed in the new regime, so HRA, section 123 (old 80C) and the other old-regime deductions "
  "are lost. File by the due date to keep the choice.",
  br=["file-on-time-to-keep-old-regime", "belated-return-2025-26"], alt=["late return old regime", "belated return new regime only"],
  kw="late belated old regime lose deductions", s=["itd"])
Q("tax-free-12-lakh", "regime", "Is income up to ₹12 lakh really tax-free?",
  "In the new regime, for a resident, yes. A rebate of up to ₹60,000 (section 87A, now 156) wipes out the tax on taxable income "
  "up to ₹12 lakh, which is ₹12.75 lakh of salary after the ₹75,000 standard deduction. It doesn’t cover tax on capital gains "
  "at special rates, and NRIs don’t get it.",
  br=["rebate-87a-new-regime", "marginal-relief-12-lakh"], tl=["income-tax-slab-calculator"],
  alt=["12 lakh tax free", "no tax up to 12 lakh", "12 lakh tak tax nahi lagta", "87a rebate", "zero tax 12.75 lakh salary",
       "is 12 lakh income tax free"], kw="rebate 87a 156 zero nil", s=["itd"])
Q("marginal-relief", "regime", "What is marginal relief above ₹12 lakh?",
  "Just above ₹12 lakh of taxable income in the new regime, your tax can’t be more than the amount by which you cross "
  "₹12 lakh. The relief runs out at about ₹12.7 lakh.",
  br=["marginal-relief-12-lakh"], tl=["marginal-relief-calculator", "income-tax-slab-calculator"],
  alt=["tax just above 12 lakh", "taxable income just over 12 lakh", "tax more than the amount by which income crosses 12 lakh", "12.1 lakh income tax", "why does tax jump after 12 lakh"], kw="marginal relief 12 lakh", s=["itd"])
Q("rebate-old", "regime", "Is there a tax rebate in the old regime?",
  "Yes: resident individuals with taxable income up to ₹5 lakh get a rebate of up to ₹12,500 and pay no tax. Go ₹1 over and "
  "the whole rebate is lost; there is no marginal relief in the old regime.",
  br=["rebate-87a-old-regime"], alt=["old regime 87a rebate", "5 lakh tax free old regime"], kw="rebate old regime 5 lakh", s=["itd"])
Q("slabs", "regime", "What are the income tax slabs for 2026-27?",
  "New regime: nil up to ₹4 lakh, then 5% to ₹8 lakh, 10% to ₹12 lakh, 15% to ₹16 lakh, 20% to ₹20 lakh, 25% to ₹24 lakh and "
  "30% above that. Old regime: nil up to ₹2.5 lakh (₹3 lakh at 60, ₹5 lakh at 80), 5% to ₹5 lakh, 20% to ₹10 lakh and 30% above. "
  "4% cess is added to both.",
  br=["higher-basic-exemption-for-seniors", "rebate-87a-new-regime"], tl=["income-tax-slab-calculator", "tax-by-year-comparison"],
  alt=["tax slab rates", "income tax rates this year", "new tax regime slabs", "old regime slab rates", "tax slab kya hai",
       "tax rates for fy 2026-27"], kw="slab rates percent", s=["itd"])
Q("slabs-other-year", "regime", "What were the income tax slabs for an earlier year, such as 2025-26 or AY 2026-27?",
  "The slabs and sums on this site are for tax year 2026-27. Earlier years used different slabs and limits, and “AY 2026-27” means the "
  "assessment year for income earned in FY 2025-26, the year before. The year-comparison tool shows the years side by side; check the "
  "official published rates for the exact year you need.",
  br=["rebate-87a-new-regime"], tl=["tax-by-year-comparison", "tax-year-converter", "income-tax-slab-calculator"],
  alt=["tax slab 2025-26", "slab rates for ay 2026-27", "old year tax slabs", "previous year tax slab"], kw="slab earlier previous year ay", s=["itd"])
Q("cess", "regime", "What is the 4% cess on income tax?",
  "Health and education cess is 4% of your income tax (plus any surcharge), in both regimes. It is added after the slab tax and the section 156 "
  "(old 87A) rebate, so where the rebate brings tax to nil there is no cess to pay.",
  br=["rebate-87a-new-regime"], tl=["income-tax-slab-calculator"], alt=["cess kitna hai", "health and education cess", "4 percent cess"],
  kw="cess 4 percent health education surcharge", s=["itd"])
Q("senior-exemption", "regime", "What is the tax-free income limit for senior citizens?",
  "In the old regime a resident’s first ₹3 lakh of income is tax-free from age 60 and the first ₹5 lakh from 80, against ₹2.5 lakh "
  "for everyone else. The new regime has no age-based limit, and non-residents don’t get the higher limit.",
  br=["higher-basic-exemption-for-seniors", "deposit-interest-for-seniors-80ttb"], tl=["senior-citizen-tax-calculator"],
  alt=["senior citizen basic exemption", "tax limit for 60 year old", "super senior citizen tax limit", "senior citizen tax slab",
       "i am 62 how much income is tax free"], kw="senior citizen 60 80 exemption limit", s=["itd"])
Q("standard-deduction", "regime", "What is the standard deduction?",
  "₹75,000 comes off salary or pension in the new regime and ₹50,000 in the old, with no bills or proof. It is one deduction a year "
  "however many employers you had, and it is not for business or freelance income.",
  br=["standard-deduction"], alt=["standard deduction 75000", "standard deduction new regime", "standard deduction pension"],
  kw="standard deduction", s=["itd"])
Q("new-regime-deductions", "regime", "Which deductions can I claim in the new regime?",
  "Few. The ₹75,000 standard deduction, your employer’s NPS contribution (up to 14% of basic pay and DA), employer EPF within "
  "₹7.5 lakh a year, meal vouchers up to ₹200 a meal, employer gifts under ₹15,000 and phone bills your employer pays still work. "
  "Sections 123 (old 80C), 126 (old 80D) and 153 (old 80TTA), HRA, LTA and home-loan interest on a home you live in are old-regime only.",
  br=["restructure-your-ctc", "employer-nps-contribution", "meal-vouchers", "standard-deduction"], tl=["deduction-checker"],
  alt=["new regime deductions allowed", "what can i claim in new tax regime", "new regime me kya deduction milta hai",
       "is 80c allowed in new regime", "deductions available in new regime"], kw="new regime deduction allowed claim", s=["itd"])
Q("how-tax-calculated", "regime", "How is my income tax calculated?",
  "Add up your income, take off the standard deduction (and, in the old regime, deductions like section 123 (old 80C) and HRA) to get taxable "
  "income, apply the slabs, subtract any rebate, add surcharge if income is high, then add 4% cess. Type your salary into the "
  "box, for example “tax on 18 lakh salary”, and the sum is worked out in both regimes.",
  tl=["income-tax-slab-calculator", "old-vs-new", "income-tax-calculator"], alt=["income tax calculator", "tax calculator for all my income", "income tax calculator 2026-27", "how to calculate income tax", "tax kaise calculate karte hain",
  "income tax calculation formula", "calculate my tax"], kw="calculate calculation formula calculator", s=["itd"])
Q("new-for-2026-27", "regime", "What is new for tax year 2026-27?",
  "The Income-tax Act, 2025 replaced the 1961 Act from 1 April 2026 and renumbered the sections (80C is now 123). Form 16 is now "
  "Form 130 and Forms 15G and 15H are now Form 121. Tax-free limits rose for meal vouchers (₹200 a meal), employer gifts "
  "(₹15,000), children’s education allowance (₹3,000 a month), hostel allowance (₹9,000 a month) and employer loans (₹2 lakh).",
  br=["meal-vouchers", "gifts-from-your-employer", "childrens-education-allowance"], pg=["new-for-2026-27/"],
  tl=["what-changed-for-me"], alt=["what changed for me", "how does the new act change my tax", "naye act se mera tax kya badla", "what changed this year", "new rules 2026", "changes in income tax 2026-27", "budget 2026 changes"], kw="new changes 2026 2027 budget changed me", s=["itd"])
Q("section-numbers", "regime", "What is the new section number of 80C, 80D and 87A?",
  "Under the Income-tax Act, 2025, 80C is section 123, 80D is 126 and 87A is 156. People still search by the old numbers, so this "
  "site gives both.",
  br=["section-80c", "health-insurance-80d", "rebate-87a-new-regime"], tl=["sections", "old-to-new-form-finder"],
  alt=["form 16 new number", "new form numbers", "form 26as new name", "old form number to new form number", "80c new section", "income tax act 2025 section numbers", "old section to new section", "section 123"], kw="section number renumbered new act 2025 form numbers", s=["indiacode"])

# ---- salary
Q("hra-how", "salary", "How is the HRA exemption calculated?",
  "The tax-free part is the least of three: the HRA you get, your rent minus 10% of salary (basic plus DA), and 50% of salary in "
  "the eight big cities (40% elsewhere). The rest is taxed. HRA exemption is old-regime only.",
  br=["hra-exemption"], tl=["hra-calculator"], alt=["hra calculation", "can i claim hra", "claim hra on rent", "hra eligibility", "house rent allowance exemption", "hra kaise calculate hota hai",
  "how much hra is tax free", "hra rules"], kw="hra rent exemption", s=["itd"])
Q("hra-new", "salary", "Can I claim HRA in the new regime?",
  "No. In the new regime HRA is fully taxed. The exemption is for the old regime only.",
  br=["hra-exemption"], alt=["hra new tax regime", "new regime hra exemption"], kw="hra new regime", s=["itd"])
Q("hra-parents", "salary", "Can I pay rent to my parents and claim HRA?",
  "Yes, if your parent owns the home, the rent really moves to them by bank transfer and they report it as their income. Receipts "
  "with no payment behind them are a false claim. Rent to your spouse is usually disallowed. Old regime only.",
  br=["pay-rent-to-your-parents"], tl=["rent-to-parents-calculator"], alt=["rent to mother hra", "pay rent to father", "hra parents ko rent",
  "rent paid to parents tax"], kw="rent parents hra", s=["itd"])
Q("hra-pan", "salary", "Do I need my landlord’s PAN for HRA?",
  "Yes, when your rent is over ₹1 lakh a year. Keep the rent agreement and receipts or bank records, and your basic pay and DA "
  "from the salary slip.",
  br=["hra-exemption"], tl=["rent-receipt-generator"], alt=["rent receipt generator", "rent receipt format", "how to make rent receipt", "rent receipt kaise banaye", "print rent receipts", "landlord pan rent receipt", "rent receipt hra proof", "rent above 1 lakh pan"], kw="landlord pan rent receipts generator print format", s=["itd"])
Q("hra-loan", "salary", "Can I claim HRA and a home loan together?",
  "Yes, if you really live in the rented home. Renting in the same city where you own a home needs a real reason, such as "
  "distance or size, and you should expect questions. Old regime only.",
  br=["hra-and-home-loan-together"], alt=["hra and home loan same time", "rent and home loan both"], kw="hra home loan both", s=["itd"])
Q("lta", "salary", "How does leave travel allowance (LTA) work?",
  "The fare for trips within India while on leave, for you and your family, is tax-free twice in each four-year block; the current "
  "block runs from 2026 to 2029. A trip that includes a foreign country doesn’t qualify. Old regime only.",
  br=["leave-travel-allowance"], alt=["lta exemption", "leave travel concession", "lta claim rules", "holiday travel tax free"], kw="lta travel leave", s=["itd"])
Q("gratuity", "salary", "How much gratuity is tax-free?",
  "For private-sector staff, gratuity is tax-free up to the least of what you receive, ₹20 lakh, and a formula amount (for most staff, 15 days’ pay for each year of service). For "
  "government employees it is tax-free in full. Both regimes. The ₹20 lakh is for your whole career, less any gratuity exempted before.",
  br=["gratuity"], tl=["gratuity-calculator", "full-and-final-settlement-calculator"], alt=["gratuity tax", "gratuity limit",
  "is gratuity taxable", "gratuity kitna tax free hai", "gratuity 20 lakh"], kw="gratuity retire resign", s=["itd"])
Q("leave-encashment", "salary", "Is leave encashment taxable?",
  "Cash for unused leave when you retire or resign is tax-free for non-government staff up to the least of what you receive, ₹25 lakh over your career, 10 months’ average pay, and your unused leave at up to 30 days for each year of service. It is tax-free in "
  "full for government employees, in both regimes. Leave encashed while you are still in the job is taxed as salary.",
  br=["leave-encashment"], tl=["leave-encashment-calculator", "full-and-final-settlement-calculator"],
  alt=["leave encashment tax exemption", "leave encashment on resignation", "leave encashment 25 lakh", "earned leave encashment tax"],
  kw="leave encashment resign retire", s=["itd"])
Q("meal-vouchers", "salary", "Are meal vouchers tax-free?",
  "Meals at work and paid meal vouchers usable only at places that sell food are tax-free up to ₹200 a meal from April 2026, up from "
  "₹50, in both regimes. A cash meal allowance paid with salary is fully taxed.",
  br=["meal-vouchers"], alt=["meal card tax", "sodexo coupons tax free", "food coupons salary"], kw="meal vouchers coupons", s=["itd"])
Q("bonus-tax", "salary", "Is my bonus taxed, and how much?",
  "Yes. A bonus is part of your salary and is taxed at your slab rate in the year you receive it, and cash bonuses are always "
  "taxed. The exception is gifts and vouchers from your employer under ₹15,000 in the year. Late arrears of salary can use "
  "Section 89 relief (now 157).",
  br=["gifts-from-your-employer", "relief-for-salary-arrears"], tl=["bonus-tax-calculator"],
  alt=["tax on bonus", "bonus income tax", "bonus pe kitna tax lagta hai", "diwali bonus tax", "variable pay tax"], kw="bonus variable pay incentive", s=["itd"])
Q("form-16", "salary", "What is Form 16 (Form 130) and what do I do with it?",
  "It is your employer’s certificate of the salary paid and tax deducted. For 2025-26 and earlier it is Form 16; from tax year 2026-27 it is Form 130. Compare it with your AIS "
  "and Form 26AS before you file, and use it for your salary figures and TDS credit.",
  br=["check-ais-and-form-26as", "claim-what-your-employer-missed"], tl=["form-16-reader"], alt=["form 130", "form 16 kya hai",
  "what is form 16", "form 16 not received", "form 16 part a part b"], kw="form 16 form 130 certificate employer tds", s=["efile"])
Q("two-employers", "salary", "I changed jobs this year. How do I handle tax?",
  "Collect Form 130 (Form 16) from both employers and report both salaries in one return. The standard deduction is one a year, "
  "however many employers you had. Transfer your old EPF to the new account instead of withdrawing it, so service stays continuous.",
  br=["standard-deduction", "transfer-epf-when-changing-jobs"], tl=["two-employers-tax-calculator"],
  alt=["two employers tax", "transfer pf when changing jobs", "job change income tax", "naukri badli tax", "switched jobs two form 16", "multiple employers itr",
       "two form 16s will i have to pay more"],  # last one: round-92 form-16-reader
  kw="job change two employers switch", s=["itd"])
Q("professional-tax", "salary", "Is professional tax deductible?",
  "The professional tax your state takes from your salary, at most ₹2,500 a year, comes off taxable salary in the old regime, not "
  "the new. Delhi, Haryana, Rajasthan and Uttar Pradesh don’t levy it.",
  br=["professional-tax-deduction"], alt=["professional tax deduction", "professional tax the state takes from salary", "pt deduction salary"], kw="professional tax", s=["itd"])
Q("salary-arrears", "salary", "How is salary arrears taxed?",
  "Arrears paid in one lump are taxed in the year you get them, but Section 89 relief (now 157) taxes them as if paid in the years "
  "they were earned. File the form first: Form 10E for arrears received in 2025-26 or earlier, Form 39 from tax year 2026-27. Without it there is no relief.",
  br=["relief-for-salary-arrears"], tl=["salary-arrears-relief-calculator"], alt=["arrears tax relief", "section 89 relief", "form 10e"],
  kw="arrears section 89 relief", s=["itd"])
Q("company-car", "salary", "How is a company car taxed?",
  "A car you also use privately is taxed at a flat ₹5,000 a month (up to 1.6 litres, electric cars included) or ₹7,000 for bigger "
  "cars, plus ₹3,000 for a driver, when the employer pays the running costs. These values rose in April 2026.",
  br=["car-from-your-employer"], tl=["company-car-perquisite-calculator"], alt=["car lease tax perquisite", "company car perquisite"],
  kw="company car lease perquisite", s=["itd"])
Q("employer-nps", "salary", "What is the employer NPS deduction?",
  "What your employer puts into your NPS comes off your income up to 14% of basic pay and DA in the new regime and 10% in the old "
  "(14% for government staff), on top of the ₹1.5 lakh limit of section 123 (old 80C). It is one of the few big deductions that works in the new regime.",
  br=["employer-nps-contribution", "restructure-your-ctc"], tl=["employer-nps-calculator"], alt=["80ccd(2)", "company nps tax saving",
  "nps through employer", "corporate nps"], kw="employer nps 80ccd2", s=["pfrda"])
Q("take-home", "salary", "How much will my take-home salary be?",
  "Take-home is your salary less employee EPF, professional tax, income tax and other cuts. Type your salary in the box and I will "
  "work out the income tax in both regimes; for the whole payslip use the in-hand salary calculator.",
  tl=["in-hand-salary-calculator", "salary-simulator"], alt=["in hand salary", "ctc to in hand", "net salary calculation",
  "salary after tax", "ctc to take home calculator"], kw="in hand take home net salary ctc", s=["itd"])
Q("save-tax-salary", "salary", "How can I save tax on my salary?",
  "First pick the cheaper regime. In the old regime use section 123 (old 80C, up to ₹1.5 lakh), HRA, section 126 (old 80D), home-loan interest and your own NPS "
  "(extra ₹50,000). In either regime, ask HR about employer NPS, meal vouchers and phone bills. The salary simulator shows the most "
  "you can save, step by step.",
  br=["restructure-your-ctc", "section-80c", "nps-extra-50000", "health-insurance-80d"], tl=["salary-simulator", "tax-saving-plan", "pro-salary-restructuring", "it-employee-tax-planner"],
  alt=["restructure my salary", "salary restructuring to save tax", "ctc restructuring", "tax planning for it employees", "software engineer tax planning", "it employee tax saving", "how to save income tax", "tax saving tips", "tax bachat kaise kare", "ways to reduce tax", "tax saving options",
       "how to save tax", "save tax salaried"], kw="save saving reduce tax bachat tips restructure restructuring it employee software engineer", s=["itd"])
Q("before-march", "salary", "What should I do before 31 March?",
  "Before 31 March 2027: put money into section 123 (old 80C) and NPS (old regime), pay health-insurance premiums, book up to ₹1.25 lakh of "
  "long-term gains tax-free, book losses to offset gains, and pay the last advance tax instalment by 15 March. Employers often "
  "want proofs earlier, in January to March.",
  br=["section-80c", "harvest-long-term-gains", "tax-loss-harvesting", "advance-tax-by-15-march", "nps-extra-50000"],
  tl=["march-tax-saver", "ppf-ssy-keep-alive-checker"], pg=["before-31-march-checklist/", "deadlines/"],
  alt=["year end tax planning", "march tax saving", "last date for tax saving investment", "31 march deadline",
       "31 march se pehle kya karna hai", "before 31 march checklist", "year end tax checklist", "march ending tax kaam"],
  kw="march year end deadline planning", s=["itd"])

# ---- deductions and savings
Q("march-gap", "salary", "How much of 80C, 80D and NPS is left to fill before 31 March, and is it worth it?",
  "Room left is each limit minus what you have paid: ₹1.5 lakh for section 123 (old 80C; your EPF counts), ₹25,000 for section 126 (old 80D; ₹50,000 at 60 or older), "
  "the same for your parents, and ₹50,000 for NPS under section 124 (old 80CCD(1B)), in the old regime only. If filling every gap still leaves the "
  "old regime dearer than the new, investing for the tax costs more than it saves.",
  br=["section-80c", "health-insurance-80d"], tl=["march-tax-saver"],
  alt=["last minute tax saving", "room left in 80c", "is it worth investing before 31 march", "unused 80c limit"],
  kw="last minute gap room unused", s=["itd"])
Q("tds-rest", "salary", "How much TDS will my employer deduct till March, and why did it jump?",
  "Each month payroll works out the tax for the whole year, takes off the TDS already deducted and divides the rest by the months left "
  "to March. It often jumps in January because proofs were not accepted, a bonus was paid or the regime changed: the tax for the year "
  "went up and fewer months are left. If the TDS so far is already more than the year’s tax, the extra comes back as a refund when you file.",
  br=["claim-what-your-employer-missed", "claim-a-tds-refund"], tl=["tds-rest-of-year-calculator", "march-tax-saver"],
  alt=["tds jump in january", "salary tds increased in january", "tds kyu badh gaya", "remaining tds till march",
       "monthly tds on salary", "how much tds will be deducted from salary", "january salary me zyada tax kata",
       "tds rest of year", "payslip tds february march",
       "why is my march salary so less"],  # last one: round-92 in-hand-salary-calculator
  kw="tds salary payslip january february march monthly remaining jump payroll", s=["itd"])
Q("ay-fy", "filing", "What is the difference between tax year, financial year and assessment year?",
  "Under the 1961 Act, income of one financial year (the previous year) was taxed in the next one, the assessment year: income of 2025-26 "
  "has assessment year 2026-27. The Income-tax Act, 2025 replaces both with the tax year, the financial year you earn the income in, so "
  "tax year 2026-27 is income earned from 1 April 2026 to 31 March 2027 and has no assessment year. Years before 2026-27 keep the old "
  "label and the 1961 Act.",
  br=["belated-return-2025-26", "updated-return"], tl=["tax-year-converter"], pg=["new-for-2026-27/"],
  alt=["ay vs fy", "assessment year kya hai", "what is assessment year", "fy and ay difference", "is tax year 2026-27 same as ay 2026-27",
       "which assessment year", "previous year meaning", "tax year meaning", "ay fy samajh nahi aata"],
  kw="assessment year financial year previous year tax year ay fy", s=["itd"])
Q("investment-proofs", "salary", "My employer wants investment proofs. What if I miss the date?",
  "In January and February most employers ask for proofs of what you declared; your employer sets the date. For HRA: rent receipts "
  "or an agreement with bank records, and the landlord’s PAN when rent is more than ₹1 lakh a year. Anything unproven is taxed in the "
  "last months’ pay. Miss the date and you can still claim it in your return, with the documents, and get the extra tax back as a refund.",
  br=["claim-what-your-employer-missed", "hra-exemption"], tl=["payroll-investment-declaration"],
  alt=["employer asking for investment proofs", "hr wants tax proofs", "missed investment proof deadline", "investment proof kab dena hai"],
  kw="proof proofs declaration hr payroll 12bb", s=["itd"])
Q("80c", "deductions", "What is Section 80C and what counts?",
  "Up to ₹1.5 lakh a year in PPF, ELSS, EPF, life insurance, children’s tuition fees, home-loan principal, NSC, a five-year "
  "tax-saver FD, Sukanya Samriddhi and similar comes off your taxable income, in the old regime only. One ₹1.5 lakh limit covers "
  "all of them together. It is section 123 (old 80C) in the 2025 Act.",
  br=["section-80c", "ppf", "elss", "epf-and-vpf", "life-insurance-premium", "tax-saver-fd"], tl=["deduction-checker", "pro-investment-plan", "tax-saver-fd-calculator"],
  alt=["80c", "where to invest to save tax", "best tax saving investment", "ppf vs elss vs nps", "tax saver fd", "5 year tax saving fd", "kahan invest karein tax bachane ke liye", "80c deduction", "80c investments list", "80c me kya kya aata hai", "what qualifies for 80c", "section 80c limit",
       "80c 1.5 lakh"], kw="80c 123 tax saving investments tax saver fd invest where", s=["itd"])
Q("80c-new", "deductions", "Can I claim 80C in the new regime?",
  "No. The new regime has no section 123 (old 80C) deduction. Your ₹1.5 lakh of PPF, ELSS or insurance only saves tax if you choose the old regime.",
  br=["section-80c"], alt=["80c new tax regime", "80c under new regime allowed"], kw="80c new regime", s=["itd"])
Q("80c-last-date", "deductions", "What is the last date to invest for 80C?",
  "31 March 2027 for tax year 2026-27. Many employers ask for proofs earlier, usually January to March, and if you miss that you "
  "can still claim it in your return in the old regime.",
  br=["section-80c", "claim-what-your-employer-missed"], alt=["80c last date", "80c deadline", "tax saving investment last date"],
  kw="80c deadline last date", s=["itd"])
Q("ppf", "deductions", "How is PPF taxed?",
  "PPF takes ₹500 to ₹1.5 lakh a year for 15 years. Deposits count for section 123 (old 80C) in the old regime, and the interest and the maturity amount "
  "are tax-free in both regimes. Deposits above ₹1.5 lakh in a year earn no interest and get no deduction.",
  br=["ppf"], tl=["ppf-calculator"], alt=["ppf tax", "ppf withdrawal tax", "ppf maturity tax", "ppf interest taxable", "public provident fund rules", "ppf limit"], kw="ppf", s=["nsi"])
Q("elss", "deductions", "How is ELSS taxed?",
  "ELSS is an equity mutual fund with a three-year lock-in. Up to ₹1.5 lakh a year counts for section 123 (old 80C) in the old regime; gains above "
  "₹1.25 lakh a year are taxed at 12.5% when you sell. Its value moves with the market.",
  br=["elss"], tl=["elss-calculator"], alt=["elss tax saving", "elss lock in", "tax saving mutual fund"], kw="elss", s=["sebi"])
Q("nps-extra", "deductions", "What is the extra ₹50,000 NPS deduction?",
  "Up to ₹50,000 a year that you put into your own NPS Tier I account comes off your income in the old regime under section 124 "
  "(old 80CCD(1B)), on top of the ₹1.5 lakh limit of section 123 (old 80C). The money is mostly locked in until 60.",
  br=["nps-extra-50000", "nps-vatsalya"], tl=["nps-calculator", "nps-vatsalya-calculator"], alt=["nps vatsalya", "nps for children", "nps vatsalya tax benefit", "bachchon ke liye nps", "80ccd(1b)", "nps 50000 deduction", "nps tax benefit",
  "nps extra deduction"], kw="nps 80ccd1b vatsalya child children", s=["pfrda"])
Q("nps-withdraw", "deductions", "How is NPS taxed when I withdraw?",
  "At retirement, up to 60% of the corpus taken as a lump sum is tax-free in both regimes. The pension from the annuity you buy is "
  "taxed as income. After three years you can take out up to 25% of your own contributions for set reasons, tax-free.",
  br=["nps-lump-sum-at-60", "nps-partial-withdrawal"], tl=["nps-calculator"], alt=["nps withdrawal tax", "nps maturity tax",
  "nps lump sum at 60", "nps exit rules"], kw="nps withdrawal annuity lump sum", s=["pfrda"])
Q("80d", "deductions", "How much can I claim under 80D for health insurance?",
  "Premiums for you, your spouse and children come off income up to ₹25,000 a year, or ₹50,000 if you or your spouse is 60 or older. "
  "Your parents have a separate limit of the same size. Preventive check-ups up to ₹5,000 count inside these limits. A senior of 60 or more with no health insurance can count medical bills instead, within the same ₹50,000. Old regime only.",
  br=["health-insurance-80d", "parents-health-insurance-80d", "preventive-health-check-up", "medical-bills-of-an-uninsured-senior"], tl=["health-insurance-80d-calculator", "health-insurance-cover-calculator"],
  alt=["how much health cover do i need", "health insurance for you and your family", "health insurance sum insured", "super top up health insurance", "kitna health insurance lena chahiye", "80d limit", "mediclaim tax deduction", "health insurance tax benefit", "80d for parents", "medical insurance deduction",
       "health insurance premium deduction"], kw="80d 126 mediclaim health insurance cover sum insured top-up", s=["itd"])
Q("car-loan", "deductions", "Do I get a tax benefit on a car loan?",
  "A loan for a car you use personally gives no deduction. If the car is used for your business or profession, the interest and "
  "depreciation can be claimed as business expenses in proportion to that use. Interest on an electric-vehicle loan was deductible "
  "in the old regime under section 132 (old 80EEB) only for loans sanctioned up to 31 March 2023, so check with your lender or a CA before assuming a new loan qualifies. "
  "For the EMI, how much you can borrow, prepaying, moving the loan or comparing offers, use the vehicle loan calculators.",
  br=["electric-vehicle-loan-interest-80eeb", "car-from-your-employer"], tl=["car-loan-tax-calculator", "ev-tax-benefit-calculator", "vehicle-loan-emi-calculator", "vehicle-loan-eligibility-calculator",
      "vehicle-loan-prepayment-calculator", "vehicle-loan-balance-transfer-calculator", "vehicle-loan-offer-comparison"],
  alt=["electric car tax benefit", "ev tax benefit", "electric scooter tax benefit", "80eeb", "car loan tax benefit", "ev loan interest"], kw="car loan deduction ev electric 80eeb", s=["itd"])
Q("home-loan-interest", "deductions", "How much home loan interest can I deduct?",
  "Up to ₹2 lakh a year of interest on a loan for the home you live in comes off your income in the old regime; nothing in the new "
  "regime. On a home you let out, the interest comes off the rent in full in both regimes. The limit drops to ₹30,000 if building "
  "isn’t finished within five years. Interest on money borrowed from relatives or friends counts too. In the old regime up to "
  "₹2 lakh of house property loss offsets salary each year, and the rest carries forward for 8 years.",
  br=["home-loan-interest-24b", "interest-on-a-let-out-home", "loan-from-family-for-a-home", "house-property-loss-against-salary"], tl=["home-loan-tax-calculator"], alt=["home loan tax benefit",
  "24b deduction", "housing loan interest deduction", "home loan interest 2 lakh", "ghar ke loan par tax chhut", "home loan emi tax saving",
  "loan from family for home", "house property loss set off against salary"],
  kw="home loan interest 24b housing", s=["itd"])
Q("home-loan-principal", "deductions", "Is home loan principal deductible?",
  "Yes, under section 123 (old 80C): the principal in your EMIs, plus stamp duty and registration fees in the year you buy, up to the ₹1.5 lakh 80C limit "
  "in the old regime. Sell before five years from the end of the tax year you got possession and the deductions are added back.",
  br=["home-loan-principal-and-stamp-duty"], alt=["home loan principal 80c", "stamp duty deduction"], kw="principal repayment stamp duty", s=["itd"])
Q("joint-loan", "deductions", "Do both of us get deductions on a joint home loan?",
  "Yes, if both are co-owners and both pay the EMIs: each can claim up to ₹2 lakh of interest and ₹1.5 lakh of principal, "
  "doubling what a couple can deduct in the old regime. A co-borrower who isn’t a co-owner gets nothing.",
  br=["joint-home-loan"], alt=["joint home loan tax benefit", "wife co borrower home loan tax"], kw="joint co-owner co-borrower", s=["itd"])
Q("80eea", "deductions", "Is the extra 80EEA home loan deduction still available?",
  "Only for loans sanctioned between April 2019 and March 2022 for a first home with a stamp duty value up to ₹45 lakh: another ₹1.5 lakh "
  "of interest, in the old regime. The window closed on 31 March 2022, so a new loan gets only the usual ₹2 lakh limit.",
  br=["affordable-housing-80eea", "80eea-for-new-home-loans", "first-home-loan-80ee"], alt=["80eea", "80ee first home loan deduction"],
  kw="80eea 80ee", s=["itd"])
Q("under-construction", "deductions", "Can I claim interest before I get possession?",
  "Interest paid before the home is finished is deducted in five equal parts from the year it is finished or bought. For a home you "
  "live in it counts only in the old regime, inside the ₹2 lakh cap; for a let-out home it counts in both regimes.",
  br=["pre-construction-interest"], alt=["pre emi interest deduction", "under construction flat home loan tax"], kw="pre-construction pre emi", s=["itd"])
Q("edu-loan", "deductions", "Is education loan interest deductible?",
  "All the interest on a loan for higher studies, in India or abroad, for you, your spouse or your children, comes off income for up "
  "to eight years, with no cap, in the old regime. Principal doesn’t count.",
  br=["education-loan-interest-80e"], tl=["education-loan-80e-calculator"], alt=["80e deduction", "student loan tax benefit",
  "education loan tax saving"], kw="education loan 80e", s=["itd"])
Q("donations", "deductions", "How are donations deducted under 80G?",
  "In the old regime, donations to registered charities come off income: for most, half of what you give, counting gifts up to 10% "
  "of your income, and all of it for some funds such as PM CARES. A cash gift over ₹2,000 gets nothing, and you need the charity’s Form 114 (once Form 10BE). "
  "Money given to a registered political party or electoral trust comes off in full in the old regime if not paid in cash (section 137, old 80GGC); with "
  "no business income, donations to approved research bodies also come off in full (section 135, old 80GGA).",
  br=["donations-80g", "relief-funds-80g", "political-donations-80ggc", "research-and-rural-development-80gga"],
  tl=["donation-deduction-calculator"],
  alt=["80g donation", "donations for scientific and social science research", "donation tax benefit", "charity donation deduction", "80ggc", "political party donation", "80gga",
       "research donation deduction", "80g donation kitna deduction", "donation par kitna tax bachega", "how much deduction for donation",
       "pm cares donation deduction", "donation deduction calculator", "daan par tax chhoot"], kw="80g donation charity daan", s=["itd"])
Q("80tta", "deductions", "Is savings account interest taxable?",
  "Yes, it is added to your income, but up to ₹10,000 a year of savings interest comes off in the old regime (section 153, old 80TTA), unless you are "
  "a resident aged 60 or more, who get ₹50,000 on all deposit interest under the same section (old 80TTB). Fixed deposit interest doesn’t qualify for 80TTA.",
  br=["savings-interest-80tta", "deposit-interest-for-seniors-80ttb"], alt=["80tta", "savings account interest tax", "bank interest tax",
  "interest income tax", "fd interest tax"], kw="savings interest bank fd 80tta 80ttb", s=["itd"])
Q("disability", "deductions", "What deductions are there for disability?",
  "Your own disability certified at 40% or more: ₹75,000 a year (₹1.25 lakh at 80% or more) under section 154 (old 80U). Looking after a dependant with a "
  "disability: up to the same amounts under section 127 (old 80DD) (the 2025 Act says “up to”; keep the bills). Both are old regime only, for residents.",
  br=["own-disability-80u", "disabled-dependant-80dd", "specified-diseases-80ddb"], tl=["disability-deduction-calculator"], alt=["disability deduction calculator", "treatment of specified serious diseases", "caring for a dependant with a disability", "80ddb serious illness deduction", "80u calculator", "80u", "80dd", "disabled person tax benefit"],
  kw="disability 80u 80dd handicapped 80ddb illness", s=["itd"])
Q("epf-tax", "deductions", "Is EPF tax-free?",
  "Your 12% contribution counts for section 123 (old 80C) in the old regime. The interest is tax-free in both regimes on contributions up to ₹2.5 lakh "
  "a year; interest on more is taxed each year. The whole balance is tax-free if you withdraw after five years of continuous service.",
  br=["epf-and-vpf", "epf-withdrawal-after-five-years", "employer-pf-contribution"], tl=["epf-calculator", "epf-withdrawal-tax-calculator"], alt=["epf interest tax",
  "pf withdrawal tax", "pf tax free after 5 years", "vpf tax", "epf withdrawal tax"], kw="epf pf provident fund vpf", s=["epfo"])
Q("sukanya", "deductions", "How is Sukanya Samriddhi taxed?",
  "For a daughter under 10: ₹250 to ₹1.5 lakh a year for 15 years. Deposits count for section 123 (old 80C) in the old regime, and the interest and "
  "maturity amount are tax-free in both regimes.",
  br=["sukanya-samriddhi"], tl=["sukanya-samriddhi-calculator"], alt=["ssy tax benefit", "sukanya samriddhi yojana"], kw="sukanya ssy daughter", s=["nsi"])
Q("ppf-ssy-minimum", "deductions", "What is the minimum PPF or Sukanya Samriddhi deposit before 31 March?",
  "At least ₹500 a tax year in PPF and ₹250 in Sukanya Samriddhi. Miss it and the account is discontinued (PPF) or in default "
  "(Sukanya) until you pay the missed deposits plus a ₹50 fee: ₹50 for each year missed in Sukanya; in PPF the scheme text doesn’t make clear whether it is once or for each year. "
  "The keep-alive checker works it out. A deposit after 5 March earns nothing until April.",
  br=["ppf", "sukanya-samriddhi"], tl=["ppf-ssy-keep-alive-checker", "ppf-calculator", "sukanya-samriddhi-calculator"],
  alt=["ppf minimum deposit", "ssy minimum deposit", "minimum amount in ppf every year", "ppf minimum kitna dalna hai",
       "ppf account band ho gaya", "revive discontinued ppf", "sukanya account default penalty", "ppf inactive kaise chalu kare"],
  kw="minimum discontinued default revive", s=["nsi"])
Q("scss", "deductions", "What is the tax on SCSS and other senior citizen schemes?",
  "SCSS, for people 60 or over, takes up to ₹30 lakh for five years. Deposits count for section 123 (old 80C) in the old regime; the interest is taxable, "
  "with TDS once it passes ₹1 lakh a year.",
  br=["senior-citizens-savings-scheme", "tds-on-interest-for-seniors-above-1-lakh"], tl=["scss-calculator"], alt=["scss tax"],
  kw="scss senior citizens savings scheme", s=["nsi"])
Q("life-insurance", "deductions", "Is life insurance maturity money taxed?",
  "Under Schedule II, Table Sl. No. 2 (old 10(10D)), maturity money is tax-free if the premium is within 10% of the sum assured (older "
  "policies have other limits). Two caps apply to the yearly premiums of all your policies together: ₹2.5 lakh for ULIPs issued from "
  "1 February 2021, and ₹5 lakh for other policies issued from 1 April 2023. Above them it is taxed. A death payout is tax-free whatever "
  "the premium, except a sum under a keyman policy (one a business takes on the life of an employee or partner).",
  br=["life-insurance-maturity", "ulip-maturity", "life-insurance-premium"], tl=["life-insurance-maturity-tax-calculator", "life-insurance-cover-calculator"], alt=["lic maturity taxable", "policy surrender tax", "how much term insurance do i need", "term cover calculator", "kitna term insurance lena chahiye", "lic maturity tax", "ulip tax", "endowment policy tax",
  "insurance premium 80c"], kw="lic ulip insurance maturity term cover surrender payout", s=["itd"], ck="2026-12-23")
Q("senior-benefits", "deductions", "What tax benefits do senior citizens get?",
  "A higher tax-free limit in the old regime (₹3 lakh at 60, ₹5 lakh at 80), up to ₹50,000 of deposit interest deducted (section 153, old 80TTB), "
  "a higher section 126 (old 80D) limit of ₹50,000, no TDS on interest until ₹1 lakh a bank, no advance tax without business income, and no return "
  "at 75 with only pension and bank interest.",
  br=["higher-basic-exemption-for-seniors", "deposit-interest-for-seniors-80ttb", "no-advance-tax-for-seniors",
      "no-return-at-75-with-pension-and-interest", "tds-on-interest-for-seniors-above-1-lakh"], tl=["senior-citizen-tax-calculator"],
  alt=["senior citizen tax benefits", "pension income tax", "tax on pension", "tax benefits for 60 plus", "retired person tax", "pensioner tax"], kw="senior citizen retired pension", s=["itd"])

# ---- investments and capital gains
Q("shares-tax", "invest", "How are profits on shares taxed?",
  "Listed shares and equity funds held up to 12 months: short-term gains at 20%. Held longer: long-term gains at 12.5%, and the first "
  "₹1.25 lakh a year is tax-free. Add 4% cess. The ₹12 lakh rebate doesn’t cover these gains. "
  "For shares and equity funds bought before 1 February 2018, your cost is the higher of what you paid and the 31 January 2018 price.",
  br=["ltcg-exemption-on-shares", "long-term-holding-periods", "harvest-long-term-gains", "shares-bought-before-february-2018"], tl=["share-capital-gains-calculator", "capital-gains-statement-analyser"],
  alt=["broker capital gains statement", "tax p&l statement", "tradebook capital gains", "analyse my capital gains statement", "capital gains tax on shares", "stcg ltcg shares", "share market profit tax", "stock market tax", "ltcg 1.25 lakh",
       "share bechne par tax", "how much tax on selling shares", "grandfathering shares 2018", "31 january 2018 price"], kw="shares stock equity capital gains ltcg stcg statement p&l tradebook broker", s=["itd"])
Q("mf-tax", "invest", "How are mutual funds taxed?",
  "Equity funds are taxed like shares: 20% if sold within 12 months, 12.5% above ₹1.25 lakh of gains after that. Debt funds "
  "bought from April 2023 are taxed at your slab rate however long you hold them; older units pay 12.5% after 24 months. Switching "
  "between funds counts as a sale.",
  br=["long-term-holding-periods", "ltcg-exemption-on-shares", "indexation-on-debt-funds", "elss"], tl=["mutual-fund-tax-calculator",
  "sip-capital-gains-calculator", "fd-vs-debt-fund-calculator"], alt=["fd vs debt fund", "fd or debt fund after tax", "arbitrage fund tax", "fd ya debt fund", "mutual fund capital gains", "debt fund tax", "sip tax", "mutual fund redemption tax",
  "mf par tax kitna", "equity fund tax"], kw="mutual fund sip debt fund redemption fd arbitrage", s=["sebi"])
Q("property-gains", "invest", "How is tax on selling a house or land worked out?",
  "Held over 24 months, the gain is long-term and taxed at 12.5% without indexation. If you are a resident and bought before "
  "23 July 2024, you pay the lower of 12.5% without indexation and 20% with it. Sold sooner, the gain is added to your income and "
  "taxed at your slab rate. For property owned before 1 April 2001, your cost can be its value on that date. A price within 10% of "
  "the stamp duty value is usually accepted as your price.",
  br=["indexation-choice-on-property", "indexation-on-property-bought-from-july-2024", "long-term-holding-periods",
      "property-bought-before-2001", "sell-within-10-percent-of-circle-rate"],
  tl=["property-capital-gains-calculator", "inflation-calculator"], alt=["cost inflation index", "cii table", "indexation table", "capital gains on property", "tax on selling flat", "tax on capital gain on land", "property sale tax",
  "ghar bechne par tax", "plot sale capital gains", "sell house tax", "property bought before 2001", "fair market value 2001",
  "circle rate sale", "sold below stamp duty value"], kw="property house land flat plot sale capital gains cii cost inflation index", s=["itd"])
Q("save-property-gains", "invest", "How can I save tax on property sale gains?",
  "Put the long-term gain into another house in India (section 82, old 54: bought a year before or two years after, or built in three), or up "
  "to ₹50 lakh into section 85 (old 54EC) bonds within six months. If the money is from selling shares or land, section 86 (old 54F) needs the whole net "
  "proceeds in one house. Unspent gains can wait in a Capital Gains Account until your return’s due date. Sell farmland you or your parents farmed "
  "for 2 years and buy more within 2 years, and the gain isn’t taxed up to the new land’s cost (section 83, old 54B); compensation for urban farmland the "
  "government acquires can be tax-free too.",
  br=["section-54-new-house", "section-54ec-bonds", "section-54f-house-from-any-asset", "capital-gains-account-scheme",
      "section-54b-agricultural-land", "compulsory-acquisition-of-farmland"],
  tl=["capital-gains-exemption-calculator", "property-capital-gains-calculator"], alt=["section 54", "sell a house and put the gain into another", "54ec bonds", "reinvest capital gains", "capital gains exemption",
  "avoid capital gains tax on house", "54b agricultural land", "farmland sale tax",
  "land acquisition compensation tax"], kw="54 54ec 54f 54b farmland exemption reinvest", s=["itd"])
Q("crypto", "invest", "How is crypto taxed in India?",
  "Gains from crypto and other virtual digital assets are taxed at a flat 30% (plus cess), with no deduction except what you paid for "
  "the asset, and a loss can’t be set off against other income. Transfers also carry 1% TDS. Report them in your return.",
  tl=["crypto-tax-calculator"], alt=["bitcoin tax", "crypto tax 30 percent", "cryptocurrency tax india", "vda tax", "crypto loss set off",
  "crypto gains tax", "crypto profit tax", "nft tax"], kw="crypto bitcoin vda virtual digital asset ethereum", s=["vda"])
Q("fo-intraday", "invest", "How are F&O and intraday trades taxed?",
  "They are business income, not capital gains; intraday share trading is speculative. F&O losses offset any income except salary "
  "and carry forward 8 years if your return is filed on time; speculative losses carry forward 4 years and offset only speculative "
  "gains. High turnover can need a tax audit.",
  br=["set-off-fo-losses", "traders-business-expenses"], tl=["fo-tax-calculator", "intraday-tax-calculator"], alt=["futures and options tax",
  "intraday trading tax", "f&o loss", "options trading tax", "trader tax audit"], kw="fo futures options intraday trader derivative", s=["itd"])
Q("pomis", "invest", "Is the Post Office Monthly Income Scheme taxable, and how much does it pay?",
  "It pays interest every month, deposit × rate ÷ 12, for five years, and the deposit comes back at the end. It doesn’t save tax: there "
  "is no section 123 (old 80C) deduction on the deposit, and the interest is fully taxable at your slab rate every year. The post office cuts 10% TDS if "
  "your interest there is above ₹50,000 a year (₹1 lakh at 60 or over). At 60 or over in the old regime, section 153 (old 80TTB) takes up to ₹50,000 "
  "of the interest off.",
  br=["deposit-interest-for-seniors-80ttb", "tds-on-interest-for-seniors-above-1-lakh", "form-15g-15h"],
  tl=["post-office-mis-calculator", "scss-calculator", "deposit-return-calculator"],
  alt=["mis monthly income kitna milega", "post office mis interest taxable", "pomis tax", "post office monthly income scheme",
       "post office mis calculator", "monthly income scheme tax", "mis me kitna byaj milega", "pomis joint account limit",
       "tds on post office interest"],
  kw="pomis mis post office monthly income scheme payout joint", s=["nsi"])
Q("fd-tds", "invest", "Is TDS cut on FD interest, and up to what limit?",
  "Banks deduct TDS at 10% on fixed-deposit interest once it crosses a yearly limit at each bank: ₹50,000 for most people and ₹1 lakh "
  "for senior citizens (section 393, old 194A). Without a PAN the rate is "
  "higher. TDS is not your final tax: it is credited against your tax in AIS and Form 26AS, and if your total tax is nil "
  "you can ask the bank not to deduct it by giving the Form 121 declaration (section 393(6), old 197A; it replaced Forms 15G and 15H from 2026-27).",
  br=["tds-on-interest-for-seniors-above-1-lakh", "tax-saver-fd"], tl=["fd-rd-calculator", "form-15g-15h-checker"], alt=["fd interest tds limit", "tds on fixed deposit interest", "bank interest tds threshold"],
  kw="fd fixed deposit interest tds limit", s=["itd"])
Q("dividend", "invest", "How is dividend income taxed?",
  "Dividends are added to your income and taxed at your slab rate. From 2026-27, money from a company buyback is a capital gain, "
  "not a dividend, so you pay only on the gain over what you paid. Promoters pay extra tax on it; in an unlisted company that includes anyone holding over 10%.",
  br=["buyback-taxed-as-capital-gains"], tl=["dividend-tax-calculator", "buyback-tax-calculator"], alt=["share buyback tax", "buyback tender offer tax", "tender in buyback or sell in market", "dividend tax", "dividend income tax", "buyback tax",
  "dividend par tax"], kw="dividend buyback tender", s=["itd"])
Q("loss-carry", "invest", "Can I carry forward capital losses?",
  "Yes, for up to eight years, but only if you report them in a return filed on time. Capital losses are set off against future capital gains; business and F&O losses only against future business profit. Short-term losses offset any capital gains; long-term losses only long-term gains.",
  br=["carry-forward-losses", "tax-loss-harvesting"], tl=["tax-loss-harvesting-calculator", "loss-carry-forward-register"], alt=["loss carry forward register", "when does my loss expire", "track brought forward losses", "house property loss carry forward", "carry forward loss", "capital loss set off",
  "loss harvesting", "share loss itr"], kw="loss set off carry forward harvesting register expire brought", s=["itd"])
Q("harvest", "invest", "What is tax-gain harvesting before 31 March?",
  "Sell equity holdings with up to ₹1.25 lakh of long-term gain before 31 March and buy them back, so the gain is tax-free and your "
  "cost rises for next time. Buy back the next day, and count brokerage and charges.",
  br=["harvest-long-term-gains"], alt=["book long term gains", "sell and buy back shares to use the 1.25 lakh long-term gain exemption", "ltcg harvesting"], kw="harvest 1.25 lakh gains march", s=["itd"])
Q("esop-rsu", "invest", "How are ESOPs and RSUs taxed?",
  "They are taxed as salary when you get the shares. After that, listed Indian shares held over 12 months (24 for foreign or unlisted "
  "shares) pay 12.5% on the gain instead of 20% or your slab rate. At an eligible startup the tax on exercise can wait up to 60 months from the end of the tax year.",
  br=["hold-esop-shares-for-long-term-rates", "esop-tax-deferral-at-startups", "foreign-tax-credit-on-rsus"],
  tl=["esop-tax-calculator", "rsu-tax-calculator"], alt=["esop tax", "rsu tax india", "espp tax", "stock options tax", "esop perquisite"],
  kw="esop rsu espp stock options", s=["itd"])
Q("foreign-shares", "invest", "Do I report foreign shares and accounts?",
  "If you are resident and ordinarily resident in India, your foreign shares and accounts go in Schedule FA, and leaving them "
  "out can bring a penalty under the Black Money Act. NRIs and RNORs (resident but not ordinarily resident) don’t fill Schedule FA. If tax "
  "was withheld abroad, claim credit with the foreign tax credit form (Form 67 for 2025-26 and earlier, Form 44 from tax year 2026-27).",
  br=["foreign-tax-credit-on-rsus", "dtaa-relief-and-foreign-tax-credit"], tl=["schedule-fa-helper", "foreign-tax-credit-calculator", "foreign-shares-tax-calculator"],
  alt=["tax on us shares", "us stocks capital gains tax", "lrs shares tax", "us etf tax", "schedule fa", "foreign assets itr", "form 67", "us stocks tax india", "do nris fill schedule fa"], kw="foreign schedule fa form 67 us stocks lrs etf", s=["itd"])
Q("gold", "invest", "How is gold taxed?",
  "Physical gold held over 24 months is long-term (12.5%); sold sooner, the gain is taxed at your slab rate. A Sovereign Gold Bond’s gain "
  "at maturity is tax-free from 2026-27 only for an original buyer who held it throughout; its 2.5% interest is always taxable.",
  br=["sovereign-gold-bonds-at-maturity", "long-term-holding-periods"], tl=["gold-tax-calculator"], alt=["gold tax", "sgb tax",
  "sell gold tax", "sovereign gold bond tax"], kw="gold sgb jewellery", s=["itd"])
Q("lottery", "invest", "How are lottery and online game winnings taxed?",
  "Winnings from lotteries, game shows and online games are taxed at a flat 30% (plus cess), with no deductions, and the basic "
  "exemption and rebate don’t reduce it.",
  tl=["winnings-tax-calculator"], alt=["kbc winnings tax", "horse race winnings tax", "rummy winnings tax", "fantasy game winnings tax", "lottery tax", "dream11 winnings tax", "online game winning tax", "game show winning tax"], kw="lottery winnings game dream11 kbc horse race rummy fantasy", s=["itd"])
Q("gifts", "invest", "Are gifts taxable?",
  "Money or property from a relative, gifts on your marriage and inheritances are not taxed, whatever the amount. From others, money "
  "gifts are tax-free up to ₹50,000 a year; above that the whole amount is taxed. Other gifts such as jewellery or shares have their own "
  "₹50,000 limit, and so does each house or plot. What a gift earns afterwards is taxed as income.",
  br=["gifts-from-relatives", "gifts-to-adult-children"], tl=["gift-tax-calculator"], alt=["gift tax india", "gift from parents tax",
  "gift from friend tax", "wedding gift tax", "cash gift limit"], kw="gift gifts inheritance", s=["itd"])
Q("agri", "invest", "Is agricultural income taxable?",
  "Income from farming land in India is tax-free, though above ₹5,000 it can raise the rate on your other income. Selling rural "
  "farmland isn’t taxed at all, but farmland near a town is a capital asset.",
  br=["agricultural-income", "rural-agricultural-land"], alt=["agricultural income tax", "farmland sale tax", "kisan income tax"],
  kw="agriculture farm farmer", s=["itd"])
Q("inherit", "invest", "I inherited a property. Is it taxed?",
  "Inheriting isn’t taxed. When you sell it, your cost is what the previous owner paid and their years of holding count as yours, "
  "so the gain is usually long-term. Rent from it is your income once it is yours.",
  br=["inherited-property"], alt=["inherited property tax", "will property tax", "ancestral property sale"], kw="inherit inheritance ancestral", s=["itd"])
Q("rental", "invest", "How is rental income taxed?",
  "Rent after municipal taxes is house property income, and 30% of it is deducted for repairs whatever you spend, in both regimes. "
  "Interest on a loan for the let-out home also comes off in full. The rest is taxed at your slab rate. Rent arrears or unpaid rent you recover later are taxed in the year you get them, less a flat 30%.",
  br=["30-percent-deduction-on-rent", "municipal-taxes-on-a-rented-home", "interest-on-a-let-out-home", "co-own-a-rental",
      "arrears-and-unrealised-rent"],
  tl=["rental-income-tax-calculator", "multiple-properties-tax-calculator"], alt=["rent income tax", "property tax paid on a let-out home", "income from house property",
  "landlord tax", "kiraya income tax", "rent arrears tax", "unrealised rent"], kw="rental rent landlord house property", s=["itd"])
Q("second-house", "invest", "What if I own more than one house?",
  "You can treat up to two homes you own as self-occupied, so neither is taxed on a notional rent. A third home is taxed on what it "
  "could earn in rent, even if it is empty. In the old regime the ₹2 lakh interest cap covers both self-occupied homes together.",
  br=["two-self-occupied-homes"], tl=["multiple-properties-tax-calculator"], alt=["two houses tax", "second home tax", "third house deemed rent"],
  kw="two houses second property deemed rent", s=["itd"])

# ---- filing, notices, deadlines
Q("itr-due", "filing", "What is the last date to file my ITR?",
  "Tax year 2026-27 is 1 April 2026 to 31 March 2027, and its return is filed in 2027, due 31 July 2027 for most salaried people "
  "(31 August with business income). The 2025-26 return was due on 31 July 2026 and can be filed late only up to 31 December 2026; from 1 January 2027 only an updated return is left.",
  br=["belated-return-2025-26", "file-on-time-to-keep-old-regime"], pg=["deadlines/", "calendar/"], tl=["family-return-tracker"], alt=["track family itr", "family itr deadlines", "parents itr due date tracker", "itr due date", "income tax return last date",
  "itr filing deadline", "last date itr", "return kab tak bharna hai", "itr kab bharna hai"], kw="itr due date deadline last date 31 july family tracker", s=["itd"])
Q("belated", "filing", "I missed the deadline. Can I still file my 2025-26 return?",
  "Up to 31 December 2026 you can file a belated 2025-26 return, with a late fee of ₹1,000 if income is up to ₹5 lakh and ₹5,000 above that "
  "(none if you weren’t required to file), plus interest on unpaid tax. With no business income it is taxed in the new regime, and business and capital losses can’t be carried "
  "forward. From 1 January 2027 a return never filed can only go in as an updated return, at extra tax.",
  br=["belated-return-2025-26", "updated-return"], tl=["late-filing-fee-calculator"], alt=["belated return", "late itr filing", "missed itr deadline",
  "itr late kaise bharein", "itr not filed 2025-26", "section 234f late fee", "last date belated return"], kw="belated late missed 234f fee", s=["itd"])
Q("belated-missed", "filing", "I missed the 31 December deadline for a belated 2025-26 return. What now?",
  "A belated 2025-26 return can be filed only up to 31 December 2026. From 1 January 2027, a return never filed can only go in as an updated return "
  "(ITR-U), open until 31 March 2031, or after condonation. If you did file, you can revise it until 31 March 2027. An updated return must add tax, costs 25% to 70% extra on the tax and "
  "interest, and can’t raise a refund or add a loss. For a refund or loss, on genuine hardship, ask for condonation of the delay.",
  br=["updated-return", "belated-return-2025-26"], tl=["return-routes-2025-26", "updated-return-calculator"],
  alt=["missed 31 december deadline", "itr after 31 december", "belated return date passed", "31 december ke baad itr"],
  kw="after condonation passed", s=["itd"])
Q("late-fee", "filing", "What is the penalty for filing late?",
  "A late fee of ₹1,000 if your income is up to ₹5 lakh and ₹5,000 above that (none if you weren’t required to file), plus interest "
  "of 1% a month on any tax unpaid after the due date. Paying your tax in full by the due date avoids the interest, though the fee still applies.",
  br=["belated-return-2025-26", "pay-self-assessment-tax-before-filing"], tl=["late-filing-fee-calculator", "interest-234-calculator"],
  alt=["late filing fee", "itr penalty", "234f", "penalty for not filing return"], kw="penalty late fee interest 234", s=["itd"])
Q("updated-return", "filing", "What is an updated return (ITR-U)?",
  "An updated return lets you declare income you left out of an earlier return, up to four years after the assessment year ends, by "
  "paying 25% to 70% extra on the tax and interest. It can’t lower your tax, raise a refund or add a loss.",
  br=["updated-return"], tl=["updated-return-calculator"], alt=["itr-u", "updated itr", "file return for earlier year", "139(8a)",
  "forgot to report income"], kw="updated return itr-u omitted income", s=["itd"])
Q("revised-return", "filing", "Can I correct my return after filing?",
  "Yes. A revised return for 2025-26 can be filed until 31 March 2027; a fee may apply after 31 December. If the department has "
  "already processed it and the error is plain from the record, ask for rectification instead of filing again.",
  br=["revised-return-2025-26", "rectification-request"], tl=["revised-return-checker"], alt=["revised return", "revise itr", "mistake in itr",
  "wrong itr filed", "itr correction", "139(5)"], kw="revised revise correct mistake", s=["itd"])
Q("which-itr", "filing", "Which ITR form should I file?",
  "ITR-1 is for residents with salary or pension, up to two house properties and other simple income such as interest, with total income "
  "up to ₹50 lakh. ITR-2 covers capital gains beyond the simple case, foreign assets and larger incomes. ITR-3 is for business or "
  "profession with books, ITR-4 for presumptive tax. The forms for 2026-27 are issued in 2027, so check the portal.",
  tl=["which-itr-form", "itr-filing-guide"], alt=["how to fill itr", "itr filling guide line by line", "what to enter in itr", "form 16 to itr", "itr 1 or itr 2", "itr form selection", "which itr for salary", "itr 3 vs itr 4", "kaun sa itr form"],
  kw="itr form 1 2 3 4 sahaj sugam fill enter", s=["efile"])
Q("e-verify", "filing", "How do I e-verify my return, and by when?",
  "E-verify within 30 days of filing, using Aadhaar OTP, net banking, a digital signature or an EVC. Verify later and the verification "
  "date counts as your filing date, so late-filing consequences follow.",
  br=["claim-a-tds-refund"], alt=["itr verification", "e verify itr", "itr v", "return not verified", "aadhaar otp verify return"],
  kw="e-verify verification itr-v aadhaar otp", s=["everify"])
Q("refund", "filing", "How do I get my income tax refund and check its status?",
  "File your return, e-verify it and make sure your bank account is pre-validated and linked to your PAN. Refunds carry interest of "
  "0.5% a month, from 1 April for a return filed by the due date and from the filing date for a late one (for self-assessment tax, from the day you filed or paid, whichever is later). Check status after logging "
  "in to the e-filing portal.",
  br=["claim-a-tds-refund"], tl=["refund-estimator"], alt=["itr refund status", "refund not received", "tax refund kab milega",
  "income tax refund delay", "tds refund"], kw="refund status tds refund delay", s=["efile"])
Q("refund-interest", "filing", "Is interest on an income tax refund taxable?",
  "Yes. Extra tax comes back when you file, with interest of 0.5% a month, and that interest is itself taxable, as income from other "
  "sources in the year you get it. None is paid on a refund under 10% of your tax.",
  br=["claim-a-tds-refund"], tl=["refund-estimator"],
  alt=["244a", "section 437 interest", "interest on refund taxable", "refund interest tax", "interest on it refund"],
  kw="refund interest 244a 437 taxable other sources", s=["efile"])
Q("ais", "filing", "What are AIS and Form 26AS, and why check them?",
  "The Annual Information Statement lists the salary, interest, dividends, share sales and TDS the department knows about, and "
  "Form 26AS shows tax credits. Check both before you file: income in AIS that you leave out of your return triggers an automatic notice.",
  br=["check-ais-and-form-26as"], tl=["ais-matcher", "tds-reconciliation"], alt=["ais form", "26as", "annual information statement", "tis ais",
  "ais mismatch", "tds not showing in 26as"], kw="ais 26as tds credit mismatch", s=["efile"])
Q("notice", "filing", "I got an income tax notice. What should I do?",
  "Read what kind it is on the e-filing portal (e-Proceedings). If the department plans to adjust your return, you have 30 days to "
  "reply online, and a good reply can stop the extra tax. If processing got your return wrong, ask for rectification; for new "
  "claims or debatable points use a revised or updated return, or appeal.",
  br=["reply-to-a-mismatch-notice", "rectification-request", "check-ais-and-form-26as"], tl=["notice-explainer", "intimation-143-1-checker", "tax-notice-risk-checker"],
  alt=["will i get a notice", "reply within 30 days when the department proposes an adjustment", "avoid income tax notice", "notice risk before filing", "income tax notice reply", "143(1) intimation", "notice from income tax department", "tax notice kya karein", "mismatch notice"],
  kw="notice intimation 143 reply demand risk avoid", s=["efile"])
Q("advance-tax", "filing", "Who has to pay advance tax and when?",
  "Anyone who will owe ₹10,000 or more of tax after TDS: 15% by 15 June, 45% by 15 September, 75% by 15 December and all of it by "
  "15 March, or interest of 1% a month runs. Resident seniors with no business income don’t have to, and presumptive businesses pay "
  "all of it by 15 March.",
  br=["advance-tax", "advance-tax-by-15-march", "no-advance-tax-for-seniors", "one-advance-tax-payment-for-presumptive-tax"],
  tl=["advance-tax-calculator", "advance-tax-payment-log"], pg=["deadlines/"], alt=["advance tax tracker", "track advance tax payments", "advance tax log", "advance tax due dates", "advance tax installment", "15 december advance tax",
  "advance tax kab bharna hai", "who pays advance tax"], kw="advance tax instalment 15 december 15 march log tracker", s=["itd"])
Q("interest-234", "filing", "What interest is charged on late or short tax payment?",
  "Interest of 1% a month runs on tax unpaid after the due date and on advance tax that fell short. Each payment goes first to any "
  "fee and interest, then to tax, so pay the interest too or some tax stays unpaid.",
  br=["pay-self-assessment-tax-before-filing", "advance-tax-by-15-march"], tl=["interest-234-calculator"], alt=["234a 234b 234c",
  "interest on late tax", "self assessment tax"], kw="interest 234a 234b 234c self assessment", s=["itd"])
Q("advance-tax-missed", "filing", "I missed an advance tax date. What now?",
  "Pay as soon as you can. The interest on a missed instalment is 1% a month on the shortfall, fixed at three months whatever day "
  "you pay (one month for 15 March), so catch up by the next date. Tax paid by 31 March still counts as advance tax; under 90% paid "
  "by then, 1% a month runs from 1 April until you pay.",
  br=["advance-tax", "advance-tax-by-15-march"], tl=["advance-tax-calculator", "interest-234-calculator"],
  alt=["missed advance tax", "advance tax not paid on time", "forgot advance tax instalment", "missed 15 december advance tax", "advance tax miss ho gaya"],
  kw="missed late forgot shortfall 234c", s=["itd"])
Q("tds-claim", "filing", "What is TDS and how do I claim it back?",
  "TDS is tax your employer, bank or client deducts and deposits in your name. It shows in Form 26AS and AIS, and you claim it as "
  "credit when you file; any extra comes back as a refund with interest of 0.5% a month. If you owe no tax, give the bank a no-TDS "
  "declaration (Form 121) so it doesn’t deduct.",
  br=["claim-a-tds-refund", "form-15g-15h", "check-ais-and-form-26as"], tl=["tds-rate-finder", "tds-reconciliation"],
  alt=["tds kya hota hai", "tds credit", "excess tds deducted", "tds refund claim"], kw="tds deducted credit refund", s=["efile"])
Q("form-121", "filing", "What happened to Forms 15G and 15H?",
  "Since April 2026 one declaration, Form 121, replaced Forms 15G and 15H. If your tax for the year will be nil it stops TDS on interest "
  "and dividends. Until 31 March 2027 give it to each payer; from 1 April 2027 one declaration to your depository can cover listed securities in demat. Some bank screens still say 15G or 15H.",
  br=["form-15g-15h"], tl=["form-15g-15h-checker"], alt=["15g 15h", "form 15h senior citizen", "form 15g how to fill", "stop tds on fd"],
  kw="15g 15h form 121", s=["efile"])
Q("must-file", "filing", "Do I have to file a return if my tax is nil?",
  "You must file if your income before deductions is above the basic exemption limit (₹4 lakh in the new regime, ₹2.5 lakh in the old), "
  "and there are other triggers such as foreign assets. Even with nil tax, filing is how you get TDS back and keep losses to carry "
  "forward. At 75 or older with only pension and interest from one bank, you can skip it.",
  br=["no-return-at-75-with-pension-and-interest", "claim-a-tds-refund"], tl=["must-i-file-itr-checker"], alt=["must i file itr", "itr mandatory below exemption limit", "electricity bill 1 lakh itr", "foreign travel itr compulsory", "is it compulsory to file itr", "who must file income tax return",
  "do i need to file itr", "income below 4 lakh file return", "itr zero tax"], kw="mandatory compulsory file return nil electricity foreign travel", s=["itd"])
Q("documents", "filing", "What documents do I need to file my return?",
  "Form 130 (Form 16), your AIS and Form 26AS, interest certificates from banks, capital gains statements from brokers and funds, "
  "rent and loan papers, proofs for old-regime deductions, and a bank account in your name linked to your PAN for the refund.",
  br=["check-ais-and-form-26as", "claim-what-your-employer-missed"], tl=["documents-checklist", "pre-filing-checklist", "ca-handoff-pack"],
  alt=["what to give my ca", "documents for ca", "ca ko kya dena hai", "itr documents list", "documents required for income tax return", "itr filing checklist"], kw="documents checklist itr ca chartered accountant", s=["efile"])
Q("pan-aadhaar", "filing", "Do I need to link my PAN with Aadhaar?",
  "Yes for most people. A PAN that must be linked but isn’t becomes inoperative, which can hold up refunds and mean higher TDS. "
  "You link it on the income-tax e-filing portal.",
  tl=["pan-aadhaar-link-guide"], alt=["pan aadhaar link", "pan inoperative", "link aadhaar to pan", "pan card link"], kw="pan aadhaar link inoperative", s=["efile"])
Q("tcs", "filing", "What is TCS on money sent abroad?",
  "TCS taken when you send money abroad isn’t extra tax: it is set against your tax or refunded. From 2026-27 it is 2% above ₹10 lakh "
  "for education and medical costs and a flat 2% on overseas tour packages. The ₹10 lakh is for the tax year; the Act doesn’t say clearly whether it is counted per bank or across all your banks.",
  br=["tcs-on-foreign-remittances"], tl=["tcs-calculator"], alt=["lrs tcs", "tcs on foreign remittance", "tcs foreign tour"], kw="tcs lrs foreign remittance", s=["itd"])

# ---- NRIs
Q("nri-status", "nri", "Who counts as an NRI for income tax?",
  "You are a resident if you spend 182 days or more in India in the year, or 60 days or more in the year and 365 days or more in the "
  "four years before. For an Indian citizen or person of Indian origin visiting India, the 60 days becomes 182, or 120 if Indian income is over ₹15 lakh. "
  "An Indian citizen who leaves for a job abroad, or as crew of an Indian ship, counts only the 182-day test that year. Otherwise you are a non-resident. One exception: "
  "a citizen with Indian income over ₹15 lakh who isn’t liable to tax in any other country is treated as resident but not ordinarily resident.",
  br=["rnor-status-on-return"], tl=["residential-status-calculator", "india-days-tracker"], alt=["nri residential status", "182 days rule",
  "resident or non resident", "who is nri", "nri days in india", "residency rules"], kw="nri non resident residential status 182 days", s=["res"])
Q("nre-nro", "nri", "Is interest on NRE and NRO accounts taxed?",
  "While you’re an NRI, interest on NRE accounts and FCNR deposits is tax-free in India and no TDS is cut. Interest on an NRO account is "
  "taxed, with TDS of 30% plus cess. Once you’re back for good, NRE interest is taxable.",
  br=["nre-and-fcnr-interest"], tl=["nre-nro-calculator"], alt=["nre interest tax", "nro tds", "fcnr tax", "nri fd interest"],
  kw="nre nro fcnr nri bank", s=["itd"])
Q("nri-property", "nri", "What tax applies when an NRI sells property in India?",
  "The buyer must deduct TDS, usually on the whole price at the capital gains rate. A lower deduction certificate cuts it to the tax "
  "due on your actual gain, so apply as soon as the sale is agreed. NRIs pay 12.5% without indexation.",
  br=["lower-tds-when-an-nri-sells-property", "indexation-choice-on-property"], tl=["nri-property-tds-calculator", "repatriation-calculator"],
  alt=["nri property sale tds", "nri capital gains", "nri sell flat india"], kw="nri property sale tds 195", s=["itd"])
Q("nri-rebate", "nri", "Do NRIs get the 87A rebate?",
  "No. The rebate and the higher old-regime exemptions at 60 and 80 are for resident individuals only, so an NRI pays tax from the "
  "basic exemption limit.",
  br=["rebate-87a-new-regime", "higher-basic-exemption-for-seniors"], alt=["nri 87a rebate", "nri tax free limit"], kw="nri rebate", s=["itd"])
Q("returning-nri", "nri", "I am returning to India. What is RNOR status?",
  "For usually two, sometimes three, years after you return you can be resident but not ordinarily resident, and income you earn "
  "abroad, such as foreign interest, rent or gains, stays out of Indian tax. Status is worked out afresh each year.",
  br=["rnor-status-on-return"], tl=["rnor-calculator", "returning-nri-planner"], alt=["moving back to india", "returning nri checklist", "nre fcnr after return", "rnor", "returning nri tax", "coming back to india tax", "nri return india"],
  kw="rnor returning moving back fcnr", s=["res"])
Q("dtaa", "nri", "How do tax treaties and foreign tax credit work?",
  "India’s treaties stop the same income being fully taxed twice. NRIs can pay a treaty’s lower rate on Indian interest and dividends "
  "(with a tax residency certificate), and residents get credit for tax paid abroad if they file the foreign tax credit form.",
  br=["dtaa-relief-and-foreign-tax-credit", "foreign-tax-credit-on-rsus"], tl=["foreign-tax-credit-calculator", "dtaa-benefit-checker"],
  alt=["dtaa rate", "treaty rate on interest", "form 10f", "tax residency certificate", "dtaa benefit nri", "dtaa", "double taxation", "foreign tax credit form 67"], kw="dtaa treaty double taxation trc 10f rate", s=["itd"])

# ---- GST and business
Q("gst-register", "gst", "When must I register for GST?",
  "A business supplying within its own state needs no registration until turnover crosses ₹20 lakh for services or, in most states, "
  "₹40 lakh for goods; some north-eastern and hill states have lower limits. Selling goods to other states usually needs it from the start.",
  br=["gst-registration-threshold"], tl=["gst-registration-checker"], alt=["gst registration limit", "gst threshold", "gst number kab lena hai",
  "gst 20 lakh limit", "freelancer gst"], kw="gst registration threshold 20 lakh 40 lakh", s=["gst"])
Q("gst-composition", "gst", "What is the GST composition scheme?",
  "Small traders and manufacturers with turnover up to ₹1.5 crore can pay GST at 1% of turnover, and service providers up to ₹50 lakh at "
  "6%, with quarterly payments and one yearly return. There is no input tax credit.",
  br=["gst-composition-scheme"], tl=["gst-composition-calculator"], alt=["composition scheme", "composition gst 1 percent"], kw="composition scheme", s=["gst"])
Q("gst-itc", "gst", "What is input tax credit (ITC) under GST?",
  "A registered business gets back the GST it paid on laptops, software, rent and other business purchases by setting it off against "
  "the GST it collects. Food, personal-use cars and club memberships are blocked, and you must pay the supplier within 180 days.",
  br=["gst-input-tax-credit"], tl=["gst-itc-calculator"], alt=["itc gst", "gst input credit", "gst credit claim"], kw="itc input credit", s=["cbic"])
Q("gst-export", "gst", "Do I charge GST on export of services?",
  "Exports of services can be billed without paying IGST if you file a Letter of Undertaking (LUT) each year before 1 April, instead of "
  "paying and claiming a refund. Payment must come in within the time allowed, usually a year.",
  br=["export-services-under-lut"], tl=["gst-export-checker"], alt=["lut gst", "export of services gst", "foreign client gst freelancer"],
  kw="lut export igst", s=["cbic"])
Q("gst-rates", "gst", "What are the GST rates now?",
  "Since 22 September 2025 most goods and services are at 5% or 18%, with 40% on a short list of luxury and sin goods; some items "
  "are exempt or have special rates. Check the exact rate for your item on the GST portal or CBIC notifications.",
  tl=["gst-calculator"], alt=["gst slabs", "gst rate list", "18 percent gst", "gst 2.0", "gst rate change"], kw="gst rates 5 18 40 slab", s=["cbic"])
Q("gst-due", "gst", "When are GST returns due?",
  "Monthly filers file GSTR-1 by the 11th and GSTR-3B by the 20th of the next month; quarterly filers under QRMP have their own "
  "dates. Check the GST portal calendar for the exact date, as extensions are common.",
  tl=["gst-due-dates"], alt=["gstr-3b due date", "gstr 1 due date", "gst return last date", "gst filing dates"], kw="gstr gstr-1 gstr-3b return due", s=["gst"])
Q("presumptive-pro", "biz", "What is presumptive tax for freelancers and professionals?",
  "Under section 58 (old 44ADA), doctors, lawyers, engineers, consultants and other listed professionals with receipts up to ₹75 lakh "
  "(₹50 lakh if over 5% came in cash) can declare half as profit and keep no books. Declare less and you need books and a tax audit.",
  br=["presumptive-tax-for-professionals", "home-office-costs-for-freelancers"], tl=["freelancer-tax-calculator", "presumptive-tax-calculator", "business-cash-flow-planner"],
  alt=["how much to set aside for tax freelancer", "freelancer tax set aside", "freelancer cash flow tax", "44ada", "freelancer income tax", "freelancer tax india", "consultant presumptive tax", "freelance tax kaise bharein"], kw="freelancer professional 44ada presumptive set aside cash flow", s=["itd"])
Q("presumptive-biz", "biz", "What is presumptive tax for a small business?",
  "Under section 58 (old 44AD), a business with turnover up to ₹3 crore (if cash receipts are 5% or less; ₹2 crore otherwise) can declare 6% of "
  "digital receipts and 8% of cash receipts as profit, with no books or audit. Leave the scheme and you can’t return for five years.",
  br=["presumptive-tax-for-small-business"], tl=["presumptive-tax-calculator"], alt=["44ad", "small business tax", "presumptive taxation 8 percent",
  "shop owner tax"], kw="44ad small business presumptive 6 8", s=["itd"])
Q("tax-audit", "biz", "When do I need a tax audit?",
  "Business turnover above ₹1 crore (₹10 crore if cash receipts and payments are each 5% or less), or professional receipts above ₹50 lakh, "
  "need a tax audit when you keep books. Declaring less than the presumptive profit with income above the basic exemption also needs one.",
  br=["business-expenses", "presumptive-tax-for-small-business"], tl=["tax-audit-checker"], alt=["tax audit limit", "44ab", "audit turnover limit"],
  kw="tax audit 44ab turnover", s=["itd"])
Q("freelancer-tds", "biz", "My clients deduct TDS from my fees. Can it be reduced?",
  "Yes. If your tax for the year will be lower than the TDS, apply for a lower or nil deduction certificate in Form 128 (the old Form 13) "
  "instead of waiting months for a refund. It lowers TDS, not tax, so pay any tax still due as advance tax.",
  br=["lower-tds-certificate"], alt=["freelancer tds 10 percent", "lower deduction certificate", "form 13 lower tds"], kw="freelancer tds 194j lower certificate", s=["itd"])
Q("business-expenses", "biz", "What business expenses can I deduct?",
  "If you keep books instead of using presumptive tax, every expense laid out wholly for the business comes off its income: rent, staff, "
  "internet, software, travel and professional fees. Personal spending, fines and penalties never count; presumptive taxpayers claim none.",
  br=["business-expenses", "depreciation-and-the-180-day-rule", "home-office-costs-for-freelancers"], tl=["business-capex-tax-calculator"],
  alt=["business deductions", "depreciation and buying before october", "depreciation 180 day rule", "laptop machinery used under 180 days half depreciation",
  "freelancer expenses deduction", "home office expenses"], kw="business expenses deduction depreciation", s=["itd"])
Q("startup", "biz", "What tax benefits do startups get?",
  "A DPIIT-recognised startup company or LLP incorporated before 1 April 2030 can deduct all its profit for any three straight years "
  "out of its first ten, once it has the Inter-Ministerial Board certificate. Not if the company chooses the 22% rate under section 200 (old 115BAA). "
  "Angel tax no longer applies to share premium.",
  br=["startup-tax-holiday", "no-angel-tax"], alt=["startup tax holiday", "80-iac", "angel tax"], kw="startup dpiit holiday angel", s=["startup"])
Q("msme-45", "biz", "Do I have to pay small suppliers within 45 days?",
  "Pay registered micro and small suppliers within the agreed time, at most 45 days (15 with no written agreement). A bill still unpaid "
  "and overdue at 31 March isn’t deductible until the year you pay it.",
  br=["pay-msme-suppliers-within-45-days"], tl=["msme-payment-tracker"], alt=["43b(h)", "msme payment rule", "msme 45 days"], kw="msme 43bh 45 days", s=["itd"])
Q("cash-limits", "biz", "Can I take, receive or repay money in cash?",
  "Take or repay a loan or property advance of ₹20,000 or more, or receive ₹2 lakh or more, only by bank: cash draws a penalty equal to "
  "the amount. A business cost paid over ₹10,000 in cash in a day isn’t deductible.",
  br=["cash-payment-limits"], tl=["cash-rules-checker", "family-loan-note-generator"],
  alt=["269ss", "269st", "269t", "40a(3)", "cash loan limit", "cash receipt limit 2 lakh", "cash payment limit 10000",
       "cash expense disallowed", "property advance in cash", "repay loan in cash", "cash loan from a friend",
       "cash mein kitna le sakte hain", "2 lakh se zyada cash", "cash me loan wapas kar sakte hain"],
  kw="cash loan deposit advance receive repay 20000 2 lakh 10000 penalty 185 186 188 269ss 269st 269t 40a(3)", s=["itd"])
Q("family-loan", "family", "Can I lend money to or borrow from family, and in cash?",
  "Yes, and a family loan can be interest-free. Taking a loan of ₹20,000 or more in cash is not allowed, nor is repaying one in cash "
  "when it is ₹20,000 or more with interest; there is no exception for relatives, and the penalty can equal the amount. Interest the "
  "lender receives is their income. Interest on a family loan for a home can come off like bank-loan interest in the old regime, with "
  "the lender’s certificate. Bank records count most; a signed note helps.",
  br=["cash-payment-limits", "loan-from-family-for-a-home", "gifts-from-relatives"],
  tl=["family-loan-note-generator", "cash-rules-checker"],
  alt=["family se loan liya cash mein", "loan from parents", "loan from relative tax", "loan agreement with family",
       "interest free loan from father", "loan to brother", "parents se loan liya", "family loan note", "friendly loan agreement",
       "bhai ko udhaar diya", "can i take loan from my brother in cash"],
  kw="family loan lend borrow relative parents brother interest-free udhaar note agreement", s=["itd"])

# ---- family
Q("clubbing", "family", "Does my spouse’s income get added to mine?",
  "Income from money you gift your spouse is taxed as yours. A genuine loan at interest, your spouse’s own savings, and income earned on "
  "reinvested income are taxed as theirs. A minor child’s investment income is added to the parent who earns more, with ₹1,500 per child exempt "
  "in the old regime.",
  br=["avoid-clubbing-with-your-spouse", "minor-child-income-1500", "minor-child-with-disability"], tl=["child-income-clubbing-calculator",
  "couple-tax-planner"], alt=["clubbing of income", "minor child income added to the parent who earns more", "spouse gift clubbing", "wife income clubbing", "minor child income tax"], kw="clubbing spouse minor child", s=["itd"])
Q("huf", "family", "What is an HUF and does it save tax?",
  "A Hindu Undivided Family files its own return with its own slabs and, in the old regime, its own section 123 and 126 (old 80C and 80D) deductions, so income from family "
  "property or gifts to the HUF is taxed apart from yours. It can’t take the section 156 (old 87A) rebate, and your salary can’t go through it.",
  br=["huf-as-a-separate-taxpayer"], tl=["huf-tax-calculator"], alt=["huf tax saving", "hindu undivided family tax", "huf pan"], kw="huf hindu undivided family", s=["itd"])
Q("parents-invest", "family", "Can I invest in my parents’ names to save tax?",
  "Money you gift your parents is theirs, so its interest is taxed at their lower slab, and a parent 60 or older can deduct ₹50,000 of "
  "deposit interest in the old regime. The money is legally theirs and passes by their will or by law, not back to you.",
  br=["invest-in-your-parents-names", "gifts-from-relatives"], tl=["parents-tax-planner"], alt=["fd in parents name tax", "gift money to parents"],
  kw="parents investment name", s=["itd"])
Q("child-gifts", "family", "Can I give money to my grown-up children to save tax?",
  "Money you give a son or daughter who is 18 or older becomes theirs, so what it earns is taxed in their hands. Gifts to a child under 18 "
  "are clubbed with your income, and money given to your son’s wife is clubbed back with you.",
  br=["gifts-to-adult-children"], alt=["gift to son tax", "gift to daughter tax"], kw="gift children adult", s=["itd"])
Q("tuition", "family", "Are my children’s school fees deductible?",
  "Tuition fees you pay to a school, college or university in India count for section 123 (old 80C) in the old regime, for up to two children per parent. "
  "Development fees, donations and transport don’t count.",
  br=["childrens-tuition-fees", "childrens-education-allowance"], tl=["education-cost-planner"], alt=["child education planning", "study abroad cost", "education fund for child", "school fees tax benefit", "tuition fee 80c", "children education allowance"],
  kw="school fees tuition children education planning study abroad", s=["itd"])

# ---- more
Q("what-is-this", "misc", "What can Ask TaxBachat do?",
  "I search TaxBachat’s own pages: {nb} tax breaks, its calculators and about a hundred common questions. I can also work out income tax "
  "on a salary in both regimes if you type the amount. I am not an AI chatbot, so for anything I don’t cover I will say so and offer "
  "to hand your question to Claude or ChatGPT.",
  alt=["help", "how does this work", "what can i ask", "hi", "hello", "namaste"], kw="help hello hi about", s=["itd"])

Q("vrs-retrenchment", "salary", "Is VRS or retrenchment compensation taxable?",
  "Compensation under a voluntary retirement scheme is tax-free up to ₹5 lakh, once in a lifetime, in both regimes. Compensation when "
  "you are laid off is tax-free up to the lower of ₹5 lakh and 15 days’ average pay for each year of service, in both regimes, but only for a “workman” under labour law: most managers and many supervisors are not covered.",
  br=["voluntary-retirement-compensation", "retrenchment-compensation"], tl=["full-and-final-settlement-calculator"],
  alt=["vrs compensation tax", "voluntary retirement tax free", "retrenchment compensation tax", "layoff compensation taxable",
       "vrs ka paisa tax free hai", "severance pay tax"], kw="vrs voluntary retirement retrenchment layoff severance compensation", s=["itd"])
# ---- answers that give every guide a home
Q("pension-lump-family", "salary", "Is commuted pension or family pension taxable?",
  "Taking part of your pension as a lump sum is tax-free in full for government employees; others get a third of the full commuted value "
  "tax-free if they also got gratuity, or half if they didn’t. A family pension, paid to the family after an employee dies, is taxed only "
  "after a deduction of a third of it, capped at ₹25,000 in the new regime and ₹15,000 in the old.",
  br=["commuted-pension", "family-pension-deduction"], tl=["family-pension-tax-calculator"],
  alt=["commuted pension taxable", "pension lump sum tax", "family pension tax", "family pension deduction", "pension commutation tax",
       "family pension par tax"], kw="commuted commutation family pension lump sum", s=["itd"])
Q("employer-housing-loans", "salary", "Are company housing, employer loans and group health cover taxed?",
  "A house your employer owns and gives you is taxed on only 10%, 7.5% or 5% of your salary, by city size, in both regimes. A loan from "
  "your employer at little or no interest isn’t taxed as a perk if your loans from it total ₹2 lakh or less. Health insurance your "
  "employer buys for you and your family is not added to your taxable salary, in either regime.",
  br=["housing-from-your-employer", "interest-free-loans-from-your-employer", "employer-group-health-insurance"],
  tl=["employer-perks-tax-checker"],
  alt=["company accommodation perquisite", "rent free accommodation tax", "interest free loan from employer perquisite", "employer loan perk",
       "group health insurance taxable", "company quarter tax"], kw="perquisite perk accommodation housing employer loan group health insurance", s=["itd"])
Q("work-allowances", "salary", "Are travel, daily and hostel allowances tax-free?",
  "Allowances for travel on tour or transfer, daily allowance while away on duty, and conveyance for official work are tax-free to the "
  "extent you spend them on work, in both regimes. A hostel allowance of ₹9,000 a month for each of two children is tax-free from "
  "April 2026, in the old regime only.",
  br=["travel-and-daily-allowances-for-work", "hostel-allowance"], tl=["employer-perks-tax-checker", "relocation-allowance-calculator"],
  alt=["relocation allowance taxable", "relocation bonus tax", "transfer allowance tax", "packers and movers reimbursement tax", "shifting allowance tax", "daily allowance taxable", "travel allowance tax", "tour allowance", "conveyance allowance", "hostel allowance exemption",
       "children hostel allowance"], kw="travel daily conveyance tour transfer hostel allowance relocation packers movers", s=["itd"])
Q("nsc", "deductions", "Is NSC interest taxable, and does it count for 80C?",
  "NSC is a five-year post office certificate. What you put in counts for section 123 (old 80C) in the old regime, and so does each year’s interest, "
  "which is reinvested, but the interest is taxable.",
  br=["nsc"], tl=["nsc-calculator"], alt=["nsc interest taxable", "national savings certificate tax", "nsc 80c", "nsc par tax lagta hai"],
  kw="nsc national savings certificate post office", s=["itd"])
Q("presumptive-goods-vehicles", "biz", "How is a truck or goods vehicle owner taxed?",
  "Own up to 10 goods vehicles? Profit is taken as ₹1,000 a month per tonne of each heavy vehicle’s registered GVW (gross vehicle rating) and ₹7,500 a month for "
  "each other one, or more if you really earn more, with no books or audit (section 58, old 44AE).",
  br=["presumptive-tax-for-goods-vehicles"], tl=["presumptive-tax-calculator"],
  alt=["44ae", "own up to 10 goods vehicles", "truck owner tax", "transporter income tax", "goods vehicle presumptive tax", "truck wale ka tax"],
  kw="44ae truck lorry goods vehicle transport presumptive", s=["itd"])
Q("pay-family", "biz", "Can I pay my family a salary from my business?",
  "A parent or adult child who really works in your business can be paid a fair salary: it comes off your business income and is taxed "
  "at their own slab, often nil with the ₹12 lakh rebate.",
  br=["pay-family-for-real-work"], alt=["salary to family member business", "pay salary to parents from business",
       "pay son salary in business", "family ko salary dena"], kw="family salary business relative wages", s=["itd"])
Q("foreign-retirement-89a", "nri", "How is my US 401(k) or foreign pension account taxed in India?",
  "Back from the US, UK or Canada with a 401(k), IRA or pension account there? You can choose to pay Indian tax on its growth only when "
  "you withdraw, as those countries do, instead of every year (section 158, old 89A).",
  br=["foreign-retirement-accounts-89a"], alt=["401k tax india", "89a relief", "ira tax india", "foreign pension account tax",
       "returning nri 401k"], kw="401k ira 89a foreign retirement pension account", s=["itd"])

Q("tax-free-receipts", "misc", "Are scholarships, Agniveer Seva Nidhi or accident compensation taxable?",
  "Several receipts are tax-free. A scholarship granted to meet the cost of education is fully tax-free, whoever pays it. For Agniveers, "
  "the Seva Nidhi paid out after four years is tax-free. From 2026-27, interest a Motor Accident Claims Tribunal awards on compensation "
  "is tax-free, with no TDS. Government compensation for a disaster such as a flood, cyclone or earthquake is tax-free, and so are "
  "pensions for gallantry awards and the disability pension of forces personnel invalided out because of their service.",
  br=["scholarships", "agniveer-corpus-fund", "mact-interest", "disaster-compensation", "gallantry-and-disability-pensions"],
  tl=["income-heads-finder"],
  alt=["is scholarship taxable", "scholarship tax free", "agniveer seva nidhi tax", "agniveer corpus fund tax", "mact interest taxable",
       "accident claim interest tax", "flood compensation taxable", "disability pension tax free", "gallantry award pension tax",
       "scholarship par tax lagta hai"], kw="scholarship agniveer seva nidhi mact accident claim disaster flood gallantry disability pension tax-free", s=["itd"])
Q("sikkim-tribal", "misc", "Do Sikkimese people and Scheduled Tribe members in the North-East pay income tax?",
  "A Sikkimese individual pays no income tax on income from a source in Sikkim, or on dividends and interest on securities. A member of "
  "a Scheduled Tribe living in Arunachal Pradesh, Manipur, Mizoram, Nagaland, Tripura, specified tribal areas of Assam and Meghalaya, or "
  "Ladakh pays no tax on income from there, or on dividends and interest on securities.",
  br=["sikkim-income-exemption", "scheduled-tribe-exemption"],
  alt=["sikkim income tax exemption", "scheduled tribe income tax", "st exemption income tax north east", "ladakh tribal income tax"],
  kw="sikkim sikkimese scheduled tribe st north east ladakh exemption", s=["itd"])
Q("small-savings-old", "invest", "Is Mahila Samman, PMVVY or tax-free bond income taxable?",
  "Mahila Samman Savings Certificate interest was always taxable and never counted for section 123 (old 80C); it took new money only until 31 March 2025. "
  "The PMVVY pension, from the LIC scheme closed to new buyers on 31 March 2023, is taxable. Interest on tax-free bonds from public-sector "
  "companies such as NHAI, REC, PFC and IRFC is fully tax-free in both regimes, even bought on the stock exchange; gains on selling them are taxed.",
  br=["mahila-samman-savings-certificate", "pradhan-mantri-vaya-vandana-yojana", "tax-free-bonds"],
  tl=["deposit-interest-tax-calculator", "nsc-calculator", "kvp-calculator"],
  alt=["mahila samman certificate interest taxable", "pradhan mantri vaya vandana yojana", "mahila samman savings certificate tax", "pmvvy pension taxable",
       "vaya vandana tax", "tax free bonds interest", "nhai tax free bond", "mahila samman par tax"],
  kw="mahila samman mssc pmvvy vaya vandana tax-free bonds nhai rec pfc irfc", s=["itd"])
Q("employer-allowances", "salary", "Are uniform, phone bill and transport allowances tax-free?",
  "What you actually spend on a uniform your job needs is tax-free in the old regime. Phone bills, mobile included, that your employer "
  "pays or repays for official use and against the bills are not a taxable perk, in either regime; the rule does not name broadband, so ask "
  "payroll about an internet bill. Transport allowance is tax-free, up to ₹15,000 a month in metro cities and ₹8,000 elsewhere, only for "
  "employees with certain disabilities. The old ₹15,000 tax-free medical reimbursement ended in 2018-19.",
  br=["uniform-allowance", "phone-and-internet-bills", "transport-allowance-for-employees-with-a-disability", "medical-reimbursement-15000"],
  tl=["employer-perks-tax-checker", "salary-structure-optimiser"],
  alt=["uniform allowance taxable", "phone bill reimbursement tax", "mobile bill reimbursement taxable", "internet allowance tax",
       "transport allowance exemption", "medical reimbursement 15000", "conveyance allowance tax free"],
  kw="uniform phone mobile internet broadband transport conveyance medical reimbursement allowance", s=["itd"])
Q("reverse-mortgage", "invest", "Is money from a reverse mortgage taxable?",
  "No. If you are 60 or over and own your home, a reverse mortgage pays you a monthly sum or a lump sum against it. What you receive is "
  "a loan, so it isn’t taxed, and pledging the house isn’t a sale.",
  br=["reverse-mortgage"], alt=["reverse mortgage tax", "reverse mortgage income taxable", "senior citizen reverse mortgage"],
  kw="reverse mortgage senior home loan", s=["itd"])
Q("royalty", "biz", "Is there a deduction for book or patent royalty?",
  "In the old regime, a resident author can deduct up to ₹3 lakh a year of royalty from a literary, artistic or scientific book, and a "
  "resident individual who holds an Indian patent as its inventor can deduct up to ₹3 lakh a year of royalty from it.",
  br=["royalty-for-authors", "patent-royalty"], tl=["income-heads-finder"],
  alt=["author royalty tax", "book royalty deduction", "patent royalty deduction", "80qqb", "80rrb"],
  kw="royalty author book patent inventor 80qqb 80rrb", s=["itd"])
Q("other-gaps", "deductions", "Can I claim an uninsured senior’s medical bills, or extra pay for new employees?",
  "If you, your spouse or your parents are 60 or older and have no health insurance, medical bills up to ₹50,000 a year count under section 126 (old 80D) "
  "in place of premiums. A business that needs a tax audit and adds employees earning up to ₹25,000 a month can deduct an extra 30% of "
  "their pay for three years, in either regime.",
  br=["medical-bills-of-an-uninsured-senior", "new-employee-deduction"], tl=["health-insurance-80d-calculator"],
  alt=["medical bills senior citizen 80d no insurance", "medical bills of a senior with no health insurance", "extra 30% for hiring new employees", "parents medical expenses without insurance", "80jjaa new employee deduction",
       "additional employee cost deduction"], kw="uninsured senior medical bills 80d 80jjaa new employees", s=["itd"])

Q("chit-fund-tax", "invest", "Is chit fund income taxable?",
  "Not safely tax-free. Add up what you paid in and what you received (the prize and any dividends); the cautious way is to report any net "
  "gain as income from other sources. Tribunals have taken both views on whether the dividend is taxable, and we found no ruling that settles "
  "it for an individual subscriber. The discount you give up by taking the pot early is not clearly deductible if you are not in business.",
  br=["chit-fund-gain-reporting"], tl=["chit-fund-return-calculator"], pg=["chit-fund-tax-guide/"],
  alt=["chit fund tax", "is chit fund dividend taxable", "chit fund dividend tax free", "kuri tax", "chit fund gain taxable",
       "chit fund discount deductible", "tax on chit fund prize money"], kw="chit fund kuri dividend prize discount foreman", s=["itd"])
Q("chit-fund-return", "invest", "What interest rate does a chit fund give?",
  "A chit pays no stated interest. What you earn or pay depends on when you take the pot and the discount you accept, so it is worked out "
  "as a yearly rate from your own instalments and receipts. The chit fund return calculator does that.",
  tl=["chit-fund-return-calculator", "chit-bid-decision"], pg=["chit-fund-tax-guide/"],
  alt=["should i bid in chit", "chit bid take pot now or wait", "chit lifting decision", "chit uthana chahiye ya nahi", "chit fund interest rate", "chit fund return", "chit fund irr", "chit fund returns calculator", "is chit fund better than fd"],
  kw="chit fund kuri return interest irr bid pot auction", s=["itd"])
Q("chit-fund-safe", "invest", "Is my chit fund safe?",
  "A chit is a savings and credit arrangement, not an investment with a return, and its safety depends on the foreman. Check that the chit is "
  "registered with your state’s Registrar of Chits, that the commission is within the legal cap, and that you get a receipt for every "
  "instalment. Be wary of a promised fixed return, or of being pushed to bring in new members.",
  pg=["chit-fund-safety-checklist/"], tl=["chit-fund-return-calculator"],
  alt=["is chit fund safe", "chit fund fraud", "chit fund registered", "how to check a chit fund", "kuri safe", "chit fund cheating"],
  kw="chit fund kuri safe registered foreman registrar fraud", s=["itd"])
# ---- round 53 guides
Q("rent-no-hra", "deductions", "I pay rent but get no HRA. Can I deduct the rent?",
  "Yes, in the old regime, if you are self-employed or your salary has no HRA (section 134, old 80GG): the least of ₹5,000 a month, 25% of total income "
  "and rent minus 10% of total income. You, your spouse or minor child must own no home where you live or work. File Form 31 (it "
  "replaced Form 10BA) on the e-filing portal, then your return.",
  br=["rent-without-hra-80gg"], tl=["hra-calculator"],
  alt=["80gg", "rent deduction without hra", "self employed rent deduction", "freelancer rent deduction", "form 10ba", "form 31 rent",
       "hra nahi milta rent deduction"], kw="80gg rent no hra form 31 10ba self-employed freelancer", s=["itd"])
Q("posting-allowances", "salary", "Are field-area, remote-area, underground or running allowances tax-free?",
  "In the old regime only, up to fixed limits: field-area, high-altitude, island and Siachen allowances from ₹4,500 a month to ₹42,500 "
  "for Siachen; remote-area allowances up to ₹7,000, ₹4,500 or ₹1,500 a month by place; underground allowance for miners up to 15% of "
  "basic pay; and 70% of a running allowance for transport staff, up to ₹25,000 a month. Anything above the limit is salary.",
  br=["armed-forces-field-and-high-altitude-allowances", "remote-area-allowance", "underground-allowance-for-miners",
      "running-allowance-for-transport-staff"], tl=["special-allowances-calculator"],
  alt=["special allowance tax free kitna", "tough location allowance", "special allowances calculator", "siachen allowance tax", "high altitude allowance exemption", "field area allowance", "remote area allowance", "army allowance tax free",
       "underground allowance", "running allowance railway", "loco pilot running allowance"],
  kw="field area high altitude island siachen remote tough location underground mine miner running transport railway army forces", s=["itd"])
Q("work-expense-allowances", "salary", "Are research, helper, MP and MLA allowances tax-free?",
  "In the old regime only. An academic, research and training allowance for teachers and researchers, and a helper allowance for "
  "official work, are tax-free to the extent you spend them on that. The daily allowance of MPs and MLAs, and their constituency "
  "allowances, are tax-free too.",
  br=["academic-and-research-allowance", "helper-allowance", "mp-and-mla-allowances"], tl=["special-allowances-calculator"],
  alt=["research allowance taxable", "book allowance tax", "academic allowance exemption", "helper allowance", "mp salary tax",
       "mla allowance tax", "constituency allowance"], kw="academic research book teacher professor helper mp mla constituency legislator", s=["itd"])
Q("employer-devices-schooling", "salary", "Is a laptop, my child’s schooling or hospital treatment from my employer taxed?",
  "Not in either regime. Using a laptop, tablet or phone your employer owns or hires isn’t a taxable perk, even at home. Free education "
  "for your child at a school your employer owns, or because of your job, isn’t taxed up to ₹3,000 a month a child. Treatment your "
  "employer pays for a serious illness on the prescribed list, such as cancer or heart surgery, in an approved hospital isn’t a perk.",
  br=["laptop-from-your-employer", "free-education-for-employees-children", "employer-paid-hospital-treatment"], tl=["employer-perks-tax-checker"],
  alt=["company laptop perquisite", "office laptop tax", "company phone perk", "free education employer children", "employer school fees perk",
       "employer paid hospital bill", "medical treatment by employer taxable"],
  kw="laptop tablet mobile phone computer device school education children hospital treatment cancer illness perk", s=["itd"])
Q("huf-firm-share", "family", "Is money from my HUF or my share of a firm’s profit taxed?",
  "No, in either regime. What a member receives out of an HUF’s income isn’t taxed, as the HUF pays tax on it. A partner’s share of "
  "firm profit isn’t taxed again either. The firm, taxed at 30%, deducts working partners’ pay and up to 12% simple interest on capital "
  "if the deed allows; partners pay tax on those at their own slab rates.",
  br=["money-from-your-huf", "partners-share-of-firm-profit", "partner-salary-and-interest-from-a-firm"],
  tl=["partner-remuneration-calculator", "huf-tax-calculator"],
  alt=["huf money taxable for member", "partner share of profit taxable", "partnership firm profit share tax", "partner remuneration tax",
       "interest on partner capital", "40(b)", "partner salary limit firm", "how much partner salary can a firm deduct",
       "partner remuneration limit book profit", "firm partner ko kitna salary de sakti hai", "llp partner remuneration"], kw="huf member partner partnership firm share profit remuneration interest capital deed", s=["itd"])
Q("business-timing", "biz", "Can I deduct unpaid bills, bad debts or setting-up costs?",
  "Taxes, the employer’s PF, staff bonus and bank interest count for 2026-27 if paid by your return’s due date (section 37, old 43B). A debt already counted "
  "as income comes off in the year you write it off as irrecoverable. Costs of setting up, extending or adding a unit, such as project "
  "reports and market surveys, come off a fifth a year for five years (section 44, old 35D). Both regimes.",
  br=["pay-taxes-bonus-and-loan-interest-before-filing", "write-off-bad-debts", "preliminary-expenses-over-five-years"], tl=["business-expense-calculator"],
  alt=["43b", "bad debt written off", "irrecoverable debt deduction", "35d", "preliminary expenses", "bonus paid before return",
       "gst paid late deduction"], kw="43b unpaid bonus bank interest bad debt write off preliminary setting up project report", s=["itd"])
Q("research-machinery", "biz", "What deductions are there for research or new machinery?",
  "A business doing scientific research for its own work deducts the full cost in the year spent, equipment included but not land, in "
  "both regimes. In the old regime, donations to approved research bodies come off business income in full, and manufacturers write off an "
  "extra 20% of new plant and machinery in the year it is put to use.",
  br=["in-house-scientific-research", "business-donations-for-research", "additional-depreciation-on-new-machinery"],
  tl=["business-capex-tax-calculator"],
  alt=["r&d deduction", "donations for research from a business", "scientific research deduction", "35(1)", "additional depreciation", "32(1)(iia)", "research donation business",
       "machinery depreciation tax", "new machinery tax benefit", "plant and machinery depreciation", "machine kharidne par tax bachat",
       "capital expenditure tax saving business"],
  kw="research r&d scientific equipment donation university machinery plant manufacturer additional depreciation", s=["itd"])
Q("plantations", "biz", "How are tea, coffee and rubber growers taxed?",
  "If you grow and process your own, only part of the income is business income: 40% for tea, 25% for coffee grown and cured (40% if also "
  "roasted and ground) and 35% for rubber; the rest is agricultural. In the old regime, deposits with NABARD or the Board’s scheme come "
  "off profit, up to 40% of it. A notified Board subsidy to replant is tax-free.",
  br=["tea-coffee-and-rubber-growers", "tea-coffee-and-rubber-development-account", "plantation-replanting-subsidy"],
  alt=["tea estate income tax", "coffee plantation tax", "rubber plantation tax", "rule 7a 7b 8", "33ab", "replanting subsidy taxable", "cardamom subsidy"],
  kw="tea coffee rubber cardamom plantation estate grower nabard board subsidy replant", s=["itd"])
Q("ups-superannuation", "salary", "Are Unified Pension Scheme or superannuation fund lump sums taxable?",
  "Not at retirement, in either regime. Central government staff in the UPS take two lump sums tax-free: a tenth of last basic pay and "
  "DA for each six months of service, and up to 60% of their own corpus. An approved superannuation fund’s payout is tax-free on death, "
  "as a lump sum in place of the annuity at retirement or incapacity, or moved into NPS. Annuities and the assured payout are taxed as pension.",
  br=["unified-pension-scheme-lump-sums", "superannuation-fund-payouts"],
  alt=["ups lump sum tax", "unified pension scheme tax", "ups 60 percent withdrawal tax", "superannuation fund withdrawal tax",
       "superannuation commutation tax free", "superannuation transfer to nps"], kw="ups unified pension scheme superannuation fund annuity lump sum corpus", s=["itd"])
Q("perk-tax-abroad", "salary", "Is the tax my employer pays on my perks, or a government posting abroad allowance, taxed?",
  "Neither, in both regimes. If your employer chooses to pay the income tax on a perk in kind, such as a company flat or car, that tax "
  "isn’t added to your income, though the perk itself is still taxed. An Indian citizen in government service posted abroad gets the "
  "allowances and perks paid abroad tax-free; the salary itself is taxed in India.",
  br=["tax-on-perks-paid-by-your-employer", "allowances-for-government-service-abroad"], tl=["employer-perks-tax-checker"],
  alt=["employer paid tax on perquisites", "10(10cc)", "tax borne by employer", "foreign allowance government employee",
       "embassy staff allowance tax", "10(7)"], kw="employer bears tax perquisite perk in kind foreign allowance embassy mission abroad government", s=["itd"])
Q("capital-spending-35ad", "biz", "Can a cold chain, warehouse, hotel or hospital deduct its capital spending?",
  "Yes, in the old regime. A new cold chain, farm-produce or sugar warehouse, two-star-plus hotel, 100-bed hospital, notified affordable "
  "housing project, bee-keeping or other listed business deducts all its capital spending except land, goodwill and financial instruments "
  "in the year spent (section 46, old 35AD). The asset then gets no depreciation.",
  br=["capital-spending-of-specified-businesses"],
  alt=["35ad", "cold storage deduction", "warehouse capital expenditure deduction", "hotel capital expenditure deduction",
       "hospital 100 beds deduction"], kw="35ad cold chain warehouse hotel hospital affordable housing capital expenditure specified business", s=["itd"])
Q("factory-waste-awards", "misc", "Are a government award, factory relocation gains or waste-processing profit taxed?",
  "An award the government set up, or one the central government approved, is tax-free in both regimes. Gains on factory land the government "
  "takes, or on moving a factory out of a city or into an SEZ, aren’t taxed to the extent you reinvest. In the old regime, profit from "
  "processing biodegradable waste is fully deducted for its first five years.",
  br=["government-awards-and-rewards", "factory-land-taken-by-the-government", "shift-a-factory-out-of-a-city", "biodegradable-waste-business"],
  alt=["award money taxable", "moving a factory out of a notified urban area", "prize from government tax free", "10(17a)", "54d", "54g", "compulsory acquisition factory", "80jja",
       "biodegradable waste deduction"], kw="award prize reward government factory acquisition relocation urban sez biodegradable waste bio-gas", s=["itd"])

Q("cooperative-society-80p", "biz", "Can a co-operative society deduct its profit?",
  "Yes, a co-operative society, not its members, deducts all its profit from credit to members, a cottage industry, marketing members’ "
  "crops, fishing or supplying members’ milk, plus interest from other co-operatives and godown rent (80P, now section 149). Profit from "
  "other activities comes off up to ₹1 lakh for a consumers’ society or ₹50,000 for others. Lost if the society opts for the 22% or 15% rate.",
  br=["co-operative-society-deduction"], tl=["which-itr-form"],
  alt=["80p", "80p deduction", "section 149 co-operative", "cooperative society deduction", "co-op society income tax",
       "credit society tax exemption", "milk society tax", "dairy cooperative income tax"],
  kw="80p co-operative cooperative coop society credit dairy milk fishing godown warehouse consumers primary agricultural pacs", s=["itd"])

# ---- Schedules II, III, XV and Chapter VIII sweep (salary, savings, health, home and investing breaks): keep to this block
Q("nps-nominee-death", "deductions", "Is NPS money paid to a nominee after the subscriber’s death taxed?",
  "No, in both regimes. What the nominee receives when the account is closed on the subscriber’s death is not the nominee’s income "
  "(section 124(7)), and it isn’t capped at 60% as at retirement. The same holds for an NPS Vatsalya account closed on the child’s death. "
  "A pension from an annuity bought with the money is taxed as income.",
  br=["nps-paid-to-nominee-on-death", "nps-lump-sum-at-60"],
  alt=["nps death claim tax", "nps nominee tax", "nps after death taxable", "nps vatsalya child death", "80ccd(4)",
       "husband nps death claim tax", "nps death benefit income tax"], kw="nps nominee death claim legal heir vatsalya deceased subscriber", s=["itd"])
Q("gpf-govt", "deductions", "Is GPF interest and withdrawal tax-free for government employees?",
  "Yes, in both regimes, and your GPF subscriptions count for section 123 (old 80C) in the old regime. Interest on subscriptions above ₹5 lakh in a year, "
  "made since April 2021, is taxed each year; the limit is ₹5 lakh because the government adds no contribution. Withdrawals and the "
  "final payout are tax-free.",
  br=["general-provident-fund-gpf"],
  alt=["gpf", "general provident fund tax", "gpf interest taxable", "gpf 80c", "gpf 5 lakh limit", "gpf final payment tax",
       "sarkari pf tax"], kw="gpf general provident fund government employee subscription interest 1925", s=["itd"])
Q("nps-tier2-tax-saver", "deductions", "Do NPS Tier II deposits get a tax deduction?",
  "Only for central government employees, through the NPS Tier II Tax Saver Scheme: deposits count for section 123 (old 80C) in the old regime, within "
  "the ₹1.5 lakh limit, and are locked in for three years. Ordinary Tier II deposits get no deduction; the extra ₹50,000 under section 124 (old 80CCD(1B)) "
  "is for Tier I only.",
  br=["nps-tier-2-tax-saver", "nps-extra-50000"],
  alt=["nps tier 2 80c", "tier ii tax saver", "nps tier 2 tax benefit", "tts nps", "tier 2 nps deduction central government"],
  kw="nps tier ii tier 2 tax saver tts central government lock-in", s=["itd"])
Q("insurer-pension-plan", "deductions", "Does an LIC pension plan premium save tax?",
  "In the old regime, yes: premiums for a pension or annuity plan of LIC or another insurer count under section 123 (the old 80C and 80CCC), within the "
  "₹1.5 lakh limit. The pension it later pays is taxed as income, and if you surrender the plan the amount you get back is taxed in "
  "that year.",
  br=["pension-plans-from-insurers", "section-80c"],
  alt=["80ccc", "pension plan tax benefit", "lic pension plan 80c", "annuity plan premium deduction", "deferred annuity tax",
       "retirement plan insurance tax", "pension policy surrender tax"], kw="80ccc pension plan annuity lic insurer deferred retirement surrender", s=["itd"])
Q("gold-monetisation", "invest", "Is interest from the Gold Monetisation Scheme taxable?",
  "No. Interest on Gold Monetisation Scheme deposit certificates is tax-free in both regimes, and the certificates aren’t capital "
  "assets. The government’s medium and long-term deposits stopped taking gold on 26 March 2025; banks may still offer short-term "
  "deposits at their discretion.",
  br=["gold-monetisation-scheme"],
  alt=["gms interest tax", "gold deposit scheme tax", "gold monetization scheme", "gold deposit interest taxable", "bank gold deposit"],
  kw="gold monetisation monetization gms deposit certificate jewellery bank", s=["itd"])
# ---- end of the Schedules II, III, XV and Chapter VIII sweep block

# ---- BEGIN business-computation block (books, audit limit, unabsorbed depreciation, slump sale, patent and carbon-credit rates)
Q("books-of-account", "biz", "Do I need to keep books of account for my business?",
  "Doctors, lawyers, engineers, architects, accountants, technical consultants, interior decorators, IT professionals and company "
  "secretaries always do. Any other individual or HUF needs books only if business income went over ₹2.5 lakh or turnover over ₹25 lakh "
  "in any of the last three years (₹1.2 lakh and ₹10 lakh for a firm), or if they declare less than the presumptive profit (44AA, now "
  "section 62). The penalty for not keeping required books is ₹25,000.",
  br=["when-you-need-books-of-account", "presumptive-tax-for-small-business"], tl=["tax-audit-checker", "presumptive-tax-calculator"],
  alt=["44aa", "books of account limit", "maintenance of books of account", "do i need to maintain books", "small shop books of account",
       "hisab kitab rakhna zaroori hai", "section 62 books"],
  kw="books account maintain 44aa ledger cash book 2.5 lakh 25 lakh specified profession", s=["itd"])
Q("tax-audit-10-crore", "biz", "Is the tax audit limit ₹10 crore if my payments are digital?",
  "Yes, for a business: if cash is no more than 5% of what you receive and 5% of what you pay, no tax audit is needed until turnover passes "
  "₹10 crore, instead of ₹1 crore. A cheque that isn’t account payee counts as cash. For a profession the limit is ₹50 lakh of receipts, "
  "and declaring the presumptive profit needs no audit at all. The report is due a month before the return.",
  br=["tax-audit-limit-with-digital-payments"], tl=["tax-audit-checker"],
  alt=["10 crore audit limit", "tax audit limit digital transactions", "audit limit 5 percent cash", "44ab 10 crore",
       "tax audit due date", "tax audit penalty"],
  kw="tax audit 10 crore digital cash 5 percent 44ab section 63 form 26", s=["itd"])
Q("unabsorbed-depreciation", "biz", "What happens to depreciation when my business makes a loss?",
  "Depreciation comes off only as far as the year’s business profit goes. The rest isn’t lost: it’s added to next year’s depreciation, "
  "and so on with no time limit (section 33(11), the old 32(2)), while a business loss lapses after eight years and is used first.",
  br=["unabsorbed-depreciation-carries-forward", "carry-forward-losses"], tl=["business-capex-tax-calculator"],
  alt=["unabsorbed depreciation", "32(2)", "carry forward depreciation", "depreciation in loss year", "depreciation more than profit"],
  kw="unabsorbed depreciation carry forward loss year no time limit 33(11)", s=["itd"])
Q("slump-sale", "biz", "How is selling my whole business taxed?",
  "Sold as a going concern for one lump sum, with no values put on single assets (a slump sale, section 77, the old 50B), the gain over "
  "the business’s net worth is a capital gain: long-term at 12.5% if you’ve owned it over 36 months, short-term at your slab rate otherwise. "
  "A CA has to certify the net worth, and the fair market value counts as the price.",
  br=["sell-your-business-as-a-going-concern"],
  alt=["slump sale", "50b", "sell proprietorship business tax", "sale of business as going concern", "business bechne par tax"],
  kw="slump sale going concern sell business undertaking net worth 50b 77", s=["itd"])
Q("patent-carbon-10", "biz", "Are patent royalty and carbon credits taxed at 10%?",
  "Both can be, in either regime. A resident patentee can opt, in a return filed on time, to pay 10% on royalty from a patent developed "
  "and registered in India (the old 115BBF), with no expenses deducted; stop using it in the next five years and it’s barred for five. "
  "Income from transferring carbon credits is taxed at 10% with no deduction (the old 115BBG).",
  br=["patent-royalty-taxed-at-10-percent", "carbon-credits-taxed-at-10-percent", "patent-royalty"],
  alt=["115bbf", "115bbg", "patent royalty 10 percent", "carbon credit income tax", "carbon credits taxable", "patent box india"],
  kw="patent royalty 10 percent carbon credit 115bbf 115bbg section 194", s=["itd"])
# ---- END business-computation block

# ---- BEGIN round-60 tds-late block (interest for late TDS, section 398(3), old 201(1A); late statement fee, section 427, old 234E)
Q("tds-late-interest", "filing", "What is the interest and late fee if I deduct or deposit TDS late?",
  "Two kinds of interest, both simple, for every month or part of a month: 1% from the date the TDS should have been deducted to the date "
  "you deducted it, and 1.5% from the date you deducted it to the date you deposited it, if you deposited after the due date (section "
  "398(3), the old 201(1A)). A late TDS statement, including the Form 141 for rent or a property purchase, costs ₹200 a day until it is "
  "filed, but no more than the TDS in it (section 427, the old 234E). Pay both before you file the statement. The Act doesn’t say whether "
  "a month is a calendar month, so the calculator shows both ways of counting.",
  br=["lower-tds-certificate"], tl=["tds-late-interest-fee-calculator", "tds-deductor-ledger", "tds-rate-finder"],
  alt=["201(1a)", "234e", "tds late payment interest", "interest on late deposit of tds", "tds late deduction interest", "1.5% interest tds",
       "late fee for tds return", "234e late fee", "26qb late fee", "form 141 late fee", "tds deposit late kya hoga", "tds der se jama kiya",
       "tds not deducted interest", "tds return late fee 200 per day"],
  kw="tds late interest fee 201(1a) 234e 398 427 deposit deduct statement form 140 141 1% 1.5% 200 per day penalty 271h 461", s=["efile"])
# ---- END round-60 tds-late block

# ---- BEGIN round-60 business-structure
Q("business-structure", "biz", "Should I run my business as a sole proprietor, a partnership or LLP, or a private limited company?",
  "On tax alone it depends on the profit and how you take it out. A sole proprietor pays slab rates on the whole profit. A firm or LLP "
  "pays 30% on what is left after working partners’ pay and up to 12% interest on capital, which partners pay tax on at their own slab "
  "rates; their share of the profit is tax-free. A company pays 22% (section 200, the old 115BAA) or 25% plus surcharge and cess, but "
  "salary and dividends you take out are taxed again at your rate. Audit, filings and liability are not tax and often decide it.",
  br=["partner-salary-and-interest-from-a-firm", "partners-share-of-firm-profit", "presumptive-tax-for-small-business"],
  tl=["business-structure-tax-comparison", "partner-remuneration-calculator", "presumptive-tax-calculator"],
  alt=["sole proprietor vs private limited", "llp vs private limited company tax", "partnership vs company which is better for tax",
       "proprietorship or llp", "should i form a company to save tax", "pvt ltd company tax saving", "company banau ya llp",
       "director salary or dividend", "business structure tax comparison", "115baa company tax"],
  kw="sole proprietor proprietorship partnership firm llp company private limited pvt structure 22% 115baa section 200 dividend director", s=["itd"])
# ---- END round-60 business-structure

# ---- calculators no answer named before (added December 2026). Wording and figures are from each calculator's own page.
Q("vehicle-loan", "misc", "How much car or bike loan can I get, and what will the EMI be?",
  "A loan for a vehicle you use personally gives no tax deduction, so this is about cash. The EMI depends on the on-road price less your "
  "down payment, the rate and the tenure, and the eligibility calculator shows how big a loan your income supports. One common rule of "
  "thumb, “20/4/10”, is at least 20% down, a loan of no more than 4 years and vehicle costs under 10% of income.",
  tl=["vehicle-loan-emi-calculator", "vehicle-loan-eligibility-calculator", "vehicle-down-payment-planner", "emi-calculator"],
  alt=["car loan emi", "bike loan emi", "two wheeler loan emi", "vehicle loan emi calculator", "how much car loan can i get",
       "car loan eligibility", "car loan kitna milega", "down payment for a car", "saving for a car down payment", "gaadi ki emi kitni hogi",
       "emi calculator", "loan emi calculator", "personal loan emi"],
  kw="vehicle car bike two-wheeler scooter loan emi eligibility down payment on-road foir 20/4/10", s=["rbi"])
Q("vehicle-loan-switch", "misc", "What is a flat rate on a car loan really, and should I prepay or switch the loan?",
  "A dealer’s flat rate is charged on the whole loan for the whole tenure, so the reducing-balance rate it equals is higher. Compare "
  "offers on their effective yearly cost after fees, bundled insurance and lost discounts. Prepaying or moving the loan to a lower rate "
  "pays only after foreclosure and processing charges, so check the break-even first.",
  tl=["flat-vs-reducing-rate-calculator", "vehicle-loan-offer-comparison", "vehicle-loan-prepayment-calculator",
      "vehicle-loan-balance-transfer-calculator"],
  alt=["flat rate vs reducing rate", "flat interest rate to reducing rate", "compare car loan offers", "zero interest car loan scheme",
       "car loan prepayment", "car loan foreclosure charges", "car loan balance transfer", "refinance car loan", "car loan jaldi band karna",
       "two wheeler loan part payment", "bike loan foreclosure"],
  kw="flat reducing rate apr effective offer compare prepay prepayment foreclose foreclosure balance transfer refinance vehicle car bike", s=["rbi"])
Q("vehicle-buy", "misc", "Should I buy a car with cash, a loan or a lease, and is an EV cheaper to run than petrol?",
  "Compare the same car or two-wheeler three ways: pay cash, take a loan or lease, with its resale value; for a salaried employee, a car "
  "leased through the employer has its own tax. Running cost turns on cost per km, insurance, upkeep, tyres and the fall in value over "
  "the years you keep it. An EV’s tax side is separate: loan interest, an employer’s EV and depreciation for business use.",
  tl=["car-buy-lease-or-cash-calculator", "ev-vs-petrol-cost-calculator", "vehicle-total-cost-of-ownership", "ev-tax-benefit-calculator"],
  alt=["buy or lease a car", "car lease vs loan", "pay cash or take a car loan", "ev vs petrol", "electric car vs petrol car cost",
       "cng vs petrol", "diesel vs petrol cost", "cost of owning a car", "car running cost per month", "total cost of ownership of a car",
       "ev lena sahi hai ya petrol", "electric scooter vs petrol scooter"],
  kw="lease cash buy ev electric petrol diesel cng running cost per km ownership tco resale vehicle car scooter", s=["itd"])
Q("tax-plan", "salary", "Can I get a full tax plan for the year, month by month or for my family?",
  "Yes. The full report joins every planning step for a salaried person, ranked by rupees saved, with a score, your top three actions "
  "and dates. Other planners show your TDS and in-hand pay from April to March, set what-ifs such as a new job or a home beside today, "
  "track what you have invested against the plan, work out the tax on other income and capital gains, and plan household moves with "
  "your spouse and parents over three years.",
  tl=["professional-tax-planning", "pro-monthly-tax-plan", "pro-scenario-compare", "pro-plan-tracker", "pro-other-income-plan",
      "pro-family-multi-year-plan"],
  alt=["full tax plan", "tax planning report", "monthly tax plan", "salary tax plan month by month", "compare tax scenarios",
       "what if i change job tax", "track my tax saving plan", "behind on tax saving investments", "tax planning for other income",
       "capital gains tax planning", "family tax planning", "household tax plan spouse parents", "poore saal ka tax plan"],
  kw="plan planning report scenario what-if tracker monthly family household spouse three year other income professional", s=["itd"])
Q("missing-benefits", "regime", "Am I missing any tax benefits?",
  "Answer a few questions to see the tax breaks that fit you, what each is worth, what to do and by when. A shorter check gives a "
  "score out of 100 and an estimate of the tax you may be leaving on the table, and you can make a card to share what you saved.",
  tl=["missing-tax-benefits", "tax-gap-score", "tax-health-card", "deduction-checker"],
  alt=["missed deductions", "am i saving enough tax", "tax checkup", "tax score", "tax gap score", "tax health card",
       "share my tax savings", "koi tax benefit chhoot to nahi raha", "what tax breaks am i missing"],
  kw="missing missed benefits score checkup gap health card share", s=["itd"])
Q("hr-bulk", "salary", "I work in HR or as a CA. Can I work out tax for many employees at once?",
  "Yes. Paste or load a CSV of salaries to get each employee’s tax in both regimes, the better regime and monthly TDS. A briefing pack "
  "prints 3 to 4 pages for employees on the regimes, what to submit by when, documents and deadlines. For one person, a hand-off pack "
  "puts the saved profile, regime comparison and documents list on one page for their CA.",
  tl=["bulk-tax-calculator", "employee-tax-briefing-pack", "ca-handoff-pack"],
  alt=["bulk tax calculator", "tax for all employees", "payroll tax csv", "hr tax calculation excel", "employee tax briefing",
       "tax handout for employees", "ca hand off pack", "share my tax details with my ca"],
  kw="hr payroll bulk csv excel employees briefing handout ca chartered accountant hand-off", s=["itd"])
Q("payslip-check", "salary", "How do I read and check my payslip or offer letter?",
  "Go line by line: basic pay, HRA and allowances, then the cuts for employee PF, professional tax and TDS, to reach net pay. Paste a "
  "payslip or offer letter to see your take-home in both regimes and the breaks you miss, or enter one month’s payslip to check PF, "
  "professional tax, TDS, HRA and net pay, with what to do about each flag.",
  tl=["payslip-checker", "salary-slip-decoder", "in-hand-salary-calculator"],
  alt=["check my payslip", "salary slip decoder", "read my salary slip", "payslip wrong tds", "offer letter ctc breakup",
       "decode offer letter", "salary slip samjhao", "is my pf deduction correct"],
  kw="payslip salary slip offer letter decode check pf breakup", s=["epfo"])
Q("job-offer", "salary", "How do I compare job offers or a salary hike after tax?",
  "Compare take-home, not CTC. Put the offers side by side after tax, a month and a year, with variable pay, joining bonus, stock and "
  "benefits, for the first year and later years. For a raise, see what it really adds to monthly take-home after PF, professional tax "
  "and income tax, and whether it takes you across the ₹12 lakh line.",
  br=["rebate-87a-new-regime"], tl=["compare-job-offers", "salary-hike-calculator"],
  alt=["compare two job offers", "which job offer is better", "job offer comparison", "salary hike calculator", "increment take home",
       "appraisal hike tax", "how much will my hike add", "hike ke baad in hand kitna", "new ctc in hand"],
  kw="job offer offers compare hike raise increment appraisal joining bonus")
Q("first-job", "salary", "I started my first job this year. Will I pay tax?",
  "Often not. Only the salary you earn in the tax year counts, and in the new regime there is no tax on taxable income up to ₹12 lakh, "
  "which is ₹12.75 lakh of salary after the standard deduction. If your employer cut TDS anyway, ask payroll to check the regime and "
  "the rebate; whatever stays cut comes back as a refund when you file. With few deductions, the new regime usually wins for a fresher.",
  br=["rebate-87a-new-regime", "standard-deduction", "claim-a-tds-refund"], tl=["first-job-tax-calculator", "in-hand-salary-calculator"],
  alt=["first job tax", "fresher income tax", "joined a job this year tax", "new joinee tax", "pehli naukri par tax",
       "fresher itr file karna hai", "campus placement tax", "part year salary tax"],
  kw="first job fresher joinee joined campus graduate part year")
Q("tds-payer", "filing", "Do I have to deduct TDS when I pay rent or buy property?",
  "In two common cases, yes. An individual paying rent above ₹50,000 a month deducts 2% TDS. Buying a house, flat or plot from a resident "
  "where the price or the stamp duty value is ₹50 lakh or more, you deduct 1% of whichever is higher before you pay the seller. Neither needs a TAN: you deposit it through the "
  "Form 141 challan-cum-statement on the e-filing portal, and the landlord or seller claims it in their return. A business that pays "
  "fees, contracts or commission keeps a TDS ledger with each month’s deposit date.",
  tl=["rent-tds-calculator", "property-purchase-tds-calculator", "tds-deductor-ledger", "tds-rate-finder"],
  alt=["tds on rent", "tds on rent above 50000", "194ib", "tenant deduct tds on rent", "tds on property purchase", "194ia",
       "1% tds on property", "buying a flat tds", "property kharidne par tds", "kiraye par tds", "tds ledger", "tds register for business",
       "tds deposit due date"],
  kw="tds deduct deductor rent tenant landlord property purchase buyer seller 194ib 194ia form 141 ledger register", s=["efile"])
Q("gain-type", "invest", "Is my gain short-term or long-term?",
  "It depends on how long you held what you sold: listed shares and equity funds become long-term after 12 months, and property, gold "
  "and most other assets after 24 months. Debt funds bought from April 2023 are taxed at your slab rate however long you hold them. "
  "Enter what you sold and the two dates to see the holding period and the calculator to use.",
  br=["long-term-holding-periods"], tl=["capital-gain-type-finder"],
  alt=["short term or long term", "holding period for capital gains", "stcg or ltcg", "how long to hold for long term",
       "long term kab hota hai", "holding period for property", "is it ltcg or stcg"],
  kw="short-term long-term holding period stcg ltcg 12 months 24 months type", s=["itd"])
Q("e-invoice", "gst", "Do I need an e-invoice or an e-way bill?",
  "E-invoices are needed once turnover is above ₹5 crore. An e-way bill is needed to move a consignment above ₹50,000, counting the "
  "invoice value with tax, and it is valid for one day for every 200 km or part of it. With turnover of ₹10 crore or more, an invoice "
  "can’t be reported more than 30 days after its date.",
  tl=["e-invoice-e-way-bill-checker"],
  alt=["e-invoice limit", "e invoice applicable turnover", "e-way bill limit", "eway bill 50000", "e way bill validity",
       "irn e-invoice", "e-way bill kab chahiye"],
  kw="e-invoice einvoice irn e-way eway bill ewb consignment validity", s=["gst"])
Q("rbi-bonds", "invest", "Is interest on RBI Floating Rate Savings Bonds taxable?",
  "Yes. The RBI Floating Rate Savings Bonds, 2020 (Taxable) pay interest every half year, taxed at your slab rate, with TDS. The rate is "
  "the NSC rate plus 0.35% and resets on 1 January and 1 July.",
  tl=["rbi-floating-rate-bonds-calculator"],
  alt=["rbi floating rate bonds", "rbi bonds tax", "frsb interest taxable", "rbi savings bond interest rate", "rbi bond vs fd",
       "7 year rbi bond"], kw="rbi frsb floating rate savings bonds 2020", s=["itd"])
Q("money-goals", "misc", "How much should I save for a goal or an emergency fund, allowing for inflation?",
  "Work out what the goal will cost when you need it, at an inflation rate you choose, then the monthly saving or lump sum that gets you "
  "there. An emergency fund is counted in months of essentials, kept where you can reach it, such as a savings account, a sweep FD or a "
  "liquid fund, and each of those is taxed differently.",
  tl=["goal-savings-calculator", "emergency-fund-calculator", "inflation-calculator"],
  alt=["goal planning", "sip for a goal", "how much to save every month", "emergency fund kitna hona chahiye", "how much emergency fund",
       "inflation calculator", "value of money after 10 years", "future value with inflation", "rainy day fund"],
  kw="goal saving savings emergency fund inflation future value rainy day liquid sweep", s=["rbi"])
Q("retirement-plan", "deductions", "How much do I need to retire, and how are EPF, NPS and PPF taxed?",
  "Work out the corpus you, or a parent, need, the gap and the monthly saving that closes it. The whole EPF balance is tax-free if you "
  "withdraw after five years of continuous service, PPF is tax-free, and up to 60% of NPS taken as a lump sum at retirement is tax-free "
  "while the annuity is taxed as income. Atal Pension Yojana gives a guaranteed pension of ₹1,000 to ₹5,000 a month from 60.",
  br=["epf-withdrawal-after-five-years", "nps-lump-sum-at-60", "ppf"],
  tl=["retirement-corpus-calculator", "pro-retirement-plan", "atal-pension-yojana-calculator"],
  alt=["retirement corpus", "how much money do i need to retire", "retirement planning", "retirement tax planning", "atal pension yojana",
       "apy pension chart", "apy calculator", "retirement ke liye kitna paisa chahiye", "fire corpus"],
  kw="retire retirement corpus pension apy atal fire epf nps ppf exit", s=["pfrda"])
Q("life-events", "family", "How do marriage, a baby, a new home or a job change affect my tax?",
  "Each changes something: a job switch means two employers’ TDS to add up, gifts on your marriage are tax-free, a home brings loan "
  "deductions in the old regime, and parents’ care can add section 126 (old 80D). The life events planner ranks the tax change of each in rupees, with "
  "the papers to keep, and the marriage planner budgets a wedding and shows how gifts and jewellery are taxed.",
  br=["gifts-from-relatives"], tl=["pro-life-events-plan", "marriage-expense-planner"],
  alt=["life events tax", "tax after marriage", "new baby tax benefit", "tax change after buying a home", "wedding budget",
       "marriage expense planner", "shaadi ka kharcha", "shaadi ke baad tax"],
  kw="life events marriage wedding shaadi baby child job change move")
Q("rent-or-buy", "deductions", "Should I rent or buy a home, and should I prepay my home loan?",
  "Compare, year by year, buying with a loan against renting and investing the difference, with the tax effects of each: home-loan "
  "interest and principal in the old regime against HRA on rent. Prepaying saves interest and EMIs, but it also shrinks the interest you "
  "can deduct, and investing the money may do better.",
  br=["home-loan-interest-24b", "hra-exemption"], tl=["rent-vs-buy-calculator", "home-loan-prepayment-calculator", "emi-calculator"],
  alt=["rent vs buy", "rent or buy a house", "ghar kharidein ya kiraye par rahein", "ghar kharidu ya kiraye pe rahu", "prepay home loan or invest", "home loan prepayment",
       "part payment of home loan", "foreclose home loan", "home loan emi calculator"],
  kw="rent buy prepay prepayment part payment foreclose invest home loan emi ghar kharidna kiraye rehna", s=["itd"])
Q("lock-in", "deductions", "When can I take out my ELSS, PPF, NSC or tax-saver FD money?",
  "ELSS is locked for three years from each instalment, so a SIP’s last units unlock three years after its last month. NSC and a "
  "tax-saver FD run five years. A PPF account matures at the end of the 15th full tax year after the year it opened, so always on a 31 March.",
  br=["elss", "ppf", "nsc", "tax-saver-fd"], tl=["lock-in-tracker", "elss-calculator", "ppf-calculator"],
  alt=["lock in period", "elss sip unlock date", "when does my elss unlock", "ppf maturity date", "nsc maturity date",
       "tax saver fd lock in", "lock in kab khatam hoga", "80c lock in period"],
  kw="lock-in lockin unlock maturity date elss ppf nsc tax-saver", s=["itd"])
# ---- end of the December 2026 block

# ---- BEGIN round-60 capital-gains block (transfers that are not taxed, joint development agreements)
Q("not-a-transfer", "invest", "Is giving property or shares as a gift, or by will, taxed as a sale?",
  "No. Passing on an asset by gift, by will or into an irrevocable trust, and sharing out assets on an HUF partition, aren’t transfers "
  "for capital gains (section 70, the old 47), so the giver pays no capital gains tax. When the new owner sells, their cost is what the "
  "previous owner paid and the previous owner’s years of holding count as theirs. A gift from someone who isn’t a relative can still be "
  "the receiver’s income, and a Sovereign Gold Bond redeemed at maturity is left out only if an individual held it from issue.",
  br=["transfers-that-are-not-taxed", "inherited-property", "gifts-from-relatives", "sovereign-gold-bonds-at-maturity"],
  alt=["is gift a transfer", "section 47 transfer", "gift of property capital gains", "transfer by will capital gains",
       "huf partition capital gains", "gift shares to son tax", "property gift karne par tax", "transactions not regarded as transfer",
       "cost of gifted property", "holding period of gifted asset"],
  kw="gift will irrevocable trust partition huf not transfer 47 section 70 cost previous owner holding period", s=["itd"])
Q("joint-development", "invest", "If I give my land to a builder for flats, when is the gain taxed?",
  "Under a registered joint development agreement, an individual or HUF pays capital gains tax in the year the completion certificate is "
  "issued, not when signing (section 67(14), the old 45(5A)). The sale price is the stamp duty value of your share in the project on "
  "that date plus any money received, and the same figure becomes the cost of the flats you get. The builder deducts 10% TDS on money it "
  "pays you. Sell your share before completion and the gain is taxed in the year of sale.",
  br=["joint-development-agreement", "long-term-holding-periods"],
  alt=["joint development agreement tax", "jda capital gains", "45(5a)", "land to builder for flats tax", "builder ko zameen di flat ke badle",
       "redevelopment agreement capital gains", "collaboration agreement tax", "194ic tds", "development agreement completion certificate tax"],
  kw="joint development agreement jda builder developer land flats completion certificate 45(5a) 67(14) collaboration", s=["itd"])
ALIAS.update({
    "joint-development-agreement": "jda joint development agreement builder developer land for flats 45(5a) collaboration",
    "transfers-that-are-not-taxed": "gift will huf partition not a transfer section 47 irrevocable trust",
})
# ---- END round-60 capital-gains block

# ---- BEGIN round-60 NRI block (NRI 20% rate on foreign-exchange assets, no return for such income, seafarers' days)
Q("nri-20-percent", "nri", "Do NRIs pay a flat 20% on income from Indian shares or deposits bought with foreign exchange?",
  "They can. Interest and dividends on shares in an Indian company, debentures of or deposits with a company that isn’t private, and "
  "central government securities bought with foreign exchange are taxed at a flat 20%, with no expense deducted (sections 212 to 214, "
  "the old 115C to 115E). A long-term gain on them is taxed at 12.5%, and none of it is taxed if the whole net sale price is reinvested in such "
  "assets within six months. You can opt out in your return for any year, for example when the usual slabs cost less.",
  br=["nri-special-20-percent-regime", "nri-no-return-if-only-investment-income"], tl=["nre-nro-calculator", "repatriation-calculator"],
  alt=["115e", "115c", "115f", "nri investment income 20 percent", "nri special provisions", "foreign exchange asset nri",
       "nri dividend tax 20 percent", "nri reinvest capital gains six months", "chapter xii-a nri"],
  kw="nri investment income foreign exchange asset 20 percent 115e 115f 212 214 215 reinvest six months", s=["itd"])
Q("nri-no-return", "nri", "Does an NRI have to file a return if TDS was cut on all the income?",
  "Not if the only income for the year is investment income or long-term gains from assets bought with foreign exchange, and tax was "
  "deducted at source on all of it (section 216, the old 115G). Any other Indian income, such as rent or salary, means a return as usual, "
  "and you need one anyway to get back extra TDS.",
  br=["nri-no-return-if-only-investment-income", "nri-special-20-percent-regime"], tl=["nre-nro-calculator"],
  alt=["115g", "115h", "nri no itr needed", "is itr mandatory for nri", "nri not required to file return",
       "nri return filing exemption", "nri only interest income itr"],
  kw="nri return not required 115g 216 tds investment income", s=["itd"])
Q("seafarer-days", "nri", "I am a seafarer. Do my days on the ship count as days in India?",
  "Not for an eligible voyage. If you’re an Indian citizen on the crew of a ship bound abroad, the days from joining to signing off, as "
  "entered in your Continuous Discharge Certificate, are left out of your days in India (rule 8 of the Income-tax Rules, 2026, the old "
  "rule 126). A coastal voyage between Indian ports isn’t eligible. Crew of an Indian ship who leave India in the year are tested on the "
  "182 days only.",
  br=["seafarer-residency-rule", "rnor-status-on-return"], tl=["residential-status-calculator", "india-days-tracker"],
  alt=["seafarer residential status", "merchant navy tax", "merchant navy nri", "sailor income tax", "ship crew 182 days",
       "continuous discharge certificate", "cdc days", "rule 126", "marine engineer nri status", "seaman tax india"],
  kw="seafarer merchant navy ship crew voyage continuous discharge certificate cdc sailor seaman", s=["efile"])
# ---- END round-60 NRI block

# ---- BEGIN round-60 property-gap (deal below the stamp duty value: sections 78, 53 and 92(2)(m) of the 2025 Act)
Q("property-below-circle-rate", "invest", "I am buying or selling property below the circle rate. Who pays tax on the gap?",
  "Possibly both sides. The seller: if the stamp duty value is more than 110% of the price, the whole stamp duty value is taken as the "
  "sale price for capital gains (section 50C, now 78; for a builder’s stock, 43CA, now 53). The buyer: if the gap is more than the "
  "higher of ₹50,000 and 10% of the price, the whole gap is income from other sources (56(2)(x), now 92(2)(m)), unless bought from a "
  "relative. If the agreement was signed before registration and part of the price was paid by cheque or bank transfer by then, the "
  "stamp duty value on the agreement date is used.",
  br=["sell-within-10-percent-of-circle-rate", "gifts-from-relatives"],
  tl=["property-deal-value-gap-checker", "property-capital-gains-calculator"],
  alt=["50c", "section 50c", "56(2)(x) property", "buy property below circle rate", "circle rate less than sale price tax",
       "stamp duty value more than sale price", "ready reckoner rate difference tax", "guidance value difference tax",
       "agreement value less than stamp duty value", "circle rate se kam mein property", "section 78 stamp duty value",
       "92(2)(m) property", "43ca"],
  kw="circle rate stamp duty value ready reckoner guidance value 50c 56(2)(x) 43ca 110% gap buyer seller agreement date", s=["itd"])
# ---- END round-60 property-gap

# ---- BEGIN round-60 swp (systematic withdrawal plan: only the gain in each withdrawal is taxed)
Q("swp-tax", "invest", "How is a systematic withdrawal plan (SWP) from a mutual fund taxed?",
  "Each SWP withdrawal is a redemption of units, and only the gain inside it is taxed: the cost of the units sold is your own "
  "money back. Units go out oldest first. In an equity fund, gains on units held over 12 months are long-term, taxed at 12.5% "
  "above ₹1.25 lakh a year; within 12 months, 20%. Debt fund units bought from April 2023 are taxed at your slab rate however "
  "long you hold them. An FD, by contrast, is taxed on all its interest every year.",
  br=["ltcg-exemption-on-shares", "long-term-holding-periods", "indexation-on-debt-funds"],
  tl=["swp-tax-calculator", "mutual-fund-tax-calculator", "fd-vs-debt-fund-calculator"],
  alt=["swp tax", "systematic withdrawal plan tax", "monthly income from mutual fund tax", "swp vs fd", "swp taxable",
       "swp par tax kitna lagta hai", "retirement income mutual fund swp", "is swp amount taxable"],
  kw="swp systematic withdrawal plan monthly income redemption fifo pension mutual fund", s=["itd"])
# ---- END round-60 swp

# ---- BEGIN round-61 farmer-producer (old 80PA producer companies: not in the 2025 Act; agricultural extension projects, section 47(1)(a))
Q("farmer-producer-company-80pa", "biz", "Does a farmer producer company still get the 80PA deduction?",
  "We found no such deduction in the Income-tax Act, 2025, which applies from tax year 2026-27: none of its sections deals with "
  "a producer company, so a producer company is taxed like any other company. Ask a CA about its options. A registered "
  "co-operative society can still deduct its profit from marketing its members’ crops or supplying their milk (80P, now section 149), "
  "and farm income itself stays tax-free. A business that runs a CBDT-notified project to train farmers deducts what it spends on it "
  "(35CCC, now section 47(1)(a)), in the old regime.",
  br=["co-operative-society-deduction", "agricultural-income", "agricultural-extension-project"],
  tl=["agricultural-income-tax-calculator"],
  alt=["80pa", "section 80pa", "80pa deduction", "farmer producer company", "farmer producer company tax", "fpo income tax",
       "fpc tax exemption", "producer company deduction", "farmer producer organisation tax", "fpo tax benefit"],
  kw="80pa producer company fpo fpc farmer producer organisation members produce marketing inputs", s=["itd"])
Q("agricultural-extension-35ccc", "biz", "Can a business deduct what it spends training farmers?",
  "Yes, in the old regime, if the project is notified. Spending on an agricultural extension project, one for the training, "
  "education and guidance of farmers, is deducted in the year it is spent, except the cost of land or buildings (35CCC, now "
  "section 47(1)(a)). The project needs the Ministry of Agriculture and Farmers Welfare’s prior approval, expected spending above "
  "₹25 lakh, and a CBDT notification applied for in Form No. 20; its books must be kept apart and audited (rules 37 and 38).",
  br=["agricultural-extension-project"], tl=["business-expense-calculator"],
  alt=["35ccc", "section 35ccc", "section 47(1)(a)", "agricultural extension project", "farmer training expense deduction",
       "farmer training deduction", "kisan training expense tax", "agri extension deduction"],
  kw="35ccc agricultural extension project farmer training education guidance ministry of agriculture notified cbdt form 20", s=["itd"])
# ---- END round-61 farmer-producer

# ---- BEGIN round-61 other-sources-expenses (section 93 of the 2025 Act, old 57: deductions from income from other sources)
Q("other-sources-expenses", "invest", "Can I deduct loan interest or other expenses from my dividend or interest income?",
  "Not from dividends or mutual fund income: from tax year 2026-27 no deduction at all is allowed against them (section 93(2) of "
  "the Income-tax Act, 2025, as substituted by the Finance Act, 2026). Until 2025-26, interest on a loan used to buy the shares or "
  "units could come off, up to 20% of the dividend (old section 57). From interest income you can take off a fee paid to collect "
  "interest on securities, and other costs spent wholly and exclusively to earn it, but never personal expenses. The same rules "
  "apply in both regimes.",
  br=["expenses-against-interest-and-dividend-income"],
  tl=["dividend-tax-calculator"],
  alt=["section 57 deduction", "57(iii) expenses", "interest on loan against dividend income", "loan interest deduction dividend",
       "is interest on loan taken to buy shares deductible",
       "20 percent of dividend interest deduction", "can i deduct interest paid on margin loan", "expenses against interest income",
       "deduction from income from other sources", "section 93 deduction", "mutual fund idcw interest deduction",
       "dividend par loan ka interest", "commission for collecting interest on debentures"],
  kw="57 93 other sources expense expenditure deduction interest loan dividend idcw borrowed margin commission 20% wholly exclusively",
  s=["itd"])
# ---- END round-61 other-sources-expenses

# ---- BEGIN round-61 home-property (reinvesting after a compulsory acquisition, interest on compensation, a house used for your own business)
Q("acquisition-reinvest-time", "invest", "My land or house was acquired by the government and the compensation came late. When does the time to reinvest start?",
  "From the day you receive the compensation, not the date of acquisition (section 89, the old 54H). It applies to a compulsory "
  "acquisition under a law when the compensation wasn’t received on the date of transfer, and covers the periods to buy or build "
  "a house (82, the old 54), buy farmland (83, the old 54B), buy bonds under 85 (the old 54EC) or invest under 86 (the old 54F), and to deposit "
  "in a Capital Gains Account. Every other condition and cap stays the same.",
  br=["reinvest-after-compulsory-acquisition", "compulsory-acquisition-of-farmland", "section-54-new-house", "section-54ec-bonds"],
  alt=["54h", "section 54h", "compulsory acquisition reinvestment time", "compensation received late capital gains exemption",
       "land acquired by government reinvest", "acquisition compensation 54ec six months from when", "sarkar ne zameen li muavza der se mila",
       "extension of time for acquiring new asset", "section 89 capital gains"],
  kw="compulsory acquisition compensation received late reinvest period 54h 89 extension time new asset", s=["itd"])
Q("compensation-interest", "invest", "Is interest on enhanced or delayed land acquisition compensation taxable?",
  "Yes. Interest on compensation or on enhanced compensation is taxed in the year you receive it, even if it built up over many "
  "years (section 278(1), the old 145B(1)), as income from other sources with a deduction of half of it and no other expense "
  "(sections 92(2)(i) and 93(1)(f), the old 56(2)(viii) and 57(iv)). It works in both regimes. The enhanced compensation itself is a "
  "capital gain of the year you get it. Interest a Motor Accident Claims Tribunal awards is tax-free from 2026-27 instead.",
  br=["interest-on-enhanced-compensation", "compulsory-acquisition-of-farmland", "mact-interest"],
  alt=["interest on enhanced compensation", "interest on compensation taxable", "145b", "57(iv)", "56(2)(viii)",
       "land acquisition interest tax", "interest on delayed compensation", "50 percent deduction interest compensation",
       "muavze par byaj tax", "enhanced compensation interest 50 percent"],
  kw="interest enhanced compensation delayed land acquisition award 145b 57(iv) 56(2)(viii) 278 50% half deduction other sources", s=["itd"])
Q("home-for-own-business", "biz", "I use a house I own for my own business or clinic. Is it taxed as house property?",
  "No. The part of a house you occupy for your own business or profession, whose profits are taxed, isn’t charged under house "
  "property (section 20(2), the old proviso to section 22), so no notional rent is taxed on it even if you own more than two houses. "
  "If you keep books, its municipal taxes, insurance, repairs and depreciation come off business income instead; under presumptive "
  "tax they can’t be claimed separately. Rent from letting it to a company you own is still house property income.",
  br=["home-used-for-your-own-business", "business-expenses", "home-office-costs-for-freelancers"],
  alt=["house used for own business", "own property used as office tax", "clinic in own house tax", "office in own building house property",
       "section 22 proviso", "self occupied for business", "own shop used for business annual value", "apne ghar mein dukaan tax",
       "deemed rent on own office", "house property used for profession"],
  kw="own house office clinic shop used for business profession house property annual value 20(2) 22 proviso notional rent", s=["itd"])
ALIAS.update({
    "reinvest-after-compulsory-acquisition": "54h compulsory acquisition compensation late reinvest period",
    "interest-on-enhanced-compensation": "interest enhanced compensation 145b 57(iv) land acquisition interest",
    "home-used-for-your-own-business": "own house used for business office clinic shop house property 22 proviso",
})
# ---- END round-61 home-property

# ---- BEGIN round-61 sip (what a monthly SIP with a step-up could grow to, and the tax on redeeming it all)
Q("sip-growth", "invest", "How much will my SIP grow to, and what is the tax when I redeem it?",
  "It depends on the return, which no one knows in advance: try a few rates. A SIP is not taxed while it grows; tax comes "
  "when you redeem. Each instalment is a separate lot with its own holding period. In an equity fund, instalments held over "
  "12 months give long-term gains, taxed at 12.5% above ₹1.25 lakh a year; the last 12 months' instalments are short-term, "
  "taxed at 20%. Redeeming over several tax years uses the ₹1.25 lakh limit more than once.",
  br=["ltcg-exemption-on-shares", "long-term-holding-periods"],
  tl=["sip-calculator", "sip-capital-gains-calculator", "swp-tax-calculator"],
  alt=["sip calculator", "step up sip calculator", "sip return calculator", "sip maturity value", "sip after tax",
       "how much will my sip grow", "sip kitna banega", "10000 sip for 10 years", "step-up sip", "sip inflation adjusted"],
  kw="sip step-up step up systematic investment plan corpus maturity return inflation monthly investment", s=["itd"])
# ---- END round-61 sip

# ---- BEGIN round-61 home-loan-eligibility
Q("home-loan-eligibility", "misc", "How much home loan can I get on my salary?",
  "Lenders cap your EMIs at a share of net monthly income, often called FOIR (fixed obligations to income ratio), less the EMIs you "
  "already pay; 50% is a typical assumption, but each lender sets its own. The loan is the one that EMI repays over your tenure. A "
  "lender also funds only part of the price (loan-to-value): the RBI’s upper limits for housing loans to individuals are 90% up to "
  "₹30 lakh, 80% above that up to ₹75 lakh and 75% above ₹75 lakh, and your own money covers the rest plus stamp duty and registration. "
  "The smaller of the two limits sets the loan.",
  tl=["home-loan-eligibility-calculator", "emi-calculator", "home-loan-tax-calculator", "rent-vs-buy-calculator"],
  alt=["home loan eligibility", "how much home loan can i get", "housing loan eligibility", "home loan on 50000 salary",
       "home loan kitna milega", "salary ke hisaab se home loan", "foir home loan", "loan to value home loan", "ltv ratio rbi",
       "down payment for a house", "maximum home loan amount", "co applicant home loan eligibility"],
  kw="home loan eligibility housing foir emi income ltv loan-to-value down payment own contribution co-applicant property price", s=["rbi"])
# ---- END round-61 home-loan-eligibility

# ---- BEGIN round-61 freelancer-rate (working back from a take-home to the fee to charge)
Q("freelancer-rate", "biz", "How much should I charge as a freelancer to take home a set amount?",
  "Start from the take-home you want for the year, add your business costs and the income tax, and divide by the hours you "
  "can actually bill. The tax depends on the route: on the 50% presumptive scheme (section 58, the old 44ADA), open to listed "
  "professions with fees up to ₹75 lakh (₹50 lakh if over 5% comes in cash), only half your fees are taxed, so you need a "
  "lower fee than on your actual profit. GST, if you are registered, goes on top of the fee and is not your income. The rate "
  "calculator finds the fee to the rupee, an hour, a day and a month.",
  br=["presumptive-tax-for-professionals", "gst-registration-threshold"],
  tl=["freelancer-rate-calculator", "freelancer-tax-calculator", "business-cash-flow-planner"],
  alt=["freelancer hourly rate", "how much to charge per hour freelancer", "consultant day rate calculator", "freelance rate calculator",
       "fee for take home", "kitna charge karun freelancer", "hourly rate after tax india", "freelancer pricing india", "rate card freelancer"],
  kw="freelancer rate hourly day rate fee charge take-home billable hours 44ada presumptive gst pricing", s=["efile"])
# ---- END round-61 freelancer-rate

# ---- BEGIN round-61 home-sale (cash left after selling a home: loan, costs, buyer's TDS, tax on the gain, set-aside)
Q("home-sale-cash", "invest", "How much money will I actually get when I sell my house?",
  "On the sale day: the price, less the home loan the bank closes, less brokerage and other selling costs, less the TDS the "
  "buyer deducts (1% of the price or stamp duty value, whichever is higher, at ₹50 lakh or more, for a resident seller; the "
  "capital gains rate on the whole price for a non-resident). The TDS is a credit, not an extra tax: your tax on the gain, "
  "less the TDS, is paid later as advance tax or with your return, or comes back as a refund. Money put into a new house or "
  "section 85 (old 54EC) bonds in time cuts the tax.",
  br=["indexation-choice-on-property", "section-54-new-house", "section-54ec-bonds", "sell-within-10-percent-of-circle-rate"],
  tl=["home-sale-net-proceeds-calculator", "property-capital-gains-calculator", "capital-gains-exemption-calculator"],
  alt=["net proceeds from sale of house", "cash after selling flat", "how much will i get after selling my flat",
       "house sale money after tax", "sell house with home loan", "sale proceeds after tds and tax", "flat bechne ke baad kitna paisa milega",
       "home loan closure on sale", "net amount after property sale", "money left after selling property"],
  kw="sell house flat home net proceeds cash in hand loan closure brokerage tds 194ia tax on sale set aside reinvest", s=["itd"])
# ---- END round-61 home-sale

# ---- BEGIN round-62 fd-rd (FD and RD maturity, interest taxed in each tax year, bank TDS and Form 121)
Q("fd-rd-maturity-tax", "invest", "How much will my FD or RD give at maturity, and how is the interest taxed?",
  "A cumulative FD is usually compounded quarterly: ₹1,00,000 at 7% for a year grows to ₹1,07,186 (₹1,07,000 if compounded yearly). "
  "An RD adds each monthly instalment with interest, also usually compounded quarterly. The interest is taxed at your slab rate in "
  "each tax year as it builds up, even if you get it only at maturity, so a deposit that runs past 31 March is taxed in two or more "
  "years. The bank deducts 10% TDS (section 393, old 194A) on a year’s interest at that bank above ₹50,000 (₹1 lakh at 60 or over), more without a PAN. If your "
  "total tax for the year is nil, Form 121 (which replaced 15G and 15H; section 393(6), old 197A) can stop the TDS.",
  br=["tds-on-interest-for-seniors-above-1-lakh", "deposit-interest-for-seniors-80ttb", "form-15g-15h"],
  tl=["fd-rd-calculator", "deposit-interest-tax-calculator", "form-15g-15h-checker", "fd-vs-debt-fund-calculator"],
  alt=["fd calculator", "rd calculator", "fd maturity calculator", "rd maturity calculator", "fixed deposit calculator with tax",
       "recurring deposit calculator", "fd interest taxed every year", "cumulative fd tax every year", "fd interest kab taxable hai",
       "rd ka maturity kitna hoga", "fd quarterly compounding", "post tax fd return", "fd payout monthly interest tax"],
  kw="fd fixed deposit rd recurring deposit maturity compounding quarterly cumulative payout accrual tds form 121 15g 15h post-tax return",
  s=["efile"])
# ---- END round-62 fd-rd

# ---- BEGIN round-63 clubbing-checker (income from a gift to a spouse, son's wife or HUF: whose return it goes in)
Q("clubbing-whose-income", "family", "I invested in my wife’s name. Whose return does the income go in?",
  "Yours, if the money was a gift or you got less than full value for it: income from assets you give your spouse otherwise than for "
  "adequate consideration is added to your income (section 99(1)(a)(ii), old 64(1)(iv)), and the same goes for your son’s wife "
  "(99(1)(b)) and for your own property put into your HUF (99(3)). If your spouse puts the gift into a business, only the share "
  "of its income that the gifted capital bears to the total capital on 1 April is yours (99(2)). A genuine loan at a fair interest, "
  "your spouse’s own savings, and income earned on reinvested income are commonly treated as theirs. A minor child’s income has its own rule.",
  br=["avoid-clubbing-with-your-spouse", "huf-as-a-separate-taxpayer", "minor-child-income-1500"],
  tl=["whose-income-is-it-clubbing-checker", "child-income-clubbing-calculator", "gift-tax-calculator"],
  alt=["fd in wife name tax", "investment in wife name who pays tax", "gift to wife clubbing", "daughter in law gift clubbing",
       "spouse business capital clubbing", "property transferred to huf clubbing", "patni ke naam fd tax", "biwi ke naam investment",
       "clubbing checker", "section 64 clubbing of income"],
  kw="clubbing spouse wife husband son's wife daughter-in-law huf gift adequate consideration business capital 99(2) 64(2)",
  s=["efile"])
# ---- END round-63 clubbing-checker

# ---- BEGIN round-62 breaks (rent arrears after a sale, section 23; short-stay foreign employees, Schedule IV serials 3
# and 4; family pension on a death in operational duties, Schedule III serial 16 and rule 281)
Q("rent-arrears-later", "invest", "My old tenant paid rent arrears after I sold the flat. Is it taxed?",
  "Yes, in the year you get it, even though you no longer own the flat. Arrears of rent, or unpaid rent you recover later, are "
  "house property income of the year received, and a flat 30% of the amount comes off, with no bills (section 23 (old 25A) of the "
  "2025 Act). It works the same in both regimes.",
  br=["arrears-and-unrealised-rent"], tl=["rental-income-tax-calculator", "multiple-properties-tax-calculator"],
  alt=["rent arrears after selling house", "unpaid rent recovered after sale", "tenant paid old rent after i sold the house",
       "unrealised rent realised later", "section 25a", "25a arrears of rent", "back rent received after sale of property",
       "purana kiraya mila tax"],
  kw="arrears unrealised unpaid rent recovered later sold 25a 23 back rent old tenant", s=["itd"])
Q("short-stay-foreign", "nri", "I am a foreign national working in India for a few weeks for my foreign employer. Is my pay taxed in India?",
  "Not if the conditions hold. Pay for work done during your stay is tax-free if you aren’t an Indian citizen, your employer is a "
  "foreign enterprise with no trade or business in India, your days in India add up to 90 or fewer in the tax year (1 April to "
  "31 March), and your pay isn’t claimed against income your employer is taxed on in India (Schedule IV, serial 3 (old "
  "10(6)(vi))). Miss one and you lose the exemption: the pay for the India work is taxed, though a tax treaty may still help. Foreign-ship crew who "
  "aren’t citizens have a similar 90-day rule.",
  br=["short-stay-foreign-employees", "seafarer-residency-rule"], tl=["residential-status-calculator", "india-days-tracker", "dtaa-benefit-checker"],
  alt=["foreign national business trip india tax", "expat short stay india tax", "foreign employee 90 days india",
       "10(6)(vi)", "short stay exemption foreign citizen", "foreigner working in india less than 90 days",
       "foreign company employee visiting india tax", "foreign ship crew salary tax india"],
  kw="foreign national foreigner expat citizen short stay visit 90 days ninety foreign employer enterprise 10(6)", s=["itd"])
Q("armed-forces-family-pension", "misc", "Is the family pension of a soldier killed on duty taxable?",
  "No. The family pension paid to the widow, children or nominated heirs of a member of the armed forces or paramilitary forces "
  "who died on operational duty is fully tax-free in both regimes (Schedule III, serial 16 (old 10(19))). Rule 281 lists the "
  "circumstances, such as enemy action, border skirmishes, terrorist attacks, mine clearing, peacekeeping abroad and rescue in "
  "natural calamities, and the head of the department or service headquarters certifies the death.",
  br=["family-pension-for-armed-forces-killed-on-duty", "gallantry-and-disability-pensions", "family-pension-deduction"],
  tl=["family-pension-tax-calculator"],
  alt=["martyr family pension tax", "shaheed family pension tax", "army widow pension taxable", "soldier killed in action family pension",
       "10(19) family pension", "operational duty death pension tax", "paramilitary widow pension tax free", "jawan family pension tax"],
  kw="armed forces army navy air force paramilitary soldier jawan martyr shaheed widow family pension operational duty killed 10(19)", s=["itd"])
# ---- END round-62 breaks

# ---- BEGIN round-62 next-links-audit: "deadlines/" is not a page (only deadlines/<date>/ are), so Ask's "Every deadline"
# link went to a 404. Send it to the tax calendar, which lists every deadline (tests/next_links_audit.py checks).
for _q in _QA:
    _q["pg"] = list(dict.fromkeys("calendar/" if p == "deadlines/" else p for p in _q["pg"]))
PAGES.pop("deadlines/", None)
# ---- END round-62 next-links-audit

# ---- BEGIN round-62 cagr-xirr (the yearly return on an investment: CAGR from two values, XIRR from dated cash flows)
Q("cagr-xirr", "invest", "What is the difference between CAGR, XIRR and absolute return, and how do I work out mine?",
  "Absolute return is the gain as a share of what you put in, however long it took. CAGR is the steady yearly rate that turns "
  "a start value into an end value, for one amount in and one out. XIRR is the yearly rate for money that went in or came out "
  "on many dates, as in a SIP: the rate at which everything put in, grown to each date, matches everything got back. All three "
  "are before tax; on listed shares and equity funds, long-term gains above ₹1.25 lakh a year are taxed at 12.5%.",
  br=["ltcg-exemption-on-shares", "long-term-holding-periods"],
  tl=["cagr-xirr-calculator", "sip-calculator", "mutual-fund-tax-calculator"],
  alt=["cagr calculator", "xirr calculator", "how to calculate xirr", "how to calculate cagr", "cagr vs xirr", "xirr vs cagr",
       "absolute return vs cagr", "annualised return mutual fund", "sip xirr", "xirr kaise nikale", "irr of investment",
       "portfolio return calculator", "return after tax on mutual fund"],
  kw="cagr xirr irr annualised annualized return compound annual growth rate absolute return cash flows sip portfolio", s=["itd"])
# ---- END round-62 cagr-xirr
# ---- BEGIN round-63 farmland-sale-checker (is agricultural land a capital asset: section 2(22)(iii), old 2(14)(iii))
Q("farmland-capital-asset", "invest", "Is my agricultural land a capital asset, or is it rural land whose sale is not taxed?",
  "Agricultural land in India is not a capital asset unless it is inside a municipality or cantonment board of 10,000 people "
  "or more, or within a set distance of one, measured as the crow flies from its limits: 2 km of a town of more than 10,000 "
  "and up to 1 lakh people, 6 km of one up to 10 lakh, 8 km of a bigger one (section 2(14)(iii), now 2(22)(iii)). Population "
  "is from the last census published before the tax year began. Check every town nearby, not just the nearest.",
  br=["rural-agricultural-land", "section-54b-agricultural-land"],
  tl=["farmland-sale-checker", "property-capital-gains-calculator"],
  alt=["is agricultural land a capital asset", "rural agricultural land definition", "urban agricultural land", "8 km rule agricultural land",
       "agricultural land distance from municipality", "agricultural land sale tax exemption", "2(14)(iii)", "khet bechne par tax",
       "farmland near city tax"],
  kw="agricultural land farmland rural urban municipality cantonment population census distance km capital asset", s=["itd"])
# ---- END round-63 farmland-sale-checker

# ---- BEGIN round-63 salary-tds-form-122 (section 392(4) of the 2025 Act, rule 204(1) and Form 122)
Q("form-122-other-income-loss", "salary", "Can I tell my employer about my home-loan loss, other income or TCS so the TDS is right?",
  "Yes, at your option, on Form 122 (rule 204(1) of the Income-tax Rules, 2026; section 392(4) of the 2025 Act). You can give "
  "a loss from house property, income under other heads, and TDS or TCS taken elsewhere, such as TCS on money sent abroad. Salary TDS "
  "is lowered only for the house property loss and those credits; other income can only raise it, and a loss under any other head "
  "can’t be given. In the old regime up to ₹2 lakh of the loss counts; in the new regime the loss doesn’t lower your tax or TDS.",
  br=["house-property-loss-against-salary"], tl=["salary-tds-other-credits-form-122", "tds-rest-of-year-calculator"],
  alt=["form 122", "form 12c", "declare other income to employer", "tcs credit in salary tds", "home loan loss to employer",
       "house property loss tds employer", "reduce tds using tcs", "employer ko tcs batana", "other income batana employer ko",
       "can employer adjust tcs", "192(2b)", "392(4)"],
  kw="form 122 12c 12ba employer declare other income house property loss tcs tds credit 392(4) 192(2b) rule 204", s=["itd"])
# ---- END round-63 salary-tds-form-122

# ---- BEGIN round-63 forfeited-property-advance-tax (earnest money kept when a property deal falls through, section 92(2)(h))
Q("forfeited-advance", "invest", "I kept the buyer’s advance when a property deal fell through. Is it taxable?",
  "Yes. An advance received while negotiating to sell a capital asset is income from other sources in the tax year it is "
  "forfeited, if the sale does not happen: section 92(2)(h) of the Income-tax Act, 2025 (56(2)(ix) of the 1961 Act). It is "
  "taxed at your slab rates, not as a capital gain, and may need advance tax. Because it has been taxed, it is not taken off "
  "the property’s cost when you sell later (section 81(b)).",
  br=["advance-tax"],
  tl=["forfeited-property-advance-tax", "advance-tax-calculator"],
  alt=["forfeited advance tax", "earnest money forfeited tax", "token money forfeited taxable", "bayana forfeited tax",
       "advance received for sale of property forfeited", "56(2)(ix)", "property deal cancelled advance kept tax"],
  kw="forfeited forfeit advance earnest token bayana money deal cancelled property sale income other sources", s=["itd"])
# ---- END round-63 forfeited-property-advance-tax

# ---- BEGIN round-79 family-trust-or-take-back-transfer-checker, property-into-huf-clubbing-checker (sections 96 to 98 and 99(3) of the 2025 Act)
Q("take-back-transfer", "family", "I moved money to a trust or relative but can take it back. Who is taxed?",
  "Usually you. If the deed or arrangement lets the asset, its income or control of either come back to you, the transfer is "
  "revocable and its income is taxed as yours (sections 97 and 98 of the Income-tax Act, 2025). It is not yours for now if it can’t "
  "be taken back while the person who benefits is alive and you get no benefit from the income. If you gave away only "
  "the income and kept the asset, the income stays yours (section 96).",
  br=["transfers-that-are-not-taxed"],
  tl=["family-trust-or-take-back-transfer-checker", "whose-income-is-it-clubbing-checker"],
  alt=["revocable trust tax", "revocable transfer who is taxed", "family trust can take back money", "transfer of income without transfer of asset",
       "revocable gift income tax"],
  kw="revocable revoke trust settlement take back transfer income without asset 96 97 98", s=["itd"])
Q("property-into-huf", "family", "I am putting my own flat into my HUF. Who pays tax on the rent?",
  "You do, unless the HUF pays you adequate consideration for it. Income from your own property turned into family property "
  "is taxed as yours and left out of the HUF’s income (section 99(3) of the Income-tax Act, 2025, old 64(2)). After a full "
  "partition, income from your spouse’s share is still yours, while an adult child’s share is normally the child’s own.",
  br=["huf-as-a-separate-taxpayer"],
  tl=["property-into-huf-clubbing-checker", "huf-partition-checker"],
  alt=["put own flat into huf", "transfer own property to huf rent tax", "throw property into huf common hotchpot", "convert self acquired property to huf",
       "huf blending clubbing"],
  kw="own flat property put into huf pot hotchpot common stock blending convert 99(3) 64(2) rent", s=["itd"])
# ---- END round-79 family-trust-or-take-back-transfer-checker, property-into-huf-clubbing-checker

# ---- BEGIN round-78 stamp-value-dispute-helper, old-advance-kept-cost-adjuster (sections 78(2) and 81 of the 2025 Act)
Q("stamp-value-dispute", "invest", "The circle rate is higher than my property’s market value. Can I dispute it?",
  "You can ask. If the stamp duty value is over the 110% margin, it counts as your sale price. You can claim that it is above "
  "the market value on the date of the sale, and the Assessing Officer may refer it to a Valuation Officer (section 78(2) of "
  "the Income-tax Act, 2025, old 50C(2)). The value must not already be in dispute elsewhere. If the officer’s figure is "
  "higher, the stamp duty value still applies.",
  br=["sell-within-10-percent-of-circle-rate"],
  tl=["stamp-value-dispute-helper", "property-deal-value-gap-checker"],
  alt=["dispute circle rate valuation officer", "refer property to valuation officer", "dvo reference property sale",
       "circle rate too high dispute", "challenge stamp duty value income tax", "50c(2)"],
  kw="dispute challenge valuation officer dvo circle rate too high market value 50c(2) 78(2) reference", s=["itd"])
Q("old-advance-cost", "invest", "I kept a buyer’s advance years ago. Does it reduce my cost when I sell the property now?",
  "Yes, if it was never taxed. An advance you kept from an earlier failed deal comes off the cost of the property, or its "
  "1 April 2001 value (section 81 of the Income-tax Act, 2025, old section 51), so the gain is bigger. If it was included in "
  "your income for an earlier year, the cost stays whole.",
  br=["property-bought-before-2001"],
  tl=["old-advance-kept-cost-adjuster", "forfeited-property-advance-tax"],
  alt=["old advance reduce cost of acquisition", "advance kept years ago selling property now", "section 51 advance forfeited cost",
       "earlier buyer advance deducted from cost"],
  kw="old earlier years ago advance kept reduce cost acquisition section 51 81 selling now", s=["itd"])
# ---- END round-78 stamp-value-dispute-helper, old-advance-kept-cost-adjuster

# ---- BEGIN round-79 tds-not-deducted-expense-disallowance, tds-default-relief-payee-filed (sections 35(b) and 398(2), (3) of the 2025 Act)
Q("tds-disallowance", "biz", "I paid rent or fees without deducting TDS. Is the expense disallowed?",
  "Partly, for now. If the TDS was not deducted in the tax year, or not paid by your return’s due date, 30% of a payment to a "
  "resident is not deductible that year (section 35(b)(i) of the Income-tax Act, 2025, old 40(a)(ia)). For a taxable payment to a "
  "non-resident it is the whole amount. It comes back in the year the TDS is paid.",
  tl=["tds-not-deducted-expense-disallowance", "tds-default-relief-payee-filed"],
  alt=["paid rent without deducting tds expense disallowed", "40(a)(ia) disallowance", "contractor paid without tds expense",
       "30% disallowance tds", "expense disallowed for tds"],
  kw="expense disallowed disallowance 30% tds not deducted rent fees contractor 40(a)(ia) 35(b)", s=["itd"])
Q("tds-default-relief", "biz", "I missed TDS but the payee already paid the tax. Do I still have to pay it?",
  "Not the TDS itself, if the payee filed a return, counted the amount and paid the tax, and you furnish an accountant’s certificate "
  "in Form 149 (section 398(2) of the Income-tax Act, 2025, old 201(1)). Interest of 1% a month is still due, up to the date the "
  "payee filed.",
  tl=["tds-default-relief-payee-filed", "tds-late-interest-fee-calculator"],
  alt=["tds not deducted but payee has paid tax form 149", "form 26a certificate tds", "assessee in default payee filed return",
       "missed tds payee paid tax"],
  kw="missed tds payee already paid tax form 149 26a certificate assessee in default relief 398(2) 201(1)", s=["itd"])
# ---- END round-79 tds-not-deducted-expense-disallowance, tds-default-relief-payee-filed

# ---- BEGIN round-80 tds-certificate-issue-planner, tds-statement-correction-window (sections 395(4), 397(3)(f), 398(5), 399 and 465 of the 2025 Act)
Q("tds-cert-issue", "biz", "I deducted TDS. By when must I give the certificate?",
  "Salary: Form 130 by 15 June after the tax year. Most other TDS: Form 131, within 15 days of the quarterly statement’s due date, so 15 August, "
  "15 November, 15 February and 15 June. If you are late, a penalty of ₹500 a day is possible, up to the tax itself (sections 395(4) and 465 of the "
  "Income-tax Act, 2025). For tax cut in 2025-26 or earlier, the certificates are Form 16 and Form 16A.",
  br=[], tl=["tds-certificate-issue-planner", "tds-deductor-ledger"],
  alt=["last date to issue tds certificate", "penalty for late tds certificate", "when should employer issue form 16", "issue form 131 to vendor"],
  kw="issue give certificate deductor form 130 131 132 133 late penalty", s=["itd"], ck="2026-12-27")
Q("tds-correction", "biz", "I put a wrong PAN or amount in a filed TDS statement. Can I still correct it?",
  "Yes, for two years from the end of the tax year in which the statement was due (section 397(3)(f) of the Income-tax Act, 2025). For April to June "
  "2026 that is 31 March 2029. For January to March 2027, due in May 2027, it is 31 March 2030.",
  br=[], tl=["tds-statement-correction-window", "tds-late-interest-fee-calculator"],
  alt=["tds return correction last date", "wrong pan in tds return", "revise tds return", "correct filed tds statement"],
  kw="correction statement tds return revise wrong pan amount challan filed", s=["itd"], ck="2026-12-27")
# ---- END round-80 tds-certificate-issue-planner, tds-statement-correction-window
# ---- BEGIN round-79 loan-interest-double-claim-checker, sovereign-gold-bond-exit-route (sections 72(3) and 70(1)(x) of the 2025 Act)
Q("loan-interest-in-cost", "invest", "Can I add home loan interest to my flat’s cost when selling?",
  "Not the interest you claimed as a deduction: section 72(3) of the Income-tax Act, 2025 keeps it out of the gain calculation. "
  "Interest you never claimed is an open question, because the Act does not say that it is part of the cost. List each year’s "
  "interest and claim to see how much falls in each group, and ask a chartered accountant before adding any.",
  br=["home-loan-interest-24b"],
  tl=["loan-interest-double-claim-checker", "property-capital-gains-calculator"],
  alt=["add home loan interest to cost of flat", "home loan interest cost of acquisition", "interest already claimed capital gains",
       "double claim home loan interest sale", "unclaimed home loan interest when selling"],
  kw="add home loan interest cost acquisition flat selling double claim 72(3) unclaimed", s=["itd"])
Q("sgb-exit-route", "invest", "Should I redeem my SGB with the RBI or sell it on the exchange?",
  "Compare the money left after tax. From 1 April 2026, redemption is tax-free only for an individual who held the bond from its "
  "original issue till maturity (section 70(1)(x) of the Income-tax Act, 2025). Early redemption, a bond bought on the exchange, "
  "and any sale on the exchange are taxed as capital gains, so the RBI price and the exchange price are not like for like.",
  br=["sovereign-gold-bonds-at-maturity"],
  tl=["sovereign-gold-bond-exit-route", "gold-tax-calculator"],
  alt=["redeem sgb or sell on exchange", "sgb redemption or market sale", "sell sovereign gold bond on nse or redeem with rbi",
       "sgb premature redemption or sell", "best way to exit sgb"],
  kw="redeem sell exchange rbi exit route sgb premature early redemption compare", s=["itd"])
# ---- END round-79 loan-interest-double-claim-checker, sovereign-gold-bond-exit-route

# ---- BEGIN round-63 unexplained-cash (sections 102 to 106 and 195 of the 2025 Act; Finance Act, 2026 sections 55, 98, 99, 100)
Q("unexplained-cash", "filing", "How is unexplained cash or a deposit I can’t show a source for taxed?",
  "If you can’t explain the source of a credit, an investment, an asset such as cash or jewellery, or spending, the amount is treated "
  "as income (sections 102 to 105, the old 68 to 69C) and taxed under section 195 (the old 115BBE) at 30% from tax year 2026-27, cut "
  "from 60% by the Finance Act, 2026, plus a 25% surcharge and 4% cess: about 39%. No deduction or set-off is allowed. If it was not in "
  "your return and the officer adds it, it counts as misreporting and the penalty is 200% of that tax. If you can show the source, "
  "these rules don’t apply, so keep the records, and talk to a tax professional before you reply to a notice.",
  tl=["unexplained-cash-tax-calculator", "notice-explainer", "updated-return-calculator"],
  alt=["unexplained cash deposit tax", "115bbe tax rate", "section 68 unexplained credit", "section 69a unexplained money",
       "cash deposit notice tax", "unexplained investment tax", "unexplained jewellery tax", "60% tax on cash deposit",
       "source of cash deposit not explained", "cash deposit ka source nahi hai", "200% penalty misreporting", "section 195 tax"],
  kw="unexplained cash deposit money investment jewellery asset source 115bbe 68 69 69a 69c 195 102 103 104 105 penalty misreporting", s=["itd"])
# ---- END round-63 unexplained-cash

# ---- BEGIN round-63 rent-free-accommodation (rule 15(2) of the Income-tax Rules, 2026; section 17(1)(a) and (b) of the 2025 Act)
Q("rent-free-accommodation-value", "salary", "How is rent-free accommodation from my employer valued for tax?",
  "A house a company, bank or PSU owns and gives you is valued at 10% of salary in cities of over 40 lakh people by the 2011 "
  "census, 7.5% for 15 to 40 lakh and 5% elsewhere; a house it leases at the lease rent or 10% of salary, whichever is lower; "
  "a hotel at the charges or 24% of salary, whichever is lower. Government staff are valued on the licence fee. Rent you pay "
  "comes off, furniture adds 10% a year of its cost, and a house you have had for years is capped by the Cost Inflation Index.",
  br=["housing-from-your-employer"], tl=["rent-free-accommodation-perquisite-calculator", "employer-perks-tax-checker"],
  alt=["rent free accommodation calculator", "rfa perquisite calculation", "company leased accommodation perquisite",
       "perquisite value of accommodation", "hotel accommodation perquisite", "furniture perquisite", "licence fee perquisite",
       "bank quarter perquisite", "company flat taxable value"],
  kw="rent free accommodation rfa quarter flat lease hotel furniture licence fee perquisite rule 15", s=["itd"])
# ---- END round-63 rent-free-accommodation

# ---- BEGIN round-63 lta-block-tracker (LTA journeys left in the 2026 to 2029 block; rule 278(2) to (4) of the Rules, 2026;
# Act Schedule III Sl. No. 8 and section 202(2)(a)(i))
Q("lta-block", "salary", "How many tax-free LTA journeys do I have left, and can I carry one over from 2022 to 2025?",
  "Rule 278(2) of the Income-tax Rules, 2026 allows two journeys in each block of four calendar years from 2022, so the "
  "current block is 2026 to 2029. If you did not use your LTA in 2022 to 2025, rule 278(3) and (4) make the first journey "
  "you take in 2026 exempt as well, without counting toward the two; a journey in 2027 or later cannot be that carry-over. "
  "Journeys count by the calendar year you travel. LTA is tax-free only in the old regime: section 202(2)(a)(i) (old "
  "section 115BAC) leaves Schedule III Sl. No. 8 (old section 10(5)) out of the new regime.",
  br=["leave-travel-allowance"], tl=["lta-block-tracker", "salary-allowances-tax-free-calculator"],
  alt=["lta block year", "lta journeys left", "lta carry over", "lta carry forward", "lta block 2026 to 2029",
       "how many lta claims left", "ltc block year"],
  kw="lta block carry over carry forward journeys left four calendar years 2026 2029 rule 278", s=["itd"])
# ---- END round-63 lta-block-tracker

# ---- BEGIN round-63 presumptive-exit (the five-year bar on leaving the 6% or 8% scheme, section 58(7) and (8))
Q("presumptive-exit", "biz", "If I declare less than 6% or 8% this year, am I barred from presumptive tax for five years?",
  "Yes, if you declared the presumptive profit in any of the five tax years before. Section 58(7) (old 44AD(4)) then bars you "
  "from the scheme for the five tax years after the year you declared less: declare less in 2026-27 and the bar runs to 2031-32. "
  "If your total income is above the basic exemption you also keep books and get a tax audit (section 58(8), old 44AD(5)). "
  "Whether years under the old 44AD (now section 58) count towards the five is read two ways until CBDT clarifies; plan as if they do.",
  br=["presumptive-tax-for-small-business"], tl=["presumptive-exit-five-year-check", "tax-audit-checker"],
  alt=["44ad(4)", "44ad 5 year rule", "opt out of presumptive taxation", "declare profit below 8 percent", "presumptive tax lock in",
       "section 58(7)", "can i leave 44ad", "44ad chhodne par 5 saal", "profit less than 6 percent audit"],
  kw="presumptive 44ad opt out exit five years lock-in bar 58(7) 58(8) lower profit 6% 8% books audit", s=["itd"])
# ---- END round-63 presumptive-exit

# ---- BEGIN round-63 tax-after-a-death (the final return of someone who died: section 302, old 159; estate income,
# section 312, old 168; legal-heir registration on the e-filing portal)
Q("tax-after-death", "filing", "Someone in my family died this year. Who files their income tax return, and what goes in it?",
  "The legal heir files the person’s final return, for their income up to the date of death, as their representative "
  "(section 302, old 159). Register first on the e-filing portal as the legal heir: Authorised Partners, Register as "
  "representative assessee, Deceased (legal heir), with the PAN, the death certificate and proof of being the heir. The tax is "
  "paid from what the person left, and the heir’s liability is limited to what the estate can meet (section 302(4)). Interest "
  "and rent after the death are not in the final return: an executor files the estate’s own return (section 312, old 168), "
  "or, with no executor, each heir usually reports their share. A family pension is the receiver’s own income.",
  br=["family-pension-deduction", "inherited-property"],
  tl=["tax-after-a-death", "family-pension-tax-calculator", "which-itr-form"],
  alt=["itr of deceased person", "how to file itr for deceased", "legal heir itr filing", "register as legal heir income tax",
       "income tax return after death", "who files return after death", "deceased father itr", "mother died itr filing",
       "income after death taxed", "estate income tax executor", "legal heir tax liability", "death ke baad itr kaun bharega",
       "papa ki death ke baad itr"],
  kw="deceased death died legal heir representative assessee estate executor final return 302 159 312 168", s=["efile"], ck="2026-12-25")
# ---- END round-63 tax-after-a-death

# ---- BEGIN round-63 books-of-account-checker (section 62, old 44AA; rule 46, old 6F: which books, and for how long)
Q("books-which-how-long", "biz", "Which books of account must I keep, and for how long?",
  "Doctors, lawyers, engineers, architects, accountants, technical consultants, interior decorators, film artists and "
  "authorised representatives with gross receipts over ₹1.5 lakh in any of the last three years keep the books in rule 46: a "
  "cash book, a ledger, a journal if they use the mercantile system, copies of bills they issue and bills they receive for ₹250 "
  "or more, and signed vouchers for smaller spending; doctors also a daily case register (Form 25) and a drugs inventory. "
  "A business keeps whatever lets its income be worked out. Keep them for seven tax years from the end of the year (rule 46(9), "
  "old rule 6F): 2026-27's books until 31 March 2034, and longer if a year is reopened. Not keeping them can cost ₹25,000 "
  "(section 441).",
  br=["when-you-need-books-of-account", "presumptive-tax-for-professionals"],
  tl=["books-of-account-checker", "tax-audit-checker"],
  alt=["how long to keep books of account", "books of account retention period", "rule 6f books", "rule 46 books of account",
       "which books doctor must maintain", "form 25 case register", "do freelancers need books of account",
       "books of account checker", "how many years keep tax records business"],
  kw="books account rule 46 6f retention seven years cash book ledger journal form 25 doctor freelancer keep records", s=["itd"])
# ---- END round-63 books-of-account-checker

# ---- BEGIN round-63 business-regime-switch (section 202(4)(a): leaving the new regime with business income, coming back only once)
Q("regime-switch-business-once", "regime", "I have business income. If I opt out of the new regime, can I come back later?",
  "Yes, but only once. With business or professional income, the old regime is chosen in a return filed by the due date, and "
  "it then applies to every later year until you withdraw it (section 202(4)(a) of the 2025 Act, old 115BAC(6)). You can "
  "withdraw only once, and after that you can never leave the new regime again while you have business income. Under the "
  "Income-tax Rules, 2026 (rule 136) the choice is made in the return itself; Form 10-IEA was the form under the 1961 Act. "
  "With no business income you choose every year.",
  br=["choose-the-cheaper-regime"], tl=["business-regime-switch-checker", "freelancer-tax-calculator", "old-vs-new"],
  alt=["opt out of new regime business income", "form 10-iea", "10iea", "withdraw old regime option business",
       "come back to new regime once", "freelancer old regime switch", "f&o trader regime choice", "regime change business once in lifetime",
       "business income regime switch kitni baar", "can i switch regime every year with business income"],
  kw="regime switch business freelancer trader opt out withdraw once 10-iea 202", s=["efile"])
# ---- END round-63 business-regime-switch

# ---- BEGIN round-64 reinvestment-deadline-tracker (sections 82, 85, 86 of the 2025 Act: the last dates to reinvest a gain)
Q("reinvest-gain-last-dates", "invest", "I sold a house. By when must I buy the new one, buy bonds or use a Capital Gains Account?",
  "Buy a house from one year before the sale to two years after it, or build one within three years (section 82, old 54; the "
  "same dates under section 86, old 54F, for other assets). Section 85 (old 54EC) bonds must be bought within six months of the "
  "sale, and a deposit doesn’t extend that. Money not spent on the house before you file goes into the Capital Gains Account "
  "Scheme before you file and by your return’s due date; any of it still unused three years after the sale is taxed then. Keep "
  "the new house three years and the bonds five.",
  br=["section-54-new-house", "section-54f-house-from-any-asset", "section-54ec-bonds", "capital-gains-account-scheme"],
  tl=["reinvestment-deadline-tracker", "capital-gains-exemption-calculator"],
  alt=["54 last date to buy house", "54ec 6 months deadline", "capital gains account scheme last date", "cgas deposit due date",
       "construct house within 3 years 54", "sell new house within 3 years", "54f deadline", "naya ghar kab tak kharidna hai",
       "reinvestment deadline capital gains"],
  kw="reinvest deadline last date house bonds 54 54ec 54f 82 85 86 capital gains account scheme cgas deposit due date three years",
  s=["itd"])
# ---- END round-64 reinvestment-deadline-tracker
# ---- BEGIN round-64 business-limits-meter (sections 58, 62, 63 and GST registration: room left before each limit)
Q("business-limits-room-left", "biz", "Which business limits have I crossed this year, and how much room is left?",
  "For 2026-27, four sets of limits apply to a small business. The presumptive scheme (section 58, old 44AD) is open up to "
  "₹2 crore of turnover, or ₹3 crore when cash is 5% or less of receipts (₹50 lakh or ₹75 lakh for a listed profession). "
  "A tax audit (section 63, old 44AB) starts above ₹1 crore, or ₹10 crore when cash receipts and payments are each 5% or "
  "less, and ₹50 lakh for a profession; declaring the presumptive profit within the scheme's limit excuses it. Books "
  "(section 62, old 44AA) are needed once income passes ₹2,50,000 or turnover ₹25 lakh in any of the three years before. GST "
  "registration starts above ₹40 lakh for goods or ₹20 lakh for services, lower in some states. Add what you have received "
  "so far to what you expect for the rest of the year to see the room left before each.",
  br=["presumptive-tax-for-small-business", "when-you-need-books-of-account", "tax-audit-limit-with-digital-payments",
      "gst-registration-threshold"],
  tl=["business-limits-meter", "tax-audit-checker", "books-of-account-checker", "gst-registration-checker"],
  alt=["business limits meter", "which limits has my business crossed", "turnover limits for small business",
       "how close am i to tax audit limit", "44ad 44ab 44aa limits", "room left before gst registration"],
  kw="business turnover limits audit books gst registration presumptive 58 62 63 44ad 44ab 44aa room crossed", s=["itd"],
  ck="2026-12-25")
# ---- END round-64 business-limits-meter
# ---- BEGIN round-64 penalty-and-waiver-calculator (sections 439 and 440 of the 2025 Act; Finance Act, 2026 sections 21, 98, 99)
Q("penalty-waiver", "filing", "Can the penalty for under-reporting or misreporting income be waived?",
  "The penalty is 50% of the tax on under-reported income, or 200% for misreporting (section 439, the old 270A). Under section 440 "
  "(the old 270AA), as changed by the Finance Act, 2026, you can apply to the Assessing Officer for a waiver if you pay the tax and "
  "interest in the order by the demand date, file no appeal and apply within one month from the end of the month you received the "
  "order. For misreporting you also pay additional income-tax of 100% of that tax (120% for unexplained income under section 195) in "
  "place of the penalty. Giving up the appeal is a real choice: talk to a tax professional first. For 2025-26 and earlier years the old sections, 270A and 270AA, still apply.",
  tl=["penalty-and-waiver-calculator", "notice-explainer", "unexplained-cash-tax-calculator"],
  alt=["270aa immunity", "penalty waiver income tax", "section 440 immunity", "misreporting penalty waiver", "under reporting penalty 50%",
       "200% penalty", "immunity from penalty and prosecution", "penalty in lieu additional tax", "appeal or pay penalty",
       "penalty maaf kaise kare"],
  kw="penalty waiver immunity 270a 270aa 439 440 under-reporting misreporting appeal lieu additional", s=["itd"])
# ---- END round-64 penalty-and-waiver-calculator
# ---- BEGIN round-64 tax-demand-interest-calculator (section 411, old 220: the last date to pay a demand and the 1% a month)
Q("demand-interest-411", "filing", "I got a notice of demand. By when must I pay, and what is the interest if I pay late?",
  "Pay within 30 days of the day the notice was served on you, or a shorter period if the notice gives one (section 411(1) of "
  "the 2025 Act, old 220(1)). After that, simple interest of 1% for every month or part of a month runs from the day after the "
  "last date to the day you pay (section 411(3), old 220(2)). To pay in instalments or get more time, ask the Assessing Officer "
  "before the last date (section 411(5)). The interest can be reduced or waived on application for genuine hardship, a delay "
  "beyond your control, and co-operation (section 411(7)). An appeal does not stop the interest.",
  br=["reply-to-a-mismatch-notice"], tl=["tax-demand-interest-calculator", "notice-explainer"],
  alt=["interest on outstanding demand", "220(2) interest", "section 220 interest calculator", "notice of demand 30 days",
       "demand interest 1% per month", "pay tax demand in instalments", "waiver of interest 220(2a)", "section 156 demand interest",
       "demand notice kab tak bharna hai", "outstanding demand interest calculator"],
  kw="demand notice interest 411 220 156 instalments waiver outstanding default appeal", s=["efile"])
# ---- END round-64 tax-demand-interest-calculator
# ---- BEGIN round-64 appeal-deadline-and-fee-calculator (sections 358 and 362 of the 2025 Act, old 249 and 253; rules 167 and 193)
Q("appeal-deadline-fee", "filing", "What is the last date and the fee to appeal against an income tax order?",
  "A first appeal goes to the Commissioner (Appeals) or Joint Commissioner (Appeals) on Form 35 for years up to 2025-26, or Form 99 from tax year 2026-27, within 30 days of the date the "
  "notice of demand (for an assessment or penalty) or the order reached you (section 358(3), old 249). The fee is ₹250, ₹500 or "
  "₹1,000 by the total income the officer worked out (up to ₹1 lakh, up to ₹2 lakh, above), and ₹250 when the appeal is not about "
  "total income. Pay the tax due on the income in your own return before you file (section 358(6)). An appeal to the Appellate "
  "Tribunal is on Form 36 (Form 115 from tax year 2026-27), within two months from the end of the month the order reached you (section 362(3), old 253); its fee "
  "is ₹500, ₹1,500, or 1% of the assessed income up to ₹10,000. A late appeal is admitted only for sufficient cause. For a plain "
  "mistake on the record, rectification (section 287, old 154) may be simpler.",
  tl=["appeal-deadline-and-fee-calculator", "notice-explainer", "intimation-143-1-checker"],
  alt=["income tax appeal last date", "cit appeals time limit", "appeal fee income tax", "form 35 appeal", "form 99 appeal",
       "itat appeal time limit", "itat appeal fee", "how to appeal against assessment order", "appeal against penalty order",
       "section 249 appeal", "section 253 appeal", "appeal kitne din me karna hai", "condonation of delay appeal"],
  kw="appeal commissioner appeals cit(a) jcit tribunal itat deadline last date fee form 99 115 358 362 249 253 delay condonation",
  s=["itd"], ck="2026-12-25")
# ---- END round-64 appeal-deadline-and-fee-calculator
# ---- BEGIN round-64 rent-arrears-calculator (section 23 of the 2025 Act, old 25A: arrears and unpaid rent received later)
Q("rent-arrears-tax", "invest", "How much tax do I pay on rent arrears a tenant paid me this year?",
  "Arrears of rent, and unpaid rent you recover later, are house property income of the tax year you get them, not the year "
  "the rent was for (section 23 of the 2025 Act, old 25A). A flat 30% comes off with no bills (section 23(3)), and nothing "
  "else does: no loan interest, no municipal tax. The other 70% is added to your income at slab rates, in both regimes, even if "
  "you no longer own the property that year (the same section 23).",
  br=["arrears-and-unrealised-rent"], tl=["rent-arrears-calculator", "rental-income-tax-calculator"],
  alt=["rent arrears tax calculator", "tax on arrears of rent", "tax on back rent received", "unrealised rent received tax",
       "old rent received this year tax", "section 23 arrears of rent", "kiraya baqaya tax", "rent arrears 30 percent deduction"],
  kw="rent arrears unrealised unpaid back rent received late 23 25a landlord 30% house property", s=["itd"], ck="2026-12-25")
# ---- END round-64 rent-arrears-calculator
# ---- BEGIN round-64 business-asset-sale-calculator (sections 33(3), (4), 41(1)(c) and 74(2), (3) of the 2025 Act; old 32, 43(6) and 50)
Q("business-asset-sale", "biz", "How is the sale of machinery, a car or a computer used in business taxed?",
  "A business asset belongs to a block of assets of its kind. The sale price comes off the block's written-down value, not "
  "below nil (section 41(1)(c), old 43(6)), and the rest of the block is depreciated at its rate (section 33(3), old 32). Sold "
  "for more than the opening value, the year's additions and the selling expenses together, the excess is a short-term capital "
  "gain however long you held the asset (section 74(2), old 50(1)). If every asset of the block is sold, there is no "
  "depreciation that year and the difference is a short-term gain or loss (section 74(3), old 50(2)).",
  br=["depreciation-and-the-180-day-rule"], tl=["business-asset-sale-calculator", "business-capex-tax-calculator"],
  alt=["sale of depreciable asset", "section 50 capital gain", "sale of machinery used in business", "sold business car tax",
       "block of assets sale", "written down value after sale", "wdv calculator", "short term capital gain on depreciable asset",
       "block ceases to exist", "machine bechne par tax"],
  kw="depreciation block wdv written down value sale machinery car computer short-term capital gain 50 74 41 43(6)",
  s=["itd"], ck="2026-12-25")
# ---- END round-64 business-asset-sale-calculator
# ---- BEGIN round-64 tax-time-limits-checker (sections 270(4), 270(9), 282 and 287(8) of the 2025 Act; Finance Act, 2026 sections 72 and 73)
Q("notice-time-limits", "filing", "Is my income tax notice within the time limit?",
  "Under the Income-tax Act, 2025 (tax year 2026-27 onward), an intimation after processing can be sent until nine months "
  "from the end of the financial year in which you filed the return (section 270(4), old 143(1)), and a scrutiny notice served "
  "until three months from the end of that year (section 270(9), old 143(2)). A notice to show cause before reopening a year "
  "(section 281, old 148A) can come up to four years from the end of the tax year, and the notice about escaped income "
  "(section 280, old 148) up to four years and three months; both stretch to six years (and six years three months) where the "
  "escaped income is ₹50 lakh or more (section 282). Neither can come within one year of the end of the tax year (section "
  "282(3)). Rectification is open for four years from the end of the financial year of the order (section 287(8)). For tax "
  "year 2026-27, a return filed on 31 July 2027 can be processed until 31 December 2028. A notice that gives effect to an "
  "appeal or court order can come later (section 283). For earlier years, check with a chartered accountant.",
  tl=["tax-time-limits-checker", "notice-explainer", "appeal-deadline-and-fee-calculator"],
  alt=["notice time barred", "reassessment time limit", "148 notice time limit", "143(2) notice time limit",
       "143(1) intimation time limit", "scrutiny notice last date", "time limit for reopening assessment",
       "50 lakh reassessment time limit", "rectification time limit 154", "notice kitne saal tak aa sakta hai"],
  kw="time limit notice time barred limitation reassessment reopening 148 148a 143(2) 143(1) 154 280 281 282 270 287 escaped income",
  s=["itd"], ck="2026-12-25")
# ---- END round-64 tax-time-limits-checker
# ---- BEGIN round-64 return-routes-2026-27 (sections 263(1), (4), (5), (6), 267(5), 423 and 428 of the 2025 Act, as amended by the Finance Act, 2026)
Q("return-routes-2026-27", "filing", "What are the last dates for a late or revised 2026-27 return, and what is the fee?",
  "Tax year 2026-27 is the first under the Income-tax Act, 2025, and its return can be filed from April 2027. It is due by 31 July "
  "2027 (31 August 2027 with business income and no audit, 31 October 2027 with an audit; section 263(1), old 139(1)). A belated "
  "return is open until 31 December 2027 (section 263(4), old 139(4)), with a late fee of ₹1,000 if total income is up to ₹5 lakh "
  "and ₹5,000 above (section 428(a), old 234F; no fee if you were not required to file), plus 1% a month on unpaid tax (section 423, old 234A). A filed return can be "
  "revised until 31 March 2028 (section 263(5) as changed by the Finance Act, 2026), with the same fee for a revision after 31 "
  "December 2027 (section 428(b)). An updated return is open until 31 March 2032, at 25% to 70% extra tax (section 263(6), old "
  "139(8A)). These are our reading of the Act: check them on the e-filing portal before you file.",
  br=["updated-return", "belated-return-2025-26"], tl=["return-routes-2026-27", "late-filing-fee-calculator", "updated-return-calculator"],
  alt=["belated return 2026-27", "revised return 2026-27 last date", "itr 2026-27 late fee", "last date itr ay 2027-28",
       "revised return fee 428", "itr due date 2027", "ay 2027-28 belated return", "2026-27 return kab tak bhar sakte hain"],
  kw="belated revised updated 2026-27 2027-28 due date late fee 428 263 423 234f 139(4) 139(5) nine months twelve months",
  s=["itd"], ck="2026-12-25")
# ---- END round-64 return-routes-2026-27
# ---- BEGIN round-64 property-buyer-checklist (sections 393(1) item 3(i), 393(2), 92(2)(m), 185 of the 2025 Act; rule 218(3))
Q("property-buyer-tax-steps", "invest", "What tax steps do I take when I buy a house or flat?",
  "Get the seller’s PAN first. For a resident seller, deduct TDS of 1% of the price or the stamp duty value, whichever is "
  "higher, when either is ₹50 lakh or more (section 393(1), Table serial number 3(i), old 194-IA), from every payment. Pay it "
  "with Form 141 on the e-filing portal within thirty days from the end of the month you deduct, and give the seller Form 132 "
  "within fifteen days after that. For a non-resident seller the TDS is at the capital gains rate on the whole price (section "
  "393(2), old 195). If the stamp duty value is more than the price by more than the higher of ₹50,000 and 10% of the price, "
  "the whole gap is your income (section 92(2)(m), old 56(2)(x)). The seller may not take ₹20,000 or more in cash for the "
  "property, the advance included (section 185, old 269SS).",
  tl=["property-buyer-checklist", "property-purchase-tds-calculator", "property-deal-value-gap-checker"],
  alt=["buying a house tax", "buying flat tax checklist", "tax steps when buying property", "home buyer tax checklist",
       "stamp duty value more than price buyer", "cash payment for property", "ghar kharidne par tax"],  # TDS-only questions go to the tds-payer answer
  kw="buy buyer purchase house flat plot property checklist steps stamp duty value circle rate gap cash 185 269ss",
  s=["efile"], ck="2026-12-25")
# ---- END round-64 property-buyer-checklist
# ---- BEGIN round-64 defective-return-checker (section 263(7) of the 2025 Act, old 139(9); rule 166 of the Income-tax Rules, 2026)
Q("defective-return-notice", "filing", "I got a notice that my income tax return is defective. What does it mean and what do I do?",
  "Rule 166(1) of the Income-tax Rules, 2026 lists four defects: (a) a part, schedule or column that applies to you left "
  "blank, including income under each head, gross total income and total income; (b) a tax audit report (section 63) not "
  "filed before the return; (c) an updated return without the details of the tax paid under section 267; (d) MAT or AMT "
  "credit brought forward that does not match the credit carried forward in your latest return, as allowed. Section "
  "263(7) of the 2025 Act (old 139(9)) gives fifteen days from the date of the notice to fix it, or more time if you ask. "
  "Answer on the e-filing portal under e-Proceedings: Agree and upload the corrected return, or Disagree and say why. If "
  "it is not fixed in time the return is treated as invalid, as if you had not filed it; fixed late but before the "
  "assessment, the officer may still accept it (section 263(7)(c)). Go by the date in your notice. For a return of 2025-26 or earlier, the notice is under "
  "section 139(9) of the 1961 Act, which has its own list of defects: fix the one your notice names.",
  tl=["defective-return-checker", "notice-explainer", "revised-return-checker"],
  alt=["defective return notice", "139(9) notice", "section 263(7)", "defective return 15 days", "invalid return",
       "itr defective what to do", "rule 166 defective return", "audit report filed after return defective",
       "mat credit mismatch defective return", "defective return notice kya hai"],
  kw="defective return notice 139(9) 263(7) rule 166 invalid 15 days schedule blank audit report mat amt updated return",
  s=["itd"], ck="2026-12-25")
# ---- END round-64 defective-return-checker
# ---- BEGIN round-64 lock-in-break-tax-checker (Schedule XV paragraphs 4 and 5, sections 82(1) and 86(7) of the 2025 Act; old 80C(5), 80CCC, 54, 54F)
Q("lock-in-break-tax", "invest", "I sold my house within five years of getting possession. Is the 80C deduction on the home loan principal taken back?",
  "Yes, if you sell it before five years from the end of the tax year you got possession. Schedule XV, paragraph 4 of the 2025 Act "
  "(old 80C(5)) then adds every section 123 (old 80C) deduction you took on the principal, stamp duty and registration back to your "
  "income of the year you sell. Home-loan interest is not taken back. The same paragraph takes back the deduction on a life policy "
  "stopped within two years (single premium) or before two years of premiums, on a UTI or LIC Mutual Fund ULIP stopped before five "
  "years of contributions, and on eligible-issue shares sold within three years. Paragraph 5 taxes money withdrawn from SCSS or a "
  "five-year post office deposit before five years (less interest already taxed), and everything received from an insurer's pension "
  "plan (old 80CCC). A new house bought with a section 82 or 86 exemption and sold within three years brings the exemption back as "
  "capital gains.",
  br=["home-loan-principal-and-stamp-duty", "pension-plans-from-insurers"], tl=["lock-in-break-tax-checker", "lock-in-tracker"],
  alt=["sold house within 5 years 80c reversal", "80c reversed on sale of house", "surrender policy within 2 years tax",
       "scss premature withdrawal tax", "post office 5 year deposit premature withdrawal taxable", "80ccc pension plan surrender tax",
       "section 54 house sold within 3 years", "deduction added back to income", "lock in break tax", "ulip surrender 80c reversal"],
  kw="lock in break 80c reversal sold house five years possession principal stamp duty policy surrender ulip scss post office 80ccc 54 54f schedule xv",
  s=["itd"], ck="2026-12-25")
# ---- END round-64 lock-in-break-tax-checker
# ---- BEGIN round-64 amt-calculator (alternate minimum tax, section 206(2) of the 2025 Act; old 115JC to 115JF)
Q("amt", "biz", "What is alternate minimum tax (AMT), and does it apply to my firm or LLP?",
  "Alternate minimum tax applies to a person other than a company (a firm, an LLP, a co-operative society, or an individual "
  "or HUF in the old regime) that claims a profit deduction under sections 138 to 152 (old 80-IA to 80RRB), other than "
  "section 149 (old 80P), or the section 46 write-off (old 35AD). Its adjusted total income adds those deductions back; if regular tax is "
  "less than AMT on it, AMT is paid, and the excess is a credit set off in later years when regular tax is higher "
  "(section 206(2), old 115JC and 115JD). It doesn't apply in the new regime, or to an individual or HUF with a small "
  "adjusted total income, and the AMT calculator shows the rates and limits. An accountant's report in Form No. 67 is needed.",
  br=["startup-tax-holiday", "capital-spending-of-specified-businesses"], tl=["amt-calculator", "business-structure-tax-comparison"],
  alt=["alternate minimum tax", "amt", "115jc", "amt credit", "amt for llp", "amt for firm", "adjusted total income",
       "minimum tax on llp", "115jd credit", "section 206(2)", "amt kya hai"],
  kw="alternate minimum tax amt 115jc 115jd adjusted total income credit llp firm co-operative 206",
  s=["itd"], ck="2026-12-25")
# ---- END round-64 amt-calculator
# ---- BEGIN round-64 compliance-penalty-finder (sections 427, 428, 430, 441, 454, 461, 465 of the 2025 Act as the Finance Act, 2026 changed them)
Q("compliance-penalty-finder", "filing", "What is the fee or penalty for a missed tax audit, TDS statement, SFT or notice?",
  "For tax year 2026-27 onward, a tax audit report filed up to a month late costs a fee of ₹75,000, and ₹1,50,000 after that (section "
  "428(c), old 271B); the section 172 report ₹50,000 and ₹1,00,000 (section 428(d)). A late TDS or TCS statement costs ₹200 a "
  "day, never more than the TDS in it (section 427(1), old 234E). A late SFT costs ₹200 a day up to ₹1,00,000 (section 427(3)), "
  "and ₹1,000 a day up to ₹1,00,000 more if it is still not filed after a notice (section 454, old 271FA). Not keeping books can "
  "cost ₹25,000 (section 441, old 271A), and each notice under section 268(1) left unanswered ₹10,000 (section 465(1)(d)). A fee "
  "is due by law; a penalty needs an order, and most are not imposed if you show reasonable cause (section 470). For 2025-26 "
  "and earlier years the 1961 Act’s penalties apply instead: for a missed tax audit, 0.5% of turnover up to ₹1,50,000.",
  tl=["compliance-penalty-finder", "late-filing-fee-calculator", "tds-late-interest-fee-calculator", "tax-audit-checker"],
  alt=["tax audit late fee", "penalty for not filing tax audit report", "271b penalty", "234e late fee", "sft late filing penalty",
       "271fa penalty", "penalty for not replying to notice", "272a penalty", "books of account penalty", "income tax penalty list",
       "section 428 fee", "late fee for tax audit 75000"],
  kw="fee penalty late default audit 428 427 454 441 465 271b 234e 271fa 271a 272a sft tds statement notice reasonable cause 470",
  s=["itd"], ck="2026-12-25")
# ---- END round-64 compliance-penalty-finder
# ---- BEGIN round-64 nri-share-fund-tax-calculator (sections 196(2), 197(2), 198(3) and 156 of the 2025 Act; Finance Act, 2026, First Schedule, Part II)
Q("nri-share-fund-tax", "nri", "How is an NRI taxed on Indian shares and mutual funds, and can the TDS come back?",
  "A non-resident pays the same capital gains rates as a resident, with the same yearly tax-free limit on long-term gains on listed "
  "shares and equity funds (section 198, old 112A). Two things are different. The unused basic exemption is not taken off the gains: "
  "sections 196(2), 197(2) and 198(3) (old 111A and 112) give that only to a resident individual or HUF. And there is no rebate under "
  "section 156 (old 87A), which is for an individual resident in India. Brokers, fund houses and banks deduct TDS at the rates for "
  "non-residents as they pay you; if that is more than your tax for the year, file your return (ITR-2) to get the rest back.",
  br=["nri-no-return-if-only-investment-income", "ltcg-exemption-on-shares"],
  tl=["nri-share-fund-tax-calculator", "share-capital-gains-calculator", "mutual-fund-tax-calculator"],
  alt=["nri capital gains tax shares", "nri mutual fund tax", "nri tds refund shares", "nri basic exemption capital gains",
       "nri ltcg 112a", "nri stcg 111a", "non resident share sale tax india", "nri mutual fund redemption tds"],
  kw="nri non-resident shares mutual fund capital gains tds refund basic exemption rebate 196 197 198 111a 112a 156 87a",
  s=["itd"], ck="2026-12-26")
# ---- END round-64 nri-share-fund-tax-calculator
# ---- BEGIN round-64 corporate-action-cost-calculator (sections 90(5)-(6), 73(1) Table Sl. No. 14-15 and 2(101) of the 2025 Act; old 55(2)(aa), 49(2C)-(2D), 2(42A))
Q("bonus-rights-demerger-cost", "invest", "What is the cost and holding period of bonus shares, rights shares or shares from a demerger?",
  "Under the Income-tax Act, 2025: bonus shares cost nil and are held from the date of allotment (section 90(6)(d), old "
  "55(2)(aa); section 2(101)); your original shares keep what you paid and their own date. Rights shares you take cost what "
  "you paid for them and are held from the date of allotment (section 90(6)(c)); a rights entitlement you sell or give up "
  "costs nil and is held from the date of the offer (section 90(6)(b)). In a demerger the new company’s shares cost A x B / C "
  "of your original cost, where B is the net book value of the assets moved and C the net worth of the company just before "
  "the demerger (section 73, Table: Sl. No. 14, old 49(2C)); the original shares keep the rest (Sl. No. 15). Shares from a "
  "demerger by an Indian company carry the date you bought the original shares. Use the company’s published figures.",
  tl=["corporate-action-cost-calculator", "capital-gain-type-finder", "share-capital-gains-calculator"],
  alt=["bonus shares cost of acquisition", "bonus share holding period", "rights issue cost of acquisition",
       "rights entitlement sold tax", "demerger cost of acquisition", "demerger cost split", "cost of shares after demerger",
       "bonus shares long term or short term", "55(2)(aa)", "49(2c) demerger", "bonus share ka cost kya hai"],
  kw="bonus rights demerger cost acquisition holding period allotment entitlement renounce net book value net worth 90(6) 73 2(101)",
  s=["itd"], ck="2026-12-26")
# ---- END round-64 corporate-action-cost-calculator
# ---- BEGIN round-64 reit-invit-distribution-calculator (section 223, Schedule V Sl. 3 to 5, sections 92(2)(k) and 72(4) of the 2025 Act; old 115UA, 10(23FD), 56(2)(xii), 48)
Q("reit-invit-payout-tax", "invest", "Is the payout from a REIT or InvIT taxable?",
  "Partly. Each part keeps the nature it had in the trust (section 223(1) of the 2025 Act, old 115UA). Interest the trust got "
  "from its project companies and a REIT's rent from property it owns directly are taxed at your slab rate; so is a dividend from "
  "a company that chose the lower tax rate of section 200 (old 115BAA). Schedule V, Sl. 5 (old 10(23FD)) exempts the rest: the "
  "dividend from a company that did not choose it, and income the trust has already paid tax on. A repayment of debt or capital "
  "is not taxed until the repayments on a unit since issue pass its issue price (the specified sum, section 92(2)(k), old "
  "56(2)(xii)); until then it comes off your cost of the units (section 72(4), old 48). The trust deducts TDS at 10% from a "
  "resident's interest, rent and taxable dividend (section 393(1), Table Sl. 4(ii)).",
  tl=["reit-invit-distribution-calculator", "dividend-tax-calculator"],
  alt=["reit dividend taxable", "invit distribution tax", "reit repayment of debt taxable", "business trust income unit holder",
       "reit interest tax", "invit tds", "return of capital reit tax", "specified sum business trust", "56(2)(xii)", "10(23fd)"],
  kw="reit invit business trust unit holder distribution interest dividend rent repayment debt capital specified sum 92(2)(k) 223 115ua 10(23fd) cost",
  s=["itd"], ck="2026-12-26")
# ---- END round-64 reit-invit-distribution-calculator
# ---- BEGIN round-78 business-trust-unit-cost-tracker (sections 72(4) and 92(2)(k) of the 2025 Act; old 48, 56(2)(xii))
Q("reit-invit-unit-cost-after-repayment", "invest", "What is my cost when I sell REIT or InvIT units after capital repayments?",
  "What you paid, less the repayments of debt or capital that were not taxed (section 72(4) of the 2025 Act, old 48). So the gain is "
  "bigger than sale price less purchase price. Repayments on a unit are taxed only once their total since issue, including what earlier "
  "holders got, passes its issue price; that part is income from other sources (section 92(2)(k), old 56(2)(xii)) and does not cut your "
  "cost. Interest, rent and dividend do not change the cost. Listed units are long-term after more than 12 months.",
  tl=["business-trust-unit-cost-tracker", "reit-invit-distribution-calculator"],
  alt=["reit adjusted cost of acquisition", "sell invit units capital gain", "reit units sold cost after return of capital",
       "invit unit cost reduced by repayment"],
  kw="reit invit unit cost adjusted reduced repayment capital sell sale gain issue price 72(4)",
  s=["itd"], ck="2026-12-27")
# ---- END round-78 business-trust-unit-cost-tracker

# ---- BEGIN round-64 bonus-dividend-stripping-checker (section 175(8) to (10) of the 2025 Act; old 94(7), 94(8))
Q("bonus-dividend-stripping", "invest", "I bought units just before the bonus record date and sold the old ones at a loss. Can I set off that loss?",
  "Not if you bought them within three months before the record date and sold within nine months after it while still holding "
  "some bonus units. Section 175(9) of the Income-tax Act, 2025 (old 94(8)) then ignores the whole loss, and section 175(10) makes "
  "it the cost of the bonus units you hold, so it comes back when you sell those. Section 175(8) (old 94(7)) does the same for a "
  "dividend or income, but only if it was exempt in your hands and only up to that amount; the sale window is three months for "
  "shares and nine for units. Dividends and fund income are usually taxed in your hands, so check whether yours was exempt.",
  br=["tax-loss-harvesting", "carry-forward-losses"], tl=["bonus-dividend-stripping-checker", "tax-loss-harvesting-calculator"],
  alt=["bonus stripping", "dividend stripping", "94(7)", "94(8)", "bonus units loss ignored", "bonus shares loss set off",
       "loss on shares bought before record date", "record date loss disallowed", "buy before record date sell after loss"],
  kw="bonus dividend stripping record date loss ignored set off 175 94(7) 94(8) units shares harvesting march",
  s=["itd"], ck="2026-12-26")
# ---- END round-64 bonus-dividend-stripping-checker
# ---- BEGIN round-64 foreign-income-rupee-converter (Income-tax Rules, 2026: Rule 206 Table, Rule 76(7)(b), (12), (13))
Q("foreign-income-rate-date", "nri", "Which exchange rate converts foreign income into rupees, and when is Form 44 due?",
  "SBI's telegraphic transfer (TT) buying rate, on a date set by Rule 206 of the Income-tax Rules, 2026. Salary, "
  "dividends, interest on securities and capital gains use the last day of the month before the month the income is due, "
  "declared or paid, or the asset is sold. Bank interest, rent, business and other income use the last day of the tax "
  "year. Foreign tax for credit uses the last day of the month before it was paid or withheld (Rule 76(7)(b)). Form 44, "
  "the foreign tax credit form from tax year 2026-27 (old Form 67), is due within twelve months from the end of the tax "
  "year if the return was filed by its due date or as a belated return (Rule 76(12)); with an updated return, by the day "
  "you file it (Rule 76(13)).",
  br=["dtaa-relief-and-foreign-tax-credit", "foreign-tax-credit-on-rsus"],
  tl=["foreign-income-rupee-converter", "foreign-tax-credit-calculator", "schedule-fa-helper"],
  alt=["tt buying rate date", "sbi tt rate foreign income", "rule 115 exchange rate", "rule 206 exchange rate",
       "convert foreign dividend to rupees", "form 44 due date", "form 44 deadline", "exchange rate for rsu dividends",
       "foreign salary conversion rate", "which date exchange rate foreign tax credit"],
  kw="tt buying rate sbi exchange rate conversion foreign income dividend salary interest rupees form 44 form 67 rule 206 rule 115 rule 76",
  s=["itd"], ck="2026-12-26")
# ---- END round-64 foreign-income-rupee-converter
# ---- BEGIN round-64 bond-debenture-tax-calculator (sections 2(101)(b), 76 and 197 of the 2025 Act; old 2(42A), 50AA, 112)
Q("bond-debenture-tax", "invest", "How is the gain on selling a bond, debenture or market-linked debenture taxed?",
  "It depends on the kind. A listed bond or debenture, or a notified zero-coupon bond, held more than 12 months is long-term "
  "(section 2(101)(b) of the 2025 Act, old 2(42A)) and taxed at 12.5% with no indexation (section 197, old 112). Held 12 months "
  "or less, the gain is added to your income at slab rates. A market-linked debenture, and an unlisted bond or debenture sold, "
  "redeemed or matured from 23 July 2024, is always short-term, however long you held it (section 76, old 50AA). The interest is "
  "taxed at your slab rates every year, and TDS on it counts towards your tax.",
  br=["tax-free-bonds", "long-term-holding-periods"], tl=["bond-debenture-tax-calculator", "tds-rate-finder"],
  alt=["tax on selling bonds", "debenture capital gains tax", "unlisted ncd tax", "market linked debenture tax", "mld taxation",
       "zero coupon bond tax", "section 50aa unlisted bonds", "listed ncd long term 12 months", "bond redemption tax", "ncd interest tax"],
  kw="bond debenture ncd listed unlisted market linked mld zero coupon 50aa 76 2(42a) 2(101) 112 197 indexation redemption maturity interest tds",
  s=["itd"], ck="2026-12-26")
# ---- END round-64 bond-debenture-tax-calculator
# ---- BEGIN round-64 nri-special-regime-compare (sections 212 to 216 and 217(2) of the 2025 Act; Finance Act, 2026 section 60)
Q("nri-special-vs-normal", "nri", "Should an NRI opt out of the 20% special regime for foreign-exchange assets?",
  "Compare both each year. Under sections 212 to 216 (old 115C to 115H), interest and dividends on Indian shares, public-company "
  "debentures or deposits and central government securities bought with foreign exchange are taxed at 20% from the first rupee, "
  "and long-term gains on them at 12.5%, with the gain spared if the net sale price is reinvested in such assets within six "
  "months (section 215). Under the normal rules interest goes in your slabs and listed-share gains get the yearly exemption, "
  "which often wins on a small income. You opt out for a year by declaring it in that year's return (section 217(2), put in by "
  "the Finance Act, 2026), so opting out always means filing.",
  br=["nri-special-20-percent-regime", "nri-no-return-if-only-investment-income"],
  tl=["nri-special-regime-compare", "nri-share-fund-tax-calculator"],
  alt=["115i", "nri opt out 115e", "nri special regime or normal", "chapter xii-a opt out", "section 217 nri",
       "nri 20 percent or slab rates", "nri foreign exchange asset compare"],
  kw="nri opt out special regime 20 percent foreign exchange asset 212 214 215 216 217 115e 115i slab compare",
  s=["itd"], ck="2026-12-26")
# ---- END round-64 nri-special-regime-compare
# ---- BEGIN round-64 senior-75-no-return-check (sections 402(39), 393(1) Table Sl. No. 8(iii) and 263(8)(b) of the 2025 Act; rule 208; old 194P)
Q("no-return-at-75-check", "filing", "My parent is over 75 and has only pension and bank interest. Do they need to file an income tax return?",
  "Not if the conditions of section 402(39) of the Income-tax Act, 2025 (old 194P) are met: a resident aged 75 or more at any "
  "time in the tax year, with pension income and no other income except interest from accounts in the same specified bank "
  "that pays the pension, who gives that bank a declaration in Form 125 (rule 208, old Form 12BBA) with proof of deductions. "
  "The bank then works out the tax after deductions and rebate and deducts it (section 393(1), Table: Sl. No. 8(iii)), and "
  "for that year no return is required (section 263(8)(b)). Rent, gains, dividends or interest from another bank or the post "
  "office rule it out. Only a bank notified by the Central Government can take Form 125: ask the pension bank. As we read "
  "it, a refund of excess tax still needs a return.",
  br=["no-return-at-75-with-pension-and-interest"], tl=["senior-75-no-return-check", "must-i-file-itr-checker", "senior-citizen-tax-calculator"],
  alt=["no itr at 75", "itr exemption for 75 years", "senior citizen above 75 itr", "form 125 senior citizen",
       "form 12bba", "194p exemption", "specified senior citizen", "do my parents need to file itr",
       "pension and interest same bank no return", "75 saal se upar itr"],
  kw="75 seventy five senior pension interest same bank specified form 125 12bba 194p 402(39) 263(8) no return parent",
  s=["itd"], ck="2026-12-26")
# ---- END round-64 senior-75-no-return-check
# ---- BEGIN round-64 tax-free-gain-room (sections 196(2), 197(2), 198(2)-(3) and 156(2) of the 2025 Act: unused basic exemption plus the free limit)
Q("tax-free-gain-room", "invest", "I am retired with little income. How much capital gain can I book tax-free before 31 March?",
  "More than ₹1.25 lakh, if you are resident and your other income is below the basic exemption limit. The first ₹1.25 lakh a year of "
  "long-term gains on listed shares and equity funds is not taxed (section 198, old 112A), and the part of the basic exemption your "
  "other income leaves unused is taken off gains taxed at special rates too (sections 196(2), 197(2) and 198(3), old 111A and 112). "
  "In the new regime, with ₹2.5 lakh of pension and interest, that is ₹1.5 lakh unused plus ₹1.25 lakh: ₹2.75 lakh of long-term gains "
  "with no tax. Near ₹12 lakh of income the rebate (section 156, old 87A) sets the limit instead, as the gains count in total income. "
  "Non-residents get only the ₹1.25 lakh.",
  br=["harvest-long-term-gains", "ltcg-exemption-on-shares", "higher-basic-exemption-for-seniors"],
  tl=["tax-free-gain-room", "tax-loss-harvesting-calculator"],
  alt=["tax free capital gains retired", "unused basic exemption capital gains", "book gains tax free senior citizen",
       "ltcg harvesting low income", "how much ltcg can i book without tax", "basic exemption against ltcg",
       "housewife capital gains tax free", "gain harvesting more than 1.25 lakh"],
  kw="tax-free gain room harvest basic exemption unused shortfall retiree senior housewife 1.25 lakh 196 197 198 112a 111a 87a 156",
  s=["itd"], ck="2026-12-26")
# ---- END round-64 tax-free-gain-room
# ---- BEGIN round-64 nri-share-gain-currency-calculator (section 72(6), old 48 first proviso; Rule 52, old Rule 115A)
Q("nri-share-gain-foreign-currency", "nri", "I am an NRI and bought Indian shares with dollars. Is my gain worked out in rupees or dollars?",
  "For a non-resident, the gain on shares in or debentures of an Indian company is worked out in the foreign currency first "
  "used to buy them, then converted back into rupees: section 72(6) of the Income-tax Act, 2025 (old 48, first proviso). "
  "Rule 52 of the Income-tax Rules, 2026 (old Rule 115A) converts the cost at the average of SBI's TT buying and selling "
  "rates on the day you bought, the sale price and selling costs at that average on the day you sold, and the gain back at "
  "the TT buying rate on the day you sold. It does not apply to long-term gains on listed equity shares with STT paid "
  "(section 198, old 112A), long-term gains on unlisted shares (section 197(4), old 112(1)(c)(iii)), or unlisted "
  "debentures and market linked debentures (section 76, old 50AA), which are worked out in rupees.",
  tl=["nri-share-gain-currency-calculator", "nri-share-fund-tax-calculator", "foreign-income-rupee-converter"],
  alt=["nri capital gains foreign currency", "48 first proviso", "section 72(6)", "rule 115a exchange rate",
       "nri shares rupee depreciation gain", "nri gain in dollars", "nri unlisted shares capital gain",
       "tt buying selling average capital gains", "nri debentures capital gain conversion"],
  kw="nri non-resident shares debentures indian company foreign currency dollars capital gain conversion tt buying selling rate rule 52 115a 72(6) 48 first proviso rupee",
  s=["itd"], ck="2026-12-26")
# ---- END round-64 nri-share-gain-currency-calculator
# ---- BEGIN round-65 high-value-transaction-report-checker (section 508(1), old 285BA; rule 237, old rule 114E; Form No. 165)
Q("sft-high-value-reporting", "filing", "Will my bank report my cash deposits or credit card bills to the income tax department?",
  "Yes, above set levels. Under section 508(1) of the Income-tax Act, 2025 (old 285BA) and rule 237 of the Income-tax "
  "Rules, 2026 (old rule 114E), banks, card issuers, companies, forex dealers, insurers and property registrars file a "
  "statement of financial transaction (Form No. 165) by 31 May after the financial year. Examples: cash deposits of ten "
  "lakh rupees or more in a year in savings accounts at one bank; credit card bills paid in cash of one lakh rupees or "
  "more, or ten lakh rupees or more by other modes; new fixed deposits of ten lakh rupees or more; a property deal of "
  "forty-five lakh rupees or more by price or stamp duty value. Each reporter adds up only the accounts it holds, and "
  "gives the whole of a joint account to every holder. Being reported is not a tax; keep proof of where the money came from.",
  tl=["high-value-transaction-report-checker", "ais-matcher", "tax-notice-risk-checker"],
  alt=["sft reporting limits", "high value transactions reported to income tax", "cash deposit 10 lakh savings account",
       "credit card bill 1 lakh cash reported", "rule 114e", "section 285ba", "form 61a", "form 165",
       "statement of financial transaction", "will bank report cash deposit"],
  kw="sft statement of financial transaction high value transaction reported bank cash deposit credit card fixed deposit property registrar insurance premium forex rule 237 114e 285ba 508 form 165 ais",
  s=["itd"], ck="2026-12-26")
# ---- END round-65 high-value-transaction-report-checker
# ---- BEGIN round-65 pan-quoting-checker (rules 159 to 161 of the Income-tax Rules, 2026; section 262 of the 2025 Act)
Q("pan-quoting-transactions", "filing", "Which transactions need my PAN, and what if I don't have one?",
  "Rule 159 of the Income-tax Rules, 2026 lists sixteen. Among them: a property deal where the price or stamp duty value is "
  "more than ₹20 lakh, a motor vehicle over ₹5 lakh, mutual fund units or bonds over ₹50,000, a time deposit over ₹50,000 "
  "(or over ₹5 lakh in a year), cash deposits or withdrawals of ₹10 lakh or more in a year, a hotel or event bill over ₹1 lakh "
  "in cash, and any other goods or services over ₹2 lakh. A credit card, a demat account and a bank account (other than a "
  "basic savings account) need it at any amount. With no PAN, a person that is not a company or firm gives Form No. 97 for "
  "items 11 to 16 (property, bank account, time deposit, insurance, hotel bill, other goods and services) but must apply for "
  "a PAN for items 1 to 10, and for property above ₹45 lakh. A minor with no taxable income quotes a parent’s PAN. Cash of "
  "₹20 lakh or more in a year, and opening a current account, also fall under rule 161: you quote a PAN or Aadhaar number "
  "and it is authenticated (section 262(9)).",
  tl=["pan-quoting-checker", "pan-aadhaar-link-guide", "cash-rules-checker"],
  alt=["is pan mandatory", "pan required for cash deposit", "pan for property purchase", "form 60 no pan", "form 97",
       "rule 114b", "pan for jewellery purchase", "pan for fixed deposit", "pan limit for cash deposit", "bina pan ke",
       "transactions requiring pan", "quote pan"],
  kw="pan quote quoting mandatory required form 97 form 60 no pan rule 159 161 114b transaction property cash deposit fd jewellery",
  s=["efile"], ck="2026-12-26")
# ---- END round-65 pan-quoting-checker
# ---- BEGIN round-65 unpaid-dues-deduction-checker (section 37, old 43B; section 29(1)(e), old 36(1)(va), as substituted by the Finance Act, 2026 section 39)
Q("unpaid-dues-pf-esi", "biz", "Is the employees' PF or ESI paid late still deductible?",
  "From tax year 2026-27, the PF and ESI share cut from employees' pay is deductible if it is credited to their fund accounts by "
  "the due date of your return (section 29(1)(e), old 36(1)(va), as substituted by the Finance Act, 2026). Credited later, it "
  "counts in no year. Taxes, your own PF contribution as employer, bonus, leave encashment and bank interest count for the year "
  "if paid by the return's due date, or else in the year paid (section 37, old 43B). Bills of micro and small suppliers get no "
  "grace past 31 March.",
  br=["pay-taxes-bonus-and-loan-interest-before-filing"], tl=["unpaid-dues-deduction-checker", "msme-payment-tracker"],
  alt=["employee pf late deposit deduction", "esi late payment disallowance", "36(1)(va)", "pf paid after due date deduction",
       "43b unpaid bonus", "unpaid expenses at year end", "bonus paid after 31 march", "interest converted into loan 43b",
       "employee contribution pf return due date", "pf late jama kiya to deduction milega"],
  kw="43b 37 29(1)(e) 36(1)(va) pf esi employee contribution late unpaid bonus leave encashment interest return due date",
  s=["itd"], ck="2026-12-26")
# ---- END round-65 unpaid-dues-deduction-checker
# ---- BEGIN round-65 lower-tds-certificate-calculator (section 395(1) of the 2025 Act, old 197; rule 213, Form 128)
Q("lower-tds-worth-it", "biz", "My TDS will be more than my tax this year. Is a lower or nil TDS certificate worth applying for?",
  "Compare the TDS your payers will cut in the year with your tax on the year's income. If the TDS is more, the excess "
  "comes back only as a refund after you file. Under section 395(1) of the Income-tax Act, 2025 (old 197) you can apply "
  "to the Assessing Officer, in Form 128 (rule 213, old Form 13), for deduction at a lower rate or none. The certificate "
  "names each payer and the amount, covers payments from when it is issued for the period of the tax year written in it, "
  "and the officer looks at your estimated tax, the last four years and tax already paid. It lowers TDS, not tax. "
  "On bank interest with nil tax, a Form 121 declaration is simpler.",
  br=["lower-tds-certificate"], tl=["lower-tds-certificate-calculator", "tds-rate-finder", "refund-estimator"],
  alt=["is lower tds certificate worth it", "tds more than my tax", "nil tds certificate", "form 128 worth applying",
       "section 395 lower deduction", "lower deduction certificate rate", "tds refund locked", "197 certificate calculator"],
  kw="lower nil tds certificate form 128 form 13 395 197 rule 213 excess tds refund rent fees commission interest rate",
  s=["itd"], ck="2026-12-26")
# ---- END round-65 lower-tds-certificate-calculator
# ---- BEGIN round-65 retirement-lumpsum-relief-calculator (section 157(1)-(2) of the 2025 Act, old 89; rule 73(1) Table Sl. No. 2 to 5 and 73(3)-(4), old Rule 21A)
Q("relief-on-gratuity-commuted-pension", "salary", "Can I get section 89 relief on taxable gratuity, retrenchment compensation or commuted pension?",
  "Yes, under section 157(1) of the Income-tax Act, 2025 (old 89), by the average-rate method of rule 73 of the Income-tax "
  "Rules, 2026: relief = the taxable lump sum x (R1 - RAvg), where R1 is this year's average rate of tax with the lump sum "
  "and RAvg the average of the earlier years' rates, each year's income increased by a share of the lump sum. Gratuity for "
  "five to under fifteen years of service uses two earlier years and half each; fifteen years or more, three years and a "
  "third each. Compensation on termination needs at least three years of continuous service and at least three years of "
  "the term unexpired; commuted pension has no such condition (three years, a third each). There is no relief where the "
  "voluntary retirement deduction (section 19(1) Table Sl. No. 12, old 10(10C)) was claimed (section 157(2)). Furnish Form "
  "39 on or before the due date of your return (rule 73(3)).",
  br=["relief-for-salary-arrears", "gratuity", "retrenchment-compensation", "commuted-pension"],
  tl=["retirement-lumpsum-relief-calculator", "gratuity-calculator", "salary-arrears-relief-calculator"],
  alt=["section 89 relief on gratuity", "89 relief commuted pension", "relief on retrenchment compensation",
       "rule 21a relief", "form 10e gratuity", "form 39 gratuity", "section 157 gratuity relief",
       "average rate of tax gratuity relief", "gratuity relief calculation"],
  kw="gratuity commuted pension commutation compensation termination retrenchment lump sum relief 157 89 rule 73 21a form 39 10e average rate",
  s=["itd"], ck="2026-12-26")
# ---- END round-65 retirement-lumpsum-relief-calculator
# ---- BEGIN round-65 personal-asset-sale-checker (personal effects: section 2(22)(ii) and Explanation (B), old 2(14); 2(101), old 2(42A))
Q("personal-effects-sale", "invest", "Do I pay tax on selling my old car, furniture, phone, jewellery or a painting?",
  "Only if the item is a capital asset. Under section 2(22) of the Income-tax Act, 2025 (old 2(14)) a capital asset does not "
  "include personal effects: movable things, including clothes and furniture, held for personal use by you or a family member "
  "who depends on you. So selling your own car, furniture or phone is not taxed, and a loss on it can't be set off. Jewellery "
  "(ornaments of gold, silver or platinum, and precious stones), archaeological collections, drawings, paintings, sculptures and "
  "any work of art are never personal effects: the gain on them is taxed, long-term if held more than 24 months (section 2(101), "
  "old 2(42A)). Inherited or gifted items keep the previous owner's cost and holding period.",
  br=["long-term-holding-periods"], tl=["personal-asset-sale-checker", "gold-tax-calculator", "capital-gain-type-finder"],
  alt=["tax on selling old car", "is car a capital asset", "sale of personal effects tax", "tax on selling jewellery",
       "tax on selling painting", "sale of household goods tax", "selling used phone income tax", "old jewellery exchange tax",
       "personal effects capital asset", "antique sale capital gain"],
  kw="personal effects car furniture household jewellery ornaments painting sculpture art antique archaeological capital asset 2(22) 2(14) sale",
  s=["itd"], ck="2026-12-26")
# ---- END round-65 personal-asset-sale-checker
# ---- BEGIN round-65 co-owned-property-sale-splitter (sections 24, 82, 85 and 393(1) Table item 3(i) Note 1 of the 2025 Act; old 26, 54, 54EC, 194-IA)
Q("co-owned-property-sale", "invest", "We own a house jointly and are selling it. How is the capital gain and the TDS split between us?",
  "Each co-owner is taxed on their own share: their share of the price less their share of the cost, in their own return, "
  "at their own rates (section 24 of the Income-tax Act, 2025 says co-owners with definite shares are taxed separately for "
  "rent; the gain is split the same way, as we read it). Each owner can claim their own section 82 (old 54) exemption for a "
  "house they buy, and their own section 85 (old 54EC) bonds. The buyer deducts 1% TDS on each resident owner’s share if the "
  "whole price or stamp duty value is ₹50 lakh or more: Note 1 to section 393(1) Table item 3 (old 194-IA) counts what all "
  "buyers pay all sellers together, so a share under ₹50 lakh still has TDS. A non-resident owner’s share has TDS at the "
  "capital gains rate.",
  br=["co-own-a-rental", "section-54-new-house", "section-54ec-bonds"],
  tl=["co-owned-property-sale-splitter", "property-purchase-tds-calculator", "capital-gains-exemption-calculator"],
  alt=["joint property sale capital gains", "sell jointly owned house tax", "husband wife joint property sale tax",
       "tds 194ia two sellers", "each co-owner share below 50 lakh tds", "co-owner capital gain split",
       "joint owner section 54 each", "joint property bechne par tax"],
  kw="joint co-owner co-owned jointly owned property sale share capital gain split tds 194ia 393 50 lakh each owner 54 82 54ec",
  s=["itd"], ck="2026-12-26")
# ---- END round-65 co-owned-property-sale-splitter
# ---- BEGIN round-65 startup-tax-holiday-planner (section 140, old 80-IAC, as the Finance Act, 2026 section 46 changed it)
Q("startup-holiday-years", "biz", "Which three years should my startup claim the 80-IAC (section 140) deduction for?",
  "A company or LLP incorporated on or after 1 April 2016 and before 1 April 2030, holding the Inter-Ministerial Board "
  "certificate, deducts all the profit of its eligible business for any three consecutive tax years out of the ten "
  "beginning with the year it was incorporated (section 140, old 80-IAC). From 2026-27 the turnover limit is ₹300 crore "
  "(Finance Act, 2026, section 46). Pick the three years with the most profit: a loss year inside the block wastes one of "
  "them. A company still pays minimum alternate tax on book profit, and an LLP alternate minimum tax, so the saving is "
  "smaller than the full tax. The planner compares every block.",
  br=["startup-tax-holiday"], tl=["startup-tax-holiday-planner", "amt-calculator"],
  alt=["80iac which years", "80-iac three years out of ten", "startup tax holiday which year", "section 140 startup deduction",
       "80-iac turnover limit 300 crore", "startup tax exemption 3 years", "80-iac mat", "startup holiday kab claim kare"],
  kw="80-iac 80iac section 140 startup holiday three consecutive years ten imb certificate turnover 300 crore mat amt",
  s=["itd"], ck="2026-12-26")
# ---- END round-65 startup-tax-holiday-planner
# ---- BEGIN round-65 company-loan-to-shareholder-checker (deemed dividend: section 2(40)(e), old 2(22)(e); Finance Act, 2026 s.35)
Q("company-loan-deemed-dividend", "biz", "I took a loan from my own private company. Is it taxed as a dividend?",
  "It can be. Under section 2(40)(e) of the Income-tax Act, 2025 (the old 2(22)(e)), a payment by a company in which the public "
  "are not substantially interested (such as a private company) is a dividend if it is a loan or advance to a shareholder who "
  "beneficially owns at least 10% of the voting power, a loan to a firm or company in which that shareholder has a substantial "
  "interest (20% of its income, or of its votes for a company), or a payment made for that shareholder's benefit. It counts only "
  "up to the company's accumulated profits up to the date of payment, and is taxed at your slab rates in the year paid. A loan "
  "made in the ordinary course by a company whose business is largely lending is left out. The Finance Act, 2026 did not change "
  "sub-clause (e).",
  tl=["company-loan-to-shareholder-checker", "dividend-tax-calculator", "business-structure-tax-comparison"],
  alt=["deemed dividend", "loan from company to director tax", "section 2(22)(e)", "loan to shareholder deemed dividend",
       "company paid my personal expenses tax", "loan from private limited company to shareholder", "advance from company to director",
       "loan to sister concern deemed dividend", "2(40)(e) deemed dividend", "director loan from own company tax"],
  kw="deemed dividend loan advance shareholder director private company accumulated profits voting power substantial interest 2(22)(e) 2(40)(e) concern",
  s=["itd"], ck="2026-12-26")
# ---- END round-65 company-loan-to-shareholder-checker
# ---- BEGIN round-65 company-mat-calculator (section 206(1), old 115JB, and 206(3), old 115JAA credit, as amended by the Finance Act, 2026)
Q("company-mat", "biz", "Does my company pay minimum alternate tax (MAT), and can it use old MAT credit?",
  "A company on normal rates pays minimum alternate tax when tax on its total income is less than MAT on its book profit, "
  "the profit in its accounts with the adjustments of section 206(1)(c) (old 115JB). The Finance Act, 2026 cut the MAT "
  "rate and dropped the credit for MAT paid from 2026-27 on. A company that has opted for section 200 or 201 (old 115BAA "
  "or 115BAB) pays no MAT, and can set off MAT credit carried forward from the 1961 Act (old 115JAA) up to a share of its "
  "tax each year (section 206(3) as substituted). The MAT calculator shows the rate, the limit and the sums. An "
  "accountant's report in Form No. 66 is needed.",
  tl=["company-mat-calculator", "amt-calculator", "business-structure-tax-comparison"],
  alt=["minimum alternate tax", "mat", "115jb", "mat credit", "115jaa", "book profit tax", "mat on company",
       "mat credit set off 115baa", "section 206(1)", "mat rate 2026", "company mat kya hai"],
  kw="minimum alternate tax mat 115jb 115jaa book profit credit company 206 section 200 201 115baa",
  s=["itd"], ck="2026-12-26")
# ---- END round-65 company-mat-calculator
# ---- BEGIN round-65 new-employee-deduction-calculator (section 146 of the 2025 Act, old 80JJAA; rule 68, Form No. 34)
Q("new-employee-deduction-amount", "biz", "How much extra deduction do I get for hiring new employees?",
  "If section 63 (tax audit) applies to your business, section 146 of the Income-tax Act, 2025 (old 80JJAA) lets you "
  "deduct 30% of the pay to additional employees, on top of the pay itself, for three tax years starting with the year "
  "you hire them. A new hire counts if the total headcount went up from the last day of the year before, and the person "
  "earns ₹25,000 a month or less, works at least 240 days in the year (150 in apparel, footwear or leather), is in a "
  "recognised provident fund and is paid by bank. An accountant certifies the claim in Form No. 34 (rule 68). It is "
  "allowed in the new regime too.",
  br=["new-employee-deduction"], tl=["new-employee-deduction-calculator", "tax-audit-checker"],
  alt=["80jjaa deduction calculator", "section 146 additional employee cost", "deduction for new hires",
       "30% deduction on new employees salary", "form 10da 80jjaa", "form 34 new employees", "employment generation deduction",
       "new employee 240 days rule", "naye employee rakhne par deduction"],
  kw="80jjaa 146 additional employee cost new hires employees 30% 240 days 150 days pay limit epf form 34 10da headcount",
  s=["itd"], ck="2026-12-26")
# ---- END round-65 new-employee-deduction-calculator
# ---- BEGIN round-65 letting-income-head-checker (heads for letting income: sections 20(1), 20(2), 26(4), 92(2)(f) and (g), 93(1)(c) of the 2025 Act)
Q("letting-income-head", "money", "Is rent from a furnished flat or a factory with machinery house property or other income?",
  "Rent from a building you own is income from house property (section 20(1) of the Income-tax Act, 2025), and letting a "
  "residential house by its owner is taxed only as house property (section 26(4)). Hire charges for furniture, machinery or plant "
  "you own are income from other sources unless hiring is your business (section 92(2)(f)), and so is rent for a building let "
  "with them when it can't be let without them (section 92(2)(g)). Under other sources you deduct insurance, municipal tax, "
  "repairs and depreciation, not the 30% (section 93(1)(c)). A furnished house that can't be let without its furniture is "
  "unsettled between the two rules; a separate rent for the furniture avoids the question.",
  tl=["letting-income-head-checker", "rental-income-tax-calculator", "income-heads-finder"],
  alt=["furnished flat rent head of income", "composite rent house property or other sources", "machinery let with building tax",
       "hire charges income head", "is rent business income", "sublet income tax head", "factory let with machinery tax",
       "rent from business centre head", "letting income other sources"],
  kw="letting rent hire furniture machinery plant building inseparable composite house property other sources business 92(2)(g) 26(4) sublet",
  s=["itd"], ck="2026-12-26")
# ---- END round-65 letting-income-head-checker
# ---- BEGIN round-65 inherited-gifted-asset-cost-finder (cost of an inherited or gifted asset: section 73(1) Table item 1 and 73(2)(a), old 49(1); 2(101)(c), old 2(42A); 90(9)(b) to 90(11), old 55(2)(b))
Q("inherited-asset-cost", "invest", "What is my cost and holding period for a house, gold or shares I inherited or was gifted?",
  "The cost for which the previous owner acquired it, plus improvements paid for by the previous owner or you (section 73(1) "
  "of the Income-tax Act, 2025, Table item 1, the old 49(1)). The previous owner is the last owner who bought or otherwise "
  "acquired it, not someone who also inherited it or got it as a gift (section 73(2)(a)). Their holding period counts as "
  "yours (section 2(101)(c), the old 2(42A)). If they got it before 1 April 2001 you can use its value on that date "
  "(section 90(9)(b), the old 55(2)(b)), capped at the stamp duty value for land or a building; if their cost can't be "
  "found, the value on the day they got it is used (section 90(11)).",
  br=["inherited-property"], tl=["inherited-gifted-asset-cost-finder", "property-capital-gains-calculator", "gift-tax-calculator"],
  alt=["cost of inherited property", "inherited property cost of acquisition", "previous owner cost", "gifted property cost",
       "holding period inherited property", "cost of gifted shares", "inherited gold cost", "fair market value 1 april 2001 inherited",
       "huf partition property cost", "grandfather property cost"],
  kw="inherited gifted will inheritance previous owner cost acquisition holding period 49(1) 73 2001 fair market value huf partition trust",
  s=["itd"], ck="2026-12-26")
# ---- END round-65 inherited-gifted-asset-cost-finder
# ---- BEGIN round-65 overseas-property-sale-calculator (sections 5(1), 5(2), 82, 85, 86, 159, 160 and 197 of the 2025 Act; old 5, 54, 54EC, 54F, 90, 91, 112; rules 76 and 206 of the Rules, 2026)
Q("overseas-property-sale", "nri", "I sold a house abroad after coming back to India. Is it taxed here, and do I get credit for the foreign tax?",
  "If you were resident and ordinarily resident in the year of the sale, yes: India taxes the gain in rupees, long-term after "
  "24 months, at 12.5%, or 20% with indexation if you acquired it before 23 July 2024 (section 197, old 112). Credit for the "
  "tax paid abroad is the lower of that tax and the Indian tax on the gain (rule 76(7)(a) of the Income-tax Rules, 2026), "
  "claimed with Form 44, which replaces Form 67 from tax year 2026-27 (rule 76(10)(a)). A new house counts for section 82 "
  "(old 54) only if it is in India. In an RNOR year, a gain that arises abroad is not taxed in India unless the money is "
  "received in India (section 5(1)(c)); the same holds in a non-resident year (section 5(2)).",
  br=["dtaa-relief-and-foreign-tax-credit", "rnor-status-on-return", "section-54-new-house"],
  tl=["overseas-property-sale-calculator", "foreign-tax-credit-calculator", "rnor-calculator"],
  alt=["sold flat abroad tax in india", "foreign property sale capital gains india", "house abroad sale returning nri",
       "rnor sold property abroad", "uk flat sale indian tax", "us house sale tax india credit", "section 54 house abroad",
       "form 44 property sale abroad", "videsh mein ghar becha tax"],
  kw="overseas foreign property house flat abroad capital gain rnor returning resident foreign tax credit form 44 form 67 dtaa 159 160 82 54",
  s=["itd"], ck="2026-12-26")
# ---- END round-65 overseas-property-sale-calculator
# ---- BEGIN round-65 unsold-property-rent-value-calculator (section 21(5), old 23(5), as the Finance Act, 2026 section 37 amended it)
Q("unsold-flats-notional-rent", "biz", "Is a builder taxed on notional rent for unsold flats?",
  "Not at first. A flat, shop or office held as stock-in-trade and not let at any time in the tax year has nil annual "
  "value up to two years from the end of the financial year in which the completion certificate is obtained (section "
  "21(5), old 23(5); the Finance Act, 2026 changed “nil for” to “nil up to”). Read as under the old section, that is the "
  "certificate year and the next two. After that, each unsold, unlet unit is taxed under house property on the rent it "
  "could fetch, less municipal tax paid and 30%. A unit let even for part of a year loses the nil value for that year.",
  tl=["unsold-property-rent-value-calculator", "rental-income-tax-calculator"],
  alt=["unsold flats notional rent", "builder unsold inventory tax", "section 23(5) unsold flats", "unsold stock annual value nil",
       "notional rent on unsold flats two years", "builder deemed let out unsold", "unsold flat par tax"],
  kw="unsold flats builder developer stock-in-trade inventory notional rent annual value nil two years completion certificate 23(5) 21(5)",
  s=["itd"], ck="2026-12-26")
# ---- END round-65 unsold-property-rent-value-calculator
# ---- BEGIN round-65 preliminary-expenses-writeoff-calculator (section 44, old 35D; section 52(1) Table Sl. Nos. 1 and 2, old 35DD and 35DDA)
Q("preliminary-expenses-writeoff", "biz", "How are preliminary expenses, VRS payments and merger costs written off?",
  "The costs of setting up or extending a business (feasibility and project reports, surveys, engineering services, "
  "legal drafting and, for a company, its formation and public issue costs) are deducted a fifth a year for five tax "
  "years, within 5% of the project cost or, for an Indian company, of its capital employed (section 44, old 35D). "
  "Voluntary retirement payments and an Indian company's amalgamation or demerger costs are deducted in five equal "
  "instalments, with no cap (section 52, old 35DDA and 35DD). Both regimes. The calculator shows the yearly table.",
  br=["preliminary-expenses-over-five-years"], tl=["preliminary-expenses-writeoff-calculator", "business-expense-calculator"],
  alt=["preliminary expenses", "35d", "35dd", "35dda", "pre-operative expenses", "vrs expenses deduction employer",
       "amalgamation expenses", "demerger expenses", "project report expenses deduction", "one fifth five years",
       "preliminary expenses kaise claim kare"],
  kw="preliminary expenses 35d 35dd 35dda section 44 52 amortisation one fifth five years vrs amalgamation demerger project cost capital employed",
  s=["itd"], ck="2026-12-26")
# ---- END round-65 preliminary-expenses-writeoff-calculator
# ---- BEGIN round-65 damaged-property-insurance-gain-calculator (section 67(2) to (4) of the 2025 Act, old 45(1A))
Q("insurance-claim-capital-gain", "invest", "Is the insurance money for a house or asset destroyed in a fire or flood taxed?",
  "It can be. Under section 67(2) of the Income-tax Act, 2025 (old 45(1A)), money or assets received from an insurer for "
  "damage to or destruction of a capital asset by a flood, cyclone, earthquake or other natural calamity, a riot or civil "
  "disturbance, an accidental fire or explosion, or enemy action are a capital gain, taxed in the tax year the money is "
  "received. The money is the sale price, less the cost and improvements. Theft, road accidents and money from someone "
  "other than an insurer are outside it. Your own car, furniture or phone are personal effects, not capital assets, so a "
  "claim on them is not a capital gain; jewellery and art are capital assets.",
  br=["long-term-holding-periods"], tl=["damaged-property-insurance-gain-calculator", "personal-asset-sale-checker"],
  alt=["insurance claim capital gain", "fire insurance claim taxable", "flood insurance money tax", "section 45(1a)",
       "insurance money for destroyed house tax", "is insurance claim income", "earthquake damage insurance tax",
       "riot damage insurance claim tax", "insurance compensation destroyed asset capital gains"],
  kw="insurance claim insurer damage destruction destroyed fire flood cyclone earthquake riot explosion enemy capital gain 67(2) 45(1a) received",
  s=["itd"], ck="2026-12-26")
# ---- END round-65 damaged-property-insurance-gain-calculator
# ---- BEGIN round-65 partner-exit-capital-gain-calculator (firm's gain on reconstitution: section 67(10), old 45(4); section 8, old 9B)
Q("partner-exit-firm-gain", "biz", "A partner is retiring and our firm is paying him more than his capital. Is the firm taxed?",
  "It can be. Under section 67(10) of the Income-tax Act, 2025 (the old 45(4)), when a partner or member gets money or a "
  "capital asset from a firm, LLP, AOP or BOI in connection with its reconstitution (a partner leaving, a new one joining "
  "while others stay, or a change in shares), the firm has a capital gain of A = B + C - D: the money, plus the fair market "
  "value of any asset, less the partner's capital balance. Increases in the capital account from revaluing assets or from "
  "self-generated goodwill are left out of the balance. A negative figure is taken as zero. An asset handed over is also "
  "treated as sold by the firm at its fair market value under section 8 (the old 9B), worked out separately. Rule 50 of the "
  "Income-tax Rules, 2026 lets part of the gain be attributed to revalued assets the firm keeps, for a deduction when it sells them.",
  tl=["partner-exit-capital-gain-calculator", "partner-remuneration-calculator", "business-asset-sale-calculator"],
  alt=["partner retirement capital gain firm", "section 45(4) retiring partner", "section 9B firm", "reconstitution of firm tax",
       "goodwill paid to retiring partner tax", "llp partner exit tax", "67(10) firm capital gain", "partner leaves firm pays more than capital"],
  kw="partner retire retirement exit reconstitution firm llp capital account revaluation goodwill 45(4) 9B 67(10) section 8 capital gain",
  s=["itd"], ck="2026-12-26")
# ---- END round-65 partner-exit-capital-gain-calculator
# ---- BEGIN round-65 trust-income-application-calculator (sections 334 to 343 of the 2025 Act, old 11 to 13; rules 184, 185)
Q("trust-85-percent-application", "biz", "How much of its income must a charitable trust spend to stay tax-free?",
  "At least 85% of its regular income for the year must be applied to its charitable or religious objects in India, or set "
  "apart for later use (section 336 of the Income-tax Act, 2025, the old section 11). If less is applied or set apart, the "
  "gap up to 85% is taxable regular income. Money set apart needs Form No. 109 by the return due date and must be used within "
  "the stated period of not more than five years (section 342); a shortfall can be treated as deemed application with Form "
  "No. 108, to be spent later (section 341(5)). Up to 15% left over is deemed accumulated income (section 343). The Finance "
  "Act, 2026 did not change these sections.",
  tl=["trust-income-application-calculator", "donation-deduction-calculator", "books-of-account-checker"],
  alt=["85% application trust", "charitable trust income application", "section 11 accumulation", "form 10 accumulation",
       "form 109 accumulation", "deemed application form 108", "ngo 15% accumulation", "trust five year accumulation",
       "registered non-profit organisation tax", "section 336 taxable regular income"],
  kw="charitable religious trust ngo society section 8 85% application accumulation 15% five years form 109 108 section 11 336 342 343 regular income",
  s=["itd"], ck="2026-12-26")
# ---- END round-65 trust-income-application-calculator
# ---- BEGIN round-65 leaving-india-tax-clearance-checker (section 420, old 230; rules 227 to 229, Forms No. 154 to 159)
Q("leaving-india-tax-clearance", "nri", "Do I need a tax clearance certificate to leave India?",
  "Usually not, as we read section 420 of the Income-tax Act, 2025 (old 230). A person not domiciled in India who came "
  "for business, profession or employment and has Indian income leaves on an undertaking from the employer or payer "
  "(Form No. 154) and gets a no-objection certificate (Form No. 155). A tourist or other visitor is outside it. A "
  "person domiciled in India furnishes PAN, purpose and length of stay (Form No. 156, or Form No. 157 with no PAN or "
  "no taxable income), and needs a tax clearance certificate (Form No. 159, applied for in Form No. 158) only if an "
  "income-tax authority requires one with recorded reasons and a Chief Commissioner's approval. Notified exceptions "
  "are not checked.",
  tl=["leaving-india-tax-clearance-checker", "residential-status-calculator"],
  alt=["tax clearance certificate", "tcc for leaving india", "section 230 income tax", "noc to leave india income tax",
       "expat leaving india tax", "moving abroad tax clearance", "employer undertaking leaving india", "leaving india tax rules",
       "india chhodne se pehle tax clearance"],
  kw="tax clearance certificate leaving india section 420 230 domiciled undertaking no objection certificate form 154 155 156 157 158 159 emigrate",
  s=["itd"], ck="2026-12-26")
# ---- END round-65 leaving-india-tax-clearance-checker
# ---- BEGIN round-65 company-loss-shareholding-checker (section 119, old 78 and 79; not changed by the Finance Act, 2026)
Q("company-loss-shareholding", "biz", "Our private company's shares are being sold. Will its old losses lapse?",
  "They can. Under section 119(3) of the Income-tax Act, 2025 (the old section 79), where the shareholding of a company in "
  "which the public are not substantially interested changes during a tax year, a loss of an earlier year can be set off "
  "only if, on the last day of the tax year, shares carrying at least 51% of the voting power are beneficially held by the "
  "people who held at least 51% on the last day of the year the loss was made. An eligible start-up under section 140 keeps "
  "a loss of its first ten years if every voting shareholder of the loss year still holds those shares. A change due to a "
  "shareholder's death, a gift to a relative or an approved insolvency resolution plan is outside the test (section 119(4)). "
  "For a firm or LLP, section 119(1) takes away a retired or deceased partner's share of the loss, beyond his share of the "
  "year's profit.",
  tl=["company-loss-shareholding-checker", "loss-carry-forward-register", "startup-tax-holiday-planner"],
  alt=["section 79 change in shareholding", "51% voting power loss carry forward", "company loss lapse on share transfer",
       "funding round losses carry forward", "startup loss carry forward shareholding change", "section 119 loss",
       "partner retirement firm loss", "section 78 change in constitution loss", "acquired company losses set off",
       "do losses survive change of control"],
  kw="loss carry forward company shareholding change 51% voting power section 79 119 startup partner retired deceased firm llp constitution succession",
  s=["itd"], ck="2026-12-26")
# ---- END round-65 company-loss-shareholding-checker
# ---- BEGIN round-65 tenancy-surrender-compensation-calculator (tenancy rights: section 90(3), old 55(2)(a); transfer 2(109), old 2(47))
Q("tenancy-surrender-tax", "invest", "My landlord is paying me to give up my rented flat or shop (pagdi). Is the money taxed?",
  "Yes, as a capital gain. Giving up a tenancy is a transfer: section 2(109) of the Income-tax Act, 2025 (old 2(47)) counts "
  "the relinquishment of an asset and the extinguishment of any rights in it. The cost you can deduct is fixed by section "
  "90(3) (old 55(2)(a)): the purchase price if you bought the tenancy, the previous tenant's price if you inherited it or got "
  "it as a gift and they bought it, and nil in any other case. Held more than 24 months, the gain is long-term, with no "
  "indexation; otherwise it is taxed at your slab rates.",
  br=["long-term-holding-periods", "section-54f-house-from-any-asset"],
  tl=["tenancy-surrender-compensation-calculator", "capital-gains-exemption-calculator"],
  alt=["pagdi tax", "tenancy rights capital gain", "compensation for vacating rented flat taxable", "surrender of tenancy tax",
       "pagdi flat sale tax", "tenant compensation redevelopment tax", "cost of tenancy rights nil", "section 55(2)(a) tenancy"],
  kw="tenancy tenant pagdi pagri surrender vacate relinquishment landlord developer redevelopment compensation 90(3) 55(2)(a) capital gain",
  s=["itd"], ck="2026-12-26")
# ---- END round-65 tenancy-surrender-compensation-calculator
# ---- BEGIN round-65 huf-partition-checker (section 315, old 171; 70(1)(a), 73(1), 92(3)(g))
Q("huf-partition", "family", "Is an HUF partition taxed, and when does income-tax recognise it?",
  "Sharing out an HUF's capital assets on a total or partial partition is not a transfer (section 70(1)(a) of the "
  "Income-tax Act, 2025, old 47(i)), and what a member receives is not a taxable gift (section 92(3)(g)). Each member "
  "carries over the previous owner's cost and holding period (section 73(1), Table item 1). But a family assessed as an "
  "HUF stays one until the Assessing Officer records a finding of partition (section 315, old 171); dividing only the "
  "income, or a mere severance of status, is not a partition, and a partial partition after 31 December 1978 is not "
  "recognised. Members stay jointly and severally liable for the family's tax up to the partition.",
  tl=["huf-partition-checker", "inherited-gifted-asset-cost-finder"],
  alt=["huf partition tax", "partition of huf income tax", "partial partition huf", "section 171 income tax",
       "huf dissolution tax", "ancestral property partition tax", "severance of status huf", "huf ka batwara tax"],
  kw="huf partition section 315 171 partial partition 1978 severance of status physical division 70(1)(a) 47(i) joint and several liability karta members cost previous owner",
  s=["itd"], ck="2026-12-26")
# ---- END round-65 huf-partition-checker
# ---- BEGIN round-65 company-liquidation-shareholder-calculator (shareholder on a company's winding up: section 68, old 46(2); section 2(40)(c), old 2(22)(c))
Q("company-liquidation-shareholder", "invest", "A company I hold shares in is being wound up and the liquidator paid me. How is it taxed?",
  "In two parts. Under section 2(40)(c) of the Income-tax Act, 2025 (the old 2(22)(c)), the part of what you get that comes "
  "from the company's accumulated profits up to the date of liquidation is a dividend, taxed at your slab rates as income "
  "from other sources. Under section 68(2) (the old 46(2)), the money plus the market value of any assets you get, less that "
  "dividend part, is the sale price of your shares: less their cost, it is a capital gain or loss. Time after the company goes "
  "into liquidation does not count towards the holding period. A capital loss can't be set off against "
  "the dividend or your salary, but it can be carried forward. The liquidator can tell you the dividend part.",
  tl=["company-liquidation-shareholder-calculator", "dividend-tax-calculator", "loss-carry-forward-register"],
  alt=["company liquidation shareholder tax", "winding up of company tax on shareholder", "section 46(2) liquidation",
       "2(22)(c) dividend liquidation", "liquidator distribution taxable", "company closed got money for shares",
       "voluntary liquidation shareholder capital gain", "section 68 liquidation capital gain"],
  kw="liquidation liquidator winding up wound up company closure shareholder distribution accumulated profits dividend 46(2) 2(22)(c) 2(40)(c) section 68 capital gain",
  s=["itd"], ck="2026-12-26")
# ---- END round-65 company-liquidation-shareholder-calculator
# ---- BEGIN round-65 reverse-mortgage-calculator (section 70(1)(zh) and section 11, Schedule III Sl. No. 35 of the 2025 Act, old 47(xvi) and 10(43))
Q("reverse-mortgage-payout", "invest", "How much monthly income can I get from a reverse mortgage on my house?",
  "It depends on your lender’s terms: the share of the home’s value it lends, the interest rate and the years the payments run. "
  "Those are not in the Income-tax Act or Rules, so take them from the lender’s offer. With them, the reverse mortgage calculator "
  "works out the payment each month, quarter or year, how the loan grows with interest, and the equity left in the house. The "
  "payouts are a loan, not income: Schedule III, Table Sl. No. 35 of the Income-tax Act, 2025 (old 10(43)) keeps them out of "
  "total income, and mortgaging the house is not a transfer (section 70(1)(zh), old 47(xvi)), both for a reverse mortgage under "
  "the scheme notified by the Central Government.",
  br=["reverse-mortgage"], tl=["reverse-mortgage-calculator", "senior-citizen-tax-calculator"],
  alt=["reverse mortgage calculator", "reverse mortgage monthly payment", "how much reverse mortgage will i get",
       "reverse mortgage loan amount", "income from house without selling", "reverse mortgage emi",
       "reverse mortgage equity left", "monthly income from my home"],
  kw="reverse mortgage payout monthly quarterly lump sum loan balance equity house home senior lender interest tenure 70(1)(zh) 47(xvi) 10(43)",
  s=["itd"], ck="2026-12-26")
# ---- END round-65 reverse-mortgage-calculator
# ---- BEGIN round-66 payslip-xray (section 392(1) and (5) of the 2025 Act, old 192; rule 205, Form 124)
Q("payslip-tds-march-shock", "salary", "Will my TDS jump in March? Is my employer deducting the right tax from my payslip?",
  "Your employer must deduct TDS at the average rate on your estimated salary for the year (section 392(1) of the "
  "Income-tax Act, 2025, old 192) and may raise or lower it in the months left to fix a shortfall or excess (section "
  "392(5)(c)). So a bonus, a late regime choice, or proofs not given (Form 124, rule 205) can make TDS jump in February "
  "or March. Project one payslip to the full year to see the tax, the TDS still to come, and whether HRA or the regime "
  "look wrong, then send payroll a polite email.",
  tl=["payslip-xray", "tds-rest-of-year-calculator", "salary-tds-other-credits-form-122"],
  alt=["march tds shock", "tds jump in march", "tds deducted wrong salary", "hra not considered in tds",
       "employer deducting more tax", "payslip tax check full year", "email to hr about tds", "regime wrong in payroll"],
  kw="payslip tds march shock projection hra regime mismatch proofs form 124 12bb 392 192 payroll email hr",
  s=["itd"], ck="2026-12-26")
# ---- END round-66 payslip-xray
# ---- BEGIN round-66 ctc-offer-optimiser (section 124(1)-(2), old 80CCD(2); rule 15; Schedule III Sl. No. 8 and 11)
Q("ctc-offer-structure", "salary", "I got a job offer. How should I ask HR to structure my CTC to save tax?",
  "Keep the CTC the same and ask for parts the law treats kindly, taken out of the special allowance: employer NPS (up "
  "to 14% of basic in the new regime, 10% in the old for private employers, section 124 of the Income-tax Act, 2025, "
  "old 80CCD(2)); a meal card and phone or internet reimbursement (rule 15 of the Income-tax Rules, 2026; this site "
  "reads them as tax-free in both regimes); and, in the old regime only, LTA (Schedule III Sl. No. 8) and HRA if you pay "
  "rent (Sl. No. 11). Employer NPS lowers tax but the money goes to NPS, not your bank. Whether HR agrees is company policy.",
  br=["restructure-your-ctc"], tl=["ctc-offer-optimiser", "salary-structure-optimiser", "employer-nps-calculator"],
  alt=["ctc structure for new job", "how to negotiate salary structure", "tax efficient ctc", "offer letter salary breakup tax",
       "ask hr for nps meal card", "best salary structure to save tax", "email to hr salary restructure"],
  kw="ctc offer structure negotiate hr employer nps 124 80ccd(2) meal card phone internet lta hra special allowance email",
  s=["itd"], ck="2026-12-26")
# ---- END round-66 ctc-offer-optimiser

# ---- BEGIN round-66 parents-tax-concierge (sections 126, 153, 263(8)(b), 393(6), 402(39), 403(3) of the 2025 Act; old 80D, 80TTB, 139, 197A, 194P, 207; rules 208, 211)
Q("parents-tax-concierge", "family", "I handle my parents' taxes. How do I check each parent's tax, Form 15H and deductions?",
  "The parents’ tax concierge takes one or two parents: age, pension, deposit interest, other income, health premium and "
  "medical bills. For each it shows the tax in both regimes, whether they can give the bank Form 121 (it replaced Form 15H; "
  "section 393(6), old 197A, and rule 211) because their tax for the year is nil, the senior deductions (section 153, old "
  "80TTB, and section 126, old 80D), and whether the no-return rule at 75 fits (section 402(39), old 194P). It also shows "
  "what you can claim for the premiums and bills you pay for them, and gives a yearly checklist with a calendar file. "
  "Details stay in your browser.",
  br=["form-15g-15h", "parents-health-insurance-80d", "no-return-at-75-with-pension-and-interest"],
  tl=["parents-tax-concierge", "senior-75-no-return-check", "senior-citizen-tax-calculator"],
  alt=["parents tax", "managing parents taxes", "form 15h for parents", "my parents income tax", "tax for my retired parents",
       "parents tax checklist", "parents tax reminder", "form 121 for my mother", "senior citizen parents tax planning"],
  kw="parents mother father mum dad senior pension interest form 15h form 121 form 125 80d 80ttb 75 no return checklist reminder",
  s=["itd"], ck="2026-12-26")
# ---- END round-66 parents-tax-concierge
# ---- BEGIN round-66 couple-tax-split-optimiser (sections 22(2), 24, 99(1)(a)(ii), 123, 126 of the 2025 Act; old 24(b), 26, 64(1)(iv), 80C, 80D; rule 279, HRA)
Q("couple-tax-split-optimiser", "family", "How should my spouse and I split the joint home loan, rent and investments to pay less tax?",
  "The couple tax split optimiser tries every split, in steps of 10%, of a joint home loan (interest under section 22, old "
  "24(b), and principal under section 123, old 80C), rent paid to parents (HRA), the family health premium (section 126, "
  "old 80D) and the 80C investments still to make, with each of you in your own regime. It shows the split with the lowest "
  "household tax. Income from money one spouse gives the other is taxed in the giver’s hands (section 99, old 64), and "
  "co-owners are taxed on their own share (section 24, old 26), so the deed, the loan and who actually pays must match the "
  "split you claim.",
  br=["joint-home-loan", "avoid-clubbing-with-your-spouse", "pay-rent-to-your-parents"],
  tl=["couple-tax-split-optimiser", "couple-tax-planner", "whose-income-is-it-clubbing-checker"],
  alt=["joint home loan split husband wife", "who should claim home loan interest", "husband wife tax planning",
       "split home loan between spouses", "couple tax saving", "dual income tax split", "joint home loan ownership share tax"],
  kw="couple spouse husband wife joint home loan co-owner share split rent parents hra premium 80c 80d clubbing household",
  s=["itd"], ck="2026-12-26")
# ---- END round-66 couple-tax-split-optimiser
# ---- BEGIN round-67 after-filing-second-look (no section cited; links the revised return checker and return routes)
Q("agent-filed-return-check", "filing", "An agent filed my return. How do I check it for fake deductions or a wrong refund account?",
  "Log in to the e-filing portal yourself and open the filed return. Compare each deduction with what you really paid, "
  "check that the refund bank account, mobile number and email are yours, that every income you had is shown, and that "
  "the refund is not more than the tax you paid. A false claim is yours to answer for even if someone else filed it, so "
  "fix it with a revised return while the year is open, and ask the filer for the proofs.",
  tl=["after-filing-second-look", "revised-return-checker"],
  alt=["ca filed my return wrong", "agent claimed fake deductions", "refund went to agent account", "check return filed by agent",
       "itr filed by someone else", "bogus deduction in my itr", "wrong bank account in itr", "agent ne galat return bhara"],
  kw="agent preparer filed return check fake bogus deduction refund account mobile email income left out revised",
  s=["itd"], ck="2026-12-26")
# ---- END round-67 after-filing-second-look
# ---- BEGIN round-67 missing-tds-chaser (sections 390(5) and 401 of the 2025 Act, old 199 and 205; rules 203, 215)
Q("tds-cut-not-in-26as", "filing", "TDS was deducted but it is not showing in my Form 26AS. What should I do?",
  "Credit is given on what the deductor reports (rule 203 of the Income-tax Rules, 2026), so ask the deductor to pay "
  "the tax and file or correct its TDS statement under your correct PAN, and to give you the certificate (Form No. 130 "
  "for salary, 131 for most other TDS; Form 16 and 16A for 2025-26 and earlier). Tax deducted and paid is paid on your behalf (section 390(5), old 199), and "
  "section 401 (old 205) bars a demand on you for tax deducted from your income. Keep proof, follow up, and raise a "
  "grievance on the portal if nothing changes.",
  tl=["missing-tds-chaser", "tds-reconciliation", "ais-matcher"],
  alt=["tds not reflecting in 26as", "tds deducted but not deposited", "employer not depositing tds", "tds missing in ais",
       "form 16 tds not in 26as", "letter to deductor for tds", "tenant deducted tds not showing", "tds kata par 26as me nahi"],
  kw="tds missing not reflecting 26as ais deducted not deposited deductor letter pan wrong section 401 205 390 199 certificate form 130 131",
  s=["itd"], ck="2026-12-26")
# ---- END round-67 missing-tds-chaser
# ---- BEGIN round-71 unlisted-share-fmv-calculator (section 92(2)(m) of the 2025 Act, old 56(2)(x); rule 57 of the Rules, 2026, old rule 11UA)
Q("unlisted-shares-below-value", "invest", "I got unlisted shares free or below their value. Is the gap taxed?",
  "Yes, if they came from someone who is not a relative and the gap between their fair market value and what you paid, "
  "with other such property that year, is more than ₹50,000: then the whole gap is income from other sources "
  "(section 92(2)(m) of the Income-tax Act, 2025, old 56(2)(x)). For unquoted equity shares the value comes from the "
  "company's balance sheet by the formula in rule 57 of the Income-tax Rules, 2026: (A + B + C + D − L) × PV ÷ PE. "
  "Gifts from relatives, on your marriage or by will are not taxed this way.",
  br=["gifts-from-relatives"], tl=["unlisted-share-fmv-calculator", "gift-tax-calculator"],
  alt=["fair market value of unlisted shares", "rule 11ua valuation", "shares received below fair value", "gift of unlisted shares tax",
       "book value per share for 56(2)(x)", "unquoted shares fmv formula"],
  kw="unlisted unquoted shares fair market value fmv rule 57 11ua 56(2)(x) 92(2)(m) gift below value balance sheet book value",
  s=["itd"], ck="2026-12-27")
# ---- END round-71 unlisted-share-fmv-calculator
# ---- BEGIN round-79 unquoted-share-sale-value-floor, securities-capital-to-firm-or-llp (sections 79 and 67(9) of the 2025 Act)
Q("private-shares-sold-cheap", "invest", "I am selling private company shares below their value to family or a partner. Who pays tax?",
  "You are taxed as if you got the fair market value, even if the buyer is a relative (section 79 of the Income-tax Act, 2025, "
  "old 50CA). The buyer is also taxed on the gap if the year’s gaps are more than ₹50,000, unless the buyer is a relative "
  "(section 92(2)(m), old 56(2)(x)). A business partner is not a relative.",
  br=["gifts-from-relatives"], tl=["unquoted-share-sale-value-floor", "unlisted-share-fmv-calculator"],
  alt=["selling private company shares below value", "section 50ca unquoted shares", "sell unlisted shares to brother at low price",
       "transfer private limited shares to partner below fair value"],
  kw="selling sell private limited company unquoted shares below value cheap family partner seller 50ca 79 deemed", s=["itd"], ck="2026-12-27")
Q("asset-into-firm-capital", "biz", "I am bringing my property or shares into a firm as capital. Is it taxed?",
  "Yes, if there is a gain. It counts as a transfer in that year, and the value recorded in the firm’s books is taken as your price "
  "(section 67(9) of the Income-tax Act, 2025, old 45(3)). You pay the tax in your own return, though you get no money.",
  br=[], tl=["securities-capital-to-firm-or-llp", "partner-exit-capital-gain-calculator"],
  alt=["capital contribution of property to firm", "bringing land into partnership as capital", "transfer shares to llp as capital",
       "section 45(3) capital contribution"],
  kw="bring bringing property land shares into firm llp partnership capital contribution introduced 45(3) 67(9)", s=["itd"], ck="2026-12-27")
# ---- END round-79 unquoted-share-sale-value-floor, securities-capital-to-firm-or-llp
# ---- BEGIN round-73 vrs-exemption-calculator, retrenchment-compensation-calculator (section 19(1) Table Sl. No. 10 to 12 of the 2025 Act, old 10(10B) and 10(10C); section 157(2))
Q("vrs-exempt-part-figure", "salary", "How much of my VRS or retrenchment compensation is taxable?",
  "Voluntary retirement compensation is tax-free up to ₹5 lakh, once in a lifetime, if the employer and the scheme qualify "
  "(section 19(1) Table Sl. No. 12 of the Income-tax Act, 2025, old 10(10C)); claiming it rules out relief under section 157 "
  "(old 89) on that payment. Retrenchment compensation is tax-free up to the least of what you got, 15 days' average pay for "
  "each year of service and the notified limit (Sl. No. 10, old 10(10B)), but only for a “workman” under labour law, which leaves out most managers. The rest is taxed as salary, in both regimes. "
  "The calculators work out both parts and the tax.",
  br=["voluntary-retirement-compensation", "retrenchment-compensation"],
  tl=["vrs-exemption-calculator", "retrenchment-compensation-calculator"],
  alt=["vrs exemption calculator", "taxable part of vrs", "retrenchment compensation calculator", "10(10c) calculation",
       "10(10b) exemption calculation", "layoff compensation exempt part", "voluntary separation scheme tax"],
  kw="vrs voluntary retirement separation retrenchment layoff closure compensation 10(10b) 10(10c) 25f exempt taxable",
  s=["itd"], ck="2026-12-27")
# ---- END round-73 vrs-exemption-calculator, retrenchment-compensation-calculator
# ---- BEGIN round-78 resident-tax-residency-certificate-prep, nri-exempt-securities-checker (rule 75 of the Rules, 2026; sections 70(1)(p) to (s) and 72(7) of the 2025 Act, old 47 and 48)
Q("indian-tax-residency-certificate", "nri", "A foreign bank asks me for an Indian tax residency certificate. How do I get one?",
  "If you are resident in India, you apply to your Assessing Officer in Form 42 (long known as Form 10FA). Once satisfied, the "
  "officer issues the certificate in Form 43 (rule 75 of the Income-tax Rules, 2026). Ask for every Indian tax year the bank's "
  "period touches: a calendar year abroad touches two. The prep page works out the years and lists what to gather.",
  tl=["resident-tax-residency-certificate-prep", "residential-status-calculator"],
  alt=["indian tax residency certificate", "form 42 tax residency", "form 10fa", "form 10fb", "certificate of residence for resident indian",
       "foreign bank wants proof of indian tax residence", "form 43 certificate of residence"],
  kw="indian tax residency certificate resident form 42 43 10fa 10fb foreign bank broker proof", s=["itd"], ck="2026-12-27")
Q("nri-ifsc-offshore-exempt-sale", "nri", "Is my IFSC or offshore bond sale taxable in India?",
  "Often not, if you are a non-resident. Section 70(1) of the Income-tax Act, 2025 (old section 47) leaves out sales outside India to "
  "another non-resident of foreign-currency bonds, depository receipts, rupee bonds issued abroad and, through a settlement "
  "intermediary, government securities. It also leaves out listed kinds of security sold on an IFSC exchange for foreign "
  "currency. When a rupee bond is redeemed, a gain from a stronger rupee is ignored (section 72(7)).",
  tl=["nri-exempt-securities-checker", "nri-share-gain-currency-calculator"],
  alt=["gift city capital gains nri", "ifsc exchange sale exempt", "masala bond capital gains", "gdr sale outside india tax",
       "offshore bond sale tax india", "rupee denominated bond redemption gain", "47(viiab)"],
  kw="ifsc gift city offshore bond gdr masala rupee denominated derivative non-resident exempt transfer 70 72", s=["itd"], ck="2026-12-27")
# ---- END round-78 resident-tax-residency-certificate-prep, nri-exempt-securities-checker
# ---- BEGIN round-78 mutual-fund-merger-cost-calculator, convertible-to-shares-cost-calculator (sections 70(1)(z), (zb), (zj), (zk), 73(1) Table Sl. No. 3, 8, 9, 10 and 2(101) of the 2025 Act; old 47(x), (xb), (xviii), (xix), 49(2A), (2AD), (2AE), (2AF))
Q("mutual-fund-merger-cost", "invest", "My mutual fund scheme was merged into another. Is it taxed, and what is my cost?",
  "Usually not taxed. Section 70(1)(zj) of the Income-tax Act, 2025 (old 47(xviii)) leaves out a merger of two equity-oriented schemes, or of two "
  "schemes that are both not equity-oriented; section 70(1)(zk) (old 47(xix)) leaves out a merger of plans within one scheme. The new units keep what "
  "you paid for the old ones (section 73(1), Table Sl. No. 8 and 10), and the time you held the old units counts. An equity scheme merged with one that "
  "is not is taxed. A switch you asked for is a sale. The calculator gives the cost and date of each lot.",
  br=["long-term-holding-periods"], tl=["mutual-fund-merger-cost-calculator", "mutual-fund-tax-calculator"],
  alt=["mutual fund merger tax", "scheme merger capital gains", "cost of units after fund merger", "holding period after scheme merger", "fund house merged my scheme",
       "plan merger mutual fund tax", "mutual fund merge hone par tax"],
  kw="mutual fund scheme plan merger merged consolidation consolidated units swap ratio cost holding period 47(xviii) 70(1)(zj) 49(2ad)",
  s=["itd"], ck="2026-12-27")
Q("debentures-to-shares-cost", "invest", "My debentures or preference shares were converted into equity shares. Is it taxed, and what is my cost?",
  "Not when the shares are of the same company: section 70(1)(z) of the Income-tax Act, 2025 (old 47(x)) covers bonds and debentures, and 70(1)(zb) (old "
  "47(xb)) covers preference shares turned into equity. The new shares cost the part of the old cost they replaced (section 73(1), Table Sl. No. 3 and 9), "
  "not the market price. The time you held the preference shares counts by section 2(101)(c), and for debentures by rule 6(2) of the Income-tax Rules, "
  "2026. Interest due up to the conversion is income of its own. The calculator gives the cost of each share and its long-term date.",
  br=["long-term-holding-periods"], tl=["convertible-to-shares-cost-calculator", "share-capital-gains-calculator"],
  alt=["conversion of debentures into shares tax", "ccd conversion tax", "ccps conversion to equity tax", "cost of converted shares", "holding period of converted shares",
       "convertible bonds into shares capital gains", "debenture share me badle to tax"],
  kw="convertible debenture bond preference share ccd ccps ocd conversion converted equity cost holding period 47(x) 47(xb) 70(1)(z) 49(2a) 8aa",
  s=["itd"], ck="2026-12-27")
# ---- END round-78 mutual-fund-merger-cost-calculator, convertible-to-shares-cost-calculator
# ---- BEGIN round-78 returning-nri-continue-concession (section 217(1) of the 2025 Act, old 115H; Finance Act, 2026 section 60)
Q("nri-rate-after-return", "nri", "I became resident in India. Can the 20% NRI rate continue on my deposits and bonds?",
  "For some assets, if you ask. Section 217(1) (old 115H) lets a former non-resident Indian keep the special rate on income from "
  "company deposits (not private companies), their debentures and central government securities bought with foreign currency. Shares in "
  "an Indian company are left out. You give the Assessing Officer a written declaration along with your return for the first year you are "
  "resident, and it runs until you sell or cash the asset. Compare first: 20% from the first rupee can cost more than your slab rate.",
  br=["nri-special-20-percent-regime"], tl=["returning-nri-continue-concession", "nri-special-regime-compare"],
  alt=["115h declaration", "section 115h", "nri rate after becoming resident", "continue 115e after return to india",
       "section 217 declaration resident"],
  kw="115h 217(1) declaration became resident continue nri concession foreign exchange asset deposits debentures",
  s=["itd"], ck="2026-12-27")
# ---- END round-78 returning-nri-continue-concession
# ---- BEGIN round-78 nri-treaty-paper-pack (section 159(8) of the 2025 Act; rule 75, Forms 41 and 41A)
Q("nri-treaty-papers", "nri", "The bank wants treaty documents before it deducts less TDS. Which papers do I need?",
  "A tax residence certificate from the government of the country you live in, covering the payment date, and Form 41 (it replaced Form "
  "10F) filed on the e-filing portal: section 159(8) and rule 75. Payers often also ask for a letter that you have no fixed place of business in India. "
  "The rule and form are reported to have changed on 4 December 2026, with a new Form 41A for gains on investments made before "
  "April 2017, so go by what the portal shows you.",
  br=["dtaa-relief-and-foreign-tax-credit"], tl=["nri-treaty-paper-pack", "dtaa-benefit-checker"],
  alt=["trc and form 41 checklist", "form 41a", "treaty documents for payer", "no pe declaration", "papers for lower tds nri"],
  kw="treaty documents payer trc residence certificate form 41 41a checklist no pe letter",
  s=["itd"], ck="2026-12-27")
# ---- END round-78 nri-treaty-paper-pack

# ---- BEGIN round-79 gold-egr-conversion-cost, nri-sportsperson-entertainer-tax (sections 70(1)(y), 73(1) and 211 of the 2025 Act)
Q("gold-egr", "invest", "I turned gold into an electronic gold receipt (EGR), or back. Is that taxed?",
  "No. Converting gold into an electronic gold receipt from a vault manager, or the receipt into gold, is not taxed as a sale "
  "(section 70(1)(y) of the Income-tax Act, 2025, old 47(viid)). Your original cost carries over (section 73(1)), and the time you "
  "held it before the switch counts. The gain is taxed when you sell.",
  br=["long-term-holding-periods"], tl=["gold-egr-conversion-cost", "gold-tax-calculator"],
  alt=["electronic gold receipt tax", "egr conversion tax", "convert gold to egr", "convert egr to physical gold"],
  kw="electronic gold receipt egr vault manager convert conversion", s=["itd"], ck="2026-12-27")
Q("foreign-performer", "nri", "How is a foreign artist or athlete taxed on a fee for an event in India?",
  "At a flat 20% of the full fee, plus cess and any surcharge, if they are non-resident and not an Indian citizen (section 211 of the "
  "Income-tax Act, 2025, old 115BBA). No expenses are allowed. The payer deducts it as TDS (section 393(2), old 194E). If that is their only income "
  "in India and the full TDS was deducted, no return is needed. A tax treaty may change this.",
  br=["dtaa-relief-and-foreign-tax-credit"], tl=["nri-sportsperson-entertainer-tax", "dtaa-benefit-checker"],
  alt=["foreign artist tax india", "non resident sportsman tax", "foreign player fee tds", "international singer concert india tax", "115bba"],
  kw="foreign artist athlete sportsman entertainer performer singer player concert match event fee 115bba 194e", s=["itd"], ck="2026-12-27")
# ---- END round-79 gold-egr-conversion-cost, nri-sportsperson-entertainer-tax
# ---- BEGIN round-80 no-pan-higher-tds-rate, foreign-remittance-paperwork-checker (section 397 of the 2025 Act; rule 220)
Q("no-pan-higher-rate", "money", "A vendor or buyer gave me no PAN. What TDS or TCS rate do I use?",
  "The higher one. TDS is at least 20%, or 5% for goods bought and e-commerce sales. TCS is twice the normal rate or 5%, whichever is higher, up to 20% "
  "(section 397(2) of the Income-tax Act, 2025, old 206AA and 206CC). An inoperative PAN counts as no PAN. If the payment is within the TDS limit, "
  "no tax is usually due.",
  br=[], tl=["no-pan-higher-tds-rate", "tds-rate-finder"],
  alt=["vendor has no pan tds rate", "206aa higher tds", "tds without pan 20 percent", "206cc tcs without pan", "payee pan inoperative tds"],
  kw="vendor payee buyer supplier no pan missing inoperative higher rate tds tcs 20% 206aa 206cc 397", s=["itd"], ck="2026-12-27")
Q("pay-foreign-vendor-forms", "biz", "I am paying a foreign vendor or freelancer. Which forms does the bank need?",
  "Usually Form 145 (old 15CA), filed before the money goes. If the payment is taxable in India and the year’s payments pass ₹5 lakh, you also need an "
  "accountant’s Form 146 (old 15CB), or an order from the Assessing Officer. If it is not taxable in India, some payments need no form at all, such as "
  "imports and many payments by individuals (rule 220 of the Income-tax Rules, 2026).",
  br=[], tl=["foreign-remittance-paperwork-checker", "dtaa-benefit-checker"],
  alt=["bank asking 15ca 15cb for foreign payment", "pay foreign freelancer forms", "form 145 part c", "is form 146 needed", "remittance to foreign vendor"],
  kw="foreign vendor freelancer supplier abroad payment remittance bank form 145 146 15ca 15cb part", s=["itd"], ck="2026-12-27")
# ---- END round-80 no-pan-higher-tds-rate, foreign-remittance-paperwork-checker
# ---- BEGIN round-81 lower-or-nil-tds-on-business-receipts, tcs-seller-ledger (sections 394 and 395 of the 2025 Act)
Q("tds-cert-route", "biz", "Can the payer apply for a lower TDS certificate, or only the person paid?",
  "Usually only the person paid, in Form 128 (section 395(1) of the Income-tax Act, 2025, old 197). The payer can apply only for a payment to a "
  "non-resident, in Form 129, when they think just part of it is taxable in India (section 395(2), old 195(2)). Neither helps with tax already deducted.",
  br=["lower-tds-certificate"], tl=["lower-or-nil-tds-on-business-receipts", "lower-tds-certificate-calculator"],
  alt=["form 129 payer application", "195(2) application", "can payer apply for nil tds certificate", "which form for nil tds non resident", "form 128 or form 129"],
  kw="payer payee apply certificate form 128 129 126 non-resident 195(2) 197 395 proportion taxable", s=["itd"], ck="2026-12-27")
Q("tcs-seller", "biz", "I sell scrap, timber or vehicles. How much TCS do I collect, and by when do I pay it?",
  "2% on scrap, liquor, timber, tendu leaves, coal, lignite and iron ore, and 1% on a motor vehicle above ₹10 lakh (section 394 of the Income-tax Act, "
  "2025, old 206C). Deposit it by the 7th of the next month, or 30 April for March, and file Form 143 each quarter. No TCS if a resident buyer gives you Form 127 "
  "because the goods will be used to make something. A small individual seller may not have to collect.",
  br=[], tl=["tcs-seller-ledger", "tcs-calculator"],
  alt=["tcs ledger for sellers", "tcs on scrap sale", "form 127 buyer declaration", "form 27c declaration", "tcs due date for seller", "form 143 tcs return", "tcs on car sale by dealer"],
  kw="tcs seller collect scrap timber liquor coal vehicle dealer form 127 143 133 27c 27eq 206c deposit", s=["itd"], ck="2026-12-27")
# ---- END round-81 lower-or-nil-tds-on-business-receipts, tcs-seller-ledger

# ---- BEGIN round-80 first-time-tds-deductor-setup, tds-credit-year-mismatch-helper (section 397(1) of the 2025 Act; rule 203 of the 2026 Rules)
Q("first-tds-tan", "business", "Do I need a TAN to deduct TDS for the first time?",
  "Usually yes: anyone who deducts tax applies for a TAN in Form 135 (section 397(1) of the Income-tax Act, 2025). Your PAN is enough for some "
  "payments that go through Form 141, such as buying property from a resident (since 1 October 2026, also from a non-resident, if you are a resident individual or HUF), or an individual below the turnover line paying high rent or one large "
  "contractor bill. Enter who you are and what you will pay to see the account, the forms and the dates.",
  br=["lower-tds-certificate"], tl=["first-time-tds-deductor-setup", "tds-deductor-ledger"],
  alt=["do i need a tan", "is tan required to deduct tds", "first time tds deductor", "new business tds setup", "deduct tds without tan", "apply for tan form 135"],
  kw="tan need required first time deductor new business setup form 135 49b pan challan", s=["itd"], ck="2026-12-27")
Q("tds-other-year", "filing", "TDS shows in one year but the income is in another. When do I claim it?",
  "Claim the TDS in the tax year in which the income is taxed, not always the year it was cut. If the income spans several years, the credit is "
  "spread in the same proportion (rule 203(5) and (6) of the Income-tax Rules, 2026). TDS on a cash withdrawal is claimed in the year it was cut. "
  "Enter the dates to see the credit for each year and each owner.",
  br=["check-ais-and-form-26as"], tl=["tds-credit-year-mismatch-helper", "tds-credit-in-other-name-helper"],
  alt=["tds in different year from income", "tds deducted in march income in april", "carry forward tds to next year", "tds on advance which year to claim",
       "tds year mismatch 26as"],
  kw="tds different year mismatch carry forward brought forward next year advance accrual credit", s=["itd"], ck="2026-12-27")
# ---- END round-80 first-time-tds-deductor-setup, tds-credit-year-mismatch-helper

# ---- BEGIN round-80 dispute-resolution-committee-checker, pay-demand-or-stay-planner (sections 379 and 411 of the 2025 Act)
Q("dispute-committee", "filing", "Can the Dispute Resolution Committee settle my small tax dispute?",
  "It may, if the changes in the order add up to ₹10 lakh or less and the income in your return is ₹50 lakh or less (section 379 of "
  "the Income-tax Act, 2025, old 245MA). The order must not come from a search, a survey or information from another country. You "
  "apply with a fee of ₹1,000, in Form 34BC for years up to 2025-26 or Form 119 from tax year 2026-27. Once it accepts your case, the portal says you can’t go back to the appeal.",
  tl=["dispute-resolution-committee-checker", "wrong-order-remedy-chooser"],
  alt=["dispute resolution committee eligibility", "form 119 dispute", "form 34bc", "e-dispute resolution scheme", "alternative to income tax appeal",
       "small taxpayer dispute committee"],
  kw="dispute resolution committee drc edrs form 119 34bc 245ma 379 small dispute alternative appeal", s=["itd"])
Q("demand-stay", "filing", "I can’t pay a tax demand now. Can I get instalments or a stay?",
  "You can ask. For instalments or more time, write to the Assessing Officer before the last date to pay, usually 30 days from the "
  "notice (section 411(5) of the Income-tax Act, 2025, old 220(3)). If you have filed an appeal, the officer may treat you as not in "
  "default on the amount in dispute (section 411(12), old 220(6)). Both are the officer’s choice, and interest can keep running. For a demand of 2025-26 or an earlier year, quote the old sections.",
  tl=["pay-demand-or-stay-planner", "tax-demand-interest-calculator"],
  alt=["stay of demand", "pay tax demand in instalments", "stay petition income tax", "cannot pay income tax demand",
       "demand while appeal is pending", "extension of time to pay tax demand"],
  kw="stay demand instalments emi cannot pay tax demand appeal pending recovery default 411 220(6)", s=["itd"])
# ---- END round-80 dispute-resolution-committee-checker, pay-demand-or-stay-planner

# ---- BEGIN round-80 notice-served-date-and-reply-clock, scrutiny-notice-first-response (sections 268, 270, 501 and 523 of the 2025 Act)
Q("notice-served", "filing", "Does a tax notice sent by e-mail or on the portal count as served?",
  "Yes, electronic service is allowed (section 501 of the Income-tax Act, 2025, old 282). The Act names no exact day, but it likely counts "
  "from the day it was sent or appeared, not the day you opened it. By post, count from delivery. If it went to a wrong address, say so in "
  "writing early, and still reply by the date.",
  tl=["notice-served-date-and-reply-clock", "notice-explainer", "tax-message-scam-checker"],
  alt=["is email notice valid", "notice served date", "did not see the notice on the portal", "notice sent to old address"],
  kw="served service email portal post delivered received reply date clock", s=["itd"], ck="2026-12-27")
Q("scrutiny-first-reply", "filing", "I got a scrutiny notice. How do I reply?",
  "Check that it is on the portal, note the reply date, and gather papers for each point it names. It must be served within three months from the "
  "end of the financial year in which you filed (section 270(9) of the Income-tax Act, 2025, old 143(2)). Reply on the portal, or ask for "
  "more time before the date. If you ignore it, the officer can decide your income without you.",
  tl=["scrutiny-notice-first-response", "notice-explainer", "ca-handoff-pack"],
  alt=["scrutiny notice reply", "reply to scrutiny notice", "documents for scrutiny", "inquiry notice reply draft"],
  kw="scrutiny inquiry notice reply draft documents papers 143(2) 142(1) 270(8) 268(1)", s=["itd"], ck="2026-12-27")
# ---- END round-80 notice-served-date-and-reply-clock, scrutiny-notice-first-response

# ---- BEGIN round-81 survey-at-business-premises-guide, wrongly-borne-tds-refund (sections 253, 254 and 434 of the 2025 Act)
Q("tax-survey", "business", "Tax officers have come to my shop for a survey. What can they do?",
  "Cooperate, and call your chartered accountant or lawyer. In a survey (section 253 of the Income-tax Act, 2025, old 133A) officers may enter a place "
  "of business while it is open, inspect and copy records, check cash and stock, and record statements. They may keep books only after recording "
  "reasons. They can’t take away cash or stock.",
  tl=["survey-at-business-premises-guide", "books-of-account-checker", "tax-message-scam-checker"],
  alt=["income tax survey at shop", "tax officers at my office", "survey rights and duties", "can officers take my stock"],
  kw="survey 133a 253 officers shop office premises visit impound books stock statement oath", s=["itd"], ck="2026-12-27")
Q("tds-own-pocket", "business", "I paid TDS from my own pocket but none was due. Can I get it back?",
  "Perhaps, if a written agreement made you bear the tax and no tax had to be deducted at all. Apply to the Assessing Officer in Form No. 160 within "
  "30 days from the date you deposited it (section 434 of the Income-tax Act, 2025, old 239A). The usual interest to a non-resident is left out.",
  tl=["wrongly-borne-tds-refund", "foreign-remittance-paperwork-checker", "tds-statement-correction-window"],
  alt=["refund of tds borne by payer", "tds paid from own pocket refund", "form 160 refund", "net of tax contract tds refund"],
  kw="refund tds borne payer own pocket 434 239a form 160 29d not required deduct", s=["itd"], ck="2026-12-27")
# ---- END round-81 survey-at-business-premises-guide, wrongly-borne-tds-refund
# ---- BEGIN round-81 reopening-show-cause-reply, tribunal-appeal-readiness (sections 281, 282 and 362 of the 2025 Act)
Q("reopen-show-cause", "filing", "I got a show-cause notice before a past year is reopened. What do I do?",
  "Reply by the date in it, with papers: the officer must weigh your reply before deciding to reopen (section 281 of the Income-tax Act, 2025, old "
  "148A). Check that the information is attached and that it came in time: four years from the end of the tax year, or six where the escaped "
  "income is ₹50 lakh or more (section 282, old 149). Years up to 2025-26 stay under the 1961 Act, with other limits.",
  tl=["reopening-show-cause-reply", "tax-time-limits-checker", "ca-handoff-pack"],
  alt=["reply to 148a notice", "show cause before reassessment", "148a reply draft", "reopening notice reply"],
  kw="show cause reopening reassessment reply draft 148a 281 escaped income information attached", s=["itd"], ck="2026-12-27")
Q("tribunal-ready", "filing", "I lost my first tax appeal. Can I go to the Tribunal (ITAT)?",
  "Yes. An order of the Commissioner (Appeals) can go to the Appellate Tribunal within two months from the end of the month it reached you "
  "(section 362 of the Income-tax Act, 2025, old 253). The appeal fee is ₹500 to ₹10,000. If the department appeals instead, you can file "
  "cross-objections within 30 days of getting notice of it, with no fee.",
  tl=["tribunal-appeal-readiness", "appeal-deadline-and-fee-calculator", "pay-demand-or-stay-planner"],
  alt=["lost first appeal", "cross objection itat", "department appealed to itat", "appeal against cit appeals order"],
  kw="tribunal itat second appeal cross objections form 115 116 36 36a 362 253 lost first appeal", s=["itd"], ck="2026-12-27")
# ---- END round-81 reopening-show-cause-reply, tribunal-appeal-readiness
# ---- BEGIN round-81 authorised-representative-chooser, who-signs-the-return (sections 265 and 515 of the 2025 Act; rule 168)
Q("tax-hearing-representative", "filing", "Can someone else attend my income tax hearing for me?",
  "Usually yes. You can authorise, in writing, a relative, a regular employee, a lawyer, a chartered accountant in practice or a few others "
  "(section 515 of the Income-tax Act, 2025, old 288). You must go yourself if you are called to be examined on oath. Some people are barred, "
  "such as someone convicted of fraud in the last ten years.",
  tl=["authorised-representative-chooser", "scrutiny-notice-first-response", "notice-served-date-and-reply-clock"],
  alt=["who can represent me before income tax officer", "authorisation letter for tax hearing", "authorised representative income tax", "cannot attend tax hearing"],
  kw="authorised representative hearing attend appear lawyer relative authorisation letter 288 515", s=["itd"], ck="2026-12-27")
Q("who-signs-return", "filing", "Who can sign an income tax return if the owner cannot?",
  "For a person, a guardian signs if they are mentally unable, or someone with a valid power of attorney if they cannot sign for another reason. "
  "For a Hindu undivided family it is the karta, for a firm the managing partner, and for a company the managing director, each with a "
  "stand-in named in the law (section 265 of the Income-tax Act, 2025, old 140).",
  tl=["who-signs-the-return", "tax-after-a-death", "which-itr-form"],
  alt=["who can verify the return", "sign tax return for someone abroad", "power of attorney to sign itr", "managing partner cannot sign return"],
  kw="sign verify return karta partner director guardian power of attorney abroad ill 140 265", s=["itd"], ck="2026-12-27")
# ---- END round-81 authorised-representative-chooser, who-signs-the-return
# ---- BEGIN round-81 appeal-additional-evidence-checker, appeal-grounds-organiser (rules 167 and 192 of the Rules, 2026; section 359 of the 2025 Act)
Q("appeal-new-evidence", "filing", "Can I give new evidence in my income tax appeal?",
  "Only in four situations (rule 192 of the Income-tax Rules, 2026, as first notified): the officer wrongly refused the paper, a good reason "
  "stopped you when it was asked for, a good reason stopped you from giving a paper that matters to your appeal, or you got no fair chance. "
  "Say which one applies and attach proof. The Assessing Officer then gets a chance to answer it.",
  tl=["appeal-additional-evidence-checker", "appeal-grounds-organiser"],
  alt=["additional evidence before cit appeals", "rule 46a additional evidence", "new document in tax appeal", "paper not given to assessing officer"],
  kw="additional new fresh evidence appeal rule 46a 192 document not given assessing officer sufficient cause", s=["itd"], ck="2026-12-27")
Q("appeal-grounds", "filing", "How do I write the grounds for a first income tax appeal?",
  "Write one numbered ground for each change you dispute: the amount, why it is wrong, and what you want done. Keep the story in a separate "
  "statement of facts, and number your papers. Put in every point now: a ground you leave out may be allowed later only if leaving it out was "
  "not wilful or unreasonable (section 359 of the Income-tax Act, 2025, old 250).",
  tl=["appeal-grounds-organiser", "appeal-deadline-and-fee-calculator", "appeal-additional-evidence-checker"],
  alt=["grounds of appeal income tax", "statement of facts for appeal", "draft income tax appeal", "documents for income tax appeal"],
  kw="grounds appeal statement of facts draft enclosures cit appeals form 99 form 35 write", s=["itd"], ck="2026-12-27")
# ---- END round-81 appeal-additional-evidence-checker, appeal-grounds-organiser
# ---- BEGIN round-82 transfer-pricing-applicability-checker, safe-harbour-it-services-checker (sections 162 to 172 of the 2025 Act; rules 84 to 91)
Q("tp-applies", "business", "I bill my foreign parent company. Do transfer pricing rules apply to me?",
  "Usually yes. If one of you is non-resident and you are linked in a way the law lists, such as 26% of the votes, you need an accountant’s report in "
  "Form 48 (section 172 of the Income-tax Act, 2025, old 92E). It has no minimum value. The full price records start when the year’s dealings are above "
  "₹1 crore. A late section 172 report costs a fee of ₹50,000 or ₹1,00,000.",
  tl=["transfer-pricing-applicability-checker", "safe-harbour-it-services-checker"],
  alt=["transfer pricing applicability", "form 3ceb required", "form 48 accountant report", "invoice to foreign parent company tax", "associated enterprise test"],
  kw="transfer pricing associated enterprise foreign parent related party form 48 3ceb 92e 172 arm length report", s=["itd"], ck="2026-12-27")
Q("safe-harbour-it", "business", "What margin does the safe harbour need for software or BPO work?",
  "At least 15.5% of cost, for software, back-office and similar work done for your own group abroad at low risk (rule 89 of the Income-tax Rules, 2026, as "
  "first notified). You opt in with Form 49 by the return date, and it runs for five tax years. The accountant’s report and records are still needed.",
  tl=["safe-harbour-it-services-checker", "transfer-pricing-applicability-checker"],
  alt=["safe harbour margin", "safe harbour rules it services", "15.5 percent safe harbour", "form 49 safe harbour", "cost plus margin captive unit"],
  kw="safe harbour margin 15.5 software bpo ites kpo captive group foreign cost plus form 49 3cefa", s=["itd"], ck="2026-12-27")
# ---- END round-82 transfer-pricing-applicability-checker, safe-harbour-it-services-checker
# ---- BEGIN round-82 crypto-platform-reporting-preview, advance-ruling-eligibility-checker (sections 380 to 389 and 509 of the 2025 Act; rules 200 and 243)
Q("crypto-platform-reports", "invest", "What does my crypto exchange report to the tax department?",
  "From 2026, platforms send a yearly statement (Form 167) with totals for each coin: buys, sales, swaps and transfers. It names users who are "
  "tax resident outside India (section 509 of the Income-tax Act, 2025 and rule 243, as first notified). For residents of India, TDS statements "
  "still show sales and swaps. Report every sale and swap in your return, whoever else reports it.",
  tl=["crypto-platform-reporting-preview", "crypto-tds-credit-reconciler", "crypto-tax-calculator"],
  alt=["crypto exchange reporting income tax", "form 167 crypto", "does crypto platform share data with tax department", "crypto self certification tax residence"],
  kw="crypto exchange platform report reporting form 167 509 carf statement wallet transfer self certification", s=["itd"], ck="2026-12-27")
Q("advance-ruling-who", "business", "Who can apply for an income tax advance ruling?",
  "A non-resident can ask about their own transaction, and a resident about the tax of a non-resident they deal with. A resident can ask about their "
  "own tax only in a class the government has notified. The Board rejects questions already pending, about a property’s market value, or on deals "
  "that look designed to avoid tax, with a few exceptions (sections 380 to 384 of the Income-tax Act, 2025, old 245N to 245R).",
  tl=["advance-ruling-eligibility-checker", "residential-status-calculator", "lower-or-nil-tds-on-business-receipts"],
  alt=["board for advance rulings", "advance ruling income tax fee", "form 120 advance ruling", "tax certainty before cross border deal"],
  kw="advance ruling board authority bar aar form 120 34c 245n 245q 380 383 fee cross border transaction certainty", s=["itd"], ck="2026-12-27")
# ---- END round-82 crypto-platform-reporting-preview, advance-ruling-eligibility-checker
# ---- BEGIN round-82 donation-statement-and-certificate-desk, accumulate-unspent-ngo-income (sections 341, 342, 354 and 429 of the 2025 Act)
Q("ngo-donation-statement", "filing", "When must an NGO file its donation statement and give donor certificates?",
  "By 31 May after the year ends, for both the statement (Form 113, old Form 10BD) and the donor certificate (Form 114, old Form 10BE). Being late "
  "costs ₹200 a day, up to the amount of the donations (section 429 of the Income-tax Act, 2025, old 234G). Check the donor list for a wrong PAN, "
  "a missing address or a repeat before you file.",
  tl=["donation-statement-and-certificate-desk", "trust-registration-deadline-checker"],
  alt=["form 10bd due date", "form 113 last date", "late fee for donation statement", "how to give certificates to donors", "form 10be certificate late"],
  kw="ngo trust donation statement certificate donor list form 113 114 10bd 10be 234g 429 354 late fee", s=["itd"], ck="2026-12-27")
Q("ngo-unspent-income", "filing", "Our trust could not spend 85% of its income this year. What can we do?",
  "Use one or both of two forms by the due date of your return. Form 108 treats the gap as spent, and you must spend it in the next tax year. "
  "Form 109 sets money apart for a stated purpose for up to five years (sections 341 and 342 of the Income-tax Act, 2025, old section 11). Money not "
  "spent in time is taxed at 30%. For income of 2025-26 and earlier, the old Forms 9A and 10 apply.",
  tl=["accumulate-unspent-ngo-income", "trust-income-application-calculator"],
  alt=["trust accumulation of income form 10", "form 109 accumulation", "form 9a deemed application", "ngo unspent income", "change purpose of accumulated income trust"],
  kw="trust ngo charity unspent accumulate 85% deemed application form 108 109 110 9a 10 341 342 set apart", s=["itd"], ck="2026-12-27")
# ---- END round-82 donation-statement-and-certificate-desk, accumulate-unspent-ngo-income
# ---- BEGIN round-82 family-business-after-a-death, closing-a-firm-tax-checklist (sections 302, 320 and 330 of the 2025 Act)
Q("business-after-death", "business", "Someone in my family who ran a business has died. Do I have to pay their tax?",
  "We are sorry for your loss. Their tax is paid from what they left, and you are not asked to cover more than that (section 302 of the Income-tax "
  "Act, 2025, old 159). If you sell or give away something they left while tax is unpaid, you can be asked for tax up to its value. The legal heir "
  "files their final return. Income you earn from the business afterwards usually goes in your own return.",
  tl=["family-business-after-a-death", "tax-after-a-death", "who-signs-the-return"],
  alt=["father died running a business tax", "legal heir liable for business tax", "taking over business after death", "proprietor died what to file"],
  kw="proprietor died business legal heir liability estate limit takeover 159 302", s=["itd"], ck="2026-12-27")
Q("closing-business", "business", "I am closing my business or firm. What do I tell the tax department?",
  "Tell the Assessing Officer within fifteen days of stopping (section 320 of the Income-tax Act, 2025, old 176), and file the return for that year "
  "as usual. When a firm closes, every partner stays liable for its unpaid tax, and any one of them can be asked for the whole amount (section "
  "330, old 189).",
  tl=["closing-a-firm-tax-checklist", "closed-business-receipts-tax-calculator", "business-asset-sale-calculator"],
  alt=["notice of discontinuance of business", "dissolve partnership firm tax", "partner liability after firm closed", "shut down business income tax"],
  kw="close closing shut business firm dissolve dissolution discontinue notice partners liable 176 189 320 330", s=["itd"], ck="2026-12-27")
# ---- END round-82 family-business-after-a-death, closing-a-firm-tax-checklist
# ---- BEGIN round-83 ask-batch (answers for 45 calculators that had none)
Q("advance-salary", "salary", "My employer paid me salary in advance. In which year is it taxed?",
  "In the year you receive it, and not again when it falls due (section 15 of the Income-tax Act, 2025). If the advance pushes this year into a "
  "higher slab, relief under section 157 (old 89) compares the extra tax now with the extra tax the same pay would cause in the years it "
  "belongs to. You claim it with Form 39, which replaced Form 10E. The slabs for later years are not known yet, so any relief worked out now is "
  "an estimate.",
  tl=["advance-salary-relief-calculator", "salary-arrears-relief-calculator"],
  alt=["advance salary tax", "salary received in advance relief", "got next year's salary early tax", "advance salary form 39"],
  kw="advance salary early paid before due relief 157 89 form 39 10e rule 73", s=["itd"], ck="2026-12-27")
Q("gain-advance-tax-catchup", "filing", "I made a capital gain late in the year. When do I pay advance tax on it?",
  "The whole tax on the gain goes into the next advance tax instalment after the sale. After the March instalment, or if you missed a date, "
  "paying that tax in full by 31 March still meets the relief from interest in section 425(4) of the Income-tax Act, 2025 (old 234C). The "
  "relief covers only a gain or dividend: a shortfall on your regular income still costs interest. If you sold before a date you missed, the "
  "Act’s words can be read two ways, and the calculator shows both figures.",
  tl=["capital-gain-advance-tax-catchup", "advance-tax-calculator"],
  alt=["advance tax on capital gains", "sold shares in november advance tax", "capital gain after december instalment", "234c relief for capital gains"],
  kw="capital gain dividend late sale instalment catch up shortfall 234c 425 march", s=["itd"], ck="2026-12-27")
Q("cgas-unused", "invest", "What happens to money left unused in my Capital Gains Account?",
  "It is taxed as a long-term gain in the tax year the period ends, even if you never withdraw it. For a house or another long-term asset that "
  "is when three years from the sale end; for farmland, two years (sections 82, 83 and 86 of the Income-tax Act, 2025, old 54, 54B and 54F). If "
  "you sold a house, the unused money is taxed up to the gain it kept out of tax; for another asset such as shares, only a share of the gain "
  "is. Ask your bank early how to close the account, as it may need forms and your tax officer’s approval.",
  tl=["cgas-unused-balance-tax", "reinvestment-deadline-tracker"],
  alt=["unused capital gains account money", "cgas unutilised amount tax", "capital gain account scheme three years over", "cgas balance not used for house"],
  kw="cgas capital gains account scheme unused unutilised balance leftover three years 54 54f 54b 82 86", s=["itd"], ck="2026-12-27")
Q("commuted-pension-split", "salary", "How much of my commuted pension lump sum is tax-free if I worked for a private company?",
  "If you also received gratuity, the commuted value of one third of your full pension is tax-free; without gratuity, one half (section 19(1) "
  "of the Income-tax Act, 2025, old 10(10A)). The rest is taxed as salary in the year you receive it. For government staff, the defence "
  "services and local authorities the whole lump sum is tax-free. This holds in both regimes.",
  tl=["commuted-pension-calculator", "retirement-lumpsum-relief-calculator", "gratuity-calculator"],
  alt=["one third or half commuted value", "commutation lump sum private company", "commuted value of pension private employee"],
  kw="commuted commutation one third half private employer 10(10a) 19", s=["itd"], ck="2026-12-27")
Q("crypto-gift-swap", "invest", "A friend gave me crypto, or I swapped one coin for another. Is it taxed?",
  "A gift of crypto from someone who is not a relative is your income at slab rates, on its whole value, once the year’s gifts of such property "
  "pass ₹50,000. A swap is a sale of the coin you give up: the gain is taxed at a flat 30% before cess, even if no money reached your bank. A "
  "loss on a swap cannot be set off or carried forward. The Rules do not say how to value a gifted coin, so the calculator takes the market "
  "price on the day you got it.",
  tl=["crypto-gift-and-swap-checker", "crypto-tax-calculator", "gift-year-meter"],
  alt=["gift of bitcoin from friend", "swap bitcoin for ethereum tax", "crypto to crypto swap", "friend sent me a coin"],
  kw="coin gift gifted swap swapped exchange friend token", s=["itd"], ck="2026-12-27")
Q("same-year-loss-setoff", "invest", "Which income can I set this year’s loss against: salary, interest or gains?",
  "It depends on the loss (sections 108 to 113 of the Income-tax Act, 2025). An F&O or business loss can reduce any income except salary; an "
  "intraday loss only speculation profit; a short-term capital loss can reduce any capital gain, a long-term one only long-term gains. A house "
  "property loss can reduce up to ₹2 lakh of other income, in the old regime only. You cannot hold a loss back for a better year if there is "
  "income it can meet this year.",
  tl=["current-year-loss-setoff-planner", "loss-carry-forward-register"],
  alt=["set off f&o loss against salary", "can share loss reduce interest income", "set off loss this year", "intraday loss set off against capital gain"],
  kw="set off setoff loss losses same year salary interest heads order 108 109 110 111 112 113", s=["itd"], ck="2026-12-27")
Q("gift-daughter-in-law-business", "family", "I gave money to my son’s wife and she put it in her business. Is her profit taxed as mine?",
  "Only a share of it: the income × your gift money in the business ÷ her total capital, both on 1 April (section 99(2) of the Income-tax Act, "
  "2025, old 64(1)), worked out afresh each year. The same formula applies to a gift to your wife or husband that goes into a business or firm. "
  "Gift money she keeps outside the business is not under this formula: all its income is yours. For money put in after 1 April the reading is "
  "not settled.",
  tl=["daughter-in-law-and-reinvested-gift-checker", "whose-income-is-it-clubbing-checker"],
  alt=["gift to daughter in law clubbing", "money gifted to daughter in law", "son's wife income added to mine", "gift to wife invested in her business"],
  kw="daughter in law son's wife gift capital business firm clubbing 64 99 proportion", s=["itd"], ck="2026-12-27")
Q("death-benefits-family", "family", "My husband died while in service. Which payments from his employer are taxed?",
  "We are sorry for your loss. Gratuity paid to the widow, children or dependants is tax-free up to the gratuity limits, and money from an "
  "approved superannuation fund is tax-free. Family pension is taxed as your other income, after a deduction; unpaid salary up to the date of "
  "death is taxed as the employee’s salary, in the final return the legal heir files. How leave pay and ex gratia money are treated is not "
  "clear from the Act, so ask the employer and a tax adviser.",
  tl=["death-benefits-to-family-tax-sorter", "family-pension-tax-calculator", "tax-after-a-death"],
  alt=["employer dues paid after death of employee", "death in service benefits tax", "employer paid widow after death", "ex gratia on death of employee"],
  kw="died death in service widow employer ex gratia unpaid dues", s=["itd"], ck="2026-12-27")
Q("gallantry-disability-pension", "misc", "Is a gallantry award pension or an armed forces disability pension tax-free?",
  "It can be, in both regimes. Your own pension is tax-free after a Param Vir, Maha Vir or Vir Chakra or another notified award from government "
  "service, and so is the family pension of an awardee (Schedule III of the Income-tax Act, 2025, old 10(18)). A disability pension is tax-free "
  "for members invalided out for a disability caused or made worse by service, an entry the Finance Act, 2026 added. If the bank deducted TDS "
  "on an exempt pension, give the pension office the proof and claim the TDS back in your return.",
  tl=["defence-gallantry-and-operational-pension-checker", "family-pension-tax-calculator"],
  alt=["disability pension army tax", "vir chakra award", "invalided out of service", "gallantry award pension exempt"],
  kw="gallantry award vir chakra disability pension invalided army armed forces paramilitary operational", s=["itd"], ck="2026-12-27")
Q("demat-fifo", "invest", "I am selling some of my shares. Can I choose which lot is sold first?",
  "No. For shares in demat the oldest go first: the cost and the holding period follow first in, first out (section 67(7) of the Income-tax "
  "Act, 2025, old 45(2A)). So one sale can be part long-term and part short-term, and your average price is not used. The Act does not say "
  "whether the order runs across all your demat accounts; brokers usually keep it separately for each account.",
  tl=["demat-fifo-lot-picker", "share-capital-gains-calculator"],
  alt=["fifo shares demat", "which shares are sold first", "first in first out shares tax", "average price or fifo for shares"],
  kw="fifo first in first out lot lots demat average price oldest newest 67(7) 45(2a)", s=["itd"], ck="2026-12-27")
Q("disability-certificate-expiry", "deductions", "My disability certificate expired during the year. Do I lose the deduction?",
  "Not for that year. A temporary certificate counts up to the end of the tax year in which it expires; after that you need a new one, given "
  "with that year’s return (sections 127 and 154 of the Income-tax Act, 2025, old 80DD and 80U, and rule 61). The deduction is for the old "
  "regime and residents of India only. For a certificate under the 2016 law or a UDID card, check what to attach, as rule 61 still names the "
  "older forms.",
  tl=["disability-certificate-tracker", "disability-deduction-calculator"],
  alt=["disability certificate expired", "disability certificate renewal 80u", "udid card for 80dd", "temporary disability certificate validity"],
  kw="disability certificate expired expiry renew renewal reassessment temporary permanent udid form 30 form 10ia", s=["itd"], ck="2026-12-27")
Q("disabled-dependant-policy", "deductions", "Can I deduct a policy that will support my disabled child after I die?",
  "Yes, in the old regime, for a resident in India, if the scheme is approved for a dependant with a disability (section 127 of the Income-tax "
  "Act, 2025, old 80DD). It must pay your dependant, or someone who receives it for their benefit, when you die or once you are 60 or older and "
  "have stopped paying in. If your dependant dies first, what you paid in counts as your income in the year you get it back. Whether the "
  "deduction is capped at what you spent is not confirmed.",
  tl=["disabled-dependant-policy-checker", "disability-deduction-calculator"],
  alt=["jeevan aadhar policy 80dd", "insurance policy for disabled child", "policy for handicapped dependant", "disabled dependant dies first policy refund"],
  kw="policy insurance annuity disabled dependant child support lic scheme 80dd 127 nominee", s=["itd"], ck="2026-12-27")
Q("divorce-asset-income", "family", "We are separated or divorced. Who is taxed on income from assets I gave my spouse?",
  "While you are still married, income from an asset you gave for nothing is normally yours, even if you live apart (section 99 of the "
  "Income-tax Act, 2025, old 64). It is the receiver’s if the asset was transferred for its full worth, or in connection with an agreement to "
  "live apart. After a divorce the calculator treats the income as the receiver’s; that is our reading, as the Act does not say it in words. "
  "Whether alimony or a settlement is itself taxed is a separate question it does not answer.",
  tl=["divorce-separation-asset-income-checker", "whose-income-is-it-clubbing-checker"],
  alt=["clubbing after divorce", "agreement to live apart", "separated from wife rent income tax", "asset transferred in divorce settlement"],
  kw="divorce divorced separation separated live apart agreement alimony settlement asset spouse clubbing", s=["itd"], ck="2026-12-27")
Q("employer-pays-perk-tax", "salary", "My company bears the tax on my perks. Is that tax added to my income?",
  "Not for a perk in kind: the tax your employer chooses to pay on it is left out of your income, in both regimes (Schedule III of the "
  "Income-tax Act, 2025, old 10(10CC)). The perk itself is still taxed. Tax your employer pays on cash is your own bill paid for you, so it is "
  "added to your salary. You get credit for the tax paid on your behalf: check that it shows in Form 168 before you file.",
  tl=["employer-paid-perk-tax-checker", "form-123-perquisite-statement-checker"],
  alt=["employer bears tax on perquisites", "company pays my income tax", "grossed up perk tax", "tax on tax paid by employer"],
  kw="employer bears pays tax on perk perquisite gross up grossed 10(10cc) non monetary kind", s=["itd"], ck="2026-12-27")
Q("employer-pf-nps-7-5-lakh", "salary", "My employer’s PF and NPS contributions cross ₹7.5 lakh. What is taxed?",
  "The part above ₹7.5 lakh in a tax year is taxed as a perk in your salary, and so is what that excess earns in every later year (section "
  "17(1)(h) and (i) of the Income-tax Act, 2025). The employer’s PF, NPS and approved superannuation contributions count together; your own PF "
  "or VPF does not. Form 130 (old Form 16) should show both amounts as perquisites. If it doesn’t, add them in your return.",
  tl=["employer-pf-nps-excess-calculator", "employer-nps-calculator"],
  alt=["7.5 lakh limit employer contribution", "employer pf nps superannuation excess taxable", "annual accretion perquisite", "employer contribution above 7.5 lakh"],
  kw="employer contribution pf nps superannuation 7.5 lakh excess perquisite accretion rule 16", s=["itd"], ck="2026-12-27")
Q("employer-school-perk", "salary", "My child studies free at my employer’s school. Is it taxed?",
  "Nothing is taxed for a child while the value is within the monthly amount in rule 15(4). Above it, the benefit is a perk taxed as salary in "
  "both regimes; payroll may tax only the excess, so the calculator shows both readings. The value is the fee a similar school nearby charges, "
  "less what you pay. The calculator counts it only if you are a director, hold 20% or more of the votes, or your salary in money is over ₹4 "
  "lakh.",
  tl=["employer-school-perk-calculator", "employer-perks-tax-checker"],
  alt=["free education employer school perquisite", "company school concession tax", "employer pays my child's school fees", "concessional schooling perk"],
  kw="free school schooling education employer's own school perk perquisite child fee concession", s=["itd"], ck="2026-12-27")
Q("form-123-perks", "salary", "What is Form 123, and what if the perks shown in it are wrong?",
  "It is your employer’s statement of your perks and their value, and it does the job of Form 12BA from tax year 2026-27. You get it if your "
  "salary is over ₹1,50,000; at or below that, the perks go in the columns of Form 130 (rule 204(2)). Check each line, value less what was "
  "recovered from you, against your payslips, and write to payroll about a gap. If it isn’t corrected before you file, report your correct "
  "salary in your return and keep your payslips and letters.",
  tl=["form-123-perquisite-statement-checker", "employer-paid-perk-tax-checker"],
  alt=["form 12ba", "form 123 perquisites", "perquisite statement wrong", "employer did not give perquisite statement"],
  kw="form 123 12ba perquisite perks statement value employer particulars 392", s=["itd"], ck="2026-12-27")
Q("gift-running-total", "family", "Several friends gave me small gifts this year. Do they add up for the ₹50,000 limit?",
  "Yes. It is one yearly total from all non-relatives together, not a limit for each person: ten friends sending ₹6,000 each make ₹60,000, and "
  "once the total is more than ₹50,000 all of it is taxed. Money is one total; shares, gold, jewellery, art and crypto together are another; "
  "land and buildings are tested one property at a time (section 92 of the Income-tax Act, 2025). The count restarts on 1 April.",
  tl=["gift-year-meter", "gift-tax-calculator"],
  alt=["gift limit per person or total", "50000 gift limit per friend", "gifts from many friends total", "track gifts received this year"],
  kw="gifts friends several many total add up aggregate per person running count yearly", s=["itd"], ck="2026-12-27")
Q("health-premium-proof", "deductions", "Can I claim 80D if I paid the premium in cash or for three years at once?",
  "Cash works only for a preventive check-up; premiums and medical bills need another mode such as card, UPI or cheque (section 126 of the "
  "Income-tax Act, 2025, old 80D). A premium for several years is divided equally over the tax years in which the cover runs, and you claim one "
  "part each year. A three-year policy that starts in the middle of a year can run in four tax years; that is our reading, so compare it with "
  "your insurer’s certificate. The deduction is in the old regime only.",
  tl=["health-deduction-proof-checker", "health-insurance-80d-calculator"],
  alt=["80d cash payment", "multi year health insurance premium 80d", "three year health policy deduction", "paid mediclaim premium in cash"],
  kw="80d 126 cash premium multi year three years lump sum proof preventive check up mediclaim", s=["itd"], ck="2026-12-27")
Q("employer-paid-holiday", "salary", "My employer paid for my family’s holiday. Is it taxed?",
  "Yes. What your employer spends on a holiday for you or your household is taxed as salary at any salary level (section 17(1)(e) of the "
  "Income-tax Act, 2025 and rule 15(5)). So are your family’s costs on your official tour, and the extra days when a tour turns into a "
  "vacation. The rule does not define when a team offsite is a holiday, so ask payroll.",
  tl=["holiday-and-tour-perk-calculator", "employer-perks-tax-checker"],
  alt=["company sponsored vacation tax", "wife came on official tour tax", "official tour extended to vacation", "company offsite trip taxable"],
  kw="holiday vacation trip tour official extended family employer paid sponsored offsite perk", s=["itd"], ck="2026-12-27")
Q("home-loan-30000-limit", "deductions", "Why is my home loan interest limited to ₹30,000 and not ₹2 lakh?",
  "For a home you don’t let out, the ₹2 lakh limit needs three things: a loan to buy or build, a home finished within five years from the end "
  "of the tax year you borrowed in, and an interest certificate from the lender. Miss any one and the limit is ₹30,000 (section 22(2) of the "
  "Income-tax Act, 2025, old 24(b)). A loan for repairs gets ₹30,000. The Act makes no exception for a builder’s delay.",
  tl=["home-loan-2-lakh-eligibility", "home-loan-tax-calculator"],
  alt=["30000 home loan interest limit", "construction not completed in 5 years home loan", "home loan interest repair renovation limit", "builder delay home loan interest deduction"],
  kw="home loan interest 30000 limit five years completion builder delay repair renovation certificate 24b 22", s=["itd"], ck="2026-12-27")
Q("swap-or-transfer-taxable", "invest", "I am exchanging my plot for a flat. Is a swap taxed when no money changes hands?",
  "Yes: an exchange is a transfer, so each person works out a gain on what they gave up. If the stamp duty value of your land is more than 110% "
  "of what you get, that value counts as the price (section 78(1) of the Income-tax Act, 2025). A gift, a will or an HUF partition is usually "
  "not taxed when it happens (section 70, old 47): the new owner takes over the old cost. A family settlement is not named in section 70, so "
  "the calculator marks it as unclear.",
  tl=["is-this-transfer-taxable", "property-capital-gains-calculator"],
  alt=["exchange of property tax", "swap flats with brother", "family settlement capital gains", "property exchange deed capital gain"],
  kw="exchange swap barter plot flat brothers family settlement transfer no money", s=["itd"], ck="2026-12-27")
Q("joining-bonus-non-compete", "salary", "Is a joining bonus or a non-compete payment from my employer taxed as salary?",
  "Usually yes. Money from an employer before you join, when the job ends or after you leave counts as profits in lieu of salary (section 18 of "
  "the Income-tax Act, 2025). A non-compete sum from someone you never worked for is not under section 18; for a business or profession it is "
  "business income, unless it is for transferring the right to carry on the business. Section 18 does not deal with a joining bonus you pay "
  "back, so ask your employer how it shows in Form 16.",
  tl=["joining-and-exit-payment-head-checker", "advance-salary-relief-calculator"],
  alt=["joining bonus tax", "non compete fee taxable", "sign on bonus tax", "severance ex gratia from employer tax", "joining bonus returned to employer"],
  kw="joining sign on bonus non compete severance ex gratia exit payment profits in lieu", s=["itd"], ck="2026-12-27")
Q("coowner-rent-split", "invest", "My brother and I own a rented flat, but he gets all the rent. Who pays the tax?",
  "Each of you, on your own share, whoever’s bank account the rent goes to. Co-owners with definite shares are taxed separately (section 24(1) "
  "of the Income-tax Act, 2025, old 26). The shares come from the deed, will or settlement; you cannot pick a split each year to suit your "
  "slabs. Each owner takes 30% off their part and deducts interest only on their own borrowing for the property.",
  tl=["let-out-coowner-rent-splitter", "rental-income-tax-calculator"],
  alt=["joint property rent tax split", "co owner rental income", "rent received by one co owner", "jointly owned flat rent in one name"],
  kw="co owner coowner joint jointly owned rent rental split share brother one account", s=["itd"], ck="2026-12-27")
Q("life-premium-cap", "deductions", "Is my whole life insurance premium deductible under 80C?",
  "Only up to a share of the sum assured: 10% for a policy issued from 1 April 2012, 20% for an older one, and 15% for a person with a "
  "disability or listed illness if issued from 1 April 2013 (section 123 of the Income-tax Act, 2025, old 80C, and Schedule XV). The part over "
  "the cap is lost. It covers you, your spouse and any child, not your parents, and shares the ₹1.5 lakh limit. The deduction is in the old "
  "regime only.",
  tl=["life-premium-80c-cap-checker", "deduction-checker"],
  alt=["life insurance premium 80c limit 10 percent of sum assured", "lic premium for parents 80c", "single premium policy 80c", "lic premium more than 10 percent of sum assured"],
  kw="life insurance lic premium sum assured 10 percent 20 percent cap single premium married daughter 80c 123", s=["itd"], ck="2026-12-27")
Q("employer-medical-bill", "salary", "My employer reimbursed my medical bills. Is it taxable?",
  "Ordinary bills from a private clinic or chemist, and a fixed medical allowance, are taxed as salary in both regimes. Left out are treatment "
  "in a hospital your employer runs, in a government or approved hospital, or for a listed serious illness in a hospital the Chief Commissioner "
  "approved (section 17(2) of the Income-tax Act, 2025). So are health insurance premiums under an approved scheme. Family here means your "
  "spouse and children, and parents, brothers and sisters who mainly depend on you.",
  tl=["medical-bill-from-employer-checker", "form-123-perquisite-statement-checker"],
  alt=["medical reimbursement taxable", "medical allowance tax", "company paid hospital bill", "medical bills from employer exempt"],
  kw="medical bill bills reimbursement reimbursed hospital clinic chemist employer allowance perk", s=["itd"], ck="2026-12-27")
Q("child-actor-income", "family", "My minor child earns from acting or sport. Is it added to my income?",
  "No: what a child earns from their own work, skill or talent is the child’s own income, and so is any income of a child with a disability "
  "specified in section 154 (section 99(1)(c) of the Income-tax Act, 2025, old 64(1A)). Interest, dividends and other income go to the parent "
  "with the higher income. The interest later earned on the child’s fees is added to the parent in the calculator, the cautious reading. If the "
  "child’s own income is above the tax-free limit, a parent or guardian files a return for the child.",
  tl=["minor-disabled-or-talent-income-checker", "child-income-clubbing-calculator"],
  alt=["child artist income tax", "minor child actor income", "child youtube income tax", "prize won by my child", "disabled minor child income clubbing"],
  kw="minor child actor artist sport player talent skill prize contest disability own income clubbing", s=["itd"], ck="2026-12-27")
Q("nps-partial-withdrawal", "deductions", "Can I take part of my NPS money out before retirement tax-free?",
  "Yes, up to 25% of what you yourself put in; your employer’s money and the growth are left out (Schedule III of the Income-tax Act, 2025). "
  "The withdrawal must follow PFRDA’s rules: normally three years in NPS, a reason on its list and a limited number of withdrawals. The Act "
  "does not say if the 25% is one limit for life, so the calculator uses that more careful reading. The rule names employees and a minor’s "
  "parent or guardian, not the self-employed.",
  tl=["nps-partial-withdrawal-tax-checker", "pension-scheme-exit-tax-checker"],
  alt=["nps partial withdrawal", "nps 25 percent withdrawal", "withdraw nps for child education", "nps vatsalya partial withdrawal"],
  kw="nps partial withdrawal 25 percent own contributions tier i before retirement vatsalya", s=["itd"], ck="2026-12-27")
Q("nri-skip-return-investments", "nri", "I am an NRI with dividends and some NRO interest. Can I skip the Indian return?",
  "NRO interest breaks the no-return rules, however small, and so do rent, short-term gains and gains on fund units. You can skip only if all "
  "your income is dividends or similar income (section 207(8) of the Income-tax Act, 2025, old 115A(5)) or from foreign-exchange assets "
  "(section 216, old 115G), with the TDS due already cut. Otherwise file if income before deductions is above the basic exemption, or TDS and "
  "TCS reach ₹25,000. Filing anyway can get back TDS that is more than your tax.",
  tl=["nri-need-i-file-on-investments", "nri-share-fund-tax-calculator"],
  alt=["nri nro interest file return", "nri only dividend income return", "nri skip itr", "nri claim tds back by filing"],
  kw="nri skip return dividends nro interest investments 115a 115g 207 216 tds refund", s=["itd"], ck="2026-12-27")
Q("nri-115f-reinvest", "nri", "I am an NRI who sold Indian shares bought with foreign currency. Can I reinvest to save the tax?",
  "Yes, for a long-term gain: put the whole net sale price, not just the gain, into listed kinds of Indian assets within six months and none of "
  "the gain is taxed; put in part and the same part is spared (section 215 of the Income-tax Act, 2025, old 115F). Shares in an Indian company, "
  "debentures of or deposits with one that is not private, and central government securities count. Property and fund units do not. Sell or "
  "cash the new asset within three years and the spared gain is taxed.",
  tl=["nri-reinvest-within-six-months", "nri-share-fund-tax-calculator"],
  alt=["section 115f", "nri reinvest within six months", "nri capital gain exemption reinvest shares", "nri foreign exchange asset reinvestment"],
  kw="nri reinvest reinvestment six months 115f 215 foreign exchange asset net consideration", s=["itd"], ck="2026-12-27")
Q("nps-early-exit", "deductions", "If I exit NPS early or close the account, how much is taxed?",
  "Cash up to 60% of the total payable is exempt, at retirement or before it (Schedule II of the Income-tax Act, 2025). Cash above that is "
  "taxed at your slab. Money used to buy an annuity in the same tax year is not counted, but the pension it pays is taxed each year. PFRDA’s "
  "rules decide how much you may take in cash; they changed recently and differ for early exits, so check them first.",
  tl=["pension-scheme-exit-tax-checker", "nps-partial-withdrawal-tax-checker"],
  alt=["nps premature exit tax", "close nps account before 60", "nps exit 60 percent annuity", "opt out of nps tax"],
  kw="nps early premature exit close account opt out annuity 60 percent cash", s=["itd"], ck="2026-12-27")
Q("pf-before-five-years-recompute", "deductions", "I took my PF out before five years. Why is my past years’ tax worked out again?",
  "Unless an exception applies, such as ill-health or your employer’s business closing, the Act treats the fund as if it had never been "
  "recognised (Schedule XI of the Income-tax Act, 2025). Each past year is worked out again: the deduction you claimed on your own "
  "contributions is taken back, and the employer’s contributions and interest are added. The extra tax is payable for the year of withdrawal, "
  "and TDS on the payout is only a credit against it. The Act does not spell out every step, so the officer’s figure can differ.",
  tl=["pf-early-withdrawal-recompute", "epf-withdrawal-tax-calculator"],
  alt=["pf withdrawn before 5 years past tax recalculated", "epf early withdrawal extra tax each year", "pf withdrawal before five years 80c reversed", "unrecognised pf recompute"],
  kw="pf epf withdrawal before five years recompute past years 80c reversed taken back unrecognised schedule xi", s=["itd"], ck="2026-12-27")
Q("pf-interest-above-2-5-lakh", "deductions", "I put more than ₹2.5 lakh a year in PF and VPF. What interest is taxed?",
  "Only the interest on your own contributions above ₹2.5 lakh a year, or ₹5 lakh in a fund your employer puts nothing into, such as GPF. The "
  "extra goes into a taxable account, and its interest is taxed every year until you withdraw it, even if you later drop under the limit (rule "
  "277 of the Income-tax Rules, 2026, old rule 9D). The contribution itself is not taxed again. The limit is the same in both regimes.",
  tl=["pf-taxable-interest-calculator", "employer-pf-nps-excess-calculator"],
  alt=["vpf interest taxable", "pf contribution above 2.5 lakh", "taxable pf account", "epf interest tax on excess contribution", "is vpf worth it after tax"],
  kw="vpf pf epf gpf own contribution above 2.5 lakh 5 lakh taxable interest rule 9d 277", s=["itd"], ck="2026-12-27")
Q("new-policy-tax-free-maturity", "deductions", "I am about to buy a life policy or ULIP. Will the maturity money be tax-free?",
  "Two tests must hold in every year of the policy (Schedule II of the Income-tax Act, 2025, old 10(10D)): the yearly premium must be within "
  "10% of the sum assured, or 15% for a disability or listed illness, and your premiums on all such policies together must stay within ₹5 lakh, "
  "or ₹2.5 lakh for ULIPs. Buying two smaller policies does not help with the total. A payout on death is tax-free without these tests.",
  tl=["policy-exemption-before-you-buy", "life-insurance-maturity-tax-calculator"],
  alt=["ulip 2.5 lakh limit", "5 lakh premium limit life insurance", "tax free returns insurance plan before buying", "should i buy two smaller policies"],
  kw="buy new policy ulip quote premium 5 lakh 2.5 lakh sum assured ten times maturity 10(10d)", s=["itd"], ck="2026-12-27")
Q("employer-pf-above-12", "salary", "My employer puts more than 12% of salary in my PF. Is the extra taxed?",
  "From 1 April 2026 the 12% limit is gone, so the extra is not taxed by this rule; for tax year 2025-26 it was added to salary. Interest "
  "credited above the rate the government notifies is still added to your salary (Schedule XI of the Income-tax Act, 2025, as changed by the "
  "Finance Act, 2026). Employer PF, NPS and superannuation above ₹7.5 lakh in all is still a taxable perk. We could not confirm the notified "
  "rate in force, so ask your PF trust or payroll.",
  tl=["recognised-pf-excess-salary-checker", "employer-pf-nps-excess-calculator"],
  alt=["employer pf above 12 percent", "pf trust interest above notified rate", "12 percent employer pf limit removed", "company pf trust higher interest taxable"],
  kw="employer pf contribution above 12 percent salary recognised provident fund trust interest notified rate", s=["itd"], ck="2026-12-27")
Q("reinvestment-clawback", "invest", "I saved tax by buying a new house or 54EC bonds. What if I sell them early?",
  "The gain you kept out of tax can come back. The new house must be kept for three years and the bonds for five (sections 82, 85 and 86 of the "
  "Income-tax Act, 2025, old 54, 54EC and 54F). A loan against the bonds in that time counts as cashing them. If you claimed relief on another "
  "asset such as shares, buying another house within two years of that sale, or building one within three, also brings the gain back.",
  tl=["reinvestment-clawback-checker", "reinvestment-deadline-tracker"],
  alt=["sell new house within 3 years after 54", "loan against 54ec bonds", "54f second house bought", "54ec bonds sold before 5 years"],
  kw="sell early new house bonds 54 54ec 54f withdrawn clawback comes back loan pledge second house three years five years", s=["itd"], ck="2026-12-27")
Q("school-fee-parts-80c", "deductions", "Which part of my child’s school fee bill counts for 80C?",
  "In the old regime, only the tuition fee, for full-time education at a school, college or university in India (section 123 of the Income-tax "
  "Act, 2025, old 80C, and Schedule XV). Development fees, donations, transport, hostel, meals, books and uniform do not count. Each parent can "
  "claim for any two children, for the part they pay, within their own ₹1.5 lakh limit. The Act does not say how exam, library or laboratory "
  "fees are treated, so the calculator leaves them out.",
  tl=["school-fees-80c-checker", "deduction-checker"],
  alt=["development fee 80c", "school bus fee 80c", "tuition fee split between parents", "three children tuition fee 80c", "coaching class fees 80c"],
  kw="school fee bill parts development transport bus hostel books uniform tuition 80c both parents split three children", s=["itd"], ck="2026-12-27")
Q("senior-no-advance-tax", "filing", "Do senior citizens have to pay advance tax?",
  "Not if you are a resident, 60 or more at any time in the tax year, with no business or professional income (section 403(3) of the Income-tax "
  "Act, 2025, old 207(2)). The tax is still due: pay the balance in one go before you give the return. Capital gains do not end the exemption, "
  "but a consulting fee, F&O trading or a partner’s interest from a firm does. It does not cover a non-resident parent or an HUF.",
  tl=["senior-advance-tax-exemption-checker", "advance-tax-calculator"],
  alt=["senior citizen advance tax exemption", "advance tax for retired person", "advance tax above 60 years", "senior citizen consulting income advance tax"],
  kw="senior citizen advance tax exempt 60 resident no business income 207 403", s=["itd"], ck="2026-12-27")
Q("serious-illness-prescription", "deductions", "Which doctor’s prescription do I need for the 80DDB deduction?",
  "In the old regime, one from the specialist the rule names for the illness: for cancer an oncologist with a D.M. in Oncology, for kidney "
  "failure a nephrologist or urologist (section 128 of the Income-tax Act, 2025, old 80DDB, and rule 62). A full-time specialist in general or "
  "internal medicine at a government hospital can also write it. The limit is ₹40,000, or ₹1 lakh if the patient is a senior citizen, less what "
  "an insurer or employer paid back.",
  tl=["serious-illness-prescription-checker", "disability-deduction-calculator"],
  alt=["80ddb certificate", "80ddb prescription cancer", "deduction for cancer treatment", "kidney dialysis tax deduction", "80ddb after insurance claim"],
  kw="80ddb 128 serious illness disease prescription certificate specialist doctor cancer kidney dialysis parkinson thalassaemia", s=["itd"], ck="2026-12-27")
Q("spouse-salary-clubbing", "family", "My wife draws a salary from my company. Will it be added to my income?",
  "It can be, if you alone or with your relatives hold at least 20% of the votes in the company, or 20% of the profits in another concern, at "
  "any time in the year (section 99 of the Income-tax Act, 2025). The pay goes to whichever of you has the higher income before adding it. It "
  "is left out only if it comes solely from her own technical or professional knowledge, experience and qualification. Keep proof of the work "
  "and that the pay is fair.",
  tl=["spouse-salary-from-family-business-checker", "whose-income-is-it-clubbing-checker"],
  alt=["salary to wife from own company", "spouse salary clubbing substantial interest", "husband paid by my firm clubbing", "wife director salary clubbed"],
  kw="wife husband spouse salary remuneration own company firm substantial interest 20 percent clubbing qualification", s=["itd"], ck="2026-12-27")
Q("superannuation-leaving-early", "salary", "I am leaving my job. Is my superannuation fund money taxed?",
  "A payout on retirement, incapacity or death is tax-free, and so is a move to your NPS account (Schedule II of the Income-tax Act, 2025, old "
  "10(13)). If you take a refund on leaving early, only contributions made before the Act began, with interest, are tax-free as we read it; the "
  "rest of the employer’s part is taxed. The trustees deduct tax at your average rate of the previous three years. Whether that date is meant "
  "this way is not confirmed, so ask the trustees.",
  tl=["superannuation-payout-checker", "pension-scheme-exit-tax-checker"],
  alt=["superannuation fund withdrawal on resignation", "superannuation fund transfer to nps", "superannuation withdrawal job change", "tds on superannuation withdrawal"],
  kw="superannuation fund withdrawal refund resign leaving early trustees average rate transfer nps", s=["itd"], ck="2026-12-27")
Q("two-company-homes-transfer", "salary", "I was transferred and have two company houses for a while. Are both taxed?",
  "Not for up to 90 days: only the home with the lower value counts while you hold both. From day 91 both are taxed as perks (rule 15(2) of the "
  "Income-tax Rules, 2026). A hotel or guest house for 15 days or less in all on a transfer is not valued. Only homes your employer gives you "
  "count, not a flat you rent yourself.",
  tl=["transfer-double-accommodation-perk-calculator", "rent-free-accommodation-perquisite-calculator"],
  alt=["two accommodations on transfer 90 days", "company house at old and new place", "hotel stay on transfer perquisite", "kept old company flat after transfer"],
  kw="transfer transferred two homes houses company accommodation 90 days old new place hotel 15 days", s=["itd"], ck="2026-12-27")
Q("transport-staff-free-travel", "salary", "I work for a bus or transport company and travel free. Is that taxed?",
  "Private journeys by you or your household can be taxed as salary, at the fare the public pays less what you pay (rule 15(4) of the "
  "Income-tax Rules, 2026). Airline and railway staff are left out of this rule, though it does not say in words that their travel is tax-free. "
  "Travel between home and work in your employer’s vehicle is not a perk. The calculator counts the benefit only if you are a director, hold "
  "20% or more of the votes, or your salary in money is over ₹4 lakh.",
  tl=["transport-employer-free-travel-perk", "holiday-and-tour-perk-calculator"],
  alt=["free bus pass for employees perquisite", "airline staff free ticket tax", "railway employee free pass tax", "staff fare travel perk"],
  kw="free travel ticket pass bus transport airline railway staff employee fare journey perk", s=["itd"], ck="2026-12-27")
Q("ups-payout-amount", "salary", "How is the lump sum worked out under the Unified Pension Scheme, and what is taxed?",
  "The lump sum is a tenth of your last monthly basic pay and dearness allowance for each completed six months of service, and it is tax-free "
  "in full. Cash from your individual corpus is tax-free up to 60% of it (section 124 and Schedule II of the Income-tax Act, 2025). The monthly "
  "payout is taxed each year as pension. Taking corpus out cuts the monthly payout for life in the same proportion, so compare both before you "
  "choose.",
  tl=["ups-retirement-payout-checker", "pension-scheme-exit-tax-checker"],
  alt=["ups lump sum calculation", "ups corpus withdrawal 60 percent", "ups pension reduced if i withdraw"],
  kw="one tenth six months corpus withdrawal monthly payout", s=["itd"], ck="2026-12-27")
Q("unpaid-rent-vacancy", "invest", "My tenant did not pay rent, or the flat was empty. Do I still pay tax?",
  "If the flat was let but empty for part of the year and the rent is lower for that reason, only the rent received or owed counts (section 21 "
  "of the Income-tax Act, 2025, old 23). Unpaid rent is left out only if every condition in rule 21 is met: a genuine tenancy, the tenant gone "
  "or being made to leave, no other property of yours let to them, reasonable steps to sue unless that would be futile, and the rent shown to "
  "be lost. A tenant who is only late is not enough. Rent recovered later is taxed in the year you get it, less 30%.",
  tl=["vacancy-and-unpaid-rent-checker", "rental-income-tax-calculator"],
  alt=["tenant will not pay rent", "tenant not paying rent tax", "vacant flat tax", "tenant left without paying rent"],
  kw="unpaid tenant default vacant vacancy empty flat months annual value rule 21 23", s=["itd"], ck="2026-12-27")
# ---- END round-83 ask-batch
# ---- BEGIN round-84 gig-worker-earnings-calculator, shop-price-margin-calculator (everyday money; the visitor's own figures)
Q("gig-real-earning", "business", "How much do I really earn from delivery or cab-app work after petrol?",
  "Take one month. Add what the apps paid you and your tips, then take off petrol, repairs, vehicle rent or EMI, app fees and your phone. Divide by all "
  "the hours you were out, waiting included. The calculator does this with your figures and shows what to set aside for income tax, if any.",
  tl=["gig-worker-earnings-calculator", "vehicle-total-cost-of-ownership"],
  alt=["delivery boy real earning after petrol", "delivery partner earning per hour", "cab driver real income after fuel", "gig worker earning calculator",
       "rider petrol kharcha ke baad kamai", "is food delivery work worth it"],
  kw="gig worker delivery rider cab driver bike taxi app earning hour petrol fuel emi platform", s=["itd"], ck="2026-12-27")
Q("shop-selling-price", "business", "What price should I sell my product at to make a profit?",
  "Start with what one unit costs you, then leave room for the platform fee, any flat fee and the margin you want, and add GST if you charge it. Margin is "
  "profit as a share of the price; markup is profit as a share of the cost, so the same profit gives two different figures. The calculator finds the price and "
  "how many you must sell to cover your monthly costs.",
  tl=["shop-price-margin-calculator", "gst-calculator"],
  alt=["selling price for my product", "margin vs markup", "break even units calculator", "price after marketplace commission", "profit margin calculator shop",
       "dukan me kitne ka bechu"],
  kw="shop selling price margin markup break-even units product commission profit seller", s=["gst"], ck="2026-12-27")
# ---- END round-84 gig-worker-earnings-calculator, shop-price-margin-calculator
# ---- BEGIN round-84 personal-loan-true-cost-calculator, credit-card-minimum-due-calculator (everyday money: no tax rule)
Q("loan-true-cost", "misc", "What is the real interest rate on my loan app or no-cost EMI?",
  "Compare what you really get with what you pay back. Take the fees, GST on them and insurance off the loan first, then find the yearly rate that "
  "fits your instalments. On a no-cost EMI, a cash discount you give up is interest too. Type your own numbers into the calculator to see the true rate.",
  tl=["personal-loan-true-cost-calculator", "flat-vs-reducing-rate-calculator", "emi-calculator"],
  alt=["loan app real interest", "7 day loan app interest", "is no cost emi really free", "no cost emi hidden charges", "true apr of personal loan", "processing fee effect on interest rate"],
  kw="loan app personal instant no-cost emi true real apr interest rate processing fee hidden charges discount", s=["rbi"], ck="2026-12-27")
Q("card-minimum-due", "misc", "I pay only the minimum due on my credit card. When will it end?",
  "It can take many years, because most of the minimum goes on interest and the minimum shrinks as the debt falls. Paying the same amount every month "
  "ends it much sooner. Enter your balance, monthly rate and minimum from your statement to see how long it takes and what it costs.",
  tl=["credit-card-minimum-due-calculator", "personal-loan-true-cost-calculator", "credit-card-reward-calculator"],
  alt=["credit card minimum due", "paying only minimum amount due", "how long to clear credit card debt", "credit card payoff calculator", "credit card interest per month"],
  kw="credit card minimum amount due balance debt payoff interest finance charges clear months", s=["rbi"], ck="2026-12-27")
# ---- END round-84 personal-loan-true-cost-calculator, credit-card-minimum-due-calculator
# ---- BEGIN round-84 debt-payoff-planner, monthly-interest-rate-converter (sums only, no rates or rules)
Q("which-loan-first", "misc", "I have more than one loan. Which loan should I close first?",
  "Closing the loan with the highest rate first saves the most interest. Keep paying every EMI, and put all your spare money on that loan. When it "
  "ends, move its EMI to the next one. Starting with the smallest loan can cost more, but you may finish one sooner. Ask about any charge for closing early.",
  tl=["debt-payoff-planner", "home-loan-prepayment-calculator", "emi-calculator"],
  alt=["which loan should i close first", "debt snowball or avalanche", "how to become debt free", "clear multiple loans faster"],
  kw="debt payoff loans close first order snowball avalanche spare money debt-free", s=["rbi"], ck="2026-12-27")
Q("monthly-interest-meaning", "misc", "What does 2 rupees per month interest mean in a year?",
  "It usually means ₹2 a month on every ₹100 you borrow: 2% a month, or 24% a year. If unpaid interest is added to the loan each month, it works out "
  "to 26.82% a year. A flat rate also costs more than it sounds, because interest is charged on the full loan even after you repay part of it.",
  tl=["monthly-interest-rate-converter", "flat-vs-reducing-rate-calculator", "debt-payoff-planner"],
  alt=["2 rupees interest per month", "2 rupees per hundred per month", "convert monthly interest to yearly", "daily interest rate to yearly"],
  kw="rupees per hundred month interest yearly rate daily paise simple compound byaj", s=["rbi"], ck="2026-12-27")
# ---- END round-84 debt-payoff-planner, monthly-interest-rate-converter
# ---- BEGIN round-84 flat-area-price-comparer, rent-split-and-shared-expense-calculator (everyday money, no tax rule)
Q("flat-carpet-price", "money", "Carpet area or super built-up area: which flat is cheaper?",
  "Compare them on carpet area, the space inside the flat that you can use. For each flat add the price, any GST, parking and other charges, "
  "stamp duty and registration, then divide by the carpet area. The lower figure gives you more space for the money. A low rate quoted on super "
  "built-up area can turn out dearer.",
  tl=["flat-area-price-comparer", "rent-vs-buy-calculator"],
  alt=["carpet area vs super built up area", "which flat is cheaper", "price per sq ft carpet area", "compare two flats", "loading on carpet area"],
  kw="flat apartment carpet super built-up area loading price sq ft square foot compare cheaper", s=["itd"], ck="2026-12-27")
Q("split-rent-flatmates", "money", "How do we split rent and bills between flatmates?",
  "A common way is rent by room size, electricity and food by the days each person stayed, and Wi-Fi equally. Take what each person has paid "
  "from their fair share: whoever has paid less pays whoever has paid more. What you agreed together comes first.",
  tl=["rent-split-and-shared-expense-calculator", "hra-calculator"],
  alt=["split rent with roommates", "split bills with flatmates", "who owes whom flat expenses", "divide rent by room size", "settle up shared expenses"],
  kw="split divide share rent bills flatmates roommates room size days settle owe expenses", s=["itd"], ck="2026-12-27")
# ---- END round-84 flat-area-price-comparer, rent-split-and-shared-expense-calculator
# ---- BEGIN round-84 household-budget-planner, fd-break-or-loan-calculator
Q("household-budget", "misc", "My salary finishes before the month ends. How do I make a household budget?",
  "Write down what comes home, then sort what goes out into needs (rent, EMIs, food, fees), wants (eating out, shopping) and saving. What is left, or "
  "short, tells you how much to change. The planner does the sum, warns you if fixed costs pass a mark you set, and gives you a plan to print. Your "
  "figures stay in your browser.",
  tl=["household-budget-planner", "emergency-fund-calculator"],
  alt=["salary khatam ho jaata hai", "monthly budget planner", "ghar ka budget kaise banaye", "50 30 20 budget", "where does my salary go"],
  kw="budget household monthly expenses needs wants kharcha surplus shortfall plan", s=["rbi"], ck="2026-12-27")
Q("fd-break-or-loan", "misc", "Should I break my FD or take a loan against it?",
  "Compare two costs up to the day you can put the money back. Breaking costs the penalty and the interest you give up. A loan costs its interest and "
  "any fee, while the FD carries on. A loan often costs less for a short need, and breaking for a longer one. Ask your bank for its penalty and loan "
  "rate, and enter them in the calculator.",
  tl=["fd-break-or-loan-calculator", "fd-rd-calculator"],
  alt=["break fd or loan", "premature withdrawal of fd penalty", "loan against fd or break fd", "fd todna chahiye ya loan", "overdraft against fixed deposit"],
  kw="fd fixed deposit break premature penalty loan against overdraft ppf loan policy loan", s=["rbi"], ck="2026-12-27")
# ---- END round-84 household-budget-planner, fd-break-or-loan-calculator
# ---- BEGIN round-85 pf-withdrawal-eligibility-checker, retiree-monthly-income-planner
Q("pf-withdraw-how-much", "misc", "How much PF can I withdraw for marriage, a house, illness or job loss?",
  "After 12 months as a member you can ask for up to 75% of the balance, counting your share, your employer’s and the interest; 25% stays. If you lose "
  "your job, the rest can come out after 12 months. On 19 November 2026 the EPF board approved keeping back only 10% and a wait of 2 months. We could "
  "not confirm that is in force yet, so check on EPFO’s member site.",
  tl=["pf-withdrawal-eligibility-checker", "epf-withdrawal-tax-calculator"],
  alt=["how much pf can i withdraw for marriage", "pf kitna nikal sakte hain", "pf withdrawal after leaving job", "pf advance for house", "pf minimum balance 25 or 10 percent"],
  kw="pf epf withdraw advance marriage house illness education job loss minimum balance nikalna", s=["epfo"], ck="2026-12-27")
Q("retiree-monthly-income", "misc", "How much monthly income will my retirement money give?",
  "It depends on how you split it. SCSS pays every three months, the post office monthly scheme pays every month, RBI bonds pay twice a year and an FD pays as you "
  "arrange. Each has its own limit, and the interest is taxed. Enter your own split in the planner to see each month’s income after tax.",
  tl=["retiree-monthly-income-planner", "scss-calculator"],
  alt=["invest 30 lakh monthly income after retirement", "monthly income from retirement money", "retirement ke baad monthly income", "senior citizen monthly income plan"],
  kw="retire retirement monthly income senior invest lakh scss pomis post office bonds fd split", s=["nsi"], ck="2026-12-27")
# ---- END round-85 pf-withdrawal-eligibility-checker, retiree-monthly-income-planner
# ---- BEGIN round-85 eps-pension-calculator, edli-death-insurance-calculator (from PIB releases; the 2026 scheme texts not read)
Q("eps-pension", "salary", "How much PF pension will I get each month?",
  "The published formula is your average basic pay over the last 60 months × your years in the pension scheme ÷ 70. You need at least 10 years, and the "
  "pension normally starts at 58. With fewer years you get a lump sum instead. Pay counts only up to a limit, and we could not confirm how the 2026 scheme "
  "values years after 17 September 2026, so the calculator shows both figures.",
  tl=["eps-pension-calculator", "epf-calculator"],
  alt=["eps pension kitni milegi", "pf pension calculator", "eps 95 pension formula", "early pf pension at 50", "pension after 10 years of pf", "eps withdrawal under 10 years"],
  kw="eps pension employees pension scheme pf pensionable salary service early 58 50 lump sum", s=["epfo"], ck="2026-12-27")
Q("edli-insurance", "family", "A PF member died. How much insurance can the family claim?",
  "A PF account comes with life insurance called EDLI. For a member who died in service after 12 months of unbroken PF service, government releases put it "
  "between ₹2.5 lakh and ₹7 lakh for deaths from 28 April 2021. The family also claims the PF balance and a monthly pension. EPFO decides the exact amount.",
  tl=["edli-death-insurance-calculator", "death-benefits-to-family-tax-sorter"],
  alt=["edli insurance amount", "pf member died how much insurance", "pf death claim nominee", "pf death insurance 7 lakh", "pf account holder death insurance"],
  kw="edli insurance death pf member nominee family claim lump sum", s=["epfo"], ck="2026-12-27")
# ---- END round-85 eps-pension-calculator, edli-death-insurance-calculator
# ---- BEGIN round-85 gold-loan-calculator, failed-transaction-compensation-calculator
Q("gold-loan", "misc", "How much loan can I get on my gold?",
  "It depends on the value of the gold itself, without stones. For personal use, RBI lets a lender give up to 85% of that value when your gold loans come "
  "to ₹2.5 lakh or less, 80% up to ₹5 lakh and 75% above that. If you repay everything at the end, the interest counts inside the limit too. Lenders may "
  "give less. Enter the weight, purity and the lender’s price in the calculator to see your figure and what you repay.",
  tl=["gold-loan-calculator", "personal-loan-true-cost-calculator"],
  alt=["gold loan per gram", "sone par kitna loan milega", "gold loan ltv limit", "sona girvi rakh kar loan", "what if gold price falls on my gold loan"],
  kw="gold loan jewellery ornaments ltv pledge bullet emi auction girvi", s=["rbi"], ck="2026-12-27")
Q("failed-payment", "misc", "Money was debited but my UPI or ATM payment failed. When will it come back?",
  "For a UPI or IMPS transfer to a person, by the next day. For an ATM, a shop or an online card payment, within 5 days. After that RBI’s rule makes ₹100 due for "
  "each day of delay, and the bank should pay it without being asked. For a transfer it may go to the person who should have got the money. The calculator gives you "
  "the date, the amount and a complaint to copy.",
  tl=["failed-transaction-compensation-calculator"],
  alt=["upi failed money debited", "atm cash not dispensed but debited", "paisa kat gaya payment fail", "100 rupees per day compensation bank", "imps money not credited"],
  kw="failed transaction upi atm imps card debited not credited refund compensation reversal complaint ombudsman", s=["rbi"], ck="2026-12-27")
# ---- END round-85 gold-loan-calculator, failed-transaction-compensation-calculator
# ---- BEGIN round-85 overtime-and-per-day-salary-calculator, statutory-bonus-calculator
Q("overtime-pay", "salary", "How much overtime should I get, and how much is cut for unpaid leave?",
  "Divide your monthly pay by the days your employer uses (often 26 or 30), then by your normal hours. Overtime is at least twice that hourly "
  "pay under section 14 of the Code on Wages, 2019. For unpaid leave, the cut can’t be a bigger share of your pay than the share of working time you "
  "missed (section 20). State rules and who is covered differ, so check yours.",
  tl=["overtime-and-per-day-salary-calculator", "in-hand-salary-calculator"],
  alt=["overtime kitna banta hai", "one day salary calculation", "loss of pay calculation", "salary cut for leave", "26 days or 30 days salary", "double overtime rate"],
  kw="overtime extra hours per day salary hourly lop loss of pay leave cut half day part month", s=["indiacode"], ck="2026-12-27")
Q("statutory-bonus", "salary", "How much Diwali or yearly bonus must my employer give me?",
  "If the bonus law covers you, at least 8.33% of your wages for the year and at most 20%. It covers places with 20 or more people, if you "
  "worked at least 30 days in the year and your wages are within a limit the government fixes. We have not confirmed today’s limit, so "
  "ask HR. The bonus is due within eight months of the year’s end: 30 November (Code on Wages, 2019, sections 26, 39 and 41).",
  tl=["statutory-bonus-calculator", "bonus-tax-calculator"],
  alt=["diwali bonus kitna milega", "minimum bonus 8.33", "payment of bonus act eligibility", "employer not paying bonus", "last date for bonus payment"],
  kw="statutory bonus diwali puja yearly annual minimum 8.33 20 percent eligibility wages code", s=["indiacode"], ck="2026-12-27")
# ---- END round-85 overtime-and-per-day-salary-calculator, statutory-bonus-calculator
# ---- BEGIN round-85 online-fraud-money-back-checker, cheque-bounce-timeline (RBI directions; Negotiable Instruments Act, 1881)
Q("fraud-money-back", "misc", "Money was taken from my account by fraud. Will the bank return it?",
  "First call your bank, then the cybercrime helpline 1930, and report it at cybercrime.gov.in. Under the Reserve Bank’s rules the bank bears the loss if it was at "
  "fault, or if nobody on either side was and you told it in time: five calendar days for payments from 1 January 2027, three working days before that. If you shared a "
  "code, the loss is yours until you tell the bank, but a small loss from 2027 may get a one-time payment. Never share an OTP or PIN with anyone who offers help.",
  tl=["online-fraud-money-back-checker", "tax-message-scam-checker"],
  alt=["money cut by fraud will bank refund", "upi fraud money back", "online fraud ka paisa wapas", "otp fraud refund from bank", "digital arrest money back"],
  kw="fraud scam cyber 1930 bank refund upi otp unauthorised transaction stolen money compensation liability", s=["rbi"], ck="2026-12-27")
Q("cheque-bounce-dates", "misc", "My cheque bounced. What do I do, and by when?",
  "Give the person who wrote it a written notice within 30 days of the bank telling you. They then have 15 days from getting the notice to pay in full. If they do not, "
  "a written complaint is due within one month, counted from the day after those 15 days (sections 138 and 142 of the Negotiable Instruments Act, 1881). See a lawyer early.",
  tl=["cheque-bounce-timeline", "family-loan-note-generator"],
  alt=["cheque bounce notice time limit", "cheque bounce ho gaya kya kare", "section 138 notice days", "cheque returned insufficient funds", "last date for cheque bounce case"],
  kw="cheque check bounce bounced dishonour return memo notice 138 15 days 30 days complaint court", s=["rbi"], ck="2026-12-27")
# ---- END round-85 online-fraud-money-back-checker, cheque-bounce-timeline
# ---- BEGIN round-86 8th-pay-commission-salary-estimator, central-pension-da-calculator (PIB releases read 27 December 2026)
SRC["pib"] = ("Press Information Bureau", "https://www.pib.gov.in/")
Q("pay-commission-8", "salary", "How much will my salary be after the 8th Pay Commission?",
  "Nobody can say yet. The Commission has been set up and its terms approved, but as of 27 December 2026 we found no official fitment factor, start date or "
  "report on the Press Information Bureau site. The calculator is a what-if: you type your own guess of the factor and DA, and it shows the pay, arrears and tax.",
  tl=["8th-pay-commission-salary-estimator", "salary-arrears-relief-calculator"],
  alt=["8th pay commission salary", "8th cpc fitment factor", "8th pay commission kab lagega", "8th pay commission arrears", "new basic pay after pay commission"],
  kw="8th eighth pay commission cpc fitment factor central government employee salary basic arrears da merger", s=["pib"], ck="2026-12-27")
Q("central-pension-dr", "salary", "What is the DR on a central government pension now?",
  "63% of your basic pension from 1 July 2026, up from 60% (Cabinet decision of 28 October 2026). After 80 there is an extra pension of 20% to 100%, and DR is paid on that "
  "too. The calculator shows your monthly pension, any DR arrears and the tax.",
  tl=["central-pension-da-calculator", "commuted-pension-calculator"],
  alt=["dearness relief rate july 2026", "pension da arrears", "central government pension calculator", "pension kitni milegi da ke saath", "additional pension after 80 years"],
  kw="dearness relief dr da pension pensioner central government arrears 63 percent 80 years additional family pension", s=["pib"], ck="2026-12-27")
# ---- END round-86 8th-pay-commission-salary-estimator, central-pension-da-calculator
# ---- BEGIN round-86 rooftop-solar-payback-calculator, electricity-bill-calculator (subsidy from PIB releases; no tariff shipped)
SRC.setdefault("pib", ("Press Information Bureau", "https://www.pib.gov.in/"))
Q("rooftop-solar", "misc", "Is rooftop solar worth it, and is the subsidy still open?",
  "Divide what you pay by what you save on your bill. The central subsidy (PM Surya Ghar) stopped taking new applications by 18 December 2026, "
  "as the target was reached. New slots are to be announced only on the national portal, so check there first, and see if solar is worth it to "
  "you without the subsidy. The calculator shows both.",
  tl=["rooftop-solar-payback-calculator", "electricity-bill-calculator"],
  alt=["solar lagane ka kharcha aur subsidy", "pm surya ghar subsidy", "solar panel payback period", "rooftop solar subsidy closed", "muft bijli yojana"],
  kw="solar rooftop panel subsidy surya ghar muft bijli payback net metering kw", s=["pib"], ck="2026-12-27")
Q("electricity-bill", "misc", "Which appliance is raising my electricity bill?",
  "Units are watts × hours ÷ 1,000. Usually the thing that heats or cools for hours costs most: an AC, a geyser, a cooler. List what you run and copy "
  "the slab rates from your bill, and the calculator shows the cost of each and what you save by using it less or replacing it.",
  tl=["electricity-bill-calculator", "rooftop-solar-payback-calculator"],
  alt=["bijli ka bill zyada kyu", "ac electricity cost per month", "how many units does ac use", "light bill calculator", "reduce electricity bill"],
  kw="electricity bijli light bill units watts appliance ac geyser fridge slab tariff", s=["pib"], ck="2026-12-27")
# ---- END round-86 rooftop-solar-payback-calculator, electricity-bill-calculator
# ---- BEGIN round-86 scholarship-and-stipend-tax-checker, legal-heir-share-calculator (Act Schedule II; Hindu Succession Act, 1956)
Q("stipend-taxable", "misc", "Is my PhD or internship stipend taxable?",
  "It depends on the facts, not the name. A scholarship given to meet the cost of education is tax-free, with no money limit (Schedule II, Sl. No. 9 of the 2025 Act, old section 10(16)). "
  "Money paid for work, such as most internships, is taxable as salary, a fee or other income. If you must also teach or work for the payer, it is less clear. If TDS was cut, a return can bring it back.",
  br=["scholarships"], tl=["scholarship-and-stipend-tax-checker", "refund-estimator"],
  alt=["is phd stipend taxable", "internship stipend taxable or not", "is fellowship taxable", "stipend par tax lagega", "tds cut on stipend refund"],
  kw="stipend phd fellowship jrf srf internship apprentice trainee residency house job scholarship research", s=["itd"], ck="2026-12-27")
Q("no-will-heir-shares", "misc", "Father died without a will. Who gets how much?",
  "For a Hindu, Buddhist, Jain or Sikh man, his own property is divided equally between his wife, his mother and each son and daughter, married or not. The family of a child who died before him shares one part "
  "(sections 8 to 10 of the Hindu Succession Act, 1956). A will, ancestral property, another religion or a State’s own law changes this. See a lawyer before you divide anything.",
  tl=["legal-heir-share-calculator", "tax-after-a-death"],
  alt=["who are legal heirs after father death", "daughter share in father property without will", "class 1 legal heirs share", "pita ki property me beti ka hissa", "mother share in son property after death"],
  kw="legal heir heirs share intestate succession hindu will class property divide widow daughter son mother", s=["indiacode"], ck="2026-12-27")
# ---- END round-86 scholarship-and-stipend-tax-checker, legal-heir-share-calculator
# ---- BEGIN round-86 builder-delay-interest-calculator, rent-agreement-draft-maker (India Code: RERA 2016 s.18; Registration Act 1908 s.17)
Q("builder-delay-interest", "misc", "My builder has not given the flat on time. How much interest can I get?",
  "You have a choice under section 18 of the Real Estate (Regulation and Development) Act, 2016. Keep the flat and get interest for every month of delay until you "
  "get possession, or leave and get back all you paid, with interest from the day the builder received each payment. Your state’s rules set the rate. Enter it with "
  "your payments and the promised date to see both figures and a letter to copy.",
  tl=["builder-delay-interest-calculator", "home-loan-2-lakh-eligibility"],
  alt=["builder has not given flat how much interest", "rera interest for late possession", "builder ne flat nahi diya", "flat possession delay refund", "rera section 18 interest calculator"],
  kw="builder delay late flat possession rera interest refund promoter handover complaint", s=["indiacode"], ck="2026-12-27")
Q("rent-agreement-draft", "misc", "How do I write a rent agreement, and must it be registered?",
  "Write down the home, the rent, the deposit, the length, the notice and any increase, and have a lawyer check it. Section 17 of the Registration Act, 1908 says a lease "
  "for more than one year must be registered, and so must one that runs year to year or has a yearly rent. For a shorter one your state may still ask for "
  "registration, and it sets the stamp duty. The draft maker gives you a plain draft to print. Names stay on your page.",
  tl=["rent-agreement-draft-maker", "rent-receipt-generator"],
  alt=["rent agreement format", "11 month rent agreement", "kiraya nama kaise banaye", "is rent agreement registration compulsory", "house rental agreement draft"],
  kw="rent agreement rental lease draft format tenant owner landlord deposit notice registration stamp 11 months", s=["indiacode"], ck="2026-12-27")
# ---- END round-86 builder-delay-interest-calculator, rent-agreement-draft-maker
# ---- BEGIN round-86 health-claim-shortfall-calculator, insurance-surrender-or-continue-calculator
Q("health-claim-cut", "misc", "Why did my health insurance pay less than the hospital bill?",
  "Common reasons are a room rent limit, a proportionate cut in doctor and surgery charges because the room cost more than that limit, a co-pay, a "
  "deductible, a limit for the treatment, and items the policy does not cover. Your policy’s wording decides. The calculator shows each cut in "
  "rupees. If one looks wrong, ask the insurer for the policy clause in writing.",
  tl=["health-claim-shortfall-calculator", "health-insurance-cover-calculator"],
  alt=["insurance paid less than bill", "mediclaim ka paisa kam mila", "room rent proportionate deduction", "co-pay in health insurance", "health claim partly settled", "non payable items in claim"],
  kw="health insurance mediclaim claim cut short deduction room rent copay sub-limit deductible hospital bill", s=["pib"], ck="2026-12-27")
Q("stop-life-policy", "misc", "Should I stop my LIC endowment policy or keep paying?",
  "Only you can decide, but you can compare the numbers. Ask your insurer for the surrender value, the paid-up amount and the maturity amount. Then "
  "set the maturity amount against what the surrender value and the premiums left could grow to elsewhere. If you surrender, your life "
  "cover ends, so count the cost of new cover. A policy that is not market-linked and has a surrender value stays in force for a smaller paid-up amount if you "
  "stop paying (section 113 of the Insurance Act, 1938).",
  tl=["insurance-surrender-or-continue-calculator", "life-insurance-cover-calculator"],
  alt=["lic policy band kare ya nahi", "surrender lic policy or continue", "paid up or surrender policy", "is endowment policy worth it", "surrender value loss"],
  kw="surrender stop close lic endowment money back policy paid-up maturity premium return", s=["indiacode"], ck="2026-12-27")
# ---- END round-86 health-claim-shortfall-calculator, insurance-surrender-or-continue-calculator
# ---- BEGIN round-87 stamp-duty-registration-calculator, udyam-msme-category-checker (no state rates; limits read on RBI and PIB)
Q("registry-charges", "misc", "How much will the registry of my flat cost?",
  "Stamp duty and a registration fee, at your state’s rates, on the price or the circle value, often the higher. Many states also have a lower rate for women or an upper limit "
  "on the fee. Copy the rates from your state’s registration department website into the calculator to see the charges and the total cash you need. Any TDS comes out of the price, not on top.",
  tl=["stamp-duty-registration-calculator", "property-purchase-tds-calculator"],
  alt=["stamp duty and registration charges", "registry charges for my flat", "registry ka kharcha kitna", "stamp duty calculator", "total cash needed to buy flat"],
  kw="stamp duty registration registry charges fee sale deed flat house plot circle rate woman buyer", s=["indiacode"], ck="2026-12-27")
Q("msme-class", "misc", "Is my business micro, small or medium?",
  "Micro: investment in machinery and equipment up to ₹2.5 crore and turnover up to ₹10 crore. Small: up to ₹25 crore and ₹100 crore. Medium: up to ₹125 crore and ₹500 crore. "
  "You must be within both limits, and exports are left out of turnover. These limits apply from 1 April 2025. Your Udyam certificate shows your official class.",
  tl=["udyam-msme-category-checker", "msme-payment-tracker"],
  alt=["am i micro or small enterprise", "msme limit 2025", "msme turnover limit", "udyam category check", "benefits of udyam registration"],
  kw="msme udyam micro small medium enterprise class category investment turnover limit benefit", s=["rbi", "pib"], ck="2026-12-27")
# ---- END round-87 stamp-duty-registration-calculator, udyam-msme-category-checker
# ---- BEGIN round-87 minimum-wage-checker, gst-calculator bill
Q("below-minimum-wage", "salary", "Am I paid below the minimum wage, and what can I do?",
  "No employer may pay less than the minimum wage fixed for your work (section 5, Code on Wages, 2019). Your state sets the rate for most jobs. Find the latest "
  "list from your labour department, then compare it with your basic pay and DA. If you are short, ask your employer in writing, then go to the labour office. "
  "A claim is normally filed within three years.",
  tl=["minimum-wage-checker", "overtime-and-per-day-salary-calculator"],
  alt=["paid less than minimum wage", "minimum wage se kam salary", "nyuntam vetan kitna hai", "employer not paying minimum wage", "minimum wage complaint letter"],
  kw="minimum wage wages floor unskilled skilled underpaid low pay labour office shortfall", s=["indiacode"], ck="2026-12-27")
# ---- END round-87 minimum-wage-checker, gst-calculator bill
# ---- BEGIN round-87 gst-late-fee-interest-calculator, ews-obc-creamy-layer-checker
Q("gst-late-fee", "business", "I filed GSTR-3B late. How much late fee and interest do I pay?",
  "The late fee is ₹50 a day, or ₹20 a day for a nil return. It stops at ₹2,000 if your turnover was up to ₹1.5 crore, ₹5,000 up to ₹5 crore and ₹10,000 above that, or ₹500 for a nil "
  "return. Interest is 18% a year on the tax you paid in cash (sections 47 and 50 of the CGST Act and their notifications). The GST Council has recommended a waiver for small "
  "businesses that file within the same month, so check the GST portal.",
  tl=["gst-late-fee-interest-calculator", "gst-due-dates"],
  alt=["gstr-3b late fee", "gst return late penalty", "gst late fee kitni lagegi", "gst interest on late payment", "nil gst return late fee", "gstr-1 late fee"],
  kw="gst late fee interest penalty gstr-3b gstr-1 gstr-4 nil return delay days 18 percent", s=["gst"], ck="2026-12-27")
Q("ews-obc-ncl", "misc", "Am I eligible for EWS or OBC non-creamy layer?",
  "For central jobs and colleges, EWS needs family income below ₹8 lakh, no cover under the SC, ST or OBC quota, and property under set limits, such as 5 acres of farm land or a 1,000 sq ft flat. "
  "For OBC, your parents’ posts, income and land decide. The checker shows a likely answer test by test. The officer who issues the certificate decides, and state lists differ.",
  tl=["ews-obc-creamy-layer-checker", "income-proof-pack"],
  alt=["ews eligibility check", "obc creamy layer or non creamy layer", "ews certificate income limit", "am i in creamy layer", "ews ke liye kaun eligible hai", "ncl certificate eligibility"],
  kw="ews obc creamy layer non ncl certificate reservation quota 8 lakh family income land flat plot", s=["pib"], ck="2026-12-27")
# ---- END round-87 gst-late-fee-interest-calculator, ews-obc-creamy-layer-checker
# ---- BEGIN round-87 in-hand-salary-calculator (short month), compare-job-offers (money left)
Q("short-month-net-pay", "salary", "How much salary will I get this month after unpaid leave, or if I joined mid-month?",
  "Your fixed pay falls by the days not paid, divided by the days your employer counts in a month. PF falls with it, and tax is worked out again for the "
  "whole year. Enter your CTC in the in-hand salary calculator, then open ‘This month: unpaid leave, or you just joined’.",
  tl=["in-hand-salary-calculator", "overtime-and-per-day-salary-calculator"],
  alt=["salary this month with unpaid leave", "in hand salary after loss of pay", "first month salary joined mid month", "is mahine kitni salary aayegi"],
  kw="this month net bank salary unpaid leave lop joined joining first month prorated", s=["itd"], ck="2026-12-27")
Q("offer-money-left", "salary", "Which job offer leaves more money after rent and travel?",
  "Take each offer’s monthly cash after tax and subtract the rent and travel in that city. A smaller salary in a cheaper city can leave more. The job offer "
  "calculator also counts a notice buyout and a joining bonus you may have to pay back. How tax treats money you pay back is not clear in the Act, so ask first.",
  tl=["compare-job-offers", "joining-and-exit-payment-head-checker"],
  alt=["bengaluru 18 lpa vs indore 14 lpa", "notice period buyout new employer", "joining bonus clawback", "salary compare after rent"],
  kw="offer city rent commute travel notice buyout clawback joining bonus pay back money left", s=["itd"], ck="2026-12-27")
# ---- END round-87 in-hand-salary-calculator, compare-job-offers
# ---- BEGIN round-88 life-insurance-cover-calculator (current policies), sip-calculator (pause)
Q("policies-against-term", "misc", "Is the life cover in my endowment policies enough, or do I need a term plan?",
  "Add up the sum assured on your policies and set it against what your family would need. The calculator shows the cover still missing, and the yearly "
  "premium for each ₹1 lakh of cover on each policy next to a term plan quote you enter. An endowment premium also pays for savings that come back at "
  "maturity, so the two prices do not buy the same thing.",
  tl=["life-insurance-cover-calculator", "insurance-surrender-or-continue-calculator"],
  alt=["compare term plan with my endowment policy", "term plan vs endowment policy", "premium per lakh of cover", "is my lic cover enough", "lic ka cover kaafi hai kya"],
  kw="compare term endowment lic policies cover gap premium per lakh sum assured enough", s=["itd"], ck="2026-12-27")
Q("sip-pause", "invest", "What happens if I stop or skip my SIP for a year?",
  "The units you already hold stay invested. You lose the instalments you skip and the growth they would have earned by the end, so an early pause costs "
  "more than a late one. The calculator shows the difference at a return you assume, before and after tax and in today’s money. Ask your fund house or "
  "platform how long a pause it allows.",
  tl=["sip-calculator", "household-budget-planner"],
  alt=["pause sip for a year", "stop sip for some months", "skip sip instalment loss", "sip band karne se kya hoga", "sip rok du to kitna nuksan"],
  kw="sip pause stop skip miss instalment year months loss difference", s=["itd"], ck="2026-12-27")
# ---- END round-88 life-insurance-cover-calculator (current policies), sip-calculator (pause)
# ---- BEGIN round-88 gratuity-calculator (fixed term), epf-calculator (ceiling before and after)
from tools.schemes_retire import EPF  # noqa: E402
Q("fixed-term-gratuity", "salary", "Do I get gratuity on a fixed-term contract of one year?",
  "Yes, when a contract of a year or more runs to its end: the five-year wait does not apply, and part years count in proportion. For a contract under one "
  "year it is not settled: the Code on Social Security names no one-year minimum, but government press notes say one year. The gratuity calculator shows both.",
  tl=["gratuity-calculator", "full-and-final-settlement-calculator"],
  alt=["fixed term contract gratuity", "contract employee 1 year gratuity", "gratuity after one year labour code", "gratuity less than 5 years contract"],
  kw="gratuity fixed term contract one year pro rata labour code", s=["indiacode", "pib"], ck="2026-12-27")
Q("pf-ceiling-change", "salary", f"How much more PF is cut after the new {EPF['ceil']:,} wage ceiling?",
  f"If your PF was paid on ₹{EPF['old_ceil']:,} only and your basic is ₹{EPF['ceil']:,} or more, your own cut goes from ₹1,800 to ₹3,000 a month from {EPF['ceil_from']}. If PF was "
  "already on your full basic, your pay in hand stays the same. How it changes the pension is not confirmed. The EPF calculator shows before and after.",
  tl=["epf-calculator", "eps-pension-calculator"],
  alt=[f"pf wage ceiling {EPF['ceil']} take home", f"pf limit {EPF['old_ceil']} to {EPF['ceil']} effect on salary", "why is my pf deduction higher", "new pf ceiling in hand salary"],
  kw=f"pf epf wage ceiling {EPF['ceil']} {EPF['old_ceil']} deduction increase take home", s=["pib"], ck="2026-12-27")
# ---- END round-88 gratuity-calculator, epf-calculator
# ---- BEGIN round-88 Ask coverage (F1) and gold-tax-calculator (D48). Every fact is from the calculator's own page and its VERIFY.md row.
_D88 = "2026-12-27"
Q("jeweller-old-gold", "invest", "What will a jeweller pay me for old gold?",
  "Usually the value of the gold inside the piece, less a deduction. Multiply the grams of gold, without stones, by the day’s price for pure gold and by the purity (22 carat is 22 parts in 24), "
  "then take off the jeweller’s deduction. Each jeweller sets its own price. Selling or swapping old jewellery is a sale, so any gain is taxable.",
  tl=["gold-tax-calculator", "gold-loan-calculator"], alt=["old gold exchange value", "purana sona bechne par kitna milega", "how much for my old jewellery", "jeweller deduction on old gold"],
  kw="jeweller jewellery old gold exchange swap purity carat gram melting deduction", s=["itd"], ck=_D88)
Q("crypto-tds-missing", "invest", "Is all the 1% TDS on my crypto sales in my tax statement?",
  "Compare the exchange’s TDS report with Form 26AS, date by date, and check the PAN it holds for you. The payer deducts 1% of the sale value, even if you sold at a loss, and swaps "
  "count too. No TDS is due while one payer’s total for the year is within ₹10,000 (₹50,000 for some individual payers). It is a credit: any excess comes back when you file.",
  tl=["crypto-tds-credit-reconciler", "crypto-tax-calculator"], alt=["crypto tds not showing in 26as", "match crypto tds with 26as", "crypto exchange tds credit missing", "194s tds credit"],
  kw="crypto 1 percent tds credit 26as exchange report match missing", s=["itd"], ck=_D88)
Q("nri-tax-on-indian-income", "nri", "How much tax does an NRI pay on income in India?",
  "Slab rates on Indian income, but without some benefits residents get: no section 156 rebate (old 87A), no higher exemption at 60 or 80, and no unused basic exemption against gains taxed at special rates. "
  "TDS is often more than the real tax, so file a return to get the difference back. NRE interest is not taxed while you are a non-resident.",
  tl=["nri-income-tax-calculator", "residential-status-calculator"], alt=["nri tax bill", "nri tax calculation on indian income", "nri refund of tds"],
  kw="nri non-resident indian income tax work out refund slab", s=["itd"], ck=_D88)
Q("pf-not-deposited", "salary", "My PF was cut from salary but is missing in my EPF passbook. What can I do?",
  "Match each payslip with the passbook, month by month. A month with nothing followed by two credits usually means a late deposit. A month missing for good may not have been deposited, or went to "
  "another member ID. Ask payroll for the challan details of that month. The page makes an evidence sheet and letters you can send.",
  tl=["epf-passbook-reconciler", "salary-credit-reconciler"], alt=["employer not depositing pf", "pf deducted but not deposited", "epf passbook month missing", "company pf jama nahi kar rahi"],
  kw="epf pf passbook employer deposit missing late short month payslip uan", s=["epfo"], ck=_D88)
Q("tax-challan-mistake", "filing", "I paid income tax under the wrong year or head. How do I correct the challan?",
  "The e-filing portal lets you correct the assessment year, the tax head and the type of payment, once for each challan, if the challan is not yet used. Check the current time limit on the portal. "
  "The PAN is not on its list, so ask your Assessing Officer about that. If you paid twice, claim every challan in your return and the excess is refunded.",
  tl=["wrong-tax-payment-fixer", "advance-tax-payment-log"], alt=["challan correction", "tax paid in wrong assessment year", "paid tax twice", "tax paid on wrong pan", "galat challan bhar diya"],
  kw="challan correction wrong assessment year head minor pan paid twice double payment", s=["efile"], ck=_D88)
Q("upi-credits-turnover", "biz", "Do all my UPI credits count as business turnover?",
  "No. Customer payments and payment gateway settlements count, at the full amount billed. Family money, gifts, loans, refunds and transfers between your own accounts do not, but keep a note of who sent them and why. "
  "Then compare your total sales with the GST registration and presumptive scheme limits.",
  tl=["upi-turnover-checker", "gst-registration-checker"], alt=["is upi money counted as turnover", "upi transactions gst notice", "upi se aaya paisa turnover hai kya", "google pay business income limit"],
  kw="upi credits turnover sales gst shop bank statement tag", s=["itd", "gst"], ck=_D88)
Q("buy-office-laptop", "salary", "I am buying my office laptop from my employer. Is it taxed?",
  "It can be. The taxable perk is what your employer paid, less wear and tear for each completed year of use, less what you pay. Wear and tear is 50% a year for computers and electronics and 20% for a car, both on the "
  "reducing balance, and 10% of cost for other things (rule 15 of the Income-tax Rules, 2026). It is taxed as salary in both regimes.",
  tl=["employer-asset-perquisite-calculator", "company-car-perquisite-calculator"], alt=["buy company laptop when leaving job", "employer sold asset to employee tax", "employer furniture at home perquisite", "purchase of old office laptop tax"],
  kw="employer asset laptop furniture sold transfer employee perquisite wear and tear", s=["itd"], ck=_D88)
Q("employer-pays-home-bills", "salary", "My employer pays my gardener, club or credit card bills. Is that taxed?",
  "Usually yes, as salary: what your employer pays, less what you pay back. Club and card spending wholly for work is left out if details are kept and your employer certifies it. If the staff or the utility "
  "connection is your employer’s, this site reads the rules as taxing you only if you are a director, hold 20% or more of the votes, or have a money salary over ₹4 lakh.",
  tl=["household-perks-perquisite-calculator"], alt=["domestic servant perquisite", "club membership perquisite", "company credit card perquisite tax", "employer pays electricity gas water"],
  kw="gardener watchman sweeper servant club credit card gas water employer pays perquisite", s=["itd"], ck=_D88)
Q("keep-purchase-proof", "invest", "I just bought a flat, land or gold. Which papers should I keep for when I sell?",
  "Keep proof of the price, the buying costs and every payment. The tax on a sale depends on your cost, and a cost you cannot prove may not be allowed. Note the stamp duty value too: buying well below it can be "
  "taxed in the year you buy. Record it all now, while the papers are easy to get.",
  tl=["future-sale-proof-file", "property-capital-gains-calculator"], alt=["documents to keep after buying property", "proof of cost for future sale", "bought a flat which bills to keep"],
  kw="proof papers bills receipts keep bought flat land gold unlisted cost record future sale", s=["itd"], ck=_D88)
Q("asset-into-stock", "biz", "I turned my land into stock of my business. When is it taxed?",
  "In the year you sell the stock, not the year you convert it (section 67(6), old 45(2)). The gain up to the conversion date is a capital gain, on the market value that day less your cost. The rest is business income at your slab rates.",
  tl=["stock-conversion-gain-calculator"], alt=["conversion of capital asset into stock in trade", "capital asset to stock-in-trade", "45(2) conversion", "plot converted to business stock"],
  kw="convert conversion capital asset stock-in-trade investment inventory fair market value", s=["itd"], ck=_D88)
Q("tds-rent-nri-owner", "nri", "My landlord is an NRI. How much TDS do I deduct on the rent?",
  "In most cases 31.2% of every payment, with no minimum limit (section 393(2) of the Income-tax Act, 2025, old 195). The 2% rate for resident landlords does not apply. You need a TAN. Deposit it by the 7th of the next month (30 April for March) "
  "and file Form 144 each quarter. The landlord can apply in Form 128 for a lower rate.",
  tl=["rent-to-nri-landlord-tds-calculator"], alt=["tds on rent paid to nri", "nri landlord tds rate", "rent to nri owner tan required", "nri makaan malik ko rent tds"],
  kw="nri landlord owner rent tds tenant 195 tan form 144 non-resident", s=["itd"], ck=_D88)
Q("leaving-job-papers", "salary", "I am leaving my job. Which papers and tax steps should I take care of?",
  "Before your last day, save your payslips, leave balance and exit letter, as the HR portal may close. Check the final settlement statement and that your PF account shows the exit date. If you join another company in the same tax "
  "year, give it Form No. 122 with your old salary and TDS, so it deducts the right tax. Form No. 130 comes by 15 June after the year ends.",
  tl=["job-exit-tax-desk", "full-and-final-settlement-calculator", "two-employers-tax-calculator"], alt=["resignation checklist documents", "job chodne se pehle kya karna hai", "what to collect before last working day", "form 122 after joining"],
  kw="leaving resign quit exit last day papers checklist", s=["itd"], ck=_D88)
Q("refund-kept-for-demand", "filing", "My refund was adjusted against an old tax demand. What can I do?",
  "The department can set off a refund against a demand you still owe, after telling you in writing (section 438, old 245). Reply under Pending Actions on the e-filing portal within the time your intimation gives. If you don’t answer, the portal says the demand is "
  "confirmed. If it is wrong, disagree with proof and ask for rectification of the old year. You can still do this after the refund is cut.",
  tl=["refund-adjusted-against-demand"], alt=["refund adjusted with outstanding demand", "section 245 intimation", "outstanding demand response", "refund purane demand me kat gaya"],
  kw="refund adjusted set off outstanding demand old year agree disagree 245 438", s=["itd", "efile"], ck=_D88)
Q("fee-tax-aside", "biz", "How much of each freelance fee should I keep for tax and GST?",
  "Work out the extra tax your fees add for the year, divide it by the year’s fees, and keep that share of each fee, less any TDS the client cut. If you are registered for GST, keep all the GST you charged. A flat 30% is often too much for people on the "
  "50% scheme. The page does this fee by fee.",
  tl=["freelancer-tax-set-aside", "freelancer-tax-calculator"], alt=["keep aside money for tax from each payment", "save for tax from client payment"],
  kw="freelancer set aside keep share fee gst", s=["itd"], ck=_D88)
Q("name-differs-pan-aadhaar", "filing", "My name is different on PAN and Aadhaar. Which one do I fix?",
  "Either: the e-filing portal says to correct your details in PAN or Aadhaar so that both match. We suggest fixing the one that differs from most of your other records. PAN is corrected through Protean or UTIITSL, and Aadhaar through UIDAI. "
  "Then match your bank, EPF and Form 16.",
  tl=["name-mismatch-checker", "pan-aadhaar-link-guide"], alt=["pan aadhaar name mismatch", "name spelling different in pan", "date of birth mismatch pan aadhaar", "pan me naam galat hai"],
  kw="name spelling date of birth mismatch pan aadhaar epf bank correct", s=["efile"], ck=_D88)
Q("before-big-purchase", "filing", "What should I check before a big purchase like a car, gold or a foreign trip?",
  "Four things: TCS added to the bill, whether you must give your PAN, whether you can pay in cash, and whether the deal is reported to the department. A car, a foreign tour and money sent abroad can carry TCS; gold and a house do not. "
  "TCS is not an extra tax: you claim it back in your return.",
  tl=["before-you-pay-checker", "tcs-calculator"], alt=["pan needed for big purchase", "tax rules before buying a car or gold", "is my purchase reported to income tax"],
  kw="big purchase buy car gold trip house tcs pan cash reported", s=["itd"], ck=_D88)
Q("creator-tax", "biz", "How is YouTube or Instagram income taxed?",
  "Ad revenue, brand fees and affiliate income are taken as business income, even when paid from abroad. The value of free products and trips counts too. You can deduct running costs and depreciation on gear, and claim credit for tax withheld abroad with Form No. 44. "
  "Content creation is not on the list of professions for the 50% scheme.",
  tl=["creator-tax-kit", "freelancer-tax-calculator"], alt=["youtube income tax", "youtuber tax", "instagram influencer tax", "adsense income tax", "tax on brand deals free products", "youtube ki kamai par tax"],
  kw="youtube youtuber instagram influencer creator blogger streamer adsense brand affiliate free products", s=["itd"], ck=_D88)
Q("make-freelance-invoice", "biz", "How do I make an invoice for my freelance work?",
  "Show your name, address and PAN, the client’s details, a number, the date, each item and the total. If you are registered for GST, add your GSTIN and the tax: CGST and SGST when the place of supply is your own state, else IGST. If you are not registered, you "
  "cannot charge GST. Check the format with your accountant before you rely on it for GST.",
  tl=["freelancer-invoice-maker", "gst-calculator"], alt=["freelancer invoice format", "invoice maker", "bill kaise banaye freelancer", "invoice without gst number"],
  kw="invoice bill make format freelancer client gstin cgst sgst igst unpaid", s=["gst"], ck=_D88)
Q("prove-rent-hra", "salary", "What proof do I need for the rent behind my HRA claim?",
  "A rent agreement, bank or UPI payments to the landlord, and signed rent receipts, above all for months paid in cash. You also give the landlord’s PAN once the year’s rent is over ₹1 lakh. Match the rent with your bank statement month by month, so you find gaps before "
  "your employer asks. Your employer decides what it accepts.",
  tl=["hra-proof-reconciler", "rent-receipt-generator"], alt=["hra proof documents", "rent paid in cash hra proof", "hra bank statement proof", "hra ke liye kya proof chahiye"],
  kw="hra rent proof documents bank statement cash receipts agreement gaps", s=["itd"], ck=_D88)
Q("remit-many-banks", "filing", "I sent money abroad through two banks. How is TCS counted?",
  "TCS applies to the part above ₹10 lakh in the tax year. The Act does not say clearly whether that limit is per bank or across all your banks, and we have not confirmed it. The tracker counts it across all banks and also shows each bank alone. What was collected "
  "is yours to claim in your return.",
  tl=["lrs-tcs-tracker", "tcs-calculator"], alt=["tcs limit per bank or total", "bank charged wrong tcs", "track foreign remittances tcs"],
  kw="two banks several remittances running total tcs abroad per bank wrong", s=["itd"], ck=_D88)
Q("large-credit-note", "family", "A large sum came into my account. Is it taxed, and what should I record?",
  "It depends on what it is. Money from a relative, at your own marriage, or under a will is not taxed. Gifts from others are taxed in full once they total more than ₹50,000 in the year. A loan is not a gift. Note who sent it, when and why, and keep the bank statement, "
  "as you may be asked years later.",
  tl=["money-arrived-note", "gift-tax-calculator"], alt=["large amount credited in bank account tax", "big money received from family what to record", "account me bada paisa aaya tax"],
  kw="large sum credited received account record note source family will loan claim", s=["itd"], ck=_D88)
Q("sort-bank-statement", "filing", "How do I find the tax entries in my bank statement?",
  "Download the statement for 1 April to 31 March as a CSV and look for interest, dividends, rent, tax refunds, large cash deposits and insurance premiums. The sifter tags these lines for you to check. The file is read in your browser and never uploaded. "
  "Then match the totals with your AIS and Form 26AS.",
  tl=["bank-statement-tax-sifter", "ais-matcher"], alt=["bank statement csv for itr", "read bank statement for tax", "find interest in bank statement"],
  kw="bank statement csv sort tag lines entries", s=["efile"], ck=_D88)
Q("asset-block-depreciation", "biz", "How do I work out depreciation on my business assets?",
  "Group assets of one kind into a block. Take its opening value, add purchases, subtract sales and apply the block’s rate. An asset bought in the year and used under 180 days gets half the rate. If a block is sold out, there is no depreciation: the difference is a short-term gain or loss.",
  tl=["depreciation-block-calculator"], alt=["block of assets depreciation", "written down value calculation", "depreciation chart"],
  kw="depreciation block assets written down value wdv register rate opening closing", s=["itd"], ck=_D88)
Q("hide-details-id-proof", "misc", "How do I share my PAN card or payslip safely?",
  "Hide what the other side does not need, and stamp the copy with who it is for and the date. For a rental or loan, they rarely need your bank account, PF or UAN numbers. Often the last four digits are enough. The page works on a photo in your browser and uploads nothing. "
  "A watermark makes misuse harder, not impossible.",
  tl=["document-redactor", "pan-quoting-checker"], alt=["mask pan card photo", "watermark on pan card copy", "hide account number on payslip", "redact form 16"],
  kw="hide mask black out redact watermark photo copy share safely pan card payslip", s=["itd"], ck=_D88)
Q("salary-credit-differs", "salary", "Why is my bank salary different from my payslip or Form 16?",
  "Often it is timing: pay arrived a day or two early or late, or March pay came in April. More in the bank can be arrears, a bonus or a reimbursement. Less can be a loan or advance recovered. Form 16 can also be higher because of perks taxed but not paid in cash. "
  "If a gap stays, ask payroll for that month’s working.",
  tl=["salary-credit-reconciler", "payslip-xray"], alt=["salary credited less than payslip", "bank salary not matching form 16", "salary slip aur bank me farak"],
  kw="salary credited bank payslip different gap match less more", s=["itd"], ck=_D88)
Q("aop-tax", "biz", "How is a joint venture or association of persons (AOP) taxed?",
  "It pays tax itself. If the members’ shares are not fixed, it pays the maximum marginal rate on all its income. If they are fixed, it pays that rate when any member’s own income is above the amount not taxed for them; otherwise it pays slab rates. "
  "A member pays no tax on the share, unless the AOP owed none (sections 309 to 311).",
  tl=["aop-boi-member-tax-calculator"], alt=["aop tax rate", "body of individuals tax", "boi tax", "joint venture tax india", "member share from aop taxable"],
  kw="aop boi association of persons body of individuals joint venture member share maximum marginal rate", s=["itd"], ck=_D88)
Q("keyman-policy-money", "biz", "Is money from a keyman insurance policy taxable?",
  "Yes. It is never exempt as life insurance money, even after the policy is assigned to someone else. For the business it is business income, for the employee or director it is salary, and for anyone else it is income from other sources. The insurer may cut 2% TDS on the income part when the payout is above ₹1 lakh.",
  tl=["keyman-policy-receipt-tax-checker"], alt=["keyman insurance maturity tax", "keyman policy assigned to director", "key man insurance taxable"],
  kw="keyman key man policy insurance director assigned maturity business", s=["itd"], ck=_D88)
Q("erase-saved-figures", "misc", "What does TaxBachat save about me, and how do I erase it?",
  "Some calculators keep your figures in this browser so you don’t type them again. There is no account and no server copy. The page lists every item and lets you export it, move it to another device, or erase one or all. Keep an exported file private: it can hold your salary and names.",
  tl=["my-saved-data"], alt=["delete my data taxbachat", "is my data stored", "clear saved figures", "does this site store my salary"],
  kw="saved data privacy erase delete clear export browser storage taxbachat", s=["itd"], ck=_D88)
Q("ais-entry-not-mine", "filing", "My AIS shows an entry that is not mine. What should I do?",
  "Open the AIS on the e-filing portal, click Optional beside that entry, pick the feedback that fits and keep the receipt. It may be a duplicate, another year, a joint holder’s entry or a wrong value. If you never dealt with the reporter, write to ask what papers "
  "they hold: it may be a wrongly typed PAN, or someone misusing yours.",
  tl=["strange-entry-on-my-pan", "ais-matcher"], alt=["unknown transaction in ais", "wrong entry in ais", "someone used my pan", "pan misuse", "ais feedback kaise de"],
  kw="ais wrong unknown entry feedback pan misuse duplicate joint holder not mine", s=["efile"], ck=_D88)
Q("tds-paper-due", "filing", "When should I get my TDS certificates, and what if one is late?",
  "Form No. 130 for salary (it replaces Form 16) is due by 15 June after the tax year. Form No. 131 for other TDS and Form No. 133 for TCS come each quarter: by 15 August, 15 November, 15 February and 15 June. If one is late, ask the deductor. You can still file with the TDS shown in Form 26AS.",
  tl=["tds-certificate-tracker", "missing-tds-chaser"], alt=["bank not giving tds certificate", "form 130 kab milega", "tds certificate not received"],
  kw="certificate receive overdue late form 131 133 tcs quarter bank employer request", s=["itd"], ck=_D88)
Q("shrink-proof-files", "misc", "My proof file is too large to upload. How do I make it smaller?",
  "Add photos of your receipts to the page, pick how small, and download one PDF with a page for each photo. It works in your browser and uploads nothing. It cannot shrink a PDF you already have. Check that every amount, date and signature is still readable before you upload.",
  tl=["proof-file-shrinker", "document-redactor"], alt=["reduce pdf size for upload", "file too large investment proof portal", "compress rent receipts", "photo to pdf small size"],
  kw="shrink compress reduce file size pdf photo upload large", s=["itd"], ck=_D88)
Q("tax-differs-colleague", "regime", "Why do I pay more tax than a colleague on the same salary?",
  "Common reasons: one of you is in the old regime with large deductions, one employer pays into NPS and the other does not, or interest, rent or gains push one past a rebate or surcharge line. Age matters only in the old regime. Different TDS is not always different tax. Enter both sets of figures to see what explains the gap.",
  tl=["why-is-my-tax-different", "payslip-xray"], alt=["why is my tax higher than my friend", "same salary different tax", "why did my tax go up this year", "mera tax zyada kyon hai"],
  kw="different more colleague friend same salary compare gap", s=["itd"], ck=_D88)
Q("marketplace-seller-tds", "biz", "How much TDS does an online marketplace cut from my sales?",
  "0.1% of your gross sales through it (section 393(1), old 194-O). An individual or HUF who has given a PAN or Aadhaar has none if the year’s gross sales through that marketplace stay within ₹5 lakh. Without a PAN or Aadhaar it is 5%. Match it with your AIS each month "
  "and claim what is shown.",
  tl=["ecommerce-seller-tds-reconciler"], alt=["amazon flipkart seller tds", "194o tds", "e-commerce seller tds mismatch", "online sales tds in ais"],
  kw="marketplace online seller ecommerce amazon flipkart meesho tds gross sales operator", s=["itd"], ck=_D88)
Q("tds-paying-contractor", "filing", "I am paying a contractor over ₹50 lakh to build my house. Do I deduct TDS?",
  "Yes, 2% on the whole amount once your payments to one contractor, professional or broker pass ₹50 lakh in a tax year (section 393(1), old 194M). It covers personal payments too, unless your business already falls under the usual TDS rules. No TAN is needed: "
  "use Form 141 within 30 days from the end of the month in which you deduct.",
  tl=["tds-on-large-payments-by-individuals"], alt=["194m tds", "tds on house construction contractor", "tds on interior designer payment by individual", "ghar banwane par contractor ka tds"],
  kw="contractor builder architect interior designer broker individual huf 50 lakh construction 194m form 141", s=["itd"], ck=_D88)
Q("tonnage-tax", "biz", "What is tonnage tax for a shipping company?",
  "An Indian shipping company can choose to be taxed on a notional income, worked out from each ship’s net tonnage and the days it ran, instead of its actual shipping profit. A qualifying ship is 15 net tonnage or more with a valid certificate. The option lasts 10 years once approved, "
  "so take a chartered accountant’s advice first.",
  tl=["tonnage-tax-calculator"], alt=["tonnage tax scheme", "shipping company tax", "tonnage income calculation"],
  kw="tonnage ship shipping vessel company net tonnage qualifying", s=["itd"], ck=_D88)
Q("family-tax-papers", "family", "What should my family know about my tax papers and accounts?",
  "Where your PAN card and papers are kept, who knows where the e-filing login is, your banks, insurers and nominees, and who your CA is. Write down places and names only, never passwords, PINs or full account numbers. After a death, a legal heir needs these to file the last return "
  "and claim refunds. Print one page for each person.",
  tl=["family-emergency-tax-file", "family-money-talk-sheet"], alt=["emergency file for family", "list of accounts for family after death", "talk to parents about money", "parivar ko kya batana chahiye paisa"],
  kw="family emergency file papers where kept nominee login talk parents conversation list", s=["efile"], ck=_D88)
Q("find-forgotten-money", "family", "How do I find a parent’s forgotten deposits, PF or shares?",
  "Look through old bank statements, cheque books and tax returns. The AIS and Form 26AS list who paid interest or dividends on that PAN. Ask old employers for the PF account or UAN. Then ask each bank, company, insurer or fund what papers it needs. What you inherit is not your income, but "
  "interest earned after the death is taxable.",
  tl=["unclaimed-money-checklist", "inherited-gifted-asset-cost-finder"], alt=["unclaimed deposits of father", "unclaimed shares dividend iepf", "find old bank account of deceased parent", "purana bank account kaise dhunde"],
  kw="unclaimed forgotten old deposit pf shares dividend insurance deceased find lost", s=["itd"], ck=_D88)
# Calculators whose question an answer above already covers: linked from that answer, not given a second one.
_TL88 = {
    "foreign-retirement-89a": ["foreign-retirement-account-relief"], "cooperative-society-80p": ["co-operative-society-tax-calculator"],
    "plantations": ["development-deposit-deduction-calculator"], "royalty": ["royalty-deduction-calculator"], "slump-sale": ["slump-sale-calculator"],
    "joint-development": ["joint-development-agreement-calculator"], "compensation-interest": ["compulsory-acquisition-compensation-calculator"],
    "acquisition-reinvest-time": ["compulsory-acquisition-compensation-calculator"], "tax-free-receipts": ["exempt-receipt-finder", "agniveer-tax-calculator"],
    "before-march": ["year-end-31-march-planner"], "investment-proofs": ["proof-gap-rescue"],
}
for _q in _QA:
    _q["tl"] += [s for s in _TL88.pop(_q["id"], []) if s not in _q["tl"]]
assert not _TL88, f"assistant: no such answers {sorted(_TL88)}"
# ---- END round-88 Ask coverage (F1) and gold-tax-calculator (D48)
# ---- BEGIN round-89 bank-complaint-escalation, credit-card-closure-compensation (RBI pages read 27 December 2026)
Q("bank-complaint", "misc", "My bank is not solving my complaint. What can I do?",
  "Complain to the bank in writing first. If it does not reply in 30 days, or its answer does not solve it, you can go to the RBI Ombudsman free at "
  "cms.rbi.org.in. File within 90 days after that. Some matters, such as online fraud, have a longer reply time. The calculator gives your dates and a summary.",
  tl=["bank-complaint-escalation", "online-fraud-money-back-checker", "failed-transaction-compensation-calculator"],
  alt=["bank not solving my complaint", "rbi ombudsman complaint time limit", "bank ki shikayat kaha kare", "bank not replying to complaint", "complaint against bank to rbi"],
  kw="bank complaint ombudsman rbi escalate grievance no reply rejected nbfc wallet cms 14448", s=["rbi"], ck="2026-12-27")
Q("card-not-closed", "misc", "My bank is not closing my credit card. Is any money due to me?",
  "Yes, if you owe nothing on it. RBI gives the card company seven working days from your request. After that ₹500 is due to you for each calendar day of delay. The days "
  "you take to pay your dues are not counted. The calculator shows the amount and a letter to send.",
  tl=["credit-card-closure-compensation", "bank-complaint-escalation", "credit-card-minimum-due-calculator"],
  alt=["bank not closing my credit card", "credit card band nahi kar rahe", "500 per day credit card closure", "credit card closure request pending", "how many days to close credit card"],
  kw="credit card close closure cancel surrender delay penalty 500 day working days compensation", s=["rbi"], ck="2026-12-27")
# ---- END round-89 bank-complaint-escalation, credit-card-closure-compensation
# ---- BEGIN round-89 loan-prepayment-charge-checker, loan-penal-charge-checker
Q("loan-closing-charge", "misc", "Can the bank charge me for closing my loan early?",
  "Often not. RBI allows no charge on a floating-rate loan to a person that is not for business. Many floating-rate business loans approved from 1 January 2026 are "
  "covered too. For fixed-rate loans the lender’s policy decides, and the charge must be in your papers. The checker also gives you a letter.",
  tl=["loan-prepayment-charge-checker", "debt-payoff-planner"],
  alt=["foreclosure charge allowed or not", "bank asking foreclosure charges", "loan preclosure penalty rbi rule", "loan jaldi band karne par charge", "personal loan closing charges"],
  kw="foreclosure preclosure prepayment charge penalty close loan early floating fixed", s=["rbi"], ck="2026-12-27")
Q("late-emi-penalty", "misc", "The bank added penal interest on my late EMI. Is that allowed?",
  "RBI lets a lender charge a separate, reasonable penalty on the late amount if your agreement states it. It can’t add the penalty as extra interest, or charge interest "
  "on it. Normal interest on the late EMI goes on. Credit cards have other rules. The checker sorts each charge and gives you a letter.",
  tl=["loan-penal-charge-checker", "loan-prepayment-charge-checker"],
  alt=["penal interest on late emi", "bank charged penalty for late emi", "interest on penal charges", "emi late hone par kitna charge", "emi overdue charges too high"],
  kw="penal interest charges penalty late emi overdue bounce delay loan", s=["rbi"], ck="2026-12-27")
# ---- END round-89 loan-prepayment-charge-checker, loan-penal-charge-checker
# ---- BEGIN round-89 bank-claim-after-death, nomination-planner (RBI directions; Banking Regulation Act; SEBI circular of 29 May 2026)
Q("bank-claim-death", "misc", "A parent has died. How do we get the money from the bank?",
  "We are sorry for your loss. If you are the nominee or the survivor on a joint account, the bank needs a claim form, the death certificate and your ID, whatever the amount. With nobody named, "
  "the papers depend on the total, a will and any dispute. The bank should pay within 15 days of getting every paper.",
  tl=["bank-claim-after-death", "legal-heir-share-calculator"],
  alt=["father died how to claim bank money", "bank account after death without nominee", "bank death claim documents", "papa ke bank account se paise kaise nikale", "locker after death of owner"],
  kw="bank account death died deceased claim nominee survivor locker succession certificate", s=["rbi"], ck="2026-12-27")
Q("how-many-nominees", "misc", "How many nominees can I add, and does a nominee own the money?",
  "A bank account or locker can have up to four, and a demat account or mutual fund up to three. The Reserve Bank’s rules say a bank pays the nominee as a trustee for the legal heirs, so being named "
  "does not settle who owns the money. Other accounts can differ.",
  tl=["nomination-planner", "legal-heir-share-calculator"],
  alt=["how many nominees in bank account", "nominee vs legal heir", "is nominee the owner of money", "nominee kaise jode", "nominee share percentage"],
  kw="nominee nominees nomination bank locker demat mutual fund share owner heir", s=["rbi"], ck="2026-12-27")
# ---- END round-89 bank-claim-after-death, nomination-planner
# ---- BEGIN round-89 loan-closure-document-delay, credit-report-error-compensation (RBI Directions, 2025; same figures as tools/bank_delay.py)
Q("loan-papers-late", "misc", "My loan is paid but the bank has not returned my property papers. What can I do?",
  "For a personal loan, such as a home loan, RBI gives the lender 30 days after full payment to return the original papers and remove its charge. If the delay is the lender’s, "
  "it owes you ₹5,000 for each day after that. Lost papers get 60 days. Write to the lender, then go to the RBI Ombudsman.",
  tl=["loan-closure-document-delay"],
  alt=["original documents after home loan closure", "bank lost my property papers", "5000 per day bank property documents", "loan khatam kagaz nahi mile", "sale deed not returned by bank"],
  kw="loan closed papers documents title deed return delay compensation charge", s=["rbi"], ck="2026-12-27")
Q("credit-report-error", "misc", "There is a wrong loan in my credit report. How do I get it fixed?",
  "Complain in writing to the lender or the credit report company. Together they get 30 days to settle it. After that RBI’s rule makes ₹100 due to you for each day of delay. "
  "A score that only looks low is not covered. If you never took the loan, report it as fraud too.",
  tl=["credit-report-error-compensation"],
  alt=["wrong loan showing in my cibil", "cibil correction kaise kare", "closed loan still showing in credit report", "credit report wrong late payment", "100 per day credit report compensation"],
  kw="credit report score cibil error dispute correction wrong loan closed bureau", s=["rbi"], ck="2026-12-27")
# ---- END round-89 loan-closure-document-delay, credit-report-error-compensation
# ---- BEGIN round-90 death-in-family-path, job-loss-path (tools/life_path.py; PIB 2289944 for the ESI allowance)
Q("death-first-steps", "family", "Someone in my family has died. What should I do, and in what order?",
  "We are sorry for your loss. Nothing about money has to be done in the first days, except urgent papers such as the doctor’s or hospital’s paper about the death. After that come the death certificate, "
  "insurance, bank, PF, the legal heirs and the last tax return. Answer what you can and get one short list with dates.",
  tl=["death-in-family-path", "bank-claim-after-death"],
  alt=["father died what to do now", "what to do after death of a family member", "checklist after death in family", "papa ki death ke baad kya kare", "husband died what should i do first"],
  kw="death died passed away family checklist steps first order what to do", s=["pib"], ck="2026-12-27")
Q("lost-job-runway", "salary", "I lost my job. How long will my money last, and what should I do first?",
  "Add your savings and the final dues still to come, and divide by what your home must spend in a month. Then save your papers, ask about health cover, get the settlement in writing and speak to lenders "
  "before an EMI is missed. The page works out the months and gives a 30-day list.",
  tl=["job-loss-path", "full-and-final-settlement-calculator"],
  alt=["laid off what to do", "how long will my savings last without a job", "job loss checklist", "naukri chali gayi kya kare", "got fired what next money"],
  kw="lost job laid off layoff fired retrenched unemployed savings months runway emi", s=["pib"], ck="2026-12-27")
# ---- END round-90 death-in-family-path, job-loss-path
# ---- BEGIN round-90 home-purchase-path, retirement-path (tools/life_path.py)
Q("home-cash-needed", "money", "I am buying a flat. How much money of my own do I need, and what do I do first?",
  "Add stamp duty, registration and any GST to the price, then take away the loan. The rest must come from you. Check your loan first, have a lawyer read the papers, and hold back the TDS from the "
  "seller’s payment if it applies. The page adds it up with your state’s rates and gives a dated list.",
  tl=["home-purchase-path", "stamp-duty-registration-calculator"],
  alt=["total cost of buying a flat", "how much cash needed to buy a house", "steps to buy a flat", "ghar kharidne me kitna kharcha", "first home what to do in order"],
  kw="buy buying flat house home own money cash needed total cost steps down payment", s=["itd"], ck="2026-12-27")
Q("retiring-soon", "salary", "I am retiring next year. What will I get, and what should I do?",
  "Most people get gratuity, pay for unused leave and their PF, and some get a monthly pension. Much of it can be tax-free. Before you leave, check your PF record, nominees and health cover. "
  "The page adds up the lump sums after tax and gives a dated list.",
  tl=["retirement-path", "retiree-monthly-income-planner"],
  alt=["retiring next year what to do", "what money will i get on retirement", "retirement checklist before last day", "retire hone par kya kya milta hai", "things to do before retirement"],
  kw="retiring retire retirement soon lump sum gratuity leave pf pension checklist", s=["itd"], ck="2026-12-27")
# ---- END round-90 home-purchase-path, retirement-path
# ---- BEGIN round-90 first-job-path, new-baby-path (tools/life_path.py; PIB 2330727 for maternity benefit)
Q("first-job-steps", "salary", "I got my first job. What should I do, and in what order?",
  "Read the offer letter, check your PAN, get your PF number, choose a tax regime, tell payroll, then plan the month and start an emergency fund. "
  "Enter your start date and CTC to see about how much reaches your bank and a dated list.",
  tl=["first-job-path", "first-job-tax-calculator"],
  alt=["got first job what to do", "first job checklist", "what to do with first salary", "pehli naukri kya kare", "fresher joining what to do first"],
  kw="first job fresher joining checklist steps offer letter salary start", s=["efile"], ck="2026-12-27")
Q("new-baby-steps", "family", "We had a baby. What money things should we do, and when?",
  "First the birth certificate, paid leave and health cover. Then life cover, nominees and an emergency fund. Savings accounts for the baby can wait about two months. "
  "Enter the date to get one list, and what to save each month for school or college.",
  tl=["new-baby-path", "education-cost-planner"],
  alt=["had a baby what money things to do", "new baby financial checklist", "newborn baby savings plan", "bachcha hua paise ka kya kare", "baby on the way money planning"],
  kw="new baby newborn born birth child checklist steps savings insurance leave", s=["pib"], ck="2026-12-27")
# ---- END round-90 first-job-path, new-baby-path
# ---- BEGIN round-91 gold-at-home-checker, marriage-path (PIB release of 1 December 2016, relid 154754; section 92 of the 2025 Act)
Q("gold-at-home", "money", "How much gold can I keep at home?",
  "As much as you can explain: there is no legal limit. The 500, 250 and 100 gram figures are only what officers do not seize in a search, from a 2016 release. "
  "They are not a limit and not proof of source. Keep bills, wills and gift lists.",
  tl=["gold-at-home-checker", "unexplained-cash-tax-calculator"],
  alt=["gold limit at home", "how much gold without bill", "500 gram gold rule married woman", "ghar me kitna sona rakh sakte hai", "gold in locker limit"],
  kw="gold jewellery home locker limit grams bill seize search keep sona", s=["pib"], ck="2026-12-27")
Q("getting-married-steps", "family", "We are getting married. What money things should we do, and in what order?",
  "Set a budget, keep a gift list and bills for gold, then update health cover, nominees and any changed name. Gifts at your own wedding are tax-free. "
  "Enter the date to get one list and see which gifts are taxed.",
  tl=["marriage-path", "marriage-expense-planner"],
  alt=["getting married what to do money", "marriage financial checklist", "newly married money steps", "shaadi ke baad paise ka kya kare", "nominee and name change after marriage"],
  kw="getting married marriage wedding checklist steps newly couple nominee name gifts order", s=["itd"], ck="2026-12-27")
# ---- END round-91 gold-at-home-checker, marriage-path
# ---- BEGIN round-91 autopay-mandate-checker, atm-and-balance-charge-checker (RBI pages read 27 December 2026)
Q("autopay-no-otp", "misc", "Money was auto-debited without an OTP. Is that allowed?",
  "Often, yes. RBI allows autopay on cards, UPI and wallets without an OTP up to ₹15,000 a payment, or ₹1 lakh for insurance, mutual funds and card bills. "
  "But you should be warned 24 hours before, and can cancel at any time. The checker shows what looks wrong and gives a letter.",
  tl=["autopay-mandate-checker", "online-fraud-money-back-checker"],
  alt=["money auto deducted without otp", "how to cancel upi autopay", "auto debit without permission", "autopay kaise band kare", "subscription money cut from card"],
  kw="autopay auto debit mandate emandate recurring subscription otp nach standing instruction cancel", s=["rbi"], ck="2026-12-27")
Q("atm-low-balance-charge", "misc", "How many ATM withdrawals are free, and can the bank cut money for a low balance?",
  "A savings account gets at least 5 free uses a month at its own bank’s ATMs, and 3 in metros or 5 elsewhere at other banks’. After that, up to ₹23 each plus tax. "
  "For a low balance the bank must warn you a month before it charges. The checker shows what to question.",
  tl=["atm-and-balance-charge-checker", "failed-transaction-compensation-calculator"],
  alt=["bank cut minimum balance charges", "free atm transactions per month", "atm charges after free limit", "minimum balance penalty kyu kata", "low balance charge refund"],
  kw="atm charge free withdrawal minimum balance penalty non-maintenance bsbd zero balance", s=["rbi"], ck="2026-12-27")
# ---- END round-91 autopay-mandate-checker, atm-and-balance-charge-checker
# ---- BEGIN round-91 deposit-insurance-cover-checker, bank-locker-loss-compensation (DICGC Act, 1961; RBI directions, 2025)
Q("fd-safe-if-bank-fails", "misc", "If my bank fails, is my FD safe?",
  "Up to ₹5 lakh is insured for each person in each bank, interest included. All your own-name accounts in one bank are added together. A joint account, or money in another "
  "bank, has its own limit. Money above the limit is not covered. Add your deposits to see your total.",
  tl=["deposit-insurance-cover-checker", "fd-rd-calculator"],
  alt=["bank fails is my fd safe", "deposit insurance limit 5 lakh", "bank doob gaya to paisa milega", "is joint account insured separately", "dicgc cover"],
  kw="deposit insurance dicgc bank fail collapse closed safe fd savings insured", s=["rbi"], ck="2026-12-27")
Q("bank-locker-loss", "misc", "My bank locker was robbed. What will the bank pay?",
  "For theft, fire, a building collapse or staff fraud, the Reserve Bank’s rule sets the bank’s liability at 100 times the yearly locker rent, whatever was inside. "
  "It does not cover floods, earthquakes or your own mistake. The calculator gives the amount and a draft letter.",
  tl=["bank-locker-loss-compensation", "bank-complaint-escalation"],
  alt=["bank locker theft compensation", "100 times locker rent", "locker se gold chori", "fire in bank locker who pays", "is bank locker insured"],
  kw="bank locker theft stolen robbery fire jewellery gold missing compensation rent liability", s=["rbi"], ck="2026-12-27")
# ---- END round-91 deposit-insurance-cover-checker, bank-locker-loss-compensation
# ---- BEGIN round-91 kyc-update-due-checker, torn-note-exchange-checker (RBI directions read 27 December 2026)
Q("kyc-update-due", "misc", "When is my bank KYC update due?",
  "Count from your last KYC: at least every 2 years if the bank rates you high risk, 8 if medium, 10 if low. A low-risk person gets one more year. "
  "Your bank can ask sooner. A real bank never asks for an OTP or PIN, or for KYC by a link in a message.",
  tl=["kyc-update-due-checker", "tax-message-scam-checker"],
  alt=["account frozen for kyc", "re-kyc due date", "bank kyc kab karna hai", "kyc update sms is it real", "bank account blocked for kyc"],
  kw="kyc rekyc re-kyc update periodic bank account frozen blocked due risk", s=["rbi"], ck="2026-12-27")
Q("torn-note", "misc", "Where can I change a torn or damaged note?",
  "At any bank branch, even without an account there. For ₹50 and above, you may get full value if one piece is more than 80% of the note, and half from 40% to 80%. "
  "Burnt or stuck notes go to an RBI Issue Office. It is not a right: the officer decides.",
  tl=["torn-note-exchange-checker", "bank-complaint-escalation"],
  alt=["torn 500 note exchange", "phata hua note kaha badle", "burnt note exchange rbi", "bank refusing torn note", "damaged note half value"],
  kw="torn damaged burnt soiled mutilated note currency exchange change bank rbi phata", s=["rbi"], ck="2026-12-27")
# ---- END round-91 kyc-update-due-checker, torn-note-exchange-checker
# ---- BEGIN round-92 restaurant-bill-gst-checker, fastag-annual-pass-calculator (PIB and CBIC pages read 27 December 2026)
Q("restaurant-bill-check", "misc", "Can a restaurant charge 18% GST and a service charge?",
  "Most restaurants must charge 5% GST. Only a hotel’s restaurant can charge 18%, if a room cost above ₹7,500 a day last year or the hotel chose that rate. "
  "A service charge is your choice: the consumer authority says it must not be added on its own. Type your bill to see the right total.",
  tl=["restaurant-bill-gst-checker", "gst-calculator"],
  alt=["hotel charged 18% gst and service charge", "is service charge compulsory in restaurant", "restaurant gst 5 or 18", "service charge dena zaroori hai", "restaurant bill wrong gst"],
  kw="restaurant hotel food bill gst service charge cafe tip complaint 1915", s=["pib"], ck="2026-12-27")
Q("fastag-annual-pass", "misc", "Is the FASTag annual pass worth it?",
  "It costs ₹3,075 in 2026-27 and covers 200 crossings or one year, whichever ends first, on National Highways and National Expressways. At a ₹100 toll it pays for itself in 31 crossings. "
  "It is only for private cars, jeeps and vans, and not for state roads.",
  tl=["fastag-annual-pass-calculator", "vehicle-total-cost-of-ownership"],
  alt=["fastag annual pass worth it", "fastag yearly pass price", "fastag 200 trips pass", "fastag pass lena chahiye", "toll annual pass for car"],
  kw="fastag annual yearly pass toll highway plaza crossings car", s=["pib"], ck="2026-12-27")
# ---- END round-92 restaurant-bill-gst-checker, fastag-annual-pass-calculator
# ---- BEGIN round-91 gst-year-end-checklist, shop-start-path (CGST Act as on 1 November 2026, India Code)
Q("gst-before-april", "gst", "What must I do in GST before 1 April?",
  "Exporters file a new LUT. To join the composition scheme, file Form CMP-02 before 1 April. Pay suppliers within 180 days of the bill, or give back the credit. "
  "Start new bill numbers. You have until 30 April to choose monthly or quarterly GST filing. The page gives your dates.",
  tl=["gst-year-end-checklist", "gst-due-dates"],
  alt=["gst year end checklist", "lut renewal date", "composition scheme last date to opt", "new invoice series from april", "march me gst me kya karna hai"],
  kw="gst year end april march lut renewal composition opt invoice series", s=["cbic"], ck="2026-12-27")
Q("open-shop-steps", "biz", "I am opening a small shop. What registrations and taxes do I need?",
  "You may not need GST on day one: it depends on your sales, your state and what you sell. Udyam registration is free. Income tax is on profit, and many shops can use a fixed share of sales. "
  "Ask your local office about licences. The page gives a dated first-year list.",
  tl=["shop-start-path", "gst-registration-checker"],
  alt=["opening a kirana shop", "what registration for small shop", "taxes for new shop", "dukan kholne ke liye kya chahiye", "start a shop checklist"],
  kw="open opening shop kirana store dukan registration licence start eatery salon", s=["gst"], ck="2026-12-27")
# ---- END round-91 gst-year-end-checklist, shop-start-path
# ---- BEGIN round-92 education-loan-emi-calculator (PIB 1 July 2019; RBI model scheme 2001; the visitor's own terms)
Q("education-loan-emi-after-course", "misc", "What will my education loan EMI be after the course?",
  "Interest builds up while you study and joins the loan when EMIs begin, so you repay more than you borrowed. Some lenders count simple interest; some may add it more often. Enter your loan terms to see "
  "the EMI, and what you save by paying the interest early.",
  tl=["education-loan-emi-calculator", "education-loan-80e-calculator"],
  alt=["education loan emi after course", "student loan moratorium interest", "padhai ka loan emi kitna", "pay education loan interest during course", "study loan balance after course"],
  kw="education student study loan emi course moratorium interest repayment", s=["rbi"], ck="2026-12-27")
# ---- END round-92 education-loan-emi-calculator
# ---- BEGIN round-92 bank-debit-decoder (PIB and PFRDA pages read 27 December 2026)
Q("odd-bank-debit", "misc", "Why was ₹436 or ₹20 deducted from my bank account?",
  "₹436 is the yearly premium of PMJJBY, a government life cover, and ₹20 of PMSBY, an accident cover. So those are likely, but not certain: ask your bank. "
  "Both need your consent, and you can ask the bank to stop them. If you never agreed, report it to the bank today.",
  tl=["bank-debit-decoder", "autopay-mandate-checker", "online-fraud-money-back-checker"],
  alt=["rs 436 deducted from account", "20 rupees deducted from bank", "unknown debit in bank account", "436 rupaye kyu kate", "stop pmjjby auto debit"],
  kw="436 342 228 114 20 deducted debit bank account pmjjby pmsby apy unknown reason why", s=["pib"], ck="2026-12-27")
# ---- END round-92 bank-debit-decoder
# ---- BEGIN round-93 loan-recovery-agent-checker, bank-mis-selling-refund (RBI directions read 27 December 2026)
Q("recovery-agent-night", "misc", "Can a loan recovery agent call me at night?",
  "No. RBI’s rule allows recovery calls only from 8 am to 7 pm, unless you asked for another time. Threats, shaming and troubling your family are barred too. "
  "If you are in danger, call 112 first. The loan is still owed. The checker gives you a complaint letter.",
  tl=["loan-recovery-agent-checker", "bank-complaint-escalation"],
  alt=["recovery agent calling at night", "recovery agent threatening me", "recovery agent calling my family", "loan agent ghar aa gaya", "recovery agent complaint"],
  kw="loan recovery agent collection harassment threat night call visit emi overdue abuse", s=["rbi"], ck="2026-12-27")
Q("bank-forced-insurance", "misc", "The bank forced me to buy insurance with my loan. Can I get a refund?",
  "For sales from 1 January 2027, making you buy one product to get another can be mis-selling. If it is proved, the bank must refund all you paid. "
  "Complain fast: 30 days from your signed copy, unless the product’s regulator sets another time.",
  tl=["bank-mis-selling-refund", "bank-complaint-escalation"],
  alt=["bank forced insurance with loan", "insurance added to loan without asking", "mis-selling by bank refund", "bank ne zabardasti insurance diya", "is loan insurance compulsory"],
  kw="bank forced insurance loan misselling mis-selling refund bundled policy premium consent locker", s=["rbi"], ck="2026-12-27")
# ---- END round-93 loan-recovery-agent-checker, bank-mis-selling-refund
# ---- BEGIN round-93 loan-rate-reset-checker, digital-loan-app-checker (RBI directions read 27 December 2026)
Q("rate-changed-emi-same", "misc", "The repo rate changed but my EMI is the same. Is that right?",
  "It can be. Lenders often keep the EMI and change the number of months instead. Check “EMIs left” in your quarterly statement. "
  "When rates rise, RBI’s rule gives you a choice: a higher EMI, more months, or both. The checker works out each one and gives you a letter.",
  tl=["loan-rate-reset-checker", "home-loan-prepayment-calculator"],
  alt=["repo rate cut but emi same", "emi not reduced after rate cut", "loan tenure increased without asking", "emi does not cover interest", "rate kam hua emi kam nahi hui"],
  kw="repo rate cut hike floating reset emi same tenure months home loan statement negative amortisation", s=["rbi"], ck="2026-12-27")
Q("cancel-app-loan", "misc", "Can I cancel a loan I took on an app?",
  "Yes, in the cooling-off period. The lender sets it, but RBI says at least one day. You pay back the loan and its cost for those days, with no penalty. "
  "A processing fee shown in the Key Facts Statement can be kept. The checker shows the amount and warning signs.",
  tl=["digital-loan-app-checker", "loan-recovery-agent-checker"],
  alt=["loan app cancel loan", "loan cooling off period", "how to check if loan app is real", "loan app asking for contacts", "loan app se loan cancel"],
  kw="loan app digital instant cancel return cooling off period key facts statement rbi list fake", s=["rbi"], ck="2026-12-27")
# ---- END round-93 loan-rate-reset-checker, digital-loan-app-checker

# ---- BEGIN round-93 physical-share-transfer-window, share-transmission-after-death (SEBI circulars of 30 January and 23 July 2026)
Q("old-paper-shares", "misc", "I have old paper shares in the seller’s name. Can I still transfer them?",
  "Often, yes. SEBI’s special window is open until 4 February 2027. You need the original certificate and a transfer deed signed before 1 April 2019. It also takes requests that were sent back earlier. "
  "The shares come to a demat account and are locked for one year.",
  tl=["physical-share-transfer-window", "unclaimed-money-checklist"],
  alt=["old paper shares transfer last date", "physical share certificate transfer", "purane share certificate transfer", "share transfer deed rejected", "sebi special window physical shares"],
  kw="physical paper share certificate transfer deed window demat seller lock", s=["sebi"], ck="2026-12-27")
Q("shares-after-death", "misc", "How do I move my father’s shares to my name after his death?",
  "If he named a nominee, the nominee needs only a few papers. If not, up to ₹30 lakh in demat, or ₹10 lakh per company on paper, normally needs no court paper unless someone disputes it. "
  "It should take 21 days from your last paper.",
  tl=["share-transmission-after-death", "death-in-family-path", "legal-heir-share-calculator"],
  alt=["father's shares transfer to my name", "transmission of shares after death", "demat account after death no nominee", "mutual fund claim after death", "papa ke share mere naam kaise kare"],
  kw="shares demat mutual fund death died father nominee transmission heir move", s=["sebi"], ck="2026-12-27")
# ---- END round-93 physical-share-transfer-window, share-transmission-after-death
# ---- BEGIN round-93 april-new-tax-year-checklist, inoperative-account-reactivation (Income-tax Rules, 2026; RBI directions, 2025)
Q("new-tax-year-april", "filing", "What should I do on 1 April when the new tax year starts?",
  "Tell your employer your tax regime and give Form 124. Give each bank Form 121 if your tax will be nil. Exporters file a new LUT. Check your first payslip. "
  "The rates for 2027-28 were not known when we wrote this, so pick a regime after the February Budget.",
  tl=["april-new-tax-year-checklist", "year-end-31-march-planner"],
  alt=["what to do on 1 april 2027", "new financial year checklist", "start of financial year tax steps", "naya financial year kya kare"],
  kw="1 april new financial tax year start checklist 2027-28 regime declaration form 121 124 lut", s=["efile"], ck="2026-12-27")
Q("inactive-bank-account", "misc", "My bank account is inactive because I did not use it. How do I restart it?",
  "Give your KYC papers at any branch. The bank must restart it within 3 working days of a complete request, free. It becomes inactive after 2 years without use. "
  "After 10 years the money moves to an RBI fund, but you can still claim it from the bank.",
  tl=["inoperative-account-reactivation", "kyc-update-due-checker", "unclaimed-money-checklist"],
  alt=["bank account frozen not used", "dormant account reactivation", "inoperative account charges", "band khata kaise chalu kare", "bank account not used for 2 years"],
  kw="inactive inoperative dormant bank account not used restart reactivate charges unclaimed", s=["rbi"], ck="2026-12-27")
# ---- END round-93 april-new-tax-year-checklist, inoperative-account-reactivation

def _curly(x):
    if isinstance(x, str):
        return re.sub(r"(?<=\w)'|'(?=\w)", "’", x)
    if isinstance(x, list):
        return [_curly(v) for v in x]
    if isinstance(x, dict):
        return {k: _curly(v) for k, v in x.items()}
    return x


INDEX_JSON = None  # set by _data(); build.py puts it into static/t/ask-index.js

# The headings the questions are listed under on the page: a question's c -> heading. One not listed here goes under the last.
ANSWER_GROUPS = (
    (("regime",), "Old or new regime, and how much tax"), (("salary",), "Salary and job"), (("deductions",), "Deductions"),
    (("invest",), "Investments, property and gains"), (("family",), "Family"), (("biz", "business"), "Business and freelance work"),
    (("gst",), "GST"), (("nri",), "NRIs and foreign income"), (("filing",), "Returns, TDS and notices"), (("misc", "money"), "Everything else"))

ASK_COVERAGE_SKIP_TOPICS = set()  # topics whose guides need no curated answer; keep short and explicit

CHIPS = ["tax-free-12-lakh", "regime-choose", "hra-how", "80c", "shares-tax", "belated", "gratuity", "crypto", "advance-tax", "nri-status"]


_MONTHS = ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December")


def _day_words(iso):
    """2026-12-23 -> 23 December 2026 (as build.py's date_words)."""
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}", iso), f"assistant: checked date {iso!r} is not YYYY-MM-DD"
    return f"{int(iso[8:])} {_MONTHS[int(iso[5:7]) - 1]} {iso[:4]}"


def _sec_terms(s):
    """'10(13A), Rule 2A' -> '10(13a) 1013a rule 2a': the forms people type for a section."""
    return s


def _index(ui, lk):
    """lk collects the repeated labels: each break's topic (t), deadline (d) and who-for (h) go in as indices into lk's lists,
    which ask-core.js turns back into the labels on load, and regime (r) is left out when it is "both". This keeps the page
    under its size budget."""
    C = ui.C
    out = []

    def ix(kind, label):
        lst = lk[kind]
        if label not in lst:
            lst.append(label)
        return lst.index(label)
    for b in ui.BR:
        dl = C.DEADLINES.get(b["dl"])
        # Empty or zero fields are left out (ask-core.js and ask-ui.js read a missing one as empty) to keep the page small.
        d = _lean(dict(
            s=b["slug"], n=b["name"], l=b["line"], t=ix("t", C.TOPICS[b["topic"]][0]), r=b["regime"], u=b["upto"] or 0,
            b=b["basis"], o=b["old"], w=b["new"],
            x=(ALIAS.get(b["slug"], "") + " " + b.get("short", "")).strip(), e=1 if b.get("status") == "ended" else 0,
            c=(b.get("changed") or "") if b.get("newflag") else ""), ("u", "x", "e", "c"))
        if d["r"] == "both":
            del d["r"]  # the common case; ask-core.js puts it back
        if dl:
            d["d"] = ix("d", dl["label"])
        if b["who"]:
            d["h"] = [ix("h", C.WHO[w][0]) for w in b["who"]]
        out.append(d)
    return out


def _lean(d, opt):
    return {k: v for k, v in d.items() if k not in opt or v}


def _tools(ui):
    out = {}
    for slug, (name, blurb) in PINNED.items():
        out[slug] = dict(s=slug, n=name, b=blurb, k="", g="")
    for t in ui.TOOLS:
        out[t["slug"]] = dict(s=t["slug"], n=t["name"], b=t["blurb"], k=" ".join(t.get("keywords", [])), g=t["group"])
    return list(out.values())


def _data(ui):
    lk = dict(t=[], d=[], h=[])
    breaks = _index(ui, lk)
    have_b = {b["s"] for b in breaks}
    tools = _tools(ui)
    have_t = {t["s"] for t in tools}
    ids = set()
    qa = []
    srcs = {}  # (name, url) -> index in the src list; each question's s holds indices, resolved in ask-core.js
    b_ix = {b["s"]: i for i, b in enumerate(breaks)}  # br and tl go in as indices too: into breaks and into tls
    tls = {}
    text = []  # [id, c, question, answer], for _answers()
    for q in _QA:
        assert q["id"] not in ids, f"assistant: two questions with id {q['id']}"
        ids.add(q["id"])
        for s in q["br"]:
            assert s in have_b, f"assistant: {q['id']}: no break {s}"
        for s in q["tl"]:
            assert s in PLANNED or s in have_t, f"assistant: {q['id']}: {s} is not a planned calculator"
        for s in q["pg"]:
            assert s in PAGES, f"assistant: {q['id']}: unknown page {s}"
        src = []
        for k in q["s"]:
            src.append(list(SRC[k]) if k in SRC else list(ui.C.SOURCES[k]))
        for s in q["br"][:2]:
            name, url = ui.C.SOURCES[ui.BYSLUG[s]["src"]]
            if [name, url] not in src:
                src.append([name, url])
        text.append([q["id"], q["c"], q["q"], q["a"].replace("{nb}", str(len(breaks)))])
        # Empty br, tl and pg lists are left out; ask-core.js puts them back as empty lists. ck (checked) only when it is not
        # the page's ck (CHECKED); ask-ui.js falls back to the page's. The question and the answer are not here: ask-core.js
        # reads them from the page's HTML.
        qa.append(_lean(dict(id=q["id"], c=q["c"], br=[b_ix[s] for s in q["br"]], tl=[tls.setdefault(s, len(tls)) for s in q["tl"]], pg=q["pg"], alt=q["alt"], kw=q["kw"],
                             s=[srcs.setdefault(tuple(x), len(srcs)) for x in src[:3]],
                             ck=_day_words(q["ck"]) if q["ck"] != CHECKED else ""), ("br", "tl", "pg", "ck")))
    assert len(qa) >= 80, f"assistant: only {len(qa)} curated questions"
    # Warning only: guides that no curated answer links to.
    linked = {s for q in _QA for s in q["br"]}
    skip = {b["slug"] for b in ui.BR if b["topic"] in ASK_COVERAGE_SKIP_TOPICS}
    gaps = sorted(have_b - linked - skip)
    print(f"Ask coverage: {len(gaps)} guides without an answer" + (": " + ", ".join(gaps) if gaps else ""))
    for c in CHIPS:
        assert c in ids, c
    # The search data (breaks, the lk labels, and the questions without their text) goes in static/t/ask-index.js, filled in
    # by build.py from INDEX_JSON, not in the page: ask-core.js reads it from window.TB_ASK_INDEX.
    global INDEX_JSON
    INDEX_JSON = json.dumps(_curly(dict(breaks=breaks, lk=lk, qa=qa, tls=list(tls), src=[list(k) for k in srcs])), ensure_ascii=False, separators=(",", ":"))
    return _curly(text), _curly(dict(
        # Calculators come from tools.json (fetched by ask-core.js, saved offline by sw.js); only ones missing from it go in the page.
        year=ui.TAX_YEAR, updated=ui.C.UPDATED_WORDS, ck=_day_words(CHECKED), tools=[t for t in tools if t["s"] not in ui.HUB_SLUGS],
        tj=ui.C.BASE + "tools.json", chips=CHIPS,
        pages={k: v for k, v in PAGES.items()}, nb=len(breaks)))


def _answers(ui, text):
    """Every question and answer as plain HTML: the only copy, read by visitors, search engines and ask-core.js (by id)."""
    known = {c for cs, _ in ANSWER_GROUPS for c in cs}
    out = []
    for i, (cs, title) in enumerate(ANSWER_GROUPS):
        rows = [t for t in text if t[1] in cs or (i == len(ANSWER_GROUPS) - 1 and t[1] not in known)]
        if rows:
            out.append(f'<details><summary>{title} ({len(rows)})</summary><dl>'
                       + "".join(f'<dt id="a-{id}">{ui.E(q)}</dt><dd>{ui.E(a)}</dd>' for id, _, q, a in rows) + '</dl></details>')
    return (f'<section class="ask-all" id="ask-all"><h2>All {len(text)} questions and answers</h2>'
            f'<p class="small">The same answers the search uses, by subject.</p>' + "".join(out) + '</section>')


CSS = """
.ask .ask-note{margin:18px 0 0;max-width:700px;font-size:15.5px;border-left:2px solid var(--acc);padding-left:12px}
.ask-form{padding:16px;margin-top:22px}
.ask-form label.ask-l{display:block;font-weight:600;margin:0 0 8px}
.ask-row{display:flex;gap:8px;flex-wrap:wrap}
.ask-row input[type=text]{flex:1 1 220px;min-width:0;text-align:left;height:46px}
.ask-row .btn{flex:0 0 auto}
.ask-lang{margin-top:10px;display:flex;gap:10px;align-items:center;flex-wrap:wrap;font-size:14.5px}
.ask-lang select{height:38px;border:1px solid var(--rule);border-radius:var(--r);background:var(--paper);color:var(--ink);padding:0 10px;font-size:15px}
.ask-voice{margin-top:12px;font-size:14.5px;border-left:2px solid var(--acc);padding-left:12px}
.ask-voice p{margin:0 0 8px}
.ask-voice .btn{margin-right:8px}
.ask-chips{display:flex;flex-wrap:wrap;gap:8px;margin:16px 0 0;padding:0;list-style:none;min-height:700px}
.ask-chip{min-height:40px;padding:6px 12px;border:1px solid var(--rule);border-radius:var(--r);background:var(--face);color:var(--ink);font-size:14.5px;line-height:1.25;cursor:pointer;text-align:left}
.ask-chip:hover,.ask-chip:focus-visible{border-color:var(--ink)}
.ask-log{margin-top:24px;display:grid;gap:22px}
.ask-turn{display:grid;gap:10px}
.ask-q{margin:0;font-weight:600;font-size:17px;background:var(--ink);color:var(--onInk);border-radius:var(--r);padding:10px 14px;justify-self:start;max-width:100%;overflow-wrap:anywhere}
.ask-a{padding:18px;display:grid;gap:14px}
.ask-a h2{font-size:21px;line-height:1.25;margin:0}
.ask-a p{margin:0;max-width:68ch}
.ask-a .ask-small{font-size:13.5px;color:var(--muted)}
.ask-a h3{font-size:14px;letter-spacing:.04em;text-transform:uppercase;color:var(--muted);margin:4px 0 0;font-weight:600}
.ask-list{list-style:none;margin:0;padding:0;display:grid;gap:10px}
.ask-list li{border-top:1px solid var(--hair);padding-top:10px}
.ask-list a.ask-t{font-weight:600;color:var(--ink)}
.ask-list span{display:block;font-size:14.5px;color:var(--muted)}
.ask-tax{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:10px}
.ask-tax>div{border:1px solid var(--rule);border-radius:var(--r);padding:12px;background:var(--paper)}
.ask-tax>div.win{border-color:var(--ink);box-shadow:0 0 0 1px var(--ink)}
.ask-tax small{display:block;color:var(--muted)}
.ask-tax b{font-size:24px;display:block}
.ask-assume{font-size:14px;color:var(--muted)}
.ask-go{display:flex;gap:8px;flex-wrap:wrap}
.ask-fu{display:flex;gap:8px;flex-wrap:wrap}
.ask-src{font-size:13.5px;color:var(--muted)}
.ask-src a{color:var(--muted)}
.ask-sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.ask-how,.ask-all{margin-top:40px}
.ask-all details{border-bottom:1px solid var(--rule)}
.ask-all summary{cursor:pointer;font-weight:600;padding:14px 0}
.ask-all dl{margin:0 0 16px;max-width:68ch}
.ask-all dt{font-weight:600;margin-top:14px}
.ask-all dd{margin:4px 0 0}
.ask-how h2{margin:0 0 8px}
@media (min-width:521px){.ask-chips{min-height:480px}}
@media (min-width:761px){.ask-chips{min-height:0}}
@media (max-width:520px){.ask-row .btn{flex:1 1 auto}.ask-a{padding:14px}}
"""


def tools(ui):
    return []

# ---- BEGIN round-93 travel-cash-limit-checker, gold-from-abroad-duty-checker (RBI and customs texts read 27 December 2026)
Q("travel-cash-limit", "nri", "How much cash can I carry abroad, or bring back to India?",
  "Up to ₹25,000 in Indian notes, each way. For most trips a dealer can sell you up to US$3,000 in foreign notes. Coming in, there is no limit, but declare "
  "foreign notes above US$5,000, or US$10,000 with travellers’ cheques. Not sure? Use the red channel.",
  tl=["travel-cash-limit-checker", "lrs-tcs-tracker"],
  alt=["cash limit on international flight", "how much indian currency can i take abroad", "how many dollars can i bring to india", "leftover foreign currency what to do", "videsh kitna cash le ja sakte hai"],
  kw="cash carry abroad travel foreign currency notes dollars airport customs declare forex", s=["rbi"], ck="2026-12-27")
Q("gold-from-abroad", "nri", "How much gold can I bring from Dubai or another country?",
  "If you lived abroad for more than a year: 40 grams of jewellery for a female passenger, 20 grams for anyone else, free of duty. Coins and bars are never free. "
  "You may bring more, but declare it at the red channel and pay the duty.",
  tl=["gold-from-abroad-duty-checker", "gold-at-home-checker"],
  alt=["gold limit from dubai to india", "gold duty free limit at airport", "customs duty on gold jewellery from abroad", "can i bring a gold bar to india", "dubai se kitna gold la sakte hai"],
  kw="gold bring dubai abroad customs duty airport jewellery bar coin red channel", s=["pib"], ck="2026-12-27")
# ---- END round-93 travel-cash-limit-checker, gold-from-abroad-duty-checker
# ---- BEGIN round-94 society-maintenance-gst-checker, shop-rent-gst-checker (CBIC circulars 109/28/2019 and 245/02/2025 read 27 December 2026)
Q("society-maintenance-gst", "misc", "Do I pay GST on society maintenance?",
  "No, if it is ₹7,500 a month or less for each flat, or the society’s yearly turnover is not above ₹20 lakh. Above both, the tax department’s circular says 18% on the whole amount, "
  "not only the extra. That reading is disputed.",
  tl=["society-maintenance-gst-checker", "gst-calculator"],
  alt=["society charging gst on maintenance", "gst on maintenance above 7500", "rwa gst limit", "maintenance par gst lagta hai kya", "two flats maintenance gst"],
  kw="society maintenance gst flat apartment rwa association 7500 committee", s=["gst"], ck="2026-12-27")
Q("shop-rent-gst", "business", "Do I pay GST on shop rent?",
  "GST on business rent is 18%. A registered landlord adds it to the bill. If the landlord is not registered but you are, you pay it to the government yourself. "
  "If neither is registered, or you are in the composition scheme and the landlord is not registered, there is none.",
  tl=["shop-rent-gst-checker", "gst-registration-checker"],
  alt=["gst on shop rent who pays", "reverse charge on office rent", "landlord not registered gst rent", "dukan ke kiraye par gst", "composition dealer gst on rent"],
  kw="shop office godown commercial rent gst landlord tenant reverse charge rcm", s=["gst"], ck="2026-12-27")
# ---- END round-94 society-maintenance-gst-checker, shop-rent-gst-checker
# ---- BEGIN round-95 upi-wrong-transfer-help, cheque-credit-time-checker (RBI texts read 27 and 28 December 2026)
Q("wrong-upi-transfer", "misc", "I sent money to the wrong UPI ID or account. Can I get it back?",
  "Maybe, but nobody can promise it. Today, raise it in the app and write to your bank. The person should repay it by law, but we found no RBI rule that makes the bank take it back. "
  "If you were tricked, call 1930 instead.",
  tl=["upi-wrong-transfer-help", "failed-transaction-compensation-calculator", "online-fraud-money-back-checker"],
  alt=["sent money to wrong person", "wrong upi transfer refund", "money transferred to wrong account number", "paid twice by upi by mistake", "galat upi pe paisa bhej diya"],
  kw="wrong upi id account transfer sent mistake person refund reverse return recall", s=["rbi"], ck="2026-12-28")
Q("cheque-not-credited", "misc", "I deposited a cheque but the money has not come. How long does it take?",
  "Usually the same working day, by 8 pm, if your bank sends it for clearing by 3 pm. After that, the next working day. RBI makes banks pay interest for delay "
  "under their own policy. The page gives your date and a letter.",
  tl=["cheque-credit-time-checker", "cheque-bounce-timeline"],
  alt=["cheque deposited not credited", "how long does a cheque take to clear", "cheque clearing time", "cheque jama kiya paisa nahi aaya", "cheque kab clear hoga"],
  kw="cheque check deposited credited clear clearing time delay days bank", s=["rbi"], ck="2026-12-28")
# ---- END round-95 upi-wrong-transfer-help, cheque-credit-time-checker
# ---- BEGIN round-95 gold-loan-release-checker (RBI Responsible Business Conduct Directions, 2025; same figures as tools/gold_release.py)
Q("gold-loan-release", "misc", "I paid my gold loan but the gold is not back. What can I do?",
  "It should come back the day you pay in full, or within seven working days at most. If the lender is at fault for a longer delay, it owes you ₹5,000 for each day. "
  "Write to it first, then go to the RBI Ombudsman.",
  tl=["gold-loan-release-checker", "bank-complaint-escalation"],
  alt=["bank not returning gold after repayment", "gold loan closed gold not returned", "5000 per day gold loan delay", "sona wapas nahi mila loan ke baad", "bank lost my gold jewellery"],
  kw="gold loan release return delay repaid closed jewellery compensation ornaments", s=["rbi"], ck="2026-12-27")
# ---- END round-95 gold-loan-release-checker
# ---- BEGIN round-95 investment-complaint-route, investor-kyc-on-hold (SEBI circulars read 27 December 2026)
Q("invest-complaint", "misc", "My broker or mutual fund is not replying. What can I do?",
  "Write to the company first and keep proof. Then file free on SEBI’s SCORES site, within one year of the problem. The company has 21 days to answer there. Not happy? "
  "Ask for a review within 15 days. Online dispute resolution is another way.",
  tl=["investment-complaint-route", "bank-complaint-escalation"],
  alt=["broker not replying to complaint", "complaint against mutual fund", "sebi scores complaint time limit", "broker ki shikayat kaha kare", "smart odr complaint"],
  kw="broker mutual fund demat sebi scores odr complaint grievance not replying review", s=["sebi"], ck="2026-12-27")
Q("invest-kyc-hold", "misc", "My mutual fund KYC is on hold. What is blocked?",
  "New investments are blocked until it is fixed. If you were investing on or before 31 March 2024, SEBI says you should still be allowed to sell, after the company’s checks. "
  "Ask which detail failed. Never use a KYC link from a message.",
  tl=["investor-kyc-on-hold", "pan-aadhaar-link-guide"],
  alt=["mutual fund kyc on hold", "kyc registered but not validated", "cannot redeem mutual fund kyc", "mutual fund kyc rejected", "sip stopped because of kyc"],
  kw="mutual fund kyc hold rejected validated registered kra broker demat redeem sip", s=["sebi"], ck="2026-12-27")
# ---- END round-95 investment-complaint-route, investor-kyc-on-hold
# ---- BEGIN round-95 flat-gst-checker, minor-bank-account-rules (GST rate table, RBI directions read 27 and 28 December 2026)
Q("flat-gst", "misc", "The builder is charging GST on my flat. Is it right?",
  "While the flat is being built, GST is usually 5% of the price, or 1% for a small flat costing ₹45 lakh or less. There is none if you pay everything after the "
  "completion certificate. The page works out yours.",
  tl=["flat-gst-checker", "home-purchase-path", "property-buyer-checklist"],
  alt=["builder charging gst on flat", "gst on under construction flat", "gst on ready to move flat", "affordable flat 1 percent gst", "flat kharidne par gst"],
  kw="gst flat apartment builder under construction ready completion certificate affordable carpet area", s=["gst"], ck="2026-12-28")
Q("minor-bank-account", "family", "Can my child open a bank account?",
  "Yes, at any age, with a parent or guardian running it. From age 10 a bank may let the child run it alone, within its own limits. At 18 the bank needs a new signature, photo and "
  "KYC papers.",
  tl=["minor-bank-account-rules", "child-income-clubbing-calculator"],
  alt=["minor bank account rules", "bank account for 10 year old", "minor turned 18 bank account", "mother as guardian in bank account", "bacche ka bank account"],
  kw="child minor kid bank savings account open operate guardian mother age 18", s=["rbi"], ck="2026-12-28")
# ---- END round-95 flat-gst-checker, minor-bank-account-rules
# ---- BEGIN round-98 tax-year-of-this-money, paid-by-31-march-checker (Income-tax Act, 2025; RBI, SEBI, PFRDA and e-Pay Tax pages read 28 December 2026)
Q("money-which-year", "filing", "My March salary was paid in April. Which tax year is it in?",
  "Salary counts on the day it was due or the day it was paid, whichever came first. So pay due on 31 March belongs to the year ending that day, even if it "
  "reaches you in April. Rent, interest, dividends and sales each have their own rule.",
  tl=["tax-year-of-this-money", "tds-credit-year-mismatch-helper"],
  alt=["march salary paid in april which year", "bonus paid in next financial year", "fd interest taxable in which year", "march ki salary april mein aayi", "rent for march received in april"],
  kw="march salary april which year due paid arrears bonus rent interest dividend sale", s=["itd"], ck="2026-12-28")
Q("paid-by-31-march", "deductions", "I gave a PPF cheque on 31 March. Does it count for this year?",
  "Maybe not. RBI told banks in 2010, for the older PPF scheme, to use the day the cheque clears. We could not open today’s rules. For funds, NPS and "
  "insurance it is not confirmed either. Pay early and keep proof of when it arrived.",
  tl=["paid-by-31-march-checker", "march-tax-saver", "cheque-credit-time-checker"],
  alt=["ppf cheque 31 march counts", "elss units allotted in april", "insurance premium paid on 31 march by card", "upi payment on 31 march for 80c", "31 march ko cheque diya to chalega"],
  kw="cheque 31 march ppf elss nps premium upi card count cleared deadline last day", s=["rbi", "sebi", "pfrda"], ck="2026-12-28")
# ---- END round-98 tax-year-of-this-money, paid-by-31-march-checker
# ---- BEGIN round-98 child-turns-18-checklist, senior-doorstep-banking (section 99(1)(c); RBI directions read 28 December 2026)
Q("child-turns-18", "family", "My child is turning 18. What should we do?",
  "From the 18th birthday, what their savings earn is their own income, not a parent’s. The bank, demat, mutual funds, PPF and Sukanya all need the child’s own signature and papers. "
  "The page gives you a dated list.",
  tl=["child-turns-18-checklist", "minor-bank-account-rules"],
  alt=["child turned 18 pan bank ppf tax", "minor to major what to do", "clubbing when child turns 18", "minor to major mutual fund demat", "sukanya account after 18"],
  kw="child turns eighteen 18 major adult minor pan ppf sukanya demat mutual fund clubbing", s=["itd", "rbi"], ck="2026-12-28")
Q("doorstep-banking", "misc", "Can the bank give services at home to a senior citizen?",
  "Often, yes. RBI asks most banks to serve people over 70, and people with a certified illness or disability, at home: cash, cheques, drafts, KYC papers and life certificates. "
  "Charges vary, so ask first. Co-operative banks may choose.",
  tl=["senior-doorstep-banking", "bank-complaint-escalation"],
  alt=["bank services at home for senior citizen", "doorstep banking", "bank home visit for old parents", "life certificate at home", "bank refused doorstep banking"],
  kw="doorstep home visit bank senior citizen elderly disabled bedridden cash delivery life certificate", s=["rbi"], ck="2026-12-28")
# ---- END round-98 child-turns-18-checklist, senior-doorstep-banking
# ---- BEGIN round-99 budget-proposal-or-law, bank-debit-hold-helper (Finance Act, 2026; RBI KYC directions, paragraph 68, read 28 December 2026)
Q("budget-law-yet", "filing", "Is a Budget change applicable now?",
  "Not from the speech or the Bill alone. An income-tax change is law only after Parliament passes the Finance Act and the President signs it. Even then each change has "
  "its own start date. The page helps you check one change.",
  tl=["budget-proposal-or-law", "what-changed-for-me"],
  alt=["is budget 2027 change applicable now", "finance bill or finance act", "new budget slab from when", "budget kab se lagu hoga", "budget proposal or law"],
  kw="budget proposed enacted law finance bill act assent president applicable start date", s=["itd"], ck="2026-12-28")
Q("bank-account-hold", "misc", "My bank froze my account. What should I do?",
  "Ask the bank in writing who asked for the hold: the bank itself, police, a tax office, a court, or pending KYC. That decides who can lift it. If the bank did it, explain "
  "the payment with proof quickly. The page gives your next step and a letter.",
  tl=["bank-debit-hold-helper", "bank-complaint-escalation"],
  alt=["bank froze my account suspicious transaction", "account frozen by cyber crime", "lien on my bank account", "bank account freeze ho gaya", "how to unfreeze bank account"],
  kw="bank account frozen freeze hold lien debit police cyber crime attached suspicious", s=["rbi"], ck="2026-12-28")
# ---- END round-99 budget-proposal-or-law, bank-debit-hold-helper
# ---- BEGIN round-100 home-loan-certificate-reader, insurance-premium-gst-checker (Income-tax Act, 2025; PIB 2163555 and 2167151, read 28 December 2026)
Q("home-loan-certificate-use", "salary", "What do I do with my home loan interest certificate?",
  "Give your employer your share of the interest and principal, with the lender’s name, address and PAN. The first certificate is an estimate. Get the final one after 31 March "
  "and use it in your return. The page splits the totals between borrowers.",
  tl=["home-loan-certificate-reader", "home-loan-tax-calculator"],
  alt=["home loan provisional interest certificate", "provisional or final home loan certificate", "split home loan certificate between co borrowers", "home loan ka interest certificate"],
  kw="home loan interest certificate provisional final principal employer proof co-borrower share", s=["itd"], ck="2026-12-28")
Q("insurance-premium-gst", "misc", "Is there GST on my health or life insurance premium?",
  "Not on a policy you buy for yourself or your family, from 22 September 2025. That covers term, savings, ULIP, family floater and senior citizen policies. Group cover can still have "
  "GST. The page checks your dates and gives a letter to the insurer.",
  tl=["insurance-premium-gst-checker", "health-insurance-80d-calculator"],
  alt=["gst on health insurance premium", "gst on term insurance", "insurer charged gst on premium", "insurance premium par gst", "gst on group health insurance"],
  kw="gst insurance premium health life term group policy exempt charged refund", s=["pib"], ck="2026-12-28")
# ---- END round-100 home-loan-certificate-reader, insurance-premium-gst-checker
# ---- BEGIN round-101 tenant-reported-rent-check, basic-demat-charge-checker (AIS FAQs; SEBI circulars of June 2024 and December 2025, read 28 December 2026)
Q("tenant-rent-mismatch", "filing", "The rent in my AIS is wrong. What should I do?",
  "Compare it with your monthly rent times the months. A deposit, advance rent or a co-owner’s share often explains the gap. Ask the tenant to correct a mistake, and give feedback in the AIS. "
  "Declare the rent that is yours, even if it does not show.",
  tl=["tenant-reported-rent-check", "ais-matcher"],
  alt=["rent showing in ais wrong", "tenant reported wrong rent", "landlord rent mismatch in ais", "deposit shown as rent in ais", "ais mein rent galat hai"],
  kw="rent ais tenant landlord reported mismatch deposit advance co-owner feedback", s=["efile"], ck="2026-12-28")
Q("basic-demat-charge", "invest", "Can my demat account have no yearly charge?",
  "Yes, if it is your only demat account as sole or first holder and holds up to ₹4 lakh. Up to ₹10 lakh, the most is ₹100 a year. Your provider should change it by itself, unless you agreed "
  "to a regular account. The page has a letter.",
  tl=["basic-demat-charge-checker", "investment-complaint-route"],
  alt=["demat annual charge zero bsda", "what is bsda", "demat amc charges", "convert demat account to bsda", "demat account ka yearly charge"],
  kw="demat bsda basic services account annual maintenance charge amc zero free", s=["sebi"], ck="2026-12-28")
# ---- END round-101 tenant-reported-rent-check, basic-demat-charge-checker
# ---- BEGIN round-102 salary-certificate-correction (sections 397(3)(f) and 202; rules 203, 215 and 219 as first notified, read 28 December 2026)
Q("salary-certificate-wrong", "filing", "My Form 130 or Form 16 is wrong. What should I do?",
  "Compare it with your payslips. Wrong TDS, salary, PAN or dates: only your employer can correct them, so ask in writing. A deduction it left out can still go in your "
  "return, if you are entitled and have proof. The page writes a request for you.",
  tl=["salary-certificate-correction", "missing-tds-chaser", "form-16-reader"],
  alt=["form 130 wrong details", "form 16 correction request", "form 16 not matching payslip", "wrong pan in form 16", "form 16 galat hai"],
  kw="form 130 form 16 wrong correct employer payslip mismatch certificate revised", s=["itd"], ck="2026-12-28")
# ---- END round-102 salary-certificate-correction
# ---- BEGIN round-103 itr-without-form-130 (section 395(4); rules 203, 215 and 245 as first notified, read 28 December 2026)
Q("file-without-salary-certificate", "filing", "My employer has not given me Form 16 or Form 130. Can I still file?",
  "Yes. Add up salary and TDS from your payslips, then check both with Form 26AS (Form 168 from 2026-27). You do not send the certificate with an online return. The page shows "
  "what is missing and writes a request to your employer.",
  tl=["itr-without-form-130", "missing-tds-chaser", "tds-certificate-tracker"],
  alt=["file itr without form 16", "employer not giving form 16", "no form 130 from old employer", "company closed no form 16", "form 16 nahi mila"],
  kw="file itr without form 16 form 130 not received payslips employer closed", s=["itd"], ck="2026-12-28")
# ---- END round-103 itr-without-form-130
# ---- BEGIN round-104 itr-e-verification-checker, ppf-maturity-choices, pf-claim-rejected (portal e-verify pages, PPF Scheme 2019, PIB notes; read 28 December 2026)
Q("return-verify-last-day", "filing", "I filed my return. By when must I verify it?",
  "Within 30 days of the day you filed it. In time, it counts from the day you filed. Late, you must ask the department to accept the delay, and it can count from the day you verify. "
  "Never verified, it does not count. The page gives your date.",
  tl=["itr-e-verification-checker"], alt=["e verify last date", "itr v 30 days", "forgot to e verify itr", "late e verification of return", "itr verify nahi kiya"],
  kw="verify return last day everify itr-v 30 days condonation", s=["itd"], ck="2026-12-28")
Q("ppf-after-15-years", "deductions", "My PPF has completed 15 years. What can I do?",
  "Close it, leave it to earn interest, or go on depositing for 5 more years. For the last one, give Form 4 within one year of maturity. Miss that and you can never deposit in it again. "
  "The page works out your dates.",
  tl=["ppf-maturity-choices", "ppf-calculator"], alt=["ppf matured what to do", "ppf extension form 4", "extend ppf after 15 years", "ppf maturity date", "ppf 15 saal ke baad"],
  kw="ppf matured maturity extend extension 15 years form 4 close", s=["nsi"], ck="2026-12-28")
Q("pf-claim-rejected", "salary", "My PF claim was rejected. What should I do?",
  "Find which record does not match: name, birth date, leaving date, bank or Aadhaar. With a verified Aadhaar you can correct most of them yourself online, then claim again. "
  "The page shows who can fix each one and gives a message to copy.",
  tl=["pf-claim-rejected", "name-mismatch-checker"], alt=["pf claim rejected reason", "epf withdrawal rejected", "date of exit missing pf", "pf bank account not verified", "pf claim reject ho gaya"],
  kw="pf epf claim rejected reject mismatch date of exit kyc grievance", s=["pib"], ck="2026-12-28")
# ---- END round-104 itr-e-verification-checker, ppf-maturity-choices, pf-claim-rejected
# ---- BEGIN round-105 change-tax-regime-when-filing, salary-not-paid-on-time, gst-notice-explainer (section 202(4) of the 2025 Act; Code on Wages sections 17, 45; CGST Act and Rules; read 28 December 2026)
Q("switch-regime-at-filing", "regime", "My employer used the new regime. Can I claim the old one when I file?",
  "Yes, if you have no business income and file by the due date. You pick the regime in the return, whatever your employer used (section 202(4)(b), old 115BAC). A late return is taxed in "
  "the new regime. The page shows your saving, refund and the papers to keep.",
  tl=["change-tax-regime-when-filing", "form-16-reader"], br=["file-on-time-to-keep-old-regime"],
  alt=["employer deducted new regime can i claim old", "change regime while filing itr", "form 16 new regime want old", "forgot to tell employer old regime", "regime badalna itr"],
  kw="employer used deducted new regime claim old switch change filing return", s=["itd"], ck="2026-12-28")
Q("company-not-paying-salary", "salary", "My company has not paid my salary. What can I do?",
  "Monthly pay is due by the 7th of the next month. After leaving, it is due within two working days. Write to the employer first, then claim at the labour office, normally within "
  "three years. The page counts the days and gives a letter.",
  tl=["salary-not-paid-on-time", "full-and-final-settlement-calculator"],
  alt=["company not paying salary", "salary not paid on time", "salary delay complaint", "unpaid wages labour office", "salary nahi mili"],
  kw="company employer not paying paid salary unpaid late wages complaint labour", s=["indiacode"], ck="2026-12-28")
Q("gst-notice-received", "gst", "I got a GST notice. What does it mean and when must I reply?",
  "Look for the form number. ASMT-10 asks about a mismatch, GSTR-3A means a missed return, REG-17 may cancel your registration, DRC-01 proposes a tax demand. Each has its own last date, and "
  "a late reply can cost you. The page explains twelve of them.",
  tl=["gst-notice-explainer", "gst-late-fee-interest-calculator"],
  alt=["GST notice received DRC-01", "asmt-10 reply", "reg-17 reply time", "gstr-3a notice", "gst ka notice aaya"],
  kw="gst notice drc-01 drc asmt-10 reg-17 gstr-3a show cause reply", s=["cbic"], ck="2026-12-28")
# ---- END round-105 change-tax-regime-when-filing, salary-not-paid-on-time, gst-notice-explainer
# ---- BEGIN round-108 scss-maturity-choices (SCSS 2019 and its 2023 amendment, as reproduced; read 28 December 2026)
Q("scss-after-5-years", "deductions", "My SCSS account is maturing. Can I extend it?",
  "Yes, for 3 years at a time. Give Form 4 within one year of maturity. The rate is the SCSS rate on the maturity day. Closing in the first year of an extension costs 1% of the deposit. "
  "The page gives your dates. Confirm them with your branch.",
  tl=["scss-maturity-choices", "scss-calculator"], alt=["scss matured what to do", "scss extension form 4", "extend senior citizen savings scheme", "scss premature closure penalty", "scss 5 saal baad"],
  kw="scss matured maturity extend extension three years form 4 close early premature penalty", s=["nsi"], ck="2026-12-28")
# ---- END round-108 scss-maturity-choices
# ---- BEGIN round-109 pm-vidyalaxmi-checker, pmay-interest-subsidy-checker, ayushman-70-checker (PIB notes, read 28 December 2026)
Q("pm-vidyalaxmi-interest-help", "misc", "Can I get the PM-Vidyalaxmi interest subsidy on my education loan?",
  "Maybe, if you have a merit seat at a listed college and the family earns less than ₹8 lakh a year. It pays 3 points of the rate, on up to ₹10 lakh, during the course and one more year. "
  "Places are limited. The bank and the scheme decide.",
  tl=["pm-vidyalaxmi-checker", "education-loan-emi-calculator"], alt=["pm vidyalaxmi eligibility", "education loan interest subsidy", "csis education loan", "education loan subsidy income limit"],
  kw="vidyalaxmi vidyalakshmi csis subvention subsidy education loan college", s=["pib"], ck="2026-12-28")
Q("pm-awas-home-loan-subsidy", "misc", "Can I get the PM Awas subsidy on my home loan?",
  "Maybe, for a first home in a town: family income up to ₹9 lakh, home up to ₹35 lakh and 120 square metres, loan up to ₹25 lakh. It pays at most ₹1.80 lakh over five years. "
  "The lender and the scheme decide.",
  tl=["pmay-interest-subsidy-checker", "home-purchase-path"], alt=["pmay home loan subsidy", "pmay urban 2.0 eligibility", "pm awas yojana income limit", "home loan interest subsidy scheme"],
  kw="pmay awas yojana subsidy home loan urban clss iss", s=["pib"], ck="2026-12-28")
Q("ayushman-card-at-70", "misc", "Can my parent get the Ayushman card at 70?",
  "Yes, at any income. It gives up to ₹5 lakh of hospital cover a year. People with CGHS, ECHS or another government scheme must choose one. ESI or a private policy can stay. "
  "Never share an OTP with a caller. Confirm at 14555.",
  tl=["ayushman-70-checker", "senior-doorstep-banking"], alt=["ayushman card above 70", "vay vandana card", "ayushman card with cghs", "70 saal ayushman card"],
  kw="ayushman vay vandana pmjay senior 70 hospital card cghs echs", s=["pib"], ck="2026-12-28")
# ---- END round-109 pm-vidyalaxmi-checker, pmay-interest-subsidy-checker, ayushman-70-checker
# ---- BEGIN round-110 refund-not-received, pmjjby-pmsby-cover-checker (portal manuals and PIB notes, read 28 December 2026)
Q("refund-late-or-failed", "filing", "My refund is late or failed. What do I do?",
  "The portal says 4 to 5 weeks from e-verifying is usual. Late? Send a grievance on the portal, to CPC-ITR. Failed? Fix and validate your bank account, then use Refund Reissue. "
  "Ignore messages with a refund link: they are fake.",
  tl=["refund-not-received", "refund-estimator"], alt=["refund failed what to do", "refund issued but not in bank", "itr refund late complaint", "refund reissue request", "refund grievance"],
  kw="refund late failed reissue grievance not credited bank", s=["efile"], ck="2026-12-28")
Q("pmjjby-pmsby-claim", "misc", "How does the family claim PMJJBY or PMSBY money?",
  "Go to the bank that took the ₹436 or ₹20 and ask for the claim form. PMJJBY pays ₹2 lakh on death from any cause, PMSBY ₹2 lakh on death by accident. "
  "The insurer decides. Never pay a fee to get it.",
  tl=["pmjjby-pmsby-cover-checker", "death-in-family-path"], alt=["pmjjby claim after death", "pmsby accident claim", "2 lakh bank insurance claim", "pmjjby age limit 55", "436 bima claim kaise kare"],
  kw="pmjjby pmsby claim nominee death accident 2 lakh jeevan jyoti suraksha bima", s=["pib"], ck="2026-12-28")
# ---- END round-110 refund-not-received, pmjjby-pmsby-cover-checker
# ---- BEGIN round-111 life-certificate-due-checker, consumer-complaint-route, train-ticket-refund-calculator (PIB notes and the Act, read 28 December 2026)
Q("life-certificate-when-due", "misc", "When is a pensioner’s life certificate due?",
  "Central government pension: every November, or from October at 80. EPFO (EPS) pension: one year from the last one, in any month. Other pensions: ask the office. "
  "Use the phone app, a bank or a post office. Hang up on callers who want an OTP.",
  tl=["life-certificate-due-checker", "senior-doorstep-banking"], alt=["life certificate last date", "jeevan pramaan kaise kare", "pension stopped life certificate", "digital life certificate online", "eps life certificate validity"],
  kw="life certificate jeevan pramaan pensioner november eps pension stopped", s=["pib"], ck="2026-12-28")
Q("consumer-complaint-how", "misc", "How do I file a consumer complaint?",
  "Write to the seller, then call the free helpline 1915. Not settled? File in a consumer commission, online on e-Jagriti or on paper. The District one takes prices up to ₹50 lakh, "
  "with no fee up to ₹5 lakh. The limit is two years.",
  tl=["consumer-complaint-route", "bank-complaint-escalation"], alt=["consumer court complaint online", "consumer helpline 1915", "seller not giving refund", "consumer court fee", "grahak shikayat kaise kare"],
  kw="consumer complaint court commission 1915 e-jagriti seller refund defective", s=["pib", "indiacode"], ck="2026-12-28")
Q("train-ticket-refund", "misc", "How much comes back if I cancel a train ticket?",
  "Confirmed ticket: 72 hours or more before, only a flat charge is cut. From 72 to 24 hours, 25% of the fare. From 24 to 8 hours, 50%. Under 8 hours, nothing comes back. "
  "RAC or waiting list: ₹60 each.",
  tl=["train-ticket-refund-calculator", "failed-transaction-compensation-calculator"], alt=["train ticket cancellation charges", "irctc refund rules", "waiting ticket refund", "train late refund", "tatkal ticket refund"],
  kw="train railway irctc ticket cancel refund charge waiting rac tatkal", s=["pib"], ck="2026-12-28")
# ---- END round-111 life-certificate-due-checker, consumer-complaint-route, train-ticket-refund-calculator
# ---- BEGIN round 113 gst-lut-renewal-checker, efiling-login-recovery, pan-correction-guide (official pages read 28 December 2026)
Q("lut-renewal", "biz", "Do I need to renew my LUT every year?",
  "Yes. A letter of undertaking covers one financial year. File a new Form GST RFD-11 before your first export bill on or after 1 April. Forgot? File it now: "
  "the officer may accept it late. Otherwise you may have to pay IGST first and claim it back.",
  tl=["gst-lut-renewal-checker", "gst-export-checker"], alt=["lut renewal", "gst lut last date", "forgot to file lut", "export without lut", "rfd-11 filing"],
  kw="lut letter of undertaking renewal rfd-11 export expired year", s=["cbic"], ck="2026-12-28")
Q("efiling-login-lost", "filing", "I forgot my income tax portal password. How do I get back in?",
  "Type www.incometax.gov.in yourself and use Forgot Password. You can reset with an OTP to the portal’s mobile and email, your Aadhaar mobile, a validated bank account, net banking or a "
  "digital signature. None of these? Call 1800 103 0025. Never use a link from a message.",
  tl=["efiling-login-recovery", "tax-message-scam-checker"], alt=["forgot income tax portal password", "income tax account locked", "reset password without mobile number", "income tax login problem", "efiling user id forgot"],
  kw="login password forgot reset locked unlock efiling portal user id otp", s=["efile"], ck="2026-12-28")
Q("pan-correction-how", "filing", "How do I correct my name or date of birth on my PAN?",
  "Ask Protean or UTIITSL for a change in PAN details, not a new PAN. Attach a paper that shows the right detail. For date of birth, Aadhaar is not on the official list for a new PAN; "
  "a Class 10 certificate or passport is. The number stays the same.",
  tl=["pan-correction-guide", "name-mismatch-checker"], alt=["pan correction", "pan card name change", "pan card date of birth correction", "pan name change after marriage", "lost pan card"],
  kw="pan card correction change name date of birth address reprint lost duplicate", s=["efile"], ck="2026-12-28")
# ---- END round 113 gst-lut-renewal-checker, efiling-login-recovery, pan-correction-guide

# ---- BEGIN round 114 home-loan-balance-transfer-calculator, domestic-help-salary-planner, leave-carry-forward-checker (read 27 December 2026)
Q("home-loan-transfer", "money", "Should I move my home loan to another bank?",
  "Only if the interest you save is more than all the costs: processing, legal, valuation and stamp duty. Ask your present bank for a lower rate first. For a floating home loan in your own name, "
  "RBI’s rules mostly bar a charge for closing it early.",
  tl=["home-loan-balance-transfer-calculator", "loan-prepayment-charge-checker"], alt=["home loan balance transfer", "home loan transfer to another bank", "refinance home loan", "home loan takeover", "switch home loan bank"],
  kw="home loan balance transfer move switch bank lower rate refinance break even", s=["rbi"], ck="2026-12-27")
Q("domestic-help-pay", "money", "How do I work out my maid’s salary after leave?",
  "Divide the monthly pay by 30 (or 26). Multiply by the unpaid days off and take that away. Take back an advance a little at a time, and keep a signed note or UPI record of each payment.",
  tl=["domestic-help-salary-planner", "minimum-wage-checker"], alt=["maid salary calculator", "maid salary leave cut", "house help salary slip", "domestic help bonus", "bai ki salary"],
  kw="maid cook driver nanny servant domestic help salary leave cut advance bonus slip", s=["indiacode"], ck="2026-12-27")
Q("leave-carry-forward", "salary", "Can my company lapse my unused leave?",
  "If the labour code covers you, not simply. Up to 30 days of earned leave carry forward, refused leave carries with no limit, and you can ask for cash at the end of the year. "
  "It covers workers in places with 10 or more, not mainly managers.",
  tl=["leave-carry-forward-checker", "leave-encashment-calculator"], alt=["can company lapse my leave", "leave carry forward rule", "earned leave lapse", "unused leave at year end", "company refused leave encashment"],
  kw="leave lapse carry forward unused earned privilege year end encash company policy", s=["indiacode"], ck="2026-12-27")
# ---- END round 114 home-loan-balance-transfer-calculator, domestic-help-salary-planner, leave-carry-forward-checker
# ---- BEGIN round 115 labour-code-salary-impact, motor-insurance-renewal-check, gig-social-security-checker, vehicle-scrappage-benefit-checker (read 28 December 2026)
Q("labour-code-take-home", "salary", "Will the new labour code cut my take-home salary?",
  "It may, if your basic pay is less than half of your total pay. The part of your allowances above half then counts as wages, so PF and gratuity can go up. "
  "If your PF is cut only on the ceiling, little may change. The page shows the figure for your pay.",
  tl=["labour-code-salary-impact", "in-hand-salary-calculator"], alt=["new labour code take home salary", "50% basic pay rule", "labour code pf increase", "wage code salary structure", "naya labour code salary"],
  kw="labour code wage 50 percent basic half take home fall pf gratuity ctc structure", s=["pib"], ck="2026-12-28")
Q("motor-claim-or-bonus", "money", "Should I claim a small car repair or keep my no-claim bonus?",
  "Compare two sums. One is what the insurer would pay after your own share. The other is the bonus you would lose until you win it back. Claim only if the first is bigger. "
  "Ask your insurer how far the bonus drops.",
  tl=["motor-insurance-renewal-check", "vehicle-total-cost-of-ownership"], alt=["car insurance renewal no claim bonus", "ncb calculator", "small car repair claim or not", "bike insurance renewal", "car insurance expired"],
  kw="car bike motor insurance no claim bonus ncb repair renewal idv expired", s=["pib"], ck="2026-12-28")
Q("gig-worker-register", "misc", "Can a delivery or cab-app worker register for social security?",
  "Yes, from age 16, free, on e-Shram with Aadhaar and a mobile number. The official note leaves out people who pay income tax or have PF or ESI. "
  "We found no notice that the new insurance or pension schemes have started.",
  tl=["gig-social-security-checker", "gig-worker-earnings-calculator"], alt=["gig worker social security registration", "e-shram for delivery boy", "gig worker benefits", "platform worker registration", "cab driver e-shram"],
  kw="gig platform worker eshram e-shram register social security benefits delivery cab rider", s=["pib", "indiacode"], ck="2026-12-28")
Q("old-car-scrap-or-sell", "money", "Should I scrap my old car or sell it?",
  "Add up the scrap centre’s offer, the road tax cut on a new vehicle and the registration fee you save. If a buyer pays more than that, sell. "
  "The state decides the tax cut, so ask first. Only a registered centre gives the certificate you need.",
  tl=["vehicle-scrappage-benefit-checker", "vehicle-total-cost-of-ownership"], alt=["old car scrappage benefit", "scrap or sell old car", "vehicle scrapping policy", "certificate of deposit vehicle", "purani gaadi scrap"],
  kw="scrap scrapping scrappage old car bike vehicle certificate deposit road tax cut resale", s=["pib", "indiacode"], ck="2026-12-28")
# ---- END round 115 labour-code-salary-impact, motor-insurance-renewal-check, gig-social-security-checker, vehicle-scrappage-benefit-checker

def pages(ui):
    E = ui.E
    n_calc = len(_tools(ui))
    n_open = sum(1 for b in ui.BR if not b["ended"])
    text, data = _data(ui)
    body = (
        f'<article class="bp ask">{ui.crumb((None, "Ask TaxBachat"))}'
        f'<h1>Ask TaxBachat</h1>'
        f'<p class="lede">Type a tax question in your own words, in English or Hinglish. You get a short answer and the pages that '
        f'cover it, and if it is about how much tax you pay, the sum worked out in both regimes.</p>'
        f'<p class="ask-note"><b>This is a search, not a chatbot.</b> It matches your words against TaxBachat’s own pages: '
        f'{n_open} tax breaks, {n_calc} calculators and {len(text)} common questions. There is no AI model and no server, '
        f'and it can be wrong or miss your case. When it has no answer it says so and offers to hand your question to Claude or '
        f'ChatGPT, with this site as context. Information, not advice.</p>'
        f'<form class="plate ask-form" id="ask-form" autocomplete="off" role="search">'
        f'<label class="ask-l" for="ask-q">Your tax question</label>'
        f'<div class="ask-row"><input type="text" id="ask-q" name="q" maxlength="300" enterkeyhint="search" '
        f'placeholder="For example: how much tax on 18 lakh salary?" aria-describedby="ask-priv">'
        f'<button class="btn" type="submit">Ask</button>'
        f'<button class="btn ghost" type="button" id="ask-mic" aria-pressed="false" hidden>Speak</button></div>'
        f'<p class="small" id="ask-vstat" role="status" aria-live="polite" style="margin:8px 0 0"></p>'
        f'<div class="ask-lang" id="ask-lang" hidden><label for="ask-lng">Speak in</label>'
        f'<select id="ask-lng"><option value="en-IN">English (India)</option><option value="hi-IN">Hindi</option></select></div>'
        f'<div class="ask-voice" id="ask-voice" hidden role="group" aria-label="Before you use the microphone">'
        f'<p><b>Before you use the microphone.</b> Speech recognition is done by your browser, and it may send the audio to its speech '
        f'service (in Chrome, that is Google). TaxBachat never receives it. Typing avoids this. Nothing starts until you press Continue.</p>'
        f'<button class="btn small" type="button" id="ask-voice-ok">Continue</button>'
        f'<button class="btn ghost small" type="button" id="ask-voice-no">Type instead</button></div>'
        # seo-perf PX6: the microphone row is shown before first paint where the browser can use it (ask-ui.js wires it
        # up), so the privacy line below does not move when the script runs.
        f'<script>if(window.SpeechRecognition||window.webkitSpeechRecognition)document.getElementById("ask-mic").hidden='
        f'document.getElementById("ask-lang").hidden=false</script>'
        f'<p class="small" id="ask-priv" style="margin:10px 0 0">What you type stays in this browser. It leaves only if you click '
        f'“Ask Claude” or “Ask ChatGPT”. This conversation is kept in this tab only and is gone when you close it.</p></form>'
        f'<div><p class="small" style="margin:18px 0 0" id="ask-chips-l">Try one of these</p>'
        f'<ul class="ask-chips" id="ask-chips" aria-labelledby="ask-chips-l"></ul></div>'
        f'<div class="ask-log" id="ask-log" role="log" aria-live="polite" aria-relevant="additions" aria-label="Answers"></div>'
        f'<p class="small" style="margin-top:18px"><button class="lnk" type="button" id="ask-clear" hidden>Clear this conversation</button></p>'
        f'<noscript><p class="hint">This page needs JavaScript to search. Without it, open <a href="#ask-all">all the questions and answers</a> below, or browse <a href="{ui.BASE}all/">every tax break</a> '
        f'or the <a href="{ui.BASE}calculators/">calculators</a>.</p></noscript>'
        f'<section class="ask-how prose"><h2>How it works, and what it can’t do</h2>'
        + ui.bullets([
            "<b>Matching.</b> Your question is cleaned up (lower case, common spellings, Hinglish such as “kitna tax” or “naukri badli”), "
            "then ranked against the curated answers, every break and every calculator with a small keyword search (BM25).",
            "<b>Numbers.</b> Amounts and ages in your question (“18 lakh”, “rent 25k a month”, “I’m 62”) are picked out. If you ask how "
            "much tax you pay, the sum is run on the site’s own tax engine in both regimes, for a resident individual, and shown with its "
            "assumptions.",
            "<b>Not covered.</b> Your own papers, a notice you received, a dispute, or anything that needs judgement. For those the answer says "
            "so, and you can hand the question on or see a chartered accountant.",
            "<b>Hand-off.</b> “Ask Claude” and “Ask ChatGPT” open those sites with your question and a link to TaxBachat’s "
            f'<a href="{ui.SITE}/breaks.md">breaks.md</a> already in the prompt. They are separate services with their own privacy terms.',
            "<b>Microphone, optional.</b> Off until you press Speak and agree to the note above; hidden where your browser has no speech "
            "recognition."]) + '</section>' + _answers(ui, text) + '</article>')
    return [dict(
        rel="ask/",
        title=f"Ask TaxBachat: tax questions answered from this site | {ui.C.SITE_NAME}",
        desc="Ask a tax question in English or Hinglish and get a short answer, the matching tax breaks and calculators, and your "
             "income tax worked out in both regimes. A search over TaxBachat’s own pages, not a chatbot.",
        body=body, css=CSS, scripts=("tax.js", "t/leave-lib.js", "t/ask-index.js", "t/ask-core.js", "t/ask-ui.js"), data=data)]
