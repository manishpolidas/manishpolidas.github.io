# Kannada (kn): native-speaker review checklist

STATUS in `__init__.py` is `"draft"`: the Kannada was written with machine help (from the English keys and the Hindi
package as a model) and has not been read by a Kannada-speaking reviewer. Set it to `"reviewed"` (with the date and
reviewer below) only once every box is ticked.

## What to read

- [ ] `ui.py` (E): labels, buttons, hints and the result sentences of the first six calculators, the site menu and footer.
- [ ] `runtime.py` (P): the templates (the Kannada side) of each pattern. `$1`, `$2`.. are amounts, dates or words the
      calculator fills in; check the sentence reads well with each in place (try one of the example inputs).
- [ ] `words.py` (W): "new"/"old" (ಹೊಸ/ಹಳೆಯ), months, states and other fragments put inside sentences.
- [ ] `calc/<slug>.py`, one per page: PAGE (title, desc, h1, lede, small, secs) and the page's own E, W, P.
- [ ] `__init__.py`: CHROME (the words around a calculator page) and the filing-season strip in `add_season()`.
- [ ] Each built page at `kn/<slug>/`, read in a browser with the example inputs and a few of your own; a sentence
      left in English is a missing entry (`node taxbachat/_src/tests/lang_kn.js` lists the ones it finds).

## What to check

- [ ] Meaning: the Kannada says what the English says, no more and no less. Hedged English ("usually", "may") stays
      hedged (ಸಾಮಾನ್ಯವಾಗಿ, ...ಬಹುದು).
- [ ] Register: plain, everyday written Kannada a salaried reader in Bengaluru or Hubballi understands, not literary.
      English loanwords are kept where people use them (see the list below); the English term is in brackets where
      readers know it better, e.g. "ಸೆಸ್ (cess)", "ರಿಬೇಟ್ (rebate)".
- [ ] Case endings joined to figures: amounts and dates take Kannada suffixes written straight after the figure,
      as newspapers do: "₹12 ಲಕ್ಷದವರೆಗೆ", "$1ಕ್ಕಿಂತ", "31 ಜುಲೈ 2027ರೊಳಗೆ", "$1ರಂದು". Check these read naturally for every
      kind of `$n` (an amount such as ₹1,50,000, a year such as 2026-27, a date). Where the filled-in word is a name
      (a state, "ಏಕಮಾಲೀಕ"), the template avoids a case ending ("$1 ರಾಜ್ಯದ ಸ್ಲ್ಯಾಬ್", "$1 ರೂಪದಲ್ಲಿ"): check these too.
- [ ] Legal names stay exact: section numbers (80C, 80CCD(1B), 234C, ಸೆಕ್ಷನ್ 393), form names (ITR-2, Form 16,
      Form 26AS, Form 121), Act names and years are as in English. "Section" is written ಸೆಕ್ಷನ್ (as in Kannada media),
      the Act as "ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 2025".
- [ ] Numbers: Latin digits with Indian grouping (₹12,00,000; ₹1.5 ಲಕ್ಷ). Never Kannada digits (೧೨೩).
- [ ] Dates: "31 ಜುಲೈ 2027" (day, Kannada month, year), as `kn_date()` writes them.
- [ ] Every page still says it is information, not advice ("ಇದು ಮಾಹಿತಿ, ಸಲಹೆ ಅಲ್ಲ"), and that the English page
      prevails if the two differ (CHROME `tail`).
- [ ] One spelling of each word across files (e.g. ಸ್ಲ್ಯಾಬ್, ಕ್ಯಾಲ್ಕುಲೇಟರ್, ಸ್ಟೇಟ್‌ಮೆಂಟ್ with ZWNJ).

## Terms chosen (check each)

| English | Kannada used | Note |
|---|---|---|
| tax / income tax | ತೆರಿಗೆ / ಆದಾಯ ತೆರಿಗೆ | |
| tax year / financial year / assessment year | ತೆರಿಗೆ ವರ್ಷ / ಹಣಕಾಸು ವರ್ಷ / ಮೌಲ್ಯಮಾಪನ ವರ್ಷ | ಮೌಲ್ಯಮಾಪನ vs ನಿರ್ಧರಣಾ ವರ್ಷ? |
| regime (old/new) | ಪದ್ಧತಿ (ಹಳೆಯ/ಹೊಸ) | Kannada media also use ತೆರಿಗೆ ವ್ಯವಸ್ಥೆ |
| deduction / exemption | ಕಡಿತ / ವಿನಾಯಿತಿ | |
| standard deduction | ಸ್ಟ್ಯಾಂಡರ್ಡ್ ಡಿಡಕ್ಷನ್ | loanword kept |
| rebate, cess, surcharge, marginal relief | ರಿಬೇಟ್, ಸೆಸ್, ಸರ್‌ಚಾರ್ಜ್, ಮಾರ್ಜಿನಲ್ ರಿಲೀಫ್ | loanwords kept |
| salary / basic pay / take-home | ಸಂಬಳ / ಮೂಲ ವೇತನ / ಕೈಗೆ ಬರುವ ಸಂಬಳ | |
| dearness allowance, allowance | ತುಟ್ಟಿಭತ್ಯೆ, ಭತ್ಯೆ | |
| employer | ಉದ್ಯೋಗದಾತ(ರು) | |
| professional tax | ವೃತ್ತಿ ತೆರಿಗೆ | |
| advance tax / instalment / self-assessment tax | ಮುಂಗಡ ತೆರಿಗೆ / ಕಂತು / ಸ್ವ-ನಿರ್ಧಾರಣಾ ತೆರಿಗೆ | |
| capital gains, short-term, long-term | ಬಂಡವಾಳ ಲಾಭ, ಅಲ್ಪಾವಧಿ, ದೀರ್ಘಾವಧಿ | |
| listed / unlisted shares | ಪಟ್ಟಿ ಮಾಡಿದ / ಪಟ್ಟಿ ಮಾಡದ ಷೇರುಗಳು | |
| home loan, interest, principal | ಗೃಹ ಸಾಲ, ಬಡ್ಡಿ, ಅಸಲು | |
| rent, let-out home, property tax | ಬಾಡಿಗೆ, ಬಾಡಿಗೆಗೆ ಕೊಟ್ಟ ಮನೆ, ಆಸ್ತಿ ತೆರಿಗೆ / ಪುರಸಭೆ ತೆರಿಗೆ | |
| resident / non-resident / senior citizen | ನಿವಾಸಿ / ಅನಿವಾಸಿ / ಹಿರಿಯ ನಾಗರಿಕ | |
| presumptive tax | ಅಂದಾಜು ತೆರಿಗೆ (presumptive) | check: ಊಹಾತ್ಮಕ? |
| sole proprietor / firm / partner / director | ಏಕಮಾಲೀಕ / ಫರ್ಮ್ / ಪಾಲುದಾರ / ನಿರ್ದೇಶಕ | |
| dividend | ಲಾಭಾಂಶ | |
| turnover / receipts | ವಹಿವಾಟು / ಸ್ವೀಕೃತಿಗಳು | |
| deposit (TDS, PPF) | ಜಮೆ | ಠೇವಣಿ for bank deposits |
| penalty / fee / late fee | ದಂಡ / ಶುಲ್ಕ / ತಡ ಶುಲ್ಕ | |
| gratuity, labour codes | ಗ್ರಾಚ್ಯುಟಿ, ಕಾರ್ಮಿಕ ಸಂಹಿತೆಗಳು | |
| withdrawal (SWP) | ಹಿಂಪಡೆಯುವಿಕೆ | |
| regularise (Sukanya) / revive (PPF) | ಕ್ರಮಬದ್ಧಗೊಳಿಸು / ಮತ್ತೆ ಚಾಲ್ತಿಗೆ ತರು | |
| result / enter / copy | ಫಲಿತಾಂಶ / ನಮೂದಿಸಿ / ನಕಲಿಸಿ | |

Loanwords kept in Kannada script: ಕ್ಯಾಲ್ಕುಲೇಟರ್, ಸ್ಲ್ಯಾಬ್, ರಿಟರ್ನ್, ರಿಫಂಡ್, ಕ್ಲೈಮ್, ಸ್ಟೇಟ್‌ಮೆಂಟ್, ಪೇರೋಲ್, ಪ್ರೀಮಿಯಂ,
ಲಾಕ್-ಇನ್, ಫಂಡ್, ಯೂನಿಟ್, ಬ್ರೋಕರೇಜ್, ಸ್ಟ್ಯಾಂಪ್ ಡ್ಯೂಟಿ, ಬುಕ್ ಪ್ರಾಫಿಟ್, ಕ್ರಿಪ್ಟೋ, ಸ್ಟೇಕಿಂಗ್, ಮೈನಿಂಗ್, ಏರ್‌ಡ್ರಾಪ್, ಡಿಮ್ಯಾಟ್.
Kept in Latin: TDS, TCS, HRA, PF, EPF, NPS, PPF, CTC, DA, ELSS, SIP, SWP, FD, AIS, PAN, UPI, GST, LLP, HUF, CA, Form
and ITR numbers, section numbers, "e-filing", TRACES, WhatsApp, Excel.

## Known points to check

- [ ] A few phrases quoted from the Act or Rules stay in English inside quotes (“every month or part of a month”,
      “payable by the assessee”), as in the Hindi.
- [ ] `ui.py` "Not understood: type a number like 12,00,000 or 12 lakh" keeps "12 lakh" in Latin because the input
      parser reads only English words; confirm that is acceptable or whether the parser should also read "ಲಕ್ಷ".
- [ ] Short month labels (Jan, Feb, ...) are given the full Kannada month names.
- [ ] Patterns added for Kannada only (top of `runtime.py` and of `calc/tax_year_converter.py`): the plain-text
      verdicts and "label: value" rows that Copy result and the WhatsApp message send. Read a copied result or two.
- [ ] Month names before a case ending: "$1 ತಿಂಗಳಿನಿಂದ ಮಾರ್ಚ್‌ವರೆಗೆ" ("January to March") avoids inflecting the month;
      "₹4 ಲಕ್ಷ ವರೆಗೆ" (space) avoids "ಲಕ್ಷವರೆಗೆ"; "basic"/"the wage ceiling" are in the genitive (ಮೂಲ ವೇತನದ / ವೇತನ ಮಿತಿಯ)
      because they are only used as "$2 $1" (12% of basic). Check these read well.
- [ ] The shared-script words (`RUNTIME_KEYS`, A4 block at the end of `ui.py`): "Printed on {day}", "Made with
      TaxBachat on {day}." etc.

## After review

- [ ] Fixes made in the files above; `python3 build.py` and `node tests/lang_kn.js` pass.
- [ ] STATUS = "reviewed"; reviewer and date: ____________________

## round-64

- [ ] `calc/reinvestment_deadline_tracker.py` (page kn/reinvestment-deadline-tracker/): the reinvestment last dates for a long-term gain (sections 82, 85, 86): the form labels, the status words, the clawback warnings and the two "Before you rely on it" sections. Machine-assisted draft: check the terms for "Capital Gains Account Scheme" (kept close to English), "lock-in" and "deposit", and that section numbers (82, 85, 86, 54, 54EC, 54F) are as in English.
- [ ] `calc/business_limits_meter.py` (business-limits-meter): the business limits meter: PAGE, the form, the status of each limit, the notes and the four patterns (verdict, receipts line, share of receipts, share text).
- [ ] `calc/penalty_and_waiver_calculator.py` (kn/penalty-and-waiver-calculator/): ದಂಡ (penalty), ಮನ್ನಾ (waiver), ಕಡಿಮೆ ಆದಾಯ ತೋರಿಸುವುದು (under-reporting), ತಪ್ಪು ಮಾಹಿತಿ (misreporting), ಮೌಲ್ಯಮಾಪನ ಅಧಿಕಾರಿ; ಸೆಕ್ಷನ್ ಸಂಖ್ಯೆಗಳು ಇಂಗ್ಲಿಷ್‌ನಂತೆ.
<!-- round-64 tax-demand-interest-calculator -->
- [ ] `calc/tax_demand_interest_calculator.py` (tax demand interest calculator, section 411, old 220): PAGE, E and P. Terms chosen here: notice of demand = “ಬೇಡಿಕೆ ನೋಟಿಸ್”; instalments, waiver and appeal = “ಕಂತು, ಮನ್ನಾ ಮತ್ತು ಮೇಲ್ಮನವಿ”. The month-counting words are copied from this package's TDS late interest page. Machine-drafted: check that the 30-day last date, the 1% a month interest, the instalment (411(5)), waiver (411(7)) and appeal (411(12)) sentences read naturally.
- [ ] `calc/appeal_deadline_and_fee_calculator.py` (appeal-deadline-and-fee-calculator: last date, fee and form for an
      income tax appeal, sections 358 and 362). Terms chosen: Commissioner (Appeals) = ಆಯುಕ್ತರು (ಮೇಲ್ಮನವಿ); Appellate Tribunal =
      ಮೇಲ್ಮನವಿ ನ್ಯಾಯಮಂಡಳಿ; rectification = ತಿದ್ದುಪಡಿ (rectification) ಆದೇಶ; waiver application (section 440) = ಮನ್ನಾ ಅರ್ಜಿ (ಸೆಕ್ಷನ್ 440). Check that the legal names
      read naturally and that "notice of demand" and "grounds of appeal" in brackets are clear.
<!-- round-64 rent-arrears-calculator -->
- [ ] `calc/rent_arrears_calculator.py` (kn/rent-arrears-calculator/: rent arrears and unpaid rent recovered later, section 23, old 25A): PAGE, E and P. Terms chosen: arrears of rent = “ಬಾಕಿ ಬಾಡಿಗೆ”; unrealised rent = “ಬಾರದ ಬಾಡಿಗೆ”; income from house property = “ಮನೆ ಆಸ್ತಿಯಿಂದ ಆದಾಯ” (as on the rental income page). Machine-drafted: check that the 30% and 70% sentences read naturally.
<!-- round-64 business-asset-sale-calculator -->
- [ ] `calc/business_asset_sale_calculator.py` (kn/business-asset-sale-calculator/: depreciation and sale of a business asset, sections 33, 41(1)(c) and 74(2), (3)): PAGE, the form, the result, notes and patterns. Terms chosen: block of assets = ಆಸ್ತಿಗಳ ಬ್ಲಾಕ್; depreciation = ಸವಕಳಿ; written-down value = ಲಿಖಿತ ಮೌಲ್ಯ (WDV); short-term capital gain = ಅಲ್ಪಾವಧಿ ಬಂಡವಾಳ ಲಾಭ. Machine-drafted: check that the block, written-down value and short-term gain sentences read naturally and that section numbers are as in English.
<!-- round-64 tax-time-limits-checker -->
- [ ] `calc/tax_time_limits_checker.py` (kn/tax-time-limits-checker/: is a notice in time, sections 270(4), 270(9), 282 and 287(8)): PAGE, E and P. Terms chosen: Scrutiny notice (section 270(8)) = ಪರಿಶೀಲನಾ (scrutiny) ನೋಟಿಸ್ (ಸೆಕ್ಷನ್ 270(8)); Notice to show cause (section 281) = ಕಾರಣ ಕೇಳುವ ನೋಟಿಸ್ (ಸೆಕ್ಷನ್ 281); Notice about escaped income (section 280) = ತಪ್ಪಿಹೋದ ಆದಾಯದ ನೋಟಿಸ್ (ಸೆಕ್ಷನ್ 280); Rectification = ತಿದ್ದುಪಡಿ (rectification). Machine-drafted: check that the time-limit sentences (nine months, three months, four years and three months, six years at ₹50 lakh) read naturally and that section numbers are as in English. Also adds the "What next" label "Is the notice in time?" to calc/appeal_deadline_and_fee_calculator.py.

- [ ] `calc/return_routes_2026_27.py` (return-routes-2026-27: 2026-27 due date, belated, revised and updated return windows, the
      section 428 fees and section 423 interest). Terms chosen: belated = ತಡವಾದ; revised = ಪರಿಷ್ಕೃತ; updated return = ನವೀಕರಿಸಿದ ರಿಟರ್ನ್ (ITR-U); condonation = ವಿಳಂಬ ಮನ್ನಾ; late fee = ತಡ ಶುಲ್ಕ. Check that the route names and the fee
      sentences read naturally.
- [ ] `calc/property_buyer_checklist.py` (kn/property-buyer-checklist/: the property buyer tax checklist: TDS and its dates, the stamp duty value gap, the cash limit, the NRI seller). Terms: stamp duty value = ಸ್ಟ್ಯಾಂಪ್ ಡ್ಯೂಟಿ ಮೌಲ್ಯ (as in this package's property TDS page); seller = ಮಾರಾಟಗಾರ; non-resident = ಅನಿವಾಸಿ (NRI); income from other sources = ಇತರ ಮೂಲಗಳಿಂದ ಆದಾಯ. Check that the cash-limit and gap sentences read naturally.
<!-- round-64 defective-return-checker -->
- [ ] `calc/defective_return_checker.py` (kn/defective-return-checker/: which of the four rule 166(1) conditions makes a return defective, how to fix it, the 15 days of section 263(7)(a)): PAGE, E and P. Terms chosen: defective return = ದೋಷಪೂರಿತ ರಿಟರ್ನ್; updated return = ಅಪ್‌ಡೇಟೆಡ್ ರಿಟರ್ನ್; invalid = ಅಮಾನ್ಯ; Assessing Officer = ನಿರ್ಧರಣಾ ಅಧಿಕಾರಿ (as on the appeal page). Portal button names stay in English.
<!-- round-64 lock-in-break-tax-checker -->
- [ ] `calc/lock_in_break_tax_checker.py` (kn/lock-in-break-tax-checker/: a house sold, a policy stopped or a deposit broken too early, Schedule XV paragraphs 4 and 5, sections 82 and 86): PAGE, the form, the result, notes and patterns. Terms chosen: lock-in = “ಲಾಕ್-ಇನ್”; added back = “ಮತ್ತೆ ಸೇರುತ್ತದೆ”; safe date = “ಸುರಕ್ಷಿತ ದಿನಾಂಕ”; deduction = ಕಡಿತ; exemption = ವಿನಾಯಿತಿ; capital gains = ಬಂಡವಾಳ ಲಾಭ. Machine-drafted: check that the item names and the safe-date lines read naturally.
<!-- round-64 amt-calculator -->
- [ ] `calc/amt_calculator.py` (kn/amt-calculator/: alternate minimum tax, section 206(2), old 115JC): PAGE, the form, the result, notes and patterns. Terms chosen: alternate minimum tax = ಪರ್ಯಾಯ ಕನಿಷ್ಠ ತೆರಿಗೆ (AMT); adjusted total income = ಹೊಂದಿಸಿದ ಒಟ್ಟು ಆದಾಯ; regular tax = ಸಾಮಾನ್ಯ ತೆರಿಗೆ; credit carried forward = ಮುಂದಕ್ಕೆ ಒಯ್ಯುವ ಕ್ರೆಡಿಟ್. Machine-drafted: check that the adjusted total income, regular tax and credit sentences read naturally and that section and form numbers are as in English.

<!-- round-64 compliance-penalty-finder -->
- [ ] `calc/compliance_penalty_finder.py` (kn/compliance-penalty-finder/: fees and penalties for missed filings, sections 427 to 430, 439 to 471 as the Finance Act, 2026 changed them): PAGE, form, result, notes and patterns. Terms chosen: fee = “ಶುಲ್ಕ”; penalty = “ದಂಡ”; most it can be = “ಗರಿಷ್ಠ”. Machine-drafted: check that the fee/penalty distinction reads naturally, and that section numbers (427, 428(c), 454, 465(1)(d)) and old numbers (234E, 271B, 271FA) are as in English.

<!-- round-64 nri-share-fund-tax-calculator -->
- [ ] `calc/nri_share_fund_tax_calculator.py` (nri-share-fund-tax-calculator: NRI tax on Indian shares and mutual funds, sections 196, 197, 198 and 156, TDS refund or balance): PAGE, E and P. Terms chosen: non-resident = ಅನಿವಾಸಿ; resident = ನಿವಾಸಿ; basic exemption = ಮೂಲ ವಿನಾಯಿತಿ ಮಿತಿ; rebate = ರಿಬೇಟ್; short-term / long-term gains = ಅಲ್ಪಾವಧಿ / ದೀರ್ಘಾವಧಿ ಲಾಭಗಳು; listed = ಪಟ್ಟಿ ಮಾಡಿದ; surcharge = ಸರ್‌ಚಾರ್ಜ್; cess = ಸೆಸ್; refund = ರಿಫಂಡ್. Machine-drafted: check that the rule that the unused basic exemption and the rebate are for residents only reads clearly, and that the quoted words of the Act read naturally.
<!-- round-64 corporate-action-cost-calculator -->
- [ ] `calc/corporate_action_cost_calculator.py` (kn/corporate-action-cost-calculator/: the cost and holding date of each lot after a bonus issue, a rights issue or a demerger; sections 90(6), 73 and 2(101)): PAGE, E and P. Terms chosen: bonus issue = ಬೋನಸ್ ಇಶ್ಯೂ, rights issue = ರೈಟ್ಸ್ ಇಶ್ಯೂ, demerger = ಡಿಮರ್ಜರ್, lot = ಲಾಟ್, allotment = ಹಂಚಿಕೆ (allotment), rights entitlement = ರೈಟ್ಸ್ ಹಕ್ಕು, net book value = ನಿವ್ವಳ ಪುಸ್ತಕ ಮೌಲ್ಯ, net worth = ನೆಟ್‌ವರ್ತ್, long-term = ದೀರ್ಘಾವಧಿ. Machine-assisted draft: a native reader should check that the verdict and copy lines read naturally.
<!-- round-64 reit-invit-distribution-calculator -->
- [ ] `calc/reit_invit_distribution_calculator.py` (kn/reit-invit-distribution-calculator/: a REIT or InvIT payout split into taxable and exempt parts, the specified sum of section 92(2)(k) and the new cost per unit, sections 223 and 72(4), Schedule V Sl. 3 to 5): PAGE, the form, the result, notes and patterns. Terms chosen: payout = ಪೇಔಟ್; repayment of debt or capital = ಸಾಲ ಅಥವಾ ಬಂಡವಾಳದ ಮರುಪಾವತಿ; specified sum = ನಿರ್ದಿಷ್ಟ ಮೊತ್ತ (specified sum); issue price = ಇಶ್ಯೂ ಬೆಲೆ; exempt = ವಿನಾಯಿತಿ; dividend = ಲಾಭಾಂಶ (dividend). Machine-drafted: check that the repayment and specified-sum lines read naturally and that section numbers are as in English.
<!-- round-64 bonus-dividend-stripping-checker -->
- [ ] `calc/bonus_dividend_stripping_checker.py` (kn/bonus-dividend-stripping-checker/: is a loss on shares or units bought just before a record date ignored, section 175(8) to (10); the cost moved to bonus units): PAGE, the form, the result, notes and patterns. Terms chosen: record date = ರೆಕಾರ್ಡ್ ದಿನಾಂಕ; loss ignored = ಲೆಕ್ಕಕ್ಕೆ ಬಾರದ ನಷ್ಟ; buying window = ಖರೀದಿ ಅವಧಿ; selling window = ಮಾರಾಟ ಅವಧಿ; exempt dividend or income = ತೆರಿಗೆ ರಹಿತ ಲಾಭಾಂಶ ಅಥವಾ ಆದಾಯ. Machine-drafted: check that the window and verdict lines read naturally with dates filled in.
<!-- round-64 bond-debenture-tax-calculator -->
- [ ] `calc/bond_debenture_tax_calculator.py` (kn/bond-debenture-tax-calculator/: a listed or unlisted bond or debenture, a market-linked debenture or a zero-coupon bond sold or redeemed; sections 2(101), 76 and 197, TDS under 393(1)): PAGE, the form, the result, notes and patterns. Terms chosen: listed = ಪಟ್ಟಿ ಮಾಡಿದ; unlisted = ಪಟ್ಟಿ ಮಾಡದ; market-linked debenture = ಮಾರುಕಟ್ಟೆ-ಸಂಬಂಧಿತ ಡಿಬೆಂಚರ್; zero-coupon bond = ಶೂನ್ಯ-ಕೂಪನ್ ಬಾಂಡ್; short-term / long-term = ಅಲ್ಪಾವಧಿ / ದೀರ್ಘಾವಧಿ; capital gain = ಬಂಡವಾಳ ಲಾಭ; indexation = ಇಂಡೆಕ್ಸೇಶನ್. Machine-drafted: check that the type names and the loss and TDS notes read naturally.
