# Sanskrit (sa): native-speaker review checklist

STATUS in `__init__.py` is `"draft"`: the Sanskrit was written with machine help (translated from the Hindi package,
which mirrors the English keys exactly) and has not been read by a Sanskrit speaker. Set it to `"reviewed"` (with the
date and reviewer below) only once every box is ticked.

Variety: plain, simple modern Sanskrit (the style of Sanskrit news, notices and spoken-Sanskrit material), in
Devanagari, not literary or ornate. Requests use the polite third person with an implied भवान् (लिखतु, पश्यतु,
चिनोतु, ददातु); "you" is भवान्/भवतः. Sentences are short; long compounds were avoided where a phrase reads more easily.

## What to read

- [ ] `ui.py` (E): labels, buttons, hints, the result sentences of the first six calculators, the menu and footer, the
      shared-script words (site.RUNTIME_KEYS, the A4 block) and the offline page (offline/sa/).
- [ ] `runtime.py` (P): the templates of each pattern. `$1`, `$2`.. are numbers, dates or words the calculator fills in;
      check each sentence with an example input. The last block holds the Copy result / WhatsApp share sentences.
- [ ] `words.py` (W): "new"/"old" (नूतन/पुरातन, used as stems before -व्यवस्था), months, states (given as stems,
      without case endings, because they are slotted into sentences).
- [ ] `calc/<slug>.py`, one per page (20): PAGE (title, desc, h1, lede, small, secs) and the page's own E, W, P.
- [ ] Each built page at `sa/<slug>/`, read in a browser with the example inputs and a few of your own.

## Terms chosen (check these first)

| English | Sanskrit used | Note |
|---|---|---|
| calculator | गणकम् | आयकरगणकम्, HRA गणकम् |
| tax / income tax | करः / आयकरः | |
| tax regime | व्यवस्था (नूतनव्यवस्था / पुरातनव्यवस्था) | in templates "$1-व्यवस्थायाम्" with $1 = नूतन/पुरातन |
| income / taxable income | आयः / करयोग्यः आयः | |
| salary / basic pay | वेतनम् / मूलवेतनम् | |
| allowance / HRA / DA | भत्तम् / गृहभाटकभत्तम् (HRA) / महार्घभत्तम् (DA) | भत्तम् is a modern loan; check |
| deduction / standard deduction | कर्तनम् / मानककर्तनम् | |
| exemption / tax-free | करमुक्तिः / करमुक्तम् | |
| rebate | करलाघवम् (rebate) | English kept in brackets |
| cess / surcharge | उपकरः (cess) / अधिभारः (surcharge) | |
| advance tax / self-assessment tax | अग्रिमकरः / स्वमूल्याङ्कनकरः | |
| professional tax | वृत्तिकरः (professional tax) | |
| return (ITR) | विवरणपत्रम् | "file a return" = विवरणपत्रं पूरयतु |
| refund | प्रतिदानम् (refund) | |
| interest | व्याजः | |
| rent / landlord / tenant | भाटकम् / गृहस्वामी / भाटकग्राही | |
| home loan | गृहऋणम् | |
| employer | नियोक्ता | |
| gratuity | उपदानम् (gratuity) | |
| pension / family pension | निवृत्तिवेतनम् / पारिवारिकनिवृत्तिवेतनम् | |
| capital gains | मूलधनलाभः (capital gains) | short/long-term = अल्पकालिक/दीर्घकालिक |
| loss | हानिः | |
| shares / fund / units | शेयर-पत्राणि / निधिः (फण्ड) / एककानि (units) | |
| business / profession | व्यापारः / वृत्तिः | |
| turnover / receipts | आवर्तः (turnover) / प्राप्तयः | |
| presumptive tax | अनुमितकरः (presumptive tax) | |
| firm / company / sole proprietor | फर्म / संस्था / एकलस्वामी | |
| financial year / assessment year / tax year | वित्तवर्षम् / निर्धारणवर्षम् / करवर्षम् | |
| section (of the Act) / Act | धारा / अधिनियमः | आयकर-अधिनियमः, 2025 |
| instalment | किस्तः | modern loan; check |
| statement (TDS) | विवरणम् (statement) | |
| stamp duty value | मुद्राङ्कमूल्यम् | |
| bank / post office | वित्तकोषः / डाकघरः | |
| payslip | वेतनपत्रम् (payslip) | |
| chartered accountant | चार्टर्ड-लेखाकारः (CA) | |
| lakh / crore / thousand | लक्षम् / कोटिः / सहस्रम् | amounts stay ₹ with Latin digits |

Loanwords kept as people say them: ब्राउजर, प्रोफाइल, लिङ्क, ऐप, ऑफलाइन, पोर्टल, क्रिप्टो, स्टेकिंग, माइनिंग,
एयरड्रॉप, बोनस, पॉलिसी, प्रीमियम, स्लैब, लॉक-इन, टियर, इंडेक्सेशन, फर्म, फ्लैट, टन, किलो. Abbreviations, form and
section numbers stay in Latin letters (TDS, HRA, PF, NPS, CTC, ITR-2, Form 16, Form 141, 80C, धारा 393(1)).
Gregorian month names are kept as in Hindi (जनवरी .. दिसंबर), as modern Sanskrit usage does.

## Grammar to check

- [ ] Regime: W gives the stems नूतन/पुरातन; templates attach them with a hyphen ("$1-व्यवस्थायाम्",
      "$1-व्यवस्थायाः अपेक्षया"). On their own (select options "New"/"Old") they read as bare stems: check.
- [ ] Case of words filled into `$n`: amounts and dates are nominative-like; many templates use "$1 इत्यस्य",
      "$1 इत्यत्र", "$1 पर्यन्तम्", "$1 तः", "$1 दिनाङ्के" to avoid inflecting a number. Read them for naturalness.
- [ ] The presumptive page's W "अनुमितलाभः"/"भवतः वास्तविकलाभः" are slotted as "$2 इत्यत्र $1" and
      "$1 इत्यस्य स्थाने"; business/profession/vehicles are stems (व्यापार/वृत्ति/मालवाहन) before "-लाभः".
- [ ] Sandhi was mostly left open (words written separately) for readability; check that this is acceptable.
- [ ] Copy result: a line with no own entry is translated label by label ("label: value").

## What to check everywhere

- [ ] Every page says it is information, not advice (इयं सूचना अस्ति, परामर्शः न), and that the English page
      prevails (CHROME `tail`).
- [ ] Figures: none were typed into the Sanskrit; they come from the English page through `$1`... Latin digits with
      Indian grouping (₹12,00,000) everywhere.
- [ ] Legal names and numbers are as in English: section numbers, form names, Act names and years.
- [ ] No web fonts: the pages use the system Devanagari stack from static/i18n.css.

Reviewed by: ________  Date: ________

## round-64

- [ ] `calc/reinvestment_deadline_tracker.py` (page sa/reinvestment-deadline-tracker/): the reinvestment last dates for a long-term gain (sections 82, 85, 86): the form labels, the status words, the clawback warnings and the two "Before you rely on it" sections. Machine-assisted draft: check the terms for "Capital Gains Account Scheme" (kept close to English), "lock-in" and "deposit", and that section numbers (82, 85, 86, 54, 54EC, 54F) are as in English.
- [ ] `calc/business_limits_meter.py` (business-limits-meter): the business limits meter: PAGE, the form, the status of each limit, the notes and the four patterns (verdict, receipts line, share of receipts, share text).
- [ ] `calc/penalty_and_waiver_calculator.py` (sa/penalty-and-waiver-calculator/): दण्डः (penalty), क्षमा (waiver), न्यूनाय-प्रदर्शनम् (under-reporting), मिथ्यासूचना (misreporting), निर्धारण-अधिकारी; धारासङ्ख्याः आङ्ग्लवत्।
<!-- round-64 tax-demand-interest-calculator -->
- [ ] `calc/tax_demand_interest_calculator.py` (tax demand interest calculator, section 411, old 220): PAGE, E and P. Terms chosen here: notice of demand = “याचनासूचना”; instalments, waiver and appeal = “किस्तयः, मुक्तिः, अपीलः च”. The month-counting words are copied from this package's TDS late interest page. Machine-drafted: check that the 30-day last date, the 1% a month interest, the instalment (411(5)), waiver (411(7)) and appeal (411(12)) sentences read naturally.
- [ ] `calc/appeal_deadline_and_fee_calculator.py` (appeal-deadline-and-fee-calculator: last date, fee and form for an
      income tax appeal, sections 358 and 362). Terms chosen: Commissioner (Appeals) = आयुक्तः (अपील); Appellate Tribunal =
      अपीलीयन्यायाधिकरणम्; rectification = संशोधनस्य (rectification) आदेशः; waiver application (section 440) = क्षमायाः आवेदनम् (धारा 440). Check that the legal names
      read naturally and that "notice of demand" and "grounds of appeal" in brackets are clear.
<!-- round-64 rent-arrears-calculator -->
- [ ] `calc/rent_arrears_calculator.py` (sa/rent-arrears-calculator/: rent arrears and unpaid rent recovered later, section 23, old 25A): PAGE, E and P. Terms chosen: arrears of rent = “अवशिष्टभाटकम्”; unrealised rent = “अप्राप्तभाटकम्”; income from house property = “गृहसम्पत्तेः आयः” (as on the rental income page). Machine-drafted: check the sandhi and case endings around the figures.
<!-- round-64 business-asset-sale-calculator -->
- [ ] `calc/business_asset_sale_calculator.py` (sa/business-asset-sale-calculator/: depreciation and sale of a business asset, sections 33, 41(1)(c) and 74(2), (3)): PAGE, the form, the result, notes and patterns. Terms chosen: block of assets = सम्पत्तिखण्डः; depreciation = ह्रासः; written-down value = लिखितमूल्यम् (WDV); short-term capital gain = अल्पकालिकः मूलधनलाभः. Machine-drafted: check that the block, written-down value and short-term gain sentences read naturally and that section numbers are as in English.
<!-- round-64 tax-time-limits-checker -->
- [ ] `calc/tax_time_limits_checker.py` (sa/tax-time-limits-checker/: is a notice in time, sections 270(4), 270(9), 282 and 287(8)): PAGE, E and P. Terms chosen: Scrutiny notice (section 270(8)) = संवीक्षासूचना (scrutiny) (धारा 270(8)); Notice to show cause (section 281) = कारणप्रदर्शनसूचना (धारा 281); Notice about escaped income (section 280) = त्यक्तायस्य सूचना (धारा 280); Rectification = संशोधनम् (rectification). Machine-drafted: check that the time-limit sentences (nine months, three months, four years and three months, six years at ₹50 lakh) read naturally and that section numbers are as in English. Also adds the "What next" label "Is the notice in time?" to calc/appeal_deadline_and_fee_calculator.py.

- [ ] `calc/return_routes_2026_27.py` (return-routes-2026-27: 2026-27 due date, belated, revised and updated return windows, the
      section 428 fees and section 423 interest). Terms chosen: belated = विलम्बितम्; revised = संशोधितम्; updated return = अद्यतनविवरणपत्रम् (ITR-U); condonation = विलम्बक्षमा; late fee = विलम्बशुल्कम्. Check that the route names and the fee
      sentences read naturally.
- [ ] `calc/property_buyer_checklist.py` (sa/property-buyer-checklist/: the property buyer tax checklist: TDS and its dates, the stamp duty value gap, the cash limit, the NRI seller). Terms: stamp duty value = मुद्राङ्कमूल्यम् (as in this package's property TDS page); seller = विक्रेता; buyer = क्रेता; non-resident = अनिवासी (NRI); income from other sources = अन्यस्रोतेभ्यः आयः. Machine-assisted draft: check that the cash-limit and gap sentences read naturally.
<!-- round-64 defective-return-checker -->
- [ ] `calc/defective_return_checker.py` (sa/defective-return-checker/: which of the four rule 166(1) conditions makes a return defective, how to fix it, the 15 days of section 263(7)(a)): PAGE, E and P. Terms chosen: defective return = दोषयुक्त-रिटर्न; updated return = अद्यतन-रिटर्न; invalid = अमान्य; Assessing Officer = निर्धारणाधिकारी (as on the appeal page). Portal button names stay in English.
<!-- round-64 lock-in-break-tax-checker -->
- [ ] `calc/lock_in_break_tax_checker.py` (sa/lock-in-break-tax-checker/: a house sold, a policy stopped or a deposit broken too early, Schedule XV paragraphs 4 and 5, sections 82 and 86): PAGE, the form, the result, notes and patterns. Terms chosen: lock-in = “लॉक-इन” (बन्धनकालः); added back = “पुनः योज्यते”; safe date = “सुरक्षिततिथिः”; deduction = कटौती; exemption = छूटः; capital gains = पूञ्जीगतलाभः. Machine-drafted: check that the item names and the safe-date lines read naturally.
<!-- round-64 amt-calculator -->
- [ ] `calc/amt_calculator.py` (sa/amt-calculator/: alternate minimum tax, section 206(2), old 115JC): PAGE, the form, the result, notes and patterns. Terms chosen: alternate minimum tax = वैकल्पिकः न्यूनतमः करः (AMT); adjusted total income = समायोजिता सकल-आयः; regular tax = सामान्यः करः; credit carried forward = अग्रे नीतं क्रेडिट्. Machine-drafted: check that the adjusted total income, regular tax and credit sentences read naturally and that section and form numbers are as in English.

<!-- round-64 compliance-penalty-finder -->
- [ ] `calc/compliance_penalty_finder.py` (sa/compliance-penalty-finder/: fees and penalties for missed filings, sections 427 to 430, 439 to 471 as the Finance Act, 2026 changed them): PAGE, form, result, notes and patterns. Terms chosen: fee = “शुल्कम्”; penalty = “दण्डः”; most it can be = “अधिकतमम्”. Machine-drafted: check that the fee/penalty distinction reads naturally, and that section numbers (427, 428(c), 454, 465(1)(d)) and old numbers (234E, 271B, 271FA) are as in English.

<!-- round-64 nri-share-fund-tax-calculator -->
- [ ] `calc/nri_share_fund_tax_calculator.py` (nri-share-fund-tax-calculator: NRI tax on Indian shares and mutual funds, sections 196, 197, 198 and 156, TDS refund or balance): PAGE, E and P. Terms chosen: non-resident = अनिवासी; resident = निवासी; basic exemption = मूलछूटसीमा; rebate = रिबेट (छूटः); short-term / long-term gains = अल्पकालिक / दीर्घकालिकलाभः; listed = सूचीबद्ध; surcharge = अधिभारः; cess = उपकरः; refund = प्रतिदानम्. Machine-drafted: check that the rule that the unused basic exemption and the rebate are for residents only reads clearly, and that the quoted words of the Act read naturally.
<!-- round-64 corporate-action-cost-calculator -->
- [ ] `calc/corporate_action_cost_calculator.py` (sa/corporate-action-cost-calculator/: the cost and holding date of each lot after a bonus issue, a rights issue or a demerger; sections 90(6), 73 and 2(101)): PAGE, E and P. Terms chosen: bonus issue = बोनस-इश्यू, rights issue = राइट्स-इश्यू, demerger = विभाजनम् (demerger), lot = समूहः (lot), allotment = आवण्टनम् (allotment), rights entitlement = राइट्स-अधिकारः, net book value = शुद्धं पुस्तकमूल्यम्, net worth = नेटवर्थ, long-term = दीर्घकालिकः. Machine-assisted draft: a native reader should check that the verdict and copy lines read naturally.
<!-- round-64 reit-invit-distribution-calculator -->
- [ ] `calc/reit_invit_distribution_calculator.py` (sa/reit-invit-distribution-calculator/: a REIT or InvIT payout split into taxable and exempt parts, the specified sum of section 92(2)(k) and the new cost per unit, sections 223 and 72(4), Schedule V Sl. 3 to 5): PAGE, the form, the result, notes and patterns. Terms chosen: payout = वितरणम्; trust = न्यासः; repayment of debt or capital = ऋणस्य मूलधनस्य वा प्रत्यर्पणम्; specified sum = निर्दिष्टराशिः (specified sum); issue price = निर्गममूल्यम्; unit = एककम्; exempt = करमुक्तः. Machine-drafted: check that the repayment and specified-sum lines read naturally and that section numbers are as in English.
<!-- round-64 bonus-dividend-stripping-checker -->
- [ ] `calc/bonus_dividend_stripping_checker.py` (sa/bonus-dividend-stripping-checker/: is a loss on shares or units bought just before a record date ignored, section 175(8) to (10); the cost moved to bonus units): PAGE, the form, the result, notes and patterns. Terms chosen: record date = अभिलेखतिथिः (record date); loss ignored = उपेक्षिता हानिः; buying window = क्रयकालः; selling window = विक्रयकालः; exempt dividend or income = करमुक्तः लाभांशः आयः वा. Machine-drafted: check that the window and verdict lines read naturally with dates filled in.
<!-- round-64 bond-debenture-tax-calculator -->
- [ ] `calc/bond_debenture_tax_calculator.py` (sa/bond-debenture-tax-calculator/: a listed or unlisted bond or debenture, a market-linked debenture or a zero-coupon bond sold or redeemed; sections 2(101), 76 and 197, TDS under 393(1)): PAGE, the form, the result, notes and patterns. Terms chosen: bond = ऋणपत्रम् (bond); debenture = डिबेञ्चर-पत्रम्; listed = सूचीबद्धम्; unlisted = असूचीबद्धम्; market-linked debenture = विपणि-सम्बद्धं डिबेञ्चर-पत्रम्; zero-coupon bond = शून्य-कूपन-ऋणपत्रम्; short-term / long-term = अल्पकालिकम् / दीर्घकालिकम्; capital gain = मूलधनलाभः. Machine-drafted: check that the type names and the loss and TDS notes read naturally.
