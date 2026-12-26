# Gujarati: native-speaker review checklist

STATUS in `__init__.py` is `"draft"`: the Gujarati was written with machine help (from the English, with the Hindi
package as the model) and has not been read by a Gujarati-speaking reviewer. Set it to `"reviewed"` (with the date and
reviewer below) only once every box is ticked.

## What to read

- [ ] `ui.py` (E): labels, buttons, hints and the result sentences of the first six calculators, the site menu and
      footer. The "A4" block covers what the shared scripts write (print summary, result bar, "(file now)").
- [ ] The last block of `runtime.py` ("Gujarati only"): the WhatsApp share sentences and "Copy result" lines.
      `__init__.py` also adds a tag-less copy of every entry with `<em>`, for the copied text.
- [ ] `runtime.py` (P): the templates (the Gujarati side) of each pattern. `$1`, `$2`.. are numbers, dates or words the
      calculator fills in; check the sentence reads well with each in place, including the postposition glued to it
      (`$1નો`, `$1માં`, `$1થી`, `$1ના રોજ`).
- [ ] `words.py` (W): "new"/"old", months, states and other fragments put inside sentences.
- [ ] `calc/<slug>.py`, one per page: PAGE (title, desc, h1, lede, small, secs) and the page's own E, W, P.
- [ ] Each built page at `gu/<slug>/`, read in a browser with the example inputs and a few of your own; a sentence
      left in English is a missing entry (`node tests/lang_gu.js` lists the ones it finds).

## Terms chosen (please confirm or change consistently across all files)

| English | Gujarati used | Note |
|---|---|---|
| tax | ટેક્સ | everyday word; કર / વેરો kept only in fixed names (મિલકત વેરો, વ્યવસાય વેરો) |
| income tax | ઇન્કમ ટેક્સ; આવકવેરા in Act/department names (આવકવેરા અધિનિયમ, આવકવેરા વિભાગ) | |
| regime (new/old) | વ્યવસ્થા (નવી / જૂની વ્યવસ્થા) | "રિજીમ" is also common in news; reviewer may prefer it |
| deduction / exemption | કપાત / મુક્તિ | standard deduction kept as સ્ટાન્ડર્ડ ડિડક્શન |
| rebate, cess, surcharge | રિબેટ, સેસ, સરચાર્જ | English in brackets the first time on a line |
| salary / basic pay / DA | પગાર / બેઝિક પગાર / મોંઘવારી ભથ્થું (DA) | |
| employer | એમ્પ્લોયર (નોકરીદાતા once) | |
| payslip | પગાર સ્લિપ | |
| capital gain, short/long-term | કેપિટલ ગેઇન / નફો; ટૂંકા ગાળાનો / લાંબા ગાળાનો | |
| advance tax, self-assessment tax | એડવાન્સ ટેક્સ, સેલ્ફ-એસેસમેન્ટ ટેક્સ | |
| health insurance / life cover | આરોગ્ય વીમો / જીવન વીમો | |
| home loan / principal | હોમ લોન / મુદ્દલ | |
| assessment year / financial year / tax year | આકારણી વર્ષ / નાણાકીય વર્ષ / ટેક્સ વર્ષ | |
| section | કલમ | numbers stay as in English |
| due date | છેલ્લી તારીખ | |
| presumptive | અંદાજિત (presumptive) | |
| Assessing Officer | આકારણી અધિકારી (Assessing Officer) | |
| books of account | હિસાબી ચોપડા | |
| page | પેજ | |
| buyer / seller (property TDS) | ખરીદનાર / વેચનાર | |
| stamp duty value | સ્ટેમ્પ ડ્યૂટી મૂલ્ય | |
| enter (a figure) | નાખો | |

Loanwords kept in Latin script: TDS, TCS, HRA, PF, EPF, PPF, NPS, ELSS, CTC, FD, RD, UPI, PAN, AIS, ITR-n, Form n,
GST, SIP, SWP, NAV, STT, VDA, LLP, ESOP, RSU, CAGR, XIRR, JSON, CSV, PDF, Excel, WhatsApp, TRACES, "Schedule VDA",
"Schedule 80GG". Quoted statute text ("every month or part of a month") is left in English on purpose.

## What to check

- [ ] Meaning: the Gujarati says what the English says, no more and no less. Hedged English stays hedged.
- [ ] Register: plain everyday Gujarati a salaried reader in Gujarat understands; not literary. Common English
      loanwords in Gujarati script are fine where people use them.
- [ ] Legal names exact: section numbers, form names, Act names and years as in English.
- [ ] Numbers: Latin digits with Indian grouping (₹12,00,000; ₹1.5 લાખ). Never Gujarati digits (૦–૯).
- [ ] Dates: "31 જુલાઈ 2027" (day, Gujarati month, year), as `gu_date()` writes them.
- [ ] Agreement with the word filled in for `$n` (e.g. "નવી વ્યવસ્થા", "$1 વ્યવસ્થા સસ્તી છે").
- [ ] Spellings consistent across files (ઑફલાઇન/ઑડિટ/ઑફર with ઑ; ફૉર્મ; કૉપિ).
- [ ] Every page says it is information, not advice, and that the English page prevails if the two differ.
- [ ] Places where the gender of the reader shows: "હું ઘર બદલીને ગયો/ગઈ" (kept both forms).

## After review

- [ ] Fixes made in the files above; `python3 build.py` (log line "i18n gu ...") and `node tests/lang_gu.js` pass.
- [ ] STATUS = "reviewed"; reviewer and date: ____________________

## round-64

- [ ] `calc/reinvestment_deadline_tracker.py` (page gu/reinvestment-deadline-tracker/): the reinvestment last dates for a long-term gain (sections 82, 85, 86): the form labels, the status words, the clawback warnings and the two "Before you rely on it" sections. Machine-assisted draft: check the terms for "Capital Gains Account Scheme" (kept close to English), "lock-in" and "deposit", and that section numbers (82, 85, 86, 54, 54EC, 54F) are as in English.
- [ ] `calc/business_limits_meter.py` (business-limits-meter): the business limits meter: PAGE, the form, the status of each limit, the notes and the four patterns (verdict, receipts line, share of receipts, share text).
- [ ] `calc/penalty_and_waiver_calculator.py` (gu/penalty-and-waiver-calculator/): દંડ (penalty), માફી (waiver), ઓછી આવક બતાવવી (under-reporting), ખોટી માહિતી (misreporting), આકારણી અધિકારી; કલમ નંબર અંગ્રેજી જેવા.
<!-- round-64 tax-demand-interest-calculator -->
- [ ] `calc/tax_demand_interest_calculator.py` (tax demand interest calculator, section 411, old 220): PAGE, E and P. Terms chosen here: notice of demand = “માંગણીની નોટિસ”; instalments, waiver and appeal = “હપ્તા, માફી અને અપીલ”. The month-counting words are copied from this package's TDS late interest page. Machine-drafted: check that the 30-day last date, the 1% a month interest, the instalment (411(5)), waiver (411(7)) and appeal (411(12)) sentences read naturally.
- [ ] `calc/appeal_deadline_and_fee_calculator.py` (appeal-deadline-and-fee-calculator: last date, fee and form for an
      income tax appeal, sections 358 and 362). Terms chosen: Commissioner (Appeals) = કમિશનર (અપીલ); Appellate Tribunal =
      અપીલ ટ્રિબ્યુનલ; rectification = સુધારાનો (rectification) આદેશ; waiver application (section 440) = માફીની અરજી (કલમ 440). Check that the legal names
      read naturally and that "notice of demand" and "grounds of appeal" in brackets are clear.
<!-- round-64 rent-arrears-calculator -->
- [ ] `calc/rent_arrears_calculator.py` (gu/rent-arrears-calculator/: rent arrears and unpaid rent recovered later, section 23, old 25A): PAGE, E and P. Terms chosen: arrears of rent = “બાકી ભાડું”; unrealised rent = “ડૂબેલું ભાડું”; income from house property = “મકાન મિલકતમાંથી આવક” (as on the rental income page). Machine-drafted: check that the 30% and 70% sentences read naturally.
<!-- round-64 business-asset-sale-calculator -->
- [ ] `calc/business_asset_sale_calculator.py` (gu/business-asset-sale-calculator/: depreciation and sale of a business asset, sections 33, 41(1)(c) and 74(2), (3)): PAGE, the form, the result, notes and patterns. Terms chosen: block of assets = મિલકતનો બ્લોક; depreciation = ઘસારો; written-down value = લેખિત મૂલ્ય (WDV); short-term capital gain = ટૂંકા ગાળાનો મૂડી નફો. Machine-drafted: check that the block, written-down value and short-term gain sentences read naturally and that section numbers are as in English.
<!-- round-64 tax-time-limits-checker -->
- [ ] `calc/tax_time_limits_checker.py` (gu/tax-time-limits-checker/: is a notice in time, sections 270(4), 270(9), 282 and 287(8)): PAGE, E and P. Terms chosen: Scrutiny notice (section 270(8)) = ચકાસણીની (scrutiny) નોટિસ (કલમ 270(8)); Notice to show cause (section 281) = કારણ દર્શાવો નોટિસ (કલમ 281); Notice about escaped income (section 280) = છૂટી ગયેલી આવકની નોટિસ (કલમ 280); Rectification = સુધારો (rectification). Machine-drafted: check that the time-limit sentences (nine months, three months, four years and three months, six years at ₹50 lakh) read naturally and that section numbers are as in English. Also adds the "What next" label "Is the notice in time?" to calc/appeal_deadline_and_fee_calculator.py.

- [ ] `calc/return_routes_2026_27.py` (return-routes-2026-27: 2026-27 due date, belated, revised and updated return windows, the
      section 428 fees and section 423 interest). Terms chosen: belated = મોડું; revised = સુધારેલું; updated return = અપડેટેડ રિટર્ન (ITR-U); condonation = વિલંબ માફી; late fee = લેટ ફી. Check that the route names and the fee
      sentences read naturally.
- [ ] `calc/property_buyer_checklist.py` (gu/property-buyer-checklist/: the property buyer tax checklist: TDS and its dates, the stamp duty value gap, the cash limit, the NRI seller). Terms: stamp duty value = સ્ટેમ્પ ડ્યૂટી મૂલ્ય (as in this package's property TDS page); seller = વેચનાર; non-resident = બિનનિવાસી (NRI); income from other sources = અન્ય સ્રોતોમાંથી આવક. Check that the cash-limit and gap sentences read naturally.
<!-- round-64 defective-return-checker -->
- [ ] `calc/defective_return_checker.py` (gu/defective-return-checker/: which of the four rule 166(1) conditions makes a return defective, how to fix it, the 15 days of section 263(7)(a)): PAGE, E and P. Terms chosen: defective return = ખામીયુક્ત રિટર્ન; updated return = અપડેટેડ રિટર્ન; invalid = અમાન્ય; Assessing Officer = આકારણી અધિકારી (as on the appeal page). Portal button names stay in English.
<!-- round-64 lock-in-break-tax-checker -->
- [ ] `calc/lock_in_break_tax_checker.py` (gu/lock-in-break-tax-checker/: a house sold, a policy stopped or a deposit broken too early, Schedule XV paragraphs 4 and 5, sections 82 and 86): PAGE, the form, the result, notes and patterns. Terms chosen: lock-in = “લૉક-ઇન”; added back = “ફરી ઉમેરાય”; safe date = “સલામત તારીખ”; deduction = કપાત; exemption = મુક્તિ; capital gains = મૂડી લાભ. Machine-drafted: check that the item names and the safe-date lines read naturally.
<!-- round-64 amt-calculator -->
- [ ] `calc/amt_calculator.py` (gu/amt-calculator/: alternate minimum tax, section 206(2), old 115JC): PAGE, the form, the result, notes and patterns. Terms chosen: alternate minimum tax = વૈકલ્પિક લઘુતમ કર (AMT); adjusted total income = સમાયોજિત કુલ આવક; regular tax = સામાન્ય કર; credit carried forward = આગળ લઈ જવાતી ક્રેડિટ. Machine-drafted: check that the adjusted total income, regular tax and credit sentences read naturally and that section and form numbers are as in English.

<!-- round-64 compliance-penalty-finder -->
- [ ] `calc/compliance_penalty_finder.py` (gu/compliance-penalty-finder/: fees and penalties for missed filings, sections 427 to 430, 439 to 471 as the Finance Act, 2026 changed them): PAGE, form, result, notes and patterns. Terms chosen: fee = “ફી”; penalty = “દંડ”; most it can be = “વધુમાં વધુ”. Machine-drafted: check that the fee/penalty distinction reads naturally, and that section numbers (427, 428(c), 454, 465(1)(d)) and old numbers (234E, 271B, 271FA) are as in English.

<!-- round-64 nri-share-fund-tax-calculator -->
- [ ] `calc/nri_share_fund_tax_calculator.py` (nri-share-fund-tax-calculator: NRI tax on Indian shares and mutual funds, sections 196, 197, 198 and 156, TDS refund or balance): PAGE, E and P. Terms chosen: non-resident = બિન-નિવાસી; resident = નિવાસી; basic exemption = મૂળ મુક્તિ મર્યાદા; rebate = રિબેટ; short-term / long-term gains = ટૂંકા ગાળાનો / લાંબા ગાળાનો નફો; listed = લિસ્ટેડ; surcharge = સરચાર્જ; cess = સેસ; refund = રિફંડ. Machine-drafted: check that the rule that the unused basic exemption and the rebate are for residents only reads clearly, and that the quoted words of the Act read naturally.
<!-- round-64 corporate-action-cost-calculator -->
- [ ] `calc/corporate_action_cost_calculator.py` (gu/corporate-action-cost-calculator/: the cost and holding date of each lot after a bonus issue, a rights issue or a demerger; sections 90(6), 73 and 2(101)): PAGE, E and P. Terms chosen: bonus issue = બોનસ ઇશ્યુ, rights issue = રાઇટ્સ ઇશ્યુ, demerger = ડીમર્જર, lot = લોટ, allotment = ફાળવણી (allotment), rights entitlement = રાઇટ્સનો હક, net book value = ચોખ્ખી બુક વેલ્યુ, net worth = નેટવર્થ, long-term = લાંબા ગાળાનો. Machine-assisted draft: a native reader should check that the verdict and copy lines read naturally.
<!-- round-64 reit-invit-distribution-calculator -->
- [ ] `calc/reit_invit_distribution_calculator.py` (gu/reit-invit-distribution-calculator/: a REIT or InvIT payout split into taxable and exempt parts, the specified sum of section 92(2)(k) and the new cost per unit, sections 223 and 72(4), Schedule V Sl. 3 to 5): PAGE, the form, the result, notes and patterns. Terms chosen: payout = પેઆઉટ; repayment of debt or capital = દેવું કે મૂડીની પરત ચુકવણી; specified sum = નિર્દિષ્ટ રકમ (specified sum); issue price = ઇશ્યૂ કિંમત; exempt = મુક્ત; cost = કિંમત. Machine-drafted: check that the repayment and specified-sum lines read naturally and that section numbers are as in English.
<!-- round-64 bonus-dividend-stripping-checker -->
- [ ] `calc/bonus_dividend_stripping_checker.py` (gu/bonus-dividend-stripping-checker/: is a loss on shares or units bought just before a record date ignored, section 175(8) to (10); the cost moved to bonus units): PAGE, the form, the result, notes and patterns. Terms chosen: record date = રેકોર્ડ તારીખ; loss ignored = અવગણાયેલી ખોટ; buying window = ખરીદીનો સમયગાળો; selling window = વેચાણનો સમયગાળો; exempt dividend or income = કરમુક્ત ડિવિડન્ડ કે આવક. Machine-drafted: check that the window and verdict lines read naturally with dates filled in.
<!-- round-64 bond-debenture-tax-calculator -->
- [ ] `calc/bond_debenture_tax_calculator.py` (gu/bond-debenture-tax-calculator/: a listed or unlisted bond or debenture, a market-linked debenture or a zero-coupon bond sold or redeemed; sections 2(101), 76 and 197, TDS under 393(1)): PAGE, the form, the result, notes and patterns. Terms chosen: listed = લિસ્ટેડ; unlisted = અનલિસ્ટેડ; market-linked debenture = માર્કેટ-લિંક્ડ ડિબેન્ચર; zero-coupon bond = ઝીરો-કૂપન બોન્ડ; short-term / long-term = ટૂંકા ગાળાનો / લાંબા ગાળાનો; capital gain = મૂડી લાભ; indexation = ઇન્ડેક્સેશન. Machine-drafted: check that the type names and the loss and TDS notes read naturally.
