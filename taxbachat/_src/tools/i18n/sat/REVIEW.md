# Santali (sat, Ol Chiki): native-speaker review checklist

STATUS in `__init__.py` is `"draft"`. The Santali here was drafted with machine help by someone who is not a native
speaker, in a romanized form (Santali Latin: a ɔ o e i u ə, ŋ ñ ṭ ḍ ṇ ṛ) and converted letter by letter to Ol Chiki.
Treat every sentence as unchecked. Set STATUS to `"reviewed"` (with the date and reviewer below) only once every box
is ticked.

## Script and spelling (check first: these are systematic)

- [ ] Letters: ᱚ for ɔ, ᱳ for o, ᱟᱹ for ə, ᱷ after a stop for aspiration (ᱠᱷ, ᱵᱷ), ᱦ elsewhere, ᱸ for nasal vowels
      (ᱪᱟᱸᱫᱚ), ᱼ between a checked final consonant and a vowel suffix (ᱢᱮᱱᱟᱜᱼᱟ, ᱧᱟᱢᱚᱜᱼᱟ). Check that the converter's
      choices match normal Ol Chiki spelling, word by word.
- [ ] Sentence end: ᱾ (mucaad) after Santali text; `?` and `:` kept as in English. Decide if ᱾ is right everywhere.
- [ ] Common words used throughout (one spelling each): ᱱᱚᱣᱟ (this), ᱚᱱᱟ (that), ᱨᱮᱭᱟᱜ (of), ᱞᱟᱹᱜᱤᱫ (for), ᱠᱷᱚᱱ (from),
      ᱫᱚ, ᱠᱟᱱᱟ, ᱢᱮᱱᱟᱜᱼᱟ, ᱵᱟᱹᱱᱩᱜ, ᱦᱩᱭᱩᱜᱼᱟ, ᱡᱚᱠᱷᱚᱱ, ᱱᱚᱸᱰᱮ, ᱯᱚᱨᱛᱤ (each), ᱡᱚᱛᱚ (all/total), ᱟᱨᱦᱚᱸ.
- [ ] Verb forms: imperatives end in ᱢᱮ (ᱚᱞ ᱢᱮ "enter", ᱧᱮᱞ ᱢᱮ "see", ᱵᱟᱪᱷᱟᱣ ᱢᱮ "choose"). Subject and tense
      markers were kept simple; a native speaker should fix agreement (-ᱟ, -ᱤᱧ, -ᱢ, -ᱮ) and aspect.
- [ ] Numbers: Latin digits with Indian grouping (₹12,00,000; ₹1.5 ᱞᱟᱠᱷ). Never Ol Chiki digits (᱐-᱙).
- [ ] Dates: "31 ᱡᱩᱞᱟᱭ 2027" (day, Santali month, year), as `sat_date()` writes them. Months are the English month
      names in Ol Chiki (ᱡᱟᱱᱣᱟᱨᱤ ... ᱰᱤᱥᱮᱢᱵᱚᱨ).

## What to read

- [ ] `ui.py` (E): labels, buttons, hints, the result sentences of the first six calculators, the menu and footer,
      the runtime keys (Skip to calculator, Result, Printed on {day} ...), CHROME, the season strip, the verdicts as
      Copy result sends them, and the offline page (offline/sat/, with its own title and description).
- [ ] `runtime.py` (P): the templates. `$1`, `$2`.. are figures, dates or words the calculator fills in; read each
      with an example input in place. The share sentences ("My income tax for ...", "Worked on tax year ...") are near
      the end.
- [ ] `words.py` (W): new/old, months, states and other fragments put inside sentences.
- [ ] `calc/<slug>.py`, one per page (20): PAGE (title, desc, h1, lede, small, secs) and the page's own E, W, P.
- [ ] Each built page at `sat/<slug>/`, in a browser with the example inputs; a sentence left in English is a
      missing entry (tests/lang_sat.js and tests/i18n_parity.js --lang sat list the ones they find).

## Terms chosen (check each)

| English | Santali used | Note |
|---|---|---|
| tax | ᱴᱮᱠᱥ (ṭeks) | loanword |
| income | ᱟᱨᱡᱟᱣ (arjaw) | |
| salary | ᱫᱚᱨᱢᱟᱦᱟ (dɔrmaha) | basic pay: ᱢᱩᱞ ᱫᱚᱨᱢᱟᱦᱟ |
| deduction | ᱠᱟᱴᱟᱣ (kaṭaw) | |
| exemption | ᱪᱷᱩᱴ (chuṭ) | |
| new / old regime | ᱱᱟᱣᱟ / ᱢᱟᱨᱮ ᱨᱤᱡᱤᱢ | "regime" kept as loanword ᱨᱤᱡᱤᱢ |
| interest | ᱥᱩᱫ (sud) | |
| loan / home loan | ᱨᱤᱱ / ᱚᱲᱟᱜ ᱨᱤᱱ | |
| rent | ᱵᱷᱟᱲᱟ (bhaṛa) | |
| employer | ᱢᱟᱞᱤᱠ (malik) | |
| year / month / day | ᱥᱮᱨᱢᱟ / ᱪᱟᱸᱫᱚ / ᱫᱤᱱ | |
| date | ᱢᱟᱹᱦᱤᱛ (məhit) | due date: ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ |
| advance tax | ᱞᱟᱦᱟ ᱴᱮᱠᱥ | with (advance tax) once in each page |
| self-assessment tax | ᱟᱪᱛᱮ ᱞᱮᱠᱷᱟ ᱴᱮᱠᱥ | |
| presumptive | ᱟᱱᱫᱟ (anda, "estimate") | with (presumptive tax) once |
| long-term / short-term | ᱡᱤᱞᱤᱧ ᱚᱠᱛᱮ / ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ | |
| profit / loss | ᱞᱟᱵᱷ / ᱞᱚᱥ | |
| senior citizen | ᱦᱟᱲᱟᱢ ᱦᱚᱲ | |
| information, not advice | ᱠᱷᱚᱵᱚᱨ ᱠᱟᱱᱟ, ᱥᱟᱞᱦᱟ ᱵᱟᱝ | |
| English (language) | ᱤᱝᱨᱮᱡᱤ | |
| page | ᱥᱟᱦᱴᱟ | |
| section (of an Act) | ᱫᱷᱟᱨᱟ | the number stays as in English |

## Loanwords kept (no established Santali term found; check whether readers know a better one)

Written in Ol Chiki: ᱴᱮᱠᱥ (tax), ᱨᱤᱡᱤᱢ (regime), ᱥᱮᱥ (cess), ᱥᱚᱨᱪᱟᱨᱡ (surcharge), ᱨᱤᱵᱮᱴ (rebate),
ᱨᱤᱯᱷᱟᱱᱰ (refund), ᱨᱤᱴᱟᱨᱱ (return), ᱥᱞᱮᱵ ᱨᱮᱴ (slab rate), ᱤᱥᱴᱮᱱᱰᱟᱨᱰ ᱠᱟᱴᱟᱣ (standard deduction), ᱠᱮᱯᱤᱴᱟᱞ ᱜᱮᱱ
(capital gains), ᱤᱱᱰᱮᱠᱥᱮᱥᱚᱱ (indexation), ᱥᱮᱭᱟᱨ (shares), ᱤᱠᱣᱤᱴᱤ ᱯᱷᱟᱱᱰ, ᱰᱮᱴ ᱯᱷᱟᱱᱰ, ᱢᱭᱩᱪᱩᱭᱟᱞ ᱯᱷᱟᱱᱰ,
ᱰᱤᱵᱷᱤᱰᱮᱱᱰ (dividend), ᱜᱨᱮᱪᱩᱭᱤᱴᱤ (gratuity), ᱯᱮᱱᱥᱚᱱ (pension), ᱯᱨᱳᱯᱷᱮᱥᱚᱱᱟᱞ ᱴᱮᱠᱥ (professional tax),
ᱴᱟᱨᱱᱳᱵᱷᱟᱨ (turnover), ᱚᱰᱤᱴ (audit), ᱮᱥᱮᱥᱢᱮᱱᱴ ᱥᱮᱨᱢᱟ (assessment year), ᱯᱷᱟᱤᱱᱟᱱᱥᱤᱭᱟᱞ ᱥᱮᱨᱢᱟ (financial
year), ᱨᱮᱡᱤᱰᱮᱱᱴ / ᱱᱟᱱ-ᱨᱮᱡᱤᱰᱮᱱᱴ, ᱠᱨᱤᱯᱴᱳ, ᱵᱷᱟᱨᱪᱩᱭᱟᱞ ᱰᱤᱡᱤᱴᱟᱞ ᱥᱚᱢᱯᱚᱛᱤ (VDA), ᱤᱥᱴᱟᱢᱯ ᱰᱤᱩᱴᱤ (stamp duty),
ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ, ᱯᱮᱥᱞᱤᱯ, ᱥᱟᱹᱨᱴᱤᱯᱷᱤᱠᱮᱴ, ᱤ-ᱯᱷᱟᱤᱞᱤᱝ ᱯᱚᱨᱴᱟᱞ, ᱵᱨᱟᱩᱥᱟᱨ (browser), ᱰᱤᱵᱷᱟᱤᱥ, ᱮᱯ (app),
ᱠᱟᱹᱞᱮᱱᱰᱟᱨ, ᱢᱮᱱᱩ, ᱵᱤᱢᱟ (insurance), ᱵᱮᱝᱠ, ᱯᱳᱥᱴ ᱳᱯᱷᱤᱥ, ᱠᱚᱢᱯᱟᱱᱤ, ᱯᱷᱚᱨᱢ (firm/form), ᱰᱟᱤᱨᱮᱠᱴᱟᱨ.
Kept in Latin letters, as in English on every language's pages: acronyms (HRA, TDS, TCS, NPS, PF, EPF, PPF, ELSS,
CTC, DA, LTA, PAN, TAN, FD, SIP, SWP, NAV, STT, AIS, ITR-1..4, ITR-U, LLP, HUF, GST, UPI, CA, NRI, VDA, NFT),
section numbers (80C, 80CCD(1B), 234C, ᱫᱷᱟᱨᱟ 393), form names (Form 16, Form 26AS, Form 121, Form 141, Form No. 124),
Act names where quoted (Income-tax Act, 2025; Finance Act, 2026; Code on Social Security), and a few English terms
in brackets after the Santali (cess, surcharge, presumptive tax, belated, revised, condonation, labour codes).

## What to check

- [ ] Meaning: the Santali says what the English says, no more and no less; hedged English ("usually", "may")
      stays hedged. Many sentences follow the Hindi word order; make them natural Santali.
- [ ] Register: plain everyday Santali as people write it, not literary. Replace a loanword where a common Santali
      word exists.
- [ ] Legal names exact: section numbers, form names, Act names and years as in English.
- [ ] `$n` slots: each template reads well with the filled word (e.g. "ᱱᱟᱣᱟ ᱨᱤᱡᱤᱢ" / "ᱢᱟᱨᱮ ᱨᱤᱡᱤᱢ").
- [ ] Every page still says it is information, not advice, and that the English page prevails (CHROME `tail`).
- [ ] Fonts: no web font is loaded. Devices without an Ol Chiki font (most Android phones without Noto Sans Ol
      Chiki, older Windows without Nirmala UI) show boxes; static/i18n.css `--fOlck` lists "Nirmala UI",
      "Noto Sans Ol Chiki".

## After review

- [ ] Fixes made in the files above; `python3 build.py`, `node tests/lang_sat.js`, `node tests/i18n_parity.js --lang sat`
      and `python3 tests/i18n_coverage.py --lang sat --all` pass.
- [ ] STATUS = "reviewed"; reviewer and date: ____________________

## round-64

- [ ] `calc/reinvestment_deadline_tracker.py` (page sat/reinvestment-deadline-tracker/): the reinvestment last dates for a long-term gain (sections 82, 85, 86): the form labels, the status words, the clawback warnings and the two "Before you rely on it" sections. Machine-assisted draft: check the terms for "Capital Gains Account Scheme" (kept close to English), "lock-in" and "deposit", and that section numbers (82, 85, 86, 54, 54EC, 54F) are as in English.
- [ ] `calc/business_limits_meter.py` (business-limits-meter): the business limits meter: PAGE, the form, the status of each limit, the notes and the four patterns (verdict, receipts line, share of receipts, share text).
- [ ] `calc/penalty_and_waiver_calculator.py` (sat/penalty-and-waiver-calculator/): ᱡᱚᱨᱤᱢᱟᱱᱟ (penalty), ᱢᱟᱯᱷ (waiver), ᱠᱚᱢ ᱟᱨᱡᱟᱣ ᱩᱫᱩᱜ (under-reporting), ᱵᱷᱩᱞ ᱠᱷᱚᱵᱚᱨ (misreporting), ᱮᱥᱮᱥᱤᱝ ᱚᱯᱷᱤᱥᱚᱨ; ᱫᱷᱟᱨᱟ ᱮᱞ ᱤᱝᱨᱮᱡᱤ ᱞᱮᱠᱟ᱾
<!-- round-64 tax-demand-interest-calculator -->
- [ ] `calc/tax_demand_interest_calculator.py` (tax demand interest calculator, section 411, old 220): PAGE, E and P. Terms chosen here: notice of demand = “ᱰᱤᱢᱟᱱᱰ ᱱᱳᱴᱤᱥ”; instalments, waiver and appeal = “ᱠᱤᱥᱛᱤ, ᱢᱟᱯᱷ ᱟᱨ ᱟᱯᱤᱞ”. The month-counting words are copied from this package's TDS late interest page. Machine-drafted: check that the 30-day last date, the 1% a month interest, the instalment (411(5)), waiver (411(7)) and appeal (411(12)) sentences read naturally.
- [ ] `calc/appeal_deadline_and_fee_calculator.py` (appeal-deadline-and-fee-calculator: last date, fee and form for an
      income tax appeal, sections 358 and 362). Terms chosen: Commissioner (Appeals) = ᱠᱚᱢᱤᱥᱱᱟᱨ (ᱟᱯᱤᱞ); Appellate Tribunal =
      ᱟᱯᱤᱞ ᱴᱨᱟᱭᱵᱭᱩᱱᱟᱞ; rectification = ᱥᱩᱫᱷᱨᱟᱹᱣ (rectification) ᱨᱮᱭᱟᱜ ᱦᱩᱠᱩᱢ; waiver application (section 440) = ᱪᱷᱟᱲ ᱨᱮᱭᱟᱜ ᱟᱨᱡᱤ (ᱫᱷᱟᱨᱟ 440). Check that the legal names
      read naturally and that "notice of demand" and "grounds of appeal" in brackets are clear.
<!-- round-64 rent-arrears-calculator -->
- [ ] `calc/rent_arrears_calculator.py` (sat/rent-arrears-calculator/: rent arrears and unpaid rent recovered later, section 23, old 25A): PAGE, E and P. Terms chosen: arrears of rent = “ᱵᱟᱠᱤ ᱵᱷᱟᱲᱟ”; unrealised rent = “ᱵᱟᱝ ᱧᱟᱢ ᱵᱷᱟᱲᱟ”; income from house property = “ᱚᱲᱟᱜ ᱥᱚᱢᱯᱚᱛᱤ ᱠᱷᱚᱱ ᱟᱨᱡᱟᱣ” (as on the rental income page). Machine-drafted: a Santali reader should check the whole page.
<!-- round-64 business-asset-sale-calculator -->
- [ ] `calc/business_asset_sale_calculator.py` (sat/business-asset-sale-calculator/: depreciation and sale of a business asset, sections 33, 41(1)(c) and 74(2), (3)): PAGE, the form, the result, notes and patterns. Terms chosen: block of assets = ᱥᱳᱢᱯᱚᱛᱤ ᱨᱮᱭᱟᱜ ᱵᱞᱚᱠ; depreciation = ᱰᱤᱯᱨᱤᱥᱤᱭᱮᱥᱚᱱ (transliterated); written-down value = ᱚᱞ ᱜᱚᱱᱚᱝ (WDV); short-term capital gain = ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ ᱠᱮᱯᱤᱴᱟᱞ ᱞᱟᱵᱷ, as this package already writes it. Machine-drafted: check that the block, written-down value and short-term gain sentences read naturally and that section numbers are as in English.
<!-- round-64 tax-time-limits-checker -->
- [ ] `calc/tax_time_limits_checker.py` (sat/tax-time-limits-checker/: is a notice in time, sections 270(4), 270(9), 282 and 287(8)): PAGE, E and P. Terms chosen: Scrutiny notice (section 270(8)) = ᱡᱟᱸᱪ (scrutiny) ᱱᱚᱴᱤᱥ (ᱫᱷᱟᱨᱟ 270(8)); Notice to show cause (section 281) = ᱠᱟᱨᱚᱬ ᱩᱫᱩᱜ ᱱᱚᱴᱤᱥ (ᱫᱷᱟᱨᱟ 281); Notice about escaped income (section 280) = ᱵᱟᱹᱜᱤ ᱟᱠᱟᱱ ᱟᱭ ᱨᱮᱭᱟᱜ ᱱᱚᱴᱤᱥ (ᱫᱷᱟᱨᱟ 280); Rectification = ᱥᱩᱫᱷᱨᱟᱹᱣ (rectification). Machine-drafted: check that the time-limit sentences (nine months, three months, four years and three months, six years at ₹50 lakh) read naturally and that section numbers are as in English. Also adds the "What next" label "Is the notice in time?" to calc/appeal_deadline_and_fee_calculator.py.

- [ ] `calc/return_routes_2026_27.py` (return-routes-2026-27: 2026-27 due date, belated, revised and updated return windows, the
      section 428 fees and section 423 interest). Terms chosen: belated = ᱰᱷᱮᱨ; revised = ᱥᱩᱫᱷᱨᱟᱳ; updated return = ᱱᱟᱣᱟ ᱟᱠᱟᱱ ᱨᱤᱴᱟᱨᱱ (ITR-U); condonation = ᱰᱷᱮᱨ ᱤᱢᱟᱹ; late fee = ᱞᱮᱴ ᱯᱷᱤ. Check that the route names and the fee
      sentences read naturally.
- [ ] `calc/property_buyer_checklist.py` (sat/property-buyer-checklist/: the property buyer tax checklist: TDS and its dates, the stamp duty value gap, the cash limit, the NRI seller). Terms: stamp duty value = ᱤᱥᱴᱟᱢᱯ ᱰᱤᱩᱴᱤ ᱫᱟᱢ (as in this package's property TDS page); seller = ᱟᱠᱷᱨᱤᱧ ᱦᱚᱲ; buyer = ᱠᱤᱨᱤᱧ ᱦᱚᱲ; cash = ᱱᱟᱜᱟᱫ; income = ᱟᱨᱡᱟᱣ; non-resident = ᱱᱟᱱ-ᱨᱮᱡᱤᱰᱮᱱᱴ (NRI). Machine-assisted draft: check that the cash-limit and gap sentences read naturally in Ol Chiki.
<!-- round-64 defective-return-checker -->
- [ ] `calc/defective_return_checker.py` (sat/defective-return-checker/: which of the four rule 166(1) conditions makes a return defective, how to fix it, the 15 days of section 263(7)(a)): PAGE, E and P. Terms chosen: defective return = ᱵᱷᱩᱞ ᱢᱮᱱᱟᱜ ᱨᱤᱴᱟᱨᱱ; updated return = ᱟᱯᱰᱮᱴ ᱨᱤᱴᱟᱨᱱ; invalid = ᱵᱟᱝ ᱢᱟᱱᱟᱣ; correct = ᱥᱩᱫᱷᱨᱟᱹᱣ (as rectification on the appeal page); interest = ᱥᱩᱫᱽ; Assessing Officer = ᱮᱥᱮᱥᱤᱝ ᱚᱯᱷᱤᱥᱟᱨ. Portal button names stay in English. Machine-assisted draft: a native reader should check it.
<!-- round-64 lock-in-break-tax-checker -->
- [ ] `calc/lock_in_break_tax_checker.py` (sat/lock-in-break-tax-checker/: a house sold, a policy stopped or a deposit broken too early, Schedule XV paragraphs 4 and 5, sections 82 and 86): PAGE, the form, the result, notes and patterns. Terms chosen: lock-in = “ᱞᱚᱠ-ᱤᱱ”; added back = “ᱫᱚᱦᱲᱟ ᱥᱮᱞᱮᱫ”; safe date = “ᱵᱟᱹᱧᱪᱟᱣ ᱢᱟᱹᱦᱤᱛ”; deduction = ᱠᱟᱴᱟᱣ; exemption = ᱪᱷᱩᱴ; capital gains = ᱯᱩᱧᱡᱤ ᱞᱟᱵᱷ. Machine-drafted: a native speaker should check every line.
<!-- round-64 amt-calculator -->
- [ ] `calc/amt_calculator.py` (sat/amt-calculator/: alternate minimum tax, section 206(2), old 115JC): PAGE, the form, the result, notes and patterns. Terms chosen: alternate minimum tax = ᱵᱚᱫᱚᱞ ᱠᱚᱢᱥᱮ ᱠᱚᱢ ᱴᱮᱠᱥ (AMT); adjusted total income = ᱢᱤᱞᱟᱹᱣ ᱠᱟᱱ ᱡᱚᱛᱚ ᱟᱨᱡᱟᱣ; regular tax = ᱥᱟᱫᱷᱟᱨᱚᱱ ᱴᱮᱠᱥ; credit carried forward = ᱢᱟᱲᱟᱝ ᱤᱫᱤ ᱠᱟᱱ ᱠᱨᱮᱰᱤᱴ. Machine-drafted: check that the adjusted total income, regular tax and credit sentences read naturally and that section and form numbers are as in English.

<!-- round-64 compliance-penalty-finder -->
- [ ] `calc/compliance_penalty_finder.py` (sat/compliance-penalty-finder/: fees and penalties for missed filings, sections 427 to 430, 439 to 471 as the Finance Act, 2026 changed them): PAGE, form, result, notes and patterns. Terms chosen: fee = “ᱯᱷᱤ”; penalty = “ᱡᱚᱨᱤᱢᱟᱱᱟ”; most it can be = “ᱡᱟᱹᱥᱛᱤ ᱠᱷᱚᱱ ᱡᱟᱹᱥᱛᱤ”. Machine-drafted: check that the fee/penalty distinction reads naturally, and that section numbers (427, 428(c), 454, 465(1)(d)) and old numbers (234E, 271B, 271FA) are as in English.

<!-- round-64 nri-share-fund-tax-calculator -->
- [ ] `calc/nri_share_fund_tax_calculator.py` (nri-share-fund-tax-calculator: NRI tax on Indian shares and mutual funds, sections 196, 197, 198 and 156, TDS refund or balance): PAGE, E and P. Terms chosen: non-resident = ᱱᱚᱱ-ᱨᱮᱡᱤᱰᱮᱱᱴ; resident = ᱨᱮᱡᱤᱰᱮᱱᱴ; basic exemption = ᱢᱩᱞ ᱪᱷᱩᱴ ᱥᱤᱢᱟ; rebate = ᱨᱤᱵᱮᱴ; short-term / long-term gains = ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ / ᱡᱤᱞᱤᱧ ᱚᱠᱛᱮ ᱞᱟᱵᱷ; listed = ᱞᱤᱥᱴᱮᱰ; surcharge = ᱥᱚᱨᱪᱟᱨᱡ; cess = ᱥᱮᱥ; refund = ᱨᱤᱯᱷᱟᱱᱰ. Machine-drafted: check that the rule that the unused basic exemption and the rebate are for residents only reads clearly, and that the quoted words of the Act read naturally.
<!-- round-64 corporate-action-cost-calculator -->
- [ ] `calc/corporate_action_cost_calculator.py` (sat/corporate-action-cost-calculator/: the cost and holding date of each lot after a bonus issue, a rights issue or a demerger; sections 90(6), 73 and 2(101)): PAGE, E and P. Terms chosen: bonus issue = ᱵᱳᱱᱟᱥ ᱤᱥᱩ, rights issue = ᱨᱟᱭᱤᱴᱥ ᱤᱥᱩ, demerger = ᱰᱤᱢᱟᱨᱡᱟᱨ, lot = ᱞᱚᱴ, allotment = ᱦᱟᱹᱴᱤᱧ (allotment), rights entitlement = ᱨᱟᱭᱤᱴᱥ ᱦᱚᱠ, net book value = ᱱᱮᱴ ᱵᱩᱠ ᱵᱷᱮᱞᱭᱩ, net worth = ᱱᱮᱴᱣᱟᱨᱛᱷ, long-term = ᱡᱤᱞᱤᱧ ᱚᱠᱛᱮ, short-term = ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ (as on the share pages). Machine-assisted draft: a native reader should check that the verdict and copy lines read naturally.
<!-- round-64 reit-invit-distribution-calculator -->
- [ ] `calc/reit_invit_distribution_calculator.py` (sat/reit-invit-distribution-calculator/: a REIT or InvIT payout split into taxable and exempt parts, the specified sum of section 92(2)(k) and the new cost per unit, sections 223 and 72(4), Schedule V Sl. 3 to 5): PAGE, the form, the result, notes and patterns. Terms chosen: payout = ᱯᱮᱭᱟᱣᱴ; repayment of debt or capital = ᱨᱤᱱ ᱥᱮ ᱯᱩᱧᱡᱤ ᱨᱩᱣᱟᱹᱲ; specified sum = ᱛᱮᱭ ᱟᱠᱟᱱ ᱴᱟᱠᱟ (specified sum); issue price = ᱤᱥᱩ ᱫᱟᱢ; exempt = ᱪᱷᱩᱴ; cost = ᱠᱤᱨᱤᱧ ᱫᱟᱢ. Machine-drafted: check that the repayment and specified-sum lines read naturally and that section numbers are as in English.
<!-- round-64 bonus-dividend-stripping-checker -->
- [ ] `calc/bonus_dividend_stripping_checker.py` (sat/bonus-dividend-stripping-checker/: is a loss on shares or units bought just before a record date ignored, section 175(8) to (10); the cost moved to bonus units): PAGE, the form, the result, notes and patterns. Terms chosen: record date = ᱨᱮᱠᱚᱨᱰ ᱢᱟᱹᱦᱤᱛ; loss ignored = ᱵᱟᱹᱜᱤ ᱞᱚᱥ; buying window = ᱠᱤᱨᱤᱧ ᱚᱠᱛᱚ; selling window = ᱟᱠᱷᱨᱤᱧ ᱚᱠᱛᱚ; exempt dividend or income = ᱴᱮᱠᱥ ᱪᱷᱩᱴ ᱰᱤᱵᱷᱤᱰᱮᱱᱰ ᱥᱮ ᱟᱨᱡᱟᱣ. Machine-drafted: check that the window and verdict lines read naturally with dates filled in.
<!-- round-64 bond-debenture-tax-calculator -->
- [ ] `calc/bond_debenture_tax_calculator.py` (sat/bond-debenture-tax-calculator/: a listed or unlisted bond or debenture, a market-linked debenture or a zero-coupon bond sold or redeemed; sections 2(101), 76 and 197, TDS under 393(1)): PAGE, the form, the result, notes and patterns. Terms chosen (Ol Chiki): listed = ᱞᱤᱥᱴᱮᱰ; unlisted = ᱟᱱ-ᱞᱤᱥᱴᱮᱰ; market-linked debenture = ᱢᱟᱨᱠᱮᱴ-ᱞᱤᱝᱠᱰ ᱰᱤᱵᱮᱧᱪᱟᱨ; zero-coupon bond = ᱡᱤᱨᱳ-ᱠᱩᱯᱚᱱ ᱵᱚᱱᱰ; short-term / long-term = ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ / ᱡᱤᱞᱤᱧ ᱚᱠᱛᱮ (as on this package's share page); gain = ᱞᱟᱵᱷ; loss = ᱞᱚᱥ. Machine-drafted: check that the type names and the loss and TDS notes read naturally.
