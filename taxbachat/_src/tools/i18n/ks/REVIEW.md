# Kashmiri (کٲشُر, ks-Arab): native-speaker review checklist

STATUS in `__init__.py` is `"draft"`: the Kashmiri was written with machine help, from the English keys (with the Hindi
values as a guide to meaning), and has not been read by a Kashmiri speaker. Set it to `"reviewed"` (with the date and
reviewer below) only once every box is ticked.

Script: Perso-Arabic, as the owner decided (tag `ks-Arab`, right to left), with the Kashmiri vowel signs (ٲ ٕ ٚ ۄ ؠ ٮ٘
and the like). Figures are Latin digits with Indian grouping; `__init__.py` puts a left-to-right mark (U+200E) before
amounts, numbers and number slots, as `tools/i18n/ur/` does, so "₹1,50,000", "2026-27" and "10%" are not reordered.

## What to read

- [ ] `ui.py` (E): labels, buttons, hints, the result sentences of the first six calculators, the site menu and footer,
      the shared-script words (`site.RUNTIME_KEYS`) and the offline page (offline/ks/).
- [ ] `runtime.py` (P): the templates (the Kashmiri side) of each pattern. `$1`, `$2`.. are numbers, dates or words
      the calculator fills in; check each sentence reads well with them in place (try the example inputs). The block
      at the end is for "Copy result" and the WhatsApp message (share sentences, "label: value" lines).
- [ ] `words.py` (W): "new"/"old" (نۆو / پرون), months, states and other fragments put inside sentences.
- [ ] `calc/<slug>.py`, one per page (20): PAGE (title, desc, h1, lede, small, secs) and the page's own E, W, P.
- [ ] Each built page at `ks/<slug>/`, read in a browser at phone and desktop width with the example inputs.

## Terms chosen (check each, and change everywhere if a better everyday word exists)

- tax ٹیکس; income آمدنی; salary تنخواہ; regime نظام (new regime نۆو نظام, old regime پرون نظام); tax year ٹیکس ؤری;
  financial year مٲلی ؤری; assessment year اسیسمنٹ ؤری; year ؤری; month رٮ۪تھ; day دُہ.
- deduction کٹوتی (pl. کٹوتیہٕ); exemption / break چھوٗٹ; rebate رِبیٹ (rebate); standard deduction سٹینڈرڈ کٹوتی;
  taxable income ٹیکس لایق آمدنی; tax-free ٹیکس فری; interest سوٗد; rent کرایہٕ; loan قرضہٕ; home loan گرٕ قرضہٕ.
- employer آجِر (with "employer" in brackets the first time); payslip تنخواہ پرچی (payslip); basic pay بُنیٲدی تنخواہ.
- advance tax اؠڈوانس ٹیکس; self-assessment tax سیلف اسیسمنٹ ٹیکس; professional tax پیشہ ٹیکس; cess سیس;
  surcharge سرچارج; presumptive اندازٕ (presumptive); capital gain کیپٹل گین; short-term / long-term شارٹ ٹرم / لانٛگ ٹرم.
- lakh لَچھ (the Kashmiri word) and crore کروڑ; thousand ساس. Check whether readers expect لاکھ instead.
- Polite imperative throughout (کٔرِو، ؤچھِو، بَرِو، درج کٔرِو); "you" توٚہۍ / تُہُنٛد.

## Loanwords kept

Section numbers (80C, 80CCD(1B), 234C, section 393), form names (ITR-2, Form 16, Form 141), Act names and years, and
the abbreviations TDS, TCS, HRA, PF, NPS, CTC, PAN, FD, SIP, SWP, NAV, GST, LLP stay as in English. English words kept
in brackets after a Kashmiri term where readers know the English better (rebate, surcharge, cess, payslip, e-filing
portal, presumptive, annual value). Many everyday loanwords are written in Perso-Arabic: کیلکولیٹر، رِٹَرن، فائل،
ریفنڈ، بینک، پورٹل، شیئر، فنڈ، پالیسی، پریمیم.

## What to check

- [ ] Meaning: the Kashmiri says what the English says, no more and no less. Hedged English ("usually", "may") stays hedged.
- [ ] Register: plain everyday Kashmiri as people write it, not Urdu. Watch for Urdu forms that slipped in (ہے، کے لیے،
      میں) and for over-literary words.
- [ ] Grammar: gender and case agreement with the word filled in for `$n` (e.g. "$1 نظامس منٛز" with نۆو / پرون;
      the oblique form is not inflected in the slot), ergative forms of past verbs, and plural endings.
- [ ] Spelling: one spelling of each word across files (vowel signs ٕ ٚ ٲ ۄ, the retroflex letters, نٛ).
- [ ] Legal names stay exact; numbers are Latin digits (never ۱۲۳ or ١٢٣); dates read "31 جوٗلایی 2027".
- [ ] Right to left: amounts, "2026-27", "10%" and section numbers read correctly in every sentence (the LRM marks).
- [ ] Every page still says it is information, not advice, and that the English page prevails if the two differ.

## After review

- [ ] Fixes made in the files above; `python3 build.py`, `node tests/lang_ks.js` and
      `node tests/i18n_parity.js --lang ks` pass.
- [ ] STATUS = "reviewed"; reviewer and date: ____________________

## round-64

- [ ] `calc/reinvestment_deadline_tracker.py` (page ks/reinvestment-deadline-tracker/): the reinvestment last dates for a long-term gain (sections 82, 85, 86): the form labels, the status words, the clawback warnings and the two "Before you rely on it" sections. Machine-assisted draft: check the terms for "Capital Gains Account Scheme" (kept close to English), "lock-in" and "deposit", and that section numbers (82, 85, 86, 54, 54EC, 54F) are as in English.
- [ ] `calc/business_limits_meter.py` (business-limits-meter): the business limits meter: PAGE, the form, the status of each limit, the notes and the four patterns (verdict, receipts line, share of receipts, share text).
- [ ] `calc/penalty_and_waiver_calculator.py` (ks/penalty-and-waiver-calculator/): جُرمانہٕ (penalty)، مٲفی (waiver)، کم آمدنی ہاوٕنۍ (under-reporting)، غلط معلومات (misreporting)، اسیسنگ افسر؛ سیکشن نمبر انگریزی ہِیو۔
<!-- round-64 tax-demand-interest-calculator -->
- [ ] `calc/tax_demand_interest_calculator.py` (tax demand interest calculator, section 411, old 220): PAGE, E and P. Terms chosen here: notice of demand = “ڈیمانڈ نوٹس”; instalments, waiver and appeal = “قسطہٕ، معٲفی تہٕ اپیل”. The month-counting words are copied from this package's TDS late interest page. Machine-drafted: check that the 30-day last date, the 1% a month interest, the instalment (411(5)), waiver (411(7)) and appeal (411(12)) sentences read naturally.
- [ ] `calc/appeal_deadline_and_fee_calculator.py` (appeal-deadline-and-fee-calculator: last date, fee and form for an
      income tax appeal, sections 358 and 362). Terms chosen: Commissioner (Appeals) = کمشنر (اپیل); Appellate Tribunal =
      اپیلیٹ ٹریبونل; rectification = دُرستی (rectification) ہُک حُکم; waiver application (section 440) = مٲفی ہٕنٛز درخواست (دفعہ 440). Check that the legal names
      read naturally and that "notice of demand" and "grounds of appeal" in brackets are clear.
<!-- round-64 rent-arrears-calculator -->
- [ ] `calc/rent_arrears_calculator.py` (ks/rent-arrears-calculator/: rent arrears and unpaid rent recovered later, section 23, old 25A): PAGE, E and P. Terms chosen: arrears of rent = “بقایا کرایہٕ”; unrealised rent = “ڈوٗبمُت کرایہٕ”; income from house property = “گرٕ جایدادِ پؠٹھٕ آمدنی” (as on the rental income page). Machine-drafted: a Kashmiri reader should check spelling and that figures read left to right.
<!-- round-64 business-asset-sale-calculator -->
- [ ] `calc/business_asset_sale_calculator.py` (ks/business-asset-sale-calculator/: depreciation and sale of a business asset, sections 33, 41(1)(c) and 74(2), (3)): PAGE, the form, the result, notes and patterns. Terms chosen: block of assets = اثاثن ہُند بلاک; depreciation = فرسودگی; written-down value = تحریری قٲمت (WDV); short-term capital gain = قلیل مدتی سرمایہ منافع; sale = کِنُن. Machine-drafted: check that the block, written-down value and short-term gain sentences read naturally and that section numbers are as in English.
<!-- round-64 tax-time-limits-checker -->
- [ ] `calc/tax_time_limits_checker.py` (ks/tax-time-limits-checker/: is a notice in time, sections 270(4), 270(9), 282 and 287(8)): PAGE, E and P. Terms chosen: Scrutiny notice (section 270(8)) = جانٛچ (scrutiny) ہُک نوٹِس (دفعہ 270(8)); Notice to show cause (section 281) = وجہ ہاوُن نوٹِس (دفعہ 281); Notice about escaped income (section 280) = ژٕھٹمٕژ آمدنی ہُک نوٹِس (دفعہ 280); Rectification = دُرستی (rectification). Machine-drafted: check that the time-limit sentences (nine months, three months, four years and three months, six years at ₹50 lakh) read naturally and that section numbers are as in English. Also adds the "What next" label "Is the notice in time?" to calc/appeal_deadline_and_fee_calculator.py.

- [ ] `calc/return_routes_2026_27.py` (return-routes-2026-27: 2026-27 due date, belated, revised and updated return windows, the
      section 428 fees and section 423 interest). Terms chosen: belated = دیرِ سان; revised = نظر ثانی; updated return = اَپڈیٹڈ رِٹَرن (ITR-U); condonation = دیرِ ہٕنٛز مٲفی; late fee = لیٹ فیس. Check that the route names and the fee
      sentences read naturally.
- [ ] `calc/property_buyer_checklist.py` (ks/property-buyer-checklist/: the property buyer tax checklist: TDS and its dates, the stamp duty value gap, the cash limit, the NRI seller). Terms: stamp duty value = سٹامپ ڈیوٹی قیمت (as in this package's property TDS page); seller = کِننہٕ وول; buyer = ہیٚنہٕ وول; non-resident = غٲر رہائشی (NRI); income from other sources = بیٚیَن ذٔریعَن نِشہِ آمدنی. Machine-assisted draft: check that the cash-limit and gap sentences read naturally right to left.
<!-- round-64 defective-return-checker -->
- [ ] `calc/defective_return_checker.py` (ks/defective-return-checker/: which of the four rule 166(1) conditions makes a return defective, how to fix it, the 15 days of section 263(7)(a)): PAGE, E and P. Terms chosen: defective return = نُقص وول ریٹرن; updated return = اپڈیٹڈ ریٹرن; invalid = ناقابلِ قبول; Assessing Officer = اسیسنگ آفیسر (as on the appeal page). Portal button names stay in English; the left-to-right mark before figures comes from the package's __init__. Machine-assisted draft: a native reader should check the verb forms.
<!-- round-64 lock-in-break-tax-checker -->
- [ ] `calc/lock_in_break_tax_checker.py` (ks/lock-in-break-tax-checker/: a house sold, a policy stopped or a deposit broken too early, Schedule XV paragraphs 4 and 5, sections 82 and 86): PAGE, the form, the result, notes and patterns. Terms chosen: lock-in = “لاک اِن”; added back = “دوبارٕ جُڑان”; safe date = “محفوظ تٲریخ”; deduction = کٹوتی; exemption = چھوٗٹ; capital gains = سرمایہٕ منافع. Machine-drafted: a native speaker should check every line (rtl).
<!-- round-64 amt-calculator -->
- [ ] `calc/amt_calculator.py` (ks/amt-calculator/: alternate minimum tax, section 206(2), old 115JC): PAGE, the form, the result, notes and patterns. Terms chosen: alternate minimum tax = متبادل کم از کم ٹیکس (AMT); adjusted total income = ایڈجسٹ کرنہٕ آمٕژ کُل آمدنی; regular tax = عام ٹیکس; credit carried forward = بروٚنٛہہ نِنہٕ آمُت کریڈٹ. Machine-drafted: check that the adjusted total income, regular tax and credit sentences read naturally and that section and form numbers are as in English.

<!-- round-64 compliance-penalty-finder -->
- [ ] `calc/compliance_penalty_finder.py` (ks/compliance-penalty-finder/: fees and penalties for missed filings, sections 427 to 430, 439 to 471 as the Finance Act, 2026 changed them): PAGE, form, result, notes and patterns. Terms chosen: fee = “فیس”; penalty = “جُرمانہٕ”; most it can be = “زیادٕ کھوتہٕ زیادٕ”. Machine-drafted: check that the fee/penalty distinction reads naturally, and that section numbers (427, 428(c), 454, 465(1)(d)) and old numbers (234E, 271B, 271FA) are as in English.

<!-- round-64 nri-share-fund-tax-calculator -->
- [ ] `calc/nri_share_fund_tax_calculator.py` (nri-share-fund-tax-calculator: NRI tax on Indian shares and mutual funds, sections 196, 197, 198 and 156, TDS refund or balance): PAGE, E and P. Terms chosen: non-resident = نان ریزیڈنٹ (غٲر مُقیم); resident = ریزیڈنٹ (مُقیم); basic exemption = بُنیٲدی چھوٗٹ حد; rebate = ریبیٹ; short-term / long-term gains = شارٹ ٹرم / لانٛگ ٹرم گین; listed = لِسٹڈ; surcharge = سرچارج; cess = سیس; refund = ریفنڈ. Machine-drafted: check that the rule that the unused basic exemption and the rebate are for residents only reads clearly, and that the quoted words of the Act read naturally.
<!-- round-64 corporate-action-cost-calculator -->
- [ ] `calc/corporate_action_cost_calculator.py` (ks/corporate-action-cost-calculator/: the cost and holding date of each lot after a bonus issue, a rights issue or a demerger; sections 90(6), 73 and 2(101)): PAGE, E and P. Terms chosen: bonus issue = بونس ایشو, rights issue = رائٹس ایشو, demerger = ڈی مرجر, lot = لاٹ, allotment = الاٹمنٹ (allotment), rights entitlement = رائٹسُک حق, net book value = خالِص بُک ویلیو, net worth = نیٹ ورتھ, long-term = ڈیٚگ مُدتۍ, short-term = ژوٚٹ مُدتۍ. The left-to-right marks come from __init__. Machine-assisted draft: a native reader should check that the verdict and copy lines read naturally.
<!-- round-64 reit-invit-distribution-calculator -->
- [ ] `calc/reit_invit_distribution_calculator.py` (ks/reit-invit-distribution-calculator/: a REIT or InvIT payout split into taxable and exempt parts, the specified sum of section 92(2)(k) and the new cost per unit, sections 223 and 72(4), Schedule V Sl. 3 to 5): PAGE, the form, the result, notes and patterns. Terms chosen: payout = ادائیگی; repayment of debt or capital = قرضُک یا سرمایُک واپسی; specified sum = مخصوص رقم (specified sum); issue price = اجرا قیمت; exempt = چھوٗٹ وول; resident = رہائشی. Rtl, figures with the left-to-right mark. Machine-drafted: check that the repayment and specified-sum lines read naturally and that section numbers are as in English.
<!-- round-64 bonus-dividend-stripping-checker -->
- [ ] `calc/bonus_dividend_stripping_checker.py` (ks/bonus-dividend-stripping-checker/: is a loss on shares or units bought just before a record date ignored, section 175(8) to (10); the cost moved to bonus units): PAGE, the form, the result, notes and patterns. Terms chosen: record date = ریکارڈ تٲریخ; loss ignored = نظرانداز نُقصان; buying window = ہیوٚنُک وقت; selling window = کٔنِنُک وقت; exempt dividend or income = ٹیکس نِشہِ آزاد ڈِوِڈینڈ یا آمدنی. Machine-drafted: check that the window and verdict lines read naturally with dates filled in.
<!-- round-64 bond-debenture-tax-calculator -->
- [ ] `calc/bond_debenture_tax_calculator.py` (ks/bond-debenture-tax-calculator/: a listed or unlisted bond or debenture, a market-linked debenture or a zero-coupon bond sold or redeemed; sections 2(101), 76 and 197, TDS under 393(1)): PAGE, the form, the result, notes and patterns. Terms chosen: listed = لِسٹڈ; unlisted = اَن لِسٹڈ; market-linked debenture = مارکیٹ لِنکڈ ڈِبینچر; zero-coupon bond = زیرو کوپن بانڈ; short-term / long-term = شارٹ ٹرم / لانٛگ ٹرم (as on this package's share page); capital gain = کیپٹل گین; indexation = اِنڈیکسیشن. Machine-drafted: check that the type names and the loss and TDS notes read naturally right to left (figures with the left-to-right mark).
