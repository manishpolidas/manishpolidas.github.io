# Marathi (mr): native-speaker review checklist

STATUS in `__init__.py` is `"draft"`: the Marathi was written with machine help (from the Hindi package, string by
string, with the English keys and regexes unchanged) and has not been read by a Marathi-speaking reviewer. Set it to
`"reviewed"` (with the date and reviewer below) only once every box is ticked.

## What to read

- [ ] `ui.py` (E): labels, buttons, hints and the result sentences of the first six calculators, the site menu and
      footer, and (at the end) the copied / WhatsApp result texts.
- [ ] `runtime.py` (P): the templates (the Marathi side) of each pattern. `$1`, `$2`.. are numbers, dates or words the
      calculator fills in; check the sentence reads well with each in place (try the example inputs). The block at the
      end covers "Copy result", "Share on WhatsApp" and the print sheet.
- [ ] `words.py` (W): "new"/"old", months, states and other fragments that are put inside sentences.
- [ ] `calc/<slug>.py`, one per page: PAGE (title, desc, h1, lede, small, secs) and the page's own E, W, P.
- [ ] Each built page at `mr/<slug>/`, read in a browser with the example inputs and a few of your own;
      `node taxbachat/_src/tests/lang_mr.js` lists English or Hindi left in the result, copy and WhatsApp text.

## Terms chosen (check that these are what Marathi readers use)

| English | Marathi used | Note |
|---|---|---|
| regime (new / old) | करप्रणाली (नवीन / जुनी) | as in Marathi newspapers; Hindi uses व्यवस्था |
| deduction | वजावट (pl. वजावटी) | standard deduction = प्रमाणित वजावट |
| exemption / tax break | सवलत (pl. सवलती) | |
| rebate | सूट (rebate) | English kept in brackets |
| surcharge, cess | अधिभार (surcharge), उपकर (cess) | |
| advance tax | आगाऊ कर | Hindi अग्रिम कर; also seen as "अग्रिम कर" in Marathi |
| self-assessment tax | स्व-निर्धारण कर | |
| assessment year / financial year | निर्धारण वर्ष / आर्थिक वर्ष | |
| refund | परतावा (refund) | |
| salary / basic pay | पगार / मूळ पगार | वेतन only for "wages" (gratuity, labour codes) |
| professional tax | व्यवसाय कर | Maharashtra's own name for it |
| income / taxable income | उत्पन्न / करपात्र उत्पन्न | |
| tax-free | करमुक्त | |
| capital gains; short / long term | भांडवली नफा; अल्पकालीन / दीर्घकालीन | |
| loss | तोटा | |
| home loan; principal | गृहकर्ज; मुद्दल | |
| rent; tenant; landlord | भाडे; भाडेकरू; घरमालक | |
| turnover; receipts | उलाढाल; मिळकत | |
| sole proprietor; partner; director | एकल मालक; भागीदार; संचालक | |
| presumptive | अनुमानित (presumptive) | |
| stamp duty; property tax | मुद्रांक शुल्क; मालमत्ता कर (महापालिका कर) | |
| employer | नियोक्ता | "कंपनी"/"मालक" are commoner in speech; check |
| enter (a figure) | भरा | also used for "pay"; check that each sentence is unambiguous |

Loanwords kept as English sounds (in Devanagari): कॅल्क्युलेटर, रिटर्न, फॉर्म, स्लॅब, पोर्टल, ब्राउझर, लिंक, शेअर्स,
म्युच्युअल फंड, युनिट्स, ब्रोकरेज, बुक प्रॉफिट, पेरोल, स्टेटमेंट, ऑडिट, बोनस, इन्सेंटिव्ह, लॉक-इन, ग्रॅच्युइटी, पेन्शन.
Kept in Latin: section numbers, form names (ITR-2, Form 16, Form 121, 80C), TDS, TCS, HRA, PF, NPS, CTC, PAN, UPI, FD,
SIP, SWP, NAV, and the English legal quotes on the TDS page.

## Known points to check

- [ ] **"old" inside a sentence.** W maps "old" to जुनी and many templates read "$1 करप्रणालीत". With "old" this gives
      "जुनी करप्रणालीत" where good Marathi is "जुन्या करप्रणालीत" (oblique). "नवीन" has no such problem. Fixing it means
      giving those templates their own wording for "old" (a pattern per regime) rather than the shared W fragment.
- [ ] Postpositions after a figure are written with a space: "₹5,000 वर", "$1 च्या", "2026-27 साठी". Check this is the
      spacing you want (the figure is filled in by the page, so it cannot be joined to the word).
- [ ] Split sentences (f-strings in `calc/*.py` with figures between pieces, e.g. business-structure, SWP, TDS late fee,
      PPF/Sukanya): read them on the built page, not in the file.
- [ ] Copy and WhatsApp text: each line is translated by itself (runtime `TB.msg`); check a few copied results.
- [ ] `"I can still save … with the old regime"` uses the masculine "शकतो"; Marathi has no neutral first person here.

## What to check everywhere

- [ ] Meaning: the Marathi says what the English says, no more and no less. Hedged English ("usually", "may") stays hedged.
- [ ] Register: plain, everyday Marathi a salaried reader understands; English term in brackets where readers know it better.
- [ ] Legal names stay exact: section numbers, form names, Act names and years as in English.
- [ ] Numbers: Latin digits with Indian grouping (₹12,00,000; ₹1.5 लाख). Never Devanagari digits.
- [ ] Dates: "31 जुलै 2027" (day, Marathi month, year), as `mr_date()` writes them.
- [ ] Every page still says it is information, not advice, and that the English page prevails if the two differ.
- [ ] Spelling is consistent across files (e.g. कॅल्क्युलेटर, ग्रॅच्युइटी, करप्रणाली, वजावट).

## After review

- [ ] Fixes made in the files above; `python3 build.py` (mr enabled) and `node tests/lang_mr.js` pass.
- [ ] STATUS = "reviewed"; reviewer and date: ____________________

## round-64

- [ ] `calc/reinvestment_deadline_tracker.py` (page mr/reinvestment-deadline-tracker/): the reinvestment last dates for a long-term gain (sections 82, 85, 86): the form labels, the status words, the clawback warnings and the two "Before you rely on it" sections. Machine-assisted draft: check the terms for "Capital Gains Account Scheme" (kept close to English), "lock-in" and "deposit", and that section numbers (82, 85, 86, 54, 54EC, 54F) are as in English.
- [ ] `calc/business_limits_meter.py` (business-limits-meter): the business limits meter: PAGE, the form, the status of each limit, the notes and the four patterns (verdict, receipts line, share of receipts, share text).
- [ ] `calc/penalty_and_waiver_calculator.py` (mr/penalty-and-waiver-calculator/): दंड (penalty), माफी (waiver), कमी उत्पन्न दाखवणे (under-reporting), चुकीची माहिती (misreporting), कर निर्धारण अधिकारी; कलम क्रमांक इंग्रजीप्रमाणे.
<!-- round-64 tax-demand-interest-calculator -->
- [ ] `calc/tax_demand_interest_calculator.py` (tax demand interest calculator, section 411, old 220): PAGE, E and P. Terms chosen here: notice of demand = “मागणी नोटीस”; instalments, waiver and appeal = “हप्ते, माफी आणि अपील”. The month-counting words are copied from this package's TDS late interest page. Machine-drafted: check that the 30-day last date, the 1% a month interest, the instalment (411(5)), waiver (411(7)) and appeal (411(12)) sentences read naturally.
- [ ] `calc/appeal_deadline_and_fee_calculator.py` (appeal-deadline-and-fee-calculator: last date, fee and form for an
      income tax appeal, sections 358 and 362). Terms chosen: Commissioner (Appeals) = आयुक्त (अपील); Appellate Tribunal =
      अपील न्यायाधिकरण; rectification = दुरुस्तीचा (rectification) आदेश; waiver application (section 440) = माफीचा अर्ज (कलम 440). Check that the legal names
      read naturally and that "notice of demand" and "grounds of appeal" in brackets are clear.
<!-- round-64 rent-arrears-calculator -->
- [ ] `calc/rent_arrears_calculator.py` (mr/rent-arrears-calculator/: rent arrears and unpaid rent recovered later, section 23, old 25A): PAGE, E and P. Terms chosen: arrears of rent = “थकीत भाडे”; unrealised rent = “बुडीत भाडे”; income from house property = “घरमालमत्तेपासूनचे उत्पन्न” (as on the rental income page). Machine-drafted: check that the 30% and 70% sentences read naturally.
<!-- round-64 business-asset-sale-calculator -->
- [ ] `calc/business_asset_sale_calculator.py` (mr/business-asset-sale-calculator/: depreciation and sale of a business asset, sections 33, 41(1)(c) and 74(2), (3)): PAGE, the form, the result, notes and patterns. Terms chosen: block of assets = मालमत्तेचा ब्लॉक; depreciation = घसारा; written-down value = लिखित मूल्य (WDV); short-term capital gain = अल्पकालीन भांडवली नफा. Machine-drafted: check that the block, written-down value and short-term gain sentences read naturally and that section numbers are as in English.
<!-- round-64 tax-time-limits-checker -->
- [ ] `calc/tax_time_limits_checker.py` (mr/tax-time-limits-checker/: is a notice in time, sections 270(4), 270(9), 282 and 287(8)): PAGE, E and P. Terms chosen: Scrutiny notice (section 270(8)) = छाननीची (scrutiny) नोटीस (कलम 270(8)); Notice to show cause (section 281) = कारणे दाखवा नोटीस (कलम 281); Notice about escaped income (section 280) = सुटलेल्या उत्पन्नाची नोटीस (कलम 280); Rectification = दुरुस्ती (rectification). Machine-drafted: check that the time-limit sentences (nine months, three months, four years and three months, six years at ₹50 lakh) read naturally and that section numbers are as in English. Also adds the "What next" label "Is the notice in time?" to calc/appeal_deadline_and_fee_calculator.py.

- [ ] `calc/return_routes_2026_27.py` (return-routes-2026-27: 2026-27 due date, belated, revised and updated return windows, the
      section 428 fees and section 423 interest). Terms chosen: belated = विलंबित; revised = सुधारित; updated return = अद्ययावत रिटर्न (ITR-U); condonation = विलंब माफी; late fee = लेट फी. Check that the route names and the fee
      sentences read naturally.
- [ ] `calc/property_buyer_checklist.py` (mr/property-buyer-checklist/: the property buyer tax checklist: TDS and its dates, the stamp duty value gap, the cash limit, the NRI seller). Terms: stamp duty value = मुद्रांक शुल्क मूल्य (as in this package's property TDS page); seller = विक्रेता; non-resident = अनिवासी (NRI); income from other sources = इतर स्रोतांतून उत्पन्न. Check that the cash-limit and gap sentences read naturally.
<!-- round-64 defective-return-checker -->
- [ ] `calc/defective_return_checker.py` (mr/defective-return-checker/: which of the four rule 166(1) conditions makes a return defective, how to fix it, the 15 days of section 263(7)(a)): PAGE, E and P. Terms chosen: defective return = सदोष रिटर्न; updated return = अपडेटेड रिटर्न; invalid = अवैध; Assessing Officer = करनिर्धारण अधिकारी (as on the appeal page). Portal button names stay in English.
<!-- round-64 lock-in-break-tax-checker -->
- [ ] `calc/lock_in_break_tax_checker.py` (mr/lock-in-break-tax-checker/: a house sold, a policy stopped or a deposit broken too early, Schedule XV paragraphs 4 and 5, sections 82 and 86): PAGE, the form, the result, notes and patterns. Terms chosen: lock-in = “लॉक-इन”; added back = “पुन्हा जोडले”; safe date = “सुरक्षित तारीख”; deduction = वजावट; exemption = सूट; capital gains = भांडवली नफा. Machine-drafted: check that the item names and the safe-date lines read naturally.
<!-- round-64 amt-calculator -->
- [ ] `calc/amt_calculator.py` (mr/amt-calculator/: alternate minimum tax, section 206(2), old 115JC): PAGE, the form, the result, notes and patterns. Terms chosen: alternate minimum tax = पर्यायी किमान कर (AMT); adjusted total income = समायोजित एकूण उत्पन्न; regular tax = नियमित कर; credit carried forward = पुढे नेलेले क्रेडिट. Machine-drafted: check that the adjusted total income, regular tax and credit sentences read naturally and that section and form numbers are as in English.

<!-- round-64 compliance-penalty-finder -->
- [ ] `calc/compliance_penalty_finder.py` (mr/compliance-penalty-finder/: fees and penalties for missed filings, sections 427 to 430, 439 to 471 as the Finance Act, 2026 changed them): PAGE, form, result, notes and patterns. Terms chosen: fee = “शुल्क”; penalty = “दंड”; most it can be = “जास्तीत जास्त”. Machine-drafted: check that the fee/penalty distinction reads naturally, and that section numbers (427, 428(c), 454, 465(1)(d)) and old numbers (234E, 271B, 271FA) are as in English.

<!-- round-64 nri-share-fund-tax-calculator -->
- [ ] `calc/nri_share_fund_tax_calculator.py` (nri-share-fund-tax-calculator: NRI tax on Indian shares and mutual funds, sections 196, 197, 198 and 156, TDS refund or balance): PAGE, E and P. Terms chosen: non-resident = अनिवासी; resident = निवासी; basic exemption = मूळ सूट मर्यादा; rebate = सवलत (rebate); short-term / long-term gains = अल्पकालीन / दीर्घकालीन नफा; listed = सूचीबद्ध; surcharge = अधिभार; cess = उपकर; refund = परतावा. Machine-drafted: check that the rule that the unused basic exemption and the rebate are for residents only reads clearly, and that the quoted words of the Act read naturally.
<!-- round-64 corporate-action-cost-calculator -->
- [ ] `calc/corporate_action_cost_calculator.py` (mr/corporate-action-cost-calculator/: the cost and holding date of each lot after a bonus issue, a rights issue or a demerger; sections 90(6), 73 and 2(101)): PAGE, E and P. Terms chosen: bonus issue = बोनस इश्यू, rights issue = राइट्स इश्यू, demerger = डीमर्जर, lot = लॉट, allotment = वाटप (allotment), rights entitlement = राइट्सचा हक्क, net book value = निव्वळ पुस्तकी मूल्य, net worth = नेटवर्थ, long-term = दीर्घ मुदत. Machine-assisted draft: a native reader should check that the verdict and copy lines read naturally.
<!-- round-64 reit-invit-distribution-calculator -->
- [ ] `calc/reit_invit_distribution_calculator.py` (mr/reit-invit-distribution-calculator/: a REIT or InvIT payout split into taxable and exempt parts, the specified sum of section 92(2)(k) and the new cost per unit, sections 223 and 72(4), Schedule V Sl. 3 to 5): PAGE, the form, the result, notes and patterns. Terms chosen: payout = पेआउट; repayment of debt or capital = कर्ज किंवा भांडवलाची परतफेड; specified sum = निर्दिष्ट रक्कम (specified sum); issue price = इश्यू किंमत; exempt = करमुक्त; dividend = लाभांश (dividend). Machine-drafted: check that the repayment and specified-sum lines read naturally and that section numbers are as in English.
<!-- round-64 bonus-dividend-stripping-checker -->
- [ ] `calc/bonus_dividend_stripping_checker.py` (mr/bonus-dividend-stripping-checker/: is a loss on shares or units bought just before a record date ignored, section 175(8) to (10); the cost moved to bonus units): PAGE, the form, the result, notes and patterns. Terms chosen: record date = रेकॉर्ड तारीख; loss ignored = दुर्लक्षित तोटा; buying window = खरेदीची मुदत; selling window = विक्रीची मुदत; exempt dividend or income = करमुक्त डिव्हिडंड किंवा उत्पन्न. Machine-drafted: check that the window and verdict lines read naturally with dates filled in.
<!-- round-64 bond-debenture-tax-calculator -->
- [ ] `calc/bond_debenture_tax_calculator.py` (mr/bond-debenture-tax-calculator/: a listed or unlisted bond or debenture, a market-linked debenture or a zero-coupon bond sold or redeemed; sections 2(101), 76 and 197, TDS under 393(1)): PAGE, the form, the result, notes and patterns. Terms chosen: listed = सूचीबद्ध; unlisted = असूचीबद्ध; market-linked debenture = मार्केट-लिंक्ड डिबेंचर; zero-coupon bond = झिरो-कूपन बाँड; short-term / long-term = अल्पकालीन / दीर्घकालीन; capital gain = भांडवली नफा; indexation = इंडेक्सेशन. Machine-drafted: check that the type names and the loss and TDS notes read naturally.
