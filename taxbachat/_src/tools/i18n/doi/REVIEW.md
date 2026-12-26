# Dogri (डोगरी): native-speaker review checklist

STATUS in `__init__.py` is `"draft"`. The Dogri was drafted by machine from the Hindi table (`tools/i18n/hi/`):
the Hindi wording was converted word by word into Dogri grammar and vocabulary, and the result was then spot-checked.
**Nobody who speaks Dogri natively has read it yet.** Set STATUS to `"reviewed"` (with the date and reviewer below) only
once every box is ticked.

## What to read

- [ ] `ui.py` (E): labels, buttons, hints and the result sentences of the first six calculators, the site menu and footer.
- [ ] `runtime.py` (P): the templates (the Dogri side) of each pattern. `$1`, `$2`.. are numbers, dates or words the
      calculator fills in; check the sentence reads well with each one in place (try one of the example inputs).
- [ ] `words.py` (W): "new"/"old", months, states and other fragments put inside sentences.
- [ ] `calc/<slug>.py`, one per page: PAGE (title, desc, h1, lede, small, secs) and the page's own E, W, P.
- [ ] `__init__.py`: CHROME (the words around every page) and `add_season()` (the filing-season strip).
- [ ] The end of `ui.py`: the words the shared scripts write (print footer, "See result", "Skip to calculator") and
      the offline page `offline/doi/` (its title and description included).
- [ ] The Copy result and WhatsApp share sentences at the end of `runtime.py` ("My income tax for ...").
- [ ] Each built page at `doi/<slug>/`, read in a browser with the example inputs and a few of your own; a sentence
      left in English is a missing entry (tests/lang_doi.js lists the ones it finds).

## Known weak spots of the machine draft (check these first)

- [ ] **Hindi left in.** Words with no Dogri entry stayed as in Hindi. Watch for Sanskrit-heavy Hindi terms
      (व्यवस्था, नियोक्ता, अधिनियम, निर्धारण, दीर्घकालिक/अल्पकालिक, सूचीबद्ध, अनुमानित, परिदृश्य, प्रावधान) and
      replace them with what a Dogri reader actually says, or with the English term in brackets.
- [ ] **Verb agreement with तुस.** Hindi "आप ... हैं" became "तुस ... ओ" only where तुस is written in the same
      sentence. Where "you" is implied (e.g. "लिखी सकदे न", "जिस घर च रौंह्दे न"), the verb may still say "न"
      and should be "ओ".
- [ ] **Gender.** Hindi वेतन (m.) became तनखाह (f.); possessives right before it were fixed (तुंदी/अपनी/दी तनखाह),
      but verbs and adjectives further away may still be masculine. The same for any other noun whose gender differs.
- [ ] **Conjunct and progressive verbs.** Hindi "X सकता/गया/देना" became Dogri "Xी सकदा/गेआ/देना" (करी सकदे,
      होई जंदा, कट्टी दित्ता); Hindi "X रहा है" became the simple present (मंगदे ओ). Check they read naturally.
- [ ] **से.** Hindi से became थमां by default, शा in comparisons (शा मता, शा घट्ट, शा पैह्लें), and कन्नै in
      "इस कन्नै". Some should be कन्नै ("with/by") or कोला.
- [ ] **"घटा" as "minus"** ("कराया घटा मूल तनखाह दा 10%") is kept from Hindi; reword if it reads badly.
- [ ] **जेह्ड़ा** (Hindi जो) is always masculine singular; make it जेह्ड़ी/जेह्ड़े where needed.

## Terms chosen

| English | Dogri here | Note |
|---|---|---|
| tax | टैक्स | Hindi कर; टैक्स is what people say. आयकर → इन्कम टैक्स |
| salary | तनखाह (f.) | |
| income | आमदनी | |
| rent | कराया | |
| tax year | टैक्स साल | |
| regime | व्यवस्था (नमीं / परानी) | kept from Hindi; consider "रिजीम" |
| employer | नियोक्ता | kept from Hindi; consider "मालक" / "कंपनी" |
| home loan | होम लोन; loan otherwise कर्ज | |
| date | तरीक | |
| page | सफा | |
| family | टब्बर; parents माऊ-पिता | |
| delay / late | चिर, चिरें | |
| need | लोड़ | |
| save (a file) | सांभो | |
| search | तुप्पो | |
| enter (a number) | पाओ | |
| is / are / you are | ऐ / न / ओ | |
| of | दा / दी / दे | |
| in | च | |
| from / than | थमां / शा | |
| for | आस्तै | |
| up to | तगर | |
| and / or / also | ते / जां / बी | |
| not | नेईं | |
| more / less | मता (बद्ध) / घट्ट | |

## Loanwords kept

English terms the reader knows better stay in English or in brackets, as on the Hindi pages: TDS, TCS, HRA, PAN, NPS,
PPF, ITR, Form 16, cess (उपकर), rebate, surcharge, payslip, e-filing portal, and all section numbers (80C, 80CCD(1B),
धारा 123) and form names. Everyday loans written in Devanagari: कैलकुलेटर, रिटर्न, स्लैब, बैंक, शेयर, फंड, क्रिप्टो,
स्टेटमेंट, प्रोफाइल, डाउनलोड, प्रिंट, कॉपी, लिंक.

Spelling follows common Dogri practice: no nukta (ज, फ, ख, क, ग for ज़, फ़, ख़, क़, ग़), anusvara for chandrabindu.

## What to check

- [ ] Meaning: the Dogri says what the English says, no more and no less. Hedged English ("usually", "may") stays hedged.
- [ ] Register: plain, everyday Dogri as people write it (Jammu), not Hindi and not Punjabi.
- [ ] Legal names stay exact: section numbers, form names, Act names and years as in English.
- [ ] Numbers: Latin digits with Indian grouping (₹12,00,000; ₹1.5 लाख). Never Devanagari digits.
- [ ] Dates: "31 जुलाई 2027" (day, month, year), as `doi_date()` writes them. Month names are the Hindi ones; change
      `MONTHS_DOI` in words.py if Dogri spells any differently (e.g. मेई for May).
- [ ] Gender and number agree with the word filled in for `$n` ("नमीं व्यवस्था" / "परानी व्यवस्था").
- [ ] Every page still says it is information, not advice, and that the English page prevails if the two differ.

## After review

- [ ] Fixes made in the files above; `python3 build.py` (log line "i18n doi ...") and `node tests/lang_doi.js` pass.
- [ ] STATUS = "reviewed"; reviewer and date: ____________________

## round-64

- [ ] `calc/reinvestment_deadline_tracker.py` (page doi/reinvestment-deadline-tracker/): the reinvestment last dates for a long-term gain (sections 82, 85, 86): the form labels, the status words, the clawback warnings and the two "Before you rely on it" sections. Machine-assisted draft: check the terms for "Capital Gains Account Scheme" (kept close to English), "lock-in" and "deposit", and that section numbers (82, 85, 86, 54, 54EC, 54F) are as in English.
- [ ] `calc/business_limits_meter.py` (business-limits-meter): the business limits meter: PAGE, the form, the status of each limit, the notes and the four patterns (verdict, receipts line, share of receipts, share text).
- [ ] `calc/penalty_and_waiver_calculator.py` (doi/penalty-and-waiver-calculator/): जुरमाना (penalty), माफी (waiver), घट्ट आमदनी दस्सना (under-reporting), गलत जानकारी (misreporting), कर निर्धारण अधिकारी; धारा नंबर अंग्रेजी आंह्गर।
<!-- round-64 tax-demand-interest-calculator -->
- [ ] `calc/tax_demand_interest_calculator.py` (tax demand interest calculator, section 411, old 220): PAGE, E and P. Terms chosen here: notice of demand = “मंग दा नोटिस”; instalments, waiver and appeal = “किस्तां, माफी ते अपील”. The month-counting words are copied from this package's TDS late interest page. Machine-drafted: check that the 30-day last date, the 1% a month interest, the instalment (411(5)), waiver (411(7)) and appeal (411(12)) sentences read naturally.
- [ ] `calc/appeal_deadline_and_fee_calculator.py` (appeal-deadline-and-fee-calculator: last date, fee and form for an
      income tax appeal, sections 358 and 362). Terms chosen: Commissioner (Appeals) = आयुक्त (अपील); Appellate Tribunal =
      अपीली ट्रिब्यूनल; rectification = सुधार (rectification) दा हुकम; waiver application (section 440) = माफी दी अर्जी (धारा 440). Check that the legal names
      read naturally and that "notice of demand" and "grounds of appeal" in brackets are clear.
<!-- round-64 rent-arrears-calculator -->
- [ ] `calc/rent_arrears_calculator.py` (doi/rent-arrears-calculator/: rent arrears and unpaid rent recovered later, section 23, old 25A): PAGE, E and P. Terms chosen: arrears of rent = “बकाया कराया”; unrealised rent = “डुब्बे दा कराया”; income from house property = “गृह संपत्ति थमां आमदनी” (as on the rental income page). Machine-drafted: check that the 30% and 70% sentences read naturally.
<!-- round-64 business-asset-sale-calculator -->
- [ ] `calc/business_asset_sale_calculator.py` (doi/business-asset-sale-calculator/: depreciation and sale of a business asset, sections 33, 41(1)(c) and 74(2), (3)): PAGE, the form, the result, notes and patterns. Terms chosen: block of assets = संपत्ति दा ब्लॉक; depreciation = घसाई; written-down value = लिखत मुल्ल (WDV); short-term capital gain = थोड़े समें दा पूंजी लाह्. Machine-drafted: check that the block, written-down value and short-term gain sentences read naturally and that section numbers are as in English.
<!-- round-64 tax-time-limits-checker -->
- [ ] `calc/tax_time_limits_checker.py` (doi/tax-time-limits-checker/: is a notice in time, sections 270(4), 270(9), 282 and 287(8)): PAGE, E and P. Terms chosen: Scrutiny notice (section 270(8)) = जांच (scrutiny) दा नोटिस (धारा 270(8)); Notice to show cause (section 281) = कारण दस्सो नोटिस (धारा 281); Notice about escaped income (section 280) = छुट्टी दी आमदन दा नोटिस (धारा 280); Rectification = सुधार (rectification). Machine-drafted: check that the time-limit sentences (nine months, three months, four years and three months, six years at ₹50 lakh) read naturally and that section numbers are as in English. Also adds the "What next" label "Is the notice in time?" to calc/appeal_deadline_and_fee_calculator.py.

- [ ] `calc/return_routes_2026_27.py` (return-routes-2026-27: 2026-27 due date, belated, revised and updated return windows, the
      section 428 fees and section 423 interest). Terms chosen: belated = विलंबित; revised = संशोधित; updated return = अद्यतन रिटर्न (ITR-U); condonation = देरी दी माफी; late fee = लेट फीस. Check that the route names and the fee
      sentences read naturally.
- [ ] `calc/property_buyer_checklist.py` (doi/property-buyer-checklist/: the property buyer tax checklist: TDS and its dates, the stamp duty value gap, the cash limit, the NRI seller). Terms: stamp duty value = स्टांप शुल्क मूल्य (as in this package's property TDS page); seller = बेचने आला; non-resident = अनिवासी (NRI); income from other sources = होर स्रोतें थमां आमदन. Check that the cash-limit and gap sentences read naturally.
<!-- round-64 defective-return-checker -->
- [ ] `calc/defective_return_checker.py` (doi/defective-return-checker/: which of the four rule 166(1) conditions makes a return defective, how to fix it, the 15 days of section 263(7)(a)): PAGE, E and P. Terms chosen: defective return = कमी आह्ली रिटर्न; updated return = अपडेटेड रिटर्न; invalid = अमान्य; Assessing Officer = असेसिंग अफसर (as on the appeal page). Portal button names stay in English.
<!-- round-64 lock-in-break-tax-checker -->
- [ ] `calc/lock_in_break_tax_checker.py` (doi/lock-in-break-tax-checker/: a house sold, a policy stopped or a deposit broken too early, Schedule XV paragraphs 4 and 5, sections 82 and 86): PAGE, the form, the result, notes and patterns. Terms chosen: lock-in = “लॉक-इन”; added back = “फ्ही जुड़दी”; safe date = “सुरक्षत तरीक”; deduction = कटौती; exemption = छूट; capital gains = पूंजीगत लाह्. Machine-drafted: check that the item names and the safe-date lines read naturally.
<!-- round-64 amt-calculator -->
- [ ] `calc/amt_calculator.py` (doi/amt-calculator/: alternate minimum tax, section 206(2), old 115JC): PAGE, the form, the result, notes and patterns. Terms chosen: alternate minimum tax = वैकल्पिक घट्टोघट्ट टैक्स (AMT); adjusted total income = समायोजत कुल आमदनी; regular tax = आम टैक्स; credit carried forward = अग्गें लेई जाया गेदा क्रेडिट. Machine-drafted: check that the adjusted total income, regular tax and credit sentences read naturally and that section and form numbers are as in English.

<!-- round-64 compliance-penalty-finder -->
- [ ] `calc/compliance_penalty_finder.py` (doi/compliance-penalty-finder/: fees and penalties for missed filings, sections 427 to 430, 439 to 471 as the Finance Act, 2026 changed them): PAGE, form, result, notes and patterns. Terms chosen: fee = “फीस”; penalty = “जुरमाना”; most it can be = “बद्ध शा बद्ध”. Machine-drafted: check that the fee/penalty distinction reads naturally, and that section numbers (427, 428(c), 454, 465(1)(d)) and old numbers (234E, 271B, 271FA) are as in English.

<!-- round-64 nri-share-fund-tax-calculator -->
- [ ] `calc/nri_share_fund_tax_calculator.py` (nri-share-fund-tax-calculator: NRI tax on Indian shares and mutual funds, sections 196, 197, 198 and 156, TDS refund or balance): PAGE, E and P. Terms chosen: non-resident = गैर-निवासी; resident = निवासी; basic exemption = मूल छूट सीमा; rebate = रिबेट; short-term / long-term gains = अल्पकालिक / दीर्घकालिक लाभ; listed = सूचीबद्ध; surcharge = अधिभार; cess = उपकर; refund = रिफंड. Machine-drafted: check that the rule that the unused basic exemption and the rebate are for residents only reads clearly, and that the quoted words of the Act read naturally.
<!-- round-64 corporate-action-cost-calculator -->
- [ ] `calc/corporate_action_cost_calculator.py` (doi/corporate-action-cost-calculator/: the cost and holding date of each lot after a bonus issue, a rights issue or a demerger; sections 90(6), 73 and 2(101)): PAGE, E and P. Terms chosen: bonus issue = बोनस इश्यू, rights issue = राइट्स इश्यू, demerger = डीमर्जर, lot = लॉट, allotment = अलॉटमैंट (allotment), rights entitlement = राइट्स दा हक्क, net book value = शुद्ध बही कीमत, net worth = नेटवर्थ, long-term = लम्मी मेआद. Machine-assisted draft: a native reader should check that the verdict and copy lines read naturally.
<!-- round-64 reit-invit-distribution-calculator -->
- [ ] `calc/reit_invit_distribution_calculator.py` (doi/reit-invit-distribution-calculator/: a REIT or InvIT payout split into taxable and exempt parts, the specified sum of section 92(2)(k) and the new cost per unit, sections 223 and 72(4), Schedule V Sl. 3 to 5): PAGE, the form, the result, notes and patterns. Terms chosen: payout = पेआउट; repayment of debt or capital = कर्जे जां पूंजी दी वापसी; specified sum = निर्दिष्ट रकम (specified sum); issue price = इश्यू दाम; exempt = छूट आह्‌ला; dividend = लाभांश (dividend). Machine-drafted: check that the repayment and specified-sum lines read naturally and that section numbers are as in English.
<!-- round-64 bonus-dividend-stripping-checker -->
- [ ] `calc/bonus_dividend_stripping_checker.py` (doi/bonus-dividend-stripping-checker/: is a loss on shares or units bought just before a record date ignored, section 175(8) to (10); the cost moved to bonus units): PAGE, the form, the result, notes and patterns. Terms chosen: record date = रिकॉर्ड तरीक; loss ignored = छोड़ेआ गेदा घाटा; buying window = खरीद दी मुद्दत; selling window = बिक्री दी मुद्दत; exempt dividend or income = टैक्स-मुक्त डिविडेंड जां आमदनी. Machine-drafted: check that the window and verdict lines read naturally with dates filled in.
<!-- round-64 bond-debenture-tax-calculator -->
- [ ] `calc/bond_debenture_tax_calculator.py` (doi/bond-debenture-tax-calculator/: a listed or unlisted bond or debenture, a market-linked debenture or a zero-coupon bond sold or redeemed; sections 2(101), 76 and 197, TDS under 393(1)): PAGE, the form, the result, notes and patterns. Terms chosen: listed = सूचीबद्ध; unlisted = असूचीबद्ध; market-linked debenture = मार्केट-लिंक्ड डिबेंचर; zero-coupon bond = ज़ीरो-कूपन बॉन्ड; short-term / long-term = अल्पकालिक / दीर्घकालिक; capital gain = पूंजीगत लाभ; indexation = इंडेक्सेशन. Machine-drafted: check that the type names and the loss and TDS notes read naturally.
