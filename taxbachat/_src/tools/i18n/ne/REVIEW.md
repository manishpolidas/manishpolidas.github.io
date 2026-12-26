# Nepali (ne): native-speaker review checklist

STATUS in `__init__.py` is `"draft"`: the Nepali was written with machine help (from the Hindi package, string by
string) and has not been read by a Nepali speaker. It is meant for Nepali speakers in India (Sikkim, Darjeeling,
Kalimpong, the North-East, Uttarakhand, Himachal) dealing with **Indian** income tax: Indian forms, Indian sections,
the Gregorian calendar and Indian months, never Nepal's tax terms (no VS dates, no Nepal "आय विवरण" usage).
Set STATUS to `"reviewed"` (with the date and reviewer below) only once every box is ticked.

## What to read

- [ ] `ui.py` (E): labels, buttons, hints, the site menu and footer, the result sentences of the first six
      calculators, the shared-script words (A4: "Skip to calculator", "Result", "Printed on {day}" ...), the copy/share
      sentences and the offline page (`offline/ne/`).
- [ ] `runtime.py` (P): the templates of each pattern. `$1`, `$2`.. are amounts, dates or words the calculator fills in;
      read each sentence with an example in place. The block at the end is the "Copy result" / WhatsApp text.
- [ ] `words.py` (W): "new"/"old" (नयाँ/पुरानो), months, states and other fragments put inside sentences.
- [ ] `calc/<slug>.py`, one per page (20): PAGE (title, desc, h1, lede, small, secs) and the page's own E, W, P.
      Many PAGE texts are split into several string pieces around `{...}` values: read them joined.
- [ ] Each built page at `ne/<slug>/`, in a browser, with the example inputs and a few of your own.

## Terms chosen (check each; change in every file if you change one)

| English | Nepali used | Note |
| --- | --- | --- |
| regime (new/old) | व्यवस्था (नयाँ/पुरानो) | प्रणाली is also common; व्यवस्था kept short and plain |
| salary | तलब | not वेतन (Hindi) |
| result | नतिजा | |
| enter (a figure) | हाल्नुहोस् | |
| deduction / exemption / rebate | कटौती / छुट / छुट (rebate) | rebate keeps the English in brackets |
| taxable / tax-free | करयोग्य / करमुक्त | |
| resident / non-resident | बासिन्दा / गैर-बासिन्दा | |
| employer | रोजगारदाता | |
| home loan, principal | घर ऋण, साँवा | |
| landlord / tenant | घरबेटी / भाडावाल | |
| advance tax, self-assessment tax | अग्रिम कर, स्व-निर्धारण कर | |
| surcharge, cess | अधिभार (surcharge), उपकर (cess) | |
| capital gains, short/long-term | पुँजीगत लाभ, अल्पकालीन/दीर्घकालीन | |
| deposit (bank) | निक्षेप; a PPF/SSY deposit: जम्मा | |
| post office | हुलाक | |
| statement (TDS) | विवरण | |
| page | पेज | पृष्ठ is more formal |
| financial year / assessment year | आर्थिक वर्ष / निर्धारण वर्ष | |
| senior citizen | ज्येष्ठ नागरिक | |
| buyer / seller | किन्ने / बेच्ने | |
| stamp duty value | स्टाम्प शुल्क मूल्य | |

## Loanwords kept (check they read naturally)

क्याल्कुलेटर, रिटर्न, रिफन्ड, स्ल्याब, फारम (but `Form 16`, `Form 141` stay in Latin), प्रोफाइल, सेभ, कपी, डाउनलोड,
पोर्टल, बोनस, इन्सेन्टिभ, सेयर, फन्ड, युनिट, ब्रोकरेज, डिम्याट, एक्सचेन्ज, क्रिप्टो, स्टेकिङ, माइनिङ, एयरड्रप,
ग्र्याच्युटी, पेन्सन, बीमा, प्रिमियम, लक-इन, ट्रेडर, अडिट, लेट शुल्क, एप, अफलाइन, डिभाइस, ब्राउजर.

## What to check

- [ ] Meaning: the Nepali says what the English says, no more and no less. Hedged English ("usually", "may") stays hedged.
- [ ] Register: plain, everyday Nepali as written in Sikkim/Darjeeling, polite `-नुहोस्` forms, no Sanskritised words
      where a common one exists; no Hindi words left (आपका, वेतन, में, है...; `tests/lang_ne.js` looks for some).
- [ ] Legal names stay exact: section numbers (80C, 80CCD(1B), 234C, धारा 393), form names (ITR-2, Form 16, Form 26AS),
      Act names and years are as in English.
- [ ] Numbers: Latin digits with Indian grouping (₹12,00,000; ₹1.5 लाख). Never Devanagari digits.
- [ ] Dates: "31 जुलाई 2027" (day, Nepali spelling of the English month, year): जनवरी, फेब्रुअरी, मार्च, अप्रिल, मे,
      जुन, जुलाई, अगस्ट, सेप्टेम्बर, अक्टोबर, नोभेम्बर, डिसेम्बर.
- [ ] Sentences with `$n` read well with each value (e.g. "$1 व्यवस्थामा" with नयाँ/पुरानो; "$1 को" after an amount).
- [ ] Postpositions joined or spaced consistently: "तलबमा", but "₹50,000 सम्म" / "$1 मा" (spaced after a figure).
- [ ] Every page still says it is information, not advice, and that the English page prevails if the two differ.
- [ ] Spelling is consistent (one spelling per word across files): अङ्क, अङ्ग्रेजी, सम्पत्ति, पुँजीगत, कम्पनी.
- [ ] The offline page (`offline/ne/`): title, description and text.

## After review

- [ ] Fixes made in the files above; `python3 build.py`, `python3 tests/i18n_coverage.py --lang ne --all`,
      `node tests/i18n_parity.js --lang ne` and `node tests/lang_ne.js` pass.
- [ ] STATUS = "reviewed"; reviewer and date: ____________________

## round-64

- [ ] `calc/reinvestment_deadline_tracker.py` (page ne/reinvestment-deadline-tracker/): the reinvestment last dates for a long-term gain (sections 82, 85, 86): the form labels, the status words, the clawback warnings and the two "Before you rely on it" sections. Machine-assisted draft: check the terms for "Capital Gains Account Scheme" (kept close to English), "lock-in" and "deposit", and that section numbers (82, 85, 86, 54, 54EC, 54F) are as in English.
- [ ] `calc/business_limits_meter.py` (business-limits-meter): the business limits meter: PAGE, the form, the status of each limit, the notes and the four patterns (verdict, receipts line, share of receipts, share text).
- [ ] `calc/penalty_and_waiver_calculator.py` (ne/penalty-and-waiver-calculator/): जरिवाना (penalty), मिनाहा (waiver), कम आय देखाउनु (under-reporting), गलत जानकारी (misreporting), कर निर्धारण अधिकारी; धारा नम्बर अंग्रेजीजस्तै।
<!-- round-64 tax-demand-interest-calculator -->
- [ ] `calc/tax_demand_interest_calculator.py` (tax demand interest calculator, section 411, old 220): PAGE, E and P. Terms chosen here: notice of demand = “माग सूचना”; instalments, waiver and appeal = “किस्ता, मिनाहा र पुनरावेदन”. The month-counting words are copied from this package's TDS late interest page. Machine-drafted: check that the 30-day last date, the 1% a month interest, the instalment (411(5)), waiver (411(7)) and appeal (411(12)) sentences read naturally.
- [ ] `calc/appeal_deadline_and_fee_calculator.py` (appeal-deadline-and-fee-calculator: last date, fee and form for an
      income tax appeal, sections 358 and 362). Terms chosen: Commissioner (Appeals) = आयुक्त (पुनरावेदन); Appellate Tribunal =
      पुनरावेदन न्यायाधिकरण; rectification = सच्याउने (rectification) आदेश; waiver application (section 440) = छुटको निवेदन (धारा 440). Check that the legal names
      read naturally and that "notice of demand" and "grounds of appeal" in brackets are clear.
<!-- round-64 rent-arrears-calculator -->
- [ ] `calc/rent_arrears_calculator.py` (ne/rent-arrears-calculator/: rent arrears and unpaid rent recovered later, section 23, old 25A): PAGE, E and P. Terms chosen: arrears of rent = “बक्यौता भाडा”; unrealised rent = “नउठेको भाडा”; income from house property = “घर सम्पत्तिबाट आय” (as on the rental income page). Machine-drafted: check that the 30% and 70% sentences read naturally.
<!-- round-64 business-asset-sale-calculator -->
- [ ] `calc/business_asset_sale_calculator.py` (ne/business-asset-sale-calculator/: depreciation and sale of a business asset, sections 33, 41(1)(c) and 74(2), (3)): PAGE, the form, the result, notes and patterns. Terms chosen: block of assets = सम्पत्तिको ब्लक; depreciation = ह्रास; written-down value = लिखित मूल्य (WDV); short-term capital gain = अल्पकालीन पुँजीगत लाभ. Machine-drafted: check that the block, written-down value and short-term gain sentences read naturally and that section numbers are as in English.
<!-- round-64 tax-time-limits-checker -->
- [ ] `calc/tax_time_limits_checker.py` (ne/tax-time-limits-checker/: is a notice in time, sections 270(4), 270(9), 282 and 287(8)): PAGE, E and P. Terms chosen: Scrutiny notice (section 270(8)) = छानबिन (scrutiny) सूचना (दफा 270(8)); Notice to show cause (section 281) = कारण देखाउ सूचना (दफा 281); Notice about escaped income (section 280) = छुटेको आयको सूचना (दफा 280); Rectification = सच्याइ (rectification). Machine-drafted: check that the time-limit sentences (nine months, three months, four years and three months, six years at ₹50 lakh) read naturally and that section numbers are as in English. Also adds the "What next" label "Is the notice in time?" to calc/appeal_deadline_and_fee_calculator.py.

- [ ] `calc/return_routes_2026_27.py` (return-routes-2026-27: 2026-27 due date, belated, revised and updated return windows, the
      section 428 fees and section 423 interest). Terms chosen: belated = विलम्बित; revised = संशोधित; updated return = अद्यावधिक रिटर्न (ITR-U); condonation = ढिलाइ माफी; late fee = ढिला शुल्क. Check that the route names and the fee
      sentences read naturally.
- [ ] `calc/property_buyer_checklist.py` (ne/property-buyer-checklist/: the property buyer tax checklist: TDS and its dates, the stamp duty value gap, the cash limit, the NRI seller). Terms: stamp duty value = स्टाम्प शुल्क मूल्य (as in this package's property TDS page); seller = बिक्रेता; non-resident = अनिवासी (NRI); income from other sources = अन्य स्रोतबाट आय. Check that the cash-limit and gap sentences read naturally.
<!-- round-64 defective-return-checker -->
- [ ] `calc/defective_return_checker.py` (ne/defective-return-checker/: which of the four rule 166(1) conditions makes a return defective, how to fix it, the 15 days of section 263(7)(a)): PAGE, E and P. Terms chosen: defective return = त्रुटिपूर्ण रिटर्न; updated return = अपडेटेड रिटर्न; invalid = अमान्य; notice = सूचना; Assessing Officer = कर निर्धारण अधिकारी (as on the appeal page). Portal button names stay in English.
<!-- round-64 lock-in-break-tax-checker -->
- [ ] `calc/lock_in_break_tax_checker.py` (ne/lock-in-break-tax-checker/: a house sold, a policy stopped or a deposit broken too early, Schedule XV paragraphs 4 and 5, sections 82 and 86): PAGE, the form, the result, notes and patterns. Terms chosen: lock-in = “लक-इन”; added back = “फेरि जोडिन्छ”; safe date = “सुरक्षित मिति”; deduction = कट्टी; exemption = छुट; capital gains = पुँजीगत लाभ. Machine-drafted: check that the item names and the safe-date lines read naturally.
<!-- round-64 amt-calculator -->
- [ ] `calc/amt_calculator.py` (ne/amt-calculator/: alternate minimum tax, section 206(2), old 115JC): PAGE, the form, the result, notes and patterns. Terms chosen: alternate minimum tax = वैकल्पिक न्यूनतम कर (AMT); adjusted total income = समायोजित कुल आय; regular tax = नियमित कर; credit carried forward = अघि सारिएको क्रेडिट. Machine-drafted: check that the adjusted total income, regular tax and credit sentences read naturally and that section and form numbers are as in English.

<!-- round-64 compliance-penalty-finder -->
- [ ] `calc/compliance_penalty_finder.py` (ne/compliance-penalty-finder/: fees and penalties for missed filings, sections 427 to 430, 439 to 471 as the Finance Act, 2026 changed them): PAGE, form, result, notes and patterns. Terms chosen: fee = “दस्तुर”; penalty = “जरिवाना”; most it can be = “बढीमा”. Machine-drafted: check that the fee/penalty distinction reads naturally, and that section numbers (427, 428(c), 454, 465(1)(d)) and old numbers (234E, 271B, 271FA) are as in English.

<!-- round-64 nri-share-fund-tax-calculator -->
- [ ] `calc/nri_share_fund_tax_calculator.py` (nri-share-fund-tax-calculator: NRI tax on Indian shares and mutual funds, sections 196, 197, 198 and 156, TDS refund or balance): PAGE, E and P. Terms chosen: non-resident = गैरआवासीय; resident = आवासीय; basic exemption = आधारभूत छुट सीमा; rebate = रिबेट; short-term / long-term gains = अल्पकालीन / दीर्घकालीन लाभ; listed = सूचीकृत; surcharge = अधिभार; cess = उपकर; refund = रिफन्ड. Machine-drafted: check that the rule that the unused basic exemption and the rebate are for residents only reads clearly, and that the quoted words of the Act read naturally.
<!-- round-64 corporate-action-cost-calculator -->
- [ ] `calc/corporate_action_cost_calculator.py` (ne/corporate-action-cost-calculator/: the cost and holding date of each lot after a bonus issue, a rights issue or a demerger; sections 90(6), 73 and 2(101)): PAGE, E and P. Terms chosen: bonus issue = बोनस इस्यु, rights issue = राइट्स इस्यु, demerger = डिमर्जर, lot = लट, allotment = बाँडफाँट (allotment), rights entitlement = राइट्सको हक, net book value = खुद बुक मूल्य, net worth = नेटवर्थ, long-term = दीर्घकालीन. Machine-assisted draft: a native reader should check that the verdict and copy lines read naturally.
<!-- round-64 reit-invit-distribution-calculator -->
- [ ] `calc/reit_invit_distribution_calculator.py` (ne/reit-invit-distribution-calculator/: a REIT or InvIT payout split into taxable and exempt parts, the specified sum of section 92(2)(k) and the new cost per unit, sections 223 and 72(4), Schedule V Sl. 3 to 5): PAGE, the form, the result, notes and patterns. Terms chosen: payout = भुक्तानी; repayment of debt or capital = ऋण वा पुँजीको फिर्ता; specified sum = निर्दिष्ट रकम (specified sum); issue price = जारी मूल्य; exempt = छुट पाउने; statement = विवरण. Machine-drafted: check that the repayment and specified-sum lines read naturally and that section numbers are as in English.
<!-- round-64 bonus-dividend-stripping-checker -->
- [ ] `calc/bonus_dividend_stripping_checker.py` (ne/bonus-dividend-stripping-checker/: is a loss on shares or units bought just before a record date ignored, section 175(8) to (10); the cost moved to bonus units): PAGE, the form, the result, notes and patterns. Terms chosen: record date = रेकर्ड मिति; loss ignored = छाडिएको नोक्सानी; buying window = किन्ने अवधि; selling window = बेच्ने अवधि; exempt dividend or income = करमुक्त डिभिडेन्ड वा आय. Machine-drafted: check that the window and verdict lines read naturally with dates filled in.
<!-- round-64 bond-debenture-tax-calculator -->
- [ ] `calc/bond_debenture_tax_calculator.py` (ne/bond-debenture-tax-calculator/: a listed or unlisted bond or debenture, a market-linked debenture or a zero-coupon bond sold or redeemed; sections 2(101), 76 and 197, TDS under 393(1)): PAGE, the form, the result, notes and patterns. Terms chosen: listed = सूचीकृत; unlisted = असूचीकृत; market-linked debenture = मार्केट-लिङ्क्ड डिबेन्चर; zero-coupon bond = शून्य-कुपन बन्ड; short-term / long-term = अल्पकालीन / दीर्घकालीन; capital gain = पुँजीगत लाभ; indexation = इन्डेक्सेसन. Machine-drafted: check that the type names and the loss and TDS notes read naturally.
