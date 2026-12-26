# Assamese (অসমীয়া): native-speaker review checklist

STATUS in `__init__.py` is `"draft"`: the Assamese was written with machine help, from the Hindi package
(`tools/i18n/hi/`) and the English keys, and has not been read by an Assamese-speaking reviewer. Set it to
`"reviewed"` (with the date and reviewer below) only once every box is ticked.

## What to read

- [ ] `ui.py` (E): labels, buttons, hints and the result sentences of the first six calculators, the site menu and
      footer, the words the shared scripts write (the A4 block: "Result", "See result", "Printed on {day}" ...) and the
      offline page (`offline/as/`).
- [ ] `runtime.py` (P): the templates (the Assamese side) of each pattern. `$1`, `$2`.. are numbers, dates or words
      the calculator fills in; check the sentence reads well with each in place (try one of the example inputs). The
      block at the end covers the Copy result / WhatsApp lines (share sentences, "label: value" rows).
- [ ] `words.py` (W): "new"/"old" (নতুন/পুৰণি), months, states and other fragments put inside sentences.
- [ ] `calc/<slug>.py`, one per page (20): PAGE (title, desc, h1, lede, small, secs) and the page's own E, W, P.
- [ ] Each built page at `as/<slug>/`, read in a browser with the example inputs and a few of your own; a sentence
      left in English is a missing entry (`node tests/lang_as.js` and `node tests/i18n_parity.js --lang as` list them).

## Terms chosen (check each, and keep one spelling across files)

| English | Assamese used | Note |
|---|---|---|
| tax / income tax | কৰ / আয়কৰ | |
| regime (new/old) | ব্যৱস্থা (নতুন/পুৰণি ব্যৱস্থা) | |
| salary / basic pay | দৰমহা / মূল দৰমহা | |
| dearness allowance | মহঙা বানচ (DA) | check: some readers use মহাৰ্ঘ ভাট্টা |
| allowance | ভাট্টা | |
| deduction / exemption / rebate | কৰ্তন / ৰেহাই / ৰেহাই (rebate) | rebate keeps the English word in brackets |
| interest | সুত | |
| refund | ৰিফাণ্ড | loanword |
| return (ITR) | ৰিটাৰ্ণ; "file" = দাখিল কৰা | |
| due date | শেষ তাৰিখ | |
| advance tax / self-assessment tax | অগ্ৰিম কৰ / স্ব-মূল্যায়ন কৰ | |
| cess / surcharge | উপকৰ (cess) / অধিভাৰ (surcharge) | |
| capital gains (short/long-term) | মূলধনী লাভ (চুটিম্যাদী/দীৰ্ঘম্যাদী) | |
| loss | লোকচান | |
| employer | নিয়োগকৰ্তা | |
| professional tax | বৃত্তি কৰ (professional tax) | |
| slab rate | স্লেবৰ হাৰ | loanword |
| assessment year / financial year | মূল্যায়ন বৰ্ষ / বিত্তীয় বৰ্ষ | |
| presumptive tax | আনুমানিক কৰ (presumptive tax) | |
| gratuity / pension | গ্ৰেচুইটি / পেঞ্চন | loanwords |
| landlord / tenant | ঘৰৰ গৰাকী / ভাড়াতীয়া | |
| stamp duty value | ষ্টাম্প মাচুল মূল্য | |
| fee | মাচুল | |
| penalty | জৰিমনা | |
| director / partner | সঞ্চালক / অংশীদাৰ | |
| Assessing Officer | মূল্যায়ন বিষয়া (Assessing Officer) | |

Loanwords kept in Assamese spelling: কেলকুলেটৰ, ৰিফাণ্ড, ৰিটাৰ্ণ, প্ৰিমিয়াম, টাৰ্নঅভাৰ, ব্ৰ’কাৰেজ, ডিমেট, ইউনিট,
ফাণ্ড, ক্ৰিপ্ট’, ষ্টেকিং, প’ৰ্টেল, ষ্টেটমেণ্ট, চালান, পেৰ’ল, ডিভাইচ, ব্ৰাউজাৰ. Codes stay Latin: TDS, TCS, HRA, PF,
NPS, CTC, PAN, UPI, AIS, ITR-1..4, Form 16/26AS/121/130/141, section numbers (80C, 80CCD(1B), 234C, ধাৰা 393).

## What to check

- [ ] Meaning: the Assamese says what the English says, no more and no less. Hedged English ("usually", "may") stays
      hedged.
- [ ] Register: plain everyday Assamese a salaried reader in Guwahati would write, not literary; the English term in
      brackets where readers know the English better.
- [ ] Letters: Assamese ৰ and ৱ throughout (never Bengali র or ব for wa); apostrophe forms such as হ’ব, হ’লে, ক’ত use
      the curly ’.
- [ ] Postpositions after figures are written with a space (`$1 ৰ`, `$1 ত`, `₹50 লাখতকৈ`): check this reads naturally
      with a ₹ amount or a date in place, or whether ৰ/ত should be joined some other way.
- [ ] Legal names stay exact: section numbers, form names, Act names and years are as in English.
- [ ] Numbers: Latin digits with Indian grouping (₹12,00,000; ₹1.5 লাখ). Never Assamese digits (০-৯).
- [ ] Dates: "31 জুলাই 2027" (day, Assamese month, year), as `as_date()` writes them; months in `words.py`.
- [ ] Every page still says it is information, not advice (এয়া তথ্য, পৰামৰ্শ নহয়), and that the English page
      prevails if the two differ (CHROME `tail`).
- [ ] Copy result and the WhatsApp message read well (`runtime.py` end block; `__init__.py` adds tag-less copies of
      the `<em>` entries).

## After review

- [ ] Fixes made in the files above; `python3 build.py`, `python3 tests/i18n_coverage.py --lang as --all`,
      `node tests/i18n_parity.js --lang as` and `node tests/lang_as.js` pass.
- [ ] STATUS = "reviewed"; reviewer and date: ____________________

## round-64

- [ ] `calc/reinvestment_deadline_tracker.py` (page as/reinvestment-deadline-tracker/): the reinvestment last dates for a long-term gain (sections 82, 85, 86): the form labels, the status words, the clawback warnings and the two "Before you rely on it" sections. Machine-assisted draft: check the terms for "Capital Gains Account Scheme" (kept close to English), "lock-in" and "deposit", and that section numbers (82, 85, 86, 54, 54EC, 54F) are as in English.
- [ ] `calc/business_limits_meter.py` (business-limits-meter): the business limits meter: PAGE, the form, the status of each limit, the notes and the four patterns (verdict, receipts line, share of receipts, share text).
- [ ] `calc/penalty_and_waiver_calculator.py` (as/penalty-and-waiver-calculator/): জৰিমনা (penalty), ৰেহাই (waiver), কম আয় দেখুওৱা (under-reporting), ভুল তথ্য (misreporting), কৰ নিৰ্ধাৰণ বিষয়া; ধাৰা নম্বৰ ইংৰাজীৰ দৰে।
<!-- round-64 tax-demand-interest-calculator -->
- [ ] `calc/tax_demand_interest_calculator.py` (tax demand interest calculator, section 411, old 220): PAGE, E and P. Terms chosen here: notice of demand = “দাবীৰ জাননী”; instalments, waiver and appeal = “কিস্তি, ৰেহাই আৰু আপীল”. The month-counting words are copied from this package's TDS late interest page. Machine-drafted: check that the 30-day last date, the 1% a month interest, the instalment (411(5)), waiver (411(7)) and appeal (411(12)) sentences read naturally.
- [ ] `calc/appeal_deadline_and_fee_calculator.py` (appeal-deadline-and-fee-calculator: last date, fee and form for an
      income tax appeal, sections 358 and 362). Terms chosen: Commissioner (Appeals) = কমিছনাৰ (আপীল); Appellate Tribunal =
      আপীল ট্ৰাইবিউনেল; rectification = সংশোধনৰ (rectification) আদেশ; waiver application (section 440) = ৰেহাইৰ আবেদন (ধাৰা 440). Check that the legal names
      read naturally and that "notice of demand" and "grounds of appeal" in brackets are clear.
<!-- round-64 rent-arrears-calculator -->
- [ ] `calc/rent_arrears_calculator.py` (as/rent-arrears-calculator/: rent arrears and unpaid rent recovered later, section 23, old 25A): PAGE, E and P. Terms chosen: arrears of rent = “বাকী ভাড়া”; unrealised rent = “অনাদায়ী ভাড়া”; income from house property = “ঘৰ-সম্পত্তিৰ পৰা আয়” (as on the rental income page). Machine-drafted: check that the 30% and 70% sentences read naturally.
<!-- round-64 business-asset-sale-calculator -->
- [ ] `calc/business_asset_sale_calculator.py` (as/business-asset-sale-calculator/: depreciation and sale of a business asset, sections 33, 41(1)(c) and 74(2), (3)): PAGE, the form, the result, notes and patterns. Terms chosen: block of assets = সম্পত্তিৰ ব্লক; depreciation = অৱক্ষয়; written-down value = লিখিত মূল্য (WDV); short-term capital gain = চুটিম্যাদী মূলধনী লাভ. Machine-drafted: check that the block, written-down value and short-term gain sentences read naturally and that section numbers are as in English.
<!-- round-64 tax-time-limits-checker -->
- [ ] `calc/tax_time_limits_checker.py` (as/tax-time-limits-checker/: is a notice in time, sections 270(4), 270(9), 282 and 287(8)): PAGE, E and P. Terms chosen: Scrutiny notice (section 270(8)) = পৰীক্ষণৰ (scrutiny) নোটিচ (ধাৰা 270(8)); Notice to show cause (section 281) = কাৰণ দৰ্শোৱাৰ নোটিচ (ধাৰা 281); Notice about escaped income (section 280) = বাদ পৰা আয়ৰ নোটিচ (ধাৰা 280); Rectification = সংশোধন (rectification). Machine-drafted: check that the time-limit sentences (nine months, three months, four years and three months, six years at ₹50 lakh) read naturally and that section numbers are as in English. Also adds the "What next" label "Is the notice in time?" to calc/appeal_deadline_and_fee_calculator.py.

- [ ] `calc/return_routes_2026_27.py` (return-routes-2026-27: 2026-27 due date, belated, revised and updated return windows, the
      section 428 fees and section 423 interest). Terms chosen: belated = পলমকৈ; revised = সংশোধিত; updated return = আপডেট কৰা ৰিটাৰ্ণ (ITR-U); condonation = পলম ক্ষমা; late fee = পলম মাচুল. Check that the route names and the fee
      sentences read naturally.
- [ ] `calc/property_buyer_checklist.py` (as/property-buyer-checklist/: the property buyer tax checklist: TDS and its dates, the stamp duty value gap, the cash limit, the NRI seller). Terms: stamp duty value = ষ্টাম্প মাচুল মূল্য (as in this package's property TDS page); seller = বিক্ৰেতা; non-resident = অনাবাসী (NRI); income from other sources = অন্য উৎসৰ পৰা আয়. Check that the cash-limit and gap sentences read naturally.
<!-- round-64 defective-return-checker -->
- [ ] `calc/defective_return_checker.py` (as/defective-return-checker/: which of the four rule 166(1) conditions makes a return defective, how to fix it, the 15 days of section 263(7)(a)): PAGE, E and P. Terms chosen: defective return = ত্ৰুটিপূৰ্ণ ৰিটাৰ্ণ; updated return = আপডেটেড ৰিটাৰ্ণ; invalid = অবৈধ; notice = জাননী; Assessing Officer = এছেছিং অফিচাৰ (as on the appeal page). Portal button names stay in English.
<!-- round-64 lock-in-break-tax-checker -->
- [ ] `calc/lock_in_break_tax_checker.py` (as/lock-in-break-tax-checker/: a house sold, a policy stopped or a deposit broken too early, Schedule XV paragraphs 4 and 5, sections 82 and 86): PAGE, the form, the result, notes and patterns. Terms chosen: lock-in = “লক-ইন”; added back = “পুনৰ যোগ হয়”; safe date = “সুৰক্ষিত তাৰিখ”; deduction = কৰ্তন; exemption = ৰেহাই; capital gains = মূলধনী লাভ. Machine-drafted: check that the item names and the safe-date lines read naturally.
<!-- round-64 amt-calculator -->
- [ ] `calc/amt_calculator.py` (as/amt-calculator/: alternate minimum tax, section 206(2), old 115JC): PAGE, the form, the result, notes and patterns. Terms chosen: alternate minimum tax = বিকল্প ন্যূনতম কৰ (AMT); adjusted total income = সমন্বিত মুঠ আয়; regular tax = সাধাৰণ কৰ; credit carried forward = আগলৈ নিয়া ক্ৰেডিট. Machine-drafted: check that the adjusted total income, regular tax and credit sentences read naturally and that section and form numbers are as in English.

<!-- round-64 compliance-penalty-finder -->
- [ ] `calc/compliance_penalty_finder.py` (as/compliance-penalty-finder/: fees and penalties for missed filings, sections 427 to 430, 439 to 471 as the Finance Act, 2026 changed them): PAGE, form, result, notes and patterns. Terms chosen: fee = “মাচুল”; penalty = “জৰিমনা”; most it can be = “সৰ্বোচ্চ”. Machine-drafted: check that the fee/penalty distinction reads naturally, and that section numbers (427, 428(c), 454, 465(1)(d)) and old numbers (234E, 271B, 271FA) are as in English.

<!-- round-64 nri-share-fund-tax-calculator -->
- [ ] `calc/nri_share_fund_tax_calculator.py` (nri-share-fund-tax-calculator: NRI tax on Indian shares and mutual funds, sections 196, 197, 198 and 156, TDS refund or balance): PAGE, E and P. Terms chosen: non-resident = অনাবাসী; resident = বাসিন্দা; basic exemption = মৌলিক ৰেহাইৰ সীমা; rebate = ৰিবেট; short-term / long-term gains = চুটিম্যাদী / দীৰ্ঘম্যাদী লাভ; listed = তালিকাভুক্ত; surcharge = অধিভাৰ; cess = চেছ; refund = ৰিফাণ্ড. Machine-drafted: check that the rule that the unused basic exemption and the rebate are for residents only reads clearly, and that the quoted words of the Act read naturally.
<!-- round-64 corporate-action-cost-calculator -->
- [ ] `calc/corporate_action_cost_calculator.py` (as/corporate-action-cost-calculator/: the cost and holding date of each lot after a bonus issue, a rights issue or a demerger; sections 90(6), 73 and 2(101)): PAGE, E and P. Terms chosen: bonus issue = বোনাছ ইছ্যু, rights issue = ৰাইটছ ইছ্যু, demerger = ডিমাৰ্জাৰ, lot = লট, allotment = আবণ্টন (allotment), rights entitlement = ৰাইটছৰ অধিকাৰ, net book value = নিট বুক ভেল্যু, net worth = নেটৱৰ্থ, long-term = দীৰ্ঘম্যাদী. Machine-assisted draft: a native reader should check that the verdict and copy lines read naturally.
<!-- round-64 reit-invit-distribution-calculator -->
- [ ] `calc/reit_invit_distribution_calculator.py` (as/reit-invit-distribution-calculator/: a REIT or InvIT payout split into taxable and exempt parts, the specified sum of section 92(2)(k) and the new cost per unit, sections 223 and 72(4), Schedule V Sl. 3 to 5): PAGE, the form, the result, notes and patterns. Terms chosen: payout = পেআউট; repayment of debt or capital = ঋণ বা মূলধন ঘূৰাই দিয়া; specified sum = নিৰ্দিষ্ট ধন (specified sum); issue price = ইছ্যু মূল্য; exempt = ৰেহাইপ্ৰাপ্ত; dividend = লাভাংশ (dividend). Machine-drafted: check that the repayment and specified-sum lines read naturally and that section numbers are as in English.
<!-- round-64 bonus-dividend-stripping-checker -->
- [ ] `calc/bonus_dividend_stripping_checker.py` (as/bonus-dividend-stripping-checker/: is a loss on shares or units bought just before a record date ignored, section 175(8) to (10); the cost moved to bonus units): PAGE, the form, the result, notes and patterns. Terms chosen: record date = ৰেকৰ্ড তাৰিখ; loss ignored = এৰা লোকচান; buying window = কিনাৰ সময়সীমা; selling window = বেচাৰ সময়সীমা; exempt dividend or income = কৰমুক্ত ডিভিডেণ্ড বা আয়. Machine-drafted: check that the window and verdict lines read naturally with dates filled in.
<!-- round-64 bond-debenture-tax-calculator -->
- [ ] `calc/bond_debenture_tax_calculator.py` (as/bond-debenture-tax-calculator/: a listed or unlisted bond or debenture, a market-linked debenture or a zero-coupon bond sold or redeemed; sections 2(101), 76 and 197, TDS under 393(1)): PAGE, the form, the result, notes and patterns. Terms chosen: listed = তালিকাভুক্ত; unlisted = তালিকাভুক্ত নোহোৱা; market-linked debenture = মাৰ্কেট-লিংকড ডিবেঞ্চাৰ; zero-coupon bond = জিৰ’-কুপন বণ্ড; short-term / long-term = চুটিম্যাদী / দীৰ্ঘম্যাদী; capital gain = মূলধনী লাভ; indexation = ইণ্ডেক্সেচন. Machine-drafted: check that the type names and the loss and TDS notes read naturally.
