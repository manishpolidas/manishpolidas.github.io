# Maithili (मैथिली, mai): native-speaker review checklist

STATUS in `__init__.py` is `"draft"`: the Maithili was written with machine help (translated from the reviewed-for-meaning
Hindi table, with the English keys alongside) and has not been read by a Maithili-speaking reviewer. Set it to
`"reviewed"` (with the date and reviewer below) only once every box is ticked.

## What to read

- [ ] `ui.py` (E): labels, buttons, hints and the result sentences of the first six calculators, the site menu and footer.
- [ ] `runtime.py` (P): the templates (the Maithili side) of each pattern. `$1`, `$2`.. are numbers, dates or words the
      calculator fills in; check the sentence reads well with each in place (try one of the example inputs). The block
      at the top is the Copy result / WhatsApp text.
- [ ] `words.py` (W): "new"/"old" (नव / पुरान), months, states and other fragments put inside sentences.
- [ ] `calc/<slug>.py`, one per page: PAGE (title, desc, h1, lede, small, secs) and the page's own E, W, P.
- [ ] `__init__.py`: CHROME (the words around every calculator page) and the filing-season strip in `add_season()`.
- [ ] Each built page at `mai/<slug>/`, read in a browser with the example inputs and a few of your own; a sentence
      left in English is a missing entry (`node tests/lang_mai.js` lists the ones it finds).

## What to check

- [ ] It is Maithili, not Hindi: verbs (अछि, छल, होयत, लगैत अछि, भेटैत अछि, सकैत छी), postpositions (क / केर, मे, सँ,
      लेल, धरि, केँ), pronouns (अहाँ, अहाँक, ई, ओ, एहि, ओहि), conjunctions (आ, वा, मुदा, तेँ, जँ … तँ). Flag any line
      that still reads as Hindi.
- [ ] Honorific register: the reader is addressed as अहाँ with honorific imperatives (भरू, देखू, चुनू, जोड़ू, लिअ, दिअ);
      third persons (नियोक्ता, किरायेदार, CA) take honorific verbs (छथि, दैत छथि) where natural. Check consistency.
- [ ] Meaning: the Maithili says what the English says, no more and no less. Hedged English ("usually", "may") stays
      hedged (सामान्यतः, भ' सकैत अछि, शाइत).
- [ ] Register: plain everyday Maithili, not Sanskritised beyond what Maithili tax writing normally uses; the English
      term in brackets where readers know it better (e.g. "उपकर (cess)", "छूट (rebate)", "दरमाहा पर्ची (payslip)").
- [ ] Legal names stay exact: section numbers (80C, 80CCD(1B), 234C, धारा 393), form names (ITR-2, Form 16, Form 121,
      Form 26AS), Act names and years are as in English.
- [ ] Numbers: Latin digits with Indian grouping (₹12,00,000; ₹1.5 लाख). Never Devanagari digits.
- [ ] Dates: "31 जुलाई 2027" (day, month, year), as `mai_date()` writes them.
- [ ] Every page still says it is information, not advice (ई जानकारी अछि, सलाह नहि), and that the English page prevails
      if the two differ (CHROME `tail`).
- [ ] Spelling is consistent (no nukta was used: फॉर्म, फंड, जरूरी, बेसी; सँ not से for "from"; ' for the elided
      vowel in भ', क', ल' जाउ). Decide whether postpositions are joined (आयमे, करसँ) or separate; the draft joins them
      to native words and separates them after amounts, `$n` and English words (₹50,000 सँ, TDS क, $1 मे).

## Terms chosen (please confirm or replace)

| English | Maithili used | Note |
| --- | --- | --- |
| salary | दरमाहा | everyday Maithili; Hindi has वेतन. "basic pay" = मूल दरमाहा |
| interest | सूद | Hindi ब्याज |
| rent / landlord / tenant | भाड़ा / मकान मालिक / किरायेदार | |
| new / old regime | नव / पुरान व्यवस्था | |
| deduction / exemption, rebate | कटौती / छूट (rebate) | |
| taxable | करयोग्य | |
| result | परिणाम | Hindi नतीजा |
| month / year | मास / साल | |
| enter (a figure) | भरू | Hindi डालें |
| more / less | बेसी / कम | |
| up to | धरि | Hindi तक |
| parents | माय-बाबू | |
| sole proprietor | असगर मालिक | |
| professional tax | पेशा कर | |
| dearness allowance | महँगी भत्ता (DA) | |
| due date | अंतिम तारीख / नियत तारीख | |
| step | डेग | |
| money / rupee | पाइ / टाका | ₹ amounts are not spelled out |

## Loanwords kept

कैलकुलेटर, रिटर्न, रिफंड, TDS, TCS, PF, NPS, HRA, CTC, स्लैब, ग्रेच्युटी, पेंशन, बोनस, इंसेंटिव, ऑडिट, पोर्टल, फॉर्म, फंड,
शेयर, इक्विटी, डेट, NAV, SIP, SWP, FD, क्रिप्टो, स्टेकिंग, माइनिंग, एयरड्रॉप, ब्रोकरेज, टर्नओवर, फर्म, कंपनी, LLP,
प्रॉफिट (बुक प्रॉफिट), लॉक-इन, प्रीमियम, पॉलिसी, ब्राउज़र, डिवाइस, लिंक, ऑफलाइन, ऐप, थीम, मेनू. These are how Maithili
speakers say them; replace any that have a common Maithili word.

## Known gaps

- The Copy result / WhatsApp patterns at the top of `runtime.py` are new (Hindi has no equivalent yet); check them
  with the example inputs.
- Site-wide texts outside the 19 calculators (guides, hubs, breaks) stay in English; the language has no `home.py`
  (Hindi has none either).

## After review

- [ ] Fixes made in the files above; `python3 build.py` (mai enabled) and `node tests/lang_mai.js` pass.
- [ ] STATUS = "reviewed"; reviewer and date: ____________________

## round-64

- [ ] `calc/reinvestment_deadline_tracker.py` (page mai/reinvestment-deadline-tracker/): the reinvestment last dates for a long-term gain (sections 82, 85, 86): the form labels, the status words, the clawback warnings and the two "Before you rely on it" sections. Machine-assisted draft: check the terms for "Capital Gains Account Scheme" (kept close to English), "lock-in" and "deposit", and that section numbers (82, 85, 86, 54, 54EC, 54F) are as in English.
- [ ] `calc/business_limits_meter.py` (business-limits-meter): the business limits meter: PAGE, the form, the status of each limit, the notes and the four patterns (verdict, receipts line, share of receipts, share text).
- [ ] `calc/penalty_and_waiver_calculator.py` (mai/penalty-and-waiver-calculator/): जुर्माना (penalty), माफी (waiver), कम आय देखाएब (under-reporting), गलत जानकारी (misreporting), कर निर्धारण अधिकारी; धारा संख्या अंग्रेजी जकाँ।
<!-- round-64 tax-demand-interest-calculator -->
- [ ] `calc/tax_demand_interest_calculator.py` (tax demand interest calculator, section 411, old 220): PAGE, E and P. Terms chosen here: notice of demand = “मांगक नोटिस”; instalments, waiver and appeal = “किस्त, माफी आ अपील”. The month-counting words are copied from this package's TDS late interest page. Machine-drafted: check that the 30-day last date, the 1% a month interest, the instalment (411(5)), waiver (411(7)) and appeal (411(12)) sentences read naturally.
- [ ] `calc/appeal_deadline_and_fee_calculator.py` (appeal-deadline-and-fee-calculator: last date, fee and form for an
      income tax appeal, sections 358 and 362). Terms chosen: Commissioner (Appeals) = आयुक्त (अपील); Appellate Tribunal =
      अपीलीय न्यायाधिकरण; rectification = सुधार (rectification) क आदेश; waiver application (section 440) = छूटक आवेदन (धारा 440). Check that the legal names
      read naturally and that "notice of demand" and "grounds of appeal" in brackets are clear.
<!-- round-64 rent-arrears-calculator -->
- [ ] `calc/rent_arrears_calculator.py` (mai/rent-arrears-calculator/: rent arrears and unpaid rent recovered later, section 23, old 25A): PAGE, E and P. Terms chosen: arrears of rent = “बकाया भाड़ा”; unrealised rent = “डूबल भाड़ा”; income from house property = “गृह संपत्तिसँ आय” (as on the rental income page). Machine-drafted: check that the 30% and 70% sentences read naturally.
<!-- round-64 business-asset-sale-calculator -->
- [ ] `calc/business_asset_sale_calculator.py` (mai/business-asset-sale-calculator/: depreciation and sale of a business asset, sections 33, 41(1)(c) and 74(2), (3)): PAGE, the form, the result, notes and patterns. Terms chosen: block of assets = संपत्तिक ब्लॉक; depreciation = मूल्यह्रास; written-down value = लिखित मूल्य (WDV); short-term capital gain = अल्पकालिक पूँजीगत लाभ. Machine-drafted: check that the block, written-down value and short-term gain sentences read naturally and that section numbers are as in English.
<!-- round-64 tax-time-limits-checker -->
- [ ] `calc/tax_time_limits_checker.py` (mai/tax-time-limits-checker/: is a notice in time, sections 270(4), 270(9), 282 and 287(8)): PAGE, E and P. Terms chosen: Scrutiny notice (section 270(8)) = जाँच (scrutiny) क नोटिस (धारा 270(8)); Notice to show cause (section 281) = कारण बताउ नोटिस (धारा 281); Notice about escaped income (section 280) = छूटल आयक नोटिस (धारा 280); Rectification = सुधार (rectification). Machine-drafted: check that the time-limit sentences (nine months, three months, four years and three months, six years at ₹50 lakh) read naturally and that section numbers are as in English. Also adds the "What next" label "Is the notice in time?" to calc/appeal_deadline_and_fee_calculator.py.

- [ ] `calc/return_routes_2026_27.py` (return-routes-2026-27: 2026-27 due date, belated, revised and updated return windows, the
      section 428 fees and section 423 interest). Terms chosen: belated = विलंबित; revised = संशोधित; updated return = अद्यतन रिटर्न (ITR-U); condonation = देरीक माफी; late fee = लेट फीस. Check that the route names and the fee
      sentences read naturally.
- [ ] `calc/property_buyer_checklist.py` (mai/property-buyer-checklist/: the property buyer tax checklist: TDS and its dates, the stamp duty value gap, the cash limit, the NRI seller). Terms: stamp duty value = स्टांप शुल्क मूल्य (as in this package's property TDS page); seller = बेचनिहार; non-resident = अनिवासी (NRI); income from other sources = आन स्रोत सँ आय. Check that the cash-limit and gap sentences read naturally.
<!-- round-64 defective-return-checker -->
- [ ] `calc/defective_return_checker.py` (mai/defective-return-checker/: which of the four rule 166(1) conditions makes a return defective, how to fix it, the 15 days of section 263(7)(a)): PAGE, E and P. Terms chosen: defective return = त्रुटिपूर्ण रिटर्न; updated return = अपडेटेड रिटर्न; invalid = अमान्य; Assessing Officer = निर्धारण अधिकारी (as on the appeal page). Portal button names stay in English.
<!-- round-64 lock-in-break-tax-checker -->
- [ ] `calc/lock_in_break_tax_checker.py` (mai/lock-in-break-tax-checker/: a house sold, a policy stopped or a deposit broken too early, Schedule XV paragraphs 4 and 5, sections 82 and 86): PAGE, the form, the result, notes and patterns. Terms chosen: lock-in = “लॉक-इन”; added back = “फेर जुड़ैत अछि”; safe date = “सुरक्षित तारीख”; deduction = कटौती; exemption = छूट; capital gains = पूँजीगत लाभ. Machine-drafted: check that the item names and the safe-date lines read naturally.
<!-- round-64 amt-calculator -->
- [ ] `calc/amt_calculator.py` (mai/amt-calculator/: alternate minimum tax, section 206(2), old 115JC): PAGE, the form, the result, notes and patterns. Terms chosen: alternate minimum tax = वैकल्पिक न्यूनतम कर (AMT); adjusted total income = समायोजित कुल आय; regular tax = सामान्य कर; credit carried forward = आगाँ लऽ जाएल क्रेडिट. Machine-drafted: check that the adjusted total income, regular tax and credit sentences read naturally and that section and form numbers are as in English.

<!-- round-64 compliance-penalty-finder -->
- [ ] `calc/compliance_penalty_finder.py` (mai/compliance-penalty-finder/: fees and penalties for missed filings, sections 427 to 430, 439 to 471 as the Finance Act, 2026 changed them): PAGE, form, result, notes and patterns. Terms chosen: fee = “फीस”; penalty = “जुर्माना”; most it can be = “बेसी सँ बेसी”. Machine-drafted: check that the fee/penalty distinction reads naturally, and that section numbers (427, 428(c), 454, 465(1)(d)) and old numbers (234E, 271B, 271FA) are as in English.

<!-- round-64 nri-share-fund-tax-calculator -->
- [ ] `calc/nri_share_fund_tax_calculator.py` (nri-share-fund-tax-calculator: NRI tax on Indian shares and mutual funds, sections 196, 197, 198 and 156, TDS refund or balance): PAGE, E and P. Terms chosen: non-resident = अनिवासी; resident = निवासी; basic exemption = मूल छूट सीमा; rebate = रिबेट; short-term / long-term gains = अल्पकालीन / दीर्घकालीन लाभ; listed = सूचीबद्ध; surcharge = अधिभार; cess = उपकर; refund = रिफंड. Machine-drafted: check that the rule that the unused basic exemption and the rebate are for residents only reads clearly, and that the quoted words of the Act read naturally.
<!-- round-64 corporate-action-cost-calculator -->
- [ ] `calc/corporate_action_cost_calculator.py` (mai/corporate-action-cost-calculator/: the cost and holding date of each lot after a bonus issue, a rights issue or a demerger; sections 90(6), 73 and 2(101)): PAGE, E and P. Terms chosen: bonus issue = बोनस इश्यू, rights issue = राइट्स इश्यू, demerger = डीमर्जर, lot = लॉट, allotment = आवंटन (allotment), rights entitlement = राइट्सक हक, net book value = शुद्ध बही मूल्य, net worth = नेटवर्थ, long-term = दीर्घकालिक. Machine-assisted draft: a native reader should check that the verdict and copy lines read naturally.
<!-- round-64 reit-invit-distribution-calculator -->
- [ ] `calc/reit_invit_distribution_calculator.py` (mai/reit-invit-distribution-calculator/: a REIT or InvIT payout split into taxable and exempt parts, the specified sum of section 92(2)(k) and the new cost per unit, sections 223 and 72(4), Schedule V Sl. 3 to 5): PAGE, the form, the result, notes and patterns. Terms chosen: payout = पेआउट; repayment of debt or capital = ऋण वा पूँजीक वापसी; specified sum = निर्दिष्ट रकम (specified sum); issue price = इश्यू दाम; exempt = छूट बला; dividend = लाभांश (dividend). Machine-drafted: check that the repayment and specified-sum lines read naturally and that section numbers are as in English.
<!-- round-64 bonus-dividend-stripping-checker -->
- [ ] `calc/bonus_dividend_stripping_checker.py` (mai/bonus-dividend-stripping-checker/: is a loss on shares or units bought just before a record date ignored, section 175(8) to (10); the cost moved to bonus units): PAGE, the form, the result, notes and patterns. Terms chosen: record date = रिकॉर्ड तारीख; loss ignored = छोड़ल गेल घाटा; buying window = किनबाक अवधि; selling window = बेचबाक अवधि; exempt dividend or income = कर-मुक्त डिविडेंड वा आय. Machine-drafted: check that the window and verdict lines read naturally with dates filled in.
<!-- round-64 bond-debenture-tax-calculator -->
- [ ] `calc/bond_debenture_tax_calculator.py` (mai/bond-debenture-tax-calculator/: a listed or unlisted bond or debenture, a market-linked debenture or a zero-coupon bond sold or redeemed; sections 2(101), 76 and 197, TDS under 393(1)): PAGE, the form, the result, notes and patterns. Terms chosen: listed = सूचीबद्ध; unlisted = असूचीबद्ध; market-linked debenture = मार्केट-लिंक्ड डिबेंचर; zero-coupon bond = जीरो-कूपन बॉन्ड; short-term / long-term = अल्पकालीन / दीर्घकालीन; capital gain = पूँजीगत लाभ; indexation = इंडेक्सेशन. Machine-drafted: check that the type names and the loss and TDS notes read naturally.
