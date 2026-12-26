# Malayalam: native-speaker review checklist

STATUS in `__init__.py` is `"draft"`: the Malayalam was written with machine help (from the English keys, with the
Hindi package as the model) and has not been read by a Malayalam-speaking reviewer. Set it to `"reviewed"` (with the
date and reviewer below) only once every box is ticked.

## What to read

- [ ] `ui.py` (E): labels, buttons, hints and the result sentences of the first six calculators, the site menu and footer.
- [ ] `runtime.py` (P): the templates (the Malayalam side) of each pattern. `$1`, `$2`.. are numbers, dates or words
      the calculator fills in; check the sentence reads well with each in place (try one of the example inputs).
- [ ] `words.py` (W): "new"/"old", months, states and other fragments that are put inside sentences.
- [ ] `calc/<slug>.py`, one per page (20, the property purchase TDS calculator included): PAGE (title, desc, h1, lede, small, secs) and the page's own E, W, P.
- [ ] `__init__.py`: CHROME (the words around every calculator page) and the filing-season strip in `add_season()`.
- [ ] Each built page at `ml/<slug>/`, read in a browser with the example inputs and a few of your own; a sentence
      left in English is a missing entry (`node tests/lang_ml.js` and `node tests/i18n_parity.js --lang ml` list the
      ones they find).
- [ ] The text "Copy result", WhatsApp and Print send (ui.py A4 block, the end of runtime.py and of
      calc/tax_year_converter.py P).

## What to check

- [ ] Meaning: the Malayalam says what the English says, no more and no less. Hedged English ("usually", "may") stays
      hedged (…ആകാം, …ചെയ്തേക്കാം).
- [ ] Register: plain, everyday Malayalam as newspapers and bank letters write it, not literary or heavily Sanskritised.
      English loanwords are kept where Malayalam readers use them (see the list below); check none sounds odd.
- [ ] Legal names stay exact: section numbers (80C, 80CCD(1B), 234C, സെക്ഷൻ 393), form names (ITR-2, Form 16,
      Form 26AS, Form 121), Act names and years are as in English.
- [ ] Numbers: Latin digits with Indian grouping (₹12,00,000; ₹1.5 ലക്ഷം). Never Malayalam digits.
- [ ] Dates: "31 ജൂലൈ 2027" (day, Malayalam month, year), as `ml_date()` writes them. Check whether "2027 ജൂലൈ 31"
      would read better; if so it has to change in every template, not one by one.
- [ ] Suffixes on filled-in pieces. Malayalam joins case endings to words; a template cannot inflect `$1`, so the
      templates either put a postposition after it as a separate word (`$1 വരെ`, `$1 മുതൽ`), use a hyphen after a
      number or date (`$1-ൽ`, `$1-നകം`, `$1-ന്റെ`), or add a noun (a state is written "`$1` സംസ്ഥാനത്തെ സ്ലാബ്").
      Read the result sentences with real values and fix any that read badly.
- [ ] "$1 രീതി" with $1 = പുതിയ / പഴയ (W "new"/"old") reads naturally in every sentence.
- [ ] Every page still says it is information, not advice, and that the English page prevails if the two differ.
- [ ] Spelling is consistent (chillu letters ൻ ർ ൽ ൾ ൺ in atomic form, one spelling of each loanword).

## Terms chosen (check these first)

| English | Malayalam used |
|---|---|
| tax regime (new / old) | പുതിയ / പഴയ നികുതി രീതി; short "പുതിയ രീതി" (alternatives: സമ്പ്രദായം, റെജീം) |
| deduction / exemption / rebate | കിഴിവ് / ഇളവ് / റിബേറ്റ് (rebate) |
| standard deduction | സ്റ്റാൻഡേർഡ് ഡിഡക്ഷൻ (loanword, as in Malayalam news) |
| taxable income | നികുതി ബാധകമായ വരുമാനം |
| tax-free | നികുതിയില്ലാത്ത |
| advance tax / self-assessment tax | മുൻകൂർ നികുതി / സ്വയം നിർണയ നികുതി |
| cess / surcharge | സെസ് / സർചാർജ് |
| capital gains, short-term / long-term | മൂലധന നേട്ടം, ഹ്രസ്വകാല / ദീർഘകാല |
| basic pay, DA | അടിസ്ഥാന ശമ്പളം, ക്ഷാമബത്ത (DA) |
| employer | തൊഴിലുടമ |
| home loan, principal | ഭവന വായ്പ, മുതൽ |
| house property | വീട്ടുവസ്തു |
| set off / carry forward | തട്ടിക്കിഴിക്കുക / മുന്നോട്ട് കൊണ്ടുപോകുക |
| presumptive (44AD/44ADA/44AE) | അനുമാനിത (presumptive) |
| resident / non-resident | റസിഡന്റ് / നോൺ-റസിഡന്റ് |
| turnover / receipts | വിറ്റുവരവ് / വരവ് |
| dividend | ലാഭവിഹിതം (dividend) |
| instalment | ഗഡു |
| stamp duty value | സ്റ്റാമ്പ് ഡ്യൂട്ടി മൂല്യം (`_SDV` in calc/property_purchase_tds_calculator.py) |
| buyer / seller | വാങ്ങുന്നയാൾ / വിൽക്കുന്നയാൾ |
| Optional | ഐച്ഛികം (short, so the summaries fit at 390px) |
| Section | സെക്ഷൻ (not "വകുപ്പ്", to match how forms and notices are discussed) |

## Loanwords kept in Latin or transliterated

Kept in Latin script: TDS, TCS, HRA, PF, EPF, NPS, PPF, ELSS, CTC, PAN, UPI, FD, RD, AIS, GST, LLP, HUF, SIP, NAV,
STT, VDA, ITR-x, Form nnn, CSV, PDF, Excel, WhatsApp, TaxBachat, and the Act names in brackets.
Transliterated: റീഫണ്ട്, റിട്ടേൺ, ഫയൽ ചെയ്യുക, പെൻഷൻ, ഗ്രാറ്റുവിറ്റി, ക്രിപ്റ്റോ, ബ്രോക്കറേജ്, സ്റ്റാമ്പ് ഡ്യൂട്ടി, പേറോൾ,
സ്റ്റേറ്റ്മെന്റ്, ഓഡിറ്റ്, ഫേം, ബുക്ക് പ്രോഫിറ്റ്, വേരിയബിൾ പേ, അലവൻസ്, ശമ്പള സ്ലിപ്പ്.

## Known soft spots

- Short month names for the share-sale date pickers (ജനു, ഫെബ്രു, മാർ, …) in `calc/share_capital_gains_calculator.py`.
- Ordinal parts ("5-ൽ 2-ാം ഭാഗം") in the home-loan and rental pages.
- `W` " and surcharge" is ", സർചാർജ് (surcharge)" so "4% സെസ്$3 ഉൾപ്പെടെ" reads as a list.
- Tax-year converter: "Tax year 2026-27 (1 April 2026 to 31 March 2027)" is written "2026-27 (1 ഏപ്രിൽ 2026 – 31 മാർച്ച്
  2027)" (no "നികുതി വർഷം" before it, dash for "to") because the value cell does not wrap (site.css `.tdl dd`) and the
  full Malayalam overflowed a 390px phone. A shorter wording that keeps "tax year" is welcome.
- Names of other states and union territories in `words.py`.

## After review

- [ ] Fixes made in the files above; `python3 build.py` (with ml enabled) and `node tests/lang_ml.js` pass.
- [ ] STATUS = "reviewed"; reviewer and date: ____________________

## round-64

- [ ] `calc/reinvestment_deadline_tracker.py` (page ml/reinvestment-deadline-tracker/): the reinvestment last dates for a long-term gain (sections 82, 85, 86): the form labels, the status words, the clawback warnings and the two "Before you rely on it" sections. Machine-assisted draft: check the terms for "Capital Gains Account Scheme" (kept close to English), "lock-in" and "deposit", and that section numbers (82, 85, 86, 54, 54EC, 54F) are as in English.
- [ ] `calc/business_limits_meter.py` (business-limits-meter): the business limits meter: PAGE, the form, the status of each limit, the notes and the four patterns (verdict, receipts line, share of receipts, share text).
- [ ] `calc/penalty_and_waiver_calculator.py` (ml/penalty-and-waiver-calculator/): പിഴ (penalty), ഇളവ് (waiver), കുറച്ച് കാണിക്കൽ (under-reporting), തെറ്റായ വിവരം (misreporting), അസസ്സിങ് ഓഫീസർ; സെക്ഷൻ നമ്പറുകൾ ഇംഗ്ലീഷിലെ പോലെ.
<!-- round-64 tax-demand-interest-calculator -->
- [ ] `calc/tax_demand_interest_calculator.py` (tax demand interest calculator, section 411, old 220): PAGE, E and P. Terms chosen here: notice of demand = “ഡിമാൻഡ് നോട്ടീസ്”; instalments, waiver and appeal = “തവണകൾ, ഇളവ്, അപ്പീൽ”. The month-counting words are copied from this package's TDS late interest page. Machine-drafted: check that the 30-day last date, the 1% a month interest, the instalment (411(5)), waiver (411(7)) and appeal (411(12)) sentences read naturally.
- [ ] `calc/appeal_deadline_and_fee_calculator.py` (appeal-deadline-and-fee-calculator: last date, fee and form for an
      income tax appeal, sections 358 and 362). Terms chosen: Commissioner (Appeals) = കമ്മീഷണർ (അപ്പീൽസ്); Appellate Tribunal =
      അപ്പലേറ്റ് ട്രൈബ്യൂണൽ; rectification = തിരുത്തൽ (rectification) ഉത്തരവ്; waiver application (section 440) = ഇളവ് അപേക്ഷ (വകുപ്പ് 440). Check that the legal names
      read naturally and that "notice of demand" and "grounds of appeal" in brackets are clear.
<!-- round-64 rent-arrears-calculator -->
- [ ] `calc/rent_arrears_calculator.py` (ml/rent-arrears-calculator/: rent arrears and unpaid rent recovered later, section 23, old 25A): PAGE, E and P. Terms chosen: arrears of rent = “വാടക കുടിശ്ശിക”; unrealised rent = “കിട്ടാതിരുന്ന വാടക”; income from house property = “വീട്ടുവസ്തുവിൽ നിന്നുള്ള വരുമാനം” (as on the rental income page). Machine-drafted: check that the 30% and 70% sentences read naturally.
<!-- round-64 business-asset-sale-calculator -->
- [ ] `calc/business_asset_sale_calculator.py` (ml/business-asset-sale-calculator/: depreciation and sale of a business asset, sections 33, 41(1)(c) and 74(2), (3)): PAGE, the form, the result, notes and patterns. Terms chosen: block of assets = ആസ്തികളുടെ ബ്ലോക്ക്; depreciation = തേയ്മാനം; written-down value = എഴുതിയ മൂല്യം (WDV); short-term capital gain = ഹ്രസ്വകാല മൂലധന നേട്ടം. Machine-drafted: check that the block, written-down value and short-term gain sentences read naturally and that section numbers are as in English.
<!-- round-64 tax-time-limits-checker -->
- [ ] `calc/tax_time_limits_checker.py` (ml/tax-time-limits-checker/: is a notice in time, sections 270(4), 270(9), 282 and 287(8)): PAGE, E and P. Terms chosen: Scrutiny notice (section 270(8)) = സൂക്ഷ്മപരിശോധന (scrutiny) നോട്ടീസ് (വകുപ്പ് 270(8)); Notice to show cause (section 281) = കാരണം കാണിക്കൽ നോട്ടീസ് (വകുപ്പ് 281); Notice about escaped income (section 280) = വിട്ടുപോയ വരുമാനത്തിന്റെ നോട്ടീസ് (വകുപ്പ് 280); Rectification = തിരുത്തൽ (rectification). Machine-drafted: check that the time-limit sentences (nine months, three months, four years and three months, six years at ₹50 lakh) read naturally and that section numbers are as in English. Also adds the "What next" label "Is the notice in time?" to calc/appeal_deadline_and_fee_calculator.py.

- [ ] `calc/return_routes_2026_27.py` (return-routes-2026-27: 2026-27 due date, belated, revised and updated return windows, the
      section 428 fees and section 423 interest). Terms chosen: belated = വൈകിയ; revised = പുതുക്കിയ; updated return = അപ്ഡേറ്റഡ് റിട്ടേൺ (ITR-U); condonation = കാലതാമസ ഇളവ്; late fee = വൈകിയ ഫീസ്. Check that the route names and the fee
      sentences read naturally.
- [ ] `calc/property_buyer_checklist.py` (ml/property-buyer-checklist/: the property buyer tax checklist: TDS and its dates, the stamp duty value gap, the cash limit, the NRI seller). Terms: stamp duty value = സ്റ്റാമ്പ് ഡ്യൂട്ടി മൂല്യം (as in this package's property TDS page); seller = വിൽപ്പനക്കാരൻ; non-resident = പ്രവാസി (NRI); income from other sources = മറ്റ് സ്രോതസ്സുകളിൽ നിന്നുള്ള വരുമാനം. Check that the cash-limit and gap sentences read naturally.
<!-- round-64 defective-return-checker -->
- [ ] `calc/defective_return_checker.py` (ml/defective-return-checker/: which of the four rule 166(1) conditions makes a return defective, how to fix it, the 15 days of section 263(7)(a)): PAGE, E and P. Terms chosen: defective return = പിഴവുള്ള റിട്ടേൺ; updated return = അപ്ഡേറ്റഡ് റിട്ടേൺ; invalid = അസാധു; Assessing Officer = അസസ്സിങ് ഓഫീസർ (as on the appeal page). Portal button names stay in English.
<!-- round-64 lock-in-break-tax-checker -->
- [ ] `calc/lock_in_break_tax_checker.py` (ml/lock-in-break-tax-checker/: a house sold, a policy stopped or a deposit broken too early, Schedule XV paragraphs 4 and 5, sections 82 and 86): PAGE, the form, the result, notes and patterns. Terms chosen: lock-in = “ലോക്ക്-ഇൻ”; added back = “വീണ്ടും ചേർക്കും”; safe date = “സുരക്ഷിത തീയതി”; deduction = കിഴിവ്; exemption = ഇളവ്; capital gains = മൂലധന നേട്ടം. Machine-drafted: check that the item names and the safe-date lines read naturally.
<!-- round-64 amt-calculator -->
- [ ] `calc/amt_calculator.py` (ml/amt-calculator/: alternate minimum tax, section 206(2), old 115JC): PAGE, the form, the result, notes and patterns. Terms chosen: alternate minimum tax = ബദൽ മിനിമം നികുതി (AMT); adjusted total income = ക്രമീകരിച്ച മൊത്ത വരുമാനം; regular tax = സാധാരണ നികുതി; credit carried forward = മുന്നോട്ട് കൊണ്ടുപോകുന്ന ക്രെഡിറ്റ്. Machine-drafted: check that the adjusted total income, regular tax and credit sentences read naturally and that section and form numbers are as in English.

<!-- round-64 compliance-penalty-finder -->
- [ ] `calc/compliance_penalty_finder.py` (ml/compliance-penalty-finder/: fees and penalties for missed filings, sections 427 to 430, 439 to 471 as the Finance Act, 2026 changed them): PAGE, form, result, notes and patterns. Terms chosen: fee = “ഫീസ്”; penalty = “പിഴ”; most it can be = “പരമാവധി”. Machine-drafted: check that the fee/penalty distinction reads naturally, and that section numbers (427, 428(c), 454, 465(1)(d)) and old numbers (234E, 271B, 271FA) are as in English.

<!-- round-64 nri-share-fund-tax-calculator -->
- [ ] `calc/nri_share_fund_tax_calculator.py` (nri-share-fund-tax-calculator: NRI tax on Indian shares and mutual funds, sections 196, 197, 198 and 156, TDS refund or balance): PAGE, E and P. Terms chosen: non-resident = പ്രവാസി (non-resident); resident = താമസക്കാരൻ (resident); basic exemption = അടിസ്ഥാന ഇളവ് പരിധി; rebate = റിബേറ്റ്; short-term / long-term gains = ഹ്രസ്വകാല / ദീർഘകാല നേട്ടം; listed = ലിസ്റ്റഡ്; surcharge = സർചാർജ്; cess = സെസ്; refund = റീഫണ്ട്. Machine-drafted: check that the rule that the unused basic exemption and the rebate are for residents only reads clearly, and that the quoted words of the Act read naturally.
<!-- round-64 corporate-action-cost-calculator -->
- [ ] `calc/corporate_action_cost_calculator.py` (ml/corporate-action-cost-calculator/: the cost and holding date of each lot after a bonus issue, a rights issue or a demerger; sections 90(6), 73 and 2(101)): PAGE, E and P. Terms chosen: bonus issue = ബോണസ് ഇഷ്യൂ, rights issue = റൈറ്റ്സ് ഇഷ്യൂ, demerger = ഡീമെർജർ, lot = ലോട്ട്, allotment = അലോട്ട്മെന്റ് (allotment), rights entitlement = റൈറ്റ്സ് അവകാശം, net book value = അറ്റ ബുക്ക് മൂല്യം, net worth = നെറ്റ് വർത്ത്, long-term = ദീർഘകാലം. Machine-assisted draft: a native reader should check that the verdict and copy lines read naturally.
<!-- round-64 reit-invit-distribution-calculator -->
- [ ] `calc/reit_invit_distribution_calculator.py` (ml/reit-invit-distribution-calculator/: a REIT or InvIT payout split into taxable and exempt parts, the specified sum of section 92(2)(k) and the new cost per unit, sections 223 and 72(4), Schedule V Sl. 3 to 5): PAGE, the form, the result, notes and patterns. Terms chosen: payout = പേഔട്ട്; repayment of debt or capital = കടത്തിന്റെയോ മൂലധനത്തിന്റെയോ തിരിച്ചടവ്; specified sum = നിശ്ചിത തുക (specified sum); issue price = ഇഷ്യൂ വില; exempt = ഇളവുള്ളത്; dividend = ലാഭവിഹിതം (dividend). Machine-drafted: check that the repayment and specified-sum lines read naturally and that section numbers are as in English.
<!-- round-64 bonus-dividend-stripping-checker -->
- [ ] `calc/bonus_dividend_stripping_checker.py` (ml/bonus-dividend-stripping-checker/: is a loss on shares or units bought just before a record date ignored, section 175(8) to (10); the cost moved to bonus units): PAGE, the form, the result, notes and patterns. Terms chosen: record date = റെക്കോർഡ് തീയതി; loss ignored = കണക്കിൽ വരാത്ത നഷ്ടം; buying window = വാങ്ങൽ കാലയളവ്; selling window = വിൽപ്പന കാലയളവ്; exempt dividend or income = നികുതിയില്ലാത്ത ലാഭവിഹിതം അല്ലെങ്കിൽ വരുമാനം. Machine-drafted: check that the window and verdict lines read naturally with dates filled in.
<!-- round-64 bond-debenture-tax-calculator -->
- [ ] `calc/bond_debenture_tax_calculator.py` (ml/bond-debenture-tax-calculator/: a listed or unlisted bond or debenture, a market-linked debenture or a zero-coupon bond sold or redeemed; sections 2(101), 76 and 197, TDS under 393(1)): PAGE, the form, the result, notes and patterns. Terms chosen: listed = ലിസ്റ്റഡ്; unlisted = ലിസ്റ്റ് ചെയ്യാത്ത; market-linked debenture = മാർക്കറ്റ്-ലിങ്ക്ഡ് ഡിബഞ്ചർ; zero-coupon bond = സീറോ-കൂപ്പൺ ബോണ്ട്; short-term / long-term = ഹ്രസ്വകാലം / ദീർഘകാലം; capital gain = മൂലധന നേട്ടം; indexation = ഇൻഡക്സേഷൻ. Machine-drafted: check that the type names and the loss and TDS notes read naturally.
