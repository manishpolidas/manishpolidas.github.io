# Manipuri (mni, Meetei Mayek): what a native speaker must check

STATUS is `"draft"`. Every Manipuri text in this package was written by a machine (an AI model), not by a Manipuri
speaker, and nobody who reads Manipuri has checked it yet. It was drafted in a romanized spelling and converted to
Meetei Mayek by a simple rule-based converter (`romanized/mayek.py`), so expect both wording and spelling problems.
Please read every page before STATUS becomes `"reviewed"`.

Pages: the 20 calculators of `SLUGS` at `/mni/<slug>/`, and the offline page `offline/mni/`. The rest of the site stays
in English. The English page prevails if the two differ (each page says so).

## How the files are made (read this before editing)

- `romanized/*.txt` hold the Manipuri in a romanized spelling, one numbered line per Hindi string of the matching
  `tools/i18n/hi/` file (`ui.txt` for `hi/ui.py`, `calc__<slug>.txt` for `hi/calc/<slug>.py` ...); `romanized/extra__*.py`
  are blocks with no Hindi twin (Copy result / WhatsApp text, the offline page); `R("...")` there is romanized text.
- `python3 tools/i18n/mni/romanized/gen.py` rewrites the `.py` files of this package from those. A reviewer can either
  fix the romanized line and run it, or edit the Meetei Mayek in the `.py` file directly (then the romanized line is out
  of date; say so in the commit).
- Romanization (`romanized/mayek.py`): a (inherent), aa ꯥ, i ꯤ, u ꯨ, e ꯦ, o ꯣ, ei ꯩ, ou ꯧ; ai → ꯥꯏ, ao → ꯥꯎ; a
  consonant with no vowel after it closes the syllable with its lonsum letter (k ꯛ, l ꯜ, m ꯝ, p ꯞ, n ꯟ, t ꯠ, ng ꯡ),
  others are written bare; two consonants before a vowel (pr, kr, ky, pl ...) are joined with apun iyek ꯭; "." after
  Meetei Mayek becomes ꯫ (cheikhei). Capitalised English words such as Form, Act stay in Latin, as do all-caps codes.

## Check first

1. **Spelling in Meetei Mayek.** The converter does not know Manipuri orthography: vowel length (ꯑ / ꯑꯥ), final -a of
   suffixes (-ga ꯒ vs ꯒꯥ, -da ꯗ), where lonsum letters and apun iyek belong, and loanwords (ꯁꯦꯂꯥꯔꯤ salary, ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ
   calculator, ꯏꯟꯇꯔꯦꯁꯠ interest, ꯑꯦꯝꯄ꯭ꯂꯣꯏꯌꯔ employer, ꯕ꯭ꯔꯥꯎꯁꯔ browser). Fix them to standard Meetei Mayek.
2. **Grammar and plain wording.** Sentences were built word by word (SOV, case markers -gi/-da/-dagi/-na, -biyu for
   polite requests). Rewrite anything stiff into the way people actually write Manipuri; keep it everyday, not literary.
3. **Tax terms.** Loanwords were chosen over coined Manipuri words wherever Manipuri speakers normally say the English
   word. Check each choice in the glossary below, and whether a Manipuri word is more usual.
4. **Numbers.** Latin digits with Indian grouping, never Meetei Mayek digits (꯰-꯹). Where the English writes a number
   as a word (five years, six months, fifty rupees) the Manipuri uses a word too (ꯃꯉ, ꯇꯔꯨꯛ, ꯌꯥꯡꯈꯩ, ꯆꯃꯉ), so that the
   figures on the page match the English page. Keep it that way.
5. **Figures and placeholders.** `$1`, `$2` .. are amounts, dates and names filled in by the page; `{date}`, `{day}`,
   `{year}`, `{Y}` are filled at build. Keep every one, in an order that reads naturally. Case markers are attached
   straight after them (`$1ꯒꯤ`, `2027ꯗ`); check that this reads well.
6. **Legal names stay as in English:** section numbers (80C, 80CCD(1B), 234C), form names (ITR-2, Form 16, Form 141),
   Act names («Income-tax Act, 2025» is kept in Latin inside sentences; on the tax-year page the label is written
   ꯏꯟꯀꯝ-ꯇꯦꯛꯁ ꯑꯛꯠ, 1961 so the result has no English line).
7. **Information, not advice.** Each page says ꯃꯁꯤ ꯄꯥꯎꯖꯦꯜ ꯈꯛ ꯑꯣꯏꯔꯦ, ꯄꯥꯎꯇꯥꯛ ꯅꯠꯇꯦ (this is information only, not advice)
   and to check with a chartered accountant. Check that the tone is right.
8. **Month and state names** (words.py) are transliterations; check them (ꯖꯅꯋꯥꯔꯤ ... ꯗꯤꯁꯦꯝꯕꯔ, Manipur ꯃꯅꯤꯄꯨꯔ).
9. **Fonts.** System fonts only (`--fMtei` in static/i18n.css: Noto Sans Meetei Mayek, Nirmala UI, Segoe UI Historic).
   Check the pages on an Android phone, an iPhone and Windows: iOS may not have a Meetei Mayek font, in which case the
   reader sees boxes. The test machine had no font named Meetei Mayek installed, but the browser drew the glyphs.

## Terms chosen (glossary)

| English | Meetei Mayek | romanized |
|---|---|---|
| tax | ꯇꯦꯛꯁ | teks |
| salary | ꯁꯦꯂꯥꯔꯤ | selaari |
| income | ꯏꯟꯀꯝ | inkam |
| regime | ꯔꯦꯖꯤꯝ | rejim |
| new / old | ꯑꯅꯧꯕ / ꯑꯔꯤꯕ | anouba / ariba |
| deduction | ꯗꯤꯗꯦꯛꯁꯟ | dideksan |
| exemption | ꯑꯦꯛꯁꯦꯝꯁꯟ | eksemsan |
| tax-free | ꯇꯦꯛꯁ ꯂꯩꯇꯕ | teks leitaba |
| rebate | ꯔꯤꯕꯦꯠ | ribet |
| interest | ꯏꯟꯇꯔꯦꯁꯠ | intarest |
| rent | ꯚꯥꯔꯥ | bhaaraa |
| home loan | ꯌꯨꯝ ꯂꯣꯟ | yum lon |
| employer | ꯑꯦꯝꯄ꯭ꯂꯣꯏꯌꯔ | emploiyar |
| limit | ꯉꯝꯈꯩ | ngamkhei |
| year / month | ꯆꯍꯤ / ꯊꯥ | chahi / thaa |
| result | ꯃꯍꯩ | mahei |
| information, not advice | ꯄꯥꯎꯖꯦꯜ ꯈꯛ ꯑꯣꯏꯔꯦ, ꯄꯥꯎꯇꯛ ꯅꯠꯇꯦ | paojel khak oire, paotak natte |
| enter (a figure) | ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ | haapchinbiyu |
| choose | ꯈꯟꯕꯤꯌꯨ | khanbiyu |
| calculator | ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ | kyaalkuletar |
| page | ꯂꯃꯥꯏ | lamai |
| gain / loss | ꯒꯦꯟ / ꯃꯡꯕ | gen / mangba |
| profit | ꯄ꯭ꯔꯐꯤꯠ | praphit |
| pay (verb) | ꯄꯤꯕ | piba |
| refund | ꯔꯤꯐꯟꯗ | riphand |
| advance tax | ꯑꯦꯗꯚꯥꯟꯁ ꯇꯦꯛꯁ | edbhaans teks |
| return (ITR) | ꯔꯤꯇꯔꯟ | ritarn |
| due date | ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛ | akonba tarik |
| about (an amount) | $1 ꯈꯔ | $1 khara |
| lakh / crore / thousand | ꯂꯥꯈ / ꯀ꯭ꯔꯣꯔ / ꯂꯤꯁꯤꯡ | laakh / kror / lising |
| Manipuri | ꯃꯤꯇꯩꯂꯣꯟ | miteilon |
| English | ꯏꯡꯂꯤꯁ | inglish |
Loanwords kept (written in Meetei Mayek): tax, salary, income, regime, deduction, exemption, rebate, cess, surcharge,
interest, loan, employer, refund, return, slab, rate, gratuity, pension, dividend, capital gain, short-term/long-term,
share, fund, property, profit, deposit, account, bank, post office, premium, insurance, scheme, statement, certificate,
calculator, browser, device, profile, link, print, download. Kept in Latin: codes and section numbers (HRA, TDS, PAN,
80C ...), Form, WhatsApp, Excel, TaxBachat, and short English phrases given in «» brackets after a Manipuri term
(gross salary, cost to company, capital gains, books of account ...), as the Hindi pages do.

## Known gaps

- None found by the tests (tests/lang_mni.js, i18n_parity, i18n_fuzz, i18n_coverage): every result line, Copy result
  and WhatsApp text of the 20 calculators is in Manipuri for the input sets. Rare messages that the tests do not reach
  may still be English; they are wrapped in `lang="en-IN"`.

## round-64

- [ ] `calc/reinvestment_deadline_tracker.py` (page mni/reinvestment-deadline-tracker/): the reinvestment last dates for a long-term gain (sections 82, 85, 86): the form labels, the status words, the clawback warnings and the two "Before you rely on it" sections. Machine-assisted draft: check the terms for "Capital Gains Account Scheme" (kept close to English), "lock-in" and "deposit", and that section numbers (82, 85, 86, 54, 54EC, 54F) are as in English.
- [ ] `calc/business_limits_meter.py` (business-limits-meter): the business limits meter: PAGE, the form, the status of each limit, the notes and the four patterns (verdict, receipts line, share of receipts, share text).
- [ ] `calc/penalty_and_waiver_calculator.py` (mni/penalty-and-waiver-calculator/): ꯆꯩꯔꯥꯛ ꯁꯦꯜ (penalty), ꯃꯥꯐ ꯇꯧꯕ (waiver), ꯏꯅꯀꯝ ꯍꯟꯊꯅ ꯎꯠꯄ (under-reporting), ꯑꯔꯥꯅꯕ ꯄꯥꯎ (misreporting), ꯑꯦꯁꯦꯁꯤꯡ ꯑꯣꯐꯤꯁꯔ; ꯁꯦꯛꯁꯟ ꯅꯝꯕꯔ ꯏꯪꯂꯤꯁꯀꯤ ꯃꯑꯣꯡꯗ.
<!-- round-64 tax-demand-interest-calculator -->
- [ ] `calc/tax_demand_interest_calculator.py` (tax demand interest calculator, section 411, old 220): PAGE, E and P. Terms chosen here: notice of demand = “ꯗꯤꯃꯥꯟꯗ ꯅꯣꯇꯤꯁ”; instalments, waiver and appeal = “ꯀꯤꯁ꯭ꯇꯤ, ꯃꯥꯐ ꯑꯃꯁꯨꯡ ꯑꯦꯄꯤꯜ”. The month-counting words are copied from this package's TDS late interest page. Machine-drafted: check that the 30-day last date, the 1% a month interest, the instalment (411(5)), waiver (411(7)) and appeal (411(12)) sentences read naturally.
- [ ] `calc/appeal_deadline_and_fee_calculator.py` (appeal-deadline-and-fee-calculator: last date, fee and form for an
      income tax appeal, sections 358 and 362). Terms chosen: Commissioner (Appeals) = ꯀꯃꯤꯁꯟꯅꯔ (ꯑꯄꯤꯜ); Appellate Tribunal =
      ꯑꯄꯤꯂꯦꯠ ꯇ꯭ꯔꯥꯏꯕ꯭ꯌꯨꯅꯥꯜ; rectification = ꯁꯦꯃꯗꯣꯛꯄꯒꯤ (rectification) ꯑꯣꯔꯗꯔ; waiver application (section 440) = ꯊꯥꯗꯣꯛꯅꯕ ꯑꯔꯖꯤ (ꯁꯦꯛꯁꯟ 440). Check that the legal names
      read naturally and that "notice of demand" and "grounds of appeal" in brackets are clear.
<!-- round-64 rent-arrears-calculator -->
- [ ] `calc/rent_arrears_calculator.py` (mni/rent-arrears-calculator/: rent arrears and unpaid rent recovered later, section 23, old 25A): PAGE, E and P. Terms chosen: arrears of rent = “ꯂꯦꯃꯍꯧꯔꯤꯕ ꯚꯥꯔꯥ”; unrealised rent = “ꯐꯪꯗꯕ ꯚꯥꯔꯥ”; income from house property = “ꯌꯨꯝ ꯄ꯭ꯔꯣꯄꯔꯇꯤꯗꯒꯤ ꯏꯟꯀꯝ” (as on the rental income page); Act and Rules names kept in English as elsewhere in this package. Machine-drafted: a Manipuri reader should check the whole page.
<!-- round-64 business-asset-sale-calculator -->
- [ ] `calc/business_asset_sale_calculator.py` (mni/business-asset-sale-calculator/: depreciation and sale of a business asset, sections 33, 41(1)(c) and 74(2), (3)): PAGE, the form, the result, notes and patterns. Terms chosen: block of assets = ꯑꯦꯁꯦꯠꯀꯤ ꯕ꯭ꯂꯣꯛ; depreciation = ꯗꯤꯞꯔꯤꯁꯤꯌꯦꯁꯟ (transliterated); written-down value = ꯏꯔꯕ ꯃꯃꯜ (WDV); short-term capital gain = ꯁꯣꯔꯠ-ꯇꯔꯝ ꯀ꯭ꯌꯥꯄꯤꯇꯜ ꯒꯦꯟ, as this package already writes it. Machine-drafted: check that the block, written-down value and short-term gain sentences read naturally and that section numbers are as in English.
<!-- round-64 tax-time-limits-checker -->
- [ ] `calc/tax_time_limits_checker.py` (mni/tax-time-limits-checker/: is a notice in time, sections 270(4), 270(9), 282 and 287(8)): PAGE, E and P. Terms chosen: Scrutiny notice (section 270(8)) = ꯊꯤꯖꯤꯟꯕꯒꯤ (scrutiny) ꯅꯣꯇꯤꯁ (ꯁꯦꯛꯁꯟ 270(8)); Notice to show cause (section 281) = ꯃꯔꯝ ꯇꯥꯛꯄꯒꯤ ꯅꯣꯇꯤꯁ (ꯁꯦꯛꯁꯟ 281); Notice about escaped income (section 280) = ꯀꯥꯈꯤꯕ ꯁꯦꯟꯐꯪꯒꯤ ꯅꯣꯇꯤꯁ (ꯁꯦꯛꯁꯟ 280); Rectification = ꯁꯦꯃꯗꯣꯛꯄ (rectification). Machine-drafted: check that the time-limit sentences (nine months, three months, four years and three months, six years at ₹50 lakh) read naturally and that section numbers are as in English. Also adds the "What next" label "Is the notice in time?" to calc/appeal_deadline_and_fee_calculator.py.

- [ ] `calc/return_routes_2026_27.py` (return-routes-2026-27: 2026-27 due date, belated, revised and updated return windows, the
      section 428 fees and section 423 interest). Terms chosen: belated = ꯊꯦꯡꯅ; revised = ꯍꯣꯡꯗꯣꯛꯄ; updated return = ꯑꯞꯗꯦꯠ ꯔꯤꯇꯔꯟ (ITR-U); condonation = ꯊꯦꯡꯅꯕꯒꯤ ꯊꯧꯖꯥꯜ; late fee = ꯂꯦꯠ ꯐꯤ. Check that the route names and the fee
      sentences read naturally.
- [ ] `calc/property_buyer_checklist.py` (mni/property-buyer-checklist/: the property buyer tax checklist: TDS and its dates, the stamp duty value gap, the cash limit, the NRI seller). Terms: stamp duty value = ꯁ꯭ꯇꯥꯝꯞ ꯗ꯭ꯌꯨꯇꯤ ꯃꯃꯜ (as in this package's property TDS page); seller = ꯌꯣꯟꯕ ꯃꯤ; buyer = ꯂꯩꯕ ꯃꯤ; cash = ꯀ꯭ꯌꯥꯁ; non-resident = ꯅꯣꯟ-ꯔꯦꯁꯤꯗꯦꯟꯠ (NRI). Machine-assisted draft: check that the cash-limit and gap sentences read naturally in Meetei Mayek.
<!-- round-64 defective-return-checker -->
- [ ] `calc/defective_return_checker.py` (mni/defective-return-checker/: which of the four rule 166(1) conditions makes a return defective, how to fix it, the 15 days of section 263(7)(a)): PAGE, E and P. Terms chosen: defective return = ꯑꯁꯣꯏꯕ ꯂꯩꯕ ꯔꯤꯇꯔꯟ; updated return = ꯑꯄꯗꯦꯠ ꯇꯧꯔꯕ ꯔꯤꯇꯔꯟ; invalid = ꯌꯥꯔꯣꯏꯗꯕ; correct = ꯁꯦꯃꯗꯣꯛ (as rectification on the appeal page); interest = ꯁꯦꯟꯃꯨꯟ; Assessing Officer = ꯑꯦꯁꯦꯁꯤꯡ ꯑꯣꯐꯤꯁꯔ. Portal button names stay in English. Machine-assisted draft: a native reader should check it.
<!-- round-64 lock-in-break-tax-checker -->
- [ ] `calc/lock_in_break_tax_checker.py` (mni/lock-in-break-tax-checker/: a house sold, a policy stopped or a deposit broken too early, Schedule XV paragraphs 4 and 5, sections 82 and 86): PAGE, the form, the result, notes and patterns. Terms chosen: lock-in = “ꯂꯣꯛ-ꯏꯟ”; added back = “ꯑꯃꯨꯛ ꯍꯟꯅ ꯍꯥꯞꯆꯤꯟꯕ”; safe date = “ꯑꯀꯥꯏꯕ ꯂꯩꯇꯕ ꯇꯥꯡ”; deduction = ꯗꯤꯗꯛꯁꯟ; exemption = ꯑꯦꯛꯖꯦꯝꯁꯟ; capital gains = ꯀꯦꯄꯤꯇꯦꯜ ꯒꯦꯟ. Machine-drafted: a native speaker should check every line.
<!-- round-64 amt-calculator -->
- [ ] `calc/amt_calculator.py` (mni/amt-calculator/: alternate minimum tax, section 206(2), old 115JC): PAGE, the form, the result, notes and patterns. Terms chosen (loanwords as the package does): alternate minimum tax = ꯑꯂꯇꯔꯅꯦꯠ ꯃꯤꯅꯤꯃꯝ ꯇꯦꯛꯁ (AMT); adjusted total income = ꯑꯦꯗꯖꯁ꯭ꯠ ꯇꯧꯔꯕ ꯑꯄꯨꯟꯕ ꯏꯟꯀꯝ; regular tax = ꯔꯦꯒꯨꯂꯔ ꯇꯦꯛꯁ; credit carried forward = ꯃꯥꯡꯗ ꯄꯨꯊꯣꯛꯄ ꯀ꯭ꯔꯦꯗꯤꯠ. Machine-drafted: check that the adjusted total income, regular tax and credit sentences read naturally and that section and form numbers are as in English.

<!-- round-64 compliance-penalty-finder -->
- [ ] `calc/compliance_penalty_finder.py` (mni/compliance-penalty-finder/: fees and penalties for missed filings, sections 427 to 430, 439 to 471 as the Finance Act, 2026 changed them): PAGE, form, result, notes and patterns. Terms chosen: fee = “ꯐꯤ”; penalty = “ꯆꯩꯔꯥꯛ”; most it can be = “ꯈ꯭ꯕꯥꯏꯗꯒꯤ ꯍꯦꯟꯅ”. Machine-drafted: check that the fee/penalty distinction reads naturally, and that section numbers (427, 428(c), 454, 465(1)(d)) and old numbers (234E, 271B, 271FA) are as in English.

<!-- round-64 nri-share-fund-tax-calculator -->
- [ ] `calc/nri_share_fund_tax_calculator.py` (nri-share-fund-tax-calculator: NRI tax on Indian shares and mutual funds, sections 196, 197, 198 and 156, TDS refund or balance): PAGE, E and P. Terms chosen: non-resident = ꯅꯟ-ꯔꯦꯁꯤꯗꯦꯟꯠ; resident = ꯔꯦꯁꯤꯗꯦꯟꯠ; basic exemption = ꯕꯦꯁꯤꯛ ꯑꯦꯛꯁꯦꯝꯁꯟ; rebate = ꯔꯤꯕꯦꯠ; short-term / long-term gains = ꯁꯣꯔꯠ-ꯇꯔꯝ / ꯂꯣꯡ-ꯇꯔꯝ ꯒꯦꯟ; listed = ꯂꯤꯁꯠ ꯇꯧꯈꯔꯕ; surcharge = ꯁꯔꯆꯥꯔꯖ; cess = ꯁꯦꯁ; refund = ꯔꯤꯐꯟꯗ (all transliterated, as the package's share calculator does). Machine-drafted: check that the rule that the unused basic exemption and the rebate are for residents only reads clearly, and that the quoted words of the Act read naturally.
<!-- round-64 corporate-action-cost-calculator -->
- [ ] `calc/corporate_action_cost_calculator.py` (mni/corporate-action-cost-calculator/: the cost and holding date of each lot after a bonus issue, a rights issue or a demerger; sections 90(6), 73 and 2(101)): PAGE, E and P. Terms chosen: bonus issue = ꯕꯣꯅꯁ ꯏꯁ꯭ꯌꯨ, rights issue = ꯔꯥꯏꯠꯁ ꯏꯁ꯭ꯌꯨ, demerger = ꯗꯤꯃꯔꯖꯔ, lot = ꯂꯣꯠ, allotment = ꯑꯦꯂꯣꯠꯃꯦꯟꯠ (allotment), rights entitlement = ꯔꯥꯏꯠꯁꯀꯤ ꯍꯛ, net book value = ꯅꯦꯠ ꯕꯨꯛ ꯚꯦꯜꯌꯨ, net worth = ꯅꯦꯠꯋꯔꯊ, long-term = ꯂꯣꯡ-ꯇꯔꯝ (as on the share pages). Machine-assisted draft: a native reader should check that the verdict and copy lines read naturally.
<!-- round-64 reit-invit-distribution-calculator -->
- [ ] `calc/reit_invit_distribution_calculator.py` (mni/reit-invit-distribution-calculator/: a REIT or InvIT payout split into taxable and exempt parts, the specified sum of section 92(2)(k) and the new cost per unit, sections 223 and 72(4), Schedule V Sl. 3 to 5): PAGE, the form, the result, notes and patterns. Terms chosen: payout = ꯄꯦꯑꯥꯎꯠ; repayment of debt or capital = ꯂꯣꯟ ꯅꯠꯇ꯭ꯔꯒ ꯀꯦꯄꯤꯇꯦꯜ ꯍꯟꯅ ꯄꯤꯕ; specified sum = ꯁ꯭ꯄꯦꯁꯤꯐꯥꯏꯗ ꯁꯝ (specified sum); issue price = ꯏꯁ꯭ꯌꯨ ꯃꯃꯜ; exempt = ꯑꯦꯛꯖꯦꯝꯁꯟ ꯂꯩꯕ; cost = ꯂꯩꯕ ꯃꯃꯜ (as on the share pages). Machine-drafted: check that the repayment and specified-sum lines read naturally and that section numbers are as in English.
<!-- round-64 bonus-dividend-stripping-checker -->
- [ ] `calc/bonus_dividend_stripping_checker.py` (mni/bonus-dividend-stripping-checker/: is a loss on shares or units bought just before a record date ignored, section 175(8) to (10); the cost moved to bonus units): PAGE, the form, the result, notes and patterns. Terms chosen: record date = ꯔꯦꯀꯣꯔꯗ ꯇꯥꯡ; loss ignored = ꯂꯧꯗꯕ ꯃꯡꯕ; buying window = ꯂꯩꯕꯒꯤ ꯃꯇꯝ; selling window = ꯌꯣꯟꯕꯒꯤ ꯃꯇꯝ; exempt dividend or income = ꯇꯦꯛꯁ ꯂꯩꯇꯕ ꯗꯤꯚꯤꯗꯦꯟꯗ ꯅꯠꯇ꯭ꯔꯒ ꯏꯟꯀꯝ. Machine-drafted: check that the window and verdict lines read naturally with dates filled in.
<!-- round-64 bond-debenture-tax-calculator -->
- [ ] `calc/bond_debenture_tax_calculator.py` (mni/bond-debenture-tax-calculator/: a listed or unlisted bond or debenture, a market-linked debenture or a zero-coupon bond sold or redeemed; sections 2(101), 76 and 197, TDS under 393(1)): PAGE, the form, the result, notes and patterns. Terms chosen (Meetei Mayek): listed = ꯂꯤꯁꯠ ꯇꯧꯈꯔꯕ; unlisted = ꯂꯤꯁꯠ ꯇꯧꯗꯔꯕ; market-linked debenture = ꯃꯥꯔꯀꯦꯠ-ꯂꯤꯉ꯭ꯀꯗ ꯗꯤꯕꯦꯟꯆꯔ; zero-coupon bond = ꯖꯤꯔꯣ-ꯀꯨꯄꯟ ꯕꯣꯟꯗ; short-term / long-term = ꯁꯣꯔꯠ-ꯇꯔꯝ / ꯂꯣꯡ-ꯇꯔꯝ (as on this package's share page); gain = ꯒꯦꯟ; loss = ꯃꯡꯕ. Machine-drafted: check that the type names and the loss and TDS notes read naturally.
