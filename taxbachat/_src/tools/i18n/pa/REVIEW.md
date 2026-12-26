# Punjabi (pa, Gurmukhi): native-speaker review checklist

STATUS in `__init__.py` is `"draft"`: the Punjabi was written with machine help (translated from the Hindi package,
whose English keys and regexes it shares) and has not been read by a Punjabi-speaking reviewer. Set it to
`"reviewed"` (with the date and reviewer below) only once every box is ticked.

## What to read

- [ ] `ui.py` (E): labels, buttons, hints and the result sentences of the first six calculators, the site menu and
      footer, the copy/WhatsApp texts and the shared scripts' labels ("See result", "Skip to calculator", ...).
- [ ] `runtime.py` (P): the templates (the Punjabi side) of each pattern. `$1`, `$2`.. are numbers, dates or words the
      calculator fills in; check the sentence reads well with each in place (try one of the example inputs).
- [ ] `words.py` (W): "new"/"old", months, states and other fragments that are put inside sentences.
- [ ] `calc/<slug>.py`, one per page (20 pages): PAGE (title, desc, h1, lede, small, secs) and the page's own E, W, P.
      Several PAGE texts are f-strings cut into pieces around numbers; read each sentence as a whole on the built page.
- [ ] Each built page at `pa/<slug>/`, read in a browser with the example inputs and a few of your own; a sentence
      left in English is a missing entry (tests/lang_pa.js lists the ones it finds).

## Terms chosen (please confirm or replace)

| English | Punjabi used | Notes |
|---|---|---|
| tax | ਟੈਕਸ | everyday word; ਕਰ is more formal |
| income tax | ਇਨਕਮ ਟੈਕਸ | (ਆਮਦਨ ਕਰ also common in print) |
| tax year | ਟੈਕਸ ਸਾਲ | |
| regime | ਪ੍ਰਣਾਲੀ (fem.) | "ਨਵੀਂ / ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ"; W "new"/"old" are feminine to agree |
| income / taxable income | ਆਮਦਨ / ਟੈਕਸਯੋਗ ਆਮਦਨ | |
| salary / basic | ਤਨਖਾਹ / ਮੂਲ ਤਨਖਾਹ | ਤਨਖ਼ਾਹ with nukta is also seen; pick one spelling |
| deduction / standard deduction | ਕਟੌਤੀ / ਮਿਆਰੀ ਕਟੌਤੀ | |
| rebate, exemption | ਛੋਟ (rebate) | English kept in brackets |
| advance tax | ਅਗਾਊਂ ਟੈਕਸ | |
| self-assessment tax | ਸਵੈ-ਮੁਲਾਂਕਣ ਟੈਕਸ | |
| assessment year | ਮੁਲਾਂਕਣ ਸਾਲ | |
| surcharge / cess | ਸਰਚਾਰਜ / ਸੈੱਸ | loanwords, English in brackets |
| employer | ਰੁਜ਼ਗਾਰਦਾਤਾ | ਮਾਲਕ is more colloquial but ambiguous (owner) |
| interest / principal | ਵਿਆਜ / ਮੂਲ ਰਕਮ | |
| home loan | ਹੋਮ ਲੋਨ | ਘਰ ਦਾ ਕਰਜ਼ਾ is an option |
| loan | ਕਰਜ਼ਾ | |
| capital gains | ਪੂੰਜੀ ਲਾਭ | |
| short / long term | ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ / ਲੰਮੇ ਸਮੇਂ ਦਾ | |
| limit | ਹੱਦ | |
| non-resident | ਗ਼ੈਰ-ਨਿਵਾਸੀ | |
| professional tax | ਪੇਸ਼ੇਵਰ ਟੈਕਸ | |
| variable pay | ਪਰਿਵਰਤਨਸ਼ੀਲ ਤਨਖਾਹ | maybe too formal |
| payslip | ਤਨਖਾਹ ਪਰਚੀ (payslip) | |
| partner (firm) | ਭਾਈਵਾਲ | |
| seller / buyer | ਵੇਚਣ ਵਾਲਾ / ਖ਼ਰੀਦਦਾਰ | |
| withdrawal (SWP) | ਕਢਵਾਈ | |
| presumptive | ਅਨੁਮਾਨਿਤ (presumptive) | |
| lakh / crore / thousand | ਲੱਖ / ਕਰੋੜ / ਹਜ਼ਾਰ | figures stay Latin digits |

Loanwords kept as written in Punjabi script: ਕੈਲਕੁਲੇਟਰ, ਰਿਟਰਨ, ਰਿਫੰਡ, ਸਲੈਬ, ਪੋਰਟਲ, ਬ੍ਰਾਊਜ਼ਰ, ਡਿਵਾਈਸ, ਪ੍ਰੀਮੀਅਮ, ਲੌਕ-ਇਨ,
ਬੋਨਸ, ਐਕਸਚੇਂਜ, ਸਟੇਟਮੈਂਟ, ਸਰਟੀਫ਼ਿਕੇਟ, ਆਡਿਟ, ਟਰਨਓਵਰ, ਪੇਰੋਲ. Codes and names stay in Latin script: TDS, HRA, PAN, ITR-2,
Form 16, section numbers, TaxBachat, WhatsApp.

## What to check

- [ ] Meaning: the Punjabi says what the English says, no more and no less. Hedged English ("usually", "may") stays hedged.
- [ ] Register: plain, everyday Punjabi a salaried reader in Punjab understands; not Hindi in Gurmukhi letters. The
      text was translated from the Hindi, so watch for Hindi constructions and words (e.g. ਯਾਨੀ, ਤਹਿਤ, ਬਨਾਮ) that
      read stiff in Punjabi.
- [ ] Legal names stay exact: section numbers (80C, 80CCD(1B), 234C, ਧਾਰਾ 393), form names (ITR-2, Form 16, Form 26AS),
      Act names and years are as in English.
- [ ] Numbers: Latin digits with Indian grouping (₹12,00,000; ₹1.5 ਲੱਖ). Never Gurmukhi digits (੦-੯).
- [ ] Dates: "31 ਜੁਲਾਈ 2027" (day, Punjabi month, year), as `pa_date()` writes them.
- [ ] Gender and number agree with the word filled in for `$n` (e.g. "ਨਵੀਂ ਪ੍ਰਣਾਲੀ" / "ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ"; "$1 ਦਾ/ਦੀ").
- [ ] Spelling is consistent: nukta use (ਫ਼, ਖ਼, ਜ਼, ਗ਼), ਤਨਖਾਹ, ਜਮ੍ਹਾਂ, 'ਤੇ (apostrophe form of ਉੱਤੇ).
- [ ] Punctuation: the danda । ends sentences (U+0964, shared with Devanagari); check it is wanted everywhere.
- [ ] Every page still says it is information, not advice (ਇਹ ਜਾਣਕਾਰੀ ਹੈ, ਸਲਾਹ ਨਹੀਂ), and that the English page prevails.

## After review

- [ ] Fixes made in the files above; `python3 build.py` and `node tests/lang_pa.js` pass.
- [ ] STATUS = "reviewed"; reviewer and date: ____________________

## round-64

- [ ] `calc/reinvestment_deadline_tracker.py` (page pa/reinvestment-deadline-tracker/): the reinvestment last dates for a long-term gain (sections 82, 85, 86): the form labels, the status words, the clawback warnings and the two "Before you rely on it" sections. Machine-assisted draft: check the terms for "Capital Gains Account Scheme" (kept close to English), "lock-in" and "deposit", and that section numbers (82, 85, 86, 54, 54EC, 54F) are as in English.
- [ ] `calc/business_limits_meter.py` (business-limits-meter): the business limits meter: PAGE, the form, the status of each limit, the notes and the four patterns (verdict, receipts line, share of receipts, share text).
- [ ] `calc/penalty_and_waiver_calculator.py` (pa/penalty-and-waiver-calculator/): ਜੁਰਮਾਨਾ (penalty), ਮੁਆਫ਼ੀ (waiver), ਘੱਟ ਆਮਦਨ ਦਿਖਾਉਣਾ (under-reporting), ਗ਼ਲਤ ਜਾਣਕਾਰੀ (misreporting), ਅਸੈੱਸਿੰਗ ਅਫ਼ਸਰ; ਧਾਰਾ ਨੰਬਰ ਅੰਗਰੇਜ਼ੀ ਵਾਂਗ।
<!-- round-64 tax-demand-interest-calculator -->
- [ ] `calc/tax_demand_interest_calculator.py` (tax demand interest calculator, section 411, old 220): PAGE, E and P. Terms chosen here: notice of demand = “ਡਿਮਾਂਡ ਨੋਟਿਸ”; instalments, waiver and appeal = “ਕਿਸ਼ਤਾਂ, ਮੁਆਫ਼ੀ ਅਤੇ ਅਪੀਲ”. The month-counting words are copied from this package's TDS late interest page. Machine-drafted: check that the 30-day last date, the 1% a month interest, the instalment (411(5)), waiver (411(7)) and appeal (411(12)) sentences read naturally.
- [ ] `calc/appeal_deadline_and_fee_calculator.py` (appeal-deadline-and-fee-calculator: last date, fee and form for an
      income tax appeal, sections 358 and 362). Terms chosen: Commissioner (Appeals) = ਕਮਿਸ਼ਨਰ (ਅਪੀਲ); Appellate Tribunal =
      ਅਪੀਲੀ ਟ੍ਰਿਬਿਊਨਲ; rectification = ਸੋਧ (rectification) ਦਾ ਹੁਕਮ; waiver application (section 440) = ਮੁਆਫ਼ੀ ਦੀ ਅਰਜ਼ੀ (ਧਾਰਾ 440). Check that the legal names
      read naturally and that "notice of demand" and "grounds of appeal" in brackets are clear.
<!-- round-64 rent-arrears-calculator -->
- [ ] `calc/rent_arrears_calculator.py` (pa/rent-arrears-calculator/: rent arrears and unpaid rent recovered later, section 23, old 25A): PAGE, E and P. Terms chosen: arrears of rent = “ਬਕਾਇਆ ਕਿਰਾਇਆ”; unrealised rent = “ਡੁੱਬਿਆ ਕਿਰਾਇਆ”; income from house property = “ਘਰੇਲੂ ਜਾਇਦਾਦ ਤੋਂ ਆਮਦਨ” (as on the rental income page). Machine-drafted: check that the 30% and 70% sentences read naturally.
<!-- round-64 business-asset-sale-calculator -->
- [ ] `calc/business_asset_sale_calculator.py` (pa/business-asset-sale-calculator/: depreciation and sale of a business asset, sections 33, 41(1)(c) and 74(2), (3)): PAGE, the form, the result, notes and patterns. Terms chosen: block of assets = ਸੰਪਤੀਆਂ ਦਾ ਬਲਾਕ; depreciation = ਘਸਾਈ; written-down value = ਲਿਖਤੀ ਮੁੱਲ (WDV); short-term capital gain = ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਪੂੰਜੀ ਲਾਭ. Machine-drafted: check that the block, written-down value and short-term gain sentences read naturally and that section numbers are as in English.
<!-- round-64 tax-time-limits-checker -->
- [ ] `calc/tax_time_limits_checker.py` (pa/tax-time-limits-checker/: is a notice in time, sections 270(4), 270(9), 282 and 287(8)): PAGE, E and P. Terms chosen: Scrutiny notice (section 270(8)) = ਪੜਤਾਲ (scrutiny) ਦਾ ਨੋਟਿਸ (ਧਾਰਾ 270(8)); Notice to show cause (section 281) = ਕਾਰਨ ਦੱਸੋ ਨੋਟਿਸ (ਧਾਰਾ 281); Notice about escaped income (section 280) = ਛੁੱਟੀ ਆਮਦਨ ਦਾ ਨੋਟਿਸ (ਧਾਰਾ 280); Rectification = ਸੋਧ (rectification). Machine-drafted: check that the time-limit sentences (nine months, three months, four years and three months, six years at ₹50 lakh) read naturally and that section numbers are as in English. Also adds the "What next" label "Is the notice in time?" to calc/appeal_deadline_and_fee_calculator.py.

- [ ] `calc/return_routes_2026_27.py` (return-routes-2026-27: 2026-27 due date, belated, revised and updated return windows, the
      section 428 fees and section 423 interest). Terms chosen: belated = ਦੇਰ ਵਾਲੀ; revised = ਸੋਧੀ; updated return = ਅੱਪਡੇਟ ਰਿਟਰਨ (ITR-U); condonation = ਦੇਰੀ ਦੀ ਮੁਆਫ਼ੀ; late fee = ਲੇਟ ਫ਼ੀਸ. Check that the route names and the fee
      sentences read naturally.
- [ ] `calc/property_buyer_checklist.py` (pa/property-buyer-checklist/: the property buyer tax checklist: TDS and its dates, the stamp duty value gap, the cash limit, the NRI seller). Terms: stamp duty value = ਸਟੈਂਪ ਡਿਊਟੀ ਮੁੱਲ (as in this package's property TDS page); seller = ਵੇਚਣ ਵਾਲਾ; non-resident = ਗ਼ੈਰ-ਨਿਵਾਸੀ (NRI); income from other sources = ਹੋਰ ਸਰੋਤਾਂ ਤੋਂ ਆਮਦਨ. Check that the cash-limit and gap sentences read naturally.
<!-- round-64 defective-return-checker -->
- [ ] `calc/defective_return_checker.py` (pa/defective-return-checker/: which of the four rule 166(1) conditions makes a return defective, how to fix it, the 15 days of section 263(7)(a)): PAGE, E and P. Terms chosen: defective return = ਨੁਕਸਦਾਰ ਰਿਟਰਨ; updated return = ਅੱਪਡੇਟਡ ਰਿਟਰਨ; invalid = ਅਵੈਧ; Assessing Officer = ਅਸੈੱਸਿੰਗ ਅਫ਼ਸਰ (as on the appeal page). Portal button names stay in English.
<!-- round-64 lock-in-break-tax-checker -->
- [ ] `calc/lock_in_break_tax_checker.py` (pa/lock-in-break-tax-checker/: a house sold, a policy stopped or a deposit broken too early, Schedule XV paragraphs 4 and 5, sections 82 and 86): PAGE, the form, the result, notes and patterns. Terms chosen: lock-in = “ਲੌਕ-ਇਨ”; added back = “ਮੁੜ ਜੁੜਦੀ”; safe date = “ਸੁਰੱਖਿਅਤ ਤਾਰੀਖ”; deduction = ਕਟੌਤੀ; exemption = ਛੋਟ; capital gains = ਪੂੰਜੀ ਲਾਭ. Machine-drafted: check that the item names and the safe-date lines read naturally.
<!-- round-64 amt-calculator -->
- [ ] `calc/amt_calculator.py` (pa/amt-calculator/: alternate minimum tax, section 206(2), old 115JC): PAGE, the form, the result, notes and patterns. Terms chosen: alternate minimum tax = ਵਿਕਲਪਿਕ ਘੱਟੋ-ਘੱਟ ਟੈਕਸ (AMT); adjusted total income = ਸਮਾਯੋਜਿਤ ਕੁੱਲ ਆਮਦਨ; regular tax = ਆਮ ਟੈਕਸ; credit carried forward = ਅੱਗੇ ਲਿਜਾਇਆ ਕ੍ਰੈਡਿਟ. Machine-drafted: check that the adjusted total income, regular tax and credit sentences read naturally and that section and form numbers are as in English.

<!-- round-64 compliance-penalty-finder -->
- [ ] `calc/compliance_penalty_finder.py` (pa/compliance-penalty-finder/: fees and penalties for missed filings, sections 427 to 430, 439 to 471 as the Finance Act, 2026 changed them): PAGE, form, result, notes and patterns. Terms chosen: fee = “ਫ਼ੀਸ”; penalty = “ਜੁਰਮਾਨਾ”; most it can be = “ਵੱਧ ਤੋਂ ਵੱਧ”. Machine-drafted: check that the fee/penalty distinction reads naturally, and that section numbers (427, 428(c), 454, 465(1)(d)) and old numbers (234E, 271B, 271FA) are as in English.

<!-- round-64 nri-share-fund-tax-calculator -->
- [ ] `calc/nri_share_fund_tax_calculator.py` (nri-share-fund-tax-calculator: NRI tax on Indian shares and mutual funds, sections 196, 197, 198 and 156, TDS refund or balance): PAGE, E and P. Terms chosen: non-resident = ਗ਼ੈਰ-ਨਿਵਾਸੀ; resident = ਨਿਵਾਸੀ; basic exemption = ਮੂਲ ਛੋਟ ਸੀਮਾ; rebate = ਰਿਬੇਟ; short-term / long-term gains = ਥੋੜ੍ਹੇ ਸਮੇਂ / ਲੰਮੇ ਸਮੇਂ ਦੇ ਲਾਭ; listed = ਸੂਚੀਬੱਧ; surcharge = ਸਰਚਾਰਜ; cess = ਸੈੱਸ; refund = ਰਿਫੰਡ. Machine-drafted: check that the rule that the unused basic exemption and the rebate are for residents only reads clearly, and that the quoted words of the Act read naturally.
<!-- round-64 corporate-action-cost-calculator -->
- [ ] `calc/corporate_action_cost_calculator.py` (pa/corporate-action-cost-calculator/: the cost and holding date of each lot after a bonus issue, a rights issue or a demerger; sections 90(6), 73 and 2(101)): PAGE, E and P. Terms chosen: bonus issue = ਬੋਨਸ ਇਸ਼ੂ, rights issue = ਰਾਈਟਸ ਇਸ਼ੂ, demerger = ਡੀਮਰਜਰ, lot = ਲਾਟ, allotment = ਅਲਾਟਮੈਂਟ (allotment), rights entitlement = ਰਾਈਟਸ ਦਾ ਹੱਕ, net book value = ਸ਼ੁੱਧ ਬੁੱਕ ਵੈਲਯੂ, net worth = ਨੈੱਟਵਰਥ, long-term = ਲੰਬੀ ਮਿਆਦ. Machine-assisted draft: a native reader should check that the verdict and copy lines read naturally.
<!-- round-64 reit-invit-distribution-calculator -->
- [ ] `calc/reit_invit_distribution_calculator.py` (pa/reit-invit-distribution-calculator/: a REIT or InvIT payout split into taxable and exempt parts, the specified sum of section 92(2)(k) and the new cost per unit, sections 223 and 72(4), Schedule V Sl. 3 to 5): PAGE, the form, the result, notes and patterns. Terms chosen: payout = ਪੇਆਊਟ; repayment of debt or capital = ਕਰਜ਼ੇ ਜਾਂ ਪੂੰਜੀ ਦੀ ਵਾਪਸੀ; specified sum = ਨਿਰਧਾਰਿਤ ਰਕਮ (specified sum); issue price = ਇਸ਼ੂ ਭਾਅ; exempt = ਛੋਟ ਵਾਲਾ; dividend = ਲਾਭਅੰਸ਼ (dividend). Machine-drafted: check that the repayment and specified-sum lines read naturally and that section numbers are as in English.
<!-- round-64 bonus-dividend-stripping-checker -->
- [ ] `calc/bonus_dividend_stripping_checker.py` (pa/bonus-dividend-stripping-checker/: is a loss on shares or units bought just before a record date ignored, section 175(8) to (10); the cost moved to bonus units): PAGE, the form, the result, notes and patterns. Terms chosen: record date = ਰਿਕਾਰਡ ਤਾਰੀਖ; loss ignored = ਛੱਡਿਆ ਗਿਆ ਘਾਟਾ; buying window = ਖਰੀਦ ਦੀ ਮਿਆਦ; selling window = ਵਿਕਰੀ ਦੀ ਮਿਆਦ; exempt dividend or income = ਟੈਕਸ-ਮੁਕਤ ਡਿਵੀਡੈਂਡ ਜਾਂ ਆਮਦਨ. Machine-drafted: check that the window and verdict lines read naturally with dates filled in.
<!-- round-64 bond-debenture-tax-calculator -->
- [ ] `calc/bond_debenture_tax_calculator.py` (pa/bond-debenture-tax-calculator/: a listed or unlisted bond or debenture, a market-linked debenture or a zero-coupon bond sold or redeemed; sections 2(101), 76 and 197, TDS under 393(1)): PAGE, the form, the result, notes and patterns. Terms chosen: listed = ਸੂਚੀਬੱਧ; unlisted = ਗ਼ੈਰ-ਸੂਚੀਬੱਧ; market-linked debenture = ਮਾਰਕੀਟ-ਲਿੰਕਡ ਡਿਬੈਂਚਰ; zero-coupon bond = ਜ਼ੀਰੋ-ਕੂਪਨ ਬਾਂਡ; short-term / long-term = ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ / ਲੰਮੇ ਸਮੇਂ ਦਾ; capital gain = ਪੂੰਜੀ ਲਾਭ; indexation = ਇੰਡੈਕਸੇਸ਼ਨ. Machine-drafted: check that the type names and the loss and TDS notes read naturally.
