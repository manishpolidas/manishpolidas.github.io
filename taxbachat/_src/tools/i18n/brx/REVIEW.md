# Bodo (brx, बड़ो): native-speaker review checklist

STATUS in `__init__.py` is `"draft"`. The Bodo here was written with machine help, working from the English keys and
the Hindi package (tools/i18n/hi/) as a guide. It has **not** been read by a Bodo speaker, and it needs a careful
read: Bodo has less settled tax and finance vocabulary than Hindi, so several choices below are guesses that a
reviewer should confirm or replace. Set STATUS to `"reviewed"` (with the date and reviewer below) only once every box
is ticked.

## What to read

- [ ] `ui.py` (E): labels, buttons, hints, the result sentences of the first six calculators, the menu and footer,
      the A4 block (texts the shared scripts write: "Result", "See result", "Printed on {day}" ...), the verdicts as
      Copy result / WhatsApp send them, and the offline page (offline/brx/).
- [ ] `runtime.py` (P): the templates. `$1`, `$2`.. are amounts, dates or words the calculator fills in; read each
      sentence with an example in place. Bodo is SOV with suffixes (-नि, -आव, -निफ्राय, -खौ, -नो): check the suffix
      after `$n` reads well (written with a space, e.g. "$1 नि", "$2 आव", because the slot is a figure).
- [ ] `words.py` (W): "new"/"old" (गोदान/गोजाम), months, states, and other fragments put inside sentences.
- [ ] `calc/<slug>.py`, one per page (20, including property-purchase-tds-calculator): PAGE (title, desc, h1, lede, small, secs) and the page's own E, W, P.
- [ ] Each built page at `brx/<slug>/`, read in a browser with the example inputs and a few of your own.

## Terms chosen (confirm or replace)

| English | Bodo used | Note |
|---|---|---|
| tax | खाजना | established Bodo word |
| income tax | आय खाजना | "आय" is a loan (Assamese/Hindi); "मोननाय" (getting) is used for receipts |
| regime / new / old | बेबस्था / गोदान / गोजाम | |
| salary | दरमाहा | |
| basic salary | बेसिक दरमाहा | loan "बेसिक" |
| allowance | भाता | HRA = न भारा भाता |
| rent / house / landlord | भारा / न / न-गिरि | tenant = भाराथाग्रा |
| tax-free / taxable | खाजना-गैयि / खाजना गोनां | |
| exemption | रेहाइ | from Assamese ৰেহাই |
| result | फिथाइ | |
| number(s) you enter | अनजिमा(फोर) | |
| interest | सुद | |
| loan | धार | home loan = न धार |
| profit / loss | मुनाफा / लोकसान | |
| employer / employee | हाबा होग्रा / हाबाग्रा | |
| resident / non-resident | थाग्रा / थाग्रा नङा | **check**: may read oddly; "रेसिडेन्ट" may be clearer |
| age / year / month / day | बैसो / बोसोर / दान / सान | |
| information, not advice | फोरमायथि, बुद्धि नङा | **check** "बुद्धि" for "advice" |
| check (verb) | नायसं | |
| enter (a figure) | लिर | |
| due date / last date | जोबथा तारिख | |
| penalty | जरिमाना | |
| property | सम्पत्ति | |
| short-term / long-term | गुसु समनि / गोलाव समनि | |
| financial year / assessment year | बित्त बोसोर / एसेसमेन्ट बोसोर | |
| Act / rule / section | आइन / नियम / दफा | section numbers stay as in English (दफा 80C) |
| crore / thousand / about | क'टि / हाजार / मोटामुटि | **check** "क'टि" |
| five / six / ten (written as words in English) | मोनबा / मोनद' / जि; "fifty rupees", "five hundred rupees" (PPF scheme text) as पचास, पांच श' | **check**: numbers spelled in words in English must stay words, not digits (the figure test compares digits) |

## Loanwords kept (no settled Bodo term found)

Kept in Devanagari, as Bodo readers commonly see them; a reviewer may prefer a Bodo coinage:
डिडाकसन (deduction), स्टेन्डार्ड डिडाकसन, रिबेट (rebate), सेस (cess), सारचार्ज (surcharge), स्लेब (slab),
एडभान्स खाजना (advance tax), सेल्फ-एसेसमेन्ट खाजना, रिटार्न (return), रिफान्ड (refund), प्रफेसनेल खाजना,
ग्रेच्युइटि (gratuity), पेन्सन, एनुइटि (annuity), केपिटेल गेइन (capital gains), प्रेजाम्पटिभ (presumptive),
टार्नअभार (turnover), अडिट, इन्डेक्सेसन, डिभिडेन्ड, इनभेस्टमेन्ट, शेयार, म्युचुएल फान्ड, इक्विटि, डेब्ट फान्ड,
बुक प्रफिट, डाइरेक्टार, पार्टनार, फार्म, कम्पानि, पेरल (payroll), स्टेटमेन्ट, चालान, फि (fee), सार्टिफिकेट,
न'टिस, पर्टेल (portal), कैलकुलेटर, ब्राउजार, डिभाइस, अफलाइन, एप, सिनियर सिटिजेन, लेबार क'ड, सोसियेल सिकुरिटि क'ड.
Form names (ITR-2, Form 16, Form 26AS, Form 141), section numbers (80C, 80CCD(1B), 234C, 393) and Act names and years
stay exactly as in English; a term in English in brackets follows the Bodo where readers know the English better.

## How Copy result and WhatsApp are covered

`__init__.py` `_untag()` adds a tag-less copy of every E entry and P pattern that has `<em>`/`<b>` in it (Copy result
and WhatsApp send the text with tags stripped); `runtime.py` ends with the share sentences ("My income tax for ..")
and the generic "label: value" pattern; `calc/tax_year_converter.py` has its own label entries. Read the WhatsApp
sentences in `runtime.py` (the block after "Bodo: lines of Copy result") as a reader would receive them.

## What to check

- [ ] Meaning: the Bodo says what the English says, no more and no less. Hedged English ("usually", "may") stays hedged.
- [ ] Register: plain, everyday Bodo a salaried reader understands, not literary.
- [ ] Spelling consistency (one spelling per word across files; e.g. मार्स for March, जुलाइ, सेप्टेम्बर; the months
      are in `words.py` MONTHS_BRX).
- [ ] Negatives and conditionals: forms such as होआब्ला (if not paid), लाखिआब्ला (if not invested), जाया (does
      not become), मोनाखै (does not get).
- [ ] Numbers: Latin digits with Indian grouping (₹12,00,000; ₹1.5 लाख). Never Devanagari digits.
- [ ] Dates: "31 जुलाइ 2027" (day, Bodo month, year), as `brx_date()` writes them.
- [ ] Every page still says it is information, not advice, and that the English page prevails if the two differ.
- [ ] The language name: LANGS uses "बड़ो"; text uses "बड़ो रावआव" (in Bodo). Confirm against "बर' राव".

## After review

- [ ] Fixes made in the files above; `python3 build.py`, `node tests/lang_brx.js`, `node tests/i18n_parity.js --lang brx`
      pass.
- [ ] STATUS = "reviewed"; reviewer and date: ____________________

## round-64

- [ ] `calc/reinvestment_deadline_tracker.py` (page brx/reinvestment-deadline-tracker/): the reinvestment last dates for a long-term gain (sections 82, 85, 86): the form labels, the status words, the clawback warnings and the two "Before you rely on it" sections. Machine-assisted draft: check the terms for "Capital Gains Account Scheme" (kept close to English), "lock-in" and "deposit", and that section numbers (82, 85, 86, 54, 54EC, 54F) are as in English.
- [ ] `calc/business_limits_meter.py` (business-limits-meter): the business limits meter: PAGE, the form, the status of each limit, the notes and the four patterns (verdict, receipts line, share of receipts, share text).
- [ ] `calc/penalty_and_waiver_calculator.py` (brx/penalty-and-waiver-calculator/): जरिमाना (penalty), निमाहा (waiver), खमसि आय दिन्थिनाय (under-reporting), गोरोन्थि गैयि फोरमायथि (misreporting), बिजिरग्रा अफिसार; दफा नम्बरफोर इंराजिनि बादि।
<!-- round-64 tax-demand-interest-calculator -->
- [ ] `calc/tax_demand_interest_calculator.py` (tax demand interest calculator, section 411, old 220): PAGE, E and P. Terms chosen here: notice of demand = “डिमान्ड न'टिस”; instalments, waiver and appeal = “किस्ति, रेहाइ आरो आपिल”. The month-counting words are copied from this package's TDS late interest page. Machine-drafted: check that the 30-day last date, the 1% a month interest, the instalment (411(5)), waiver (411(7)) and appeal (411(12)) sentences read naturally.
- [ ] `calc/appeal_deadline_and_fee_calculator.py` (appeal-deadline-and-fee-calculator: last date, fee and form for an
      income tax appeal, sections 358 and 362). Terms chosen: Commissioner (Appeals) = कमिसनार (आपिल); Appellate Tribunal =
      आपिल ट्राइबुनाल; rectification = सुजुनायनि (rectification) हुकुम; waiver application (section 440) = निमाहा होनायनि आबेदन (दफा 440). Check that the legal names
      read naturally and that "notice of demand" and "grounds of appeal" in brackets are clear.
<!-- round-64 rent-arrears-calculator -->
- [ ] `calc/rent_arrears_calculator.py` (brx/rent-arrears-calculator/: rent arrears and unpaid rent recovered later, section 23, old 25A): PAGE, E and P. Terms chosen: arrears of rent = “बाकि भारा”; unrealised rent = “मोनाखै थानाय भारा”; income from house property = “ननि सम्पत्तिनिफ्राय आय” (as on the rental income page). Machine-drafted: a Bodo reader should check the whole page, especially the sentences on the 30% deduction and rule 21.
<!-- round-64 business-asset-sale-calculator -->
- [ ] `calc/business_asset_sale_calculator.py` (brx/business-asset-sale-calculator/: depreciation and sale of a business asset, sections 33, 41(1)(c) and 74(2), (3)): PAGE, the form, the result, notes and patterns. Terms chosen: block of assets = सम्पत्तिनि ब्लक; depreciation = बेसेन खमनाय; written-down value = लिरनाय बेसेन (WDV); short-term capital gain = गुसुं समनि केपिटेल गेइन; loss = खहा. Machine-drafted: check that the block, written-down value and short-term gain sentences read naturally and that section numbers are as in English.
<!-- round-64 tax-time-limits-checker -->
- [ ] `calc/tax_time_limits_checker.py` (brx/tax-time-limits-checker/: is a notice in time, sections 270(4), 270(9), 282 and 287(8)): PAGE, E and P. Terms chosen: Scrutiny notice (section 270(8)) = नायसंनाय (scrutiny) नटिस (दफा 270(8)); Notice to show cause (section 281) = जाहोन दिन्थिनो नटिस (दफा 281); Notice about escaped income (section 280) = गोग्लैनाय आयनि नटिस (दफा 280); Rectification = सुजुनाय (rectification). Machine-drafted: check that the time-limit sentences (nine months, three months, four years and three months, six years at ₹50 lakh) read naturally and that section numbers are as in English. Also adds the "What next" label "Is the notice in time?" to calc/appeal_deadline_and_fee_calculator.py.

- [ ] `calc/return_routes_2026_27.py` (return-routes-2026-27: 2026-27 due date, belated, revised and updated return windows, the
      section 428 fees and section 423 interest). Terms chosen: belated = देरि; revised = सुदेरनाय; updated return = गोदान खालामनाय रिटार्न (ITR-U); condonation = देरि निमाहा; late fee = देरि मासुल. Check that the route names and the fee
      sentences read naturally.
- [ ] `calc/property_buyer_checklist.py` (brx/property-buyer-checklist/: the property buyer tax checklist: TDS and its dates, the stamp duty value gap, the cash limit, the NRI seller). Terms: stamp duty value = स्टाम्प फि दाम (as in this package's property TDS page); seller = फानग्रा; buyer = बायग्रा; non-resident = थाग्रा नङा (NRI); income from other sources = गुबुन फुंखानिफ्राय आय. Machine-assisted draft: check that the cash-limit and gap sentences read naturally.
<!-- round-64 defective-return-checker -->
- [ ] `calc/defective_return_checker.py` (brx/defective-return-checker/: which of the four rule 166(1) conditions makes a return defective, how to fix it, the 15 days of section 263(7)(a)): PAGE, E and P. Terms chosen: defective return = गोरोनथि गोनां रिटार्न; updated return = आपडेटेड रिटार्न; invalid = गोनां नङै; correct/fix = सुजु (as rectification on the appeal page); Assessing Officer = एसेसिं अफिसार. Portal button names stay in English. Machine-assisted draft: a native reader should check the verb forms.
<!-- round-64 lock-in-break-tax-checker -->
- [ ] `calc/lock_in_break_tax_checker.py` (brx/lock-in-break-tax-checker/: a house sold, a policy stopped or a deposit broken too early, Schedule XV paragraphs 4 and 5, sections 82 and 86): PAGE, the form, the result, notes and patterns. Terms chosen: lock-in = “लक-इन”; added back = “फिन दाजाबनो”; safe date = “रैखाथि तारिख”; deduction = डिडाकसन; exemption = रेहाइ; capital gains = पुंजि मुनाफा. Machine-drafted: a native speaker should check every line; the wording follows the rent arrears page.
<!-- round-64 amt-calculator -->
- [ ] `calc/amt_calculator.py` (brx/amt-calculator/: alternate minimum tax, section 206(2), old 115JC): PAGE, the form, the result, notes and patterns. Terms chosen: alternate minimum tax = गुबुन गोसोम खाजना (AMT); adjusted total income = फोसावनाय गासै आयखौ; regular tax = सरासनस्रा खाजना; credit carried forward = सिगांथि लांनाय क्रेडिट. Machine-drafted: check that the adjusted total income, regular tax and credit sentences read naturally and that section and form numbers are as in English.

<!-- round-64 compliance-penalty-finder -->
- [ ] `calc/compliance_penalty_finder.py` (brx/compliance-penalty-finder/: fees and penalties for missed filings, sections 427 to 430, 439 to 471 as the Finance Act, 2026 changed them): PAGE, form, result, notes and patterns. Terms chosen: fee = “फि”; penalty = “जरिमाना”; most it can be = “बांसिनसिन”. Machine-drafted: check that the fee/penalty distinction reads naturally, and that section numbers (427, 428(c), 454, 465(1)(d)) and old numbers (234E, 271B, 271FA) are as in English.

<!-- round-64 nri-share-fund-tax-calculator -->
- [ ] `calc/nri_share_fund_tax_calculator.py` (nri-share-fund-tax-calculator: NRI tax on Indian shares and mutual funds, sections 196, 197, 198 and 156, TDS refund or balance): PAGE, E and P. Terms chosen: non-resident = नन-रेसिडेन्ट (गैर-थानगिरि); resident = रेसिडेन्ट (थानगिरि); basic exemption = बेसिक एक्जेम्सन सीमा; rebate = रिबेट; short-term / long-term gains = गुसु समनि / गोलाव समनि मुनाफा; listed = लिस्टेड; surcharge = सारचार्ज; cess = सेस; refund = रिफान्ड. Machine-drafted: check that the rule that the unused basic exemption and the rebate are for residents only reads clearly, and that the quoted words of the Act read naturally.
<!-- round-64 corporate-action-cost-calculator -->
- [ ] `calc/corporate_action_cost_calculator.py` (brx/corporate-action-cost-calculator/: the cost and holding date of each lot after a bonus issue, a rights issue or a demerger; sections 90(6), 73 and 2(101)): PAGE, E and P. Terms chosen: bonus = बनास (as on the share page), rights issue = राइटस इस्यु, demerger = डिमार्जार, lot = लट, allotment = होनाय (allotment), rights entitlement = राइटसनि मोनथाय, net book value = नेट बुक भेलु, net worth = नेटवर्थ, long-term = गोलाव समनि, short-term = गुसु समनि, month = दान. Machine-assisted draft: a native reader should check that the verdict and copy lines read naturally.
<!-- round-64 reit-invit-distribution-calculator -->
- [ ] `calc/reit_invit_distribution_calculator.py` (brx/reit-invit-distribution-calculator/: a REIT or InvIT payout split into taxable and exempt parts, the specified sum of section 92(2)(k) and the new cost per unit, sections 223 and 72(4), Schedule V Sl. 3 to 5): PAGE, the form, the result, notes and patterns. Terms chosen: payout = पेआउट; repayment of debt or capital = धार एबा पुंजि फिन होनाय; specified sum = थि खालामनाय रां (specified sum); issue price = इस्यु दाम; exempt = रेहाइ मोननाय; resident = थाग्रा. Machine-drafted: check that the repayment and specified-sum lines read naturally and that section numbers are as in English.
<!-- round-64 bonus-dividend-stripping-checker -->
- [ ] `calc/bonus_dividend_stripping_checker.py` (brx/bonus-dividend-stripping-checker/: is a loss on shares or units bought just before a record date ignored, section 175(8) to (10); the cost moved to bonus units): PAGE, the form, the result, notes and patterns. Terms chosen: record date = रेकर्ड तारिख; loss ignored = नागारनाय लोकसान; buying window = बायनायनि सम; selling window = फान्नायनि सम; exempt dividend or income = खाजना रेहाइ डिभिडेन्ड एबा आय. Machine-drafted: check that the window and verdict lines read naturally with dates filled in.
<!-- round-64 bond-debenture-tax-calculator -->
- [ ] `calc/bond_debenture_tax_calculator.py` (brx/bond-debenture-tax-calculator/: a listed or unlisted bond or debenture, a market-linked debenture or a zero-coupon bond sold or redeemed; sections 2(101), 76 and 197, TDS under 393(1)): PAGE, the form, the result, notes and patterns. Terms chosen: listed = लिस्टेड; unlisted = लिस्टेड नङै; market-linked debenture = मार्केट-लिंक्ड डिबेन्चार; zero-coupon bond = जिरो-कुपन बन्ड; short-term / long-term = गुसु समनि / गोलाव समनि; capital gain = केपिटेल मुनाफा; indexation = इनडेक्सेसन. Machine-drafted: check that the type names and the loss and TDS notes read naturally.
