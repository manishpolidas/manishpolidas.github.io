# Urdu (ur): native-speaker review checklist

STATUS in `__init__.py` is `"draft"`: the Urdu was written with machine help (from the English keys, with the Hindi
package as the model) and has not been read by an Urdu-speaking reviewer. Set it to `"reviewed"` (with the date and
reviewer below) only once every box is ticked.

## What to read

- [ ] `ui.py` (E): labels, buttons, hints, the result sentences of the first six calculators, the site menu and footer,
      the words the shared scripts write (`site.RUNTIME_KEYS`) and the offline page (`offline/ur/`).
- [ ] `runtime.py` (P): the templates (the Urdu side) of each pattern. `$1`, `$2`.. are numbers, dates or words the
      calculator fills in; check the sentence reads well with each in place. The last block ("Urdu only") is the
      WhatsApp share sentences and "Copy result" lines.
- [ ] `words.py` (W): "new"/"old", months, states and other fragments put inside sentences.
- [ ] `calc/<slug>.py`, one per page (20): PAGE (title, desc, h1, lede, small, secs) and the page's own E, W, P.
- [ ] Each built page at `ur/<slug>/`, read in a browser with the example inputs and a few of your own.

## Choices a reviewer should confirm

- **Register.** Plain everyday Urdu as used in Indian newspapers, not literary Urdu. Common English loanwords are kept in
  Urdu script where that is how people say them: ٹیکس، ریٹرن، ریفنڈ، سلیب، سیس، سرچارج، ہوم لون، پنشن، گریجویٹی،
  کیپیٹل گین، ٹرن اوور، فنڈ، شیئر، اسٹیٹمنٹ، پورٹل، فارم. The English term follows in brackets where readers know it
  better, e.g. "چھوٹ (rebate)", "سیس (cess)", "تخمینی ٹیکس (presumptive tax)".
- **Terms chosen.** regime = نظام (نیا نظام / پرانا نظام); income = آمدنی; salary = تنخواہ; deduction = کٹوتی;
  exemption/rebate = چھوٹ; tax-free = ٹیکس سے مستثنیٰ; taxable = قابلِ ٹیکس; employer = آجر; resident / non-resident =
  مقیم / غیر مقیم; advance tax = پیشگی ٹیکس; self-assessment tax = خود تشخیصی ٹیکس; interest = سود;
  standard deduction = معیاری کٹوتی; section = دفعہ; Act = ایکٹ; financial year = مالی سال; assessment year = تشخیصی سال;
  short-term / long-term = قلیل مدتی / طویل مدتی; gain = منافع; loss = نقصان; stamp duty value = اسٹامپ ڈیوٹی ویلیو.
- **"new"/"old" and case.** نظام is masculine, so "نیا/پرانا" change to "نئے/پرانے" in the oblique case. A captured
  "new"/"old" always arrives as "نیا"/"پرانا", so templates put it where the direct form is right: "($2 نظام)",
  "$1 نظام $2 سستا ہے، بمقابلہ $3 نظام". Check these read naturally; reword the template, not words.py.
- **Business structure page.** The lower-case structure names in W are in the oblique form ("اکیلے مالک") because they
  are only used before "کے طور پر" / "سے"; the capitalised ones in E (table labels) are direct ("اکیلا مالک").
- **Numbers in right-to-left text.** In Arabic-script text browsers treat Latin digits as Arabic numbers, so "₹1,50,800"
  showed as "1,50,800₹" and "2026-27" as "27-2026". `__init__.py` puts an invisible left-to-right mark (U+200E) before
  each amount, number and number slot (`$n`) in every Urdu entry and page text; the figures are unchanged. If you edit
  an entry, keep it (it is added automatically on build).
- **Legal names stay exact.** Section numbers (80C, 80CCD(1B), 234C, دفعہ 393), form names (ITR-2, Form 16, Form 141),
  Act names and years as in English. Some quoted statute wording stays in English inside “…” on purpose.

## What to check

- [ ] Meaning: the Urdu says what the English says, no more and no less. Hedged English ("usually", "may") stays hedged.
- [ ] Numbers: Latin digits with Indian grouping (₹12,00,000; ₹1.5 لاکھ). Never Urdu/Arabic-Indic digits (۱۲۳).
- [ ] Dates: "31 جولائی 2027" (day, Urdu month, year), as `ur_date()` writes them.
- [ ] Right to left: amounts, percentages, section numbers and form names inside a sentence display in the right order
      (the browser's bidi handles them; a misplaced "₹" or "%" means a sentence needs rewording or an isolate).
- [ ] Gender and number agree with the word filled in for `$n`.
- [ ] Every page still says it is information, not advice, and that the English page prevails if the two differ.
- [ ] Spelling is consistent across files (e.g. ٹیکس، کیلکولیٹر، انشورنس، ڈیویڈنڈ، اسٹیٹمنٹ).
- [ ] The Nastaliq rendering: the site uses the system Urdu font only (no web fonts); check it on Android and iOS.

## After review

- [ ] Fixes made in the files above; `python3 build.py`, `node tests/lang_ur.js` and
      `node tests/i18n_parity.js --lang ur` pass.
- [ ] STATUS = "reviewed"; reviewer and date: ____________________

## round-64

- [ ] `calc/reinvestment_deadline_tracker.py` (page ur/reinvestment-deadline-tracker/): the reinvestment last dates for a long-term gain (sections 82, 85, 86): the form labels, the status words, the clawback warnings and the two "Before you rely on it" sections. Machine-assisted draft: check the terms for "Capital Gains Account Scheme" (kept close to English), "lock-in" and "deposit", and that section numbers (82, 85, 86, 54, 54EC, 54F) are as in English.
- [ ] `calc/business_limits_meter.py` (business-limits-meter): the business limits meter: PAGE, the form, the status of each limit, the notes and the four patterns (verdict, receipts line, share of receipts, share text).
- [ ] `calc/penalty_and_waiver_calculator.py` (ur/penalty-and-waiver-calculator/): جرمانہ (penalty)، معافی (waiver)، کم آمدنی دکھانا (under-reporting)، غلط معلومات (misreporting)، اسیسنگ افسر؛ دفعہ نمبر انگریزی کی طرح۔
<!-- round-64 tax-demand-interest-calculator -->
- [ ] `calc/tax_demand_interest_calculator.py` (tax demand interest calculator, section 411, old 220): PAGE, E and P. Terms chosen here: notice of demand = “ڈیمانڈ نوٹس”; instalments, waiver and appeal = “قسطیں، معافی اور اپیل”. The month-counting words are copied from this package's TDS late interest page. Machine-drafted: check that the 30-day last date, the 1% a month interest, the instalment (411(5)), waiver (411(7)) and appeal (411(12)) sentences read naturally.
- [ ] `calc/appeal_deadline_and_fee_calculator.py` (appeal-deadline-and-fee-calculator: last date, fee and form for an
      income tax appeal, sections 358 and 362). Terms chosen: Commissioner (Appeals) = کمشنر (اپیل); Appellate Tribunal =
      اپیلیٹ ٹریبونل; rectification = درستگی (rectification) کا حکم; waiver application (section 440) = معافی کی درخواست (دفعہ 440). Check that the legal names
      read naturally and that "notice of demand" and "grounds of appeal" in brackets are clear.
<!-- round-64 rent-arrears-calculator -->
- [ ] `calc/rent_arrears_calculator.py` (ur/rent-arrears-calculator/: rent arrears and unpaid rent recovered later, section 23, old 25A): PAGE, E and P. Terms chosen: arrears of rent = “بقایا کرایہ”; unrealised rent = “ڈوبا ہوا کرایہ”; income from house property = “مکان کی جائیداد سے آمدنی” (as on the rental income page). Machine-drafted: check that the 30% and 70% sentences read naturally, and that figures read left to right.
<!-- round-64 business-asset-sale-calculator -->
- [ ] `calc/business_asset_sale_calculator.py` (ur/business-asset-sale-calculator/: depreciation and sale of a business asset, sections 33, 41(1)(c) and 74(2), (3)): PAGE, the form, the result, notes and patterns. Terms chosen: block of assets = اثاثوں کا بلاک; depreciation = فرسودگی; written-down value = تحریری قدر (WDV); short-term capital gain = قلیل مدتی سرمایہ جاتی منافع. Machine-drafted: check that the block, written-down value and short-term gain sentences read naturally and that section numbers are as in English.
<!-- round-64 tax-time-limits-checker -->
- [ ] `calc/tax_time_limits_checker.py` (ur/tax-time-limits-checker/: is a notice in time, sections 270(4), 270(9), 282 and 287(8)): PAGE, E and P. Terms chosen: Scrutiny notice (section 270(8)) = جانچ (scrutiny) کا نوٹس (دفعہ 270(8)); Notice to show cause (section 281) = وجہ بتاؤ نوٹس (دفعہ 281); Notice about escaped income (section 280) = چھوٹی ہوئی آمدنی کا نوٹس (دفعہ 280); Rectification = درستگی (rectification). Machine-drafted: check that the time-limit sentences (nine months, three months, four years and three months, six years at ₹50 lakh) read naturally and that section numbers are as in English. Also adds the "What next" label "Is the notice in time?" to calc/appeal_deadline_and_fee_calculator.py.

- [ ] `calc/return_routes_2026_27.py` (return-routes-2026-27: 2026-27 due date, belated, revised and updated return windows, the
      section 428 fees and section 423 interest). Terms chosen: belated = تاخیری; revised = نظرِ ثانی شدہ; updated return = اپ ڈیٹڈ ریٹرن (ITR-U); condonation = تاخیر کی معافی; late fee = لیٹ فیس. Check that the route names and the fee
      sentences read naturally.
- [ ] `calc/property_buyer_checklist.py` (ur/property-buyer-checklist/: the property buyer tax checklist: TDS and its dates, the stamp duty value gap, the cash limit, the NRI seller). Terms: stamp duty value = اسٹامپ ڈیوٹی ویلیو (as in this package's property TDS page); seller = بیچنے والا; non-resident = غیر مقیم (NRI); income from other sources = دیگر ذرائع سے آمدنی. Check that the cash-limit and gap sentences read naturally right to left.
<!-- round-64 defective-return-checker -->
- [ ] `calc/defective_return_checker.py` (ur/defective-return-checker/: which of the four rule 166(1) conditions makes a return defective, how to fix it, the 15 days of section 263(7)(a)): PAGE, E and P. Terms chosen: defective return = نقص والا ریٹرن; updated return = اپڈیٹڈ ریٹرن; invalid = ناقابلِ قبول; Assessing Officer = اسیسنگ آفیسر (as on the appeal page). Portal button names stay in English; the left-to-right mark before figures comes from the package's __init__.
<!-- round-64 lock-in-break-tax-checker -->
- [ ] `calc/lock_in_break_tax_checker.py` (ur/lock-in-break-tax-checker/: a house sold, a policy stopped or a deposit broken too early, Schedule XV paragraphs 4 and 5, sections 82 and 86): PAGE, the form, the result, notes and patterns. Terms chosen: lock-in = “لاک اِن”; added back = “دوبارہ جڑتی ہے”; safe date = “محفوظ تاریخ”; deduction = کٹوتی; exemption = چھوٹ; capital gains = سرمایہ جاتی منافع. Machine-drafted: check that the item names and the safe-date lines read naturally (rtl, figures with the left-to-right mark).
<!-- round-64 amt-calculator -->
- [ ] `calc/amt_calculator.py` (ur/amt-calculator/: alternate minimum tax, section 206(2), old 115JC): PAGE, the form, the result, notes and patterns. Terms chosen: alternate minimum tax = متبادل کم از کم ٹیکس (AMT); adjusted total income = ایڈجسٹ شدہ کل آمدنی; regular tax = معمول کا ٹیکس; credit carried forward = آگے لے جایا گیا کریڈٹ. Machine-drafted: check that the adjusted total income, regular tax and credit sentences read naturally and that section and form numbers are as in English.

<!-- round-64 compliance-penalty-finder -->
- [ ] `calc/compliance_penalty_finder.py` (ur/compliance-penalty-finder/: fees and penalties for missed filings, sections 427 to 430, 439 to 471 as the Finance Act, 2026 changed them): PAGE, form, result, notes and patterns. Terms chosen: fee = “فیس”; penalty = “جرمانہ”; most it can be = “زیادہ سے زیادہ”. Machine-drafted: check that the fee/penalty distinction reads naturally, and that section numbers (427, 428(c), 454, 465(1)(d)) and old numbers (234E, 271B, 271FA) are as in English.

<!-- round-64 nri-share-fund-tax-calculator -->
- [ ] `calc/nri_share_fund_tax_calculator.py` (nri-share-fund-tax-calculator: NRI tax on Indian shares and mutual funds, sections 196, 197, 198 and 156, TDS refund or balance): PAGE, E and P. Terms chosen: non-resident = غیر مقیم; resident = مقیم; basic exemption = بنیادی چھوٹ کی حد; rebate = ریبیٹ; short-term / long-term gains = قلیل مدتی / طویل مدتی منافع; listed = لسٹڈ; surcharge = سرچارج; cess = سیس; refund = ریفنڈ. Machine-drafted: check that the rule that the unused basic exemption and the rebate are for residents only reads clearly, and that the quoted words of the Act read naturally.
<!-- round-64 corporate-action-cost-calculator -->
- [ ] `calc/corporate_action_cost_calculator.py` (ur/corporate-action-cost-calculator/: the cost and holding date of each lot after a bonus issue, a rights issue or a demerger; sections 90(6), 73 and 2(101)): PAGE, E and P. Terms chosen: bonus issue = بونس ایشو, rights issue = رائٹس ایشو, demerger = ڈی مرجر, lot = لاٹ, allotment = الاٹمنٹ (allotment), rights entitlement = رائٹس کا حق, net book value = خالص بک ویلیو, net worth = نیٹ ورتھ, long-term = طویل مدتی. The left-to-right marks come from __init__. Machine-assisted draft: a native reader should check that the verdict and copy lines read naturally.
<!-- round-64 reit-invit-distribution-calculator -->
- [ ] `calc/reit_invit_distribution_calculator.py` (ur/reit-invit-distribution-calculator/: a REIT or InvIT payout split into taxable and exempt parts, the specified sum of section 92(2)(k) and the new cost per unit, sections 223 and 72(4), Schedule V Sl. 3 to 5): PAGE, the form, the result, notes and patterns. Terms chosen: payout = ادائیگی; repayment of debt or capital = قرض یا سرمائے کی واپسی; specified sum = مخصوص رقم (specified sum); issue price = اجرا قیمت; exempt = چھوٹ والا; resident = مقیم. Rtl, figures with the left-to-right mark. Machine-drafted: check that the repayment and specified-sum lines read naturally and that section numbers are as in English.
<!-- round-64 bonus-dividend-stripping-checker -->
- [ ] `calc/bonus_dividend_stripping_checker.py` (ur/bonus-dividend-stripping-checker/: is a loss on shares or units bought just before a record date ignored, section 175(8) to (10); the cost moved to bonus units): PAGE, the form, the result, notes and patterns. Terms chosen: record date = ریکارڈ تاریخ; loss ignored = نظرانداز نقصان; buying window = خریداری کی مدت; selling window = فروخت کی مدت; exempt dividend or income = مستثنیٰ ڈیویڈنڈ یا آمدنی. Machine-drafted: check that the window and verdict lines read naturally with dates filled in.
<!-- round-64 bond-debenture-tax-calculator -->
- [ ] `calc/bond_debenture_tax_calculator.py` (ur/bond-debenture-tax-calculator/: a listed or unlisted bond or debenture, a market-linked debenture or a zero-coupon bond sold or redeemed; sections 2(101), 76 and 197, TDS under 393(1)): PAGE, the form, the result, notes and patterns. Terms chosen: listed = لسٹڈ; unlisted = اَن لسٹڈ; market-linked debenture = مارکیٹ لنکڈ ڈبینچر; zero-coupon bond = زیرو کوپن بانڈ; short-term / long-term = قلیل مدتی / طویل مدتی; capital gain = سرمایہ جاتی منافع; indexation = انڈیکسیشن. Machine-drafted: check that the type names and the loss and TDS notes read naturally right to left (figures with the left-to-right mark).
