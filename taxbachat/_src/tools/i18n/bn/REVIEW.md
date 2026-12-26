# Bengali (bn): native-speaker review checklist

STATUS in `__init__.py` is `"draft"`: the Bengali was written with machine help (translated from the Hindi package,
with the English keys alongside) and has not been read by a Bengali-speaking reviewer. Set it to `"reviewed"` (with the
date and reviewer below) only once every box is ticked.

## What to read

- [ ] `__init__.py`: CHROME (the words around each calculator page) and `add_season()` (the filing-season strip).
- [ ] `ui.py` (E): labels, buttons, hints and the result sentences of the first six calculators, the site menu and footer.
- [ ] `runtime.py` (P): the templates (the Bengali side) of each pattern. `$1`, `$2`.. are numbers, dates or words the
      calculator fills in; check the sentence reads well with each in place (try one of the example inputs).
      Bengali attaches case endings to a filled-in amount with a hyphen ("₹50,000-এর", "$1-এ"); check these read
      naturally, and that "-এর"/"-র" and "-এ"/"-তে" fit what is filled in.
- [ ] `words.py` (W): "new"/"old", months, states and other fragments that are put inside sentences.
- [ ] `calc/<slug>.py`, one per page: PAGE (title, desc, h1, lede, small, secs) and the page's own E, W, P.
      Some PAGE texts are split into pieces around a figure (f-strings); read them as built, on the page.
- [ ] Each built page at `bn/<slug>/`, read in a browser with the example inputs and a few of your own; a sentence
      left in English is a missing entry (tests/lang_bn.js lists the ones it finds).

## Terms chosen (check each; change everywhere at once if a better everyday word exists)

| English | Bengali used | Note |
|---|---|---|
| tax / income tax | কর / আয়কর | |
| new regime / old regime | নতুন ব্যবস্থা / পুরনো ব্যবস্থা | newspapers also write "নতুন কর কাঠামো"; spelling পুরনো (not পুরোনো) used throughout |
| deduction | ছাড় | also used for "exemption" of HRA ("HRA-র ছাড়"); the tax-free part is "করমুক্ত অংশ" |
| standard deduction | স্ট্যান্ডার্ড ডিডাকশন | loanword kept, as Bengali tax news writes it |
| rebate / surcharge / cess | রিবেট / সারচার্জ / সেস | loanwords, often with the English in brackets |
| advance tax / self-assessment tax | অগ্রিম কর / সেলফ-অ্যাসেসমেন্ট কর | |
| professional tax | বৃত্তিকর (professional tax) | the West Bengal name; check for other states' readers |
| capital gains, short-/long-term | মূলধনী লাভ, স্বল্পমেয়াদি / দীর্ঘমেয়াদি | |
| loss | লোকসান | |
| interest / rent / salary / basic pay | সুদ / ভাড়া / বেতন / মূল বেতন | |
| dearness allowance | মহার্ঘ ভাতা (DA) | |
| employer | নিয়োগকর্তা | |
| resident / non-resident | বাসিন্দা / অনাবাসী | |
| home loan / principal | গৃহঋণ / আসল | |
| section / Act / rule | ধারা / আইন / নিয়ম | |
| tax year / financial year / assessment year | কর বছর / আর্থিক বছর / মূল্যায়ন বছর | "নির্ধারণ বর্ষ" is also seen |
| due date / instalment | শেষ তারিখ (নির্ধারিত তারিখ) / কিস্তি | |
| senior citizen | প্রবীণ নাগরিক | |
| payslip | বেতনের স্লিপ (payslip) | |
| labour codes | শ্রম বিধি (labour codes) | |
| presumptive tax | আনুমানিক কর (presumptive tax) | |
| withdrawal (SWP) | তোলা | |
| file (a return) / save | জমা দেওয়া / সেভ করা | |

Loanwords kept in Bengali script on purpose: ক্যালকুলেটর, রিটার্ন, রিফান্ড, ডিভিডেন্ড, টার্নওভার, অডিট, ফান্ড,
ইক্যুইটি, স্ল্যাব, প্রিমিয়াম, পেনশন, গ্র্যাচুইটি, পেরোল, স্টেটমেন্ট, লিংক, প্রোফাইল, শেয়ার, ব্রোকারেজ, ইনডেক্সেশন.

## What to check

- [ ] Meaning: the Bengali says what the English says, no more and no less. Hedged English ("usually", "may") stays hedged.
- [ ] Register: plain, everyday (চলিত) Bengali a salaried reader understands, not সাধু ভাষা; polite "আপনি" forms
      (লিখুন, দিন, দেখুন). The English term in brackets where readers know the English better.
- [ ] Legal names stay exact: section numbers (80C, 80CCD(1B), 234C, ধারা 393), form names (ITR-2, Form 16, Form 26AS),
      Act names and years are as in English.
- [ ] Numbers: Latin digits with Indian grouping (₹12,00,000; ₹1.5 লাখ). Never Bengali digits (০-৯).
- [ ] Dates: "31 জুলাই 2027" (day, Bengali month name, year), as `bn_date()` writes them.
- [ ] Quoted English legal text ("every month or part of a month") stays in English inside the Bengali sentence.
- [ ] Every page still says it is information, not advice, and that the English page prevails if the two differ.
- [ ] Spelling is consistent across files (e.g. পুরনো, সেভ, ক্যালেন্ডার, ব্রাউজার).
- [ ] A few English UI strings come from shared code with no table entry yet; see the agent report (e.g. rbar.js
      "See result" is covered by an E entry in ui.py).

## After review

- [ ] Fixes made in the files above; `python3 build.py` and `node tests/lang_bn.js` pass.
- [ ] STATUS = "reviewed"; reviewer and date: ____________________

## round-64

- [ ] `calc/reinvestment_deadline_tracker.py` (page bn/reinvestment-deadline-tracker/): the reinvestment last dates for a long-term gain (sections 82, 85, 86): the form labels, the status words, the clawback warnings and the two "Before you rely on it" sections. Machine-assisted draft: check the terms for "Capital Gains Account Scheme" (kept close to English), "lock-in" and "deposit", and that section numbers (82, 85, 86, 54, 54EC, 54F) are as in English.
- [ ] `calc/business_limits_meter.py` (business-limits-meter): the business limits meter: PAGE, the form, the status of each limit, the notes and the four patterns (verdict, receipts line, share of receipts, share text).
- [ ] `calc/penalty_and_waiver_calculator.py` (bn/penalty-and-waiver-calculator/): জরিমানা (penalty), মকুব (waiver), কম আয় দেখানো (under-reporting), ভুল তথ্য (misreporting), কর নির্ধারণ আধিকারিক; ধারা নম্বর ইংরেজির মতো।
<!-- round-64 tax-demand-interest-calculator -->
- [ ] `calc/tax_demand_interest_calculator.py` (tax demand interest calculator, section 411, old 220): PAGE, E and P. Terms chosen here: notice of demand = “ডিমান্ড নোটিস”; instalments, waiver and appeal = “কিস্তি, মকুব আর আপিল”. The month-counting words are copied from this package's TDS late interest page. Machine-drafted: check that the 30-day last date, the 1% a month interest, the instalment (411(5)), waiver (411(7)) and appeal (411(12)) sentences read naturally.
- [ ] `calc/appeal_deadline_and_fee_calculator.py` (appeal-deadline-and-fee-calculator: last date, fee and form for an
      income tax appeal, sections 358 and 362). Terms chosen: Commissioner (Appeals) = কমিশনার (আপিল); Appellate Tribunal =
      আপিল ট্রাইব্যুনাল; rectification = সংশোধনের (rectification) আদেশ; waiver application (section 440) = মকুবের আবেদন (ধারা 440). Check that the legal names
      read naturally and that "notice of demand" and "grounds of appeal" in brackets are clear.
<!-- round-64 rent-arrears-calculator -->
- [ ] `calc/rent_arrears_calculator.py` (bn/rent-arrears-calculator/: rent arrears and unpaid rent recovered later, section 23, old 25A): PAGE, E and P. Terms chosen: arrears of rent = “বকেয়া ভাড়া”; unrealised rent = “অনাদায়ী ভাড়া”; income from house property = “বাড়ির সম্পত্তি থেকে আয়” (as on the rental income page). Machine-drafted: check that the 30% and 70% sentences read naturally.
<!-- round-64 business-asset-sale-calculator -->
- [ ] `calc/business_asset_sale_calculator.py` (bn/business-asset-sale-calculator/: depreciation and sale of a business asset, sections 33, 41(1)(c) and 74(2), (3)): PAGE, the form, the result, notes and patterns. Terms chosen: block of assets = সম্পদের ব্লক; depreciation = অবচয়; written-down value = লিখিত মূল্য (WDV); short-term capital gain = স্বল্পমেয়াদি মূলধনী লাভ. Machine-drafted: check that the block, written-down value and short-term gain sentences read naturally and that section numbers are as in English.
<!-- round-64 tax-time-limits-checker -->
- [ ] `calc/tax_time_limits_checker.py` (bn/tax-time-limits-checker/: is a notice in time, sections 270(4), 270(9), 282 and 287(8)): PAGE, E and P. Terms chosen: Scrutiny notice (section 270(8)) = যাচাইয়ের (scrutiny) নোটিস (ধারা 270(8)); Notice to show cause (section 281) = কারণ দর্শানোর নোটিস (ধারা 281); Notice about escaped income (section 280) = বাদ পড়া আয়ের নোটিস (ধারা 280); Rectification = সংশোধন (rectification). Machine-drafted: check that the time-limit sentences (nine months, three months, four years and three months, six years at ₹50 lakh) read naturally and that section numbers are as in English. Also adds the "What next" label "Is the notice in time?" to calc/appeal_deadline_and_fee_calculator.py.

- [ ] `calc/return_routes_2026_27.py` (return-routes-2026-27: 2026-27 due date, belated, revised and updated return windows, the
      section 428 fees and section 423 interest). Terms chosen: belated = বিলম্বিত; revised = সংশোধিত; updated return = আপডেটেড রিটার্ন (ITR-U); condonation = দেরি মাফ; late fee = লেট ফি. Check that the route names and the fee
      sentences read naturally.
- [ ] `calc/property_buyer_checklist.py` (bn/property-buyer-checklist/: the property buyer tax checklist: TDS and its dates, the stamp duty value gap, the cash limit, the NRI seller). Terms: stamp duty value = স্ট্যাম্প ডিউটি মূল্য (as in this package's property TDS page); seller = বিক্রেতা; non-resident = অনাবাসী (NRI); income from other sources = অন্যান্য উৎস থেকে আয়. Check that the cash-limit and gap sentences read naturally.
<!-- round-64 defective-return-checker -->
- [ ] `calc/defective_return_checker.py` (bn/defective-return-checker/: which of the four rule 166(1) conditions makes a return defective, how to fix it, the 15 days of section 263(7)(a)): PAGE, E and P. Terms chosen: defective return = ত্রুটিপূর্ণ রিটার্ন; updated return = আপডেটেড রিটার্ন; invalid = অবৈধ; Assessing Officer = অ্যাসেসিং অফিসার (as on the appeal page). Portal button names stay in English.
<!-- round-64 lock-in-break-tax-checker -->
- [ ] `calc/lock_in_break_tax_checker.py` (bn/lock-in-break-tax-checker/: a house sold, a policy stopped or a deposit broken too early, Schedule XV paragraphs 4 and 5, sections 82 and 86): PAGE, the form, the result, notes and patterns. Terms chosen: lock-in = “লক-ইন”; added back = “আবার যোগ হয়”; safe date = “নিরাপদ তারিখ”; deduction = ছাড় (কাটতি); exemption = অব্যাহতি; capital gains = মূলধনী লাভ. Machine-drafted: check that the item names and the safe-date lines read naturally.
<!-- round-64 amt-calculator -->
- [ ] `calc/amt_calculator.py` (bn/amt-calculator/: alternate minimum tax, section 206(2), old 115JC): PAGE, the form, the result, notes and patterns. Terms chosen: alternate minimum tax = বিকল্প ন্যূনতম কর (AMT); adjusted total income = সমন্বিত মোট আয়; regular tax = সাধারণ কর; credit carried forward = পরের বছরে নেওয়া ক্রেডিট. Machine-drafted: check that the adjusted total income, regular tax and credit sentences read naturally and that section and form numbers are as in English.

<!-- round-64 compliance-penalty-finder -->
- [ ] `calc/compliance_penalty_finder.py` (bn/compliance-penalty-finder/: fees and penalties for missed filings, sections 427 to 430, 439 to 471 as the Finance Act, 2026 changed them): PAGE, form, result, notes and patterns. Terms chosen: fee = “ফি”; penalty = “জরিমানা”; most it can be = “সর্বোচ্চ”. Machine-drafted: check that the fee/penalty distinction reads naturally, and that section numbers (427, 428(c), 454, 465(1)(d)) and old numbers (234E, 271B, 271FA) are as in English.

<!-- round-64 nri-share-fund-tax-calculator -->
- [ ] `calc/nri_share_fund_tax_calculator.py` (nri-share-fund-tax-calculator: NRI tax on Indian shares and mutual funds, sections 196, 197, 198 and 156, TDS refund or balance): PAGE, E and P. Terms chosen: non-resident = অনাবাসী; resident = আবাসী; basic exemption = মৌলিক ছাড়ের সীমা; rebate = রিবেট; short-term / long-term gains = স্বল্পমেয়াদি / দীর্ঘমেয়াদি লাভ; listed = তালিকাভুক্ত; surcharge = সারচার্জ; cess = সেস; refund = রিফান্ড. Machine-drafted: check that the rule that the unused basic exemption and the rebate are for residents only reads clearly, and that the quoted words of the Act read naturally.
<!-- round-64 corporate-action-cost-calculator -->
- [ ] `calc/corporate_action_cost_calculator.py` (bn/corporate-action-cost-calculator/: the cost and holding date of each lot after a bonus issue, a rights issue or a demerger; sections 90(6), 73 and 2(101)): PAGE, E and P. Terms chosen: bonus issue = বোনাস ইস্যু, rights issue = রাইটস ইস্যু, demerger = ডিমার্জার, lot = লট, allotment = বরাদ্দ (allotment), rights entitlement = রাইটসের অধিকার, net book value = নিট বুক ভ্যালু, net worth = নিট ওয়ার্থ, long-term = দীর্ঘমেয়াদি. Machine-assisted draft: a native reader should check that the verdict and copy lines read naturally.
<!-- round-64 reit-invit-distribution-calculator -->
- [ ] `calc/reit_invit_distribution_calculator.py` (bn/reit-invit-distribution-calculator/: a REIT or InvIT payout split into taxable and exempt parts, the specified sum of section 92(2)(k) and the new cost per unit, sections 223 and 72(4), Schedule V Sl. 3 to 5): PAGE, the form, the result, notes and patterns. Terms chosen: payout = পেআউট; repayment of debt or capital = ঋণ বা মূলধন ফেরত; specified sum = নির্দিষ্ট অঙ্ক (specified sum); issue price = ইস্যু দাম; exempt = ছাড়প্রাপ্ত; unit = ইউনিট. Machine-drafted: check that the repayment and specified-sum lines read naturally and that section numbers are as in English.
<!-- round-64 bonus-dividend-stripping-checker -->
- [ ] `calc/bonus_dividend_stripping_checker.py` (bn/bonus-dividend-stripping-checker/: is a loss on shares or units bought just before a record date ignored, section 175(8) to (10); the cost moved to bonus units): PAGE, the form, the result, notes and patterns. Terms chosen: record date = রেকর্ড তারিখ; loss ignored = যে লোকসান ধরা হয় না; buying window = কেনার সময়সীমা; selling window = বেচার সময়সীমা; exempt dividend or income = করমুক্ত ডিভিডেন্ড বা আয়. Machine-drafted: check that the window and verdict lines read naturally with dates filled in.
<!-- round-64 bond-debenture-tax-calculator -->
- [ ] `calc/bond_debenture_tax_calculator.py` (bn/bond-debenture-tax-calculator/: a listed or unlisted bond or debenture, a market-linked debenture or a zero-coupon bond sold or redeemed; sections 2(101), 76 and 197, TDS under 393(1)): PAGE, the form, the result, notes and patterns. Terms chosen: listed = তালিকাভুক্ত; unlisted = অতালিকাভুক্ত; market-linked debenture = মার্কেট-লিঙ্কড ডিবেঞ্চার; zero-coupon bond = জিরো-কুপন বন্ড; short-term / long-term = স্বল্পমেয়াদি / দীর্ঘমেয়াদি; capital gain = মূলধনী লাভ; indexation = ইনডেক্সেশন. Machine-drafted: check that the type names and the loss and TDS notes read naturally.
