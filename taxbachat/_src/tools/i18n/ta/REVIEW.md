# Tamil (ta): native-speaker review checklist

STATUS in `__init__.py` is `"draft"`: the Tamil was written with machine help (from the same English keys and regexes
as Hindi) and has not been read by a Tamil-speaking reviewer. Set it to `"reviewed"` (with the date and reviewer below)
only once every box is ticked.

## What to read

- [ ] `ui.py` (E): labels, buttons, hints and the result sentences of the first six calculators, the site menu and footer.
- [ ] `runtime.py` (P): the templates (the Tamil side) of each pattern. `$1`, `$2`.. are numbers, dates or words the
      calculator fills in; check the sentence reads well with each in place (try one of the example inputs).
- [ ] `words.py` (W): "new"/"old", months, states and other fragments that are put inside sentences.
- [ ] `calc/<slug>.py`, one per page: PAGE (title, desc, h1, lede, small, secs) and the page's own E, W, P.
- [ ] `__init__.py`: CHROME (the words around each page) and `add_season()` (the filing-season strip).
- [ ] Each built page at `ta/<slug>/`, read in a browser with the example inputs and a few of your own; a sentence
      left in English is a missing entry (`node tests/lang_ta.js` lists the ones it finds).

## Terms chosen (check each, and keep them consistent)

| English | Tamil used | Note |
|---|---|---|
| tax / income tax | வரி / வருமான வரி | |
| tax year / financial year / assessment year | வரி ஆண்டு / நிதியாண்டு / மதிப்பீட்டு ஆண்டு (AY) | |
| regime (new / old) | முறை (புதிய முறை / பழைய முறை) | "வரி முறை" where it stands alone |
| deduction / standard deduction | கழிவு / நிலையான கழிவு (standard deduction) | |
| exemption / rebate | விலக்கு / தள்ளுபடி (rebate) | |
| surcharge / cess | கூடுதல் கட்டணம் (surcharge) / செஸ் (cess) | |
| slab | அடுக்கு (slab) | "அடுக்கு விகிதம்" for slab rate |
| employer | முதலாளி | "நிறுவனம்" kept for company/firm; check the register |
| salary / basic pay / DA / allowance | சம்பளம் / அடிப்படைச் சம்பளம் / அகவிலைப்படி (DA) / படி | |
| advance tax / self-assessment tax | முன்கூட்டிய வரி / சுய மதிப்பீட்டு வரி | |
| return (ITR) / file | ரிட்டர்ன் / தாக்கல் செய்தல் | loanword ரிட்டர்ன் kept on purpose |
| refund | ரீஃபண்ட் | loanword |
| resident / non-resident | குடியிருப்பாளர் (resident) / குடியிருப்பாளர் அல்லாதவர் (non-resident) | |
| gratuity | பணிக்கொடை (gratuity) | |
| capital gains / long-term / short-term | மூலதன ஆதாயம் / நீண்ட கால / குறுகிய கால | |
| presumptive tax | அனுமான வரி (presumptive tax) | check: some writers use "ஊக வரி" |
| sole proprietor / firm / company / partner / director | தனி உரிமையாளர் / கூட்டாண்மை நிறுவனம் (firm) / கம்பெனி / கூட்டாளி / இயக்குநர் | |
| turnover / receipts | விற்றுமுதல் (turnover) / வரவுகள் | |
| dividend | ஈவுத்தொகை (dividend) | |
| stamp duty value / buyer / seller / payment | முத்திரைக் கட்டண மதிப்பு / வாங்குபவர் / விற்பவர் / கொடுப்பனவு | property purchase TDS page |
| deposit (PPF, SSY) / regularise / revive | டெபாசிட் / முறைப்படுத்து / புதுப்பி | |
| chartered accountant | பட்டயக் கணக்காளர் (CA) | |
| payslip | சம்பளச் சீட்டு (payslip) | |
| lakh / crore / thousand | லட்சம் / கோடி / ஆயிரம் | |

Loanwords kept in Tamil script on purpose (everyday usage): கால்குலேட்டர், ரிட்டர்ன், ரீஃபண்ட், டெபாசிட், கம்பெனி,
பிரவுசர், லாக்-இன், ஸ்டேக்கிங், மைனிங், ஏர்டிராப், எக்ஸ்சேஞ்ச், போர்ட்டல், பாலிசி, பிரீமியம். Kept in Latin letters:
section numbers, form names (ITR-1, Form 16, Form 121), TDS, TCS, HRA, PF, NPS, CTC, PAN, UPI, AIS, FD, SIP, NAV, STT.

## What to check

- [ ] Meaning: the Tamil says what the English says, no more and no less. Hedged English ("usually", "may") stays hedged.
- [ ] Register: plain, everyday Tamil a salaried reader in Tamil Nadu understands, not literary; the English term in
      brackets where readers know it better.
- [ ] Case endings on figures: amounts and dates are filled in as `$1`, so suffixes are written with a hyphen
      ("$1-க்கு", "$1-இல்", "$1-க்குள்"). Check these read naturally, and where a sentence was reordered to avoid a suffix.
- [ ] Word order of the patterns with several `$n` (e.g. "$1 முறையில், $3 முறையை விட $2 குறைவு"): the order of the
      pieces was changed from English; check each still says the right thing.
- [ ] Legal names stay exact: section numbers (80C, 80CCD(1B), 234C, பிரிவு 393), form names, Act names and years.
- [ ] Numbers: Latin digits with Indian grouping (₹12,00,000; ₹1.5 லட்சம்). Never Tamil digits.
- [ ] Dates: "31 ஜூலை 2027" (day, Tamil month, year), as `ta_date()` writes them; the short months in the share
      calculator (ஜன, பிப், மார், ஏப், ஜூன், ஜூலை, ஆக, செப், அக், நவ, டிச).
- [ ] Every page still says it is information, not advice, and that the English page prevails if the two differ.
- [ ] Spelling is consistent across files (one spelling of each word).
- [ ] Font: the pages use the system Tamil font (static/i18n.css). Check on an Android phone and on Windows/macOS.

## After review

- [ ] Fixes made in the files above; `python3 build.py` (log line "i18n ta (Tamil): 20 of 20 pages published") and
      `node tests/lang_ta.js` pass.
- [ ] STATUS = "reviewed"; reviewer and date: ____________________

## round-64

- [ ] `calc/reinvestment_deadline_tracker.py` (page ta/reinvestment-deadline-tracker/): the reinvestment last dates for a long-term gain (sections 82, 85, 86): the form labels, the status words, the clawback warnings and the two "Before you rely on it" sections. Machine-assisted draft: check the terms for "Capital Gains Account Scheme" (kept close to English), "lock-in" and "deposit", and that section numbers (82, 85, 86, 54, 54EC, 54F) are as in English.
- [ ] `calc/business_limits_meter.py` (business-limits-meter): the business limits meter: PAGE, the form, the status of each limit, the notes and the four patterns (verdict, receipts line, share of receipts, share text).
- [ ] `calc/penalty_and_waiver_calculator.py` (ta/penalty-and-waiver-calculator/): அபராதம் (penalty), தள்ளுபடி (waiver), குறைவாகக் காட்டுதல் (under-reporting), தவறான தகவல் (misreporting), மதிப்பீட்டு அலுவலர்; பிரிவு எண்கள் ஆங்கிலத்தில் உள்ளபடி.
<!-- round-64 tax-demand-interest-calculator -->
- [ ] `calc/tax_demand_interest_calculator.py` (tax demand interest calculator, section 411, old 220): PAGE, E and P. Terms chosen here: notice of demand = “கோரிக்கை அறிவிப்பு”; instalments, waiver and appeal = “தவணை, தள்ளுபடி, மேல்முறையீடு”. The month-counting words are copied from this package's TDS late interest page. Machine-drafted: check that the 30-day last date, the 1% a month interest, the instalment (411(5)), waiver (411(7)) and appeal (411(12)) sentences read naturally.
- [ ] `calc/appeal_deadline_and_fee_calculator.py` (appeal-deadline-and-fee-calculator: last date, fee and form for an
      income tax appeal, sections 358 and 362). Terms chosen: Commissioner (Appeals) = ஆணையர் (மேல்முறையீடு); Appellate Tribunal =
      மேல்முறையீட்டுத் தீர்ப்பாயம்; rectification = திருத்த (rectification) உத்தரவு; waiver application (section 440) = தள்ளுபடி விண்ணப்பம் (பிரிவு 440). Check that the legal names
      read naturally and that "notice of demand" and "grounds of appeal" in brackets are clear.
<!-- round-64 rent-arrears-calculator -->
- [ ] `calc/rent_arrears_calculator.py` (ta/rent-arrears-calculator/: rent arrears and unpaid rent recovered later, section 23, old 25A): PAGE, E and P. Terms chosen: arrears of rent = “வாடகை நிலுவை”; unrealised rent = “வராத வாடகை”; income from house property = “வீட்டுச் சொத்திலிருந்து வருமானம்” (as on the rental income page). Machine-drafted: check that the 30% and 70% sentences read naturally.
<!-- round-64 business-asset-sale-calculator -->
- [ ] `calc/business_asset_sale_calculator.py` (ta/business-asset-sale-calculator/: depreciation and sale of a business asset, sections 33, 41(1)(c) and 74(2), (3)): PAGE, the form, the result, notes and patterns. Terms chosen: block of assets = சொத்துத் தொகுதி; depreciation = தேய்மானம்; written-down value = எழுதப்பட்ட மதிப்பு (WDV); short-term capital gain = குறுகிய கால மூலதன ஆதாயம். Machine-drafted: check that the block, written-down value and short-term gain sentences read naturally and that section numbers are as in English.
<!-- round-64 tax-time-limits-checker -->
- [ ] `calc/tax_time_limits_checker.py` (ta/tax-time-limits-checker/: is a notice in time, sections 270(4), 270(9), 282 and 287(8)): PAGE, E and P. Terms chosen: Scrutiny notice (section 270(8)) = ஆய்வு (scrutiny) நோட்டீஸ் (பிரிவு 270(8)); Notice to show cause (section 281) = காரணம் காட்டும் நோட்டீஸ் (பிரிவு 281); Notice about escaped income (section 280) = விடுபட்ட வருமான நோட்டீஸ் (பிரிவு 280); Rectification = திருத்தம் (rectification). Machine-drafted: check that the time-limit sentences (nine months, three months, four years and three months, six years at ₹50 lakh) read naturally and that section numbers are as in English. Also adds the "What next" label "Is the notice in time?" to calc/appeal_deadline_and_fee_calculator.py.

- [ ] `calc/return_routes_2026_27.py` (return-routes-2026-27: 2026-27 due date, belated, revised and updated return windows, the
      section 428 fees and section 423 interest). Terms chosen: belated = தாமத; revised = திருத்திய; updated return = புதுப்பித்த ரிட்டர்ன் (ITR-U); condonation = தாமத மன்னிப்பு; late fee = தாமதக் கட்டணம். Check that the route names and the fee
      sentences read naturally.
- [ ] `calc/property_buyer_checklist.py` (ta/property-buyer-checklist/: the property buyer tax checklist: TDS and its dates, the stamp duty value gap, the cash limit, the NRI seller). Terms: stamp duty value = முத்திரைக் கட்டண மதிப்பு (as in this package's property TDS page); seller = விற்பவர்; non-resident = வெளிநாட்டவர் (NRI); income from other sources = பிற மூலங்களிலிருந்து வருமானம். Check that the cash-limit and gap sentences read naturally.
<!-- round-64 defective-return-checker -->
- [ ] `calc/defective_return_checker.py` (ta/defective-return-checker/: which of the four rule 166(1) conditions makes a return defective, how to fix it, the 15 days of section 263(7)(a)): PAGE, E and P. Terms chosen: defective return = குறைபாடுள்ள ரிட்டர்ன்; updated return = புதுப்பிக்கப்பட்ட ரிட்டர்ன்; invalid = செல்லாத; Assessing Officer = மதிப்பீட்டு அதிகாரி (as on the appeal page). Portal button names stay in English.
<!-- round-64 lock-in-break-tax-checker -->
- [ ] `calc/lock_in_break_tax_checker.py` (ta/lock-in-break-tax-checker/: a house sold, a policy stopped or a deposit broken too early, Schedule XV paragraphs 4 and 5, sections 82 and 86): PAGE, the form, the result, notes and patterns. Terms chosen: lock-in = “லாக்-இன்”; added back = “மீண்டும் சேர்க்கப்படும்”; safe date = “பாதுகாப்பான தேதி”; deduction = கழிவு; exemption = விலக்கு; capital gains = மூலதன ஆதாயம். Machine-drafted: check that the item names and the safe-date lines read naturally.
<!-- round-64 amt-calculator -->
- [ ] `calc/amt_calculator.py` (ta/amt-calculator/: alternate minimum tax, section 206(2), old 115JC): PAGE, the form, the result, notes and patterns. Terms chosen: alternate minimum tax = மாற்று குறைந்தபட்ச வரி (AMT); adjusted total income = சரிசெய்த மொத்த வருமானம்; regular tax = வழக்கமான வரி; credit carried forward = முன்னெடுத்துச் செல்லும் வரவு. Machine-drafted: check that the adjusted total income, regular tax and credit sentences read naturally and that section and form numbers are as in English.

<!-- round-64 compliance-penalty-finder -->
- [ ] `calc/compliance_penalty_finder.py` (ta/compliance-penalty-finder/: fees and penalties for missed filings, sections 427 to 430, 439 to 471 as the Finance Act, 2026 changed them): PAGE, form, result, notes and patterns. Terms chosen: fee = “கட்டணம்”; penalty = “அபராதம்”; most it can be = “அதிகபட்சம்”. Machine-drafted: check that the fee/penalty distinction reads naturally, and that section numbers (427, 428(c), 454, 465(1)(d)) and old numbers (234E, 271B, 271FA) are as in English.

<!-- round-64 nri-share-fund-tax-calculator -->
- [ ] `calc/nri_share_fund_tax_calculator.py` (nri-share-fund-tax-calculator: NRI tax on Indian shares and mutual funds, sections 196, 197, 198 and 156, TDS refund or balance): PAGE, E and P. Terms chosen: non-resident = வெளிநாடுவாழ் (non-resident); resident = இந்தியவாசி (resident); basic exemption = அடிப்படை விலக்கு வரம்பு; rebate = தள்ளுபடி (rebate); short-term / long-term gains = குறுகிய கால / நீண்ட கால ஆதாயங்கள்; listed = பட்டியலிடப்பட்ட; surcharge = கூடுதல் கட்டணம்; cess = செஸ்; refund = ரீஃபண்ட். Machine-drafted: check that the rule that the unused basic exemption and the rebate are for residents only reads clearly, and that the quoted words of the Act read naturally.
<!-- round-64 corporate-action-cost-calculator -->
- [ ] `calc/corporate_action_cost_calculator.py` (ta/corporate-action-cost-calculator/: the cost and holding date of each lot after a bonus issue, a rights issue or a demerger; sections 90(6), 73 and 2(101)): PAGE, E and P. Terms chosen: bonus issue = போனஸ் இஷ்யூ, rights issue = ரைட்ஸ் இஷ்யூ, demerger = டீமெர்ஜர், lot = லாட், allotment = ஒதுக்கீடு (allotment), rights entitlement = ரைட்ஸ் உரிமை, net book value = நிகர புத்தக மதிப்பு, net worth = நிகர மதிப்பு, long-term = நீண்ட காலம். Machine-assisted draft: a native reader should check that the verdict and copy lines read naturally.
<!-- round-64 reit-invit-distribution-calculator -->
- [ ] `calc/reit_invit_distribution_calculator.py` (ta/reit-invit-distribution-calculator/: a REIT or InvIT payout split into taxable and exempt parts, the specified sum of section 92(2)(k) and the new cost per unit, sections 223 and 72(4), Schedule V Sl. 3 to 5): PAGE, the form, the result, notes and patterns. Terms chosen: payout = பேஅவுட்; repayment of debt or capital = கடன் அல்லது மூலதனத் திருப்பம்; specified sum = குறிப்பிட்ட தொகை (specified sum); issue price = வெளியீட்டு விலை; exempt = விலக்கு பெற்றது; cost = அடக்கவிலை. Machine-drafted: check that the repayment and specified-sum lines read naturally and that section numbers are as in English.
<!-- round-64 bonus-dividend-stripping-checker -->
- [ ] `calc/bonus_dividend_stripping_checker.py` (ta/bonus-dividend-stripping-checker/: is a loss on shares or units bought just before a record date ignored, section 175(8) to (10); the cost moved to bonus units): PAGE, the form, the result, notes and patterns. Terms chosen: record date = பதிவுத் தேதி; loss ignored = கணக்கில் வராத இழப்பு; buying window = வாங்கும் காலம்; selling window = விற்கும் காலம்; exempt dividend or income = வரி இல்லாத ஈவுத்தொகை அல்லது வருமானம். Machine-drafted: check that the window and verdict lines read naturally with dates filled in.
<!-- round-64 bond-debenture-tax-calculator -->
- [ ] `calc/bond_debenture_tax_calculator.py` (ta/bond-debenture-tax-calculator/: a listed or unlisted bond or debenture, a market-linked debenture or a zero-coupon bond sold or redeemed; sections 2(101), 76 and 197, TDS under 393(1)): PAGE, the form, the result, notes and patterns. Terms chosen: listed = பட்டியலிடப்பட்ட; unlisted = பட்டியலிடப்படாத; market-linked debenture = சந்தை இணைந்த கடன்பத்திரம் (MLD); bond = பத்திரம்; debenture = கடன்பத்திரம்; zero-coupon bond = பூஜ்ஜிய கூப்பன் பத்திரம்; short-term / long-term = குறுகிய கால / நீண்ட கால; capital gain = மூலதன ஆதாயம். Machine-drafted: check that the type names and the loss and TDS notes read naturally.
