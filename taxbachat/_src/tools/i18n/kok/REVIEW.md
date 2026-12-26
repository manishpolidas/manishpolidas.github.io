# Konkani (kok): native-speaker review checklist

STATUS in `__init__.py` is `"draft"`: the Konkani was written with machine help (from the English keys, with the Hindi
package as the structural model) and has not been read by a Konkani speaker. Set it to `"reviewed"` (with the date and
reviewer below) only once every box is ticked.

Variety: standard Goan Konkani in Devanagari, the script of the Eighth Schedule and of the Goa Official Language Act.
Everyday words were preferred over Sanskritised ones, and over Marathi or Hindi forms (e.g. आसा/ना, जाल्यार, देखून,
म्हयनो, पगार, भाडें, लुकसाण, आगाव कर, न्हय, पळयात).

## What to read

- [ ] `ui.py` (E): labels, buttons, hints, the result sentences of the first six calculators, the menu and footer, the
      shared-script words (site.RUNTIME_KEYS) and the offline page (offline/kok/).
- [ ] `runtime.py` (P): the templates of each pattern. `$1`, `$2`.. are numbers, dates or words the calculator fills in;
      check each sentence with an example input. The last block holds the Copy result / WhatsApp share sentences.
- [ ] `words.py` (W): "new"/"old" (नवी/पोरणी, agreeing with पद्दत), months, states.
- [ ] `calc/<slug>.py`, one per page (20): PAGE (title, desc, h1, lede, small, secs) and the page's own E, W, P.
- [ ] Each built page at `kok/<slug>/`, read in a browser with the example inputs and a few of your own.

## Terms chosen (check these first)

| English | Konkani used | Note |
|---|---|---|
| tax regime | पद्दत (नवी पद्दत / पोरणी पद्दत) | feminine; see "Grammar" below |
| income tax | आयकर | उत्पन्न कर is the alternative |
| income | उत्पन्न | |
| salary / basic pay | पगार / मूळ पगार | |
| deduction / exemption / rebate | वजावट / सूट / सूट (rebate) | rebate keeps the English in brackets |
| advance tax | आगाव कर (advance tax) | |
| self-assessment tax | स्व-मूल्यांकन कर | |
| professional tax | वेवसाय कर (professional tax) | |
| employer | मालक | also used for "owner" on the business-structure page |
| business / profession | धंदो / वेवसाय | |
| profit / gain / loss | नफो / फायदो / लुकसाण | business profit = नफो; capital gain = भांडवली फायदो |
| short-term / long-term | अल्प मुदतीचो / दीर्घ मुदतीचो | |
| listed / unlisted shares | वळेरेंतले / वळेरे भायले (listed/unlisted) | |
| section (of the Act) | कलम | Act = कायदो (आयकर कायदो, 2025) |
| assessment year / financial year | मूल्यांकन वर्स / आर्थीक वर्स | |
| stamp duty | मुद्रांक शुल्क | |
| property tax (municipal) | घरपट्टी / नगरपालिकेचो कर | |
| refund | परतावो (refund) | |
| instalment | हप्तो | |
| receipts (business) | येणें (receipts) | |
| dearness allowance | म्हारगाय भत्तो (DA) | |

Loanwords kept as people say them: कॅल्क्युलेटर, ग्रॅच्युइटी, पेन्शन, स्लॅब, फंड, शेअर, टर्नओव्हर, बोनस, पॉलिसी,
प्रिमियम, स्टेटमेंट, पेमेंट, रिटर्न, ब्राउझर, डिव्हायस, ऑफलायन, ॲप, क्रिप्टो, एक्सचेंज. Abbreviations and form names
stay in Latin letters (TDS, HRA, PF, NPS, ITR-2, Form 16, Form 141, 80C).

## Grammar to check

- [ ] Regime adjectives: the W fragments give the direct forms नवी/पोरणी, so templates were written to keep them in the
      direct case ("कर ($1 पद्दत)", "$1 पद्दत स्वस्त") instead of the oblique (नव्या पद्दतींत). Read each such
      template for naturalness.
- [ ] "$1 वर्सां" is used for "1 year" too (the regex captures "years?"); same with "$1 म्हयने" in a few places.
- [ ] Gender and number of words filled in for `$n` (e.g. "$1 चो/ची/चें").
- [ ] Copy result: a line with no own entry is translated label by label ("label: value").

## What to check everywhere

- [ ] Meaning: the Konkani says what the English says, no more and no less; hedged English stays hedged.
- [ ] Register: plain everyday Konkani; the English term in brackets where readers know it better.
- [ ] Legal names exact: section numbers, form names, Act names and years as in English.
- [ ] Numbers: Latin digits with Indian grouping (₹12,00,000; ₹1.5 लाख; कोटी for crore). Never Devanagari digits.
- [ ] Dates: "31 जुलय 2027" (`kok_date()`); months जानेवारी … डिसेंबर.
- [ ] Every page says it is information, not advice (ही म्हायती, सल्लो न्हय), and that the English page prevails.
- [ ] One spelling per word across files.

## After review

- [ ] Fixes made; `python3 build.py`, `node tests/lang_kok.js` and `node tests/i18n_parity.js --lang kok` pass.
- [ ] STATUS = "reviewed"; reviewer and date: ____________________

## round-64

- [ ] `calc/reinvestment_deadline_tracker.py` (page kok/reinvestment-deadline-tracker/): the reinvestment last dates for a long-term gain (sections 82, 85, 86): the form labels, the status words, the clawback warnings and the two "Before you rely on it" sections. Machine-assisted draft: check the terms for "Capital Gains Account Scheme" (kept close to English), "lock-in" and "deposit", and that section numbers (82, 85, 86, 54, 54EC, 54F) are as in English.
- [ ] `calc/business_limits_meter.py` (business-limits-meter): the business limits meter: PAGE, the form, the status of each limit, the notes and the four patterns (verdict, receipts line, share of receipts, share text).
- [ ] `calc/penalty_and_waiver_calculator.py` (kok/penalty-and-waiver-calculator/): दंड (penalty), माफी (waiver), उणें उत्पन्न दाखोवप (under-reporting), चुकीची म्हायती (misreporting), कर निर्धारण अधिकारी; कलम क्रमांक इंग्लीशांतल्या भशेन.
<!-- round-64 tax-demand-interest-calculator -->
- [ ] `calc/tax_demand_interest_calculator.py` (tax demand interest calculator, section 411, old 220): PAGE, E and P. Terms chosen here: notice of demand = “मागणी नोटीस”; instalments, waiver and appeal = “हप्ते, माफी आनी अपील”. The month-counting words are copied from this package's TDS late interest page. Machine-drafted: check that the 30-day last date, the 1% a month interest, the instalment (411(5)), waiver (411(7)) and appeal (411(12)) sentences read naturally.
- [ ] `calc/appeal_deadline_and_fee_calculator.py` (appeal-deadline-and-fee-calculator: last date, fee and form for an
      income tax appeal, sections 358 and 362). Terms chosen: Commissioner (Appeals) = आयुक्त (अपील); Appellate Tribunal =
      अपील न्यायाधिकरण; rectification = सुदारणेचो (rectification) आदेश; waiver application (section 440) = माफेचो अर्ज (कलम 440). Check that the legal names
      read naturally and that "notice of demand" and "grounds of appeal" in brackets are clear.
<!-- round-64 rent-arrears-calculator -->
- [ ] `calc/rent_arrears_calculator.py` (kok/rent-arrears-calculator/: rent arrears and unpaid rent recovered later, section 23, old 25A): PAGE, E and P. Terms chosen: arrears of rent = “थकपाक भाडें”; unrealised rent = “बुडीत भाडें”; income from house property = “घर मालमत्तेचें उत्पन्न” (as on the rental income page). Machine-drafted: check that the 30% and 70% sentences read naturally.
<!-- round-64 business-asset-sale-calculator -->
- [ ] `calc/business_asset_sale_calculator.py` (kok/business-asset-sale-calculator/: depreciation and sale of a business asset, sections 33, 41(1)(c) and 74(2), (3)): PAGE, the form, the result, notes and patterns. Terms chosen: block of assets = मालमत्तेचो ब्लॉक; depreciation = घसारो; written-down value = बरयल्लें मोल (WDV); short-term capital gain = उण्या काळाचो भांडवली फायदो. Machine-drafted: check that the block, written-down value and short-term gain sentences read naturally and that section numbers are as in English.
<!-- round-64 tax-time-limits-checker -->
- [ ] `calc/tax_time_limits_checker.py` (kok/tax-time-limits-checker/: is a notice in time, sections 270(4), 270(9), 282 and 287(8)): PAGE, E and P. Terms chosen: Scrutiny notice (section 270(8)) = छाननेची (scrutiny) नोटीस (कलम 270(8)); Notice to show cause (section 281) = कारण दाखयात नोटीस (कलम 281); Notice about escaped income (section 280) = सुटिल्ल्या उत्पन्नाची नोटीस (कलम 280); Rectification = सुदारणा (rectification). Machine-drafted: check that the time-limit sentences (nine months, three months, four years and three months, six years at ₹50 lakh) read naturally and that section numbers are as in English. Also adds the "What next" label "Is the notice in time?" to calc/appeal_deadline_and_fee_calculator.py.

- [ ] `calc/return_routes_2026_27.py` (return-routes-2026-27: 2026-27 due date, belated, revised and updated return windows, the
      section 428 fees and section 423 interest). Terms chosen: belated = उशिराचो; revised = सुदारिल्लो; updated return = अद्ययावत रिटर्न (ITR-U); condonation = उशिराची माफी; late fee = लेट फी. Check that the route names and the fee
      sentences read naturally.
- [ ] `calc/property_buyer_checklist.py` (kok/property-buyer-checklist/: the property buyer tax checklist: TDS and its dates, the stamp duty value gap, the cash limit, the NRI seller). Terms: stamp duty value = मुद्रांक शुल्क मोल (as in this package's property TDS page); seller = विकपी; non-resident = अनिवासी (NRI); income from other sources = हेर स्रोतांतल्यान उत्पन्न. Check that the cash-limit and gap sentences read naturally.
<!-- round-64 defective-return-checker -->
- [ ] `calc/defective_return_checker.py` (kok/defective-return-checker/: which of the four rule 166(1) conditions makes a return defective, how to fix it, the 15 days of section 263(7)(a)): PAGE, E and P. Terms chosen: defective return = दोशी रिटर्न; updated return = अपडेटेड रिटर्न; invalid = अवैध; Assessing Officer = कर निर्धारण अधिकारी (as on the appeal page). Portal button names stay in English.
<!-- round-64 lock-in-break-tax-checker -->
- [ ] `calc/lock_in_break_tax_checker.py` (kok/lock-in-break-tax-checker/: a house sold, a policy stopped or a deposit broken too early, Schedule XV paragraphs 4 and 5, sections 82 and 86): PAGE, the form, the result, notes and patterns. Terms chosen: lock-in = “लॉक-इन”; added back = “परत जोडटात”; safe date = “सुरक्षीत तारीख”; deduction = वजावट; exemption = सूट; capital gains = भांडवली फायदो. Machine-drafted: check that the item names and the safe-date lines read naturally.
<!-- round-64 amt-calculator -->
- [ ] `calc/amt_calculator.py` (kok/amt-calculator/: alternate minimum tax, section 206(2), old 115JC): PAGE, the form, the result, notes and patterns. Terms chosen: alternate minimum tax = पर्यायी किमान कर (AMT); adjusted total income = समायोजीत एकूण उत्पन्न; regular tax = सादो कर; credit carried forward = फुडें व्हेल्लें क्रेडिट. Machine-drafted: check that the adjusted total income, regular tax and credit sentences read naturally and that section and form numbers are as in English.

<!-- round-64 compliance-penalty-finder -->
- [ ] `calc/compliance_penalty_finder.py` (kok/compliance-penalty-finder/: fees and penalties for missed filings, sections 427 to 430, 439 to 471 as the Finance Act, 2026 changed them): PAGE, form, result, notes and patterns. Terms chosen: fee = “शुल्क”; penalty = “दंड”; most it can be = “चडांत चड”. Machine-drafted: check that the fee/penalty distinction reads naturally, and that section numbers (427, 428(c), 454, 465(1)(d)) and old numbers (234E, 271B, 271FA) are as in English.

<!-- round-64 nri-share-fund-tax-calculator -->
- [ ] `calc/nri_share_fund_tax_calculator.py` (nri-share-fund-tax-calculator: NRI tax on Indian shares and mutual funds, sections 196, 197, 198 and 156, TDS refund or balance): PAGE, E and P. Terms chosen: non-resident = अनिवासी; resident = निवासी; basic exemption = मूळ सूट मर्यादा; rebate = रिबेट; short-term / long-term gains = अल्प मुदतीचो / दीर्घ मुदतीचो फायदो; listed = वळेरेंतले; surcharge = अधिभार; cess = उपकर; refund = परतावो. Machine-drafted: check that the rule that the unused basic exemption and the rebate are for residents only reads clearly, and that the quoted words of the Act read naturally.
<!-- round-64 corporate-action-cost-calculator -->
- [ ] `calc/corporate_action_cost_calculator.py` (kok/corporate-action-cost-calculator/: the cost and holding date of each lot after a bonus issue, a rights issue or a demerger; sections 90(6), 73 and 2(101)): PAGE, E and P. Terms chosen: bonus issue = बोनस इश्यू, rights issue = राइट्स इश्यू, demerger = डीमर्जर, lot = लॉट, allotment = वांटप (allotment), rights entitlement = राइट्साचो हक्क, net book value = निव्वळ बुक मोल, net worth = नेटवर्थ, listed = वळेरेंतलो (as on the share pages), long-term = दीर्घ मुदत. Machine-assisted draft: a native reader should check that the verdict and copy lines read naturally.
<!-- round-64 reit-invit-distribution-calculator -->
- [ ] `calc/reit_invit_distribution_calculator.py` (kok/reit-invit-distribution-calculator/: a REIT or InvIT payout split into taxable and exempt parts, the specified sum of section 92(2)(k) and the new cost per unit, sections 223 and 72(4), Schedule V Sl. 3 to 5): PAGE, the form, the result, notes and patterns. Terms chosen: payout = पेआउट; repayment of debt or capital = रीण वा भांडवलाची परतफेड; specified sum = निर्दिष्ट रक्कम (specified sum); issue price = इश्यू मोल; exempt = सूट आशिल्लें; dividend = लाभांश (dividend). Machine-drafted: check that the repayment and specified-sum lines read naturally and that section numbers are as in English.
<!-- round-64 bonus-dividend-stripping-checker -->
- [ ] `calc/bonus_dividend_stripping_checker.py` (kok/bonus-dividend-stripping-checker/: is a loss on shares or units bought just before a record date ignored, section 175(8) to (10); the cost moved to bonus units): PAGE, the form, the result, notes and patterns. Terms chosen: record date = रेकॉर्ड तारीख; loss ignored = सोडिल्लें लुकसाण; buying window = घेवपाची मुदत; selling window = विकपाची मुदत; exempt dividend or income = करमुक्त डिव्हिडंड वा उत्पन्न. Machine-drafted: check that the window and verdict lines read naturally with dates filled in.
<!-- round-64 bond-debenture-tax-calculator -->
- [ ] `calc/bond_debenture_tax_calculator.py` (kok/bond-debenture-tax-calculator/: a listed or unlisted bond or debenture, a market-linked debenture or a zero-coupon bond sold or redeemed; sections 2(101), 76 and 197, TDS under 393(1)): PAGE, the form, the result, notes and patterns. Terms chosen: listed = वळेरेंतलो; unlisted = वळेरे भायलो; market-linked debenture = मार्केट-लिंक्ड डिबेंचर; zero-coupon bond = झिरो-कूपन बॉण्ड; short-term / long-term = अल्प मुदतीचो / दीर्घ मुदतीचो; capital gain = भांडवली फायदो; indexation = इंडेक्सेशन. Machine-drafted: check that the type names and the loss and TDS notes read naturally.
